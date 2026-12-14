---
title: "CFS revision, final check: the rest of the text and its bookkeeping (Parts 0, I and IX to XV against the body)"
created: 2026-12-11
status: draft
method: "LLM-assisted. One fresh research agent read the draft alone and in order, then compared every restating sentence of Parts 0, XIV and XV with the body, checked that every name is defined before use, that every clause the amendments added is used, that the text says nothing about its own history, that every reference points where it says, and that every recorded answer is carried out. It consulted the record of the batches only afterwards. It did not re-verify the mathematics of Parts II to VIII or of the derivations, ran no script of the batches, read the batches' analyses and amendment files only where a point needed them, and did not read the stock-take, the research notes or the book. A sceptic then judged what it rated serious (03_verdicts.md). The repository owner has not reviewed it."
checked: "semantics/spec/05_revision/draft/cfs_revision_draft.md (generated from the later text and the amendments of the batches)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, final check: the rest of the text and its bookkeeping (Parts 0, I and IX to XV against the body)

This report reads the generated draft of the revised semantics, judges Part 0, Part I and Parts IX to XV against the body and keeps the bookkeeping of the whole text; nothing in it is approved, and the owner has reviewed none of it.

Throughout, "draft line N" is a line of `semantics/spec/05_revision/draft/cfs_revision_draft.md`, "later text line N" a line of `semantics/claude_fable_semantics_later_text.md`, and "baseline line N" a line of `semantics/claude_fable_semantics.md`. An id of the form FR-NN names a finding of this report. An id of the form R4.2 names a question of the ledger's table "Questions of the repair batches", and "the answer recorded for R4.2" is the answer left to the recommendation there; none of these answers is the owner's. "Ruling N of batch K" is a ruling the ledger records under "Batch K: rulings made in the owner's place". An amendment is named by its number (for example amendment 4.10), as the difference file gives it.

## 1. What was read and what was not

Read, in this order: the draft in full, from its line 1 to its line 883; the table of all 168 amendments at the head of `draft/difference_from_later_text.md`, with their decision lines and reasons, and the old and new paragraphs of the amendments that a point below turns on; `00_index.md` in full; section 8 of the ledger (`semantics/spec/04_decision_brief.md`) from "Decisions the owner has taken" to the end of the section, with the rulings, the sceptics' findings and the open points of batch 4 in full and the open points of batches 1 to 3; sections 3 and 11 of the design; and, for single points, the record of batch 1 on Attack C (`batch_1/04_verdicts.md`), the text of amendment 4.59 in `batch_4/03_amendments.md`, and the audit sceptic's verdict on finding C-02 (`semantics/audit/12_later_text_audit/verdicts_03.md`). Short searches of the draft for words and references were made with the standard shell tools; no script was written to a file.

Not done: Parts II to VIII and the derivations of Part XVI were read as the body that the other Parts must agree with, and their internal soundness is left to the first reader; where a point below touches a derivation (Derivations 6, 8 and 10), it is reported for the bookkeeping and the first reader's judgment governs its mathematics. No script of the batches was run. Not every one of the 168 amendments was read in its old and new wording; for most, the table's reason and the draft as it stands were enough to say what the clause does and what uses it. The stock-take, the research notes and the book were not read, as the brief asks. The kernel and the tests were not run or read.

## 2. Findings

| Id | Rating | Draft lines | Check | Finding in one sentence | Known |
|---|---|---|---|---|---|
| FR-01 | moderate | 31, 37, 51, 710 | a, h | Part 0 and the summary in Part XIV describe the class as fixed by change-fidelity, two primitives, indices and derivation, and do not mention the declared judgments on which every positive account, deployment and complete-episode verdict now rests. | consequence of the answers recorded for R2.10, R4.2 and R4.11 (ruling 3 of batch 4 keeps lines 51 and 710 as they are) |
| FR-02 | minor | 33, 266 | b | The word "kind" names both an edit-signature class of components and a provenance of a transport. | new (the later text has both uses) |
| FR-03 | moderate | 35, 801 | a, h | Part 0 says the semantics represents the finding of a question without the limit Derivation 5 now states, that a question whose constraints are still open is not represented. | consequence of the answer recorded for R4.10 and of ruling 11 of batch 4 |
| FR-04 | moderate | 45, 614, 626, 708, 712 | a, f | The inputs "a measure of worth" of Part 0 and Part XIV can be read as the normative relation, which Part XI calls a declared input while Part XIV makes it a primitive. | recorded as open (ruling 14 of batch 4, fifth point) |
| FR-05 | moderate | 51, 712, 716 | a | The list of indices omits the time index and the resource index that the body uses, and boundary, continuity, setting and scope are listed both as indices and as declared inputs. | new |
| FR-06 | moderate | 69, 374 | a, h | Two sentences give a positive verdict on a proof as an explanation or as satisfying (E) without the restatement judgment or the other conditions the body requires. | new |
| FR-07 | minor | 81, 733 to 744 | a | Part 0's summary of the attacks calls anything beyond Attacks A to F a detail, though Part XV lists the mathematical-error clause among the load-bearing claims, and it omits Attack D's fourth case. | new |
| FR-08 | moderate | 264, 508, 516 to 522, 553 | b, g | "Represented" has a defined sense in "represented target" (carried as input to another process) and the sense of (R), and Parts IX and X do not say which they use. | new |
| FR-09 | moderate | 311, 610, 666 | f | The outcome words "unknown" (for representation) and "incomplete" (for a selection claim) lie outside the defined vocabulary of verdicts and outside both rules for combining unsettled parts. | new (the later text has both) |
| FR-10 | moderate | 530, 536, 538, 664, 718 | b | "Usable" has three senses (an argument application, a receipt, a task), and a receipt's usability is given only by exclusions. | new (the later text has it) |
| FR-11 | moderate | 549, 559, 565 | b, g | The repertoire reads "deployable in some nontrivial use respect", which nothing defines, and since deployment now needs a stated integration judgment, every newness verdict reads such judgments for prior contents. | new |
| FR-12 | moderate | 133, 553, 563, 576, 580 | b | Several names are used before their definition with no pointer: the contract C (line 133), "owned" in Build (line 553) and the label (G) (line 563). | new (the later text has them) |
| FR-13 | moderate | 584, 601, 712, 718, 720, 843 | a, c, h | The text never says whether a creative critical episode, which (EK) reads, is a complete critical episode, so the recognized-difficulty judgment is either read by no claim or missing from (EK)'s place in the dependence order. | new |
| FR-14 | minor | 610 | e | "Recorded layer by layer (Part IV)" points at Part IV, whose layers are the primitive and simulation layers, for a rule about boundaries. | new |
| FR-15 | moderate | 612 | f, h | Known slip: the institution paragraph calls the attribution unsettled where a conjunct of (EK) depends on an unstated organization, where the completion rule says where the verdict depends on it. | recorded as open (ruling 13 of batch 4), corrected in the closing batch |
| FR-16 | minor | 687, 712 | a | The explanatory contents and challenges specified independently of the candidate are not named in the list of declared inputs, though the list's last sentence reaches them. | recorded as open (ruling 14 of batch 4, first point) |
| FR-17 | moderate | 714 | a, f | The completion rule names the kinds of verdict it reaches, and on a closed reading the verdicts of representation, standing, receipts, repair, capability and universality escape it. | recorded as open (ruling 14 of batch 4, second point) |
| FR-18 | moderate | 718, 811 | a, i | The dependence order, on which Derivation 6's proof rests, leaves out reason use, active routes, ownership, scrutinizability, expectation, violation and surprise, Attempt and achievement. | new; the record calls finding C-02 amended |
| FR-19 | moderate | 731, 767, 773 | a | Attack C's case neither matches the hypotheses of Derivation 2 (it asks both sides of the background condition and none of the correspondence conditions) nor says why it differs. | recorded in part (`batch_1/04_verdicts.md`, re-check of amendment 1.31) |
| FR-20 | moderate | 362, 825 | a, h | Derivation 8 says of none of the three declared judgments what line 362 says of the restatement judgment, and its proof treats every transported datum as an equality or existence claim. | recorded as open for two of the judgments (ruling 14 of batch 4, third point) |
| FR-21 | serious | 549, 843 | h | Derivation 10 concludes that (EK) holds while its hypotheses state neither the declared use task nor the retained capability that deployment requires, so by line 549 its conclusion is unsettled. | recorded in part (ruling 14 of batch 4, fourth point names the use task) |
| FR-22 | minor | 843 | b | Known slip: the carrier's contract is written with the letter o though the carrier is named q. | recorded as open (ruling 13 of batch 4), corrected in the closing batch |

### FR-01: moderate

Text:

Draft line 37: "transports between organizations checked by change-fidelity alone"

Draft line 51: "Everything else is derived, in the order Part XIV states."

Draft line 710: "Account, from fidelity under change (E)."

