---
title: "Revision stock-take 04: the relation sections of the first literature review"
created: 2026-12-10
status: draft
method: "LLM-assisted. One reader, not independently checked. Read the sixteen relation sections in full, the ledger, four digests in part and the summaries of audits 05 to 08; no chapter body and not the evidence matrix were read."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/claude_fable_semantics.md
  - review/00_introduction_framework.md
  - review/01_classical_foundations.md
  - review/02_biolinguistics.md
  - review/03_animal_calculators.md
  - review/04_animal_number_logic.md
  - review/05_infant_core_knowledge.md
  - review/06_comparative_syntax.md
  - review/07_human_singularity.md
  - review/08_implementation_memory.md
  - review/09_reasoning_boundary.md
  - review/10_formal_functional.md
  - review/11_neurosymbolic.md
  - review/12_mechanistic.md
  - review/13_internal_debates.md
  - reports/Symbolic cognition across minds and machines.md
  - agenda/research_agenda.md
  - review/digests/03_digest.md
  - review/digests/05_digest.md
  - review/digests/07_digest.md
  - review/digests/12_digest.md
  - semantics/spec/04_decision_brief.md
  - semantics/audit/05_owner_additions_audit.md
  - semantics/audit/06_reader_guide_comparison_and_kernel_check.md
  - semantics/audit/07_kernel_followup_fidelity_and_clamp.md
  - semantics/audit/08_imported_packages_verification.md
  - CHANGELOG.md
  - bibliography/references.bib
layer: semantics (audit; revision stock-take; see ADR-0005)
---

# Revision stock-take 04: the relation sections of the first literature review

Nothing in this file edits the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read, and what was not

Terms. The baseline is `semantics/claude_fable_semantics.md`; line N means a line of it. A relation section is the section headed Relation to the semantics and harness (non-evidential) that ADR-0006 allows in each review chapter, the report and the agenda. Ch NN is review chapter NN; the report and the agenda are the two synthesis files. The ledger is `semantics/spec/04_decision_brief.md`. Ids such as L7-01 are audit 05 findings; CP-L1 to CP-L6 are audit 06's candidate proposals; CFS-S01 to CFS-S12 are the unapproved candidate strengthenings of spec 01.

I read all sixteen relation sections in full (ch 00 to ch 13, the report, the agenda). I read the whole baseline, the whole ledger, the status table of audit 05, sections 3 and 5 of audit 06, section 5 of audit 07, section 1 of audit 08 and the CHANGELOG entry of 2026-12-08. To check the strength of evidence behind a few statements I read short parts of digests 03, 05, 07 and 12, and the verification field of one bibliography entry.

I did not read any chapter body, the evidence matrix, the other ten digests, the harness code, specs 00 to 03, or the full text of audits 05 to 08. Strength labels below are the relation section's own, or a digest's, not my verification.

## 2. What it shows

RV-1. The relation sections cite the baseline by Part and heading, never by line number, and the quotations I spot-checked (about forty, across all sixteen sections) appear verbatim in the baseline. The baseline is unchanged since its import (front matter, line 6), so the citations still hold. Source: my comparison of the quoted phrases with lines 33 to 771. Strength: a spot check by one reader, not an exhaustive check.

RV-2. The strongest tension against the baseline itself, in the report's own ranking, is the class of translation maps: a transport's port maps are unbounded, so a fidelity claim about a trained network may come cheap. Sources: ch 00, Tensions, first item; ch 12, Tensions, first item; ch 13, Tensions, first item; report, bearing on CFS item 5 and Tensions, first item; agenda, item 1 and Tensions, first item. The evidence is [@sutter2025nonlinear] [Marr:A/I]: under five stated assumptions, one of them that the network solves the task, unconstrained maps can align a network with any algorithm for the task, and random networks reached high interchange accuracy; the reply [@geiger2025causalb] restricts admissible maps to those that predict on unobserved inputs, and with disjoint names only the trained network aligned (digest 12, section on challenges and responses). Strength: the digest calls the main result an existence proof, not a guarantee of learnability, and says no principled bound has been established. The baseline guards with provenance, not with (E):

