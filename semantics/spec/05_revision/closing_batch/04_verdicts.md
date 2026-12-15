---
title: "CFS revision, batch 5 (the closing batch): the sceptic's verdicts on the amendments"
created: 2026-12-15
status: draft
method: "LLM-assisted. One fresh research agent built the candidate draft from the amendments, tried to find a counterexample to every derivation and attack the batch touches, checked every changed clause against the unchanged text, and checked that each amendment does what its finding and the recorded answer say and no more. An amendment the sceptic could not confirm does not stand. The sceptic did not re-run the scripts of batches 1 to 4 or of the final check, did not run or read the harness beyond what the brief describes, and modelled no candidate with a nontrivial transport against the rule of R5.1. No second sceptic checked a verdict, except in the re-check that the last section records if there was a repair round. The repository owner has not reviewed it. After one repair round a second sceptic re-checked the faulted amendments once; section 9 records the result."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
amendments: "semantics/spec/05_revision/closing_batch/03_amendments.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 5 (the closing batch): the sceptic's verdicts on the amendments

This file judges the 52 amendments of the closing batch (5.01 to 5.52) against their findings, the answers recorded in the ledger and the unchanged text; nothing here is approved, and the owner has reviewed none of it.

## 1. What was checked and what was not

"The draft" in this file is the candidate draft I built myself with `scripts/build_revision_draft.py` from the later text and the amendment files of batches 1 to 4 and of this batch, at `.superpowers/audit/2026-12-10-revision/revision/closing_batch/candidate_sceptic/cfs_revision_draft.md`. The build succeeded: 220 amendments applied, 883 lines, and the 52 amendments of this batch each replace one line, so every draft line has the number it had before the batch. A line-by-line comparison with `semantics/spec/05_revision/draft/cfs_revision_draft.md` shows exactly 52 changed lines of the body, one per amendment, besides the build's own front matter (its date and its list of amendments).

Checked: the whole candidate draft, read in order; the amendments file in full; the final check's three files; section 4.1, 4.3, 5 and 6 of the harness mapping; the closing batch's rulings in the ledger. Every amendment was compared word by word with its old line. I re-derived Derivations 3, 5, 6, 8, 10 and 11, Attacks A to F and the rule of R5.1 from the candidate draft before reading the drafter's section 4. I ran the drafter's five scripts (all exit 0) and wrote one of my own, `scripts/sceptic/sk_cb_checks.py` (12 claims, all hold, exit 0, a few seconds). It checks the empty target set against the new definition of "constrains", the eliminative schema of draft line 461 under the new rule, the domain of the masses in draft line 451, the invariance of condition 3 of Derivation 11 across exposure-complete designations (4,096 cases, an exhaustive search of that universe, which is evidence and not a proof for larger organizations), and the delimiter of the instance of (G) in the new definition of a creative critical episode.

Not checked: the harness was not read or run; candidates with a nontrivial transport were not modelled against the rule of R5.1 (neither did the drafter); the eleven final-check points that no sceptic judged were put to the draft once more by reading, and each stands as its reader states it except where this file says otherwise; Derivations 1, 2, 4, 7 and 9 were read but not re-derived, since no amendment changes a line they read except Attack C's binding to Derivations 1 and 2.

## 2. Verdicts on the amendments

| Amendment | Verdict | Reason in one sentence |
|---|---|---|
| 5.01 | stands | Part 0 calls the five provenances provenances, which closes FR-02 there and changes no claim. |
| 5.02 | stands | Part 0 states Derivation 5's limit in the theory's voice, as the answer recorded for R5.9 says. |
| 5.03 | stands | Worth and aesthetics go through the normative relation and the other three items are declared inputs; no definition reads any of them, so no verdict changes. |
| 5.04 | stands | Part 0 names the three judgments as stated inputs and lists the resource and time indices, as the answer recorded for R5.8 and FR-05 require. |
| 5.05 | stands | The grievance's positive verdict on a proof now requires every condition of an account and the restatement judgment. |
| 5.06 | stands | Aesthetics is placed under the normative relation with the status Part XIV gives it. |
| 5.07 | stands | Part 0's summary names Attack D's fourth case and the mathematical-error clause. |
| 5.08 | stands with correction | The definition of "constrains" is exact and meets ruling 1 (b), but it makes the same line's words "which constrains v alone" false for the empty target set, which the line allows. |
| 5.09 | stands | A pointer only. |
| 5.10 | stands | Line 150 now counts only edits line 133 reads, and the two lines give one verdict on FC-01's case. |
| 5.11 | stands | A transport is its five coordinates; (F1), (F2) and, by my search, condition 3 of Derivation 11 give one verdict whichever exposure-complete ports are named. |
| 5.12 | stands | The Selected clause names the learner line 266 already calls a selection process; Part 0's summary at draft line 33 was not brought into line (section 7). |
| 5.13 | stands | "Provenance" for "kind" in the Induced clause. |
| 5.14 | stands | The Accidental clause names the clauses instead of kinds. |
| 5.15 | stands | A pointer to the fidelity set. |
| 5.16 | stands | "Unknown" becomes no verdict and no default, which says what the sentence meant. |
| 5.17 | stands | The rule carries out the owner's answer to R5.1 as ruling 1 (a) to (c) and (e) read it and the answer recorded for R5.2; every attack I tried is stopped or sent to the judgment as ruling 1 (c) allows, except the empty-relation edit, which the drafter rightly sends to the owner. |
| 5.18 | stands | The table is an account exactly when the decomposition it encodes is one, which closes FC-06 and agrees with the rule. |
| 5.19 | stands | The sentence no longer gives a positive verdict without the judgment. |
| 5.20 | stands | A never-firing detector meets a whole-contract standard only with a positive tolerance. |
| 5.21 | stands | The balances state question, assignment, contract and witness; they stay an account under the rule provided the masses' value domains include negative values, which "held nonnegative by a component" implies. |
| 5.22 | stands with correction | The example stays an account and the second witness is rightly withdrawn, but the line says the skewness removal "replaces only the skewness component" of a candidate described as having skewness substituted, and its findings field names a question, not a finding. |
| 5.23 | stands | The actions S and T are defined and respect composition, as FC-09 requires. |
| 5.24 | stands | "Into" for "onto". |
| 5.25 | stands | Parts IX and X read "represented" operationally unless a sentence names (R), as the answer recorded for R5.5 says; Part XI's "represented criticism" lies outside the finding (section 4). |
| 5.26 | stands | The three uses of "usable" are kept apart and (K2) is not extended to receipts, as the answer recorded for R5.7 says. |
| 5.27 | stands | A nontrivial use respect is read from draft line 648, and the integration judgment gets line 362's sentence on labels. |
| 5.28 | stands | A pointer only. |
| 5.29 | stands | States the consequence of the answer recorded for R5.6 for newness. |
| 5.30 | stands | The narrowed sufficient condition holds: an added edit with no composite and no factorization is tied by the homomorphism condition to no other edit, so a candidate extends by translating it as the matched pair. |
| 5.31 | stands | Attempt is a fact of the history, an active route of the episode to a candidate or its answer, as the answer recorded for R5.4 says. |
| 5.32 | stands with correction | A creative critical episode is made a complete critical episode, as the owner answered, but "an instance of (G) for s at e" pins the instance to the episode's end, which (EK)'s own Origin at e_c does not, and narrows (EK) without a decision. |
| 5.33 | stands | Three wording repairs in the lineage paragraph. |
| 5.34 | stands | The completion rule's words, as ruling 13 of batch 4 says. |
| 5.35 | stands | One status for the normative relation. |
| 5.36 | stands | One status for the aesthetic relation. |
| 5.37 | stands | A pointer for Exec. |
| 5.38 | stands | The sibling of 5.12 in Part XII. |
| 5.39 | stands | Part XIV's summary names the declared judgment beside fidelity under change. |
| 5.40 | stands with correction | Correct in substance, but it points the contents and challenges of universality at Part XII, while they are defined in Part XIII. |
| 5.41 | stands | The completion rule reaches every verdict, which line 712's last sentence already implied. |
| 5.42 | stands with correction | It lists the resource index among the indices, but the declared inputs still list "the responder's accessible recodings and resources", and the sentence that gives doubly listed items one status leaves this pair out. |
| 5.43 | stands | Attempt, the creative critical episode, active routes and ownership are placed, and unnamed predicates are placed by their definitions. |
| 5.44 | stands | The sibling of 5.18 in Attack A. |
| 5.45 | stands | Attack C refutes a derivation only within its hypotheses. |
| 5.46 | stands with correction | The proof is sound and defines a member's value, but "of the kind the claim names" brings back "kind" in a sense other than an edit-signature class, which FR-02's repair removes elsewhere. |
| 5.47 | stands | Derivation 5's examples are narrowed as the sufficient condition is. |
| 5.48 | stands | The proof says it follows each definition where the order is silent. |
| 5.49 | stands | Derivation 8 carries stated judgments, which give one verdict on recoded data by the clauses 5.27 and 5.32 add. |
| 5.50 | stands | P's edits and the readout are stated as the runs need. |
| 5.51 | stands | The selection step states a limit under which no member survives. |
| 5.52 | stands | It states every conjunct FC-15 and FR-21 name; it leaves unstated the declared contrasts of its active routes and the boundary of ownership, a sibling of FR-21 that the finding does not cover (section 4). |

