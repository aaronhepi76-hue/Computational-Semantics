---
title: "CFS revision, batch 4 (the reasoner): analysis"
created: 2026-12-11
status: draft
method: "LLM-assisted. One research agent read the later text in full, re-checked every finding of the batch that no sceptic had judged, trying first to refute it, sorted the standing findings into determined repairs and questions for the owner, and set out the options for each question with their consequences and a recommendation. It ran no kernel code and no test, since no kernel code covers this batch, and its two scripts are small hand-built finite cases, not proofs. It contains no amendment wording. No second agent has checked it, and the repository owner has not reviewed it. Nothing in it is approved."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 4 (the reasoner): analysis

Nothing in this file edits the later text, the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read and what was not

Read in full and in order: the later text (lines 1 to 882). Read in the draft of batches 1 to 3 (`semantics/spec/05_revision/draft/cfs_revision_draft.md`), with its line map: every paragraph an earlier batch changed in Parts 0, II, IV, V, XI, XII, XIV, XV and Derivation 10. In this batch's region later line N is draft line N from Part IX to Part XV, and the draft runs one line ahead in Derivations 5 and 6, which are unchanged.

Also read: the design; the audit's index and the reports and sceptics' verdicts for this batch's findings, with the auditors' scripts; the ledger's sections 2, 7 and 8; section 9 of batches 2 and 3's amendments and their last re-checks; audit 11's section 8 problems 12 and 13; and the register entries named in section 7 and the choices in section 8. In the code, only `DeclaredIndices`, `ConstructionWitness` and the construction-witness tool's input were looked at; nothing was run.

