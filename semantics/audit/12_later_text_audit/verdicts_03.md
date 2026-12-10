---
title: "Later-text audit, verdicts on report 03"
created: 2026-12-10
status: draft
method: "LLM-assisted. One sceptic tried to refute each finding of report 03 that its auditor rated serious, by reading the later text in full, redoing each argument and checking what the finding cites. A finding the sceptic could not confirm does not stand. No second sceptic checked a verdict, and the repository owner has not reviewed it."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
layer: semantics (audit of the later text; see ADR-0005)
---

# Later-text audit, verdicts on report 03

This file judges findings C-01 and C-02 of report 03 (`semantics/audit/12_later_text_audit/03_reasoner_social_physical.md`), the two its auditor rated serious; nothing here is approved, and it contains no amendment wording.

Terms used below. *Later line N* is line N of `semantics/claude_fable_semantics_later_text.md`; *baseline line N* is line N of `semantics/claude_fable_semantics.md`. *The register* is audit 10 (`semantics/audit/10_revision_gap_register.md`); *audit 11* is the comparison (`semantics/audit/11_later_text_comparison.md`), whose section 8 lists thirteen *problems*; *the ledger* is `semantics/spec/04_decision_brief.md`. *The four clauses* are the numbered conditions of substantive question construction at later lines 567 to 570. A *prior contract* C0 is the contract the episode had before the construction, and an *added pair* is an edit–boundary pair of the new contract that C0 lacks. My own check is `.superpowers/audit/2026-12-10-revision/scratch_audit_C/sceptic03_padding_check.py` (standard library only); I also ran the auditor's `audit_c_checks.py` in the same folder and read its `derivation6_steps.txt`.

## C-01: turns on the owner's intent

Checked: I read the later text in full and reran the auditor's check 2, then wrote a second check that tries three added pairs against the prior contract {1, ax} of the auditor's organization (ports x, y, z; y = x; query: the values y takes). The added pair az, which sets z to 1, changes the target's solutions but not the queried answer; az0, which sets z to its baseline value, leaves the solutions exactly as the identity edit does; ax2 duplicates ax. On every reading, removing any of the three leaves the answers at the remaining pairs unchanged, so clause 1 fails for all three unless the answer profile is read as a function whose domain is the contract, a reading on which every addition whatever passes clause 1 and which later line 572 itself rules out. Read as "removing it changes which candidates can be tested apart", clauses 3 and 4 are met by az (the answering simple models y = f(x, z) shrink from four to two) and by neither az0 nor ax2 (four to four). I also read audit 05 finding L4-08, stock-take finding LA-14 (report 01), ledger item X4 and audit 11's item 10 on the narrowed Attack E; the book has nothing to say on this formal point.

Reason: The finding's computation is right, but its conclusion does not follow as stated, for three reasons. First, the edit az is not "unexercised" in the sense audit 05 L4-08 proposed for that word (an edit whose image on the solutions equals the identity's); that case is az0, and the four clauses, on the separating reading, already reject it and the duplicate ax2. What az adds is an invariance contrast: it makes every account answer correctly that y does not move when z does, and whether that is padding or a small genuine question is exactly what the text leaves open. Second, the finding says the exclusion at later line 740 holds only if *inert* is an extra restriction, but the first sentence of later line 740 excludes only padding "that has no local substantive-construction witness"; a case like az, which on the literal reading has a witness under clause 3, is not excluded by that sentence but put to the test of its second sentence:

Later text line 740: "A genuine case that possesses the local witness and plainly is not question-finding would count."

So line 740 is not contradicted, whichever way az falls; at worst Attack E is then decided by an unjudged *plainly* (register entry T-01). Third, later line 572 glosses *inert* by its own test:

Later text line 572: "An inert addition or relabelling fails every clause because removing it leaves the inquiry unchanged."

Removing az does change the contract, which is part of the question at later line 189, so on that gloss az is not inert and line 572 is not falsified by it. Two places in the later text may do the excluding work that the finding says is missing, and neither is decisive: later line 802 names "an unexercised addition" without defining it, and Build at later line 555 says that filling a format with a value of the kind it was built to take is not a nontrivial binding construction, which may rule out appending an ordinary port-setting edit to a contract whatever the four clauses say:

Later text line 555: "a binding is constructed when the episode prepares one the format did not already supply."

What remains true, and is a defect on one of the two readings, is this: neither *inert* (later line 572) nor *unexercised* (later line 802) is defined, and clause 3, read literally, is met by any added pair that some candidate could fail at, so whether an added invariance contrast is substantive construction or padding is decided by nothing in the text. On the reading where it is padding, the four clauses do not exclude it and only Build or a judged case under later line 740 could. On the reading where it is a genuine if small question, the text is consistent and only its two undefined words need fixing. The kind of repair, on either reading, is a definition of the excluded additions; I give no wording.