### 5.01: stands

Checked: old and new words of draft line 33; every other use of "kind" in the draft.

Reason: The one word changes, and the paragraph's sense is the same. The other uses of "kind" that name a provenance are repaired by 5.13, 5.14 and 5.33; one new one is introduced by 5.46 (below).

### 5.02: stands

Checked: draft lines 35 and 801.

Reason: Part 0 now states the limit Derivation 5 states, in the same words, and claims nothing beyond the body. This is option A of R5.9.

### 5.03: stands

Checked: draft lines 45, 51, 614, 626, 708, 712.

Reason: A measure of worth and an objective aesthetics go through the normative relation; a probability of truth, a merit function and a ranking of thinkers are declared inputs, named alike at draft line 712. No definition of the semantics reads any of the five, so no verdict changes, and the change is wording. One could ask why a merit function is not also a claim of worth; nothing in the body decides, and the amendment follows Part XIV.

### 5.04: stands

Checked: draft lines 51, 362, 549, 584, 712, 716.

Reason: Part 0 says, in the theory's voice, that some claims take stated inputs that are neither primitives, indices nor derived, and names the three judgments, as option A of R5.8 says. It adds the resource and time indices, which 5.42 lists. The constitutive conjecture at draft line 37 still says "change-fidelity alone"; read as a claim about transports, which the judgments do not check, it does not contradict the new sentence, and the drafter sends it to the owner.

### 5.05: stands

Checked: draft lines 69, 362, 467.

Reason: The positive verdict on a proof is now conditional on every condition of an account and the judgment, as FR-06 requires. The pointer "(Part VII)" now follows the judgment rather than the example, which a reader may take for a pointer to where the judgment lives (Part V); it is harmless.

### 5.06: stands

Checked: draft lines 71, 614, 708.

Reason: The status agrees with Part XIV.

### 5.07: stands

Checked: draft lines 81, 733 to 744.

Reason: Part 0's summary now names every item Part XV lists.

### 5.08: stands with correction

Checked: the definition against ruling 1 (b) and (e), against the kernel's test as the brief describes it, and against the rest of the same line; every other use of "constrain" in the draft (draft lines 121, 354, 451, 467, 861, 863).

Draft line 121: "replaces the component assigning \(v\) by the relation \(\{z:z_v\in S_v\}\) on that component's footprint, which constrains \(v\) alone"

Reason: The definition is exact, says over which pairs it is taken, and is decidable on a finite organization; it is the kernel's notion of a port a relation depends on. Draft line 863 uses "constrains" of a set of components with its own definition, which does not clash. But a target set is "a proper subset S_v of X_v", which may be empty, and the relation with the empty target set contains no valuation, so by the new definition it constrains no port, and the words "which constrains v alone" become false there (`sk_cb_checks.py`, first claim). The conflict did not exist while "constrains" was undefined; this amendment creates it. The drafter sends it to the owner (section 9, point 2 (b)), but it needs no choice.

What a correct amendment must do: make the parenthesis true under the new definition without changing which edits set a port, for example by writing "which constrains no port other than \(v\)" in place of "which constrains \(v\) alone". Requiring a nonempty target set would change which edits are port-setting, and so the kinds of Part II, and needs a decision.

### 5.09: stands

Checked: draft line 133 and Part III. Reason: a pointer.

### 5.10: stands

Checked: draft lines 133, 137, 138, 150; `cb_downstream_parts.py` (7 claims, all hold); the first condition of downstream as a sibling.

Reason: The parts of the second condition are the edits line 133 reads, and the condition is unknown where every candidate edit is unread, which is line 133's verdict. The first condition (draft line 137) reads its edits through line 133 directly, with the same scope, so no sibling is left.

### 5.11: stands

Checked: draft lines 244, 246, 252, 855 to 863, 878; `cb_exposed_ports.py`; my own search.

Reason: Draft line 246 makes each phi_k the family of port maps, so the maps do not depend on the named exposed ports, and the five coordinates of an identity-composed arrow are the arrow's. I checked the one clause that reads exposed ports besides (F1): condition 3 of Derivation 11 compares the anchors' solutions with and without the assembly background on the exposed ports. Since every exposure-complete designation contains the ports an anchor shares with the background, an assembly constraint reaches the anchor only through ports that every designation contains, and condition 3 gives one verdict for every designation (`sk_cb_checks.py`, an exhaustive search of 4,096 small cases, and the argument just given). So counting the namings as one transport changes no verdict of Derivation 11.

### 5.12: stands

Checked: draft lines 33, 260, 266, 292, 668, 785.

Reason: The clauses read in order now give a learner's retention the provenance line 266 states, which is what FC-03 asks; the final check's sceptic found the hill-climber sentence supports that reading, so no verdict changes against the text's plain intent. Part 0 still describes selection by a condition "the environment enacts" (section 7).

### 5.13: stands

Checked: draft line 266. Reason: one word, same sense.

### 5.14: stands

Checked: draft line 270. Reason: two phrases, same sense.

### 5.15: stands

Checked: draft lines 288, 386. Reason: a pointer to the fidelity set, which is where fidelity at a pair is defined.

### 5.16: stands

Checked: draft lines 311, 714.

Reason: "Unknown" was a role verdict word used of representation. The history of a carrier is not a declared input, so the completion rule does not reach the case, and "no verdict, no default" says what the sentence meant without borrowing a role word.

### 5.17: stands

Checked: the new clause against ruling 1 (a), (b), (c) and (e), the answer recorded for R5.2, every place the draft calls something an account or tests non-circular dependence (draft lines 366, 370, 451, 461, 467, 727, 843, 845), Attacks A and B, FC-02's roles; `cb_nc_rule.py` (20 claims, all hold) and my own script.

Draft line 354: "Every port the query reads is assigned by a component of the assembled candidate"

Reason: The first two requirements are the owner's chosen rule (option 2 of H-01), placed in non-circular dependence on the assembled candidate rather than as a condition on every organization at draft line 111. That placement is a reading the drafter states in section 6 of the amendments file; it changes less than option 2's own location, it leaves FC-02's roles untouched, and ruling 1 asks for the way that changes least, so I accept it. The witness clause reaches every component that constrains a read port on the translated pairs, not only its assigner, which is ruling 1 (a); I put the excluded case (a weak assigner beside a component that fixes y) to the words "and none that constrains such a port", and they exclude it. A component replaced by a relation that fixes y constrains y at the witnessing pair itself, which is one of the translated pairs, so the overwrite is excluded whether or not the component constrained y at the baseline. The chain is left to the judgment with the verdict unsettled until it is stated, which is ruling 1 (c). Ruling 1 (c) also names, as an example of a case the rule may not decide, a component whose relation depends on a read port but removes no solution; under the definition of 5.08 such a component constrains the port, so the rule decides that case by excluding it as a witness. That is consistent with ruling 1 (a), but it is a reading the drafter does not state (section 5). The comparison pair is the unedited pair of the same boundary, which must be in C, as the answer recorded for R5.2 says.

Attacks I added to the drafter's twelve:

- The eliminative schema of draft line 461 (`sk_cb_checks.py`). Where the blocker acts on the coupling ports, as the line describes ("switch those couplings on, replacing whatever blocks them"), the switch-on edit is a witness. Where a blocker holds the effect port itself without assigning it, the rule excludes the edit, though the witness clause before the batch admitted it; such a blocker states the answer "no effect" outright, which the judgment would in any case weigh as a restatement. So the schema survives as the text words it, and the rule adds a cost only for a modelling the text does not describe.
- A query that reads a port no component assigns, such as a setting factor held fixed by the contract (draft line 197): non-circular dependence now fails. The drafter lists this cost.
- An overwrite through the boundary: excluded, since the witness and its comparison pair share the boundary.

Draft line 362: "Every conjunct is a condition on how supplied relations behave under the changes in \(C\), except structural non-restatement within non-circular dependence."

The first requirement reads assignment, which is data of the organization and not a behaviour of relations under change, so this restating sentence (and its twin at draft line 330) is now inexact; the witness clause recorded for R2.9 already read assignment, so the inexactness is older than this batch and widened by it (section 4).

### 5.18: stands

Checked: draft lines 366, 727, 354.

Reason: The sentence now claims only that the table fares as the decomposition does, its assignment and the judgment included, which closes FC-06 and agrees with the rule.

### 5.19: stands

Checked: draft line 374. Reason: no positive verdict without the judgment; FR-06's second sentence is closed.

### 5.20: stands

Checked: draft lines 386 to 390. Reason: with tolerance zero a never-firing detector fails at any pair where the case is present; the sentence now says "with a positive tolerance".

### 5.21: stands

Checked: the rule's three requirements on the stated organization; `cb_nc_rule.py`, which encodes the masses on {-1,0,1,2}; my own check of the domain.

Reason: With each mass assigned by a bound, each reading by its balance, and a calibration that replaces only the bound of b_A, every requirement holds and the calibration witnesses; the readings identify x under it and not without it. The line's first sentence still speaks of "nonnegative masses". If a mass port took only nonnegative values, its bound would be the full relation, would constrain nothing, and could not assign the mass, and non-circular dependence would fail (`sk_cb_checks.py`). The new words "held nonnegative by a component that assigns it" make sense only if the domain is wider, and (I3) at draft line 449 already separates the admitted states from the value domains, so I read the example as the drafter's script does. It stands; the owner may want the domain said.

### 5.22: stands with correction

Checked: the example against the rule, `cb_nc_rule.py`, and the line's own description of the candidate.

Draft line 467: "The full Leibniz expansion with skewness substituted satisfies (F1) and (F2)"

Draft line 467: "which replaces only the skewness component, assigning no port and constraining no port the query reads"

Reason: The example stays an account: the determinant is assigned by the sum, every assigner constrains its port, and removal of skewness witnesses; removal of oddness changes the dimension and so replaces the sum, which assigns the determinant, and is rightly withdrawn as a witness (it already failed the clause recorded for R2.9, a conflict older than this batch). But the witness clause speaks of what the edit replaces in the candidate, and the candidate is the expansion "with skewness substituted", in which the products are written with the skew relation built in; on that description the translated edit replaces the products, not a separate skewness component. The witness holds on either description, since no product assigns or constrains the determinant, so only the words are wrong. The drafter's script models skewness as a separate component, which fits the new words and not the old description. The findings field names "R5.1", a question, and no finding; the format asks for finding ids (here H-01, or the ruling it carries out).

What a correct amendment must do: say only what the witness needs, for example "which replaces no component that assigns or constrains the determinant", or say that the candidate keeps skewness as a component of its own; and name a finding in the findings field.

### 5.23: stands

Checked: draft lines 477, 490. Reason: S and T are now defined as actions of edits respecting composition, which the induction needs. The letters S and T also name next-step maps in the next paragraph and the simulation layer elsewhere; that overloading is older than this batch.

### 5.24: stands

Checked: draft line 488. Reason: a bisimulation's projections need not be onto.

### 5.25: stands

Checked: every use of "represent" in Parts IX, X and XI; the answer recorded for R5.5.

Reason: The sentence binds every listed phrase of Parts IX and X to the operational sense of draft line 264 unless a sentence names (R), and deployment names it, so no claim the text makes under (R) is weakened: newness, the repertoire and the substantive question construction read Deploy, which names (R). Option A asked for this "phrase by phrase"; the amendment lists the phrases in one sentence, which does the same work. Part XI's "retention by represented criticism" and its "criticism that holds the practice as a represented target" (draft line 610) lie outside the Parts the finding names; the second is the defined phrase, the first is a sibling left open (section 4).

### 5.26: stands

Checked: draft lines 530, 536, 538, 540, 664, 718.

Reason: Option A of R5.7: usability by exclusions, (K2) not extended. The exclusions of "this paragraph or the next" are those that line 540 says the verdict reads, so the shared-origin relation still enters where line 540 says it does.

### 5.27: stands

Checked: draft lines 549, 559 to 565, 648.

Reason: "Nontrivial use respect" now means a capability claim with a nonempty, independently specified input domain, which is what draft line 648 calls a nontrivial capability claim; that is option A of R5.6. The sentence on labels is line 362's, said of the integration judgment, as FR-20 requires.

### 5.28: stands

Checked: draft lines 553, 580. Reason: a pointer.

### 5.29: stands

Checked: draft lines 563, 714. Reason: the consequence option A of R5.6 names, in the completion rule's words.

### 5.30: stands

Checked: the narrowed condition by my own argument; `cb_inert_isolated.py` (6 claims, all hold); the four cases of the final check's sceptic.

Reason: If the added edit composes with no edit but the identity and is the composite of no two non-identity edits, the homomorphism condition of (F2) says nothing about its translation beyond tau(1)=1, so a candidate on the smaller contract extends by translating the added edit as the matched one; the solutions of every anchor set (components outside the declared background, with the subnetwork background) and of the whole are those of the matched pair, so (F1), (F2) and (A) hold at the added pair. The replacement of "its active components" by "its components outside its declared background" is exactly the set the anchors are drawn from (draft line 246). The narrowing is stronger than needed under one reading of the domain of tau, as section 6 of the amendments file says; inertness stays defined through the candidates, so no verdict changes.

### 5.31: stands

Checked: draft lines 508, 574 to 576, 718, 843.

Reason: The base is a fact of the history: an active route of the episode from a represented input carrying c to a candidate for p or its answer. "Nothing more is meant" carries out option A of R5.4. A consequence the ledger does not state: an active route is read under declared contrasts, a declared input (draft line 712), so every (G) verdict now reads them (section 5).

### 5.32: stands with correction

Checked: the definition against the owner's answer to R5.3, against (EK) (draft lines 601 to 604), against Derivation 10, and by a timeline in `sk_cb_checks.py`.

Draft line 584: "which contains an instance of (G) for \(s\) at \(e\) connected to its inquiry"

Draft line 603: "\land\operatorname{Origin}(s,c,p_c,h,e_c)"

Draft line 602: "\xi\prec_h\xi'\preceq_h e\land e_c\preceq_h e"

Reason: The amendment makes a creative critical episode a complete critical episode with an instance of (G), as the owner answered, gives the predicate its arguments, and adds line 362's sentence on labels to the difficulty judgment. But "an instance of (G) for s at e" reads as Origin(s,c',p',h,e), with the episode's end as the delimiter. (EK) itself takes its instance of (G) at e_c, which may come before e, and the later text said only that the episode "contains" an instance. The pin is not harmless: (New) at e reads the repertoire before e, so a content constructed at e_c and deployed at a state before e is not new at e. On a history where c is built at e_c, deployed at xi' with e_c before xi' before e, and no other content originates at e, (EK)'s own conjunct Origin(s,c,p,h,e_c) holds while no instance of (G) at e exists, so the amended text makes (EK) fail where the plain reading of "contains an instance of (G)" lets it hold (`sk_cb_checks.py`, last three claims). This narrows what the theory claims about created knowledge, and neither the owner's words nor a recorded answer decide the delimiter. In Derivation 10 the conclusion survives only if the deploying state is e itself, which the paragraph does not say. The connection of the instance to the inquiry stays undefined; the drafter sends it to the owner (section 6 of this file on whether that is right).

What a correct amendment must do: let the instance of (G) lie anywhere within the episode, for example "which contains an instance of (G) for \(s\) delimited at some \(e'\preceq_h e\) within the episode, connected to its inquiry", so that (EK)'s Origin at e_c can be that instance.

