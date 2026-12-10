---
title: "Revision stock-take 06: problem formulation, method transfer and category-theoretic generalisation (notes 24, 25, 27)"
created: 2026-12-10
status: draft
method: "LLM-assisted. One reader, not independently checked. Research notes 24, 25 and 27 were read in every section (their Sources lists skimmed), with the baseline in full and the ledger's summary table and items A9, A11 to A14, B1, B6 to B12, C1 to C10 and X1 to X20; verification records were consulted for eleven keys only, and the notes those three cross-reference (for example 09, 11, 13, 20, 21, 22, 23) were left unread."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/claude_fable_semantics.md
  - "research_notes/Symbolic cognition across minds and machines/24_problem_formulation_theory_revision.md"
  - "research_notes/Symbolic cognition across minds and machines/25_method_transfer_novel_problems.md"
  - "research_notes/Symbolic cognition across minds and machines/27_category_theory_generalisation.md"
  - semantics/spec/04_decision_brief.md
  - bibliography/verification/24_problem_formulation_theory_revision_p1.json
  - bibliography/verification/24_problem_formulation_theory_revision_p2.json
  - bibliography/verification/24_problem_formulation_theory_revision_p3.json
  - bibliography/verification/24_problem_formulation_theory_revision_p4.json
  - bibliography/verification/25_method_transfer_novel_problems_p1.json
  - bibliography/verification/25_method_transfer_novel_problems_p2.json
  - bibliography/verification/25_method_transfer_novel_problems_p3.json
  - bibliography/verification/25_method_transfer_novel_problems_p4.json
  - bibliography/verification/27_category_theory_generalisation_p1.json
  - bibliography/verification/27_category_theory_generalisation_p2.json
  - bibliography/verification/27_category_theory_generalisation_p3.json
layer: semantics (audit; revision stock-take; see ADR-0005)
---

# Revision stock-take 06: problem formulation, method transfer and category-theoretic generalisation (notes 24, 25, 27)

Nothing in this file edits the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read, and what was not

Three cluster E notes were read in every section: note 24 (problem formulation and theory revision), note 25 (adapting known methods to verifiably novel problems) and note 27 (category theory as a route to generalisation). Their Sources lists were skimmed. All three are marked verified, and the marker corrected by verifier is kept below where a finding carries it.

The baseline (`semantics/claude_fable_semantics.md`) was read in full. The decisions ledger (`semantics/spec/04_decision_brief.md`, the ledger) was read in its summary table, items A9, A11 to A14, B1, B6 to B12, and sections 5 to 7. Verification records were queried for eleven keys only, among them penades2025ai, beger2026distinguishing, hu2026metaphor and phillips2016why.

Not read: the notes these three cross-reference instead of restating (09, 11, 13, 20, 21, 22, 23, 26), the full text of any cited work, the audits, the other specs and the harness code. Where a note says it read only an abstract or summary, that limit is carried over. The reader's inference marks a link drawn here and not by the note. Finding ids have the form E2-n.

## 2. What it shows

**E2-1. Representation, not search capacity, governs problem difficulty, and expertise changes the representation before search starts.** Formally isomorphic problems differ several-fold in difficulty according to how their rules are represented, and experts sort problems by principle where novices sort by surface. Source: note 24, KQ1 findings 5 and 6, @simon1976understanding, @kotovsky1985why, @chi1981categorization, all [Marr:A], marked replicated in the note's landmark table. Whether insight needs a special representation-changing process is contested (@knoblich1999constraint against @fleck2013insight, [Marr:A]).

**E2-2. Ill-defined problems are problems with open constraints, and whether they need new mechanisms is unresolved.** Reitman's open constraints are parameters of start, goal or operators that the statement leaves for the solver to close (@reitman1965cognition, [Marr:C]). Whether they need new mechanisms (@simon1973structure, [Marr:C/A], against @rittel1973dilemmas, [Marr:C]) is recorded as unresolved, and no located study measures human formulation against an independent criterion of formulation quality (KQ1, inferences).