Against: the account clause makes one conjunct a stated judgment and not a condition on relations under change, and makes that judgment a declared input (draft line 362, under the answers recorded for R2.10 and R4.2); deployment and a complete critical episode take two further judgments as declared inputs (draft lines 549 and 584, under the answer recorded for R4.11 as ruling 3 of batch 4 reads it).

Draft line 362: "The judgment is a declared input of an account claim (Part XIV)"

Why it matters: Part 0's section "What is primitive, what is an index, and what is derived" (draft line 51) sorts everything into three classes and has no place for a declared input, and the constitutive conjecture (draft line 37) says the class is characterized by change-fidelity alone. The body now rests every positive verdict on an account, on deployment and on a complete critical episode on a judgment that the claimant states and the semantics never checks; Part XIV does say so (draft line 712), and Derivation 6 (draft line 809) names declared inputs, but the two sentences that a reader meets first do not. A candidate that "satisfies all four while plainly explaining nothing" (draft line 37) is, under the body, kept out by such a judgment, which is not among the conjecture's four items. The ledger records the matching consequence for Attack A (what the sceptics found against R4.2). For it: Part XIV's summary (draft line 710) continues with "from those", and the next paragraph lists declared inputs, so a reader of Part XIV is told; ruling 3 of batch 4 chose to keep lines 51 and 710 as the owner's statement.

Known: the consequence of the answers recorded for R2.10, R4.2 and R4.11; ruling 3 of batch 4 keeps draft lines 51 and 710 deliberately. That the conjecture's item (ii) at draft line 37 reads more narrowly than the body is not stated in the record.

What a repair must do: either Part 0 says, in the theory's own voice, that some claims take stated inputs that are neither primitives, indices nor derived, and which those are in kind, or the record states that Part 0 is meant to be read with Part XIV's list. The first changes no claim; the choice between the two is the owner's, since ruling 3 kept the sentences.

### FR-02: minor

Text:

Draft line 33: "The kinds are told apart by their histories, not their outputs, and the semantics keeps them apart (Part IV)."

Draft line 266: "An induced transport takes its builder's kind"

Against: draft lines 31, 59 and 170 define a kind as an equivalence class of components under the edit-signature relation.

Why it matters: two sentences after Part 0 defines a kind by edit-signatures, it uses the same word for the five provenances, and Part IV does again. A reader cannot misread a verdict from it, but Attack C and Derivation 1 make "kind" a technical term whose elimination is a claim of the theory.

Known: new; the later text has both uses (later text lines 35 and 266).

What a repair must do: use one word for a provenance and keep "kind" for the edit-signature class. Determined.

### FR-03: moderate

Text:

Draft line 35: "can be found as well as answered, and the semantics represents both (Part III, Derivation 5)."

Against:

Draft line 801: "a question whose constraints are still open is not represented as a content, and its finding is not claimed."

Why it matters: Part 0 restates Derivation 5 without its limit. The two do not contradict each other on a careful reading, because Part 0 defines a question as its target, scope and query, so a question whose constraints are still open is not yet a question in Part 0's sense; ruling 11 of batch 4 rests on that reading. But Part 0 also says that a class which takes questions only as inputs "cannot represent question-finding", and the case the semantics leaves unrepresented is the formation of a question before its contract and query are fixed. The ledger records (under R4.10) that this is the central case in the research on problem finding, so Part 0's sentence is loose exactly where the body is exact.

Known: the consequence of the answer recorded for R4.10 and of ruling 11 of batch 4, which leaves Part 0's sentence as it is.

What a repair must do: Part 0 states the limit that Derivation 5 states, in the theory's own voice, or the owner confirms ruling 11. A choice for the owner, since ruling 11 decided against changing the sentence.

### FR-04: moderate

Text:

Draft line 45: "Where a claim needs one of these, the semantics takes it as a **declared input** and marks the place (Parts XI, XIV)."

Draft line 712: "a probability of truth, a merit function or a measure of worth (Part 0), which no definition of the semantics reads."

Against:

Draft line 614: "the semantics takes a **normative relation** \(\mathcal N\) as a declared input and marks the place (Part XIV)."

Draft line 708: "It is taken as an input and never derived"

Why it matters: Part 0 sends the reader to Part XI for a measure of worth; Part XI takes the normative relation as "a declared input" where a claim invokes worth; Part XIV makes the same relation one of the two primitives, distinct from the declared inputs ("Besides the two primitives", draft line 712), and lists "a measure of worth" among the declared inputs that no definition reads. A reader cannot tell whether a measure of worth is the normative relation (a primitive) or a separate declared input, and Part 0's list ("an objective aesthetics ... a ranking of thinkers") is longer than Part XIV's entry, which names three of the five. No verdict changes, because neither the normative relation nor a measure of worth is read by any definition.

Known: recorded as open (ruling 14 of batch 4, fifth point).

What a repair must do: say once whether a measure of worth is the normative relation or a further input, call the normative relation by one status throughout (a primitive taken as input), and make Part 0's list and Part XIV's entry name the same items. Determined.

### FR-05: moderate

Text:

Draft line 670: "Fidelity claims then carry a time index"

Draft line 524: "The tractability claim and the reason-use claim must use the same resource index."

Against: the list of indices (draft line 716, and Part 0 at draft line 51) names grain, boundary, continuity, contract and setting only. Draft line 500 also gives a tractability claim "a resource index (Part XII, grades)". Separately, draft line 712 lists "the system boundary, continuity and resource contract of an attribution" and "the participant setting" and "the scope of a contract" among the declared inputs, while draft line 716 calls boundary, continuity, contract and setting indices, "not primitives".

Why it matters: by Part XIV's own plan the indices are collected there, and an index that has not been declared is a missing input when the claim needs it (draft line 716). A time index and a resource index are used by the body and are in neither list, so the completion rule reaches a missing one only through the catch-all sentence of draft line 712. The double listing of boundary, continuity, setting and scope does not change a verdict, since both routes lead to the completion rule, but the three classes of Part XIV are not disjoint.

Known: new.

What a repair must do: list every index the body uses, or say that the time and resource indices are instances of a listed one, and say whether an item listed both as an index and as a declared input is the same thing under two names. Determined.

### FR-06: moderate

Text:

Draft line 69: "A proof explains, relative to a question, when its components respond to those edits as the target structure does (Part VII)."

Draft line 374 says that a proof answering why something follows under given rules satisfies (E) for that question.

Against: under the answer recorded for R4.2 a positive verdict on an account states the restatement judgment.

Draft line 362: "a positive verdict on an account states it."

Part VII's own case (draft line 467) states the judgment and checks all five conditions.

Why it matters: both sentences give a positive verdict on an account (draft line 374 by name, draft line 69 as "explains") with neither the judgment nor non-circular dependence, question fidelity and non-vacuity. Read literally, draft line 374 says that every such proof satisfies (E), which the body does not give; draft line 69 makes fidelity of the components sufficient for explanation. The intended reading ("can satisfy", "explains when, among the other conditions") plainly works, so what the theory claims is intact, but the answer recorded for R4.2 is carried out at the five places the record names (draft lines 366, 451, 467, 727 and 843) and not at these two.

Known: new. Both sentences are the later text's (later text lines 71 and 374) and no amendment touched them.

What a repair must do: make both sentences state the conditions the body requires, the judgment included, or make them conditional on those conditions. Determined.

### FR-07: minor

Text:

Draft line 81: "Anything else is a detail."

Against: Part XV introduces its list as "The load-bearing claims" (draft line 725) and ends it with "A mathematical error" (draft line 744); Attack D has four cases, the fourth being that the primitive layer is not what explanation operates on (draft line 738), which Part 0's gloss of Attack D omits.

Why it matters: Part 0 tells the reader where to attack and calls the rest a detail, while Part XV makes counterexamples to the theorems and derivations load-bearing.

Known: new.

What a repair must do: make Part 0's summary name every item Part XV lists, or say that it summarizes Attacks A to F only. Determined.

### FR-08: moderate

Text:

Draft line 264: "it is carried as input to some process of the episode other than the one that exploits it, in particular to a critic."

Draft line 522: "A response **uses** a reason when a structural map from the represented objection into the response suborganization"

Against: draft line 264 defines "available as a represented target" without (R), and lines 272, 293, 557, 610, 675 and 843 use "represented target" in that sense; (R) (draft line 301) defines what it is for an occurrence to represent a content. Parts IX and X use "represented input", "represented distinction" (draft line 508), "represents how it bears" (draft line 516), "represented account", "represented objection" and "represented connection" (draft lines 520 to 522) and "represented organization" (draft line 553) without saying which sense applies.