### 5.33: stands

Checked: draft line 610 against Parts IV and XII. Reason: "incomplete" becomes no verdict and no default, "layer by layer" becomes "boundary by boundary", and Part IV's clauses replace its kinds; same sense.

### 5.34: stands

Checked: draft lines 612, 714. Reason: the completion rule's words, ruling 13 of batch 4.

### 5.35: stands

Checked: draft lines 614, 708. Reason: one status for the normative relation.

### 5.36: stands

Checked: draft lines 626, 708. Reason: as 5.35.

### 5.37: stands

Checked: draft lines 640 to 642, 707. Reason: a pointer to where Exec is supplied.

### 5.38: stands

Checked: draft lines 260, 266, 668. Reason: the sibling of 5.12, in the same words.

### 5.39: stands

Checked: draft lines 51, 710. Reason: Part XIV's summary names the judgment; option A of R5.8.

### 5.40: stands with correction

Checked: draft lines 45, 687, 712.

Draft line 712: "the explanatory contents and advanceable challenges of a universality claim, specified independently of the candidate (Part XII)"

Reason: Naming the contents and challenges closes FR-16, and the worth items match Part 0. But universality is defined in Part XIII (draft line 687), not Part XII, so the pointer that now closes the group is wrong for its last member.

What a correct amendment must do: point the universality items at Part XIII, for example "(Parts XII, XIII)".

### 5.41: stands

Checked: draft lines 712, 714, 311. Reason: the completion rule now reads every verdict, as FR-17 requires; the last sentence of line 712 already supported this reading, so no verdict changes against the plain intent.

### 5.42: stands with correction

Checked: draft lines 500, 524, 670, 712, 716.

Draft line 712: "the responder's accessible recodings and resources"

Reason: The time and resource indices are now listed, and the sentence on items listed in both classes covers boundary, continuity, participant setting and scope. But the resource index of a reason-use claim (draft line 524: "Reason use is indexed by the responder's resources") is what the declared inputs list as the responder's resources, so the amendment creates a new doubly listed item and its sentence on one status leaves it out. FR-05 asks to say, for every item listed in both classes, whether it is one thing.

What a correct amendment must do: name the responder's resources in the sentence that gives doubly listed items one status, as the resource index of a reason-use claim, or say that they are different things.

### 5.43: stands

Checked: every predicate of Parts II to XIII against the amended order; Derivation 6.

Reason: Attempt, the creative critical episode, active routes and ownership are placed; provenance reads the episodes, builders and populations its clauses name; the rest are placed by their definitions, and the order is still well founded (provenance reads episodes and construction witnesses, which read (E), which reads no provenance).

### 5.44: stands

Checked: draft lines 366, 727. Reason: the sibling of 5.18.

### 5.45: stands

Checked: draft lines 731, 744, 752 to 777.

Reason: A case outside a derivation's hypotheses cannot refute it, and the attack now says so. The narrowing of the attack's reach is the case FR-19 shows broken, so it needs no decision.

### 5.46: stands with correction

Checked: the new proof against the claim (draft line 783), draft lines 115, 317 to 321, the corollary (draft line 787) and Attack D.

Draft line 785: "A member \(t'\) of the kind the claim names"

Reason: The proof no longer says relations are supplied pair by pair, defines a member's value as the expectation it gives (which the corollary and Attack D read consistently), and rests on the survivor the claim names, which is all the claim needs. But "of the kind the claim names" uses "kind" for "such as", in the very derivation set beside the definition of kinds, which FR-02's repair (5.01, 5.13, 5.14, 5.33) keeps for edit-signature classes.

What a correct amendment must do: write "A member \(t'\) such as the claim names" or "A member \(t'\) as in the claim".

### 5.47: stands

Checked: draft line 803 against 5.30. Reason: both examples now meet the narrowed condition. "Either" reads as "each"; it is awkward but not ambiguous.

### 5.48: stands

Checked: draft line 811 with 5.43. Reason: the proof says what the final check's sceptic found it does.

### 5.49: stands

Checked: draft lines 362, 549, 584, 825.

Reason: Each of the three declared judgments now carries the sentence that a judgment telling recoded data apart is not that judgment, so a stated judgment gives one verdict on recoded data and the proof's new clause follows from the text.

### 5.50: stands

Checked: draft line 835; `cb_episode_runs.py` (5 claims, all hold); draft lines 839 to 845.

Reason: Velocity edits change a continuity rule from their step on or the initial state at the first step, and the occupancy is a readout an occlusion replaces, which is the reading the final check's sceptic found the runs need. The swap edit's replacement is still unstated, which is older than this batch and reads no conclusion.

### 5.51: stands

Checked: the selection step by hand. Reason: A member whose last occupancy is a fixed function of the earlier occupancies must fit steps one and two in both runs, where they are equal, and so gives one last occupancy for two runs that differ there; no member survives.

### 5.52: stands

Checked: the paragraph against (G), (New), Build, (R), the complete and creative critical episode, Deploy, (P) and (EK), conjunct by conjunct, and against FC-15 and FR-21 as the final check's sceptic corrected them.

Reason: Each conjunct the corrected findings name is now stated: Attempt, the recoding clause of (New), the four parts of a complete critical episode with the difficulty judgment, the connection of (G) to the inquiry on all three readings the drafter sets out, the declared use task, the retained capability with its input domain, and the integration judgment; the carrier's contract is C_q. Two things are left. First, the new Attempt hypothesis and the older (P) and ProducesVia hypotheses each assert an active route, which is read under declared contrasts (a declared input), and Build asserts ownership, which reads the declared boundary and resource contract; the paragraph states none of these. On the standard the final check applied to FR-21, the conclusions are then unsettled; on the reading that "an active route runs" asserts activeness under some stated contrasts, they hold. The (P) part is older than this batch, and neither finding names these inputs, so I record a sibling left open, not a fault of this amendment. Second, with 5.32 as drafted, (EK) holds here only if the deploying state is e itself; correcting 5.32 removes that.

## 3. Derivations and attacks

| Derivation or attack | The drafter's status | Result | Counterexample or reason | Script |
|---|---|---|---|---|
| Derivation 1 | holds as stated | confirmed | Not touched; Attack C is now bound to its hypotheses. | none |
| Derivation 2 | holds as stated | confirmed | Not touched; Attack C is now bound to its hypotheses. | none |
| Derivation 3 | holds as stated | confirmed | The proof rests on the survivor the claim names; retention reads only H, so it cannot separate two retained members that agree on H. Only the word "kind" is faulted (5.46). | none |
| Derivation 5 | holds as stated | confirmed | A claim of possibility; the narrowed sufficient condition holds by the argument under 5.30, and both examples meet it. | `cb_inert_isolated.py` |
| Derivation 6 | holds as stated | confirmed | Every predicate is placed by the order or by its definition, and the proof says it follows both; Attempt rests on histories and active routes, and "represented" in Build is operational. | none |
| Derivation 8 | holds as stated | confirmed | Each stated judgment gives one verdict on recoded data by its own clause (draft lines 362, 549, 584). | none |
| Derivation 10 | holds with a hypothesis the amended text states | could not decide | The runs, the selection step and every conjunct FC-15 and FR-21 name hold; but the paragraph states no declared contrasts for its active routes and no boundary for Build's ownership, which on the final check's own standard for FR-21 leaves (G) and (EK) unsettled, and with 5.32 as drafted (EK) needs the deploying state to be e itself. | `cb_episode_runs.py`, `sk_cb_checks.py` |
| Derivation 11 | holds as stated | confirmed | The identity law holds as an equality of five-tuples, and condition 3 gives one verdict for every exposure-complete designation (4,096 cases and the argument under 5.11). | `cb_exposed_ports.py`, `sk_cb_checks.py` |
| Attack A | holds as stated | confirmed | The overwritten answer fails by the rule or by the judgment; the empty-relation edit passes the computable part but needs a false restatement judgment to make a counterexample, as before the batch. | `cb_nc_rule.py` |
| Attack B | holds with a hypothesis the amended text states | confirmed | The rule exposes genuine accounts whose only contrast also replaces a reader of a read port, or with an unassigned read port; the eliminative schema of draft line 461 survives as it is worded. | `cb_nc_rule.py`, `sk_cb_checks.py` |
| Attack C | holds as stated | confirmed | A case refutes a derivation only within its hypotheses. | none |
| Attack D | holds as stated | confirmed | Part XV unchanged; Derivation 3's proof sound. | none |
| Attack E | holds as stated | confirmed | Inertness is still defined through the candidates; only the sufficient condition and its examples narrow. | `cb_inert_isolated.py` |
| Attack F | holds as stated | confirmed | Not touched. | none |
| The rule of R5.1 | holds with a hypothesis the amended text states | confirmed | It stops the preset, its unassigned and tautological-bridge variants and the weak assigner by computable conditions, leaves the chain to the judgment, and does not stop the empty-relation edit, as the drafter says. | `cb_nc_rule.py`, `sk_cb_checks.py` |