Baseline line 279: "A declared transport does not make an occurrence represent anything; it makes a modeller assert that it does."

Baseline line 664: "A candidate meeting all five conditions of (E) on an admitted contract, with a non-declared transport, that plainly provides no account."

Every section that raises it says the same thing: neither (E) nor (R) bounds the map class, and whether (F1) over every grouping blocks trivial alignments is untested.

RV-3. Graded, ratio-dependent formats sit awkwardly with exact, set-valued fidelity. Ch 04 calls this its strongest constraint: the format diagnostic is ratio-dependent against ratio-independent discrimination [@cantlon2006shared; @agrillo2012evidence] (ch 04, Tensions, first item). Ch 05 cites analog, ratio-limited approximate-number values [@xu2000large]; ch 08 cites disputes settled by ROC slopes and error distributions [Marr:A/I]; ch 12 says binding evidence leans graded [@feng2024language] [Marr:A/I]; the agenda (item 2, Q-39) says confusions graded by distance would fit only a value tolerance, not per-class counting. The baseline offers per-class counting (FS) and mentions, without developing, a value tolerance:

Baseline line 365: "A value tolerance, which replaces the equalities of (F1) and (F2) by closeness under a declared metric on port values, is a further option"

Baseline line 425: "Graded senses of information need a measure over the admitted states, which the semantics takes as a declared input when a claim invokes one."

Strength: the sections call this a modelling constraint, not a counterexample; line 365 makes a graded claim a claim at a new index.

RV-4. The baseline does not say whether gradient training, meta-learning or RLVR (reinforcement learning from verifiable rewards) is selection or induction, and the sections disagree on the nearest case. Ch 01 (item 2) says neither source text settles whether back-propagation is selection or induction; ch 09 (item 2) names a selecting hill-climber as the nearest case; ch 10 (item 4), ch 12 (item 4) and the report (item 3) say the baseline does not classify gradient training; ch 13 (item 2) applies the selection clause to meta-learning. The relevant baseline sentences are lines 240 (hill-climber as a population) and 244:

Baseline line 244: "A learner that retains among candidate transports by a condition is a selection process, and what it retains is selected."

The same line makes a builder that computes a transport without retaining among candidates a maker of induced transports. Gradient descent fits either description depending on how its iterates are read. Strength: an agreement among six syntheses that the text is silent; no source tests it.

RV-5. Derivation 3's corollary is conditional on members reading only an aspect, and the review evidence shows that this condition cannot be assumed for trained models. Accuracy fell when only numbers changed [@mirzadeh2025gsmsymbolic], tracked output probability [@mccoy2024embers] and failed under a new sampling distribution over the same problems [@zhang2023paradox] [Marr:C/A] (ch 09, Tensions, second item; report item 3). Elsewhere the derivation's caveat that a population restriction may fix an untested value fits bees dancing unseen azimuths [@dyer1994development] [Marr:C/A], which digest 03 (item 7) marks as single studies, and chick permanence without occlusion [@prasad2019using], beside a preprint [@wood2024object] (ch 05, third item). Strength: the sections read these as test cases for the qualification at line 715, not as support; provenance of the animal cases is open (ch 03, item 3).

RV-6. (New) measures no expressive power, so the Fodor–Carey dispute does not reach it. Sources: ch 01 item 4; ch 07, second item; ch 13 item 3; report item 6; agenda item 4. The dispute stalls without a shared definition of expressive power [@fodor1975language; @carey2015theories]; Rey allows a psychological, not semantic, gain [@rey2014innate] [Marr:C]. The baseline's clause

Baseline line 520: "A notation that makes known contents tractable is not new content at that grain"

parallels Rey and moves the dispute to a declared grain without settling it. Ch 13 adds that (New) could hold even if Fodor and Rey are right, and that Rey's claim that bootstrapping selects among already-expressible hypotheses bears on Build instead. Strength: an analytic reading shared by five syntheses.

