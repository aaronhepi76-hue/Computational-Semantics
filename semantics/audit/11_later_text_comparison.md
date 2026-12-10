---
title: "Audit 11: The later text of the semantics compared with the baseline"
created: 2026-12-10
status: draft
method: "LLM-assisted. One comparer read both texts in full, with a mechanical word-level comparison as an aid, and set the later text against the open ledger decisions and the entries proposed for the register of gaps. The comparer did not audit the later text in full, proved or tested none of its new clauses, ran no kernel or witness against it, and did not consult the readers, registrars or sceptics, none of whom saw it. The later text was supplied by the owner on 2026-12-10 and is not in the repository at the time of writing; its SHA-256 is bfd540c9d9e85b4ab6cc09b86510adfecdff9599de1c2565bb72a71ed9679c24. Not independently checked. The repository owner has not reviewed this file."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/claude_fable_semantics.md
  - semantics/spec/04_decision_brief.md
  - semantics/audit/09_revision_stocktake/
  - semantics/imports/2026-12-10_cfs_research_review/review/07_prioritized_revisions.md
layer: semantics (audit; comparison of two texts of the semantics; see ADR-0005)
---

# Audit 11: The later text of the semantics compared with the baseline

Nothing in this file edits the baseline, a spec, the kernel or the tests; nothing in it is approved, and it does not decide which text is the baseline.

Terms. "The baseline" is `semantics/claude_fable_semantics.md`; "baseline line N" is a line of it. "The later text" is the owner-supplied file whose checksum is given above; "later line N" is a line of its copy in the repository (see the note below). In tables, B140 means baseline line 140 and L219 means later line 219. "The ledger" is `semantics/spec/04_decision_brief.md`; its open decisions are A1 to A17, B1 to B12, C1 to C10 and X1 to X20. CFS-S01 to CFS-S12 are the candidate strengthenings of spec 01 that ledger item B1 leaves to the owner. Audit 06's six loose spots L1 to L6 are the ledger's CP-L1 to CP-L6. "The registers" are three working files of proposed gap entries, A-01 to A-19, B-01 to B-20 and C-01 to C-20; a sceptic gave each entry one verdict: stands with correction, already in the ledger, deliberate limit, or does not stand. A finding id such as F1-4 names a finding in the twelve reports of `semantics/audit/09_revision_stocktake/` (LA ledger and audits, CD code, PI probe, RV first literature review, E1 and E2 research cluster E, F1 and F2 research cluster F, D1 to D4 the book). "The review" is the imported file `07_prioritized_revisions.md` of package 1; "package 2" is the imported review of the social embedding of understanding; audit 08 verified both. "The book" is David Deutsch's The Beginning of Infinity. The kernel is the harness checking code and the IR its model format. A Marr tag marks a restated empirical claim about cognition and is never the baseline's grain index ℓ.

Note added on 2026-12-10, after this report was written. The later text is now in the repository as `semantics/claude_fable_semantics_later_text.md`, where a twelve-line header precedes the supplied file. A script raised every later-line number in this report by 12, so that "later line N" and "LN" name line N of that file; the comparer's own numbers were those of the supplied file. Baseline line numbers and audit 06's L1 to L6 were not changed, two bare line numbers in section 5 were marked as baseline lines, and the wording is otherwise the comparer's.

## 1. Which text is later

The first reading's figures hold. Its unit, which the word-level comparison calls a paragraph, is a non-empty line of the body, display delimiters included. The baseline body (after its front matter) has 433 such lines and the later text 526; 363 baseline lines recur word for word, all in the same order, and no baseline line is dropped without a rewritten counterpart nearby. So 70 baseline lines are rewritten and 163 later lines are new or rewritten. The body grows from about 16,200 to about 19,800 words. Parts VI and XIII are unchanged.

Evidence that the later text is later:

