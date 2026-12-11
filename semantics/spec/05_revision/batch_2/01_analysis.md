---
title: "CFS revision, batch 2 (the account): analysis"
created: 2026-12-11
status: draft
method: "LLM-assisted. One research agent read the later text in full, re-checked every finding of the batch that no sceptic had judged, trying first to refute it, sorted the standing findings into determined repairs and questions for the owner, and set out the options for each question with their consequences and a recommendation. It ran no kernel code and no test, so every expected kernel result in it is read from the code and the audit and waits for the hand-off runs. It contains no amendment wording. No second agent has checked it, and the repository owner has not reviewed it. Twelve sentences that called answers left to the recommendation the owner's answers, or said that the owner had answered ledger items A12 and B3 or accepted an amendment, were corrected afterwards on the orchestrating session's instruction; nothing else was changed. Nothing in it is approved."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 2 (the account): analysis

Nothing in this file edits the later text, the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read and what was not

Read in full: the later text (lines 1 to 882); the draft's record of batch 1's amendments and the draft at the paragraphs batch 1 changed that this batch touches (draft lines 121, 133 to 150, 340, 410, 712 and 718); the line map between the later text and the draft; audit 12's index and the findings of this batch in its reports 01, 02 and 04; the sceptics' verdicts on A-03, D-01, D-02 and D-04; the decisions ledger at section 2, items A2 to A6, A10 to A12, B1, B3, B6 and B9, and section 8 with the answers recorded for R1.1 to R1.6 (each left to the recommendation), the rulings and batch 1's open items; audit 11's section 8; audit 10's register at T-10, T-11 and T-16; batch 1's analysis and its last verdicts; the baseline at lines 196 to 200, 260 to 292, 314 to 328 and 650.

In the code I read, without running anything: `check_account`, `_check_query_factorization`, `compute_qrange`, `eval_noncircular` and `eval_nonvacuous`; `get_effective_rel_spec`; `evaluate_fs_standard`; `derive_roles`; the IR's edit tags and `QuestionIR`; the builders and tests named in section 12, as text.

Not read: audit 12's report 03; findings of other batches; specs 00 to 03 beyond the audit's quotations; the rest of the kernel. No literature was consulted or needed.

Five scripts were written for this analysis under `semantics/spec/05_revision/batch_2/scripts/`, with a shared encoding of organizations in `b2_orgcore.py`. Each encodes small finite cases and prints one line per claim: `b2_query_induction.py` (6 claims, one of them over 21,536 pair checks; A-06, R2.2, W2.1, D-01), `b2_unsettled_combination.py` (8 claims, one over 32,768 five-conjunct cases; A-08, R2.1, R2.5, R2.6, W2.3, R2.7), `b2_violation_readings.py` (3 claims; B-07, R2.3), `b2_block_witness.py` (5 claims; N2-01, R2.9) and `b2_roles_composites_assigns.py` (11 claims; N2-02, N2-03, N2-04, W2.4, R2.8, W2.5). Each exits 0 with every claim holding, and each runs in seconds.

## 2. Every finding of the batch

| Id | Judged by a sceptic | Status | Kind | Question or repair | Reason in one sentence | Script |
|---|---|---|---|---|---|---|
| A-03 | yes | stands with correction | question for the owner | R2.5 | A contract that leaves out admitted changes with no stated scope is unsettled by one clause and fails non-vacuity by another, and no rule says which governs. | `b2_unsettled_combination.py` |
| A-05 | no | stands with correction | question for the owner | R2.6 | An exclusion stated without a reason meets non-vacuity, yet the list of declared inputs would make the account unsettled: two answers, not none. | `b2_unsettled_combination.py` |
| A-06 | no | stands | question for the owner and determined repair | R2.2, W2.1 | The condition on the induced query reads an answer per valuation, while queries, and Part VII's answers, are set-level. | `b2_query_induction.py` |
| A-08 | no | stands | question for the owner | R2.1 | Nothing says how an unsettled condition combines with a failed one, and read literally the rule reports unsettled where every completion fails. | `b2_unsettled_combination.py` |
| B-06 | no | stands | question for the owner | R2.4 | The declared interpretation in (R) enters no clause and need not agree with the transport's translation. | none (no case needs computing) |
| B-07 | no | stands | question for the owner | R2.3 | A violation is relative to a query that fidelity does not mention, so two readings disagree on a transport failing (F1) where the query does not look. | `b2_violation_readings.py` |
| B-08 | no | stands | determined repair | W2.2 | Derivation 4 glosses the contract as what the world admits, though surprise is defined on the declared contract, which Derivation 10 does not declare. | none |
| B-12 | no | stands with correction | determined repair | W2.3 (depends on R2.1) | No declaration of a map class is required; corrected: only claims quantifying over transports depend on one. | `b2_unsettled_combination.py` |
| B-14 | no | stands | question for the owner | R2.3 | That a violation inside the history is designed error or malfunction follows only on one reading of violation and of the history. | `b2_violation_readings.py` |
| D-01 | yes | does not stand | code only | none | W2-04's coarse transport is not faithful, so it says nothing against the breadth claim; a harness re-encoding item remains. | `b2_query_induction.py` (the sceptic's faithful example) |
| D-02 | yes | does not stand | code only | none | The full-relation default and the missing unsettled path are recorded harness items; the text residue is A-08. | none |
| D-04 | yes | stands with correction | question for the owner | R2.10 | Structural non-restatement has no relational criterion, though every conjunct is said to be relational. | `b2_block_witness.py` (neighbouring cases) |
| D-09 | no | stands | code only | none (text part through R2.5 and R2.6) | The IR cannot write an absent scope or an unreasoned exclusion. | none |
| D-11 | no | stands | question for the owner | R2.7 | An uncovered failure is not a pass, but no verdict is given, and the helper passes it. | `b2_unsettled_combination.py` |
| D-15 | no | stands | code only | none | Text and kernel name different conjuncts for a relabelling-only contract; the verdict is the same. | none |
| N2-01 | no (new) | stands | question for the owner | R2.9 | Since batch 1 defined setting, deleting the component that states the answer is a block witness, so "p because p" passes it. | `b2_block_witness.py` |
| N2-02 | no (new) | stands | determined repair | W2.4 | Nothing fixes what a composite read by a role comparison sets or replaces, which gives settled wrong verdicts. | `b2_roles_composites_assigns.py` |
| N2-03 | no (new) | stands | question for the owner | R2.8 | "Assigns" is undefined; where one component assigns two ports, setting one frees the other and a false dependence is reported. | `b2_roles_composites_assigns.py` |
| N2-04 | no (new) | stands | determined repair | W2.5 | The observation clause reads edits outside the contract, and neither clause confines its edit to the one component it concerns. | `b2_roles_composites_assigns.py` |