RV-7. The paradigm case of conceptual construction in the review supplies no construction witness in the baseline's sense. The implemented bootstrapping model learns a recursive program over symbolic primitives [@piantadosi2012bootstrapping] [Marr:A] but recombines preselected primitives [@rips2013statistical] [Marr:C] (digest 07, item 2). Read as retention within a fixed population, line 244 classes its output as selected; Carey's account does not say whether the target is available to another process, as the Constructed clause (line 242) requires (ch 07, Tensions, second item; report item 6). Strength: ch 07 calls it a test case for Attack D, not a refutation.

RV-8. Several bodies of evidence fall under the last sentence of the Construction clause (line 510: filling a selected or induced format with a value of its kind is not by itself a nontrivial binding construction), and in each the evidence leaves open whether the format is selected or induced. Cases: experience-set parameters of innate navigational forms [@gallistel2000replacement] [Marr:C] (ch 03 item 2); social role binding [@cheney1995responses] [Marr:A] (ch 04 item 5); language directing attention to dimensions an existing format can bind [@shusterman2011cognitive] (ch 07, third item); structure-dependent rules acquired from rare distinguishing input, where the dispute concerns the constraint's source [Marr:C/A] (ch 02 item 3). Ch 07 (harness item 2) also notes that the harness asks the caller to declare whether a binding goes beyond slot-filling; it cannot check it. Strength: test cases only; the sections claim no verdict.

RV-9. Identification versus production is the baseline distinction that the review most often supports as written. Probes decode properties a network does not use, and removing a property tests use [@hewitt2019designing; @elazar2021amnesic] [Marr:A] (ch 10 item 1; report item 4); accurate state probes sit beside incoherent implied maps [@vafa2024evaluating] [Marr:C/A] (ch 09 item 3); neural decoding [@frankland2015architecture] does not show use (ch 08 item 1); correlational neurolinguistic evidence leaves the production question open (ch 02 item 1). Each section cites line 190, where an identification answer is said not to be a production answer. Strength: analogy and test case; nothing here tests the definition.

RV-10. Derivations 2 and 9 receive many test cases and no support, as the sections say themselves. Cases: Clock and Pizza circuits, one function learned as different algorithms [@zhong2023clock] [Marr:A/I] (ch 00, ch 12); several circuits fitting one behaviour [@meloux2025everything] (ch 13 item 1); stilts and clock shifts as separating edits [Marr:A] (ch 03 item 4; report item 2); counting versus pairing on A^n^B^n^ [Marr:C/A] (ch 06 item 2); recursion versus bounded memory within trained depths, where the decisive test beyond trained depths has not been run (ch 06 item 1). Strength: illustration only; ch 00 notes that Derivation 9's proof is one line.

RV-11. Gallistel's criterion of representation names no history, (R) requires one, and the review recovers no directed history for any animal case, so (R) leaves undetermined what Gallistel's criterion counts representing. Sources: ch 03, Tensions, first item; ch 04 item 1 (tuning in untrained networks and naive animals [Marr:A/I]); ch 06 item 4 (primate call meaning disputed [Marr:A]); ch 08, Tensions, third item (information is not representation). Strength: the sections call it a framework difference; neither verdict refutes the other, and the baseline supplies no default (line 279).

RV-12. Reading a lesion as a deletion edit presupposes subtraction without new processes, which the neuropsychology literature contests [@shallice1988neuropsychology; @thomas2002developmental] [Marr:A] (ch 13, Tensions, second item; ch 01, Tensions, fifth item; aphasia confound dispute [Marr:A/I]). Ch 08 adds that no link between memory and neural substrate has yet been secured by an intervention that changes stored content in a predicted way [Marr:A/I]. The baseline's edit semantics is clean:

Baseline line 127: "A deleted component imposes the full relation on its ports."

Strength: the sections call this a limit on application, not on definitions.