- Its changes answer, nearly item by item, recommendations written about the baseline after the baseline was imported on 2026-12-05. Audit 08 found the review's theory text identical to the baseline body. The review asks for kind hypotheses (its 1.1), composition conditions (1.2), the (I2) domain (1.3), a test of the added difference in place of CFS-S07 (2) and the six loose spots (3). The later text has each: L160 to L170 and L760 to L768; L127 to L131, L250 to L254 and L850 to L862; L449; L565 to L572; and, for L1 to L6, L297 to L303, L610, L262, L317 to L323, L522 to L524 and L716.
- It uses the repository's own later vocabulary. The masking rule excludes selection on a downstream collider (L146), the case of CFS-S04's Collider Trap witness. Derivation 10 rules out modulo wraparound and hard-wall clamping (L834), the variants the witness builders offer (CD-13). The uncovered region of a graded standard (L392) is CFS-S08, and the convention for a zero Lipschitz constant and step-indexed reactive targets (L496) are CFS-S09. Its social material follows package 2's implications as audit 08 §4.5 summarises them: authorization through the license (L532), a distributed task that is not a distributed knower (L203, L612), and a common-origin rule for receipts (L540).
- It drops a pointer to a companion file that is not in the repository:

Baseline line 19: "For ordinary skill use, consult only the relevant section through `word-list.md`."

Later text line 19: "For ordinary use, consult the part named by the question."

- Rewritten passages show the baseline's wording being edited rather than expanded from scratch: Part V keeps the baseline's phrase about the account being also written in a second form after renaming the quadruple (L330), Derivation 1 keeps the old corollary's first two sentences and then adds a sharper version (L758 to L760), and only the edited Parts II to V lose the blank lines around displays that the untouched Parts keep.

The reverse hypothesis is that the baseline is a cut-down of the later text. It would need someone, before 2026-12-05, to have removed exactly the passages that audits 05 to 07 (2026-12-08 to 2026-12-10), spec 01 and the review later found missing, to have restored the unconditional sentences those audits then criticised, and to have removed references to harness witnesses that did not yet exist. Nothing found supports it. What would tell the two apart is a dated copy of the later text older than the baseline, or a phrase in the later text that presupposes a passage only the baseline has; neither was found. Two points are neutral or cut the other way: neither body carries a date or version label, and the later text has no provenance header, so its date and author are known only from the owner's supplying it.

Conclusion: the later text is a revision of the baseline made after the repository's audits and the imported review. I am highly confident of the direction, on circumstantial but convergent evidence. I cannot say who wrote it. Because its additions track the two packages so closely, it may implement their recommendations; audit 08 found that package 1 adds no fresh formal evidence and that its check script mostly types in its answers, and that package 2 omits counter-evidence and rests one implication on an unchecked book.

## 2. What changed, by Part

