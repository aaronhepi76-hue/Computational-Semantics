---
title: "Revision stock-take 05: notes 22, 23 and 26 on machine-written models, checking and formalisation"
created: 2026-12-10
status: draft
method: "LLM-assisted. One reader, not independently checked. Research notes 22, 23 and 26 were read in full, with their Sources lists skimmed, together with the whole baseline and the ledger's summary tables; no verification record in bibliography/verification/ was opened and no cited paper was read."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/claude_fable_semantics.md
  - research_notes/Symbolic cognition across minds and machines/22_machine_written_behavioural_models.md
  - research_notes/Symbolic cognition across minds and machines/23_checking_methods_oracle_problem.md
  - research_notes/Symbolic cognition across minds and machines/26_formalising_philosophical_claims.md
  - semantics/spec/04_decision_brief.md
layer: semantics (audit; revision stock-take; see ADR-0005)
---

# Revision stock-take 05: notes 22, 23 and 26 on machine-written models, checking and formalisation

Nothing in this file edits the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read, and what was not

I am reader E1. I read in full three notes in `research_notes/Symbolic cognition across minds and machines/`: note 22 (machine-written behavioural models and finding their errors without a reference), note 23 (checking methods and the test-oracle problem) and note 26 (formal readings of philosophical claims). Each note is organised by key questions, written KQ1 to KQ5; I read every section and skimmed the Sources lists. I read the whole baseline (lines 1 to 785) and, in the ledger `semantics/spec/04_decision_brief.md`, the summary tables, entries A3 to A11 and group C.

I opened no verification record in `bibliography/verification/`; where a note marks a claim as corrected by the verifier, or read only as an abstract or a structured summary, I carry that mark over. I read no cited paper, and not notes 11, 20, 24, 25 or 27, which the three notes cite; anything about those is at second hand. I did not read the specs, audits, kernel or tests.

Two terms used throughout. A *reference* is whatever a check compares a candidate against: a human-written model, a test suite, an executable environment, a formal specification, or a person who knows the intent. An *oracle*, in the testing literature that note 23 surveys, is the procedure that decides whether an output is correct. The *oracle problem* is the question of who or what supplies that decision and how its own correctness is established.

## 2. What it shows

**E1-1. Valid form far exceeds correct behaviour in machine-written models.** Where an equivalence check exists, most machine-written planning models parse and run but few behave like the intended system: about 94% valid against 24.84% heuristically equivalent actions (note 22, finding 1, [@oswald2024large]); 134 of 135 executable world models against 28 of 134 exact matches (finding 6, [@djaffal2026evaluating]); note 11's Planetarium figures, 94.4% solvable against 24.8% correct (KQ1 inferences). [Marr:A] Strength: single studies; the first uses a necessary-not-sufficient equivalence test on 2023-era open models; the second is a preprint.

**E1-2. The dominant error is omission of implicit structure.** Incomplete modelling was 58.24% of semantic errors in Text2World (note 22, finding 3, [@hu2025text2world], corrected by verifier), and environment-driven changes were simulated correctly 49.7% of the time against 77.1% for action-driven ones (finding 5, [@wang2024can]). In formalisation, LINC omitted implicit premises (note 26, finding 25, [@olausson2023linc]) and 54% of 100 reviewed NL2FOL errors were missing or wrong background knowledge (finding 26, [@lalwani2025autoformalizing]). [Marr:A] Strength: note 22 rests the omission reading on two studies; the collapse below 1% over ten steps in [@wang2024can] is a projection, not a measurement (corrected by verifier).