The drafter's scripts encode the amended definitions. `cb_nc_rule.py` encodes "constrains" exactly as draft line 121 states it and the witness clause as draft line 354 states it, on self-checks only; it models skewness as a separate component, which fits amendment 5.22's words but not the line's description of the candidate (section 2, 5.22). `cb_inert_isolated.py` uses one port on each side, where (F1) and (F2) coincide; it is narrower than the text but my argument under 5.30 does not depend on it. `cb_episode_runs.py` encodes P's edits as amendment 5.50 states them. `cb_exposed_ports.py` checks one small case only; my search covers condition 3, which it does not.

## 4. Conflicts with the unchanged text

Conflicts this batch creates:

1. Draft line 121, within itself (amendment 5.08): the empty target set makes "which constrains v alone" false.
2. Draft line 584 against (EK) at draft lines 601 to 603 (amendment 5.32): the instance of (G) is pinned to e, while (EK) takes its Origin at e_c.
3. Draft line 712 against draft line 716 (amendment 5.42): the responder's resources and the resource index are listed in both classes, and the sentence on one status does not cover them.
4. Draft line 712 (amendment 5.40): universality pointed at Part XII; it is Part XIII.
5. Draft line 785 (amendment 5.46): "kind" used outside its edit-signature sense.
6. Draft line 467 (amendment 5.22): a skewness component named in a candidate described as having skewness substituted.

Conflicts older than this batch, widened or left by it:

7. Draft lines 330 and 362 say every conjunct of (E) is a condition on how supplied relations behave under change, except the judgment; the witness clause recorded for R2.9 already read assignment, and the first requirement of amendment 5.17 reads assignment alone.

Draft line 330: "each, except structural non-restatement within non-circular dependence, a condition on supplied relations under the changes in \(C\)"

8. Draft line 33 describes selection by a condition "the environment enacts", narrower than the Selected clause after amendment 5.12 (section 7).

Draft line 33: "retained from varying candidates by a condition the environment enacts on a history of encountered changes"

### Sibling clauses left open

- Draft line 843 (Derivation 10): the hypotheses assert active routes (Attempt, (P), ProducesVia) without the declared contrasts under which an active route is read, and an owned subhistory without the declared boundary and resource contract of ownership. The case is the one FR-21 shows for the use task: a declared input the conclusion reads is not stated. The (P) part is older than this batch; the Attempt part comes with amendment 5.52.

Draft line 712: "the contrasts under which an active route is read (Part IX)"

- Draft line 610 (Part XI): "retention by represented criticism" uses "represented" outside Parts IX and X, which amendment 5.25 covers; the sense of draft line 264 plainly works there, but the text does not say so.
- Draft line 264 (the Constructed clause): the determined repair for FC-04 asked that the clause say that the organization a transport targets is fixed by the definition of a target at draft line 288; no amendment does so (section 6).

Draft line 264: "or the organization it targets, is available as a represented target"

## 5. Changes in what the theory claims without a decision

- Amendment 5.32 pins the instance of (G) in a creative critical episode to the episode's delimiter e, which narrows (EK) (section 2). The decision field names R5.3, but the owner's answer to R5.3 says that a creative critical episode is a complete one; it says nothing of where its instance of (G) is delimited, and no recorded answer does.
- Amendment 5.17 decides by exclusion a case that ruling 1 (c) gives as an example of one the rule may not decide: a component whose relation depends on a read port but removes no solution constrains that port by the definition of 5.08, so a witness that replaces it is excluded. This is consistent with ruling 1 (a) and with the owner's choice of a machine-checkable rule, so I do not count it as a fault; the drafter's section 6 should state it as a choice of reading.

No amendment marked "wording" changes a verdict outside the case its finding shows broken, by my checks.

### Answers left to the recommendation

- R5.2 (option 1). Nothing against it found. The balances and the skew-symmetric example now state the unedited pair in their contracts, and Derivation 10's baseline pair is in its contract by draft line 191.
- R5.4 (option A). A consequence the ledger does not state: Attempt now reads an active route, and an active route is read under declared contrasts, a declared input (draft line 712), so every verdict of (G) depends on stated contrasts and is unsettled without them; Derivation 10 states none.
- R5.5 (option A). Part XI's "represented criticism" (draft line 610) and Part XIII's uses lie outside the sentence of amendment 5.25; nothing in the owner's text points to (R) for them.
- R5.6 (option A). The owner's words on R5.3, "relative to what the LLM already knows", may sit closer to option B (every content the reasoner held before the episode) than the record says: under option A a content the reasoner held but could not deploy, for want of a faithful directed transport, an integration judgment or a nontrivial use task, does not block newness, so something the reasoner "already knew" in the ordinary sense can count as new. The ledger states that option A agrees with the owner's words and does not state this consequence.
- R5.7 (option A). A consequence not stated: the evaluator provenance of a receipt is a declared input (draft line 712), but under option A no usability verdict reads it, since a receipt is usable unless an exclusion of draft lines 536 and 538 applies.
- R5.8 (option A). The constitutive conjecture at draft line 37 still says transports are checked "by change-fidelity alone" beside Part 0's new sentence on judgments; on the reading that the judgments check accounts and not transports, the two agree. The drafter sends it to the owner.
- R5.9 (option A). Nothing found.

## 6. The table of outcomes

Every finding of the batch appears in section 5 of the amendments file. These outcomes are wrong or incomplete:

- FC-04: recorded as "does not stand" with no amendment. The final check's sceptic found that it does not stand as a defect, but the determined repair W5.4 asks that the Constructed clause say that the definition of a target fixes which organization a transport targets. No amendment does so. The outcome should be an amendment of draft line 264 (a pointer to draft line 288), or the table should say why the determined repair was not drafted.
- FR-13, "what 'connected to its inquiry' requires" and "the creative-episode class of draft line 720": recorded as open, needing the owner. Ruling 2 of the closing batch says that every point of the final check that needs a choice gets the recommended answer and a ledger row, and that none is left open except FC-02; the answer to R5.3 asks the drafter to say what connects the instance of (G) to the inquiry "by what the text's own definitions already supply if they supply it". The drafter found three candidates and recommends one, but did not draft it. Either the recommended option should be drafted and recorded as left to the recommendation, as ruling 2 asks, or the table should say why ruling 2 does not reach these two points. As it stands, the predicate (EK) reads is still not fully defined, so the serious finding FR-13 is closed only in part.
- "The empty target set in 'sets'": recorded as open, needing the owner. It is a conflict amendment 5.08 creates in its own line, and a wording repair closes it (section 2, 5.08).
- FR-05: "the doubly listed indices have one status" is not true of the responder's resources (5.42).
- Ruling 1 (d): the row names draft lines 366, 370, 451, 467, 727 and Derivation 10. The eliminative schema of draft line 461 ("An account is faithful when ...") and draft line 845 ("Neither is an account on that contract") were not named; both survive the rule (section 2, 5.17), so only the row is incomplete.
- Amendment 5.22's findings field names R5.1, which is not a finding.
- FC-02: "no change needed" with the reason that the rule is confined to non-circular dependence and does not reach roles. The reason holds: roles read edits and solutions, and no role clause reads the new requirements.
- Ruling 3: "no change needed". The reason holds: newness reads the reasoner's own repertoire (draft lines 559 to 565).

## 7. The sentences that restate the batch