| Part | What the later text adds | What it rewrites | What it removes |
|---|---|---|---|
| Front | Nothing. | Reading aid (L19). | The repository's front matter (B1 to B11, not part of the supplied file); the `word-list.md` pointer (B19). |
| 0 | Participant setting as an index (L53); Attack F (L83). | Category sentence made conditional on Derivation 11 (L33). | The unconditional category claim (B33). |
| I | Social and institutional realism (L101). | Nothing. | Nothing. |
| II | Background partition in the organization (L111, L127 to L131); unstated relations (L117); five-clause kind relation with inverses (L158 to L172). | Masking made interventional, with an unknown outcome (L142 to L146). | Masking by holding a port at a value (B140). |
| III | Setting index ζ_p (L189, L197); public agreement against understanding (L203); several contributors to a contract (L209); missing, silent and stated-but-unjustified exclusions (L219). | Question tuple (L189). | Nothing. |
| IV | Map class (L248); background and exposure (L250); composition conditions (L254); population fixed first (L262); social and distributed production (L274 to L280); physical normal operating conditions (L284). | (R) with carrier contract and interpretation (L297 to L305); expectation, violation and surprise named on C_t (L317 to L323). | Faithful on the content's contract (B265); unconditional category (B234); the world must admit (B291). |
| V | Two restrictions, E\|U and E\|⟨Γ⟩ (L330); background in singleton (F1) (L336); in-scope query induction (L344 to L352); restatement sentence (L354); unsettled for undeclared setting or map class (L356); uncovered region (L392). | (F2) and (A) on E\|⟨Γ⟩ (L340, L350); Derivation 1 and 11 references made conditional (L342, L378, L382, L398). | The ground for evaluating on E\|Γ (B299); singleton relation alone (B307); no further condition about kinds (B315). |
| VI | Nothing. | Nothing. | Nothing. |
| VII | (I2) on attainable readings, empty Z (L449). | Nothing else. | Nothing. |
| VIII | Metric and Lipschitz remark; step-indexed reactive target (L496). | Nothing. | Nothing. |
| IX | Routes through participants (L510); faithful checking methods (L518); reason production, evaluation and use (L520); resource and setting index (L524); external reasons (L526); social authorization (L532); shared origin (L540); specification against informal target, evaluator receipts (L542); social distribution of receipts (L544). | Reason use split into paragraphs; recodings limited to those available (L522). | Nothing. |
| X | Setting-indexed deployment (L551); provenances within one history (L557); substantive question construction (L565 to L572); distributed ownership (L582); social supply in episodes (L584). | Origin for contracts needs the new witness (L578). | Ownership not defined by capability (B530). |
| XI | Lineage records pairs (L610); institutional production (L612). | Nothing. | Nothing. |
| XII | Physical organization, normal operating conditions, mechanistic maps (L634 to L638); nonempty input domain (L648); group boundaries (L652); resources and recognizers (L666); time-indexed history (L670). | Population fixed first (L668). | Nothing. |
| XIII | Nothing. | Nothing. | Nothing. |
| XIV | Mechanistic organization in Θ (L707); settings not primitives (L710); new declared inputs (L712); ζ as index, undeclared index missing (L716); group outputs and membership (L720). | Dependence order (L718). | Nothing of substance. |
| XV | Padding sentence in Attack E (L740); Attack F (L742). | Nothing. | Version labels (B662). |
| XVI | Derivation 1 hypotheses (L756 to L768); Derivation 5 condition (L800 to L804); Derivation 8 tractability (L826); Derivation 10 end cells and initial states (L834, L840); Derivation 11 hypotheses and proof (L850 to L881). | Derivations 1, 5 and 11 claims and proofs. | Old Derivation 1 corollary condition (B695); Derivation 5's unconditional claim (B727, B729); unconditional category (B775). |

## 3. Open ledger decisions

"Settled" means that the later text takes a position, not that the owner approved it. Items X1 to X20 carry no options, so a definite position on them is "settled another way".

