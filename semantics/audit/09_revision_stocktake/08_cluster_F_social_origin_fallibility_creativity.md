---
title: "Revision stock-take 08: notes 31 and 32 on the social constitution of reason, fallibility and the creative process"
created: 2026-12-10
status: draft
method: "LLM-assisted. One reader, not independently checked. Research notes 31 and 32 were read in full (Sources lists skimmed), with the whole baseline and the ledger's summary tables, Group B items B7 to B10, Group C and section 7; no verification record in bibliography/verification/ was opened, no cited work was read, and the notes these two cross-refer to (notes 05, 11, 15, 24, 28, 29, 30) were not read."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/claude_fable_semantics.md
  - research_notes/Symbolic cognition across minds and machines/31_social_constitution_of_reason.md
  - research_notes/Symbolic cognition across minds and machines/32_fallibility_and_creative_process.md
  - semantics/spec/04_decision_brief.md
layer: semantics (audit; revision stock-take; see ADR-0005)
---

# Revision stock-take 08: notes 31 and 32 on the social constitution of reason, fallibility and the creative process

Nothing in this file edits the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read, and what was not

I read the baseline, the Claude Fable Semantics (CFS), in full. I read research note 31 (whether reason is social in origin or in constitution) and research note 32 (fallibility and the creative process) in every section, skimming their Sources lists. I read the summary table of the decisions ledger (`semantics/spec/04_decision_brief.md`, section 2), its items B7 to B10, its Group C list and its section 7 table of candidate additions X1 to X20.

I opened no verification record in `bibliography/verification/`; claim statuses come from the notes' own text, Status columns and Sources lists. I read no cited work. I did not read the notes these two defer to (05, 11, 15, 24, 28, 29, 30), so the experiments on the argumentative theory, process models of insight and social epistemology are outside this report. Throughout, the id F2-n names a finding of this report; a bare number such as note 31 item 9 names a numbered finding in the note.

## 2. What it shows

**F2-1. Three kinds of social claim, and the evidence favours the weakest.** Note 31 separates developmental claims (others are needed for a capacity to form), evolutionary-functional claims (what reasoning was selected for, and how far knowledge is a cumulative group product) and constitutive claims (what makes a judgement correct is fixed by a shared practice), and insists that none entails another (Scope). Its section C takeaway concludes that the developmental evidence supports the claim that social interaction shapes and accelerates reasoning more clearly than the claim that the capacity could not form without it. Strength: the note's own synthesis over reviews and single studies.

**F2-2. The constitutive arguments are theoretical, contested, and mostly spare the formed isolated reasoner.** Wittgenstein (item 8, `wittgenstein1953philosophical`), Kripke's community assertability conditions (item 9, `kripke1982wittgenstein`), Davidson's triangulation (item 13, `davidson1991three`), Brandom's socially instituted normative statuses (item 14, `brandom1994making`) and Bloor's collectivism (item 17) are met by the parity reply that whatever fixes correctness for a community can be fixed by one person's dispositions over time (Blackburn, item 10; Boghossian, item 11) and by Chomsky's appeal to the best theory of an individual's internal state (item 12). Section B's takeaway records that almost everyone allows that a person isolated after a normal upbringing can follow rules and err; the dispute concerns a person isolated from birth. Strength: all [Marr:C] and theoretical; several texts were not seen (Blackburn, Boghossian, Davidson, Brandom); Kripke's note on a Crusoe isolated from birth was not checked (corrected by the verifier).

**F2-3. The classic cross-cultural deficit is better read as task construal.** Luria's unschooled peasants answered syllogisms from experience (item 7, `luria1976cognitive`, field interviews without controls; text not seen). Schooling, not literacy, predicted reasoning-task performance among more than 700 Vai adults (item 27, `scribner1978literacy`, corrected by the verifier); a distant-planet prompt let unschooled Brazilian adults reason from premises (item 29, `dias2005reasoning`), as make-believe did for children (item 28); and a review finds argumentative skill universal (item 30, `mercier2011universality`). All [Marr:A]. The note's challenge section records the cultural-historical reply that needing the frame may itself show a learned task genre, and says the data fit both readings.