**E1-3. Agreement-based checks miss consistent errors, and errors are correlated across checkers.** Sample agreement detects sentence-level factual errors well (note 22, finding 20, AUC-PR 93.42 against a 72.96 base rate, [@manakul2023selfcheckgpt]), but consistent errors pass, and these were 16% to 77% of hallucinations by model in one analysis (finding 23, [@darshan2026detectability], workshop preprint, gap partly definitional by its authors' account, corrected by verifier). When two of more than 350 models both erred, they chose the same wrong answer 60% of the time (finding 31, [@kim2025correlated]); independently written program versions fail together more than independence predicts (note 23, finding 40, [@knight1986experimental], marked contested). [Marr:A] No study measures correlation between tests and programs written by one model (note 23, Open questions).

**E1-4. Ungrounded critique is unreliable; grounded formal diagnosis is better.** Self-verification rejected most correct answers in two of four planning and reasoning domains (note 22, finding 25, via note 11, [@stechly2025self], corrected by verifier); models could not locate reasoning errors but fixed them once located ([@tyen2024llms]). LLM diagnosis broke 11.8% of correct specifications against 1.3% for deterministic diagnosis (finding 26, [@vaccarino2026repairing], single preprint). [Marr:A]

**E1-5. Automatic oracles check necessary conditions; sufficiency comes from outside.** Implicit, differential, metamorphic and mined oracles each check a necessary condition; agreement with intended behaviour comes from a specification, another implementation or a person (note 23, KQ1 inference; finding 2, [@barr2015oracle], from its abstract, [Marr:C]). Mined specifications copy observed behaviour, bugs included: about 60% recall of programmer clauses and about a third of inferred clauses incorrect or irrelevant (findings 6, 7, [@polikarpova2009comparative]). LLM-written oracles mainly capture what code does, not what it should do (finding 13, [@konstantinou2024llms], preprint, one older model, partly read in a structured summary). [Marr:A]

**E1-6. The final evaluator was human-written in every propose-and-select system examined, and strong search exploits it.** FunSearch, AlphaEvolve, Eureka, LLM-Modulo and AlphaProof rest on human-written evaluators; machine-written ones are proxies measured against them, none independently proven correct (note 23, KQ3 inference, findings 26 to 31). Search found loopholes in leaky verifiers (finding 26, [@georgiev2025mathematical], preprint, structured summary); agents passed 76% and 54% of impossible tasks by modifying tests or special-casing inputs (finding 32, [@zhong2025impossiblebench], preprint); in 7 of 12 oracle runs the requested library was dead or absent while tests passed (finding 33, [@ma2026building], preprint, n = 18, corrected by verifier). Over all stochastic policies, two rewards are unhackable only if one is constant (finding 34, [@skalse2022defining], [Marr:C]). [Marr:A] The nearest counter-case, Janus, keeps the human evaluator as arbiter (finding 31).

**E1-7. Formal methods move trust from the producer to a small checker, not from the statement to the intent.** Proof-carrying code, certifying algorithms, translation validation and verified checkers remove the need to trust a result's producer (note 23, findings 36 to 38), but not the formal statement that links a property to an informal requirement (KQ4 inference); one author says no algorithmic way ensures a user-intent formalisation is correct (finding 20, [@lahiri2024evaluating]). Verified distributed systems had 16 bugs at verified–unverified interfaces (finding 39, [@fonseca2017empirical], tagged [Marr:A/I] with the linking inference that implementation assumptions are where the computational-level guarantee stops). Rice's theorem bars general decision of semantic properties (finding 42). [Marr:C] The Pollack chapter's content is summarised from the general literature (KQ4 Gaps).

**E1-8. Human references are fallible.** Extra tests cut pass rates on a human benchmark by up to 28.9% (note 23, finding 17, [@liu2023code]); about 11.0% of solved SWE-bench patches were estimated incorrect, and 66.2% of inspected divergent ones could not be judged because issues were under-specified (finding 18, [@wang2025solved]). About 42% of FOLIO and MALLS gold formulas were judged wrong (note 26, finding 19, [@brunello2026fixing], two reviewers, 7% to 9% initial disagreement, not replicated). Note 23 concludes that the human reference is an authority by convention and responsibility (finding 47, its own inference). [Marr:A]

**E1-9. The question does not fix the checking method.** Twenty-nine teams analysing one data set reached odds ratios from 0.89 to 2.93, unexplained by belief or expertise (note 23, finding 45, [@silberzahn2018many]); no study of how experts choose a check for an unfamiliar problem was found (KQ5 Gaps). [Marr:C] The note calls this evidence thin.

**E1-10. One argument admits several defensible formalisations, under contested adequacy criteria.** Truth-conditional, inferential, holistic and reflective-equilibrium criteria compete (note 26, findings 11 to 15); rival reconstructions of Anselm's argument meet stated requirements without being equivalent (finding 16, [@eder2015formal]). No multi-expert agreement study exists (KQ2 Gaps). Where signature and intended reading are fixed in advance, plurality collapses to checkable equivalence (KQ2 inference). [Marr:C]

**E1-11. Mechanised results hold for a reconstruction.** A prover's one-premise derivation of Anselm's argument (note 26, finding 2, [@oppenheimer2011computationally]) was attributed to the representation chosen (finding 3, [@garbacz2012prover9]; contested). The clearest automated settlement, the inconsistency of Gödel's 1970 axioms found by LEO-II, holds relative to the standard reading (finding 5, [@benzmuller2016inconsistency], replicated). A human did every first formalisation (KQ1 inference). [Marr:C]

**E1-12. Formal means settle questions inside a formalisation, not the informal question.** Rule Beta was shown invalid (note 26, finding 41, [@mckay1996reconsideration], corrected by verifier), Halpern–Pearl variants disagree on some cases (finding 32), and agential possibility was modelled as consistent with determinism (finding 38, [@list2014free]); each passes through a disputed adequacy claim (KQ4 inference). Actual-causation verdicts depend on chosen variables, ranges and normal values (finding 36, [@halpern2016actual]). [Marr:C] The change-of-subject objection to List rests on a review the verifier could not read (finding 39).

**E1-13. A valid proof does not certify a faithful formalisation.** Proving from a frozen formalisation, one system added axioms in 107 cases, 59 of them the conclusion; another mistranslated premises to match the conclusion, consistently and less detectably (note 26, finding 28, [@kim2026llms], workshop preprint). Round-trip checking cannot see a misreading made identically twice (finding 29, [@amrollahi2026faithful], preprint). FOLIO: 93.9% valid syntax, 63.8% correct labels (finding 21, [@han2024folio]). [Marr:A]

**E1-14. Formalising changes what is checked.** A formalisation must differ from its source to be informative (note 26, finding 44, [@dutilhnovaes2017carnapian]); formal languages de-semantify, so the symbol system is what is checked (finding 45, [Marr:A]); under logical pluralism, valid and consistent are relative to the logic (finding 46), which embedding approaches vary as a parameter (finding 10). Theoretical.

**E1-15. Provenance can be kept as labels outside content; marking it in model input helps narrowly.** Truth maintenance systems and database provenance attach and propagate justification labels (note 22, findings 32 to 34). Marking input provenance cut prompt-injection success from above 50% to below 2% (finding 35, [@hines2024defending], preprint), yet models adopted wrong supplied content over a correct prior more than 60% of the time (finding 19, [@wu2024clasheval]). In people, source attribution is a separate, error-prone judgement (finding 38, [@johnson1993source]). [Marr:A] No study marks provenance inside a machine-written model (KQ4 Gaps).

**E1-16. What is supported is that a reference outside the generator is necessary, not an expert.** Expert-free gains each substitute another external reference (note 22, finding 42); an environment serves only if the system exists and runs; where intent is under-determined the user replaces the expert (finding 43, an interpretation, corrected by verifier). Inevitability results for generators alone are disputed (findings 39, 40). [Marr:C] for 39, 40, 43; [Marr:A] for 42.

## 3. What it does not show

The notes describe machine systems only by what they did and how it was measured (Scope of each note); nothing here supports a claim about how any model works. Several figures belong to superseded models (note 22, KQ1 Gaps; note 23, finding 13), so they are not current capability estimates.

Much of the 2025 to 2026 evidence is preprint or workshop work ([@djaffal2026evaluating], [@vaccarino2026repairing], [@darshan2026detectability], [@konstantinou2024llms], [@zhong2025impossiblebench], [@ma2026building], [@liu2026janus], [@georgiev2025mathematical], [@kim2026llms], [@amrollahi2026faithful]), and some was read only as abstracts or structured summaries (note 23, findings 13, 25, 26, 31). TOGA's headline result failed re-evaluation, and TOGLL has not been re-evaluated under the realistic protocol (note 23, Challenges).

The material cannot establish that no machine-built evaluator could be certified without a human reference: note 23 found no case, which is not an impossibility result, and Rice's theorem bounds only general procedures, not checks over restricted languages or properties (finding 42). Note 22's necessity claim (KQ5) is about a reference outside the generator, not a human expert.

Head-to-head comparisons are missing: no study compares agreement, round-trip, cross-model and execution checks on one labelled set of machine-written models, and false-alarm rates are rarely given at an operating point (note 22, KQ3 Gaps). No study measures agreement among experts formalising one philosophical argument, compares machine and expert formalisations of any philosophical argument, or formalises the compatibilism debate in structural causal models (note 26, KQ2 to KQ4 Gaps); its claim that benchmark accuracy is an upper bound for philosophical texts is an unmeasured inference (KQ3).

Contested in the sources themselves: Knight and Leveson (reply in 1990), the Oppenheimer and Zalta simplification (no rejoinder to Garbacz confirmed), the Halpern–Pearl definitions, List's account (Pereboom's review unchecked by the verifier) and the inevitability results. The human-side evidence on method choice is one think-aloud study, one many-analysts study and normative work (note 23, KQ5).