Why it matters: the answer that batch 4 gave to the point handed over as item 2 (section 9) rests on draft lines 248 and 299 binding every representation claim to a map class and an interpretation. That ground holds wherever "represented" means (R), and is not needed where it means the sense of draft line 264. Where the text does not say which, the reach of that ground cannot be read off the text. Either reading of each phrase works; under the (R) reading the active route, the use of a reason and Build inherit (R)'s declared inputs, and under the other they do not.

Known: new.

What a repair must do: say, for the phrases of Parts IX and X, whether "represented" is (R) or the sense of draft line 264. A choice: the (R) reading makes reason use and Build read declared map classes and interpretations, which changes what those clauses require.

### FR-09: moderate

Text:

Draft line 311: "Where the history cannot be recovered, whether \(o\) represents is unknown, and the semantics supplies no default."

Draft line 610: "a narrative about comparisons without those pairs leaves the selection claim incomplete."

Against: "unknown" is defined as a verdict of a role (draft line 150), and "unsettled" as the verdict where a missing input decides (draft line 714). A history that cannot be recovered is not one of the missing inputs that draft line 714 enumerates, and "incomplete" is defined nowhere.

Why it matters: a reader meets "unknown" for representation and does not know whether it is the role value, an epistemic report, or "unsettled". The same holds for "incomplete". Draft line 666 also uses "unknown" in its ordinary epistemic sense ("an evaluator whose provenance is unknown"), which is harmless. No verdict conflicts, since each of the two words withholds a verdict, but check (f) asks for one vocabulary.

Known: new; both sentences are in the later text (later text lines 311 and 610).

What a repair must do: give each outcome one of the defined words, or define the word used. Determined, unless the owner wants an unrecoverable history to be a missing input, which would bring it under the completion rule.

### FR-10: moderate

Text:

Draft line 536: "are the usable receipts \(s\) holds for and against it."

Against: (K2) defines "Usable" for an argument application (draft line 530); usability of a task is defined at draft line 664; a receipt's usability is given only by two exclusions (draft lines 536 and 538), and the dependence order places "the usability of a receipt" on histories and the shared-origin relation (draft line 718).

Why it matters: three senses of one word, the second of which is never given a positive definition. A reader may take a usable receipt to be one whose argument application meets (K2), which would make receipts depend on licences and premises that draft line 718 does not list for them.

Known: new; the later text has it.

What a repair must do: say what makes a receipt usable, or say that it is usable unless an exclusion applies, and distinguish it from (K2) and from a usable task. A choice where the owner must say whether (K2) governs receipts.

### FR-11: moderate

Text:

Draft line 549: "is the set of contents deployable in some nontrivial use respect."

Against: deployment (draft line 549) requires a declared use task and a stated judgment of integration; "nontrivial use respect" is defined nowhere. Newness (draft line 561) and the substantive test (draft line 565) read the repertoire before the episode.

Why it matters: whether a content was in the prior repertoire is a deployment verdict about that content, so under the answer recorded for R4.11 as ruling 3 of batch 4 reads it, every newness verdict depends on judgments of integration about prior contents, and is unsettled under the completion rule wherever one is not stated and decides the case. The record states the cost of reading the repertoire at a setting (what the sceptics found against R4.6 and R4.8) but not this one. And "nontrivial" decides membership with no definition.

Known: new.

What a repair must do: define or declare what makes a use respect nontrivial, and either state that newness reads the integration judgments of prior contents or say how the repertoire is read without them. A choice for the owner, since either way changes what newness requires.

### FR-12: moderate

Text:

Draft line 553: "holds when an actual subhistory owned by \(s\) and delimited at \(e\) prepares a represented organization"

Draft line 563: "its construction can satisfy (G) there."

Against: ownership is defined at draft line 580 ("Ownership"), the label (G) at draft line 576, and the contract \(C\) of the role definitions at draft line 135 and Part III, after its first use at draft line 133; none of the three uses says where the definition comes. Draft line 642 also uses Exec before draft line 707 says the physical module supplies it.

Why it matters: a reader of Build or of (New) meets a defined term before its definition. Nothing is ill-defined once the whole Part is read.

Known: new; the later text has all four.

What a repair must do: move the definitions or add pointers. Determined.

### FR-13: moderate

Text:

Draft line 584: "A creative critical episode contains an instance of (G) connected to its inquiry."

Draft line 584: "a declared input of a claim that reads a complete critical episode (Part XIV)"

Draft line 718: "(EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\)"

Against: (EK) has the conjunct CreativeCriticalEpisode(s,Δ,h,e) (draft line 601), defined only by the sentence quoted above; the membership of the creative-episode class reads "an instance of (G) connected to a critical episode" (draft line 720). No sentence of the text says that a creative critical episode is a complete one, and no claim of the text is named as one that reads a complete critical episode. Derivation 10 nevertheless states the judgment of a recognized difficulty as a hypothesis of (EK) (draft line 843).

Why it matters: on one reading, (EK) reads a complete critical episode; then the dependence order omits that dependence (and with it the judgment) from (EK), and Derivation 6's proof, which follows the order, does not reach it. On the other reading, no claim of the text reads a complete critical episode, so the clause added by amendment 4.59 and its entries at draft lines 712 and 718 (amendments 4.62 and 4.64) are read by nothing, and Derivation 10's hypothesis is idle. Either way the answer recorded for R4.11, as ruling 3 of batch 4 reads it, is carried out only in part. Under neither reading does Derivation 10 give a wrong verdict, since it states the judgment. The four-place predicate itself (its relation to \(\Delta\), and what "connected to its inquiry" requires) is not defined beyond the sentence quoted; the audit's sceptic searched for the name (finding C-02) and did not list it.

Known: new.

What a repair must do: say whether a creative critical episode is a complete critical episode, define the predicate (EK) reads with its arguments, and make the dependence order agree. A choice for the owner: whether created knowledge requires a complete critical episode, and so the judgment of a recognized difficulty, changes what (EK) claims.

### FR-14: minor

Text:

Draft line 610: "provenance is recorded layer by layer (Part IV)"

Against: Part IV's layers are the primitive and simulation layers (draft lines 230 to 234 and 272); the lineage paragraph then explains its "layers" as readings under two boundaries (the lineage's and a member's), which Part IV does not discuss.

Why it matters: the reference points at a Part that says something else under the same word; the sentence's own explanation makes the meaning clear.

Known: new.

What a repair must do: point the reference at what it uses (the rule that a transport has exactly one provenance, draft line 258, and the boundary of Part XII) or use another word than "layer". Determined.

### FR-15: moderate

Text:

Draft line 612: "the attribution is unsettled exactly where a conjunct of (EK) depends on it (Part XIV)."

Against: the completion rule (draft line 714). Known and decided: corrected in the closing batch (ruling 13 of batch 4). It is rated moderate because the paragraph's citation of Part XIV gives the working reading.

Known: recorded as open (ruling 13 of batch 4).

What a repair must do: as ruling 13 says. Determined.

### FR-16: minor

Text:

Draft line 687: "both specified independently of the candidate"

Against: the list of declared inputs (draft line 712) does not name the explanatory contents and the advanceable challenges; its last sentence ("independently specified for a claim") reaches them.

Why it matters: (U1) and (U2) quantify over sets that the semantics does not supply; the catch-all brings them under the completion rule, so no verdict escapes, but the list is the place a reader looks.

Known: recorded as open (ruling 14 of batch 4, first point).

What a repair must do: name them in the list, or leave them to the catch-all. Determined.

### FR-17: moderate

Text:

Draft line 714: "A verdict, whether of an account or of one of its conditions, of a role (Part II), of a standard (Part V), or of a support, critical block or boundary"

Against: draft lines 248, 549, 584, 612 and 638 apply this rule to verdicts of representation, deployment, complete critical episodes, institutional knowledge and mechanistic claims, and draft line 712 ends by saying that "the rule of the next paragraph" reads every input another Part names. The list of kinds of verdict is not marked as open or closed.

Why it matters: on the closed reading, the rule says nothing about verdicts of the other kinds. Those whose own Part restates the rule are still covered by that Part (draft lines 248, 549, 584, 612 and 638), but these escape: a representation claim with no interpretation (draft line 299 makes the interpretation a declared input and states no rule), standing (draft line 532), the usability of receipts (draft line 540), repair (draft line 595), a capability or achievement claim with no input domain (draft lines 648 and 656), the universal classes (draft line 687), and active routes with no declared contrasts (draft line 508). On the open reading nothing escapes. The answer recorded for R2.1 named accounts, roles, standards and Part VI only, so the list carries that answer out; the later inputs of batches 3 and 4 widened what the rule must reach.

Known: recorded as open (ruling 14 of batch 4, second point).

What a repair must do: make the rule read every verdict of the semantics, or list the kinds it reaches completely. Determined, since every recorded answer that added an input assumed the rule reaches it.

### FR-18: moderate

Text:

Draft line 811: "By the dependence order of Part XIV, following each definition to its base."