**F2-4. Some concepts need a shared symbol system; structured combination and early inference do not.** Adult homesigners failed exact matching above about three (item 25, `spaepen2011number`, single study), and false-belief success tracked mental-state vocabulary (item 25, `pyers2009language`, single study); deaf children without a language model built sentence-level gesture structure, though with a communicative partner (item 24, `goldinmeadow1998spontaneous`, replicated programme). Pre-verbal disjunctive inference is reported at 12 months (item 26, `cesanaarlotti2018precursors`) but contested: Feiman, Mody and Carey found robust success only by about 20 months and lean towards a leaner reading (corrected by the verifier). All [Marr:A].

**F2-5. Accumulated knowledge outruns individuals, but individuals still hold and invent part of it.** A transmission-chain experiment improved an artefact across generations without explicit causal understanding, and transmitted theories were simplistic and sometimes constrained exploration (item 37, `derex2019causal`, single study). Hadza bowyers understood some trade-offs and not others, with knowledge spread rather than concentrated (item 38, `harris2021role`). Children aged 2 to 3.5 invented 11 of 12 wild-ape tool behaviours unaided (item 40, `reindl2016young`, single study). Population-size models of skill loss (item 35) are disputed (item 36, `vaesen2016population`; the reply letter's text was not seen) and the note calls the dispute open. Group-level claims; [Marr:A] for the studies and [Marr:C] for the summary in item 46, which says these accounts limit what one person can know or rebuild, not whether one person can reason.

**F2-6. People overrate their own understanding and blur it with others'.** The illusion of explanatory depth (item 42, `rozenblit2002misunderstood`, 12 studies; replicated with boundary conditions per the table) and the community-of-knowledge effect, in which people rated their own understanding higher when told accessible expert knowledge existed (item 42, `sloman2016your`, four experiments, single study, no independent replication found). [Marr:A]. The note's challenge section says the link from these findings to a constitutively social mind is an interpretation.

**F2-7. Solitary reasoning is weaker at self-criticism on one functional account, as a claim about typical performance.** Mercier and Sperber hold that reasoning evolved to argue and evaluate, predicting myside production and poor solitary self-criticism (item 31, `mercier2011why`, [Marr:C]); item 45 stresses that this is about typical performance, not impossibility, and that the same authors credit individuals with good evaluation of others' arguments. Preschoolers already prefer strong over circular arguments (item 20, `mercier2014early`), which the note says fits either an individual or an evolved social competence; Evans's objection and the experiments are in note 28, which I did not read.

**F2-8. Fallibilist philosophies agree that criticism is the active ingredient and disagree on whether others must supply it.** Peirce (item 1, `peirce1931collected`), Popper's problem, tentative theory, error elimination, new problem schema in which criticism usually yields a new problem (item 2, `popper1972objective`), Lakatos's monster-barring, exception-barring and lemma-incorporation (item 3, `lakatos1976proofs`, text not read in full) and Mayo's severe tests (item 4, `mayo1996error`, quotation at second hand through a review). Item 6 states that none of the four claims a solitary inquirer cannot find their own errors. Lewis's objection that fallible knowledge sounds contradictory, with his contextualist reply, is item 5. All theoretical; [Marr:C] except Lakatos [Marr:A].

**F2-9. Whether something is an error depends on the standard, and judgement errors are relative to a contested norm.** Reason's taxonomy separates slips and lapses (against the agent's own intention) from rule-based and knowledge-based mistakes (item 7, `reason1990human`, corrected by the verifier; book not seen). The heuristics-and-biases effects replicate at scale, anchoring with larger effects than the originals, while two priming effects failed (item 9, `klein2014investigating`, multi-site). Cohen and Gigerenzer dispute the norms (items 10 and 11). Item 12, the note's own inference, says self-detection is possible only against a standard the person can access. [Marr:A] for the effects; [Marr:C] for the norm dispute, which item 11 tags [Marr:C/A] with a stated linking inference.