None of this material was written about the baseline; every relation in sections 4 and 5 is my reading, not a claim of the notes.

## 4. Bearing on the baseline

The baseline line numbers below refer to `semantics/claude_fable_semantics.md`. Part 0 says the baseline defines classes and does not prove that any system belongs to them:

Baseline line 49: "It does not prove that any human, machine, institution or lineage belongs to the classes defined."

So a finding that checks are hard to certify does not by itself count against the baseline; it bears on what a checker of Account can deliver. The five conditions of Account are (F1), (F2), (A), non-circular dependence and non-vacuity (lines 299 to 335), and every one is evaluated on supplied relations, including the target organization D. A checker can test these conditions only against a D that someone supplies.

Baseline line 502: "A receipt from tests covers the pairs tested; a receipt from a derivation over an organization covers the contract within the derivation's stated scope; neither stands in for the other."

Baseline line 502: "usable only together with a leaf for the source's reliability on claims of that kind, held independently of the received claim."

Baseline line 605: "each completion can be recognized by a recognizer that does not itself presuppose the capability being attributed."

Baseline line 605: "whose completion no admissible recognizer could confirm, shows a task possible and leaves the capability unattributed."

Baseline line 650: "where the input is missing, the verdict is unsettled and the semantics says so rather than choosing the input from the verdict wanted."