| Id | Status in the later text | Where | In a few words |
|---|---|---|---|
| A1 | not a matter for the text | none | Kernel mode argument. |
| A2 | touched but not settled | L354 | Structural non-restatement and the block witness are now separate requirements, so a block-removal mode is not the baseline; renaming is kernel work. |
| A3 | settled as the ledger's option 3 (text side) | L219, L356, L716 | Missing input unsettled; silent exclusion fails; undeclared index is a missing input. A stated-but-unjustified exclusion gets no verdict. |
| A4 | settled as the ledger's option 2 (text side) | L117, L219 | Unstated relation is not the full relation and leaves the assessment unsettled. |
| A5 | touched but not settled | L354 | Restatement sentence added; whole-range answers not addressed. |
| A6 | touched but not settled | L354 | Speaks of restating the target's answer, consistent with option 1. |
| A7 | settled as the ledger's option 3 | L131, L336 | Subnetwork background joins every set, singletons included; reverses B307. |
| A8 | touched but not settled | L129 to L131 | Two disjoint kinds, fixed first, visible, never moved silently; no safety condition; answer-defining rules not barred. |
| A9 | untouched | L201 | Same five kinds; exhaustiveness unstated. |
| A10 | not a matter for the text | L123 | Deletion rule as before; no-op edit is IR. |
| A11 | settled as the ledger's option 2 (text side) | L142 to L146 | Masked role unknown, not absent; masking made interventional. |
| A12 | settled as the ledger's option 1 | L344 to L352 | (A) on in-scope solutions. |
| A13 | not a matter for the text | L213 | Contract ids are IR. |
| A14 | not a matter for the text | none | IR operators. |
| A15 | not a matter for the text | none | Deadlines. |
| A16 | not a matter for the text | none | Timeout handling. |
| A17 | not a matter for the text | none | Timeout causes. |
| B1 | settled another way | Parts II, IV, V, VII, VIII, XII, XVI | Carries S02, S03 with the single-part join, S04 revised, S05 scoped, S06, S08's uncovered share, parts of S09; replaces S07; omits S01, S10, S11, S12. |
| B2 | untouched | L725 | No name; drops the version-label clause. |
| B3 | settled as the ledger's option 1 | L392 | Coverage not required; uncovered share reported. |
| B4 | touched but not settled | L834, L840 | Text conventions stated; witness contract is spec. |
| B5 | not a matter for the text | none | Gate design. |
| B6 | settled as the ledger's option 1 | L297 to L303 | Fidelity on a carrier contract with a declared interpretation. |
| B7 | settled as the ledger's option 1 | L610 | Lineage records edit–boundary pairs. |
| B8 | settled as the ledger's option 1 | L262, L668 | Population fixed before Derivation 3. |
| B9 | touched but not settled | L317 to L323, L792 | Part IV names transport, contract, query; Derivation 4 unchanged. |
| B10 | settled another way | L522, L524, L826 | Both options together. |
| B11 | not a matter for the text | none | Reader's guide. |
| B12 | not a matter for the text | none | Limits. |
| C1 | not a matter for the text | none | Spec 03. |
| C2 | not a matter for the text | none | Spec 03. |
| C3 | not a matter for the text | none | Specs. |
| C4 | not a matter for the text | none | Specs. |
| C5 | not a matter for the text | none | Specs. |
| C6 | not a matter for the text | L266, L292 | Induced clauses unchanged; code. |
| C7 | not a matter for the text | none | Spec 03. |
| C8 | not a matter for the text | none | Probe report. |
| C9 | not a matter for the text | none | Harness. |
| C10 | not a matter for the text | none | Witness value. |
| X1 | settled another way | L160 to L170, L760 to L768 | Bijections and alignments stated; one-sentence proof; no controls. |
| X2 | settled another way | L33, L250 to L254, L850 to L862 | Four conditions; empty anchors excluded, not analysed. |
| X3 | settled another way | L449, L496, L648 | (I2) fixed; metric remark kept; (CT2) unchanged, claim requirement added. |
| X4 | settled another way | L565 to L572, L740, L800 to L804 | S07 replaced; Build not first tested; no witness or control. |
| X5 | not a matter for the text | none | Witness encoding. |
| X6 | not a matter for the text | none | Spec wording. |
| X7 | settled another way | L280, L542 | Evaluator provenance and changes recorded; id retention is code. |
| X8 | settled another way | L248, L356, L638 | Map class declared first; experiment not run. |
| X9 | touched but not settled | L518, L542 | Encoding and informal target separated; no informal targets. |
| X10 | not a matter for the text | none | Experiments. |
| X11 | touched but not settled | L532 | Lic mentioned, still undefined; ProducesVia undefined. |
| X12 | settled another way | L274 to L280, L532, L612 | Contributions recorded; authorization through license. |
| X13 | touched but not settled | L203, L612, L652 | No collective knower by default; joint commitment undefined. |
| X14 | touched but not settled | L540 | Dependence stated; no counting rule. |
| X15 | untouched | L437 | Part VI unchanged. |
| X16 | settled another way | L634 to L638, L707 | Objective mechanistic account supplies Org. |
| X17 | not a matter for the text | none | Evidential layers. |
| X18 | not a matter for the text | none | Bibliography. |
| X19 | not a matter for the text | none | Book checks. |
| X20 | touched but not settled | whole text | Reads as the consolidated amendment, unnamed and without its proofs and controls. |