Against: the dependence order (draft line 718) places no active route (draft line 508; only (P) "depends on histories and active routes"), no use of a reason (draft line 522), no ownership (draft line 580; Build is placed on "histories and (E)"), no scrutinizability (draft line 675), no expectation, violation or surprise (draft lines 317 to 323), no Attempt (draft line 574), no retained realization as a predicate of its own beyond its use by Deploy and usability, and no achievement (CanAdv, draft line 656), and (EK)'s place omits its critical episode (FR-13).

Why it matters: Derivation 6 claims that every predicate of Parts II to XIII is defined from the primitives with declared indices and inputs, and its proof only follows the order. For the predicates the order leaves out, the proof as written does not reach them. Each of them is in fact defined in the body from notions that are placed, so the claim is not refuted; the proof is incomplete. The record lists finding C-02 (Derivation 6 fails for undefined, undeclared and unplaced names) as amended (index, section 4); for unplaced names the text shows it partly open.

Known: new. Several of the omissions are the later text's.

What a repair must do: place every predicate of Parts II to XIII in the order, or say that Derivation 6's proof also follows the definitions where the order is silent. Determined.

### FR-19: moderate

Text:

Draft line 731: "on whose components declared background makes no difference, and that no admitted change distinguishes"

Against:

Draft line 773: "declared background makes no difference to corresponding components on the model side (Part V)"

Derivation 2 also asks for one-to-one correspondence of the active components with the same anchors, port and full value-domain bijections, and alignment of replacement and port-setting (draft line 773); "makes no difference" without qualification means both sides (draft line 342).

Why it matters: Attack C says that its case "refutes Derivations 1 and 2". It is narrower than Derivation 2's claim on the background condition (a counterexample where background makes a difference only on the anchor side is inside Derivation 2's claim and outside Attack C), and wider on the correspondence conditions (a case without value bijections is a case of Attack C but no counterexample to Derivation 2, since without them the kind relation does not hold in the first place). The first difference is covered by the mathematical-error clause (draft line 744), as batch 1's re-check notes; the second makes Attack C name as a refutation a case that refutes nothing. The text says neither.

Known: recorded in part: `batch_1/04_verdicts.md`, re-check of amendment 1.31, notes that Attack C keeps the two-sided condition and is narrower, and finds the mathematical-error clause covers the rest. The wider side is not recorded.

What a repair must do: make Attack C's case meet the hypotheses of the derivation it is said to refute, or say that a case outside them is answered by the mathematical-error clause or is no refutation. Determined.

### FR-20: moderate

Text:

Draft line 825: "Each is a conjunction of equalities and existence claims over the transported data; bijections preserve them."

Against: (E) and (EK) now have conjuncts that are stated judgments (draft lines 362, 549 and 584); draft line 362 says of the restatement judgment that a judgment telling recoded candidates apart inspects a label and is not this judgment, and nothing says the same of the integration judgment or of the recognized-difficulty judgment.

Why it matters: Derivation 8 lists "the declared inputs and indices a claim carries" among the transported data, so a judgment stated for a candidate is carried to its recoding, and the derivation holds for transported judgments. What it does not exclude is a judgment stated afresh for the recoded candidate that differs, which line 362 excludes for one judgment only. The proof's description of each predicate as a conjunction of equalities and existence claims is not true of a stated judgment, though the transport argument goes through.

Known: recorded as open for the two judgments of ruling 3 (ruling 14 of batch 4, third point).

What a repair must do: say of the integration and recognized-difficulty judgments what line 362 says of the restatement judgment, and let the proof of Derivation 8 name stated judgments among the transported data. Determined.

### FR-21: serious

Text:

Draft line 843: "since the account is adequate on its contract and deployable, (EK) holds."

Against:

Draft line 549: "supporting the declared use task \(U\) as a retained capability (Part XII)"

Draft line 549 adds that the use task, like the integration judgment, is a declared input of a deployment claim, and that where it has not been stated the claim is unsettled wherever its verdict depends on it. A retained capability needs a retained realization (draft line 642) with a nonempty, independently specified input domain (draft line 648).

Why it matters: Derivation 10's last conditional lists its hypotheses (an owned subhistory with a binding construction, the content not in the prior repertoire, the repair with its active route, and the two judgments) and then asserts deployability as a ground. Neither the use task nor the retained capability, nor the protocol and input domain it needs, is a hypothesis. Under draft line 549, Deploy is then unsettled, and so (EK), which has Deploy as a conjunct (draft line 604), is unsettled, not "holds". The integration judgment names an activity (predicting where the things re-emerge), which suggests the use task, but the text does not state it as the use task. Derivation 10 is offered as a relative-consistency witness for the class (draft line 847), so its conclusion is a result the text states; as worded it does not follow. Against this rating: the repair is to add a hypothesis, and nothing in the class is false; the first reader judges the derivation's mathematics.

Known: recorded in part: ruling 14 of batch 4 names "Derivation 10's closing paragraph asserts deployability without naming the use task". The missing retained capability is not recorded.

What a repair must do: state, among the hypotheses of the step to (EK), the declared use task and that the representation supports it as a retained capability, or weaken the conclusion to what the stated hypotheses give. Determined.

### FR-22: minor

Text:

Draft line 843: "its contract \(C_o\) is the set of pairs"

Against: the carrier is named \(q\) in the same paragraph. Known and decided (ruling 13 of batch 4).

Known: recorded as open (ruling 13 of batch 4).

What a repair must do: as ruling 13 says. Determined.

## 3. Parts 0, XIV and XV against the body