**F2-10. Self-detection of error is good for actions, partial for reasoning conflicts and poor for one's own biases.** An error-related brain potential follows errors whether or not the person is aware of them, and unperceived errors were almost always corrected immediately (item 20, `gehring1993neural`, `nieuwenhuis2001error`, [Marr:I], with the note's linking inference to [Marr:A] that detection and awareness dissociate). Most reasoners register conflict on biased answers but a consistent subgroup does not (item 17, `deneys2012bias`, `frey2018individual`); the feeling of rightness governs rechecking but tracks fluency, not correctness (item 18, `thompson2011intuition`, sample sizes corrected by the verifier). People do not see their own biases even when told how they arise, and ability does not help (item 16, replicated by `west2012cognitive`). The unskilled-and-unaware pattern is mostly regression and a general better-than-average effect, with a statistically significant but minimal residual in one representative replication (item 15, `gignac2020dunning`, `dunkel2023reevaluating`). One training session delivered by others reduced several biases for two months, with transfer to a field case (item 19, `morewedge2015debiasing`, `sellier2019debiasing`; corrigendum not read). Item 13's authors state their overconfidence explanation as updating from imperfect information, a modelling assumption the note does not adopt. All [Marr:A] unless noted.

**F2-11. The feeling of insight is informative on average and fallible; first-person histories are weak evidence.** Incubation has a reliable, moderate, task-dependent effect (item 24, `sio2009does`, meta-analysis). Self-reported insight solutions are more often correct (item 26, `salvi2016insight`; item 25, `hedne2016intuitive`), but false insights occur (item 27, `danek2017what`), an induced Aha! raised truth ratings of unrelated false statements (item 27, `laukkonen2020dark`, single preregistered study), and the sudden-warmth pattern (item 25, `metcalfe1987intuition`) did not reappear with magic-trick problems, a different task. Retrospective accounts of discovery such as Hadamard's (item 22) fall on the side of Nisbett and Wilson's critique of introspective reports of causes, while concurrent think-aloud reports of heeded content are defended as valid data (item 23, `nisbett1977telling`, `ericsson1980verbal`). All [Marr:A].

**F2-12. Blind variation against sighted variation is unresolved and may not be an empirical dispute.** Campbell held that ideas beyond existing knowledge come from variation without foresight followed by selective retention (item 29, `campbell1960blind`; thesis from the title and secondary sources). Simonton defends this (item 30, text not seen); Sternberg argues variation is mostly sighted (item 30); Kronfeldner argues the dispute concerns interpretation in Darwinian terms (item 31). The equal-odds and random-impact regularities (item 32) do not discriminate blind from guided variation (item 34). Simon held that discovery processes can be specified and compared (item 33, `simon1973does`). [Marr:A], item 29 [Marr:C/A].

**F2-13. Failure helps when it is structured, followed by correction, or built upon.** Error-encouraging training beat error-avoidant training, more so for transfer (item 36, `keith2008effectiveness`, meta-analysis); problem solving before instruction beat the reverse on average, with moderators against it for young learners and domain-general skills, and the instruction comes from others (item 37, `sinha2021when`, meta-analysis). People learned less from their own failure feedback than from success feedback (item 38, `eskreiswinkler2019not`, one paper, five studies). Eventual successes reuse earlier components more efficiently (item 39, `yin2019quantifying`, observational). Near-miss grant applicants who stayed outperformed narrow winners, with higher attrition (item 40, `wang2019early`, single observational study). Wimsatt lists uses of deliberately false models as templates (item 41). All [Marr:A].