Not read: the stock-take reports themselves (their findings F1-6, F2-2 and others are cited at the strength the audit's reports give them), the research notes, the baseline except where a finding quotes it, and the book. No literature service was used.

## 2. Every finding of the batch

"Judged" means a sceptic of the audit judged the finding. Findings N4-01 to N4-07 are new: six come from the items carried from earlier batches, one from a gap report 01 named in Derivation 5's proof without numbering it, and one from this analysis.

| Id | Judged by a sceptic | Status | Kind | Question or repair | Reason in one sentence | Script |
|---|---|---|---|---|---|---|
| A-04 | yes | stands with correction | question for the owner | R4.7 | Clause 3 of the substantive test, read literally, is met by any added pair, a renamed duplicate included, so the claim that an inert addition fails every clause rests on an undefined word. | `b4_padding_inert.py` |
| C-01 | yes | turns on the owner's intent | question for the owner | R4.7 | Whether an added invariance contrast is substantive construction or padding is decided by nothing in the text. | `b4_padding_inert.py` |
| C-04 | no | stands | question for the owner | R4.8 | The closest prior contract is undefined, and two available priors at the same distance give different verdicts. | `b4_padding_inert.py` |
| C-14 | no | stands | determined repair | W4.1 | Part 0 says the semantics differs from any class in which questions are inputs, while Derivation 5 says only as inputs, and the semantics takes questions as inputs to Account. | none |
| D-13 | no | stands | code only | section 13 | The construction-witness record has no field for the prior contract, the local difference or the edit that removes it, and its tool has no handler. | none |
| C-02 | yes | stands with correction | question for the owner | R4.4, with W4.3 | Lic, Scope, Live and Prem in (K2), and Result and ProducesVia in (EK), are defined nowhere, declared nowhere and placed nowhere, so Derivation 6 fails at them. | none |
| C-06 | no | stands | question for the owner | R4.9 | The five conditions for attributing knowledge to an institution are undefined, and the text does not say whether they are conditions of (EK) or a record. | none |
| C-10 | no | stands with correction | question for the owner (counting) and determined repair (grain) | R4.5, W4.6 | The grain of shared origin is the declared relation's, which the text does not say outright, and no verdict reads shared origin because no rule counts receipts. | none |
| C-11 | no | stands with correction | determined repair | W4.5 | Under the owner's Decision 1 and the answer R4.4 recommends, a license is a declared input that the system's own practice or a declared setting may supply, so whether a lone system can hold one has one answer. | none |
| C-12 | no | stands | determined repair | W4.7 | Several words in the social clauses are undefined or carry a predicate the text excludes, and each has a defined notion that it means. | none |
| A-12 | no | stands | question for the owner | R4.1 | A change to a setting factor can be admitted in a contract only if the factor is part of the target, which the text never says. | none |
| C-05 | no | stands | question for the owner (newness) and determined repair (setting and boundary) | R4.6, W4.8 | Deploy, the repertoire and (New) carry no setting, and on one case newness turns on whether the repertoire is read at the claim's setting. | `b4_reasoner_cases.py` |
| C-07 | no | stands with correction | determined repair | W4.11 | Attack F's second disjunct has teeth only through the attributions the text forces, which it does not name, and its third disjunct is met by every undecomposed system unless read as impossibility in principle. | none |
| C-13 | no | stands with correction | determined repair | W4.12 | The exception reads as a necessary condition and does not conflict with the hidden-profile evidence; what stands is that its routes are undefined. | none |
| D-10 | no | stands | code only | section 13 | The code's question record has no setting field, its declared indices have no setting, and a port map has no declared class. | none |
| N4-01 | no (carried item 2) | stands | question for the owner | R4.2 | Structural non-restatement is a judgment that is neither a declared input nor placed in the dependence order, so where no judgment is made the account has no verdict and Derivation 6 fails at it. | `b4_reasoner_cases.py` |
| N4-02 | no (report 01's gap in Derivation 5, with part of carried item 3) | stands | determined repair | W4.4 | Derivation 5's proof gives the contract-content no value domains or relations, does not say that its representation claim declares a map class and an interpretation, and on a bare membership encoding (New) cannot tell a contract from one that differs by a pair. | `b4_padding_inert.py` |
| N4-03 | no (carried item 4) | stands | determined repair | W4.2 | "Settled" means "not unknown" in the role definitions and "the same under every completion" in the completion rule. | none |
| N4-04 | no (carried item 6) | stands | determined repair for points (a) to (c); question for point (d) | W4.9, R4.3 | Provenance in a mixed lineage holds designers and critics to different conditions, does not say how one provenance per transport is read across two layers, and gives a practice retained by represented criticism the provenance "accidental" by default. | `b4_reasoner_cases.py` |
| N4-05 | no (carried item 7) | stands | determined repair | W4.10 | The sketch sentence of Part XIV can be read as claiming that a sketch's transport factors faithfully whenever there is one, which fails where background compatibility fails. | none |
| N4-06 | no (carried item 8) | stands | determined repair | W4.13 | Derivation 10's closing paragraph calls the constructed candidate an account without the restatement judgment that (E) needs, under the draft as it stands and under every option of R4.2 except C. | none |
| N4-07 | no (found here) | stands | determined repair | W4.14 | Reason use (later line 522) rests on "role bindings" and "the operative deliberative rule", which no line defines, declares or places. | none |

Carried items 1, 3 (apart from Derivation 5) and 5 do not stand as defects of the draft; section 3 gives the reasons.

## 3. The re-checks

### C-04: the closest prior contract

Tried first: a line that defines closeness, or a reading on which the tie cannot arise. Later line 572 rules out one choice only:

Later text line 572: "not against an arbitrarily weaker empty contract invented to make the addition look substantive."

It says nothing about two priors that are both available. Derivation 5's proof (later line 802) speaks of "the closest prior contract" again without a measure. Redone on the auditor's organization (`b4_padding_inert.py`): the constructed contract is {1, ax, az}; the available priors Pa = {1, ax} and Pb = {1, ax, az, ax2}, where ax2 is a renamed copy of ax, are each one pair away. Against Pa the difference az removes candidates (it is substantive on the separating reading of R4.7, option A); against Pb the difference is that ax2 is dropped, and putting ax2 back changes no candidate (inert). The finding stands as stated. The auditor's "against", that Pb already contains az and is plainly the more informative prior, is a reading the text does not state.

### C-14: questions as inputs

Tried first: a reading of later line 37 on which it agrees with later line 804. Read literally, "any class in which questions are inputs" includes the semantics itself, since a question is an argument of Account (later line 330). The intended reading, "only as inputs", is plain from later line 804:

Later text line 804: "A semantics that takes questions only as inputs cannot represent this"

No verdict depends on line 37, and Part 0 promises to state nothing the body does not state more exactly (later line 57). The finding stands as a wording defect, and the repair is determined: line 37 says what line 804 says.

### D-13: nothing a harness could check

Confirmed by reading the record `ConstructionWitness` (`src/fable_harness/ir/primitives.py`, lines 268 to 284) and the tool input `RecordConstructionWitnessInput` (`src/fable_harness/ir/mcp_schemas.py`): there is a field for prior candidate handles but none for a prior contract, the local difference or the edit that removes it. Code only.

### C-06: the five institutional conditions

Tried first: a line that defines them or says what they are. None defines access to evidence, competent interpretation, responsibility for the claim, retrieval or mechanisms of correction. Two readings fit the words. On one, the five are extra conditions of (EK) when s is an institution, and the last sentence of later line 612 supports it:

Later text line 612: "Public acceptance without those organizations is social endorsement, not an instance of (EK)."

On the other, they name what the record of such an attribution must show, and the sentence before supports it:

Later text line 612: "Institutional standing records that history."

Most of the five correspond to something (EK) already requires, but responsibility for the claim corresponds to nothing, so the readings differ on an institution that meets (EK) and has no organization for responsibility. The finding stands (R4.9).

### C-10: shared origin

Tried first: whether the declaration supplies the grain. The relation is declared (later lines 540 and 712), and the kinds of source listed at line 540 say what a declaration records, but the text does not say "distinct causal histories" is read at the declared grain, and read alone it is never met:

Later text line 540: "Independent production requires distinct causal histories, not merely distinct carriers or agents."

The second point stands: no predicate counts receipts, so shared origin changes no verdict (ledger X14). Corrected statement: the relation's grain is the claim's, which the text should say (W4.6), and it changes no verdict unless a counting rule is added (R4.5).

### C-11: the license

Tried first: a definition of Lic. None. The sentence at later line 532 says only that authorization may affect the license a practice grants:

Later text line 532: "Social authorization may affect the license a practice grants an argument"

"May" leaves room for a license no authorization affects, and nothing requires a second participant for (K2). Decision 1 adds no social requirement, so once Lic is a declared input (R4.4) a lone system can hold one whenever its claim states it. Corrected statement: Lic is undefined (C-02, R4.4); whether a lone system can hold a license is settled by Decision 1, and the text should say the license may come from the system's own practice or a declared setting (W4.5).

### C-12: wording slips

Re-read each place. Later line 278 speaks of a cause, a predicate Part 0 says appears nowhere (later line 53); the defined notions it means are an active route and use (Part IX). Later line 526 says a reason from another participant is external "until" it is represented and routed, while later line 580 says outside work stays outside however it is executed inside:

Later text line 526: "A reason supplied by another participant is an external contribution until its representation and active route into the response are established."

The two concern use and ownership, and conflict only in "until". Later line 518 calls a method faithful to a possibly informal requirement, and later line 542 already says how such a gap is treated. The collective words (later lines 203, 612, 720) only deny, and mean a system under a group boundary (later line 652). "Owning the understanding" (later line 582) means deployment; "does work" (later line 578) means the substantive test; the two terms of later line 544 contrast and name a part of the setting. The dropped reason for a represented target is carried by later lines 264 and 272, so that item does not stand. The rest stands, each with a defined notion it means (W4.7).

### A-12: the setting and the target

Tried first: a line that makes a setting factor part of the target. Later line 197 says the setting is an organization, that each included factor has ports and admitted changes, and:

Later text line 197: "A claim that a social factor matters must admit a change to it or mark the factor as fixed background."

A contract is a set of edit and boundary pairs of the target (later line 191), and declared background belongs to an organization (later line 129), so the sentence can be met only if the factor is a component or port of the target, or of an organization joined with it. The text never says which. No condition of (E) reads the setting; a setting changes an account's verdict only through later line 356's rule that an undeclared setting on which the verdict depends leaves it unsettled. The finding stands (R4.1).

### C-05: setting, boundary and newness

Tried first: whether later line 716, which makes the setting an index of every claim, already puts it in Deploy. In principle it does, but (New) reads a repertoire built from earlier states, and on the finding's case (`b4_reasoner_cases.py`, part 3) a system that used c only with an outside critic and later builds it alone has c new if the repertoire is read at the solitary setting, and not new if read over every setting. Later lines 524 and 551 point to the first reading without stating it for (New). That part needs the owner (R4.6). The second part, setting against boundary, is settled by the text's own words: outside work stays outside (later line 580), and what is supplied from outside belongs to the setting:

Later text line 666: "A recognizer may be socially or institutionally supplied, but then it belongs to the declared setting"

So the boundary decides ownership and the setting records conditions; that part is an unstated relation with one reading (W4.8).

### C-07: Attack F

Tried first: the forced attributions the auditor lists. They exist: an imagined critic is owned (later line 580), relay gives (EK) to no one (draft line 610), a final presenter inherits nothing (later line 582), outside diagnoses stay outside (later line 276), and no member's capability follows from the group's (later line 652). So the second disjunct can be tested, though the attack does not name them. The third disjunct reads:

Later text line 742: "Equally exposed is a physical attribution whose mechanistic decomposition or map class cannot be stated independently of the desired verdict."

Under the answer recorded for R3.1 an unsupplied decomposition leaves a verdict unsettled (draft line 638); read as "not yet stated", the disjunct would make every undecomposed system a defeat, so only "cannot in principle" is consistent. Corrected statement: the second disjunct is testable on the forced attributions, and the third must be read as impossibility in principle; both repairs are determined (W4.11).

### C-13: the group exception

Tried first: the logic of "not ... unless". The sentence says that inferring a group's capability from one member's account requires the routes; it does not say the routes suffice:

Later text line 652: "A group's retained capability is not inferred from one member's private account unless the required distribution and retrieval routes are present."

Group capability still needs (CT1) and owned capability under the group's boundary (later lines 642 and 654), so the routes license nothing alone, and the sentence agrees with the hidden-profile finding the auditor cites (stock-take F1-6, a meta-analysed result [Marr:A]). The conflict does not stand; what stands is that the routes are undefined, and the sentence before names what they mean (W4.12).

### D-10: no field for the setting or the map class

Confirmed by reading `DeclaredIndices` (`src/fable_harness/ir/primitives.py`, lines 344 to 351): grain, boundary, continuity, contract and standard, and no setting. Code only.

### N4-01 (carried item 2): the judged clause

Re-checked on the draft. Draft line 362 makes structural non-restatement a criticizable judgment; the dependence order (draft line 718) says "(E) depends on those" with no judgment; the declared inputs (draft line 712) do not list it; Derivation 6 (later line 808) claims every predicate is defined from the primitives, indices and declared inputs; later line 53 and draft line 710 say that everything else is derived. The completion rule (draft line 714) reaches only listed inputs, indices, unsupplied relations, unsupplied decompositions and unsupplied admitted changes, so a missing judgment is none of them, and an account whose other conditions hold has no verdict the rule can give (`b4_reasoner_cases.py`, part 1). The item stands as a new finding (N4-01, question R4.2).

### N4-02: Derivation 5's proof

Report 01 found three gaps in the proof at later line 802 and numbered no finding. Re-checked. First, the contract-content has ports and components but no value domains or relations, which (O) needs:

Later text line 802: "It is then a \(D\) in the sense of (O)."

Second, the proof's step "Deploy, Build, and New apply" says nothing of the map class and interpretation that (R) now needs (draft lines 248 and 299). Third, on the bare membership encoding a value relabelling carries {1, ax} onto {1, ax, az} (`b4_padding_inert.py`), so (New) could not tell them apart; pair-valued domains admit no such relabelling. The claim is conditional and existential, so the claim stands and the repair is determined: exhibit one adequate encoding (W4.4).

### N4-03 (carried item 4): the word "settled"

Confirmed. Draft line 150 uses "settled" for "not unknown":

Draft line 150: "is settled wherever every way of settling the unknown parts gives the same verdict, and is unknown otherwise."

Draft line 714 makes "unknown" one of the verdicts compared for a role, so a role unknown under every completion has the settled verdict "unknown":

Draft line 714: "for a role, unknown is one of the verdicts compared."

No verdict differs between the two lines. The change that alters least is at draft line 150, which is one clause of the role paragraph, while draft line 714 states the rule for every kind of verdict (W4.2).

### N4-04 (carried item 6): provenance in a lineage

Read draft line 610 with Part IV's clauses (later line 258, draft lines 260 to 266, later lines 268 and 270). Encoded as boolean tests in `b4_reasoner_cases.py`, part 2.

- (a) The designed variant. Part IV's clauses, read in order (later line 258), give constructed provenance only to a transport an episode's witness prepares with a represented target (draft line 264); draft line 610 gives a designed variant constructed provenance without saying so, so a "design" with no witnessed episode would be constructed there and accidental by Part IV (part 2, last case). The paragraph defers to Part IV ("layer by layer"), so the text decides it. Determined (W4.9).
- (b) One provenance per transport. Part IV's rule speaks of a transport of a physical system:

Later text line 258: "A transport \(t\) between organizations of a physical system has exactly one provenance, determined by the process that produced it in the physical module."

Read as two systems under two boundaries (the practice at the lineage, the variant under its designer), each transport has one provenance; read as one transport, Selected applies first and the designer's provenance cannot stand (part 2). The answer recorded for R3.6 requires the first reading, and the text allows it (later line 276). Determined (W4.9).
- (c) A designer whose design precedes the comparisons is not in the selection history's record unless the designer also takes part. Determined (W4.9).
- (d) A practice retained by represented criticism, prepared by no witnessed episode. Selected fails (a member represents it), Constructed fails (nothing prepares it), and Induced, Declared and Accidental are read in order, so the draft's fallback gives "accidental" (part 2, first case):

Later text line 270: "None of the above: a physical transport with no producing history of these kinds"

The Induced clause also says that a learner that retains among candidates by a condition is a selection process (draft line 266), which on one reading would make such a critic's retention selection, against the Selected clause's ban on a member who represents the transport. The text does not decide which, and the same gap, for contracts, is register entry G-02. This point needs the owner (R4.3).

### N4-05 (carried item 7): the sketch sentence

Draft line 716 says a sketch's transport factors through a transport from the completion to the sketch:

Draft line 716: "through which the sketch's transport from the target factors under the composition conditions (Derivation 11)."

As maps the composite always exists (draft line 252), but Derivation 11 gives its fidelity only under its conditions, and background compatibility fails where the completion's assembly background (draft line 127) constrains a component the sketch's transport reads. Read as "faithful because it factors" the sentence claims too much; read as a conditional it is true. The repair is wording only (W4.10). No other sentence of this batch's parts speaks of composition in Derivation 11's sense (searched "compos", "model of a model", "category").

### N4-06 (carried item 8): Derivation 10's closing paragraph

The paragraph (draft line 843) says the content's candidate is an account:

Draft line 843: "that candidate is an account because the candidate of \(S_1\) is one and \(r\) carries the one onto the other (Derivation 8)."

Draft line 841 shows (F1), (F2), the query and a block witness, but no line makes the restatement judgment (E) has needed since R2.10, so the candidate has no verdict as the draft stands. The repair is determined under every option of R4.2 but C: the derivation supplies the judgment, whose ground is in the example (the persistence components carry positions from velocities and initial states and do not contain the occupancy answer) (W4.13). The recommended options of R4.6 and R4.11 leave the rest of the paragraph unchanged.

### N4-07: two names in reason use

Found while re-reading Part IX for C-02. Later line 522 defines reason use through a structural map that "preserves role bindings" and sends content changes to "the changes specified by the operative deliberative rule". Neither phrase is defined, declared or placed. Both have a reading in the text: the roles of a criticism are its target, alleged defect, grounds and connection (later line 512), and a rule by which a response suborganization operates is a component of its organization (Part II, "a changed rule is a changed component", later line 123). The finding stands and its repair is a cross-reference to those readings (W4.14).

### Carried items that do not stand

- **Item 1 (undefined names of the base).** Batch 2 defined assignment and the composites (draft lines 111, 140, 144). The only uses in this batch's parts are "a cause's assignment" (draft line 77), which agrees with the definition, and "a composition of content-preserving transfers" (later line 553), which composes transfers, not edits.
- **Item 3 (representation claims without a class or an interpretation).** Later lines 508, 516 to 522, 549, 553, 610 and 675 are definitions or schemata whose instances include representation claims, which draft lines 248 and 299 already bind to a class and an interpretation. Derivation 5 is taken up as N4-02. Whether a representation claim is a mechanistic claim for Part XII is decided by the text's words:

Draft line 248: "A claim that ranges over transports, other than a mechanistic claim, such as a representation claim (R)"

Draft line 638 speaks of an account that attributes an algorithm or organization to a physical system, and (R) attributes none: it reads the organization the physical module supplies (later line 313) and declares the class of its own transport. No amendment is needed, which agrees with ruling 6 of batch 3.
- **Item 5 (roles of a port whose component assigns another port).** No claim in Parts IX to XV or Derivations 5 and 6 reads a role of Part II; "input" at later lines 508 and 664 is an ordinary word.

## 4. Questions for the owner

The questions follow the order in which the theory depends on them. "The kernel" means the harness's two modes; no code covers Parts III's setting, IX, X, XI or XIII, so for most options no code covers anything.

### R4.1: are the setting's factors part of the target?

**Question.** When a claim says a social factor matters, is that factor a component or port of the question's target, so that a change to it is an admitted edit of the contract?

**Settles.** A-12; the reach of Attack F's first disjunct.

**Depends on.** Nothing. R4.6 is independent of it.

**Evidence of the owner's intent.** Later line 101 says the setting is represented "by organizations and admitted changes", and later line 197 that each factor "has ports and admitted changes" and is changed or marked as fixed background. Admitted changes are a contract's edits of the target (later line 191) and background is an organization's (later line 129), so those words hold only if the factor is in the target. The setting also remains a declared index (later line 53, draft line 716). Decision 1 rules out a new social requirement; neither option adds one.

**Option A.** A factor a claim says matters is part of the target; a change to it is an edit in the contract, a factor held fixed is declared background, and the setting index marks which components are setting factors. Where a claim depends on a setting the target does not include (Deploy, capabilities), the setting stays an index and an undeclared one leaves the verdict unsettled. (E) needs no new conjunct: an account that models the factor wrongly fails (F2) on the edit that changes it. No derivation changes. Cost: socially dependent targets grow larger.

**Option B.** The setting stays an index only; a factor's mattering is shown by declaring the claim at two settings that differ in it. No condition of (E) reads the setting. Cost: later line 197's "admit a change to it" changes meaning, and mattering is asserted by comparison, never checked by fidelity.

**Option C.** Leave it and say the text does not decide where a setting's factors sit. Cost: later line 197's requirement cannot be met as written.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: later lines 101 and 197 hold as written only under option A.

**What would show the recommendation to be wrong.** The owner's word that the setting is never part of what an account must match, or a place in the text where a social factor is said to matter while the target lacks it.

### R4.2: the judged clause, Derivation 6 and the declared inputs

**Question.** Is the judgment that a component does not merely restate the answer a declared input of an account claim, so that where it is missing the account is unsettled exactly when its verdict depends on it?

**Settles.** N4-01 (carried item 2); the entry for (E) in the dependence order.

**Depends on.** The answers recorded for R2.10 and R2.1, not reopened except as option C. It decides W4.13.

**Evidence of the owner's intent.** The owner's list of declared inputs already holds a criticizable judgment of the same kind:

Later text line 712: "the scope of a contract and what makes a restriction appropriate (Part III);"

Later text line 213: "the semantics records the restriction and supplies no rule that certifies it."

Draft line 362 puts the restatement judgment beside that appropriateness judgment. Later line 53 says everything else is derived and Derivation 6 shows it.

**Option A.** List the judgment among the declared inputs and place it under (E) in the dependence order. Missing it, an account whose other conditions fail is settled false and one whose other conditions hold is unsettled (`b4_reasoner_cases.py`, part 1). Derivation 6, later line 53 and draft line 710 hold as written. Every positive account verdict must then state the judgment: Derivation 10 (W4.13), Part VII's expansion (later line 467), and the complete tables (later lines 366 and 727), whose wording already makes it in effect. Kernel: neither mode reads such a judgment; the strengthened mode applies rule NC-F instead. Cost: one more stated input.

**Option B.** Keep the judgment outside the inputs and narrow Derivation 6, later line 53 and draft line 710, saying an account without the judgment has no verdict. Cost: a fourth outcome beside settled and unsettled, carried into (S), (B), (D), (K1), Build and (EK), which the answer recorded for R2.1 was meant to prevent.

**Option C.** Reverse R2.10 and adopt a relational test such as the kernel's rule NC-F. Derivation 6 holds unchanged. Cost: it reopens an earlier answer (batch 2's amendments 2.20 and 2.31 redone), and the only relational test on record over-rejects the case recorded in ledger item A5.

A fourth option, moving the judgment out of (E) altogether as R2.6 did for scope, is not offered: it would let "p because p" pass, against later lines 354 and 370.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: later lines 213 and 712 treat a judgment of the same kind as a declared input with no certifying rule.

**What would show the recommendation to be wrong.** The owner's word that restatement is to be decided by a rule, or a case where supplying the judgment as an input lets a plainly restating candidate pass.

### R4.3: what provenance does a choice or a critical retention give?

**Question.** When a participant retains, by criticism that represents it, a candidate someone else prepared, does that retention give the item a provenance of its own?

**Settles.** N4-04 point (d); register entry G-02.

**Depends on.** The answer recorded for R3.6 and ruling 8 of batch 3, not reopened except by option B; W4.9.

**Evidence of the owner's intent.**

Later text line 209: "The person who states the final formulation is not presumed to have constructed it."

Filling a format is not by itself construction (later line 555), and producing, evaluating and using a reason are separate (later line 278). Against: criticism is central to construction (later lines 93, 264) and anticipated criticism is owned (later line 580).

**Option A.** A bare choice or retention prepares nothing and gives no provenance: the item keeps what its preparation gave it, the critic's part is recorded as an evaluation, and where nothing prepared it Part IV's clauses give "accidental", which the text says plainly. The Induced clause's learner (draft line 266) is read as representing neither transport nor condition. G-02 closes: a contract one party writes and another chooses has the writer's provenance. No derivation changes. Cost: a practice of blind variation kept by deliberate criticism is accidental, which a reader may count against Attack F.

**Option B.** Retention by represented criticism counts as preparing, so the chooser constructs and owns the item. It widens the constructed clause (draft line 264) and reverses ruling 8 (amendment 3.11 redone). Cost: the line later lines 209 and 555 draw between choosing and constructing moves.

**Option C.** Leave the clauses and say the semantics does not class such an item, narrowing "exactly one provenance" (later line 258) to transports a clause classes. Cost: Part IV's rule and later line 35's "accidental" become partial.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent (later lines 209, 278, 555), not decisive; it is also the least change.

**What would show the recommendation to be wrong.** The owner's word that selecting among offered candidates by criticism is construction, or a place where a bare chooser is said to have found a question.

### R4.4: the undefined names of standing and of created knowledge

**Question.** Should Lic, Scope, Live and Prem of (K2), and Result and ProducesVia of (EK), be defined, declared as inputs, or left undefined with Derivation 6 narrowed?

**Settles.** C-02 (as corrected); G-04; ledger X11; audit 11 problem 12 for these names.

**Depends on.** R4.2 for the list's shape. It decides W4.5.

**Evidence of the owner's intent.**

Later text line 595: "A correct account that produced nothing, an act that repaired without an account, and a repair produced through use of an account are three different attributions."

ProducedBy is defined there as an active route from the change to the repair. The text gives no material for defining a license or its premises, and its rule for what it does not supply is to declare it (later line 47).

**Option A.** Define ProducesVia as ProducedBy whose active route passes through the system's deployment of c, and Result as the contents represented by carriers the change's history produced; declare license, scope and premises with their liveness as inputs of a standing claim; place all in the dependence order. Derivation 6 holds; Derivation 10 needs its repair's route to pass through the deployed simulation, which its episode supplies. Cost: two short definitions and four list entries.

**Option B.** Declare all six. Cost: (EK)'s central relation, production through the account, is supplied by the claimant instead of read from the history.

**Option C.** Leave all six undefined and narrow Derivation 6, later line 53 and draft line 710. Cost: undefined relations beside the two primitives.

**Recommendation.** Option A.

**Basis of the recommendation.** For ProducesVia and Result, evidence of the owner's intent (later line 595); for the four names of (K2), default: least change that keeps Derivation 6 true, by later line 47's rule.

**What would show the recommendation to be wrong.** The owner's word that the license is to be defined (say from Part VII's constitutive rules), or that ProducesVia means reason use rather than a route through deployment.