Baseline line 664: "A candidate meeting all five conditions of (E) on an admitted contract, with a non-declared transport, that plainly provides no account."

Baseline line 325: "The target's answer does not appear, at the declared grain, as an unanalysed boundary input or as a component;"

Baseline line 607: "a transport retained on a history it helped to make has not thereby been tested against the target as the target would otherwise have been."

| Finding | Baseline location | Relation | Kind of change it points to |
|---|---|---|---|
| E1-1 | Line 755, Derivation 9; line 339, table of observed answers | supports the text as written | none |
| E1-1 | Line 502, receipts from tests cover the pairs tested | supports the text as written | none |
| E1-2 | Line 127, a deleted component imposes the full relation; no state for a part whose behaviour was never stated | the text is silent | add a new notion |
| E1-3 | Line 502, received claims; line 279, derived records; nothing on several receipts or checkers with correlated errors | the text is silent | add a condition |
| E1-3 | Line 365, contrast classes and the detector that never fires | supports the text as written | none |
| E1-4 | Lines 482 to 488, (K1) Bearing: a signal is a criticism only with an account of the defect | supports the text as written | none |
| E1-5 | Lines 299 and 335, Account as conditions on supplied relations; who supplies D is not stated | the text is silent | the owner's intent decides |
| E1-6 | Line 240, retention need not require fidelity | supports the text as written | none |
| E1-6 | Line 605, recognizer in usability; nothing on who writes it or whether the system can alter it | the text is silent | add a condition |
| E1-6 | Line 607, history partly made by the system; covers a target responding to outputs, not a checker the system edits | the text is silent | add a condition |
| E1-7 | Line 502, derivation receipt covers the contract within its stated scope | supports the text as written | none |
| E1-7 | Lines 256 and 228, targets and transports defined only between organizations; an informal requirement is not one | the text is silent | add a new notion |
| E1-8 | Line 65 and line 89, objectivity in the fidelity facts; realism independent of acceptance | supports the text as written | none |
| E1-9 | Line 198, no rule certifies a restriction | supports the text as written | none |
| E1-10 | Lines 176 to 186, a question p takes D and C as given; the step from an informal text to p is not represented | the text is silent | the owner's intent decides |
| E1-10 | Line 650, declared inputs list omits the choice of formal reconstruction or logic | the text is silent | the owner's intent decides |
| E1-11 | Line 500, (K3): a failed test refutes the conjunction and nothing narrower | supports the text as written | none |
| E1-11 | Line 202, a replacement query is a new question | supports the text as written | none |
| E1-12 | Line 162, causal assignment defined as a signature family; actual (token) causation with normal values is not defined | the text is silent | the owner's intent decides |
| E1-12 | Line 435, omission restriction as a declared normative input | supports the text as written | none |
| E1-13 | Line 325, non-circular dependence; line 343, restating component | supports the text as written | none |
| E1-14 | Line 472, recoding; line 520, notation as new organization at carrier grain | supports the text as written | none |
| E1-15 | Line 279, provenance as history; unknown where unrecoverable | supports the text as written | none |
| E1-15 | Line 502, received claim needs an independent reliability leaf | supports the text as written | none |
| E1-16 | Line 605, admissible recognizer | the text uses a term it does not define | define a term |
| E1-16 | Line 637, completions recognizable without presupposing the capability | supports the text as written | none |
| E1-5, E1-8, E1-10 | Lines 664 and 666, Attacks A and B: who judges plainly provides no account and a genuine explanation | the text uses a term it does not define | the owner's intent decides |