| Sentence (draft line) | The clause of the body (draft line) | Agrees, disagrees, or the body has no such clause |
|---|---|---|
| An explanation is held to a target by a transport checked only by what changes (31) | (E) and the judgment (330, 362) | agrees for the transport; loose for the account (FR-01) |
| Two components no admitted change separates in response, replacement and port-setting, under one correspondence, are one kind (31) | kind relation, clauses 1 to 5 (158 to 170) | agrees |
| Faithful transports compose under Derivation 11's conditions; its objects and arrows form a category (31) | Derivation 11 (851 to 863) | agrees |
| Correspondence is a relation with a provenance, directed at a target outside its carrier (33) | targets, directed provenance, (R) (288 to 301) | agrees |
| Selected, constructed, induced, declared, accidental (33) | provenance clauses (258 to 270) | agrees; "kind" overloaded (FR-02) |
| Declaration only a modelling convenience; no creativity claim rests on it (33) | declared transport makes nothing represent (311); (G) needs Build (576) | agrees |
| A question can be found as well as answered; the semantics represents both (35) | contracts have provenance (207); Derivation 5 limit (801) | loose (FR-03) |
| Finding a question is on the same footing as answering one (35) | Derivation 5, consequence (805) | agrees (answer recorded for R4.13) |
| Constitutive conjecture, items (i) to (iv) (37) | (E) and its judgment (362) | loose on item (ii) (FR-01) |
| Reference from matter plus a directed history; an accidental duplicate represents nothing (41) | (R), accidental (297, 311) | agrees |
| Identical outputs, different routes, different organizations (43) | Derivation 9 (831) | agrees |
| No probability of truth, merit function, measure of worth; declared input (45) | Part XI (614); Part XIV (708, 712) | ambiguous (FR-04) |
| No division of credit beyond what a history establishes (45) | ProducedBy (595) | agrees |
| Membership is not proved for any system (47) | Derivation 10's last sentence (847); membership (720) | agrees |
| Two primitives, Θ and N (51) | primitives (707, 708) | agrees |
| Grain, boundary, continuity, contract, setting are declared indices (51) | indices (716); time and resource indices (500, 524, 670) | agrees with 716; both omit two indices (FR-05) |
| Everything else is derived, in the order of Part XIV (51) | 710 to 718 and Derivation 6 (809) | loose (FR-01, FR-18) |
| No predicate "really explains" (51) | Derivation 6, consequence (813) | agrees |
| Fidelity finds a separating change where background makes no difference (57) | (F1) and makes no difference (342); 378; Derivation 1 (758) | agrees (answer recorded for R1.4) |
| A kind is response, replacement and port-setting; kinds are indexed to the level (59) | 160 to 172 | agrees |
| Selection retains for what the transport did; Derivation 3 and its corollary (61) | selected clause (260); Derivation 3 (783, 787) | agrees |
| A contract is a declared subset; a silent exclusion is caught by non-vacuity (63) | 213, 219, 356 | agrees where the admitted changes are supplied (answer recorded for R2.5) |
| Physical realization obligations at every attribution (65) | Part I (95); Part XII (634) | agrees |
| Construction is a separate provenance; a first representation from a problem (67) | 555, 557; Attack D (736) | agrees |
| A proof explains when its components respond as the target does (69) | Part VII (467); (E) (360, 362) | loose (FR-06) |
| Aesthetics as a declared normative relation, three carriers (71) | 614 to 626 | agrees; status of N (FR-04) |
| Selection is a physical history (73) | 260; 668 | agrees |
| Frozen assessment, moving question, Derivation 7 (75) | Derivation 7 (817 to 821) | agrees |
| A rule and a cause differ in edit-signature (77) | 178; Part VII (471) | agrees |
| The attacks A to F; anything else is a detail (81) | Part XV (727 to 744) | loose (FR-07) |
| Θ: substrates, processes, Exec, resources, grades, Org (707) | 313, 632 to 658 | agrees |
| N, when a question invokes worth, never derived (708) | 614 to 626 | agrees; called a declared input at 614 (FR-04) |
| Roles from admitted edits and how solutions move (710) | 133 to 150 | agrees (the contract is added at 718) |
| Kinds from signatures, as isomorphism classes (710) | 170 | agrees |
| The respect of a question from its query (710) | 201 (type of the query and shape of the contract) | loose; the contract is omitted (no finding: 718 does not restate it) |
| Provenance from physical history (710) | 258, 668 | agrees |
| Targets and directedness from couplings and tracking (710) | 288 to 293 | agrees |
| Representation from fidelity and directed provenance (710) | (R) also needs the interpretation (299, 301) | loose; 718 names the interpretation |
| Accuracy, designed error, malfunction, limit of tracking; of a physical organization (710) | 305, 636 | agrees (answer recorded for R3.4) |
| Account from fidelity under change (710) | 362 | loose (FR-01) |
| Fidelity at a standard (710) | 386 to 396 | agrees |
| Settings are organizations under Part II (710) | 197 | agrees (answer recorded for R4.1) |
| Declared inputs, item by item (712) | 595, 213, 219, 362, 419, 500, 650, 664, 638, 248, 299, 262, 197, 524, 508, 532, 540, 542, 549, 584, 648, 656, 305, 45 | agrees item by item; 687 not named (FR-16); indices listed twice (FR-05) |
| Graded inputs: standard, omission restriction, information measure (714) | 392 to 396, 463, 453 | agrees |
| Completion rule (714) | 219, 413, 150 | agrees with each; list of kinds may read as closed (FR-17) |
| Indices; an undeclared index is a missing input (716) | 197, 551, 650 | agrees; two indices missing (FR-05) |
| The setting records conditions; the boundary decides what is the system's own (716) | 580, 666 | agrees |
| A sketch's transport is faithful where it is a composite and Derivation 11's conditions hold (716) | Derivation 11 (851 to 863) | agrees |
| Roles depend on (O), the admitted edits and the contract (718) | 135 | agrees (answer recorded for R1.1) |
| (E) depends on the declared judgment (718) | 362 | agrees |
| (R) depends on the interpretation and the declared map class (718) | 248, 299 | agrees |
| (K2) depends on its declared inputs (718) | 532 | agrees |
| Deploy depends on (R), (CT1), setting, use task, judgment (718) | 549, 551 | agrees |
| Substantive construction depends on each prior, on Deploy, and on (F1), (F2), (A) (718) | 565, 572 | agrees |
| A complete critical episode depends on its judgment (718) | 584 | agrees; (EK) does not list it (FR-13) |
| Receipts and recovery of a history depend on the shared-origin relation (718) | 536 to 540, 311 | agrees (answer recorded for R4.5) |
| (EK) depends on (G), (P), (E), Deploy, Result, ProducesVia (718) | (EK) (601 to 608) | omits the creative critical episode (FR-13) |
| Order well founded; omissions (718) | 508, 522, 574, 580, 656, 675, 317 to 323 | the body has predicates the order does not place (FR-18) |
| Membership of the classes (720) | 576, 584, 601, 652 | agrees ("connected to a critical episode" against "connected to its inquiry" at 584 is loose) |
| Attack A: table, reversed calculation, conclusion-as-premise; table with judgment is an account (727) | 366, 368, 370, 362 | agrees (answer recorded for R4.2) |
| Attack B: eliminative explanation exposed (729) | 461 | agrees |
| Attack C (731) | Derivations 1 and 2 (756 to 775) | partly (FR-19) |
| Attack D, first case (735) | Derivation 3 and corollary (783 to 789) | agrees |
| Attack D, second case (736) | 272, 557 | agrees |
| Attack D, third case (737) | (R) (301) | agrees |
| Attack D, fourth case (738) | 232 | agrees |
| Attack E: padding is an inert addition or relabelling, excluded (740) | 572; Derivation 5 (803) | agrees (answer recorded for R4.7) |
| Attack F: anticipated critic owned (742) | 580 | agrees |
| Attack F: relay gives (EK) to no one (742) | 610 | agrees; the body states it for a practice in a lineage |
| Attack F: a final presenter does not inherit ownership (742) | 582 | agrees |
| Attack F: an outside diagnosis stays outside (742) | 276, 580 | agrees |
| Attack F: no individual's capability from a group's (742) | 652 | agrees |
| Attack F: a decomposition not supplied leaves the verdict unsettled (742) | 638 | agrees (answer recorded for R3.1) |
| A mathematical error: the theorems, (I2), (I3), (O1), (T2), (CT2), (FC), Derivations 1 to 3 and 11 (744) | 427, 429, 449, 457, 494, 646, 400, 750 to 789, 849 to 882 | agrees; every label exists |
| Navigation: contents and pointers (15, 17) | the Part titles and Derivations 3, 5, 9, 11; Part V "Fidelity at a standard" | agrees |

## 4. Names