### R4.5: does shared origin change any verdict?

**Question.** Should receipts sharing an upstream source be counted once by a rule, or should the text say that no verdict counts receipts?

**Settles.** C-10's second part; ledger X14.

**Depends on.** Nothing.

**Evidence of the owner's intent.** None that decides: later line 540 records shared origin, and no predicate counts receipts.

**Option A.** Add a counting rule. No derivation changes. Cost: a clause nothing reads, against the design's economy rule.

**Option B.** Say that no verdict counts receipts and that shared origin is recorded for criticism. No verdict changes. Cost: X14 stays open, said to be open.

**Recommendation.** Option B.

**Basis of the recommendation.** Default: least change.

**What would show the recommendation to be wrong.** A predicate that counts receipts, or the owner's wish for one.

### R4.6: are deployment and newness relative to the setting?

**Question.** Is the repertoire that (New) reads made of what the system could deploy at the claim's own setting?

**Settles.** C-05's first part.

**Depends on.** Nothing.

**Evidence of the owner's intent.**

Later text line 551: "A capability demonstrated only with an external prompt, tool, or critic is a capability of the system under that setting, not automatically of the system without them."

Later line 524 says an outside critic does not "retroactively establish that capacity in the solitary setting", and later line 716 makes the setting an index of every claim.