RV-13. The review's evidence on the primitive layer is narrow and partly contested, and the baseline disclaims it. Indexes that survive loss of features rest on one research group [@kibbe2011infants] [Marr:A] (digest 05, item 5; ch 05, first item; ch 08 item 4); the three-slot reading is contested by resource accounts [@bays2008dynamic; @schurgin2020psychophysical]; early physical reasoning accorded with continuity and solidity but not inertia [@spelke1992origins], whereas Derivation 10's persistence components carry velocity (line 765) (ch 05, Tensions). Ch 04 (Tensions, third item) notes that number covers auditory pulses and actions [@nieder2012supramodal] [Marr:A/I], while the primitive layer's ports are persistent things (line 216). Strength: the sections treat these as limits on harness witnesses and as a modelling gap, because

Baseline line 771: "It is not a claim that any actual infant, animal, or program has been shown to instantiate it."

RV-14. Relevance, scope and system boundary stay declared inputs, and the review gives no reason to think a certifying rule is available. The frame problem's epistemological form is unsolved [@shanahan2016frame] [Marr:C] (ch 01, ch 13); no agreed procedure classifies a failure as performance or competence independently of the theory tested [Marr:C] (ch 02 item 4); the comparative-syntax camp kept its hypothesis and tightened criteria after a failure [@ojima2014nonhierarchical] (ch 06); hybrids that reach ceiling all contain an explicit grammar, parser or executor [@zhou2023least], and attributing structure to the model turns on where the boundary is drawn (report item 7; ch 09 item 4). The baseline states the limit (line 198) and requires boundaries to be fixed in advance:

Baseline line 591: "Both are declared before the attribution, not chosen after it."

Strength: the sections read this as supporting the record-keeping discipline (report item 9), on method only.

RV-15. Part IX's clauses on bearing, reason use and receipts receive apt test cases. 59.5 per cent of one model's correct answers had correct proofs [@dekoninck2025open] [Marr:C]; explanations omitted answer-driving factors [@turpin2023language] [Marr:C/A] (ch 09 item 5); answers survived corrupted reasoning traces [@valmeekam2025beyond] (ch 11 item 2; report item 8); an accept/reject signal from a sound validator kept most of the gain of detailed feedback, the detail adding points only in Blocksworld [@stechly2025self] [Marr:C/A] (ch 11 item 1). Strength: test cases that, by ch 11's account, only approximate the clause's per-response edits.

RV-16. One section challenges the sufficiency of (E) on interpretability. For Kodner et al. and Rawski and Baumont, neither peer reviewed, a predictive artefact is no theory [@kodner2023linguistics; @rawski2023modern] [Marr:C] (ch 10, Tensions, second item). The baseline counts a genuine response table as an account:

Baseline line 339: "A table that genuinely encodes an organization's response to every admitted change is not a table in that sense: it satisfies (F1) as a decomposition does"

Ch 10 notes that Attack A needs more, a case that plainly provides no account. Strength: one chapter, non-peer-reviewed sources.

RV-17. On form and meaning, the baseline settles nothing: it derives reference from matter plus a directed history reaching the carrier only through its inputs (lines 43, 256), and does not exclude textual inputs, so neither [@bender2020climbing] nor its replies [@sogaard2023grounding] [Marr:C] decide whether a text-trained system represents (ch 10, Tensions, fourth item). Strength: one chapter; unresolved by its own label.

RV-18. Many harness statements in the relation sections have been overtaken. The CHANGELOG entry of 2026-12-08 (lines 58 to 72) records L7-01, L7-02, L7-03, L4-12 and L8-04 as fixed by rule NC-F (owner-approved that day) and related changes, yet ch 00, ch 06, ch 09, ch 10, ch 11, ch 12, ch 13, the report and the agenda still describe the certification of a bell-beside-tide account, the budget-ignoring fast path or the W4-01 defect as open. The observation in ch 03, ch 04, ch 05, ch 08 and the report that no audit 05 finding covers the undirected marking of induced transports is now ledger item C6. The spec 02 §3.4 overstatements are C3 and C4; the specs' statement that no `src/` code exists is C5; the M4 against M5 labelling disagreement the report notes (Tensions, sixth item) is unresolved in the material I read. The sections also predate audits 06 to 08. Strength: checked against the CHANGELOG and the ledger only.

## 3. What it does not show