- Part 0, draft line 33: selection is described as retention "by a condition the environment enacts", while the Selected clause now admits a learner of the system that represents neither the candidates nor the condition (amendments 5.12, 5.38). Amendment 5.01 rewrites this very line and leaves the phrase. Missed.
- Part 0, draft line 51: agrees with the body after amendment 5.04, with the reservation on the responder's resources (5.42).
- Part 0, draft line 37: see section 5, R5.8; sent to the owner.
- Part V, draft lines 330 and 362: inexact after amendment 5.17 (section 4, item 7). Missed.
- Part XIV, draft lines 710, 712, 714, 716, 718: agree with the body, except the pointer of 5.40 and the double listing of 5.42; the membership of the creative-episode class at draft line 720 reads "a critical episode", not a creative critical episode, and the drafter sends that to the owner (section 6 on ruling 2).
- Part XV, draft lines 727 and 731: agree with the body.
- Part 0, draft line 81: agrees with Part XV.

Section 9 of the amendments file: point 1 (ruling 3) is rightly a note and not a question. Point 2 (a), the empty-relation edit, is rightly a new question, since closing it adds a condition to the witness. Point 2 (b), the empty target set, should not go to the owner: it is a wording conflict amendment 5.08 creates (section 2). Point 2 (c) is a fair statement of costs. Points 3 and 4 should, by ruling 2, have been drafted on the recommended answer and recorded, not sent back (section 6). Point 5 is rightly sent. Missing from it: the pin of 5.32, if it is kept; the consequence for R5.6 named in section 5; and the reading by which the rule decides the case ruling 1 (c) gives as undecided.

## 8. What this check did not cover

- No candidate with a nontrivial transport was modelled against the rule of R5.1; every case, the drafter's and mine, is a self-check. The clause "ceases to be determined in the claimed way" was not modelled.
- Derivation 10's S1, Q and the extended contract were checked against the rule by hand only; whether the extended contract holds the unedited pair of each boundary was taken from draft line 191.
- The skew-symmetric example was not encoded with skewness substituted into the products; the verdict on 5.22 rests on reading.
- The narrowed inert condition (5.30) was checked by argument and by the drafter's one-port family, not by a search over organizations with several components on each side.
- The eleven final-check points no sceptic judged were put to the draft by reading; none was found not to stand.
- The scripts of batches 1 to 4 and of the final check were not re-run; the harness was not read or run; no literature was consulted and no outside service was used.

## 9. Re-check after the repair round

In this section "the draft" is the candidate draft I built after the repair round with `scripts/build_revision_draft.py` from the later text and the amendment files of batches 1 to 4 and of this batch, at `.superpowers/audit/2026-12-10-revision/revision/closing_batch/candidate_recheck/cfs_revision_draft.md` (232 amendments applied, 883 lines); every draft line below is a line of that file. Compared word by word with the candidate the first sceptic judged (`candidate_sceptic/`), it differs in exactly sixteen lines of the body (draft lines 33, 121, 264, 330, 354, 362, 467, 584, 610, 675, 712, 716, 720, 729, 785 and 843), and each difference is the one an amendment of the repair round shows; nothing else moved. I read the whole draft in order, the amendments file in full (its repair round, sections 4 to 11 and the twelve new amendments 5.53 to 5.64), the ledger's rows R5.10 to R5.13, and ran every script of the batch: the drafter's five and the first sceptic's `sk_cb_checks.py` all exit 0 (the last three claims of `sk_cb_checks.py` are about 5.32 as first drafted and stay true of that wording). I wrote one script, `scripts/sceptic/sk_cb_recheck.py` (13 claims, all hold, exit 0, under a second): it checks the corrected words of 5.08 on every proper target set of small domains, the first sceptic's timeline and an exhaustive search of 420 orders of states against the corrected words of draft line 584, the dependence of (New) on a prior content's unstated deployment inputs, a translation that is many-to-one on edits against the rule of draft line 354, and that (F2) carries the condition of R5.10 from target to candidate. Its searches are evidence, not proofs.

Two results below are new: Derivation 10 still leaves one declared input of (New) unstated (item 8), and the new sentence at Attack B speaks of pairs of the contract where the rule reads translated pairs (item 36, minor).

| Item | First verdict | After the repair | Reason in one sentence |
|---|---|---|---|
| 1. Amendment 5.08 | stands with correction | repaired | The setting relation now "constrains no port other than v", true for every target set, the empty one included, and which edits set a port is unchanged. |
| 2. Amendment 5.22 | stands with correction | repaired | The line says only that removal of skewness replaces no component that assigns or constrains the determinant, true on either description of the candidate, and its findings field names H-01. |
| 3. Amendment 5.32 | stands with correction | repaired | The instance of (G) may be delimited anywhere within the episode, so (EK)'s own Origin at e_c can be it and the pin that narrowed (EK) is gone. |
| 4. Amendment 5.40 | stands with correction | repaired | The universality items now point to Parts XII and XIII. |
| 5. Amendment 5.42 | stands with correction | repaired | The sentence that gives doubly listed items one status now names the responder's resources as the resource index of a reason-use claim. |
| 6. Amendment 5.46 | stands with correction | repaired | "Such as the claim names" replaces "of the kind the claim names", so "kind" keeps its edit-signature sense. |
| 7. Amendment 5.17 as corrected under ruling 17 | stands | repaired | The rule now reads the ports of the assembled candidate and the translated edit, and a translation that is many-to-one on edits gives one verdict for the edits it merges. |
| 8. Derivation 10 | could not decide | repaired | The contrasts of its active routes, the boundary, continuity and resource contract of ownership and the delimiter of its instance of (G) are now stated and the deploying state need not be e, but one declared input of (New), the deployment inputs of the prior contents, is still unstated (open, item 8 below). |
| 9. Conflict: draft line 121 within itself | conflict | repaired | As item 1. |
| 10. Conflict: draft line 584 against (EK) | conflict | repaired | As item 3. |
| 11. Conflict: draft line 712 against draft line 716 | conflict | repaired | As item 5. |
| 12. Conflict: draft line 712, universality pointed at Part XII | conflict | repaired | As item 4. |
| 13. Conflict: draft line 785, "kind" | conflict | repaired | As item 6. |
| 14. Conflict: draft line 467, a skewness component | conflict | repaired | As item 2. |
| 15. Conflict: draft lines 330 and 362 | conflict | repaired | Amendments 5.55 and 5.57 say that non-circular dependence also reads which component assigns each port, which makes both sentences true of the rule. |
| 16. Conflict: draft line 33 | conflict | repaired | Amendment 5.53 names the learner beside the environment, in the Selected clause's own words. |
| 17. Sibling: draft line 843, active routes and ownership | left open | repaired | Amendment 5.64 states the contrasts and the boundary, continuity and resource contract, as ruling 13 asks. |
| 18. Sibling: draft line 610, "represented criticism" | left open | repaired | Amendment 5.59 gives it the sense of a represented target, and 5.60 points Part XIII's one use to its definition. |
| 19. Sibling: draft line 264, the target of a transport | left open | repaired | Amendment 5.54 points the Constructed clause to the definition of a target, the determined repair W5.4. |
| 20. Change without an answer: the pin of 5.32 | change without decision | repaired | The pin is withdrawn (ruling 6). |
| 21. Change without an answer: 5.17 decides by exclusion the example of ruling 1 (c) | stated as a reading | repaired | Section 6 (iv) and section 9, point 6 of the amendments file now state it as a reading the owner can reverse, as ruling 11 asks. |
| 22. Table: FC-04 | wrong | repaired | The row reads "amended" by 5.54. |
| 23. Table: FR-13's two open rows | wrong | repaired | Both are amended, by 5.58 (R5.11) and 5.61 (R5.12), and recorded in the ledger as left to the recommendation. |
| 24. Table: the empty target set | wrong | repaired | The row is a wording repair by 5.08 and the point has left section 9. |
| 25. Table: FR-05 | wrong | repaired | The row is now true of the responder's resources. |
| 26. Table: ruling 1 (d) | incomplete | repaired | The row now names draft lines 461 and 845 with the reason each survives the rule. |
| 27. Table: 5.22's findings field | wrong | repaired | It names H-01. |
| 28. Restating sentence: draft line 33 | missed | repaired | As item 16. |
| 29. Restating sentences: draft lines 330 and 362 | missed | repaired | As item 15. |
| 30. What is sent back to the owner (section 9 of the amendments file) | incomplete | repaired | It holds no open question, and it records ruling 3's note, R5.10 to R5.13 with their options, the placement of the rule and ruling 11's reading, the costs of the rule and ruling 16's three consequences. |
| 31. New question R5.10, amendments 5.56 and 5.63 | not judged | repaired | Option 1 is drafted and no more, the gloss on "ceases to be determined" gives one case without narrowing, no example, derivation or attack needs a contrast with no solution, and the cost is named at Attack B. |
| 32. New question R5.11, amendment 5.58 | not judged | repaired | Candidate (a) is drafted, and wherever (EK)'s Origin at e_c lies within the episode it adds nothing to (EK)'s own conjuncts. |
| 33. New question R5.12, amendment 5.61 | not judged | repaired | The class reads a creative critical episode, and the cost is stated in section 9, point 4. |
| 34. New question R5.13, no amendment | rightly sent to the owner | repaired | Ruling 10's answer is recorded in section 9, point 5, with its options, and the reading holds: item (ii) speaks of transports, which the stated judgments do not check. |
| 35. Ruling 12, amendment 5.62 | not judged | repaired | Attack B names the three kinds of genuine account the rule refuses and what the first must add; see item 36 for one imprecision. |
| 36. New: the pairs named in amendment 5.62 | not judged | new fault, minor | Minor: Attack B says "at no pair of the contract" where the rule reads the translated pairs (τ(a'),σ(b')), which differ wherever the transport is not the identity. |