**Option A.** Deploy, the repertoire and (New) are read at the claim's declared setting. A content deployed before only with outside help is new at a setting without it (`b4_reasoner_cases.py`, part 3); the record shows the help (later line 584). Derivation 10 is solitary and unchanged. Cost: origin can be credited for a content met before with help.

**Option B.** The repertoire unions all settings; the content is not new. Cost: help in one setting counts as capacity in another, against later lines 524 and 551.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: later lines 524, 551 and 716.

**What would show the recommendation to be wrong.** The owner's word that newness is a property of the system across all its settings.

### R4.7: which additions to a contract are inert?

**Question.** Is an added pair under which solutions change and the answer does not (an invariance contrast) substantive, while a renamed duplicate and a pair that changes no solution are inert?

**Settles.** A-04 (as corrected), C-01; the padding exclusion of Attack E; ledger X4 and B1's S07.

**Depends on.** Nothing. R4.8 depends on it.

**Evidence of the owner's intent.**

Later text line 572: "An inert addition or relabelling fails every clause because removing it leaves the inquiry unchanged."

Later text line 201: "Two questions with the same \(D\) and different \((C,\mathcal Q)\) are different questions"

Derivation 5 (later line 802) excludes "an unexercised addition", which in the review behind X4 meant an edit whose solutions equal the identity's.