Names that the amendments introduced or changed, and where each is defined: setting a port, target set and port-setting (amendment 1.04; defined at draft line 121, used from draft line 133 on); "assigns" (amendment 2.01; draft line 111); "makes no difference" and "on the model side" (amendment 1.17; draft line 342; Part 0's use at draft line 57 points at Part V); "exposure-complete" (amendment 3.02; draft line 246); \(V_{\langle U\rangle}\) (amendments 3.04 and 1.15; draft line 252, and again at draft line 338, consistently); the reading \(\nu_p\) and the operation \(\gamma_p\) (amendment 2.17; draft line 348); the interpretation \(\iota_{o,c}\) (amendments 2.12 and 2.13; draft line 299); controls (amendment 3.14; draft line 638); inert (amendment 4.23; draft line 572); the collective knower and the collective subject (amendments 4.05 and 4.30; draft lines 203 and 612); Result and ProducesVia (amendment 4.27; draft line 608, after their use at draft lines 595 and 603, with pointers); Enable (amendment 4.34; draft line 699, right after (U1) and (U2)); Exec (amendment 4.35; draft line 707, after its use at draft line 642, FR-12); the carrier \(q\) (amendment 4.55; draft line 843, with the slip of FR-22). Each is defined once and used in one sense, except as the findings say.

The sweep of the whole text found these further faults, each a finding: "kind" in two senses (FR-02); "represented" in two senses (FR-08); "unknown" and "incomplete" as outcome words (FR-09); "usable" in three senses (FR-10); "nontrivial use respect" never defined (FR-11); forward uses with no pointer (FR-12); the predicate CreativeCriticalEpisode defined only by a sentence (FR-13).

Observed and not rated: some letters are used for two things in different Parts: \(o\) for a carrier (Part IV) and for an obligation ((EK), draft line 601); \(\kappa\) for a coupling (draft line 288) and for a criticism (draft line 512); \(U\) for a set of active components (Parts II, V, VI, XVI) and for a use task (draft lines 549, 604, 690); \(\rho\) for a retention condition (draft line 260) and, with a subscript, for a contract's provenance (draft line 195). Each use is local and typed by its context; only the carrier and the obligation meet in one paragraph, in Derivation 10, where amendment 4.55 renamed the carrier. Also not rated: "binding construction" (draft lines 553 and 555) is characterized only negatively and by the case of a format, and "nontrivial" before it is not defined; "correct account" (draft lines 595 and 597) and "adequate" (draft lines 608 and 843) are used for an account that satisfies (E); all are the later text's.

## 5. The clauses the amendments added, and what uses each

The table groups amendments that change one clause; every one of the 168 amendments is in exactly one row.

| Amendment | Clause added (draft line) | Used by |
|---|---|---|
| 1.01, 1.03 | Part 0's kind criterion as the five clauses (31, 59) | restates 158 to 170; Attack C (731) |
| 1.02 | Grievance 1 scoped to background that makes no difference (57) | restates 342, 378 and Derivation 1 (758) |
| 1.04 | setting a port to a target set; port-setting (121) | input and roles (133 to 148); correspondences (158); kind clause 4 (165); block witness (354); Derivation 1, hypothesis 3 (764); Derivation 10 (841) |
| 1.05 | background disjoint from the active components (127) | Part VI restriction (407); anchors outside background (246) |
| 1.06 | both pairs of a comparison in the contract (135) | every role comparison (137 to 150); dependence order (718) |
| 1.07, 1.41, 2.02 | the tested edits set one port alone and replace only the assigning component (133, 137, 138) | downstream, input, output; Part VII production (445) |
| 1.08, 1.42, 2.04, 2.05 | masking comparison and the condition for an absent dependence (140, 144) | downstream; the role rule (150) |
| 1.09, 4.03 | role built from parts, some unknown (150) | output and observation; completion rule for roles (714) |
| 1.10 | correspondences one-to-one on edits and boundaries, preserving port-setting (158) | kind relation and its symmetry (160 to 170); Derivations 1, 2 and 10 (764, 773, 845) |
| 1.11 | the conditions read the model only through the two restrictions (330) | the idle-part sentence (330); Part I (89) |
| 1.12, 1.13, 1.14 | (F1) with the target's subnetwork background and the projection onto \(V_U\) (332 to 336) | Derivation 1 (754); Derivation 11 (871, 875) |
| 1.15, 1.16 | (F2) on \(V_{\langle\Gamma\rangle}\) (338, 340) | the induced query (348); Derivation 11 (867) |
| 1.17 | makes no difference, model side (342) | Derivations 1 and 2 (756 to 775); 57; 378; Attack C (731); Derivation 10 (841) |
| 1.18 | the anchoring argument scoped (378) | Derivation 1, corollary (758) |
| 1.19, 1.20, 1.36 | Part VI's restriction and (S) (407, 410); the input list (712) | (S), (B), (D) and the theorems (427 to 429) |
| 1.21 | roles depend on the contract (718) | Derivation 6 (811) |
| 1.22 | Attack C's background condition (731) | Part 0 (81); FR-19 |
| 1.23 to 1.29 | Derivation 1 scoped and its hypothesis 4 (754 to 769) | Derivation 2 (775); Derivation 10 (841); Attack C |
| 1.30, 1.31, 1.32 | Derivation 2's hypotheses and proof (773, 775) | Derivation 10 (845); Attack C |
| 1.33, 1.35, 1.40 | Derivation 10: initial states not background in \(P\), assembly background in \(S_1\), edits translated as rule changes (835, 841) | Derivation 10's fidelity and kind claims (841, 845) |
| 1.34 | Derivation 10's exchange-closed contract (841) | Derivation 10's twin-kind claim (845) |
| 1.37, 1.38, 1.39 | Derivation 11's displays (867, 872, 876) | Derivation 11's proof |
| 2.01 | assignment as data of an organization (111) | setting (121); input (133); 197; block witness (354) |
| 2.03 | role comparisons read only edits that set every port of a replaced component (133) | every role condition (137 to 150) |
| 2.06 | observation read in the contract (148) | the role rule (150); signatures under observation edits (176) |
| 2.07, 2.08, 2.09 | missing scope, silent exclusion, unjustified exclusion (219) | non-vacuity (356); completion rule (714); input list (712); Part 0 (63) |
| 2.10 | maps not confined to the scope (246) | (F1) (334); the example (382) |
| 2.11, 3.03 | map class declared, or supplied for a mechanistic claim (248) | (R) (301); Derivation 3; Derivation 5 (803); Derivation 10 (837); 638; 712; 714; 718 |
| 2.12, 2.13 | the interpretation agrees with the translation; conjunct of (R) (299, 301) | Derivation 10 (843); 712; 718 |
| 2.14 | a violation is a wrong expectation at a pair of the declared contract (320) | surprise (321); Derivation 4 (793); Derivation 10 (839) |
| 2.15 | pairs of the history coupled; the limited classification (323) | the classification of tracking failures (305); no later clause reads the limit, which states a consequence |
| 2.16, 2.17, 2.18 | the induced query as reading and operation (348, 352) | (A) (350); breadth (374); inert pairs (572); Derivation 5 (803) |
| 2.19 | the block witness replaces no component that assigns a read port (354) | Derivation 10 (841, 843); Part VII (467); Attack A (727) |
| 2.20, 2.31 | structural non-restatement is a judgment (330, 362) | 366, 451, 467, 727, 843; 712; 718 |
| 2.21 | a standard decided class by class; uncovered failures reported (396) | (FS) verdicts |
| 2.22 | Part VI under the completion rule (413) | (S), (B), (D) |
| 2.23, 2.24, 2.25 | input list: map class, interpretation, appropriateness (712) | completion rule (714) |
| 2.26, 2.34 | the completion rule (714) | 219, 248, 356, 362, 413, 549, 584, 612, 638, 742 |
| 2.27, 2.28, 2.29 | Derivation 4 on the declared contract (793 to 797) | Derivation 10 (839) |
| 2.30 | Derivation 10's contract and map class (837) | Derivation 10 (839, 843) |
| 2.32 | (R) depends on the declared map class (718) | Derivation 6 |
| 2.33 | Derivation 10's readout as assembly background (841) | the block witness at 843 |
| 3.01 | Part 0's category sentence (31) | restates Derivation 11 (863) |
| 3.02 | anchors outside background; exposure-complete (246) | (F1); 250; Derivation 11, condition 1 (853) |
| 3.04 | composite translation and \(V_{\langle U\rangle}\); assembled source (252) | Derivation 11 (851 to 878); 338 |
| 3.05 | background compatibility on the exposed ports (254) | Derivation 11, condition 3 (855) |
| 3.06 | a population changed after the result is a new claim (262) | Derivation 3 (783); 668; Attack D (735) |
| 3.07, 3.13, 3.27, 3.28 | the subjects of malfunction and limit (305, 636, 710, 718) | the restatements in Part XIV; 666 |
| 3.08 | a missing class leaves non-vacuity unsettled (356) | completion rule (714) |
| 3.09 | a value tolerance declared with the standard; no composite bound beyond a modulus (396) | 714 (the standard); Derivation 8 (825) |
| 3.10 | (T2) for a step-indexed target (496) | the time index (670); the mathematical-error clause (744) |
| 3.11, 4.28, 4.29 | provenance in a lineage (610) | Derivation 3 (history \(H\)); Attack F (742); (G) and (EK) for members |
| 3.12 | objectivity in the negative sense only (634) | Attack F (742) |
| 3.14 | mechanistic decomposition and class supplied; controls (638) | 248; 712; 714; Attack F (742) |
| 3.15, 3.16 | input list and missing inputs for a mechanistic claim (712, 714) | completion rule |
| 3.17 | one combining rule for the population (787) | the corollary's proof (787); Part 0 (61) |
| 3.18 | declared inputs and indices among the transported data (825) | equivariance of (E), (G), (P), (EK) |
| 3.19, 3.20, 3.21 | Derivation 10: occlusion at every step; first-step and occlusion translations; the representation and its content (835, 841, 843) | Derivation 10's closing claim (843) |
| 3.22 to 3.26 | Derivation 11: the read ports, the assembled source, closure, the category, the prose (855, 861, 863, 867, 878) | Derivation 11's claim; Part 0 (31); graded composition (398); the sketch (716) |
| 4.01, 4.02 | Part 0: questions only as inputs; equal footing (35) | restates Derivation 5 (805) |
| 4.04 | a setting factor is part of the target (197) | the contract of (E); 551; 716 |
| 4.05, 4.30, 4.47 | the collective knower, subject and candidate as a system under a boundary (203, 612, 720) | 612; 652; 720 |
| 4.06, 4.07, 4.08 | a bare choice or retention gives no provenance (209, 266, 270) | 207; 610; 311 |
| 4.09, 4.12, 4.14, 4.19, 4.24, 4.26 | pointers in the social clauses (278, 518, 526, 544, 578, 582) | the clauses they point at (522, 542, 580, 610, 572, 549) |
| 4.10, 4.36, 4.41 | the restatement judgment as a declared input (362, 712, 718) | completion rule (714); 366, 451, 467, 727, 843 |
| 4.11, 4.56, 4.57, 4.58 | positive verdicts state the judgment (467, 366, 451, 727) | Attack A's defence (727) |
| 4.13 | what the map of reason use sends where (522) | reason use; reason-use capacity (524) |
| 4.15, 4.37, 4.42 | (K2)'s inputs declared (532, 712, 718) | completion rule, on its open reading (FR-17) |
| 4.16 | a license from the system's own practice or the setting's (532) | no condition reads it; it states what the declared input may be (Decision 1) |
| 4.17, 4.18, 4.61, 4.63 | shared origin: grain, no counting, where independence is read (540, 280, 718) | 536, 538, 311 |
| 4.20, 4.64 | problem words ordinary; integration judgment declared (549, 712) | Deploy; RepSet (FR-11); Derivation 10 (843) |
| 4.21, 4.43 | Deploy, repertoire and newness at the declared setting (551, 718) | (New) (561); substantive test (565) |
| 4.22, 4.44, 4.52 | every prior contract in the repertoire (565, 718, 803) | (G) for a contract (578); Attack E (740) |
| 4.23, 4.45, 4.48, 4.53 | inert additions through candidates (572, 718, 740, 803) | Attack E; Derivation 5 |
| 4.25 | the boundary decides ownership; the setting records (580) | 716; Attack F (742) |
| 4.27, 4.60 | Result and ProducesVia; the third attribution (608, 595) | (EK) (603, 604); Derivation 10 (843) |
| 4.31 | knowledge of an institution only by (EK) under its boundary (612) | membership (720); nothing else reads it |
| 4.32 | group capability only as owned capability (652) | owned capability (654); Attack F (742), for the converse |
| 4.33 | a social recognizer belongs to the setting (666) | usability (664) |
| 4.34, 4.46 | Enable (699, 718) | (U1), (U2) (690, 693) |
| 4.35 | Exec supplied by the physical module (707) | (CT1), (CT2), (CA) (642, 646, 656) |
| 4.39 | the shared-origin grain; the list's last sentence (712) | completion rule (714) |
| 4.40 | the sketch's transport conditional on Derivation 11 (716) | no later clause; it restates Derivation 11 |
| 4.49 | Attack F's examples and its last disjunct (742) | an attack; it names the clauses it reads |
| 4.50, 4.51 | Derivation 5's limit and its encoding of a contract (801, 803) | (New) for contract-contents; Part 0 (35) does not restate the limit (FR-03) |
| 4.54, 4.55, 4.65 | Derivation 10's judgments, Result and ProducesVia (843) | Derivation 10's step to (EK) |
| 4.59, 4.62 | the recognized-difficulty judgment as a declared input (584, 718) | no claim is named as reading a complete critical episode; Derivation 10 states it (FR-13) |

Clauses that nothing uses: the recognized-difficulty judgment, on the reading of FR-13 on which (EK) does not read a complete critical episode; and the sentence on the source of a license (amendment 4.16), which no condition reads but which states the reach of a declared input and is the text's answer to a question the owner left open under Decision 1 (C-11). The limited classification of amendment 2.15 and the sketch sentence of amendment 4.40 state results that no later clause reads; a stated result needs no user.

## 6. Sentences about the document's own history

None. The draft from its line 11 on was searched for "version", "revision", "revised", "earlier", "later", "draft", "audit", "finding", "amendment", "ledger", "decision", "now", "no longer", "formerly", "previously", "originally", "still", "instead", "baseline" and "new", and every hit was read. Every hit is the theory's own vocabulary or ordinary prose: "baseline" is the baseline pair of a contract (draft lines 115, 123, 191, 217, 845); "now" at draft line 305 is the carrier's present state; "revised" at draft line 280 is the revision of a reference; "later" is a later record, theory, response or criticism (draft lines 282, 311, 502, 526, 540, 542, 557, 608, 878); "earlier" at draft line 841 is earlier occupancy; "decision" at draft line 584 is the closing of an episode; "still" at draft lines 217, 634, 727 and 801 is ordinary; "finding" is the finding of a question. The navigation header (draft lines 11 to 19) calls itself a reading aid and says nothing about a version. No sentence that an amendment wrote speaks of the document's history, and none that the later text had does.

## 7. The recorded answers

| Question | Answer recorded | Carried out at (draft lines) | Carried out, carried out in part, not carried out or contradicted |
|---|---|---|---|
| R1.1 | every pair a role comparison reads is in the contract | 135, 718 | carried out |
| R1.2 | absent only when the comparisons exhaust the ways of holding the other ports | 140, 144 | carried out |
| R1.3 | a role built from parts holds or fails where every way agrees, else unknown | 150 | carried out (reworded by amendment 4.03) |
| R1.4 | fidelity yields kinds only where background makes no difference | 57, 342, 378, 731, 756 to 769, 773, 775 | carried out; Attack C differs from Derivation 2 (FR-19) |
| R1.5 | Derivation 10's exchange-closed contract with stated exclusions | 841 | carried out |
| R1.6 | the second downstream edit sets w alone | 138 | carried out |
| R2.1 | the completion rule for accounts, roles, standards and Part VI | 219, 413, 714 | carried out; its list may read as closed for later inputs (FR-17) |
| R2.2 | a query is a reading and an operation on sets of readings | 348 | carried out |
| R2.3 | a violation is a wrong expectation at a pair of the declared contract | 320, 323 | carried out |
| R2.4 | the interpretation is declared, agrees with the translation, is listed | 299, 301, 712, 718, 843 | carried out |
| R2.5 | a missing scope is unsettled; a silent exclusion fails non-vacuity | 219, 714 | carried out |
| R2.6 | an unjustified exclusion: the account holds at its stated scope | 219, 712 | carried out |
| R2.7 | a standard decided class by class; uncovered failures reported | 396 | carried out |
| R2.8 | assignment is data; comparisons read only edits that set every port of a replaced component | 111, 133 | carried out |
| R2.9 | the witnessing edit replaces no component assigning a read port | 354, 841 | carried out |
| R2.10 | non-restatement is a criticizable judgment | 330, 362 | carried out; the summaries at 37, 51 and 710 do not say so (FR-01) |
| R2.11 | the expectation on the whole simulation; the limited classification | 323 | carried out |
| R3.1 | decomposition and class supplied by the physical module for a mechanistic claim | 248, 356, 638, 712, 714, 742 | carried out |
| R3.2 | the second transport's checks include both background sets | 31, 252, 861, 863, 878 | carried out |
| R3.3 | a population changed after the result is a new claim | 262, 668 | carried out |
| R3.4 | each verdict of malfunction and limit indexed by its subject | 305, 636, 710, 718 | carried out |
| R3.5 | the tolerance belongs to the declared standard; no composite bound beyond a modulus | 396 | carried out |
| R3.6 | provenance in a lineage layer by layer | 610 | carried out (FR-14 on the reference) |
| R3.7 | Derivation 10 names a transport from the simulation to a content organization | 843 | carried out; the letter of its contract is a known slip (FR-22) |
| R4.1 | a factor that matters is part of the target | 197 | carried out |
| R4.2 | the restatement judgment is a declared input; every positive account verdict states it | 362, 366, 451, 467, 712, 718, 727, 843 | carried out in part: draft lines 69 and 374 (FR-06) |
| R4.3 | a bare choice or retention gives no provenance | 209, 266, 270, 610 | carried out |
| R4.4 | Result and ProducesVia defined; the four relations of standing declared | 532, 595, 608, 712, 718, 843 | carried out |
| R4.5 | no verdict counts receipts; the places that read independence named | 280, 540, 718 | carried out |
| R4.6 | deployment, repertoire and newness at the declared setting | 551, 718 | carried out |
| R4.7 | a removed difference counts only if it changes the qualifying candidates | 572, 718, 740, 803 | carried out |
| R4.8 | the test is against every prior in the repertoire | 565, 718, 803 | carried out |
| R4.9 | the five organizations stated with the boundary, no further conditions | 612 | carried out in part: the known phrase (FR-15) |
| R4.10 | question-finding represented once contract and query are fixed | 801 | carried out; Part 0 (35) does not state the limit (FR-03) |
| R4.11 | ordinary sense; the two judgments are declared inputs | 549, 584, 712, 718, 843 | carried out in part: FR-13 and FR-20 |
| R4.12 | Enable as usability under enabling conditions; Exec named | 699, 707, 718 | carried out |
| R4.13 | equal footing in place of a share | 35 | carried out |

No two recorded answers were found to conflict. The nearest pair is R4.6 with R4.8: the substantive test reads the repertoire at the declared setting, and both are carried out together at draft lines 551 and 565.

## 8. The open and closed points of the record

Open after batch 4 (index, section 2, and ledger):

1. The two corrections of ruling 13: the text still shows both (FR-15, FR-22).
2. The description of inert pairs is a sufficient condition: the text still says only "is inert when" and adds that an unchanged answer alone does not make a pair inert (draft line 572); no converse is claimed. Still shown as the record says.
3. The consequences of R4.7 and R4.8 for clause 4, the empty repertoire and the last sentence of draft line 572: still shown (section 9, point 8).
4. Under R4.3, a practice kept by represented criticism is accidental at the lineage in two cases: the text states it (draft line 610), so the consequence is visible to the owner.
5. The five points of ruling 14: the explanatory contents and challenges (FR-16), the closed reading of draft line 714 (FR-17), Derivation 8 and the judgments (FR-20), Derivation 10 and the use task (FR-21), and Part 0's three inputs against the normative relation (FR-04). The text still shows all five.
6. A positive test of objectivity (X16) and counting of receipts of one origin (X14): the text states the negative test only (draft line 634) and says no verdict counts receipts (draft line 540). Still open, as recorded.

Open after batch 3 and carried to the final check: composites of edits outside the role comparisons. The text still says nothing about what a composite sets or replaces outside the role comparisons (draft lines 111, 158, 787, 841); whether a verdict turns on it is the first reader's to judge. The category is as small as the record says (draft line 863), and Part 0 (draft line 31) claims no more.

Open after batch 2: the limited case of R2.11 (draft line 323) is stated; the witness of the two balances (draft line 451) is the first reader's.

Points the record calls closed that the text shows open or in part:

- Finding C-02 (Derivation 6 fails for undefined, undeclared and unplaced names) is listed as amended. The dependence order still leaves several predicates unplaced (FR-18), and the predicate CreativeCriticalEpisode, which (EK) reads, is neither defined beyond one sentence nor placed (FR-13).
- Finding N4-01 (the restatement judgment) is listed as amended, and the index says that every positive account verdict states it. Two positive verdicts do not (FR-06).
- Batch 4's ground for leaving the representation claims of Parts IX to XIII without an amendment holds where "represented" means (R), and the text does not say where it does (FR-08).
- Finding N4-03 ("settled" in two senses) is listed as amended, and the text bears that out (section 9, point 4).

## 9. The points handed over to this check

1. **Attack C and Derivation 2.** They do not agree, and the text does not say why. Attack C keeps "makes no difference" on both sides where Derivation 2 needs the model side only, so it is narrower there; the mathematical-error clause (draft line 744) covers the rest, as batch 1's re-check notes. Attack C also omits Derivation 2's correspondence hypotheses, so a case it names as refuting Derivation 2 may lie outside Derivation 2's claim. A finding (FR-19).

2. **Representation claims in Parts IX to XIII.** Draft line 248 binds every claim that ranges over transports, other than a mechanistic one, to a declared map class, and draft line 299 binds every representation claim to a declared interpretation that agrees with its transport. Deploy (draft line 549) applies (R) by name and so inherits both. Derivation 5 (draft line 803) states that its representation declares both. Lineage (draft line 610) and scrutinizability (draft line 675) use "represented target", which draft line 264 defines without (R), so they make no representation claim and need neither. The active route (draft line 508), criticism and the use of a reason (draft lines 516 to 522) and Build (draft line 553) use "represented" without saying which sense; on the (R) sense the ground holds, and on the other no claim is made. The ground holds wherever a representation claim is made; where the text leaves the sense open, that is a finding of its own (FR-08).

3. **The judgments.** Part XIV agrees: draft line 712 lists all three judgments and draft line 718 places the restatement judgment under (E), the integration judgment under Deploy and the recognized-difficulty judgment under a complete critical episode. Part 0 (draft line 51) mentions none of them, by ruling 3 of batch 4 (FR-01). Every sentence that gives a positive verdict was looked for. Accounts: draft lines 366, 451, 467, 727 and 843 state the judgment; draft lines 69 and 374 do not (FR-06). Deployment: draft line 843 states the integration judgment but not the use task or the retained capability (FR-21); no other sentence gives a positive deployment verdict. Complete critical episodes: no sentence gives a positive verdict, and none names a claim as reading one; Derivation 10 states the judgment as a hypothesis of (EK), whose relation to a complete critical episode the text leaves open (FR-13). Derivation 6 claims that every predicate of Parts II to XIII is defined from the primitives with declared indices and inputs; with the three judgments as declared inputs that claim is not falsified by them, but its proof follows a dependence order that leaves several predicates out (FR-18) and does not connect (EK) to its episode (FR-13).

4. **The word "settled".** In the technical sense it now has one meaning throughout: a verdict is settled where every joint way of supplying the missing inputs gives the same verdict (draft lines 413 and 714); the role paragraph (draft line 150) no longer uses it. The verb "settle" also occurs in its ordinary sense of "decide" (draft lines 180, 366, 500 and 779, all the later text's), which cannot be confused with a verdict. No finding.

5. **Line citations in the record.** No difference between a quotation of the record and the draft was relied on, and none is reported as a fault of the record. Where this report cites the record, it cites it by section or ruling.

6. **Institutions (draft line 612).** Apart from the known phrase (FR-15), each of the three cases has one verdict: all five stated, the verdict of (EK); one stated to be absent, the verdict of (EK), the absence defeating the attribution only where a conjunct fails without it; one not stated, unsettled where the completion rule says. No other sentence of Parts XI to XV makes any of the five a condition. The nearest is draft line 652, which makes distribution and retrieval routes a necessary condition for inferring a group's retained capability from one member's account; draft line 612 says expressly that deployment reads the retrieval routes in that case, so this is a conjunct of (EK) and not a further condition. Draft line 544 (Part IX) names the institution's evidential organization and makes no condition of it.

7. **The declared inputs and the completion rule.** Every input that a Part calls declared, stated or independently specified for a claim is listed at draft line 712 or reached by its last sentence; the explanatory contents and challenges of draft line 687 are reached by it and not named (FR-16), and so are the declared modulus and metric of (T2) (draft lines 396 and 496), the declared background partition (draft line 127, which defaults to empty and so is never missing), and the time and resource indices (FR-05). Draft line 714's list of kinds of verdict reads naturally as an enumeration that may be closed; on that reading the verdicts of a representation claim without its interpretation, of standing, of receipts, of repair, of capability and achievement and of the universal classes escape the rule (FR-17). Part 0's sentence on a probability of truth, a merit function and a measure of worth, and the list's entry for them, can be read as speaking of the normative relation, because Part 0 points at Part XI for them and Part XI takes the normative relation as "a declared input" for worth (FR-04).

8. **Substantive question construction, Attack E and Part 0.** (i) A question that differs from every prior only in its inquiry obligations or its target coupling meets no clause unless the change also changes which candidates satisfy (F1), (F2) and (A), since draft line 572 gates every clause on that. Clause 4 (draft line 570) asks for exactly such a change ("so that a different class of accounts can count as answers"), so the text carries a consequence of the answer recorded for R4.7 and does not contradict itself; the mention of obligations in clause 4 does no work of its own. (ii) Where the repertoire holds no contract, the test of draft line 565 is met vacuously, which is a consequence of the answer recorded for R4.8; it is not a contradiction of Attack E, because padding is padding relative to an available prior. (iii) The last sentence of draft line 572 names "the prior organization actually available". If that is read as the available prior contracts of draft line 565, it only forbids an invented empty contract and agrees with the test; if read as any available organization, it requires an assessment the test does not make, and the two could give different verdicts. The first reading works, so this is a clause that can be read two ways and not a contradiction; it is recorded as open (ruling 5 of batch 4). Attack E (draft line 740) and Derivation 5 (draft line 803) agree with the paragraph: both treat an inert addition or relabelling as excluded and both read removal through the candidates. Part 0's sentence that a question can be found as well as answered (draft line 35) agrees with Derivation 5 on the reading that a question is its fixed target, scope and query, and is loose against Derivation 5's limit (FR-03).

9. **Shared origin.** Draft line 540 names three places where a verdict reads independence of origin: a record reconstructed from a claim or a support generated from it (draft line 536), a received leaf with an independent reliability leaf (draft line 538), and a later record of a carrier's history (draft line 311). No other place in Parts IV and IX to XIII requires independence of origin. Draft line 280 says that agreement among artifacts of one process is not independent evidence, which requires nothing and is recorded for criticism; draft line 540's sentences on quotations and copies are of the same kind. Other uses of "independent" are independence of specification or of the verdict, not of origin (draft lines 215, 262, 648, 656, 664, 685, 687 and 742). The sentence that no verdict counts receipts agrees with each of the three places, none of which counts. The dependence order (draft line 718) places the relation under exactly the usability of receipts and the recovery of a carrier's history.

10. **Lineages and the reasoner.** Attack F (draft line 742) agrees with draft lines 595 to 612, 652 and 654 as they stand: each attribution it names is stated in the body at the place it cites, and its rule that no individual's capability is inferred from a group's is draft line 652. Attack F's "relay gives (EK) to no one" generalizes a sentence that the body states for a practice in a lineage (draft line 610). Part 0 says nothing about lineages; its gloss of a constructed correspondence as "produced by an episode of conjecture and criticism" (draft line 33) does not cover the cost of the answer recorded for R4.3 (a practice kept by criticism that represents it, accidental at the lineage where its variants arose by unintended variation) but does not contradict it either, since in that case nothing was produced by conjecture. The answer's cost is stated in the text (draft line 610) and in the record. No finding beyond FR-14.

## 10. What this reading did not cover

- The mathematics of Parts II to VIII and of the derivations: whether each derivation holds is the first reader's. FR-18, FR-19, FR-20 and FR-21 touch Derivations 6, 2, 8 and 10 only as bookkeeping.
- Composites of edits outside the role comparisons (watch list of batch 3): noted as still unstated, not judged.
- The old wording of most amendments was not read; their effect was judged on the draft as it stands.
- No script was run; the batches' scripts were not read.
- The stock-take, the research notes and the book were not read, as the brief asks; the points for and against the answers that the ledger takes from them were not weighed.
- The audit's reports were not read, beyond one verdict on finding C-02.