**E2-3. Problem finding predicts creativity, reliably but weakly.** A meta-analysis of 40 studies (N = 6,649) gives a pooled r = .22 with high heterogeneity (@abdulla2020problem, [Marr:C], review). The founding study had 31 art students and is correlational (@csikszentmihalyi1971discovery, @getzels1976creative, [Marr:C]); note 24 found no preregistered replication (KQ1, gaps).

**E2-4. Machine discovery succeeds where people fix the formulation, and its measured weaknesses cluster at formulation.** From BACON to robot scientists, success came once variables, hypothesis language, ontology or evaluator were supplied (note 24, KQ2 findings 1, 5 to 8, [Marr:A]). Where systems judged what is worth asking, failures were measured: model ideas rated more novel than experts' lost that advantage after 43 experts executed them (@si2025ideation, [Marr:C], single study), and 24% of 50 model-generated research documents were judged borrowed (@gupta2025all, [Marr:C]). The strongest positive case is one case judged by its investigators, on a question people posed (@penades2025ai, [Marr:C], verified at abstract level).

**E2-5. The representation for free critique is unresolved.** Chalmers, French and Hofstadter argued that discovery and analogy programs succeed because programmers hand-code the representations; Forbus and colleagues replied that mapping is a separable domain-general process; Lenat and Brown conceded that AM worked largely because its LISP syntax mapped onto elementary mathematics (note 24, KQ2 findings 3 and 4, [Marr:A], both corrected by verifier; internal-debates table: unresolved).

**E2-6. Abduction, coherence and belief revision are intractable in general, tractable under parameters nobody has measured.** Basic abduction is complete for the second level of the polynomial hierarchy (@eiter1995complexity), and revision of finite bases is similarly hard, with parameterised tractability (@pfandler2015parameterized, corrected by verifier); all [Marr:C], formal. No study measures those parameters in realistic problems (KQ6), and implemented abductive and inductive systems locate formulation in a user-supplied vocabulary or language bias (KQ3, finding 6, [Marr:A]).

**E2-7. Formal revision presupposes a fixed language, and people protect theories more often than they revise them.** AGM-style results presuppose a fixed vocabulary, so revision needing new vocabulary is outside their scope by construction (note 24, KQ4 inferences). People follow none of four formal minimal-change definitions (@elio1997belief, [Marr:C/A], single study). Chinn and Brewer list seven responses to anomalous data, of which six protect the prior theory, including excluding the data and making a peripheral change (@chinn1993role, [Marr:A], review, corrected by verifier: no frequency ranking is reported).

**E2-8. Clarification helps when grounded in a check and hurts when indiscriminate.** Checked ambiguity detection raised code-generation success (@mu2024clarifygpt, n = 10 real users), indiscriminate questions degraded diagnosis (@li2024mediq), and accuracy fell 39% on average when a task was revealed across turns (@laban2025llms); all [Marr:C], with small real-user evidence (KQ5).

**E2-9. In people, retrieval of a remote source is the bottleneck, while mapping once the source is named mostly succeeds.** About 10% solve the radiation problem without a source, about 30% after an unhinted source and about 80% after a hint (@gick1980analogical via @kubricht2017individual, [Marr:C]); the percentages come from a 2017 summary, the 1980 tables were not read, and no preregistered direct replication was found (note 25, KQ1 finding 1 and gaps). Surface similarity governs retrieval and relational structure governs judged soundness (@gentner1993roles, [Marr:A]). Far transfer of trained skills is small or null under good controls (@sala2019near, [Marr:C], review, corrected by verifier).

**E2-10. Machine method transfer drops most where the familiar method stops applying, and output parity can hide a different rule.** On expert-verified hard perturbations of MATH every one of 18 models lost about 10 to 25 points, small drops occurred on method-preserving perturbations, and a prominent error was applying the original technique without checking its assumptions (@huang2025mathperturb, [Marr:C], single study read in structured summary). On ConceptARC, 2025 reasoning models reached human pass@1 in text, but about 27% of o3's correct outputs came with an unintended or wrong rule, against about 7% for people, and image input fell to at most 29.2% (@beger2026distinguishing, [Marr:C], single study; the verifier rates claim fidelity partially). Note 25: later models narrow the gap, and narrowing is not invariance (KQ2, inferences).