**Option A.** Read the clauses as separating: removing a difference counts only if it changes which candidates satisfy the fidelity and question conditions; an inert addition is one that changes none. Duplicates and no-op pairs are inert; an invariance contrast is substantive. On the finite case (`b4_padding_inert.py`) az is substantive, ax2 and az0 inert, and later line 572 holds. Derivation 5 holds as a conditional claim (W4.4). Cost: small new contrasts are not excluded.

**Option B.** As A, and an invariance contrast is also inert. On the case az, az0 and ax2 are all inert. Cost: questions of independence ("does the period depend on the mass?") are never question-finding, which Attack E's first disjunct would count against Derivation 5.

**Option C.** Keep clause 3 literal: every addition is substantive. Cost: it withdraws later line 572, and question-finding becomes trivial to attribute, which Attack E names as a refutation.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent (later lines 201 and 572 together), and the least change. The evidence does not exclude B; C-01's sceptic found the text open.

**What would show the recommendation to be wrong.** The owner's word that a contrast under which the answer does not move is padding, or a plain case of padding that option A counts as substantive.

### R4.8: which prior contract counts as the closest?

**Question.** Must a constructed contract differ substantively from every prior contract available to the episode, rather than from one chosen as closest?

**Settles.** C-04; part of audit 11 problem 12.