The six items carried into this batch by batch 1 are placed as follows. Item 1 (reading the induced query through the projected map) is part of A-06 and goes to W2.1. Item 2 (how unsettled combines) is A-08, audit 11's problem 8 and the residue of D-02, and goes to R2.1. Item 3 is N2-01, item 4 is N2-02, item 5 is N2-03 and item 6 is N2-04.

## 3. The re-checks

Each finding that no sceptic judged was re-checked here, first by looking for a reading of the later text, as batch 1 left it in the draft, on which the finding fails. The four judged findings (A-03, D-01, D-02, D-04) are taken as the sceptics corrected them; where this analysis adds to a verdict it says so in section 4.

### A-05: A stated exclusion without a reason

Attempted refutation: the finding says no conjunct reads the reason, so the label "stated but unjustified" changes no verdict. The refutation tried was that later line 712 lists "what makes a restriction appropriate" among the declared inputs, and later line 714 makes a verdict that depends on a missing declared input unsettled; so an exclusion without its reason would leave the account unsettled, and the label would change the verdict after all.

Later text line 712: "the scope of a contract and what makes a restriction appropriate (Part III);"

Later text line 714: "where the input is missing, the verdict is unsettled and the semantics says so rather than choosing the input from the verdict wanted."

That reading is available, which is the correction: the text gives two answers, not none. On later lines 213 and 356 the reason is a criticizable part of the claim that no conjunct reads, and (E) holds; on later lines 712 and 714 it is a declared input, and the verdict is unsettled. Batch 1 changed neither clause. Under the completion rule of R2.1 an input no condition reads cannot make (E) unsettled (script claim K5), so the second reading would be an exception to it. Stands with correction; R2.6.

### A-06: The query read through the map is typed on valuations

Attempted refutation: if every query of interest reads one value from each solution, the per-valuation condition at later line 348 is well typed and the finding is idle. It fails: later line 191 makes a query an operation on the target, its solutions and its component structure at a pair, and Part VII's own answers are set-level.

Later text line 467: "It satisfies (A): the answer is the absence of invertible matrices in the family, and under each contrast the family contains one."

Later text line 201: "An identification question has a \(\mathcal Q\) that computes a fibre"

Such a query can be read per valuation if it is a reading of each solution combined by a set operation, but the text does not say so. Script `b2_query_induction.py` shows the readings differ in what the theory claims (claims C1 to C3b, reported under R2.2). Two further parts were checked. For a query that reads the pair as well as the solutions, the union over pairs at later line 346 forces agreement across pairs, so the condition must be read per pair. And the example at later line 382 translates 0 and 2 though the only solution is 1, so the in-scope restriction can govern only the induced query and (A), not (F1).

Carried item 1 was checked with it. (F2) now projects the mapped solutions onto the ports of the assembled organization (draft line 340), while later line 348 reads the query through the map alone. A queried port translated outside the assembled organization passes the unprojected condition but cannot be evaluated on the candidate; through the projected map the condition fails (C4). The finding stands: the typing goes to R2.2, the projection and the (F1) point to W2.1.

### A-08: How unsettled combines

Attempted refutation: later line 714 speaks of "the verdict", so it may be read as a rule on whole verdicts with no need for a three-valued (E). That does not remove the finding: a verdict made of five conditions still needs a rule for one condition failing on supplied relations beside another that reads a missing input, and script `b2_unsettled_combination.py` shows that the candidate rules disagree there (K4) and on many other cases (K2, K3a to K3c, reported under R2.1). The over-report is real: with the target's only relation unstated and a model admitting a value no target value maps to, (F2) fails under every completion, yet later line 219 read literally gives unsettled (K1). Part VI inherits the question, since supports, critical blocks and boundaries are defined from Account (draft line 410). The finding stands and goes to R2.1.

### B-06: The declared interpretation in (R)

Attempted refutation: (R) is an existence claim over transports, and the interpretation may be meant to fix which content pair a carrier pair corresponds to, so that it constrains t implicitly. It does not: (R) at later line 301 uses neither the interpretation nor the content contract, and tracking at later line 288 uses the two transports' translations. Fidelity of t is evaluated on the carrier contract and t's own translation of edits and boundaries sends each carrier pair to a content pair; line 299 then reads the content's answers at the interpreted pair, which may be a different one.

Later text line 299: "Fidelity of \(t:\operatorname{Org}_\ell(o)\to c\) is evaluated on \(C_o\); the content's answers are read at the translated pairs \(\iota_{o,c}(a,b)\)."

Where the interpretation and the translation differ, fidelity is checked at one content pair and the answer read at another, and nothing says which governs. The interpretation is in neither list of declared inputs (later lines 712 and 714; draft line 712 does not add it). The finding stands and goes to R2.4, because whether the interpretation is a separate datum is a choice about what a representation claim states.

### B-07 and B-14: What a violation is

Attempted refutation of B-07: if a violation is any failure of fidelity at the pair, "relative to the same query and target" is idle but harmless. It is not harmless: violation, and with it surprise, then come apart from the expectation of later line 319. Script `b2_violation_readings.py` builds the case on the grouping example of later line 382: the transport fails (F1) only at one grouping, meets (F2), and its expectation for "is u equal to 1" is right (V1), so the two readings disagree on whether it is violated (V2).

Later text line 236: "A component that reads another component's violations, firing when that component's expectation fails, is a classifier of this kind."

Attempted refutation of B-14: if every pair of the history is a pair the carrier was coupled to, a violation in H is a tracking failure at a coupled pair within the normal conditions, and line 305 then calls it designed error or malfunction. Two gaps remain. The history is defined at later line 260 as edit–boundary pairs actually encountered, and the text does not say these are the coupling images of target pairs. And under the fidelity-failure reading of a violation, a failure of (F1) where the expectation is right is not a failure of tracking at all, so it is neither designed error nor malfunction. B-14 therefore stands, and its repair depends on what a violation is. Both go to R2.3.

### B-08: Derivation 4's gloss on the contract