The relation sections are non-evidential by rule (ADR-0006), and each says that evidence can motivate, test or constrain a use of the baseline, never confirm or refute a definition, because line 49 claims no system's membership in its classes:

Baseline line 49: "It does not prove that any human, machine, institution or lineage belongs to the classes defined."

So nothing in this material shows that a definition is wrong. The strongest items (RV-2, RV-3) show where an application would be cheap or ill-fitting, and one (RV-16) offers a challenge to sufficiency that the chapter itself says falls short of Attack A.

On humans, other animals and machines, clusters A to D limit what the baseline may assume. It may not assume that any animal navigator, number system or infant object tracker has a directed history: the review recovers none (RV-11, RV-13). It may not assume an object-file inventory of about three slots, an inertial persistence component or a primitive layer whose only ports are things (RV-13). It may not assume that lesions or neural recordings supply clean deletion or content-changing edits (RV-12). It may not assume that trained networks read only aspects, or that their training is selection (RV-4, RV-5). It may not assume that a probe's decodable variable is a used one (RV-9), or that an alignment found by an analyst is a non-declared transport (RV-2).

What is thin. Several statements in the relation sections lean on evidence their chapters or digests mark as weak:

- The infant index evidence is one research group, its categorical content a single study (digest 05, item 5); ch 08 and ch 05 both rely on it.
- The star-compass case that matches the baseline's own induction example at line 244 is one study with a consistent second species (digest 03, item 8; ch 03 item 1).
- The bee ephemeris case is single studies (digest 03, item 7).
- The chick-permanence counter-report is a preprint [@wood2024object] (ch 05).
- The fixed-role shortcut case is a preprint [@zhang2026emergent], and the verbal carry-algorithm account is not peer reviewed [@lindsey2025biology] (ch 12 items 3 and 4).
- The recoding-and-learnability size effect is a preprint [@jia2026scaling] (ch 10 item 5).
- The interpretability challenge rests on two non-peer-reviewed pieces (ch 10).
- The olympiad performance without a checker is a company blog [@luong2025advanced] (ch 09, ch 11, report).
- The typed-feedback advantage holds in one domain, Blocksworld (ch 11 item 1 and harness item 8).
- The semi-free-ranging rhesus paradigms resembling Derivation 10 found no independent replication (ch 04, Tensions, fourth item).
- The map-class result is an existence proof under stated assumptions; no bound has been established either way (RV-2).

Everything here about harness code is second-hand, from relation sections, the ledger and the CHANGELOG.

## 4. Bearing on the baseline

| Finding | Baseline location | Relation | Kind of change it points to |
|---|---|---|---|
| RV-1 | Part 0 to Part XVI, as cited by heading | supports the text as written | none |
| RV-2 | line 232 (Transports); line 279; line 664 (Attack A) | the text is silent | the owner's intent decides |
| RV-3 | lines 359 to 365 (Fidelity at a standard); line 425; line 281 | the text is silent | add a new notion |
| RV-4 | lines 240, 244 (Provenance) | the text is silent | clarify wording |
| RV-5 | line 713 (Derivation 3 corollary); line 715 | supports the text as written | none |
| RV-6 | lines 514 to 520 (Newness, (New)) | the text is silent | the owner's intent decides |
| RV-7 | line 242 (Constructed); line 244; line 673 (Attack D) | the text is silent | the owner's intent decides |
| RV-8 | line 510 (Construction, last sentence) | the text uses a term it does not define | define a term |
| RV-9 | line 190 (The respect is the query); line 425 | supports the text as written | none |
| RV-10 | lines 699 to 705 (Derivation 2); line 755 (Derivation 9) | supports the text as written | none |
| RV-11 | lines 268, 279 (R) | supports the text as written | none |
| RV-12 | line 127 (deletion); line 403 (Redundant routes) | no bearing | none |
| RV-13 | line 216 (primitive layer); line 765; line 771 | the text is silent | clarify wording |
| RV-14 | line 198; line 591; line 650 | supports the text as written | none |
| RV-15 | lines 488, 490, 502 (Bearing, Reason use, Receipts) | supports the text as written | none |
| RV-16 | line 339 (What (E) excludes); line 664 | challenges the text | the owner's intent decides |
| RV-17 | line 43; line 256 (Targets) | the text is silent | the owner's intent decides |
| RV-18 | none (harness and specs) | no bearing | none |