**F2-14. People judge their own new ideas poorly, and the field may decide what counts as creative.** Self-selection of one's most creative responses is above chance and varies with openness (item 42, `silvia2008discernment`); idea selection by nominal and interactive groups was not significantly better than chance (item 43, `rietzschel2006productivity`, single study); creators forecast others' novel acts better than managers did, but not their own (item 45, `berg2016balancing`, single field and lab study); generating alone and then evaluating together gave the best ideas (item 44, `girotra2010idea`, group-level). Csikszentmihalyi's systems view makes creativity a verdict of a field of gatekeepers (item 47, group-level, [Marr:C], theoretical). Others [Marr:A].

**F2-15. In machines, a proposer with a separately written checker succeeds where unaided self-correction does not.** FunSearch paired a language model that proposed programs with an evaluator written by people for each problem, inside an evolutionary loop, and found results beyond the best known on well-specified problems (item 48, `romeraparedes2024mathematical`). Revising one's own reasoning answers without external feedback did not improve and sometimes degraded performance; earlier gains relied on oracle labels (item 49, `huang2024large`, replicated per the table). Model-generated research ideas were judged more novel than experts' before execution, and their scores fell more than human ideas' after execution (item 51, `si2025can`, `si2025ideation`, the second a preprint). Model-supplied story ideas raised individual creativity ratings and lowered the variety across stories (item 50, `doshi2024generative`, corrected by the verifier). All [Marr:A].

## 3. What it does not show

Neither note shows that reason is constitutively social or that it is not. Note 31 says the constitutive question is decided, if at all, by argument, and that the parity objection and its rebuttal both remain open (What would settle it). Nothing in either note tests a formed adult isolated after a normal upbringing (note 31 item 47 and its open questions), so no finding here limits a formed solitary reasoner's capacity, as opposed to its typical performance.

The developmental claim is supported only in the weak form, and the strongest evidence against the strong form is itself bounded: the infant result has a leaner reading (item 26), and homesign needs a communicative partner (item 24).

On fallibility, the material shows neither that people cannot detect their own errors nor that they can; it shows a gradient by kind of standard (F2-10). Debiasing evidence rests on two papers by overlapping authors, one with an unread corrigendum. Judgement errors are errors only relative to an experimenter's norm (F2-9), so they cannot by themselves establish a failure by the person's own standard.

On creativity, the material does not settle where new ideas come from. Hadamard's account is retrospective report; the warmth result is contested only on a different task; the equal-odds data cannot separate blind from guided variation (note 32 item 34); Campbell's and Simonton's texts were not seen. Rietzschel, Berg, Mueller, Wang and Laukkonen are single studies. The machine material is five sources (note 32 KQ8); neither note tests a machine whose checker it wrote or revised itself.

Many philosophical claims are known at second hand, through encyclopaedia entries (Blackburn, Boghossian, Burge, Habermas, Mead), a review (Mayo) or summaries (Lakatos, Luria, Reason, Weisberg, Csikszentmihalyi).

## 4. Bearing on the baseline