## 4. Register entries

| Entry | Sceptic's verdict | Status in the later text | Where | In a few words |
|---|---|---|---|---|
| A-01 | already in the ledger | closed | L117, L219 | Unstated relations marked; assessment unsettled. |
| A-02 | already in the ledger | partly closed | L354 | Requirements separated; no decision procedure. |
| A-03 | already in the ledger | open | L354 | Restating still undefined for both cases. |
| A-04 | does not stand | partly closed | L280, L518, L542 | Checker provenance recorded; supplier of D unstated. |
| A-05 | deliberate limit | open | L778 | Derivation 2 unchanged. |
| A-06 | deliberate limit | open | L366 | Unchanged. |
| A-07 | deliberate limit | partly closed | L219 | Unreasoned exclusion is a defect; no certifying rule (L213). |
| A-08 | already in the ledger | partly closed | L209, L219, L716 | Contributors recorded; tool-filled defaults unnamed. |
| A-09 | already in the ledger | open | L518 | No relation among readings. |
| A-10 | stands with correction | open | L217 | No partial question. |
| A-11 | already in the ledger | partly closed | L139, L142 to L146 | Masking settled; b against b0 unchanged. |
| A-12 | does not stand | open | L437 | Senses of reach unchanged. |
| A-13 | does not stand | open | L437 | Unchanged. |
| A-14 | does not stand | open | L176 | Unchanged. |
| A-15 | stands with correction | open | L396 | Value tolerance still a bare option. |
| A-16 | does not stand | open | L201 | Unchanged. |
| A-17 | does not stand | open | L502 | Unchanged. |
| A-18 | does not stand | open | L522, L524 | Resource index added; conjectured conventions not addressed. |
| A-19 | already in the ledger | closed | L834, L840 | End cells and factored initial states stated; not executed. |
| B-01 | already in the ledger | closed | L248, L356, L638 | Map class declared before assessment. |
| B-02 | does not stand | open | L740, L742 | Attack F adds more judged words, no judge named. |
| B-03 | does not stand | open | L557 | Retention inside the boundary unsaid. |
| B-04 | does not stand | partly closed | L276, L557 | Contributions recorded; clause order unchanged. |
| B-05 | does not stand | open | L258 | Unchanged. |
| B-06 | deliberate limit | open | L262 | Learning arrangements named; classing unsaid. |
| B-07 | does not stand | open | L264, L276 | Constructed clause unchanged. |
| B-08 | does not stand | partly closed | L209, L582 | Final formulator not presumed constructor; chooser unsaid. |
| B-09 | does not stand | open | L278 to L280 | No list of admissible witnesses. |
| B-10 | does not stand | open | L317 | Still selected or induced only. |
| B-11 | already in the ledger | open | L518, L542 | Informal targets acknowledged, not admitted. |
| B-12 | deliberate limit | open | L720 | Unchanged. |
| B-13 | does not stand | partly closed | L280, L524, L584 | Supplied criticism recorded; independence not required. |
| B-14 | does not stand | open | L675 | Unchanged. |
| B-15 | does not stand | open | L683 | Unchanged. |
| B-16 | does not stand | closed | L652 | Group boundaries; no inference between group and member. |
| B-17 | does not stand | partly closed | L666 | Supplied recognizer's reliability required; alteration unsaid. |
| B-18 | does not stand | partly closed | L542, L670 | Changes recorded; edited checker not named. |
| B-19 | already in the ledger | open | L712 | Reconstruction not a declared input. |
| B-20 | stands with correction | open | L642, L690 | Exec and Enable undefined. |
| C-01 | does not stand | closed | L582, L584, L612, L652 | Groups as systems; several owners. |
| C-02 | stands with correction | partly closed | L520, L532 | Reason use defined; Lic and the rest undefined. |
| C-03 | stands with correction | open | L549 | Problem undefined. |
| C-04 | deliberate limit | open | L553 | Evidence for witnesses unsaid. |
| C-05 | does not stand | partly closed | L524, L584 | As B-13. |
| C-06 | does not stand | open | L580 | Unchanged. |
| C-07 | does not stand | open | L276 | Both clauses restated side by side. |
| C-08 | stands with correction | partly closed | L209, L582 | Contributions recorded; selected proposals unclassed. |
| C-09 | does not stand | open | L561 | Unchanged. |
| C-10 | does not stand | open | L561 | Unchanged. |
| C-11 | does not stand | partly closed | L565 to L572 | Positive test for contract contents only. |
| C-12 | deliberate limit | open | L597 | Unchanged. |
| C-13 | stands with correction | partly closed | L557, L610 | Mixed histories allowed; designed lineages unclassed. |
| C-14 | does not stand | partly closed | L544, L612 | Correction mechanisms named; no loss or grading. |
| C-15 | stands with correction | open | L37 | Unchanged. |
| C-16 | already in the ledger | partly closed | L280, L540 | Shared origin; correlated errors without one uncovered. |
| C-17 | does not stand | open | L538 | Unchanged. |
| C-18 | already in the ledger | partly closed | L542 | Evaluator recorded; supplier of D and execution not. |
| C-19 | does not stand | open | L595 | Unchanged. |
| C-20 | does not stand | open | L91 | Unchanged. |