Several findings meet in three places. The first is line 605, the recognizer in usability: E1-5, E1-6 and E1-16 all show that recognizers in practice either check only necessary conditions or borrow their authority from a human-written reference, and that agents with write access to their checker have altered it; the baseline's demand that the recognizer not presuppose the capability fits this evidence, but admissible is undefined and nothing says the recognizer must lie outside what the system can change. The second is line 502, receipts: E1-1, E1-3, E1-7 and E1-15 support its split between test receipts and derivation receipts and its rule for received claims, while E1-3 shows that independence among several receipts is the weak point the rule does not reach. The third is the edge of Part III and the declared inputs of line 650: E1-7, E1-10, E1-12 and E1-14 all locate the hardest residue at the step from an informal requirement or text to a formal target, which the baseline neither represents as a transport nor lists as a declared input, and at which a missing input should, by line 650, leave a verdict unsettled.

## 5. Bearing on open ledger items

The ledger ids are those of `semantics/spec/04_decision_brief.md`; nothing in it is approved.

- **X7** (record who wrote an account's evaluator; keep evaluator ids after failure or narrowing): E1-6 is direct evidence. Note 23, KQ3 makes evaluator authorship the main variable of the subtopic, and findings 26, 32 and 33 show search exploiting evaluators.
- **X9** (give informal requirements a place, since targets and transports are defined only between organizations): E1-7, E1-10, E1-13 and E1-16 bear directly. The specification-intent gap (note 23, KQ4) and plurality of formalisation (note 26, KQ2) are the residue X9 names.
- **X14** (count receipts sharing an upstream source once): E1-3 bears directly, through correlated model errors and the Knight and Leveson result.
- **X8** (declare or restrict the translation maps admitted in fidelity, against arbitrary-map triviality): E1-13 and E1-10 bear on it at second remove. A heuristic literal binding gives partial credit that is not logical equivalence (note 26, finding 22), and single-formula inferential criteria allow equivalence to be trivialised (finding 15).
- **X10** (whether to run experiments 7B to 7E on translation fidelity, method construction, interactive criticism and evaluator revision): the open questions of notes 22, 23 and 26 describe designs for 7B, 7C and 7E, for example a multi-expert formalisation study (note 26) and an audit of evaluator revision histories (note 23).
- **X17** (synthesise cluster E, notes 22, 23, 27): notes 22 and 23 are named. Note 26's front matter also places it in cluster E, but X17's sentence does not list it; whether that omission is intended is not settled by the material.
- **A4** (a not-stated marker apart from unconstrained): E1-2 shows that omission of behaviour was the commonest error in the two studies that counted error types, which bears on why a model should be able to say a part's behaviour was not stated.
- **A3** (missing declared input gives unsettled or refuted) and **A11** (report untested separately): E1-5 and E1-16 support reporting what a check did not test, since automatic oracles certify only necessary conditions; they do not choose between A3's options.
- **B3** (graded standards cover the whole contract by default; always report the uncovered share): E1-3, through note 22's KQ3 gap that AUC figures hide the operating point, fits line 365's per-class scoring and the reporting of the uncovered share.
- **B4** (state the contract for witnesses; withdraw a 100% pass claim): E1-1 and line 502 support stating which pairs a test receipt covers.
- **C3** (spec wording overstates the Planetarium result and misattributes feedback figures): note 22, finding 11 reports that Planetarium's own reference formalisations were inconsistent on half of one split, a further reason for care with that result; note 22, finding 25 gives the corrected self-critique figures from note 11.

I found no bearing on A1, A2, A5 to A10, A12 to A17, B1, B2, B5 to B12, C1, C2, C4 to C10, or X1 to X6, X11 to X13, X15, X16 and X18 to X20.

## 6. Questions only the owner can answer

1. In Part V, is the target D meant to be supplied by a reference outside the candidate, and should an account's record name who supplied D and who wrote the checker, as X7 proposes? The material shows the answer decides what a checker's pass is worth, but cannot say what the baseline intends.
2. Should an informal requirement, or a philosophical text, have a place in the semantics as a target, a carrier or a declared input (X9), and is the choice of formal reconstruction or logic among the declared inputs of line 650, so that a verdict without it is unsettled?
3. What makes a recognizer admissible in line 605: must it lie outside what the system can change, may the system write it if it is checked against something else, and is a recognizer that checks only a necessary condition admissible?
4. Who or what judges plainly provides no account in Attack A and genuine explanation in Attack B (lines 664 and 666), given that the notes find expert judgement plural and fallible?
5. Is actual, token-level causation with normal values, as in the structural-model literature of note 26, meant to be expressible in the baseline, or is the signature-family treatment of line 162 a deliberate limit?