**E2-11. Novelty can be shown to be absent but not shown to be present, and no study verifies method-level novelty.** Contamination tests can certify contamination but not its absence (@oren2024proving, @duan2024membership, [Marr:C]); reported training cutoffs are unreliable (@cheng2024dated, preprint); and no study verifies that the method, as against the item, was absent from training (note 25, KQ5 finding 37 and inferences). Note 25 states that this weakens successes and failures alike (challenge C5).

**E2-12. A sound checker filters outputs, but gains are bounded by the generator and by checkers that people write.** Note 25 (KQ3, inferences) concludes that accuracy in generate-and-test with a sound checker is an empirical property of generator coverage; self-repair gains are modest once costs are counted (@olausson2024selfrepair, [Marr:C]); AlphaEvolve's novelty is of the output object, checked by a human-written evaluator, not of the method family (@novikov2025alphaevolve, white-paper preprint, [Marr:C]). Note 24 says the same of FunSearch (KQ2 finding 8).

**E2-13. Building an abstraction is measured apart from reusing it, and LLM-built libraries were found almost never reused.** Symbolic library learners build and reuse abstractions measured by compression (@ellis2021dreamcoder, @grand2024lilo, [Marr:A]); a reuse audit of two LLM library learners found reuse extremely infrequent, with gains coming from self-correction (@berlotattwell2024library, [Marr:C], workshop paper, unreplicated, no author reply found). Note 25 finds no machine study using the human design with a verified-novel target and a human control (KQ4, inferences).

**E2-14. Category-theoretic frameworks for learning are claims about specification and composition, and their transfer claims are idealised and untested.** Backprop as functor shows that learners compose and says nothing about out-of-distribution behaviour (@fong2019backprop, [Marr:A], formal). Yuan's transfer theorem assumes a feature-aligned functor under infinite data and zero error and has no experiments (@yuan2023power, [Marr:C], version corrected by verifier); functor-framed prompting stipulates functoriality without ablating it (@zhang2023meta, preprint). Note 27 found no demonstrated case of a language model applying a learned method to a verifiably novel problem class by an explicit structure-preserving map (KQ6), a search result and not proof of absence (finding 27).

**E2-15. Measured structural gains are local and come from a constraint the designer supplies.** Equivariant and symmetry-augmentation methods solved held-out-primitive SCAN splits with a given or extracted group but not the length split or recursion (@gordon2020permutation, @akyurek2023lexsym, [Marr:A]); algorithmic alignment gave size extrapolation within trained algorithms (@ibarz2022generalist, @bounsi2024transformers, [Marr:A]); extrapolation needs the task-specific non-linearity built in (@xu2021how, [Marr:A]). Simpler augmentation matched or nearly matched the constrained methods (@akyurek2023lexsym, @brehmer2025does, [Marr:A], single studies). Note 27's best-supported response concedes that the gain comes from the constraint and that category theory states and derives it (KQ5, takeaway).

**E2-16. The categorical account of systematicity and analogy in people is formal, with one mixed human test and thin reception.** Phillips and Wilson derive systematicity from adjunctions, and recursion from F-(co)algebras (@phillips2010categorial, @phillips2012categorial, [Marr:C]). Their one direct human test found systematicity only under some training orders and needed an added cost-of-induction assumption (@phillips2016why, [Marr:C/A], single study by the authors, verified at abstract level). No published critique was found, and analogy-as-functor definitions are untested (@ott2025types, [Marr:C]). The clearest measured cross-domain procedural transfer by language models was implicit, through metaphor, and harmful (@hu2026metaphor, [Marr:C], preprint, judged without executing code).

## 3. What it does not show

None of the three notes tests the baseline, and none says whether any system satisfies (G), (New), Build or (EK). Since the baseline claims no system belongs to its classes (line 49), this material can illustrate a definition but not confirm one, and every link to a baseline clause is the reader's inference.