### 1. Amendment 5.08

Checked: draft line 121 against the first sceptic's case; every proper subset, the empty one included, of domains of two and three values with up to two further ports (`sk_cb_recheck.py`, first two claims).

Draft line 121: "which constrains no port other than \(v\)"

Reason: With the empty target set the relation contains no valuation and constrains no port, so the words are true; with a nonempty target set it constrains v and nothing else. Which edits set a port is not changed, as ruling 5 requires, and the empty target set has left section 9 of the amendments file.

### 2. Amendment 5.22

Checked: draft line 467 on both descriptions of the candidate (skewness substituted into the products, and skewness as a component of its own); the drafter's item 23 of `cb_nc_rule.py`; the findings field.

Draft line 467: "which replaces no component that assigns or constrains the determinant"

Reason: On the line's own description the removal of skewness replaces products, none of which has the determinant in its footprint, so the words are true there and on the other description; nothing else in the line changed. The findings field names H-01.

### 3. Amendment 5.32

Checked: draft line 584 against (EK) at draft lines 601 to 604 and against Derivation 10; the first sceptic's timeline and an exhaustive search of 420 orders of the episode's start, e_c, the deploying state and e within seven states (`sk_cb_recheck.py`).

Draft line 584: "which contains an instance of (G) for \(s\) delimited at some \(e'\preceq_h e\) within the episode, connected to its inquiry"

Reason: On the first sceptic's history (c built at e_c, deployed before e) the instance at e_c is an instance within the episode, so (EK) holds where the plain reading of "contains an instance of (G)" lets it hold. "Within the episode" asks no more than "contains" did. Derivation 10 now states that its instance, delimited at e_c, lies within the episode, and no longer needs the deploying state to be e.

### 4. Amendment 5.40

Checked: draft lines 687 and 712.

Draft line 712: "specified independently of the candidate (Parts XII, XIII)"

Reason: The group names capability and achievement items of Part XII and universality items of Part XIII, and the pointer now names both.

### 5. Amendment 5.42

Checked: draft lines 500, 524, 712 and 716; every item named both among the declared inputs and among the indices.

Draft line 716: "the responder's resources that they name are the resource index of a reason-use claim"

Reason: Boundary, continuity, participant setting, the responder's resources and a contract's scope are each given one status. The declared input is "the responder's accessible recodings and resources"; the recodings are not an index, so only the resources needed the sentence. The resource contract of an attribution (Part XII) is a declared input and is not listed as an index, so it is not doubly listed.

### 6. Amendment 5.46

Checked: draft line 785 against the claim at draft line 783 and every other use of "kind" in Parts IV and XVI.

Draft line 785: "A member \(t'\) such as the claim names"

Reason: The word "kind" is gone from the proof, which is otherwise unchanged.

### 7. Amendment 5.17 as corrected under ruling 17

Checked: draft line 354 word by word against the first sceptic's candidate; the drafter's cases 18 to 22 of `cb_nc_rule.py`; a translation that sends two target edits to one candidate edit (`sk_cb_recheck.py`).

Reason: The two requirements now name the ports of the assembled candidate that the query reads there and the translated pairs, and the witness clause reads the translated edit τ(a), which is what the drafter's translated cases need. With τ many-to-one on edits, (F2) holds, both requirements hold on the translated pairs, and the two target edits are witnesses together, since the rule reads only their common translation. The word "there" in "that the query reads there" has as its antecedent the assembled candidate; it is awkward, not ambiguous. Which ports a reading "reads" is not defined in the text; on a finite organization it is decidable as the ports on which the induced reading depends, which is the sense every script uses, and the first sceptic did not fault it.

### 8. Derivation 10

Checked: draft line 843 clause by clause against (G), (New), Build, Ownership, (R), Deploy, the complete and the creative critical episode, (P), ProducesVia and (EK) (draft lines 549 to 608); every declared input of draft line 712 and every index of draft line 716, one by one, as ruling 13 asks; `cb_episode_runs.py`.

Draft line 843: "each active route named below is read under declared contrasts"

Reason: The first sceptic's two objections are answered. The boundary, continuity and resource contract of s and the participant setting are declared, the subhistory runs inside them, so Build's ownership has its inputs; the routes of Attempt, (P) and ProducesVia all run through q's representation of c and are read under contrasts that vary it; the instance of (G) is delimited at e_c ⪯ e within the episode, which meets the corrected draft line 584 without fixing the deploying state. Of the inputs of draft line 712, I found stated: the obligations with their occasions, the restatement judgment, boundary, continuity and resource contract, the map class (draft line 837), the interpretation, the participant setting, the contrasts, the use task, the integration judgment, the recognized-difficulty judgment, the input domain, the scope of the extended contract, and the grain; the rest are read by no conclusion of the paragraph, as the drafter's list in section 4 says. One input the drafter's list does not consider is read: under amendment 5.29, newness reads the deployment of the prior contents.

Draft line 563: "A verdict of newness reads the deployment of the prior contents, their use tasks and integration judgments included"

Draft line 843: "If, besides, no content of the repertoire of \(s\) before \(e_c\) is carried onto \(c\) by a structure-preserving recoding at the episode's grain"

Whether a content s held before e_c is in that repertoire depends on its use task and integration judgment. If s held, before e_c, a recoding of c whose transport is faithful and directed and whose use task and judgment are not stated, (New) at e_c is unsettled by the completion rule (`sk_cb_recheck.py`, two claims), and the paragraph's hypothesis about the repertoire is unsettled with it. The paragraph states neither those inputs nor that s held no such content. This is the case FR-21 shows for the use task of c, now for the prior contents, so on the standard the final check applied the conclusions (G) and (EK) are unsettled until it is stated. I count the first sceptic's objection repaired and report this as a new open point. It needs no decision: writing "no content that \(s\) held before \(e_c\)" in place of "no content of the repertoire of \(s\) before \(e_c\)" makes the hypothesis settled under every way of supplying those inputs, since deployment requires that s hold the representation (draft line 549). The states ξ ≺ ξ' ⪯ e of (EK) are still not named; the final check's sceptic found that the order of states is not part of FC-15, and I do not count it.

### 9 to 14. Conflicts this batch created

Checked: as items 1 to 6, whose lines they are.

Reason: Each conflict was the fault of an amendment repaired above, and the conflicting words are gone from the draft.

### 15. Conflict: draft lines 330 and 362

Checked: both lines against draft lines 111 and 354.

Draft line 330: "and non-circular dependence also a condition on which component assigns each port (Part II)"

Reason: The first requirement of draft line 354 reads assignment alone, the second and the witness read assignment and relations, and the condition of R5.10 reads relations. Both sentences now say that non-circular dependence, besides being a condition on supplied relations, reads which component assigns each port, and draft line 362 adds that assignment is part of the organization's data, which draft line 111 says. No condition changes; the sentences are exact.

### 16. Conflict: draft line 33

Checked: draft line 33 against the Selected clause (draft line 260) and draft line 668.