Attempted refutation: the proof does not use the gloss, so the derivation is sound. The proof is sound, but the claim and its consequence say more than it shows.

Later text line 792: "strictly smaller than the contract \(C\) of changes the world admits."

Surprise is now defined on the transport's declared contract (later lines 317 and 323), a declared subset of the admitted changes (later line 213), so an admitted change outside it cannot surprise; yet the consequence at later line 796 speaks of any change outside the history. Derivation 10 calls the re-emergence a surprise (later line 838) without declaring the contract of the transport selected at later line 836. The claim survives on the declared contract, since a history strictly inside it is strictly inside the admitted changes. Stands; determined: W2.2.

### B-12: Whether a map class must be declared

Attempted refutation: later line 356 already makes an undeclared map class on which the verdict depends leave the assessment unsettled. The finding replies that every existence claim over transports depends on the class. The correction: a verdict about a given transport, which is what (E) is (later line 360), reads no class, so under the completion rule of R2.1 it stays settled (script claim K5). A claim that quantifies over transports, such as representation (later line 301), underdetermination or a mechanistic claim (later line 712), does depend on it, and the text does not say that an undeclared class there is a missing input rather than a default. That follows from later lines 248, 356 and 714 once R2.1 fixes what "depends" means. Stands with correction; determined given R2.1: W2.3.

### D-09: Scope states the IR cannot write

Attempted refutation: reading the empty exclusion list as "stated: none" is a defensible encoding of non-vacuity alone. It is, but the IR then cannot write the two cases the text distinguishes at later line 219: a missing scope and an exclusion stated without a reason (every `ScopeExclusion` needs a nonempty rationale). Which verdicts those cases get is R2.5 and R2.6; that the IR cannot represent them is code only. Stands.

### D-11: The uncovered failure under a standard

Attempted refutation: read as a reporting rule, the sentence below is met by listing uncovered pairs, and (FS) at later line 388 holds.

Later text line 396: "An uncovered failure is not counted as a pass merely because no listed contrast class contains it."

That reading is available (option A of R2.7), but the text does not say it is the meaning; script claim K6 shows the three readings give three verdicts on one case. The helper's zero shares at a contract of measure zero run against later line 386; that part is code only. Stands; R2.7.

### D-15: Which conjunct a relabelling-only contract fails

Attempted refutation: the sentence sits in the non-vacuity paragraph, which invites the kernel's reading. The text is plain, though: it says such a contract "does not satisfy non-circular dependence". The kernel reports the defect under non-vacuity (W3-04b). The account verdict is the same in both, so no theory claim moves. Code only. What a relabelling is in a contract is not defined in the later text beyond the correspondence at later line 158; that is not checked here.

### N2-01 (new, carried item 3): The block witness after batch 1

Batch 1 defined setting a port as replacing the component that assigns it by the cylinder of a proper subset of the port's values, and said that deletion sets no port (draft line 121). The block witness at later line 354 excludes an edit that "does not itself set the queried port". Before batch 1, deleting the component that states the answer could be read as setting the queried port; after it, deletion, or replacing that component by another rule, is not setting.

Later text line 354: "and that does not itself set the queried port, under which the answer profile changes or ceases to be determined in the claimed way."

Script `b2_block_witness.py`: deleting the component that states "p because p" sets no port and frees the answer, so it is a block witness on the words as batch 1 left them (B1), and an answer that moves only when its own component is deleted passes, against later line 727 (B4). The repairs differ in what they reject (B2, B5), so it is not determined. Stands; R2.9.

### N2-02 (new, carried item 4): Composite edits in role comparisons

The masking comparison at draft line 140 compares a composite of an edit setting u alone with an edit setting the masker. Nothing in Part II says which ports a composite sets or which components it replaces; composition is used in the condition on τ (draft line 340) but never defined on replacements. Script `b2_roles_composites_assigns.py` rebuilds batch 1's last sceptic's cases: a composite that also sets w makes a constant w downstream of u, settled (K1a); composites that drop the setting of u make a real dependence absent, settled (K2a). If the composite read sets exactly the union of the ports its two edits set, to the same target sets, and replaces exactly the union of their components, both become unknown (K1b, K2b) and settle correctly once the contract holds the needed composites (K1c, K2c). This is the IR's union reading, and it carries out the answers recorded for batch 1 on masking. Determined: W2.4.

### N2-03 (new, carried item 5): The word "assigns"

Batch 1 relies on "the component that assigns" a port at draft lines 121, 133, 137, 138 and 140, and later line 123 uses it in the singular, but nothing defines it. Script claim A1 builds the case: where one component assigns u and x, and w copies x, an edit that sets u alone replaces that component, frees x, and on the draft's words makes w downstream of u, settled, though w does not depend on u. If an edit read by a role comparison may replace only components all of whose assigned ports it sets, the verdict is unknown (A2). Whether a component may assign several ports at all is a choice about organizations. Derivation 10 already has components that assign more than one port:

Later text line 834: "with separate components assigning their contingent initial positions and velocities;"

and batch 1's amendment 1.40 says that setting a position or a velocity in S1 replaces the whole persistence component. The finding stands and goes to R2.8.

### N2-04 (new, carried item 6): The observation and input clauses

Draft line 148 (later line 150, unchanged by batch 1) makes v an observation of u when the admitted set A, not the contract, contains an edit that alters the relation reporting v without altering u. Every other role comparison reads pairs of the contract (draft line 135). On the words, v is an observation of u through an edit the contract does not hold (script claim O1), or through an edit that also alters another component, though the clause's gloss says only the reading changes (O2); and an edit that sets u and also deletes another component makes u an input (I1). The answer recorded for R1.1 puts every comparison under the contract, and the gloss and the word "alone" fix what the edits may replace. Determined: W2.5.

## 4. Questions for the owner

The ten questions are in the order of their dependence: R2.5, R2.6 and W2.3 use R2.1; R2.3 uses R2.2; R2.6 uses R2.5; R2.9 uses R2.8; R2.10 depends on R2.9.

### R2.1: How does an unsettled condition combine with the others?

**Question.** When one condition of (E), a role or a standard reads a missing input and the others are settled, is the whole verdict settled wherever every way of supplying the missing input gives the same verdict, or is it decided condition by condition?

**Settles.** A-08, carried item 2, audit 11's problem 8 and the text residue of D-02. It also fixes what "depends" means at later lines 356 and 714, which W2.3, R2.5 and R2.6 use, and whether Part VI's supports, critical blocks and boundaries can be unsettled.