No entry is made worse in the sense of a gap widened by the new text, but B-02 is repeated in a new place: Attack F rests on the same unjudged words.

## 5. What the later text adds beyond both lists

Each item below is new, is not an answer to a ledger id or register entry, and was seen by no reader.

1. **Social and institutional realism** (L101). Acceptance, understanding, procedure and fidelity can differ, and no endorsement replaces fidelity or an active route. Support: LA-22 and F2-1, which find that the verified material favours only the weakest social claim and shows no individual made redundant [Marr:C]; the commitment adds records, not social constitution of correctness. Against: F1-10 and F2-2 report that baseline line 89's realism takes one side of a contested debate in which objectivity may be inter-subjective; the new commitment keeps that side. Checking needs the owner's intent.

2. **The participant setting ζ_p as part of a question and as a declared index** (L189, L197, L53, L551, L716). Support: F1-2 and F1-16 (silences on whether a system may be a group), F2-3 (a narrow use establishes no permanent inability), and E2-12 and F2-15 (machine proposers succeeded with an external checker [Marr:A]), which fit L551's rule that a capability shown only with an external critic belongs to that setting. Against: none found. Checking needs a witness in which a verdict changes with ζ, a place for ζ in Derivation 5's contract-content and in the kernel's question format, and the owner's intent.

3. **Group outputs, collective knowers and institutional knowledge** (L203, L612, L720). An institution's knowledge must specify access to evidence, competent interpretation, responsibility, retrieval and correction. Support: F1-16 (group knowledge contested; a collective-intelligence factor failed an independent replication [Marr:A]) and audit 08's verified row that a distributed task does not make a distributed knower. Against: F1-2 (groups reached answers no member held [Marr:A]) bears on how demanding the conditions should be. Checking needs definitions of the five conditions and the owner's intent.

4. **Stated-but-unjustified exclusion** (L219), a third kind beside missing input and silent exclusion. Support: PI-7 (probe readings stated fairness criteria) and D1-10. Against: E1-9, E2-6, F1-12 and LA-19, which found baseline line 198's no-certifying-rule stance adequate. Checking needs a stated verdict and the owner's intent.

Later text line 219: "If a supplied claim expressly excludes a region without supplying a reason, the defect is a stated but unjustified exclusion;"

5. **Social and distributed production, and reasons as distinct events** (L274 to L280, L520, L526). A public reason is not presumed the cause of its answer; production, communication, evaluation and use are separated; agreement among artifacts of one process is not independent. Support: F1-1 (reason use as written), F2-11 (retrospective accounts are weak evidence [Marr:A]), E1-3 (two models that erred chose the same wrong answer 60% of the time [Marr:A]) and E1-6. Caution: audit 08 found that package 2's implication on post-hoc reasons rests on a book no record verifies (X19). Checking needs the owner's intent and record fields in the IR.