On formulation (note 24), with no independent criterion of formulation quality (E2-2), the evidence concerns product creativity (E2-3) or systems given their question (E2-4), and positive machine formulation is one case (@penades2025ai). The complexity results (E2-6) are worst-case. The tacit-knowledge evidence does not show formulation knowledge to be unarticulable (note 24, KQ6).

On transfer (note 25), the human base rates are known at second hand (E2-9), and several human studies were read only as abstracts or secondary summaries (KQ1, gaps). The machine results are mostly single studies, several preprints, stopping at o1-class models for the hard-perturbation sets (KQ2, gaps). Because novelty is certifiable only one way (E2-11), neither a drop on variants nor parity shows the presence or absence of the skill. Only reuse measurement bears directly on method construction, and its one machine result is negative and unreplicated (E2-13). Whether difficulty, rather than novelty, drives the perturbation drops is open (challenge C4).

On structural mathematics (note 27), most LLM-facing categorical work is position papers or idealised theorems (E2-14). The only report of categorical priors giving no gain is a single-author unreviewed preprint, in-distribution, cited by the note at low weight (@kari2026cognitive). The cognitive programme has thin reception and no fit against rival models on shared data (E2-16). Where note 27's sources model language or learning probabilistically or by gradients (for example @bradley2022enriched), that is their modelling assumption.

## 4. Bearing on the baseline

| Finding | Baseline location | Relation | Kind of change it points to |
|---|---|---|---|
| E2-1 | Line 472 (Recoding), line 520 under (New) | supports the text as written | none |
| E2-1 | Line 490 (Reason use), read with line 472 | the text says something different | the owner's intent decides |
| E2-2 | Part III, lines 174 to 186, 202 (a question as a sextuple with fixed C and Q) | the text is silent | add a new notion |
| E2-3 | Line 37, at least half of creativity | the text claims more than this supports | the owner's intent decides |
| E2-4 | Line 530 (Ownership), line 194 | supports the text as written | none |
| E2-4, E2-12 | Derivation 5, lines 727 to 731; Attack E, line 677 | the text is silent | clarify wording |
| E2-5 | Line 510 (Build: filling a format), line 528 | supports the text as written | none |
| E2-6 | Derivation 5; Part XII usability, line 605 | the text is silent | the owner's intent decides |
| E2-6 | Line 198 (restriction recorded, not certified) | supports the text as written | none |
| E2-7 | Line 198, line 557, Derivation 7 | supports the text as written | none |
| E2-8 | Line 530 (Ownership); line 47 (division of credit) | the text is silent | add a condition |
| E2-9 | Line 510 (reconstruction and relay), line 530 | supports the text as written | clarify wording |
| E2-9 | (New), line 517; line 528 (a transport as content) | the text is silent | clarify wording |
| E2-10 | Derivation 9, line 755 | supports the text as written | none |
| E2-10, E2-15 | Derivation 3 corollary and consequence, lines 713 to 715 | supports the text as written | none |
| E2-11 | (New), lines 514 to 517; line 650 (missing input) | the text is silent | add a condition |
| E2-12 | Line 605 (recognizer); line 530 | supports the text as written | none |
| E2-13 | Deploy, line 508; Build, line 510; active route, line 480 | supports the text as written | none |
| E2-14 | Lines 33 and 234; Derivation 11, line 775 | supports the text as written | clarify wording |
| E2-15 | Line 240 (a constructed restriction of a population) | supports the text as written | none |
| E2-16 | Part IV transports, lines 228 to 234 | no bearing | none |
| E2-10, E2-14, E2-16 | Part XIII, line 637 | supports the text as written | none |

E2-1. The isomorph evidence fits the baseline's separation of content from tractability.

Baseline line 472: "Preserving content is not preserving tractability"

Baseline line 520: "A notation that makes known contents tractable is not new content at that grain"

It also sharpens ledger item B10: recodings people find several-fold harder preserve content, while Reason use (line 490) asks content-preserving recodings to reach the same transition.