Draft line 33: "by a condition that the environment, or a learner of the system that represents neither the candidates nor the condition, enacts"

Reason: Part 0 now names the same enactors as Part IV and Part XII, in the same words; nothing else in the paragraph changed.

### 17. Sibling: draft line 843

Checked: as item 8.

Reason: The contrasts and the inputs of ownership are stated; the remaining gap is the other one item 8 describes.

### 18. Sibling: draft line 610

Checked: every use of "represent" in Parts XI and XIII.

Draft line 610: "retention by represented criticism, criticism that holds the practice as a represented target (Part IV, Constructed)"

Reason: The phrase is now the defined one. The same sentence goes on to say that "a member of its history represents the practice", and the Selected clause says that no member of the history represents t; read in the sense of a represented target, as draft line 272 reads the difference between the provenances, the two agree, and nothing makes them read (R). Part XIII's one use (draft line 675) points to its definition. The decision fields differ (5.59 names R5.5, 5.60 says wording); 5.60 adds a pointer to a phrase that was already defined, so "wording" is right for it.

### 19. Sibling: draft line 264

Checked: draft lines 264, 288 and 293, and Derivation 10's constructed provenance of r.

Draft line 264: "or the organization it targets (Targets, below)"

Reason: The pointer sends the reader to the definition of a target, an organization outside the carrier, which is the reading on which Derivation 10's constructed provenance holds and the reading the final check's sceptic found the text already gives. FC-04's row now reads "amended".

### 20. Change without an answer: the pin of 5.32

Checked: as item 3.

Reason: The pin is withdrawn; the corrected words ask what "contains" asked and nothing more.

### 21. Change without an answer: the example of ruling 1 (c)

Checked: section 6, choice (iv), and section 9, point 6, of the amendments file; draft lines 121 and 354; the drafter's case 13.

Reason: The amendments file now states, as a reading the owner can reverse, that a component whose relation depends on a read port but removes no solution constrains that port, so that a contrast replacing it is no witness. That is ruling 1 (a) carried through with the definition of draft line 121, as ruling 11 says. I agree with ruling 11 that it is no fault.

### 22 to 27. The table of outcomes

Checked: every row of section 5 of the amendments file against the amendments and the draft.

Reason: FC-04 reads "amended" (5.54); the FR-13 rows read "amended" (5.58 under R5.11, 5.61 under R5.12); the empty target set reads "amended" as a wording repair (5.08); FR-05's reason is now true of the responder's resources; the row of ruling 1 (d) names draft lines 461 and 845; no row reads "open". On draft line 461 the row says the eliminative schema survives as worded; that holds where a blocker acts on the coupling ports, as the line describes, and where a blocker held the effect port itself the schema would be the first kind of exposed account that Attack B now names, which the line already sends there. FR-21's row could add that the deployment inputs of prior contents are not stated (item 8).

### 28 and 29. The restating sentences

Checked: as items 15 and 16.

Reason: Repaired by amendments 5.53, 5.55 and 5.57.

### 30. What is sent back to the owner

Checked: section 9 of the amendments file against ruling 15.

Reason: It holds no open question. It records ruling 3's note with the places where criticism answers to something outside the reasoner, R5.10 to R5.13 with their options and the answer taken, the placement of the rule and ruling 11's reading, the four costs the text names at Attack B and the consequence for translated candidates, and ruling 16's consequences for R5.4, R5.6 and R5.7. Point 1 says rightly that an obligation to check the response against something outside the reasoner would be a new condition needing the owner's answer.

### 31. New question R5.10: amendments 5.56 and 5.63

Checked: draft lines 354 and 729; the rulings in the ledger (row R5.10, ruling 7); every example the text calls an account (draft lines 366, 451, 461, 467, 727, Derivation 10's S1 and t_Q), every derivation and attack that reads the witness; the drafter's cases 7, 16 and 17; (F2) against the condition (`sk_cb_recheck.py`, last claim).

Draft line 354: "at whose translation \((\tau(a),\sigma(b))\) the assembled candidate has a solution"

Reason: No recorded answer covered the case before ruling 7, the two options and their costs are stated fairly, and option 1 is the one Decision 5's request for a machine-checkable rule supports. The amendment adds the condition and a gloss on "ceases to be determined", given with "as", so it names one case and narrows nothing; a pair with no solution is excluded by the condition, not by the gloss. Every witness the text relies on leaves solutions: the calibration of the balances, the removal of skewness, the switch-on edit of draft line 461 and a velocity change in S1. Because (F2) equates the target's solutions, read through π, with the candidate's, the condition gives the same verdict for every faithful candidate of a target, so it does not make two faithful candidates differ. The cost is named at Attack B (5.63) and in section 9, point 2.

### 32. New question R5.11: amendment 5.58

Checked: draft lines 584, 601 to 608 and 843; the ledger's row R5.11 and ruling 8; the exhaustive search of `sk_cb_recheck.py`.

Reason: The question is one no recorded answer covered, and the three candidates are stated fairly in section 9, point 3. Wherever the Origin that (EK) names at e_c lies within the episode, its content c is in Result(Δ) by (EK)'s own conjunct, so candidate (a) asks nothing beyond (EK)'s conjuncts and the "contains" the later text already had; candidates (b) and (c) ask that a route reach the episode's response, which (EK) does not state. The amendment defines the connection and does nothing else; Result is defined at draft line 608 and the pointer to Part XI says so.

### 33. New question R5.12: amendment 5.61

Checked: draft line 720 against draft line 584 and the ledger's row R5.12 and ruling 9.

Draft line 720: "The creative-episode class: base interpretations with a creative critical episode (Part X)."

Reason: The class now reads the predicate the owner's answer to R5.3 defines, and the cost, that membership needs a complete episode and the stated judgment of a recognized difficulty, is in section 9, point 4. This narrows the class; ruling 9 takes it on the evidence of Decision 6, and I record it as a consequence the owner can reverse, not a fault.

### 34. New question R5.13: no amendment

Checked: draft lines 37 and 51; ruling 10.

Reason: Item (ii) speaks of "transports between organizations checked by change-fidelity alone"; the three judgments are inputs of claims about accounts, deployment and episodes, not checks of a transport, and other declared inputs, such as the obligations of a repair, already stood beside the conjecture before this batch. The reading holds, so no amendment is needed.

### 35. Ruling 12: amendment 5.62

Checked: draft line 729 against draft line 354, Part XV's structure and Part 0's summary at draft line 81.

Draft line 729: "and one with a component that assigns a port it constrains at no pair of the contract"

Reason: The three kinds the rule refuses are the ones ruling 12 names, with what the first must add, and Attack B is where Part XV states what necessity is exposed to; Part 0's summary of Attack B stays true. The words have the defect item 36 describes.

### 36. New: the pairs named in amendment 5.62

Checked: draft line 729 against draft line 354 for a candidate whose transport is not the identity.

Reason: The rule reads constraint on the translated pairs (τ(a'),σ(b')); Attack B's third kind says "at no pair of the contract" and its first kind says "constrains a port the query reads" with no set of pairs. A component of the candidate has relations at the candidate's pairs, so where the transport is not the identity the literal words name pairs at which its relation is not given; the pointer "(Part V)" lets a reader recover the rule. This is a wording fault the repair round brought, minor, and needs no decision: "at no translated pair of the contract" and "constrains on the translated pairs a port the query reads" would make the sentence say what the rule says.

### Open after the repair round

- Derivation 10 (draft line 843, amendment 5.64): the hypothesis that no content of the repertoire of s before e_c is a recoding of c reads the use tasks and integration judgments of prior contents (draft line 563, amendment 5.29), which the paragraph does not state, so on the final check's standard for FR-21 (G) and (EK) are unsettled where s held such a content. A wording repair closes it without a decision: "no content that \(s\) held before \(e_c\)".
- Attack B (draft line 729, amendment 5.62): "at no pair of the contract", and "constrains" with no set of pairs, where the rule of draft line 354 reads the translated pairs. Minor; a wording repair closes it.
- For the owner, as consequences of answers taken without the owner and not as faults: the creative-episode class now needs a complete critical episode and the stated difficulty judgment (R5.12); a contrast after which no solution remains is no witness (R5.10); the rule reads each candidate's own translation, so two faithful candidates of one target can differ under it (section 9, point 7 of the amendments file).