Severity: moderate. The finding called it serious; it is not, because the four clauses do reject the Sol-identical and duplicated additions audit 05 had in view, the remaining case is one on which reasonable readers differ, and Build at later line 555 may exclude it independently.

Question for the owner: When a constructed contract adds a pair under which the target's solutions change but the queried answer does not (an invariance contrast, such as setting a port the query never reads), is that addition substantive question construction under clause 3, or is it the inert or unexercised addition that later lines 572 and 802 mean to exclude?

## C-02: stands with correction

Checked: I searched the later text by name for Lic, Scope, Live, Prem, Usable, Result, ProducesVia, Enable, Attempt, CreativeCriticalEpisode, Exec, *license*, *closest prior*, *class of accounts*, *competent interpretation* and ι, and read the declared inputs (later line 712), the indices (later line 716), the dependence order (later line 718) and Derivation 6 (later lines 806 to 812). Lic, Scope, Live and Prem occur only at later lines 528 to 532, Result and ProducesVia only at later lines 603 and 604, and none is defined, listed at later line 712 or 716, or placed at later line 718, which also omits (K2) (it places (K1) and then moves to Deploy). I compared baseline lines 495, 552 to 553 and 735 (the same names and the same claim, word for word), and read register entries G-04 and G-07, stock-take finding LA-15 (report 01), ledger item X11 and audit 11's problem 12. The book has nothing to say on this formal point.

Reason: The core claim stands, and Lic is a clean counterexample. Derivation 6 claims:

Later text line 808: "Every predicate in Parts II–XIII is defined from"

and its proof appeals only to the dependence order. The license in (K2) is a predicate of Part IX that is neither defined nor declared nor placed, and the later text, far from supplying it, uses it again:

Later text line 532: "Withdrawing a premise removes a license; it does not make the conclusion false."

The one reading that would rescue Lic, that it is read off the declared participant setting because "a practice" grants it (later lines 532 and 197), is not stated anywhere, and the list at later line 712 does not say it is open-ended in a way that would let any undefined name count as declared. Several of the finding's further items, however, are weaker than it says. Enable has a reading in the text, which the register's sceptic already used to shrink G-07:

Later text line 699: "In (U1) and (U2), \(\chi\) ranges over enabling conditions under which the enabled task is usable by the system (Part XII)"

*A different class of accounts* (later line 570) is readable from (E) itself as the set of candidates that satisfy Account for the question, so it is not a clear counterexample. The five institutional conditions of later line 612 count against Derivation 6 only if an attribution of knowledge to an institution is a predicate rather than a record requirement, which the text does not decide (that is finding C-06's question, not a settled failure). The interpretation ι (later line 299) is placed at later line 718 and called declared, so it is at most a gap in the list, as the finding concedes. Finally, the failure is almost wholly inherited from the baseline and already recorded: register G-04 and G-07, ledger X11 and audit 11 problem 12 all name it; what the later text adds is the undefined *closest prior contract* (later line 565), which enters the definition of substantive question construction and so is a further predicate-level gap.

Severity: moderate. Derivation 6 underwrites the two-primitives claim at later lines 53 and 705 to 710, and Lic's undefined status hides the open question whether a license is a social status (ledger X12, stock-take F2-2); but the defect is in a meta-claim about the definitions, its repair is a matter of defining or declaring names, no other derivation or verdict depends on it, and it is already on the record.

Corrected statement: Derivation 6 (later lines 806 to 810) fails as stated. Lic, Scope, Live and Prem in (K2) at later line 530, and Result and ProducesVia in (EK) at later lines 603 to 604, are defined nowhere in the later text, are not among the declared inputs (later line 712) or indices (later line 716), and are not placed in the dependence order (later line 718), which also omits (K2); later line 532 uses the license again without defining it. This failure is inherited unchanged from the baseline (baseline lines 495, 552 to 553 and 735) and is already recorded as register G-04, ledger X11 and audit 11 problem 12. The later text adds one further undefined name inside a defined predicate, *the closest prior contract* (later line 565). Enable (later lines 690 and 693) is a weaker case, since later line 699 gives it a reading; *a different class of accounts* (later line 570) is readable from (E); the five institutional conditions (later line 612) are a failure only if institutional knowledge attribution is a predicate; and ι (later line 299) is placed in the order and called declared, so its absence from later line 712 is a gap in a list, not a counterexample.

Would show it is not a defect: the owner states that Lic, Scope, Live, Prem, Result, ProducesVia and the closest prior contract are declared inputs supplied by the claimant or by the declared participant setting, and that the list at later line 712 is meant to be open, so that Derivation 6's "declared inputs" covers them.