**Depends on.** R4.7.

**Evidence of the owner's intent.** Later line 572 forbids choosing a weak prior to flatter the addition and speaks of what was "actually available"; later line 565 names "the closest prior contract" with no measure.

**Option A.** Test against each available prior, "available" meaning in the repertoire before the episode (as (New) reads it). On the case the constructed contract fails against Pb. Cost: more comparisons.

**Option B.** Closest by fewest differing pairs, each tie tested. Cost: a measure the text does not give.

**Option C.** The prior is a declared input of the witness. Cost: the claimant chooses the comparison, which later line 572 means to prevent.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: later line 572 bars choosing the comparison, and only option A leaves none to choose.

**What would show the recommendation to be wrong.** The owner's word that "closest" is the contract the episode began from.

### R4.9: conditions or record for knowledge attributed to an institution

**Question.** Are access to evidence, competent interpretation, responsibility, retrieval and correction extra conditions of (EK) for an institution, or what its record must show?

**Settles.** C-06; part of audit 11 problem 12.

**Depends on.** Nothing.

**Evidence of the owner's intent.** Later line 612 says institutional standing "records" a history; Decision 1 adds no institutional requirement.

**Option A.** A record: (EK) with the institution as s under its boundary, whose record must show the five organizations; a record missing one leaves the verdict unsettled where it depends on it, as a lineage claim without its pairs. No derivation changes. Cost: responsibility is required in the record only.

**Option B.** Five further conjuncts of (EK), each defined. Cost: an institutional requirement, which Decision 1 excludes, moving toward choice T-08.

**Option C.** Leave and say the five are named, not defined. Cost: no verdict rule for an attribution the text describes.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: later line 612's "records" and Decision 1.

**What would show the recommendation to be wrong.** The owner's word that an institution with no mechanism of correction cannot know even when (EK) holds.

### R4.10 (register G-03): a question whose constraints are still open

**Question.** Should the text represent a question with open constraints as a contract-organization with several solutions, or leave it open and say so?

**Settles.** G-03.

**Depends on.** W4.4, which makes such an organization available without claiming anything about it.

**Evidence of the owner's intent.** None that decides; later lines 189 and 217 treat questions as fixed.

**Option A.** Close it: closing a constraint is an edit, and with a witness and a substantive difference a construction. Cost: a new representational claim.

**Option B.** Say question-finding is represented once contract and query are fixed, and open-constraint questions are not represented.

**Recommendation.** Option B.

**Basis of the recommendation.** Default: least change.

**What would show the recommendation to be wrong.** The owner's wish to represent ill-defined problems.

### R4.11 (register G-06): "problem" in the definition of Deploy

**Question.** Should "problem-directed activity" and "recognized difficulty" be tied to a question's obligations, or left in their ordinary sense and said to be so?

**Settles.** G-06.

**Depends on.** Nothing.

**Evidence of the owner's intent.** Obligations are "being addressed or protected" (later line 195) and Attempt uses c "to address p" (later line 574), which suggests option A without stating it.

**Option A.** Problem-directed activity addresses some question's obligations; a recognized difficulty is an obligation represented as failing. Deploy narrows; Derivation 10 holds. Cost: a definition the owner did not write.

**Option B.** Say the words are read in their ordinary sense. No verdict changes.

An option adopting the book's definition of a problem would move the theory toward the book and is not offered.

**Recommendation.** Option B.

**Basis of the recommendation.** Default: least change.

**What would show the recommendation to be wrong.** The owner's word that Deploy requires addressing a stated question.

### R4.12 (register G-07): Enable and Exec

**Question.** Should Enable be defined as usability under enabling conditions and Exec placed among the physical module's admitted processes?

**Settles.** G-07; C-02's part about Enable.

**Depends on.** Nothing.

**Evidence of the owner's intent.**

Later text line 699: "In (U1) and (U2), \(\chi\) ranges over enabling conditions under which the enabled task is usable by the system (Part XII)"

The physical module lists "admitted processes" (later line 707).

**Option A.** Close it as those lines read. Derivation 6 holds for (U1) to (U3) and (CT1); no verdict changes. Cost: one sentence.

**Option B.** Leave it and narrow Derivation 6.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: later lines 699 and 707.

**What would show the recommendation to be wrong.** The owner's word that Enable means more than usability.

### R4.13 (register G-08): "at least half of creativity"

**Question.** Should Part 0's quantity be replaced by the body's structural claim, or kept and said to be emphasis?