**Depends on.** Nothing. An answer is recorded for R1.3, for roles (left to the recommendation; the owner has not confirmed it), and it says batch 2's combination rule must match it or R1.3 is reopened.

**Evidence of the owner's intent.** The recorded answer to R1.3 is a completion rule for roles:

Draft line 150: "A role built from parts, some of them unknown, is settled wherever every way of settling the unknown parts gives the same verdict, and is unknown otherwise."

Later line 714 speaks of a verdict that "depends" on an input, which is a completion test: a verdict depends on an input when supplying it differently changes the verdict. Against this, later line 219 reads as if any missing scope, setting or relation leaves the corresponding assessment unsettled whatever else holds.

**Option A.** Completion. A verdict is settled wherever every joint way of supplying the missing inputs gives the same verdict, and unsettled otherwise. It applies to (E), roles, standards and Part VI. Consequences: A-08's over-reported case is false (script claim K1); two conditions needing incompatible completions give false (K2); an input no condition reads cannot unsettle a verdict (K5). Cost: later line 219 must be read as the case where the verdict depends on the input, and checking a verdict over all completions is a proof obligation, not a lookup.

**Option B.** Strong Kleene, condition by condition. Each condition is true, false or unsettled; the conjunction is false if any condition is false, true if all are true, and unsettled otherwise. Consequences: a condition failing on supplied relations refutes the account (K4), but two conditions reading one unstated relation stay unsettled even when no completion satisfies both (K2); it leaves unsettled 13,830 of 32,768 script cases that completion settles (K3b), and never settles a case differently from completion (K3a). Cost: it disagrees with the answer recorded for R1.3, so R1.3 would reopen.

**Option C.** Weak Kleene: any unsettled condition makes the whole unsettled. Consequences: an account failing (F2) on supplied relations is unsettled if another condition reads a missing input (K4); 29,760 script cases every completion refutes stay unsettled (K3c). Cost: a missing input shelters a refuted claim, against later line 219's last sentence, and it disagrees with R1.3.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: later line 714's "depends" is a completion test. The answer recorded for R1.3 is one as well, and it binds this batch, but it was left to the recommendation and is not evidence of the owner's intent.

**What would show the recommendation to be wrong.** An owner's statement that unsettled is meant to mark every assessment touching a missing input, even where the outcome is forced.