E2-2. Part III fixes a question's contract and query, and line 202 lets a defective question be an event; an ill-defined problem is neither, but a partial question with open constraints.

Baseline line 202: "A question may fail to pick out its alleged target, assume an incompatible baseline, or combine incompatible requirements. Its formulation is still an event."

The text has no notion of closing an open constraint, which is where note 24 locates formulation.

E2-3. Line 37 makes a quantitative-sounding claim.

Baseline line 37: "question-finding is at least half of creativity"

If it is meant empirically, the only measured association is r = .22 with high heterogeneity. If it is meant as emphasis or definition, the notes neither support nor refute it.

E2-4, E2-12. The ownership clause already treats an outside question as an outside contribution, which fits every positive machine case in note 24 and the evaluators of note 25.

Baseline line 530: "Work supplied from outside that boundary, a diagnosis, a decisive question, an instruction about what to read, remains an outside contribution however it is executed inside"

Derivation 5 establishes representability only. The notes contain no clean instance of found and owned question-finding against which Attack E (line 677) could be tested, so they neither challenge nor exercise it.

E2-5. Line 510 denies that filling a supplied format is construction and line 528 makes adding a port construction, so the hand-coded-representation critique is expressible.

Baseline line 528: "A dimension of variation mentioned in passing is not thereby a port of the account; it becomes one when the account admits changes to it, and adding it is construction."

E2-6. The formal location of formulation in a user-supplied vocabulary matches line 198's refusal to certify restrictions.

Baseline line 198: "What makes a restriction appropriate to the question asked is a substantive, criticizable part of the claim; the semantics records the restriction and supplies no rule that certifies it."

Nothing addresses the cost of finding a question; whether a resource index belongs there, as line 472 puts one on tractability, is the owner's call.

E2-7. Chinn and Brewer's protective responses, excluding data or making a peripheral change, are the moves lines 198 and 557 index as new claims. The baseline has no ordering of revisions like AGM minimal change, and (P) ranks nothing; since people do not follow minimal change, the notes give no reason to add one.

E2-8. Questions formed jointly across turns are addressed only by the ownership clause and line 47's refusal to divide credit beyond the history; how such a question is attributed is unstated.

E2-9. A hint is an instruction about what to read, so under line 530 retrieval in hinted transfer is not owned; line 510's test of reconstruction matches how the notes detect transfer.

Baseline line 510: "Reconstruction by a learner is construction; relay is not."

Whether applying a known method to a new target makes a new transport under (New) (line 528 lets c be a transport) is unstated, while the literature separates noticing from adapting.

E2-10. Correct outputs with unintended rules are a measured case of Derivation 9's claim that output descriptions do not determine accounts. The pattern of small drops on method-preserving variants and large drops on method-breaking ones has the shape the corollary to Derivation 3 describes.

Baseline line 715: "interpolation within what the history contained is fixed by it, and what it leaves open lies at new kinds of change."

This is illustration only: no note shows these transports selected in the baseline's sense.

E2-11. (New) quantifies over a prior repertoire that, for machine systems, cannot now be recovered at the method level. Lines 279 and 650 make representation unknown and verdicts unsettled when history or input is missing; no such sentence is stated for (New). Line 502 (receipts cover the pairs tested) matches the notes' asymmetry.

E2-12. A human-written evaluator is a recognizer in the sense of line 605 and lies outside what is owned unless the declared boundary includes it.

E2-13. Build and Deploy (a retained capability) are separate predicates, and an active route is read from history, not result (line 480); a reuse audit is the empirical form of that distinction.

E2-14. Note 27's literature consistently treats categorical structure as bookkeeping for composition rather than a source of transfer. The baseline's category sentence is of that kind: it follows from Derivation 11.

Baseline line 33: "Organizations and the faithful transports between them form a category: a faithful model of a faithful model is a faithful model (Derivation 11)."

The text claims no more than composition, but its place in Part 0, beside kinds as isomorphism classes (line 158), could be read as a claim that the categorical form does explanatory work, inviting note 27's redescription criticism. Yuan's assumed functor resembles a declared transport, which line 35 admits only as convenience.