**Settles.** G-08.

**Depends on.** Nothing; W4.1 changes the same sentence.

**Evidence of the owner's intent.** Part 0 promises to state nothing the body does not state more exactly (later line 57) and refuses measures of worth (later line 47); the body says only that finding and answering are on one footing (later line 804).

**Option A.** Replace the quantity by the structural claim. No verdict changes.

**Option B.** Keep it and say it is not a measure.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: later lines 47 and 57.

**What would show the recommendation to be wrong.** The owner's word that the quantity is a claim the body should support.

## 5. Determined repairs

Each repair is described, not worded. "Later lines" gives the later text's numbering; where an earlier batch changed the paragraph, the draft's line is named.

| Id | Findings | Later lines | Kind of change, in one line | Derivations touched | Why it does not change what the theory claims |
|---|---|---|---|---|---|
| W4.1 | C-14 (with R4.13 on the same sentence) | 37 | Part 0's contrast class becomes semantics that take questions only as inputs. | none | It says what Derivation 5 (later line 804) already says; no verdict reads Part 0. |
| W4.2 | N4-03 | draft 150 | The role paragraph's "settled" is replaced by "not unknown" in sense, so that "settled" keeps the completion rule's one meaning. | none | No verdict differs between the two lines; only a word's double use goes. |
| W4.3 | C-02 (with R4.4) | 47, draft 712, draft 718 | The declared-input list and the dependence order gain whatever R4.4's answer makes inputs or defined names, and the list is said to be the complete list the completion rule reaches. | 6 | It lists what the claims already need; Derivation 6's claim is kept, not widened. |
| W4.4 | N4-02 | 800 to 804 | Derivation 5's proof gives the contract-content pair-valued port domains and component relations, says its representation claim declares a class and an interpretation, notes the bare membership encoding fails (New), and reads "inert" by R4.7's answer. | 5 | The claim is conditional and existential; exhibiting one adequate encoding completes the proof and asserts nothing new. |
| W4.5 | C-11 | 532 | The text says a license may come from the system's own practice or from a declared setting. | none | Decision 1 already excludes a requirement that a community confer it; the sentence states the consequence. |
| W4.6 | C-10 (grain) | 540, 712 | "Distinct causal histories" is read at the grain of the declared shared-origin relation, which the text says where it states the relation. | none | No verdict reads shared origin (R4.5); the reading is the only one on which the sentence can be met. |
| W4.7 | C-12, ledger X9, X13 (words only) | 203, 278, 518, 526, 544, 578, 582, 612, 720 | Each slip is pointed at the defined notion it means: active route and use for "cause" (278); ownership, not use, for "until" (526); the leaves of later line 542 for an informal requirement (518); a system under a group boundary for the collective words; deployment for "owning the understanding" (582); the substantive test for "does work" (578); a part of the setting for the two terms of 544. | none | Each slip already has one reading in the text's defined notions; no condition is changed. |
| W4.8 | C-05 (setting and boundary) | 580, 666, 716 | The text says the boundary decides ownership and the setting records the conditions, outside participants included, under which a claim is made. | none | It states the relation later lines 580 and 666 already use. |
| W4.9 | N4-04 points (a) to (c) | draft 610, 258 | The lineage paragraph says a designed variant is constructed only under Part IV's constructed clause, that the practice and the variant are transports of two systems under two boundaries, each with one provenance, and that a designer outside the comparisons is not a member of the selection history. | 3 (reading of provenance only) | The paragraph already defers to Part IV ("layer by layer"); the answer recorded for R3.6 requires the two-boundary reading. |
| W4.10 | N4-05 | draft 716 | The sketch sentence is read as a conditional: when Derivation 11's conditions hold, fidelity of the factors gives fidelity of the sketch's transport. | 11 (reference only) | It claims what Derivation 11 proves, not more. |
| W4.11 | C-07 | 740, 742 | Attack F names, as examples, the attributions the text forces (owned imagined critic, relay, final presenter, outside diagnoses, group capability), and its third disjunct is read as a decomposition or class that cannot in principle be stated independently of the verdict. | none | The examples are already forced by the body; the in-principle reading is the only one consistent with the completion rule and draft line 638. |
| W4.12 | C-13 | 652 | The required routes are the communication routes, records and resource access the group's boundary declaration identifies, and the sentence is said to state a necessary condition. | none | The sentence before names those routes; the logic of "not ... unless" already gives a necessary condition. |
| W4.13 | N4-06 | draft 843 | Derivation 10 supplies the restatement judgment for the content's candidate, with its ground (the persistence components carry positions from velocities and initial states and contain no occupancy answer). | 10 | (E) has needed the judgment since the answer recorded for R2.10; the derivation supplies it and its conclusion stands. Not needed under R4.2's option C. |
| W4.14 | N4-07 | 522 | "Role bindings" are the roles of a criticism (later line 512) and "the operative deliberative rule" is the rule component of the response suborganization (Part II). | none | Cross-references to notions already defined. |

## 6. The later text's positions on open ledger items