Notes on the table. RV-12 has no bearing because it concerns application, not the text. For RV-13 the clarification in view is whether the primitive layer may carry ports that are not persistent things (number over pulses and actions); the inventory point itself is a deliberate limit (line 216). RV-8 is classed as an undefined term because line 510 defines a nontrivial binding construction only by the exclusion of slot-filling, and every case in the review turns on whether that exclusion applies.

Where findings meet. Part IV's provenance clauses (lines 238 to 252) are where most findings converge: RV-4, RV-5, RV-7, RV-8 and RV-11 all need to know whether a transport is selected, induced or constructed, which the baseline gives only for clean cases, and the evidence cannot supply. Part IV's Transports paragraph (line 232) with Attack A (line 664) is the second meeting point, carrying RV-2 and, through the account-as-table clause, RV-16. Part V's Fidelity at a standard (lines 357 to 373) is the third, carrying RV-3 and the per-class scoring that ch 09, ch 12 and the report use as test cases. Part X's Newness and Construction (lines 510 to 520) carries RV-6, RV-7 and RV-8 together.

## 5. Bearing on open ledger items

- RV-2 touches X8 (declare or restrict the translation maps admitted in fidelity) directly, and X5 and B1 through CFS-S10, whose claim that (F1) is stricter than causal abstraction is unchecked on its abstraction side (L3-06).
- RV-3 touches B3 (coverage of graded standards, CFS-S08). No ledger item covers a value tolerance or a measure over states.
- RV-4 and RV-5 touch B8 (when the population is fixed) only at the edge. No ledger item asks how gradient training is classed.
- RV-6 and RV-7 touch no ledger item. X4 (withdraw or replace CFS-S07's question-finding gate) concerns Build but not expressive power.
- RV-8 touches no ledger item. X11 lists undefined terms (ProducesVia, Lic) but not nontrivial binding construction.
- RV-13 touches B4 (the Derivation 10 role witnesses) only as context.
- RV-14 touches A13 (narrowing after a failure) and A3 (missing declared input).
- RV-15 touches B10 (ReasonUse and recoding), through ch 10 item 5's recodings that differ in learnability [@kallini2024mission] [Marr:A], and C3 through the Blocksworld scope.
- RV-17 touches X9 (a place for informal requirements) only loosely.
- RV-18 touches C3, C4, C5 and C6 (now carrying what the sections said no finding covered) and A2, A10, A11, A13, A14 and B5, which carry L4-01, L5-01, L4-03, L5-03, the ring and phasor point of ch 03 item 6, and the relabelling gate. It also touches section 6 of the ledger: the fixes of 2026-12-08 have closed the L7-01, L7-02, L7-03, L4-12 and L8-04 points.
- X16 (a mechanistic justification for what Θ supplies) is where ch 01 item 3, ch 08 item 1 and ch 12 item 2 meet: each says that which organization a brain or network instantiates is left open, and the baseline assigns it to the physical module (line 281).

## 6. Questions only the owner can answer

1. Is the class of translation maps meant to stay unbounded in (E), with provenance (declared against non-declared) as the only guard, or should a fidelity claim about a trained system carry a declared map-class index? (RV-2; X8)
2. Is gradient training, and are meta-learning and RLVR, meant to count as selection, as induction by a selected builder, or as something the baseline leaves to the physical module? (RV-4, RV-5, RV-7)
3. Is (New) meant to be indifferent to expressive power, so that Origin can hold for a content an earlier state could express but did not deploy? (RV-6)
4. Is the value tolerance of line 365 meant to become a worked notion, with a declared measure over states, for ratio-dependent formats, or to remain an unelaborated option? (RV-3)
5. Is nontrivial binding construction meant to be decidable from a history, or is whether a format was selected or induced a declared input where history cannot be recovered? (RV-8)