E2-15. Designer-supplied groups are what line 240 calls a constructed restriction. Members depending on input only through a group orbit read an aspect in the Derivation 3 corollary's sense, and the pattern (primitives solved, length not) fits it; this is the reader's inference.

E2-16. The baseline does not claim that cognitive analogy is a transport, so the thin evidence for analogy as functor has no bearing on Part IV. The untested recursion-from-coalgebra claim touches Part XIII's depth condition without changing it. The absence of demonstrated transfer to a verified-novel class is consistent with line 637.

Baseline line 637: "Recursion does not entail universality; a historical extension does not certify it; a finite performance record does not establish it."

Where findings meet. Three places gather several findings. The ownership clause, line 530, is met by E2-4, E2-8, E2-9 and E2-12: every positive machine and hinted-human case in the notes depends on an outside question, hint or evaluator, and the clause already handles them, though jointly formed questions are not covered. Derivation 5 and line 37 are met by E2-2, E2-3, E2-4 and E2-6: the notes leave representability untouched and give no instance against which Attack E could be tested, and they locate formulation in partly specified problems that Part III does not represent. The Derivation 3 corollary and (New) are met by E2-10, E2-11 and E2-15: the empirical shape of transfer fits the corollary, while the impossibility of recovering a method-level repertoire leaves (New) without a stated rule for an unrecoverable history.

## 5. Bearing on open ledger items

- **B1 and X4 (CFS-S07, question-finding gated by non-vacuity).** E2-2, E2-3, E2-4: the notes locate question-finding in closing open constraints and choosing what is worth asking, neither of which non-vacuity tests; they do not decide the gate.
- **A9 (closed question kinds; a find or attribute kind).** E2-2, E2-4: formulating a question is a distinct activity in the literature, which bears on whether a find kind is needed.
- **A13 (narrowing after a failure).** E2-7: protective responses to anomalies are the human counterpart of narrowing under the old id.
- **X7 (evaluator authorship).** E2-4, E2-12: every machine success in notes 24 and 25 used a human-written evaluator or question.
- **X9 (informal requirements).** E2-2, E2-8: ill-defined and multi-turn problems are requirements not yet an organization.
- **X10 (experiment 7C, method construction).** E2-13 supplies the literature's measure (reuse counts with ablation) and its one negative result.
- **B8 (population fixed before a test).** E2-15: designers fix the group before training, the case B8 would require; no counter-case appears.
- **B10 (ReasonUse and recoding).** E2-1: content-preserving recodings differ several-fold in human difficulty.
- **X2 and X8 (Derivation 11 and the category sentence; admitted translation maps).** E2-14: functor-based transfer claims assume the map exists, the risk X8 names.
- **X6 (proved against conjectured complexity).** E2-6: proved worst-case results, unmeasured parameters.
- **A3 and A11 (unsettled; untested against absent).** E2-11: unverifiable novelty is untested, not absent, which bears on reporting (New) when the repertoire is unrecoverable.

No finding touches A1, A2, A4 to A8, A10, A12, A14 to A17, B2 to B7, B9, B11, B12, C1 to C10, or X1, X3, X5 and X11 to X20.

## 6. Questions only the owner can answer

1. Is line 37's at least half of creativity an empirical estimate, a definitional emphasis, or a claim about what the class must represent? The only measured association in these notes is weak (E2-3), so the answer decides whether a revision weakens the sentence or leaves it.
2. Should a question with open constraints, not yet a fixed contract and query, be a representable object, or is question-finding representable only from the moment C and the query are fixed (E2-2)?
3. Is the category sentence in Part 0 and line 234 meant to do any work beyond the composition result of Derivation 11 (E2-14)?
4. When the prior repertoire before an episode cannot be recovered, as with method-level contamination, is (New) unsettled, as representation is under line 279, or is some default intended (E2-11)?
5. When a known method is applied to a new target after an outside hint, which part, if any, counts as owned and new: the noticing, the new transport, or neither (E2-9)?