| Finding | Baseline location | Relation | Kind of change it points to |
|---|---|---|---|
| F2-1 | Line 49, the semantics proves no membership; Part XIV line 656, membership classes | no bearing | none |
| F2-2 | Line 89, explanatory realism: fidelity independent of acceptance | the text says something different (it takes the realist, individualist side of a contested debate) | the owner's intent decides |
| F2-2 | Line 495, (K2) licence Lic, undefined; whether a licence is a social status is open | the text uses a term it does not define | define a term |
| F2-2 | Line 242, critic as another process of the episode; line 530, anticipated critic is owned | supports the text as written (matches the parity reply) | none |
| F2-3 | Line 190, different (C, Q) are different questions; line 508, a narrow use establishes no permanent inability | supports the text as written | none |
| F2-4 | Line 216, primitive layer may carry small numerosities; line 510, reconstruction from a message; line 621, external notation | the text is silent (on capacities that form only through a received symbol system) | the owner's intent decides |
| F2-5 | Line 559, lineages: selected provenance at the lineage, relay gives a rule's signature, (EK) for no one | supports the text as written | none |
| F2-5 | Line 250, construction may operate on selected material; line 240, constructed restriction of a population | the text is silent (on members holding inaccurate theories while the lineage retains) | clarify wording |
| F2-6 | Line 89, systems can be wrong about their own capacities | supports the text as written | none |
| F2-6 | Line 530, outside contributions stay outside; line 502, received claim needs an independent reliability leaf | supports the text as written | none |
| F2-7 | Line 530, construction by anticipating criticism is owned | the text is silent (on how often anticipated criticism works) | none |
| F2-8 | Lines 91 to 93, fallibility, conjecture, criticism, action; line 532, closing an episode | supports the text as written | none |
| F2-8 | Line 198, narrowing after failure is a new claim; line 200, normal conditions fixed in advance; Derivation 7, line 747 | supports the text as written (Lakatos's moves map onto it) | none |
| F2-8 | Line 502, receipts from tests cover the pairs tested; no notion of how probing a test is | the text is silent | the owner's intent decides |
| F2-9 | Line 273, designed error, malfunction, limit relative to production history | supports the text as written | none |
| F2-9 | Line 279, unrecoverable history leaves representation unknown | the text is silent (on how a human study recovers production history) | none |
| F2-10 | Line 488, a signal is not a criticism until an organization represents how it bears | supports the text as written | none |
| F2-10 | Line 220, a classifier reading another component's violations | supports the text as written | none |
| F2-10 | Line 613, scrutinizability; line 530, outside instruction against inside process | the text is silent (on when a taught procedure becomes owned) | clarify wording |
| F2-11 | Line 723, surprise is not a feeling; line 35, provenances told apart by histories | supports the text as written | none |
| F2-11 | Line 279, a later record is not an independent witness; line 242, construction witness | the text is silent (on what may serve as a construction witness in a human episode) | the owner's intent decides |
| F2-12 | Lines 240 and 244, selected provenance; a learner retaining among candidates by a condition is selection | the text uses a term it does not define (whether the environment that enacts retention may lie inside the system boundary) | clarify wording |
| F2-12 | Line 512, construction is not selection; line 673, Attack D second bullet | no bearing (the literature's blind or sighted criterion is not the baseline's criterion) | none |
| F2-13 | Line 293, selection and construction responses to a violation; line 95, operative return | supports the text as written | none |
| F2-13 | Line 275, a system can represent a false theory; line 91, error in the working dependence | the text is silent (on knowingly false models used as instruments of construction) | none |
| F2-14 | Line 47, no merit function; line 561, worth as declared input; Derivation 5, line 731 | supports the text as written | none |
| F2-14 | (New), line 517, newness relative to the system's prior repertoire | the text says something different (empirical novelty is judged by a field) | none |
| F2-15 | Line 240, constructed restriction of a population; line 244, retention by a condition is selection | the text uses a term it does not define (as for F2-12) | clarify wording |
| F2-15 | Line 530 and line 591, a process inside the boundary is the system's whoever wrote it | supports the text as written (verdict turns on the declared boundary) | none |
| F2-15 | Line 89; line 502, supports generated from a conclusion are not receipts | supports the text as written | none |

Several findings meet at Part IV's provenance clauses and Part X's ownership. F2-12 and F2-15 both concern generate-and-test, in a mind or in a machine. Line 244 says that a learner retaining among candidates by a condition is a selection process.

Baseline line 244: "A learner that retains among candidate transports by a condition is a selection process, and what it retains is selected."

Line 242 makes a transport constructed when its target is carried to a process other than the one that exploits it, in particular to a critic.

Baseline line 512: "Construction is not selection. A selected transport has no represented target in its history; a constructed one does, available to a process other than the one that exploits it."

An internal evaluator scoring proposals, as in FunSearch (item 48) or a blind-variation account of thought (item 29), seems to satisfy both. Line 238 reads the clauses in order, Selected first, and line 240 has the environment enact retention, without saying whether processes inside the declared boundary count. This is my inference, not a finding of either note.

F2-2, F2-7 and F2-10 meet at line 530, where an anticipated critic counts as owned.

Baseline line 530: "A critic the system anticipates or imagines is a process inside its boundary, so construction by anticipating criticism is owned."

This matches the individualist parity reply. The empirical material says such criticism is often weak, but it never says impossible, and the baseline makes no claim about efficacy.

F2-6, F2-9, F2-10 and F2-11 all support line 89, which F2-2 shows to be a position taken in a contested debate.

Baseline line 89: "Systems can be wrong about their transports, their observations, their criticisms and their own capacities."

## 5. Bearing on open ledger items

No finding touches Group A (A1 to A17) or Group C (C1 to C10), which concern the kernel, the specs and the witnesses. I did not read the content of CFS-S01 to CFS-S12, so I cannot say whether B1 is touched.

- **B7** (type of the lineage history, line 559): F2-5. A transmission chain (item 37) is a sequence of generations whose comparisons are made by people holding theories. Such a chain is a concrete case against which the typing could be checked; the note does not settle the typing.
- **B8** (whether the population must be fixed before a test): F2-12. Kronfeldner's conclusion that the blind-variation dispute is interpretive (item 31) and the non-discriminating career data (item 34) show what happens when the space of variants is not fixed in advance. This is relevant background; it is not evidence for either option.
- **X7** (record who wrote an account's evaluator): F2-15. In FunSearch people wrote the checker (item 48), and without an external check self-correction fails (item 49). Both bear directly on X7; F2-12 bears on it through the classification question above.
- **X10** (experiments 7B to 7E, including interactive criticism and evaluator revision): F2-7, F2-10 and F2-15. Note 32's What would settle it section proposes comparing no feedback, a separately built checker and another instance of the same model, close to 7D and 7E; it is a proposal, not a result.
- **X11** (define ProducesVia and Lic): F2-2. Brandom makes entitlements socially instituted statuses (item 14). Whether Lic in (K2) is individual or social is a choice the literature leaves open.
- **X12** (layered provenance including institutional authorization): F2-2 and F2-14. Kripke's community assertability conditions, Brandom's scorekeeping and Csikszentmihalyi's field gatekeepers are each a source of institutional standing that X12 would have to place.
- **X13** (joint commitment against the sum of members' states): F2-1, F2-5 and F2-14. Shared intentionality (item 18), the collective brain (item 34) and the alone-then-together result (item 44) are group-level claims; none tests whether a group attitude differs from a sum.
- **X14** (count receipts sharing an upstream source once): F2-6 and F2-15. The community-of-knowledge effect and the reduced variety under shared model assistance (item 50) are empirical instances of dependence on a common source.
- **X19** (check claims resting on *The Enigma of Reason*): F2-7. Note 31 cites the 2011 target article and lists the 2017 book as confirmed but not cited (seed audit), so its claims about solitary performance do not rest on the book.

## 6. Questions only the owner can answer

1. In the Selected clause (line 240) and line 244, can a retention condition enacted by a process inside the declared system boundary, such as a thinker's own judgement over generated variants or an evaluator inside a proposer-checker loop, count as enacted by the environment? If so, such loops are selection by the order of clauses. If not, they can be constructed when the target reaches the evaluator.
2. Is line 89's independence of fidelity from acceptance meant to take the individualist side of the rule-following debate for criticism and standing too? In particular, is Lic in (K2) meant to be a status a lone system can hold, or one a community confers?
3. Can the system s of Build, (G) and (EK) be a group under a declared boundary, so that a group's construction is owned by the group? Or are group-level achievements meant to fall only under the ownerless lineage clause of line 559?
4. Should the baseline say what may serve as a construction witness for a human or machine episode, given that retrospective reports are later records (line 279) and feelings of insight are fallible? Or is that deliberately left to the physical module?
5. Is (New) meant to stay relative only to the system's own prior repertoire, leaving field-judged novelty and worth wholly to the declared normative relation (line 561)?