Code: neither mode returns unsettled; `check_account` returns "timeout" after an earlier refutation (option C's behaviour), and the full-relation default picks one completion (section 13).

### R2.2: What does reading a query through the map mean?

**Question.** For a query that is not one value per solution, such as "the family contains no invertible matrix" or a fibre, what is the induced query on the candidate, and what does the condition at later line 348 require of it?

**Settles.** A-06 (its typing part). W2.1 holds under every option and goes with it.

**Depends on.** Nothing. R2.3 depends on it, because the expectation reads the query on the simulation.

**Evidence of the owner's intent.** The owner's later text checks question fidelity on the stated scope, which is the option the ledger recommends for item A12 (the owner has not answered that item apart from writing the text), and it keeps the per-valuation condition of the candidate it replaced:

Later text line 348: "if two in-scope target valuations have the same image, they must have the same query answer for the induced query to be well-defined."

Later line 374 claims that two faithful transports can differ in range, and later line 467 claims (A) for a set-level answer. Later line 191 makes a query an operation on the target, its solutions and its component structure.

**Option A.** Only a query whose answer is the set of values it reads from the in-scope solutions is read through the map. Cost: later line 467's (A) claim and the identification questions of later line 201 fall outside question fidelity (script claim C3b).

**Option B.** A query read through the map is a reading of each solution combined by an operation on sets of readings, and the operation is carried unchanged to the candidate; the condition at later line 348 applies to the reading, pair by pair where the query reads the pair. Set-level answers and fibres are of this form. Consequences: (F2) and a factorizing reading give (A) (C3, 21,536 pair checks), and later line 374's breadth claim holds on the sceptic's faithful coarse example, 2 of 5 partition queries against 5 (C2a). Cost: a query that reads component structure beyond the solutions, such as how many components a relation is split across, has no induced query and is outside question fidelity; and the text must state the form.

**Option C.** Set-level factorization: the induced query is well defined when pairs whose in-scope solution sets have one image have one answer. Consequences: it holds where the per-valuation condition fails (C1). Cost: the coarse transport keeps all 5 partition queries on a one-pair contract (C2b), so later line 374's difference in range disappears, and the per-valuation condition of ledger A12 is reversed.

**Recommendation.** Option B.

**Basis of the recommendation.** Evidence of the owner's intent: later line 348 is per-valuation, later lines 374 and 467 make claims that hold under option B and fail under A (467) or C (374).

**What would show the recommendation to be wrong.** An owner's statement that queries over component structure, not only over solutions, are meant to be read through the map; or an example in Part VII whose answer is not a function of per-solution readings.

Code: `_check_query_factorization` tests the per-valuation condition over the whole value space rather than the in-scope solutions, which is the ledger's item A12 and code only; it reads single-valued queries, so it is closest to option A.

### R2.3: Is a violation a failed expectation or any failure of fidelity?

**Question.** Is a violation at a pair a failure of the expectation (the simulation's answer at the translated pair differs from the target's answer), or any failure of (F1) or (F2) at that pair?

**Settles.** B-07 and B-14; with W2.2 it settles ledger item B9.

**Depends on.** R2.2, because the expectation reads the query through the map.

**Evidence of the owner's intent.** The later text added "relative to the same query and target" to the baseline's definition:

Baseline line 288: "a **violation** occurs when fidelity fails at \((a,b)\);"

The later text then describes a classifier that fires "when that component's expectation fails" (later line 236), and Derivation 10's surprise is a wrong prediction of occupancy (later line 838).

**Option A.** A violation is a failed expectation at a pair of the declared contract. Consequences: under option B of R2.2 every violation is a failure of (F2) at the pair or of the reading's factorization (script claim V3); a transport failing (F1) where the query does not look is not violated (V2); and once the pairs of the history are said to be coupled pairs, later line 323's sentence on designed error and malfunction follows (B-14). Cost: a wrong decomposition that changes no answer is not a violation and cannot surprise.

**Option B.** A violation is any failure of (F1) or (F2) at the pair, as in the baseline; "relative to the same query" is dropped. Cost: violation and surprise come apart from the expectation of later lines 319 and 236, and later line 323 must be narrowed, since a violation with a right expectation is no tracking failure.

**Option C.** A violation is a failure of (F2) at the pair, with no reference to the query. Cost: a wrong expectation that comes from a reading that does not factorize through the map is not a violation, and the query again plays no part, so "relative to the same query" is dropped.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: the added words at later line 320, the classifier at later line 236 and the surprise of Derivation 10 all read a violation as a wrong expectation.

**What would show the recommendation to be wrong.** An owner's statement that surprise is meant to register mis-decompositions that predict correctly.

No code covers violation or surprise.

### R2.4: Is the declared interpretation in (R) a separate datum?

**Question.** Is the interpretation that sends carrier pairs to content pairs a datum the representation claim declares apart from the transport, and if so, must it agree with the transport's own translation of those pairs?

**Settles.** B-06 and audit 11's problem 5; it corrects the later text's position on ledger item B6.

**Depends on.** Nothing.

**Evidence of the owner's intent.** The later text calls the interpretation declared and the relation an explicit contract interpretation:

Later text line 305: "The carrier–content relation is thus a fidelity fact with a directed history and an explicit contract interpretation."

Later line 297 says the fidelity claim carries a declared contract pair. Neither sentence says whether the interpretation may differ from the translation.

**Option A.** The interpretation is the transport's translation on the carrier contract, not a separate datum, and the content contract is its image. Cost: the word "declared" no longer names anything the claim supplies beyond the transport, and a claim cannot state an interpretation the transport does not realize.

**Option B.** The interpretation is declared, it must agree with the transport's translation on the carrier contract, and it is listed among the declared inputs. A representation claim whose transport translates some carrier pair elsewhere fails for that transport. Cost: it adds a condition to (R); verdicts change only in the mismatch case, which the text leaves open today.

**Option C.** Keep the interpretation as an aid to reading and say that it enters no formal clause. Cost: line 299's reading of the content's answers at the interpreted pairs is left beside a fidelity check at other pairs, so the mismatch B-06 names stays.

**Recommendation.** Option B.

**Basis of the recommendation.** Evidence of the owner's intent: later lines 297, 299 and 305 each call the interpretation declared or explicit, which option A removes, and only option B makes the pairs at which answers are read the pairs at which fidelity is checked.

**What would show the recommendation to be wrong.** A case the owner regards as representation in which the carrier's transport and the intended content pairing differ, such as a code read through a convention the producing process did not realize.

No code covers (R).

### R2.5: Is a contract with no stated scope unsettled or silently narrowed?

**Question.** When a contract leaves out admitted changes and no scope is stated, does the account stay unsettled for want of a scope, or fail non-vacuity because the exclusion is silent?

**Settles.** A-03 and the text part of D-09; it corrects the later text's position on ledger item A3.

**Depends on.** R2.1, for how an unsettled scope combines with the other conditions.

**Evidence of the owner's intent.** Ledger item A3's recommended option gives unsettled for a missing input and refuted for a silent exclusion, and Grievance 4 says a quiet exclusion is caught by non-vacuity:

Later text line 65: "it is caught by the requirement that the exclusion be stated (non-vacuity, Part V), and then by any criticism that supplies the excluded change."

Later line 372 says an account whose only contrast no admitted edit realizes fails non-vacuity by a silently narrowed contract. The sceptic found one reading that keeps both clauses: a missing scope means the target's admitted changes were not supplied.

**Option A.** A missing scope is the case where the target's admitted changes are not supplied, so no comparison can show an exclusion; the account is then unsettled. Where the admitted changes are supplied and the contract leaves some out with no stated scope, the exclusion is silent and non-vacuity fails. Cost: "missing scope" at later line 219 takes a narrower meaning than its words, and a claim whose admitted set is known can no longer be unsettled for want of a scope.

**Option B.** No stated scope always leaves the account unsettled; an exclusion is silent only where a scope is stated and the contract omits changes it does not cover. Cost: a claimant who states nothing escapes refutation, against Grievance 4 and later line 372.

**Option C.** No stated scope means the claim ranges over every admitted change, so any omission is silent and non-vacuity fails; where the admitted changes are not supplied the claim is refused. Cost: a claim made before its admitted set is known is refuted or refused rather than unsettled, against later line 714.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: it is the only option that keeps both ledger A3's split (unsettled for missing, refuted for silent) and Grievance 4's claim that a quiet exclusion is caught by non-vacuity.

**What would show the recommendation to be wrong.** An owner's statement that a scope is a declared input in its own right, which may be missing even where the admitted changes are known.

Code: W3-04a's silent narrowing is refuted, as option A gives; the IR cannot write an absent scope (D-09).

### R2.6: What becomes of an account whose exclusion is stated without a reason?

**Question.** When a claim states an exclusion but gives no reason for it, does the account hold with the defect recorded, stay unsettled until a reason is supplied, or fail?

**Settles.** A-05, the rest of D-09's text part, audit 11's problem 9; it bears on register choice T-11.

**Depends on.** R2.1 (option B below is an exception to its option A) and R2.5 (which fixes when an exclusion counts as stated).

**Evidence of the owner's intent.** Mixed. Later lines 65 and 213 make appropriateness a criticizable part of the claim that the semantics records and does not certify:

Later text line 213: "the semantics records the restriction and supplies no rule that certifies it."

Later lines 712 and 714 list what makes a restriction appropriate among the declared inputs and make a verdict that depends on a missing one unsettled.

**Option A.** (E) holds at the stated scope. Whether the restriction is appropriate is a further claim, whose declared input is the reason; that claim is unsettled until a reason is supplied and is never certified by the semantics. Consequences: consistent with option A of R2.1, since no condition of (E) reads the reason (K5). Cost: the entry at later line 712 is read as an input of the appropriateness claim, not of the account, and the last sentence of later line 219 must be read as not converting either kind of exclusion into an account of the broader question.

**Option B.** The account is unsettled until a reason is supplied, as later lines 712 and 714 read literally. Cost: it is an exception to the completion rule, since the verdict of (E) does not vary with the reason; and a supplied reason then settles the account, which comes close to the certifying rule later line 213 disclaims. The IR's mandatory rationale already behaves this way.

**Option C.** An exclusion without a reason fails (E), as a silent one does. Cost: it moves T-11, which treats scope as a choice of theory, and it adds a condition no relation reads, against later line 362.

**Recommendation.** Option A.

**Basis of the recommendation.** Default, least change: the evidence is mixed, and option A keeps (E), non-vacuity and later line 213 as written and changes only which claim the entry at later line 712 belongs to.

**What would show the recommendation to be wrong.** An owner's statement that a stated reason is meant as a gate on the account, so that an unreasoned exclusion cannot sit beside a successful account.

### R2.7: What is the verdict of a standard with a failure no class contains?

**Question.** Under a declared standard, when a pair fails fidelity and no contrast class contains it, is the standard met with the failure reported, failed, or unsettled?

**Settles.** D-11 (its text part); it keeps or reverses the later text's position on ledger item B3 and on CFS-S08.

**Depends on.** Nothing.

**Evidence of the owner's intent.** The ledger's recommendation on item B3, which the owner has not answered and which the later text follows, is that full coverage is off by default and the uncovered share is always reported, and later line 390 explains why classes are scored apart. The definition at later line 388 quantifies over the classes only.

**Option A.** (FS) is met or not as defined, class by class; every graded claim reports the uncovered region, its share and any failing uncovered pairs, and the claim may not be cited as covering those pairs. Consequences: script claim K6 gives met, with the uncovered share 0.5 and the failing pair reported. Cost: a standard can be met with a known failure, which a reader must find in the report.

**Option B.** A failure in the uncovered region fails the standard, as if the region were a class with tolerance zero. Cost: it reverses ledger B3's default, and a standard designed to leave a region aside cannot.

**Option C.** A failure in the uncovered region leaves the standard unsettled. Cost: a known failure yields unsettled, though unsettled is otherwise kept for missing inputs (later line 714).

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: the definition at later line 388, which option A leaves as it is, and the later text's taking the position the ledger recommends on item B3.

**What would show the recommendation to be wrong.** An owner's statement that the sentence at later line 396 was meant to make coverage of failures compulsory.

Code: `evaluate_fs_standard` returns a pass here, option A's verdict, and lists the uncovered pairs; its other defects are code only.

### R2.8: What does it mean for a component to assign a port?

**Question.** Is which component assigns which port part of an organization's data, may one component assign several ports, and may an edit read by a role comparison replace a component that assigns a port the edit does not set?

**Settles.** N2-03 (carried item 5).

**Depends on.** Nothing. R2.9 uses it.

**Evidence of the owner's intent.** Later line 123 speaks of "the component assigning that port" in the singular; Derivation 10 has components assigning initial positions and velocities together (later line 834); and batch 1's amendment 1.40, which the owner has not reviewed and which is not evidence of the owner's intent, says that setting a position or velocity in S1 replaces the whole persistence component.

**Option A.** Assignment is part of the organization's data: each port has at most one assigning component, and one component may assign several ports. An edit read by a role comparison may replace only components all of whose assigned ports it sets. Consequences: script claim A1's spurious dependence becomes unknown (A2). Cost: where one component assigns several ports, setting one of them alone is not read by role comparisons, so roles there are unknown unless the contract holds edits that set all of them.

**Option B.** Each component assigns at most one port. Cost: Derivation 10's components and amendment 1.40 must be restated with one component per port.

**Option C.** Leave the word undefined and claim no roles where a component assigns several ports. Cost: Derivation 10's roles fall outside the claim.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: the singular at later line 123, Derivation 10 at later line 834, and amendment 1.40 all fit option A, and option B contradicts the last two.

**What would show the recommendation to be wrong.** An owner's statement that a port-setting edit is meant to replace only the part of a component that bears on the port, which would need components to have parts.

Code: the IR records an assigned component per port-setting edit rather than per port of the organization, so two edits may name different assigners for one port; that is code only.

### R2.9: May the block witness delete or replace the component that states the answer?

**Question.** Must the edit that witnesses non-circular dependence leave alone the component that assigns the queried port, or only avoid setting that port?

**Settles.** N2-01 (carried item 3).

**Depends on.** R2.8, for which component assigns the queried port. R2.10 depends on it.

**Evidence of the owner's intent.** Attack A says conclusion-as-premise and an answer that moves only when overwritten fail non-circular dependence:

Later text line 727: "conclusion-as-premise, and an answer that moves only when it is overwritten, fail non-circular dependence."

Later line 370 says the same, and later line 354's exception for an edit that sets the queried port was written before batch 1 distinguished setting from deleting.

**Option A.** The witnessing edit replaces no component that assigns a queried port. "p because p" then has no block witness (script claim B2), an answer that moves only when its own component is deleted fails (B4), and a genuine dependence keeps its witness (B3). Cost: one more restriction on the witness, which must say which component assigns the queried port (R2.8).

**Option B.** Keep the words. Deleting the restating component is then a block witness (B1). Cost: later lines 370 and 727 rest wholly on structural non-restatement (R2.10), which has no relational criterion.

**Option C.** The witnessing edit replaces no component whose ports include a queried port. Cost: it also rejects a genuine dependence carried by a constraint that ties the queried port to an input without assigning it (B5).

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: later lines 370 and 727 say these cases fail, and only option A gives that verdict without rejecting a genuine dependence the script tried.

**What would show the recommendation to be wrong.** A case the owner regards as an account whose only witnessing change deletes or rewrites the component that assigns the answer.

Code: strict mode certifies W3-03a ("p because p") through the block witness alone, which is option B's verdict; strengthened mode refutes it through rule NC-F, not through the block witness.

### R2.10: What decides structural non-restatement?

**Question.** Is structural non-restatement a condition with a stated relational criterion, a judgment read through the text's examples, or the kernel's rule NC-F?

**Settles.** D-04 (as the sceptic corrected it); it fixes the later text's position on ledger items A2, A5, A6 and CFS-S01.

**Depends on.** R2.9: under its option A the block witness already rejects "p because p" and an answer that moves only when overwritten, so the structural clause is needed only for cases such as the bell beside the tide; under its option B it carries all of them.

**Evidence of the owner's intent.** Thin. The text claims every conjunct is relational:

Later text line 362: "Every conjunct is a condition on how supplied relations behave under the changes in \(C\). None inspects a label."

But the later text did not carry CFS-S01, the candidate that would have made NC-F the reading, and the ledger records NC-F's over-rejection (A5).

**Option A.** State a relational criterion for restatement, for example a clamp test that holds the candidate component at the answer under the contract's edits, restricted to components that touch the queried port. Cost: no such criterion has been proved to give the text's verdicts on every example, and ledger A5's narrowing is untested.

**Option B.** Say that structural non-restatement is a criticizable judgment read through the examples at later lines 370 and 727, and narrow later line 362 so that it claims relational form for the other conditions only. Cost: one condition of (E) is not decided by relations, which a checker cannot settle; it is recorded as a judgment, as the appropriateness of a scope is at later line 213.

**Option C.** Adopt NC-F as the meaning of the clause. Cost: it reverses the later text's omission of CFS-S01 and over-rejects at least the case recorded in ledger A5.

**Recommendation.** Option B.

**Basis of the recommendation.** Default, least change: the evidence does not choose. Later line 362 leans against option B, and the omission of CFS-S01 leans against option C; option B changes one sentence and leaves the examples to decide the cases they decide.

**What would show the recommendation to be wrong.** A relational criterion that gives the text's verdicts on "p because p", the bell beside the tide and every genuine account in the suite, which would make option A available at no cost.

Code: strict mode runs the block witness only and certifies W3-03a, W3-03a′ and W3-03b; strengthened mode rejects them through NC-F.

## 5. Determined repairs

Each repair is fixed by the text's own commitments and needs no choice by the owner. The descriptions say what changes, not how it is worded.

| Id | Findings | Later lines | Kind of change | Derivations touched | Why it does not change what the theory claims |
|---|---|---|---|---|---|
| W2.1 | A-06 (its (F1) and map parts), carried item 1 | 344 to 352 | Read the induced query through the map projected onto the ports of the assembled organization, as (F2) is (draft line 340); say that the in-scope restriction governs the induced query and (A), not (F1). | none (Derivation 11 uses (A) only through (F2)) | Only the projected reading can be evaluated on the candidate (A) is checked on (script claim C4), and the example at later line 382 already applies the maps to values outside the solutions. |
| W2.2 | B-08 | 792, 796, 836 | Make Derivation 4's claim and consequence speak of the transport's declared contract, and declare in Derivation 10 the contract of the transport selected on its history, containing the occlusion. | Derivation 4, Derivation 10 | The proof uses only the definition at later lines 317 to 323; a history strictly inside the declared contract is strictly inside the admitted changes, so the claim is kept. |
| W2.3 | B-12 (with correction) | 248, 356; Draft line 712 | Say that a claim quantifying over transports declares its map class, an unrestricted class being one it may declare, and that an undeclared class is a missing input where the verdict depends on it; list the map class of such claims among the declared inputs. | none | It follows from later lines 248, 356 and 714 once "depends" is read by option A of R2.1; a verdict about a given transport reads no class and stays settled. Depends on R2.1. |
| W2.4 | N2-02 (carried item 4) | Draft line 140 | Say that a composite read by a role comparison sets exactly the ports its two edits set, to the same target sets, and replaces exactly the components they replace. | none | It carries out the answers recorded for batch 1 on masking (only the components assigning the ports set are replaced) and is the reading the IR's composite already uses; it removes two settled wrong verdicts (K1a, K2a) and changes no stated example. |
| W2.5 | N2-04 (carried item 6) | Draft lines 133 and 148 | Read the observation edit in the contract and require it to replace only the reporting component; require an input edit to replace only the component that assigns the port. | none | The answer recorded for R1.1 already puts every comparison under the contract, and the clauses' own words ("change only the reading", "alone") fix what the edits may replace. |

## 6. The later text's positions on open ledger items

| Ledger item | Position | Kept, corrected or reversed | By which question or repair | Note |
|---|---|---|---|---|
| A3 | Unsettled for a missing input, refuted for a silent exclusion (later lines 219, 356). | kept, with correction | R2.5, R2.6 | The overlap of the two clauses and the unreasoned exclusion are settled; under the recommendations the split stands. |
| A4 | A relation not supplied is unstated, not full (later line 117). | kept, with an added rule | R2.1 | The combination rule is added; the kernel's default stays code only. |
| A12 | Question fidelity checked on the in-scope solutions (later line 348). | kept, with correction | R2.2, W2.1 | Typing and the projected map are added; option C of R2.2 would reverse it. |
| B3 | Full coverage off by default; uncovered region reported (later lines 392 to 396). | kept | R2.7 | Option B of R2.7 would reverse it. |
| B6 | (R) carries a declared contract pair and an interpretation (later lines 297 to 301). | corrected | R2.4 | Under option B the interpretation must agree with the translation. |
| B9 | Surprise fails on the selected transport's declared contract (later lines 317 to 323). | kept, with correction | R2.3, W2.2 | What a violation is, and Derivation 4's gloss. |
| A2 | The block witness alone is not enough (later line 354). | kept | R2.9, R2.10 | Strict mode's name stays code only. |
| A5, A6 | No criterion for restatement; the target's answer is what is restated. | corrected | R2.10 | Under option B, a judged clause read through the examples. |
| X8 | A map class may be restricted, declared before fidelity is assessed (later line 248). | corrected | W2.3 | Declaration required where a claim quantifies over transports. |
| B1, CFS-S05 | Replaced by the in-scope per-valuation condition. | corrected | R2.2, W2.1 | |
| B1, CFS-S08 | Carried as (FS) with reporting of the uncovered region. | kept | R2.7 | |
| B1, CFS-S01 | Not carried (NC-F is not the text's reading). | kept, under the recommendation | R2.10 | Option C would reverse it. |

## 7. Register entries

There are none for this batch. D-04's gap is already audit 10's register entry A-03, and no question above opens a new one.

## 8. Choices of theory

| Id | Choice | Stays | Note |
|---|---|---|---|
| T-10 | Fidelity is relative to a declared contract, not to every admitted change. | yes | No option moves it; W2.2 applies it to Derivation 4. |
| T-11 | The scope of a contract is a criticizable choice the semantics records and does not certify. | yes, under the recommendation | Option A of R2.6 keeps it; option C would move it; option B moves it in part, by making a reason a gate. |
| T-16 | A graded claim about information needs a declared measure. | yes | Under option A of R2.1 a missing measure leaves such a claim unsettled. |

## 9. The problems of audit 11

- **Problem 3 (Derivation 4's gloss).** B-08; W2.2.
- **Problem 4 (the induced query's typing).** A-06; R2.2 and W2.1.
- **Problem 5 (the interpretation in (R)).** B-06; R2.4.
- **Problem 6 (violation relative to a query).** B-07; R2.3.
- **Problem 8 (how unsettled combines).** A-08, D-02's residue; R2.1.
- **Problem 9 (the unjustified exclusion has no verdict).** A-05, D-09; R2.6, with R2.5.

## 10. What the audit left unchecked

**(a) The block witness after batch 1** (carried item 3). The audit predates batch 1's definition of setting; N2-01 and R2.9 treat it. **(b) Composites, "assigns", observation and input** (carried items 4 to 6). Raised by batch 1's last sceptic and its open items; N2-02 to N2-04, W2.4, R2.8 and W2.5 treat them. **(c) Whether the faithful coarse example survives in the kernel.** The sceptic's example for D-01 was checked in a script; the kernel run is K2.1.

## 11. Sentences elsewhere that restate what this batch may change

| Later line | What it restates | Follows which question or repair |
|---|---|---|
| 47, 53 | Declared inputs and indices are taken where a claim needs them. | R2.1 |
| 65 | Grievance 4: a quiet exclusion is caught by non-vacuity. | R2.5, R2.6 |
| 83 | Attack A, sufficiency of the five conditions. | R2.9, R2.10 |
| 201 | An identification question computes a fibre. | R2.2 |
| 219 (last two sentences) | Unjustified and silent exclusions; neither becomes an account. | R2.5, R2.6 |
| 236 | A classifier fires when an expectation fails. | R2.3 |
| 323, 325 | Violations inside the history; responses to a violation. | R2.3, W2.2 |
| 352 | The query held fixed and read through the map. | R2.2, W2.1 |
| 362 | Every conjunct is relational. | R2.10 |
| 366, 370 | The table, "p because p", the bell beside the tide. | R2.9, R2.10 |
| 372 | A silently narrowed contract fails non-vacuity. | R2.5 |
| 374 | Breadth read off a transport's range. | R2.2 |
| 382 | The grouping example, with maps applied outside the solutions. | W2.1, R2.3 |
| Draft line 410 | Supports defined from Account. | R2.1 |
| 451, 453 | Identification and information. | R2.2 |
| 467 | (A) for a set-level answer. | R2.2 |
| Draft line 712 | The declared inputs. | R2.4, R2.6, W2.3 |
| 714, 716 | Missing inputs leave verdicts unsettled. | R2.1 |
| Draft line 718 | The dependence order, (A) on the in-scope query induction. | R2.2 |
| 727 | Attack A's classic failures. | R2.9, R2.10 |
| 796 | Derivation 4's consequence. | W2.2, R2.3 |
| 836, 838 | Derivation 10's selected transport and its surprise. | W2.2, R2.3 |

## 12. Hand-off for the code runs

None of these runs was made. Expected results are read from the code and the audit; each run is in both kernel modes unless the row says otherwise.

| Id | What to run | Expected | Bears on | A recommendation rests on it |
|---|---|---|---|---|
| K2.1 | Report 04 run 1 (D-01): `compute_qrange` on `build_part_v_3comp_and_deriv11`'s coarse transport with its deletion contract, and on the sceptic's faithful coarse example (one target component u in {0,1,2}, one model component w in {a,b}). | Whole-domain factorization in both modes; on the faithful example 2 of 5 partition queries kept, against 5 for the identity. | D-01 (code only), R2.2 | no |
| K2.2 | Report 04 run 5 (D-02): `check_account` on `build_w3_01b_resp_table` with one relation entry of a replacing edit removed. | The full relation is used for the missing entry; the verdict is never unsettled. | R2.1 | no |
| K2.3 | Report 04 run 6 (D-11): `evaluate_fs_standard` with one failing pair outside every class, then with every weight zero. | A pass with the uncovered pair listed; zero shares with no refusal. | R2.7 | no |
| K2.4 | `check_account` on a case refuted by (F1), with resource caps small enough that a later stage times out. | "timeout" overall, which is option C of R2.1 for timeouts. | R2.1 | no |
| K2.5 | `eval_noncircular` on `build_w3_03a_p_because_p`. | Strict mode certifies through a deletion witness (option B of R2.9); strengthened mode refutes through NC-F. | R2.9, R2.10 | no |
| K2.6 | `eval_noncircular` on `build_w3_03b_bell_beside_tide`. | Strict certifies; strengthened refutes. | R2.10 | no |
| K2.7 | `check_account` on `build_w3_04b_relabelling_and_ledger`. | Refuted under non-vacuity with defect `relabelling_only`. | D-15 (code only) | no |
| K2.8 | `check_account` on `build_w3_04a_silent_narrowing`. | Refuted under non-vacuity in both modes. | R2.5 | no |
| K2.9 | `derive_roles` on the composite case of script claim K1a, written with a composite tag. | The kernel reads the union of the sub-edits, so it should give W2.4's verdict, not the draft's words. | W2.4 | no |
| K2.10 | `derive_roles` with two port-setting edits naming one component as assigner of u and of x, and w copying x. | w reported downstream of u (no unknown list exists). | R2.8 | no |

No recommendation rests on a run; each option is stated on the text's evidence, and the runs show which option each mode already follows.

## 13. Findings about the code

- The kernel never returns unsettled, and gives a replaced component without an entry the full relation (D-02; ledger A3, A4). Under R2.1 option A it would need a completion test.
- `check_account` returns "timeout" overall after an earlier refutation (R2.1, K2.4).
- `_check_query_factorization` ranges over the whole value space, not the in-scope solutions, and reads single-valued queries only (ledger A12; R2.2). Witness W2-04 encodes the unapproved CFS-S05 and should be re-encoded (D-01).
- `QuestionIR` cannot write an absent scope or an unreasoned exclusion (D-09).
- `evaluate_fs_standard` accepts a measure of zero and is not called by `check_account` (D-11).
- The relabelling-only defect is reported under non-vacuity, where the text puts it under non-circular dependence (D-15).
- Strict mode's block witness accepts a deletion of the answer's own component (N2-01, K2.5).
- `DerivedRolesResult` has no unknown field, and assignment is recorded per edit, not per port (N2-03).

## 14. What this analysis did not check

It did not run the kernel or the tests, so every expected kernel result is unconfirmed. It did not check Parts IX to XIII's uses of violation, surprise or declared inputs beyond section 11, what a relabelling is (D-15), any relational criterion for restatement, or the scripts' small universes against larger ones.