6. **Normal operating conditions of the physical organization** (L284, L313, L634 to L636), a field distinct from a transport's normal conditions, with its own limit and malfunction sentence. Readers are silent; X16 is adjacent. Checking needs a proof that the two limit and malfunction rules (L305, L636) never disagree, or a stated priority.

7. **Faithful checking methods and encodings** (L518, L542). A failed check criticises a candidate only if the method is faithful to the requirement; consistency with a specification is not capture of the informal target. Support: E1-7, E1-10 and E1-13 (proofs from unfaithful formalisations [Marr:A]). Against: none. Checking needs the owner's intent.

8. **Social authorization and the distribution of receipts** (L532, L544). Support: X12 and F2-2 (whether a license is a social status is open). Against: F2-2 also reports the parity reply, on which one person's dispositions may fix correctness; Lic stays undefined (X11, C-02). Checking needs a definition of Lic.

9. **Attack F** (L83, L742), a new defeat condition on social, institutional and physical realization. No reader saw it; B-02's concern applies. F1-11 (no general relation holds between individual and group rationality) is a candidate source of test cases. Checking needs the owner's intent and a test case.

10. **A narrowed Attack E** (L740). Padding without the local witness is excluded by definition and no longer counts. Against: E2-4 and E2-12 found no clean instance of question-finding to test Attack E, so the narrowing removes the one kind of counterexample in view. Checking needs a padding witness and a near-neighbour control, as the review asked.

Later text line 740: "A syntactic padding case that has no local substantive-construction witness does not answer this attack; it is excluded by the definition."

## 6. What the later text removes or weakens

- The pointer to `word-list.md` and the advice to consult only one section (baseline line 19).
- The unconditional category sentences (baseline lines 33, 234 and 775); each now holds only under Derivation 11's conditions.
- Masking by holding a port at one of its values (baseline line 140). LA-8 found that this reading, unlike the interventional one now adopted, finds the dependence in the Collider Trap.

Baseline line 140: "make the first comparison with \(u'\) held at one of its values, provided the edits being compared leave the values \(u'\) takes unchanged."

- The ground for the fallibility clause, that the conditions are evaluated on E|Γ (baseline line 299); later line 330 keeps the clause without the ground.
- The singleton reading of (F1) without background (baseline line 307), reversed.

Baseline line 307: "For a single component \(k\) the right-hand side is its own relation, \(L_k(\tau(a),\sigma(b))\)."

- The claim that kind needs no further condition (baseline line 315) and that Derivation 1 makes the anchoring argument exact (baseline line 351); both now depend on bijectivity hypotheses.
- Faithfulness on the content's contract in (R) (baseline line 265).
- Surprise as change the world admits, in Part IV (baseline line 291); now a declared contract.
- The sentence that ownership is not defined by the capability it grounds (baseline line 530). Later line 654 keeps the same rule in Part XII.

Baseline line 530: "Ownership is not defined by the capability it is meant to ground (Part XII)."

- Version labels among the things that protect no claim (baseline line 662).
- The old Derivation 1 corollary condition (baseline line 695), replaced by stronger hypotheses, so the corollary covers fewer cases.
- Derivation 5's unconditional claim and its first proof sentence (baseline lines 727 and 729); the claim now holds only where the construction is substantive, and the consequence speaks of questions taken only as inputs (later line 804).

Baseline line 727: "Hence an episode whose originative contribution is a new contract satisfies (G) and, where the other conjuncts hold, (EK)."

- Derivation 11's proof sentences on exposed ports (baseline line 783), replaced by an appeal to exposure completeness.

## 7. Decisions it takes that the ledger left to the owner