| Ledger item | Position | Kept, corrected or reversed | By which question or repair | Note |
|---|---|---|---|---|
| X4 (Build check and padding) | The substantive test of later lines 565 to 572, with an inert addition failing every clause, excludes padding without Build. | corrected | R4.7, R4.8, W4.4 | Under R4.7 A the exclusion holds for duplicates and no-ops; section 10 shows Build cannot carry it. |
| X7 (question-finding as an act) | Finding a question is an act on the same footing as answering one (later line 804). | kept | none | Unchanged by every option. |
| X9 (faithful to an informal requirement) | Consistency with a formal specification is not capture of the informal target (later line 542). | kept, with a wording repair | W4.7 | Later line 518's "faithful" is pointed at later line 542. |
| X11 (defined names of standing) | Lic, Scope, Live, Prem, Result and ProducesVia are used undefined. | corrected (depends on the owner's answer) | R4.4, W4.3 | Recommended: two defined, four declared. |
| X12 (who can license) | Authorization may affect a license (later line 532); no second participant is required. | corrected | R4.4, W4.5 | Decision 1 settles it for the lone system. |
| X13 (collective subjects) | No collective subject is posited; group capability is under a group boundary (later lines 612, 652). | kept, with a wording repair | W4.7, W4.12 | |
| X14 (shared origin) | Shared origin is recorded, counted nowhere. | depends on the owner's answer | R4.5 | Recommended: say no verdict counts receipts. |
| B10 (single reasoner) | The later text gives a single reasoner the role the owner chose in Decision 1. | kept | none | Decision 1. |
| B1, S07 (padding) | Inert additions fail every clause. | corrected | R4.7, R4.8 | As X4. |
| B1, S10 (both production and use) | Later line 342 requires both a production history and use. | kept | none | |
| B1, S11 and S12 (harness items) | The later text omits them, as harness matters. | kept | none | Section 13 lists the code. |

## 7. Register entries

- **G-02 (a contract chosen by one party and written by another).** Question R4.3; recommended: close it by stating that a bare choice gives no provenance and the writer's provenance stands.
- **G-03 (a question whose constraints are still open).** Question R4.10; recommended: leave it open and say so.
- **G-04 (undefined names of (K2) and (EK)).** Question R4.4; recommended: close it, two names defined and four declared.
- **G-06 ("problem" in Deploy).** Question R4.11; recommended: leave it open and say so.
- **G-07 (Enable and Exec).** Question R4.12; recommended: close it from later lines 699 and 707.
- **G-08 ("at least half").** Question R4.13; recommended: close it with the body's structural claim.

## 8. Choices of theory

None of this batch's recommended options moves a choice of theory. The table says which non-recommended options would.

| Choice | Stays | Note |
|---|---|---|
| T-01 (two primitives, everything else derived) | yes | R4.2 A and R4.4 A keep it by declaring inputs; R4.2 B and R4.4 C would narrow its statement. |
| T-04 (creativity as construction under criticism) | yes | R4.3 B would widen construction to bare critical choice. |
| T-05 (question-finding as a creative act) | yes | R4.7 C would make it trivial; R4.7 B would exclude invariance questions. |
| T-06 (knowledge creation by owned episodes) | yes | R4.6 B would deny origin to a learner who rebuilds alone. |
| T-07 (no collective subject) | yes | Unchanged by every option. |
| T-09 (settings as indices) | yes | R4.1 A adds a role for setting factors in the target without removing the index. |
| T-12 (no measure of worth) | yes | R4.13 A removes Part 0's one quantity. |
| T-02, T-08 | decided: stay | R4.9 B would move toward T-08 and is not recommended; R4.11's noted option would move toward the book and is not offered. |

## 9. The problems of audit 11

- **Problem 12 (undefined names of Parts IX to XI).** Covered here by R4.4 (the names of (K2) and (EK)), R4.8 (closest prior), R4.9 (competent interpretation) and W4.7 (the collective words and "cause"); the interpretation ι was taken up by batch 2.
- **Problem 13 (Part 0's restatements).** The contrast class is W4.1, the quantity is R4.13, and the attack's third point is corrected by the audit's own reading (C-07, W4.11); the rest was batch 1's (draft lines 31 and 59).

## 10. What the audit left unchecked

Whether Build (later line 555) rejects padding. Read textually: Build excludes, as not binding construction, a value of its kind placed in a format that a selected or induced process supplied. A padded contract made by adding a renamed duplicate pair to a format the system constructed is not excluded by that clause, and a genuine contrast added to a selected format is excluded by it as well. So Build neither closes padding nor separates padding from finding; padding is excluded only by the substantive test of later line 572 read as R4.7 recommends. On the bare membership encoding, (New) cannot tell the prior from the constructed contract either (`b4_padding_inert.py`), which is why W4.4 gives pair-valued domains. Whether the harness rejects padding is a code question (section 13), and no code covers it.

## 11. Sentences elsewhere that restate what this batch may change

| Later line | What it restates | Follows which question or repair |
|---|---|---|
| 37 | the contrast class of question-finding | W4.1, R4.13 |
| 47 | declared inputs | R4.2, R4.4, W4.3 |
| 53 | everything else derived | R4.2, R4.4 |
| 101, 197 | the setting as organization | R4.1 |
| 203, 612, 720 | the collective words | W4.7 |
| 209 | the final formulator | R4.3 |
| 276 to 280 | social histories of reasons | R4.3, W4.7 |
| draft 354, draft 362, 366 | the restatement clause and its examples | R4.2 |
| 467, 727 | positive account verdicts | R4.2 |
| draft 610 | lineage provenance | W4.9, R4.3 |
| draft 710, draft 712, draft 714, draft 718 | derivation, inputs, completion, order | R4.2, R4.4, W4.3 |
| draft 716 | the setting index and the sketch | R4.6, W4.10 |
| 740, 742 | Attack F | W4.11 |
| 800 to 804 | Derivation 5 | R4.7, R4.8, W4.4 |
| 808 | Derivation 6 | R4.2, R4.4 |
| draft 843 | Derivation 10's closing paragraph | W4.13, R4.6, R4.11 |

## 12. Hand-off for the code runs

No code run is needed for this batch. The kernel covers none of the setting, newness, provenance in a lineage, (K2), (EK) or the substantive test, so no option can be checked against either mode. The one place the kernel bears on an option is R4.2's option C (rule NC-F of the strengthened mode), whose behaviour was recorded in batch 2's runs; no recommendation rests on a new run.

## 13. Findings about the code

- **D-10.** The question record has no setting field, `DeclaredIndices` has none, and a port map has no declared class; an undeclared index cannot be represented as missing.
- **D-13.** `ConstructionWitness` and its tool input record prior candidate handles only: no prior contract, local difference or removing edit, and the tool has no handler. A padding witness (a renamed duplicate) and a control (an invariance contrast) would be the first tests once R4.7 is answered.
- Further items the recommended answers would need: an input for the restatement judgment (R4.2); fields for license, scope and premises, and a production-via relation (R4.4); a setting on Deploy and the repertoire (R4.6); provenance indexed by boundary for lineages (W4.9); and a record of the five institutional organizations (R4.9). None exists.

## 14. What this analysis did not check

The padding script encodes (F2) and (A) only, not (F1), and its universes are small; its claims are about those cases. The reasoner-cases script encodes the clauses as boolean tests and checks their order, not their meaning. No kernel code or test was run. The stock-take reports, the research notes and the book were not consulted; claims attributed to them are at the strength the audit's reports give. Draft paragraphs outside the batch's parts were read only where cited.