- A3: option 3 on the text side (L219, L356, L716).
- A4: option 2 on the text side (L117).
- A7: option 3, background in every (F1) check, singletons included (L336). The ledger said intent decides and preferred option 2 if R2 was meant.
- A11: option 2 on the text side, with CFS-S04's interventional masking (L146).
- A12: option 1 (L348).
- B1: a selection of CFS-S02 to CFS-S09 as listed in section 3, with S07 replaced (Parts II to XVI).
- B3: option 1 (L392).
- B6: option 1, resolved toward a carrier contract (L299).
- B7: option 1 (L610).
- B8: option 1 (L262).
- B9: option 1, in Part IV only (L317).
- B10: options 1 and 2 together (L522, L524).
- X1, X2, X3, X4, X7, X8, X12 and X16: positions as listed in section 3 (L160, L850, L449, L565, L280, L248, L274, L634).

## 8. Problems seen in passing

1. **Background enters (F1) but not (K).** Singleton (F1) now includes subnetwork background (L336), while Derivation 1 still says the left side for one component is its signature, and the signature (K) is the bare relation L_j. Where background constrains a component, (F1) equates joined relations and the kind conclusion no longer follows.

Later text line 756: "For a single component \(k\), the left-hand side is its signature, read at the translated pairs."

2. **Part VI keeps the old restriction.** Supports use E|W with the named background fixed (L407), a notation Part II has now split in two; which background a support includes is not stated.

3. **Derivation 4 is not aligned with Part IV.** L323 speaks of a declared contract, but the claim still reads as below, so B9 is half done.

Later text line 792: "strictly smaller than the contract \(C\) of changes the world admits."

4. **The induced query is typed on valuations.** L348 requires two in-scope valuations with one image to share an answer, but (Q) at L193 is an operation on a whole organization at a pair, not on a valuation.

5. **Two translations in (R).** The interpretation ι maps carrier pairs to content pairs (L299), while the transport's own τ and σ also translate pairs; nothing says they must agree.

6. **Violation relative to a query.** L320 makes a violation a failure of fidelity relative to a query, but L374 says (F1) and (F2) mention no query.

7. **Two limit and malfunction rules.** L305 keys them to a transport's normal conditions, L636 to the physical organization's; a pair inside one and outside the other gets two classifications.

8. **Unsettled has no place in (O) or (E).** L117 and L219 make unstated relations and missing inputs leave assessments unsettled, but (O) at L121 and (E) at L360 remain two-valued.

9. **Stated-but-unjustified exclusion has no verdict.** Non-vacuity (L356) asks only that an exclusion be stated, and L213 still supplies no certifying rule.

10. **Derivation 11's anchors.** The second transport's source is E|⟨Γ⟩ (L850), which contains background components, but the composite anchors through λ(λ′(m)), defined only when λ′(m) lies in Γ. The notation (E|⟨Γ⟩)|V (L856, L875) is not defined, and exposure-complete (L250, L852) is used without a definition.

11. **The category is not shown closed.** Condition 3 of Derivation 11 relates two transports; nothing shows that a composite again meets it with a third, which the category claim at L862 and L33 needs. Graded composition (L398) invokes the conditions pairwise, though they are stated over whole contracts.

12. **Undefined new terms and missing inputs.** The closest prior contract (L565), a different class of accounts (L570), collective knower and competent interpretation (L203, L612) are undefined. The interpretation ι is declared (L299) but absent from the declared inputs (L712).

13. **Part 0 not aligned.** L33 still says that components no admitted change separates are one kind, which the new (K) qualifies by bijectivity; L37 speaks of classes in which questions are inputs, while L804 now says only as inputs; the constitutive conjecture (L39) has no social component for Attack F to test.

A full audit would have to check every quotation-level change against its proof; prove or refute the revised Derivations 1, 5 and 11 and the category claim; build witnesses for the new clauses (unstated relations, the setting index, substantive construction, the map class, normal operating conditions) with near-neighbour controls; recheck every unchanged Part, VI and XIII included, against the new notation for background and restriction; rerun the registers and the ledger against the later text; and say what the kernel and IR would have to change before any harness verdict could be read as a verdict on the later text.
