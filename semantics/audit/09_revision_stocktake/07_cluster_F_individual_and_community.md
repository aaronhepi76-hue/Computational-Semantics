---
title: "Revision stock-take 07: notes 28, 29 and 30 on the individual and the community in finding truths"
created: 2026-12-10
status: draft
method: "LLM-assisted. One reader, not independently checked. Research notes 28, 29 and 30 were read in every section with their Sources lists skimmed, together with the whole baseline, the ledger's summary table, entries B7 to B12, group C and section 7, and the notes' verification records for a few claims; no cited work, no other note, spec, audit or code was read."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/claude_fable_semantics.md
  - research_notes/Symbolic cognition across minds and machines/28_solitary_vs_interactive_reasoning.md
  - research_notes/Symbolic cognition across minds and machines/29_individual_in_scientific_discovery.md
  - research_notes/Symbolic cognition across minds and machines/30_individual_and_community_epistemology.md
  - bibliography/verification/28_solitary_vs_interactive_reasoning_p1.json
  - bibliography/verification/28_solitary_vs_interactive_reasoning_p2.json
  - bibliography/verification/29_individual_in_scientific_discovery_p1.json
  - bibliography/verification/29_individual_in_scientific_discovery_p2.json
  - bibliography/verification/30_individual_and_community_epistemology_p1.json
  - bibliography/verification/30_individual_and_community_epistemology_p2.json
  - semantics/spec/04_decision_brief.md
layer: semantics (audit; revision stock-take; see ADR-0005)
---

# Revision stock-take 07: notes 28, 29 and 30 on the individual and the community in finding truths

Nothing in this file edits the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read, and what was not

I am reader F1. I read every section of three notes in `research_notes/Symbolic cognition across minds and machines/`: note 28 (experiments comparing a person alone, an interacting group, and a "nominal group", meaning independent answers combined by a rule), note 29 (history, sociology and quantitative study of investigators and scientific communities) and note 30 (social epistemology and formal models of communities). I skimmed their Sources lists. I read the whole baseline, lines 1 to 785, and in the ledger `semantics/spec/04_decision_brief.md` the summary table, entries B7 to B12, group C and section 7 (X1 to X20). I searched the verification records for notes 28 to 30 only for the status of a handful of claims.

I read no cited work; where a note says it saw only an abstract, a description, reviews or secondary sources, I carry that mark over. I did not read notes 24, 25, 31 or 32, the specs, the audits, the kernel or the tests. I cite a claim as "note N, finding M" in the note's own numbering, with its citation key.

Two terms used throughout. A *demonstrable* task is one where a member who has the correct answer can show it to the others in a shared conceptual system (note 28, finding 1). *Process loss* is the shortfall of an interacting group against what its members could produce when their independent work is pooled (note 28, D1).

## 2. What it shows

**F1-1. A correct lone member prevails by argument, not confidence, when the answer is demonstrable; otherwise majority and confidence decide.** Five-person groups on mathematical problems follow a "truth wins" rule [@laughlin1986demonstrability]; individuals shown an argument against their answer switch towards correct answers almost only, regardless of their confidence [@trouche2014arguments]; argument, not display of answers, spreads a counter-intuitive correct answer [@claidiere2017argumentation] (note 28, findings 1, 5, 6). On poorly demonstrable tasks, majority, conformity and confidence prevail even when wrong (finding 35). [Marr:A] Strength: replicated within the Laughlin programme and by independent teams, by the note's account; the 1986 abstract was not retrieved and the core result was confirmed through a secondary index (verification record).

**F1-2. Groups sometimes reach answers no member held, and can beat their best member.** On the selection task 75% of groups against 9% of individuals chose the falsifying cards [@moshman1998collaborative]; the note's own arithmetic (not the authors') says a truth-wins rule would predict roughly 38 to 43%, suggesting co-construction (note 28, finding 2). Groups of three or more beat the best of an equal number of individuals on letters-to-numbers induction [@laughlin2006groups] (finding 3). In laboratory meetings, colleagues modified or discarded 7 of one presenter's 11 inductions, and 30% of inductions and deductions had premises from more than one person [@dunbar1997how] (note 29, findings 15 to 17). [Marr:A] Strength: the selection-task effect is robust in direction but its size depends on prompt and cue distribution (note 28, C1, corrected by verifier); no preregistered multi-site replication was found; Dunbar is one observational study of four laboratories.

**F1-3. What a group gains often stays with the individual.** One group experience gave positive transfer to later solitary problems [@laughlin2008group]; individuals who had decided in teams did better alone up to five weeks later [@maciejovsky2013teams]; adults and 10-year-olds transferred understanding to new problems after group discussion [@trouche2014arguments] (note 28, findings 4, 5). [Marr:A] Strength: two of these are single studies by the note's table; the note found no preregistered replication of transfer, and no test of whether transfer exceeds reading the same arguments in writing (Open questions).

**F1-4. A person's own or assigned critic is weaker than an independent one.** People who did not notice that an argument shown as another's was their own rejected it 56% and 58% of the time, discriminating validity better than for their own [@trouche2016selective] (note 28, finding 11). Authentic dissent beat three forms of assigned devil's advocacy [@nemeth2001devils] (finding 32). Averaging many of one's own estimates is barely better than averaging two people's [@vandolder2018wisdom] (finding 27, corrected by verifier; abstract checked). In machine reasoners, asking one model to criticise and revise its own answer without external feedback did not improve and sometimes reduced accuracy [@huang2024large] (finding 41). [Marr:A] Strength: the selective-laziness result is a single study with no independent preregistered replication (finding 11, takeaway for key question 2); devil's advocacy is a single study with an earlier companion; the inner-crowd comparison is replicated across three observational datasets.

**F1-5. Yet a single reasoner can and does correct itself.** Unconstrained reconsideration lowered belief in false headlines [@bago2020fake] (note 28, finding 12); a second estimate made after considering why the first might be wrong reduces error, and the "crowd within" effect survived a preregistered replication [@herzog2009wisdom; @steegen2014measuring] (finding 26); considering the opposite reduced biased assimilation [@lord1984considering] (finding 28). [Marr:A] Strength: the inner-crowd effect is replicated; the two-response study is single. These tell against the strong argumentative claim that solitary reasoning is poor because reasoning is for dialogue ([@mercier2011why], finding 9, [Marr:C]), a functional claim the note says none of these experiments directly tests (C2).

**F1-6. Interaction can destroy information that individuals hold.** Brainstorming groups produce fewer ideas than pooled individuals [@diehl1987productivity; @mullen1991productivity]; groups favour shared over unique information and are about eight times less likely to solve a hidden profile [@lu2012twentyfive]; sequential public choices lock in wrong majorities on hard questions although each vote becomes more accurate [@frey2021social]; social influence narrows estimates without improving error [@lorenz2011how], while decentralised networks improve it [@becker2017network] (note 28, findings 15 to 22). [Marr:A] Strength: brainstorming, hidden profile and conformity are meta-analysed; cascades and the network results are single studies, and the note reads the Lorenz–Becker disagreement as one about conditions (C3).

**F1-7. Combining sources helps only when they are independent, and copying adds nothing.** Jury theorems need voters better than chance and independent given the truth [@list2001epistemic]; with shared evidence the gain is capped by that evidence, and with misleading shared evidence larger groups become more surely wrong [@ladha1992condorcet; @dietrich2013epistemic]; two experts who agree because one copies the other add nothing over one [@goldman2001experts] (note 30, findings 17, 31 to 33). [Marr:C] Strength: formal results under stated premises; the notes report jury-theorem premises as probabilities over voters' correctness and treat that as a modelling assumption (note 30, Scope).

**F1-8. Whether an individual can discharge dependence on testimony is unresolved.** Coady argues that checking testimony's reliability oneself is impossibly difficult and that the checking observations are themselves testimony-laden [@coady1992testimony]; Hardwig argues that experts depend on other experts for parts of their own results, so either knowledge is held without the evidence or the community is the knower [@hardwig1985epistemic]; Burge grants a defeasible entitlement to accept [@burge1993content]; Lackey requires a reliable statement and positive reasons on the hearer's side, and argues testimony can generate knowledge the speaker lacks [@lackey2008learning] (note 30, findings 9, 13 to 16). [Marr:C] Strength: philosophical argument on all sides; contested.

**F1-9. Autonomy now means discriminating trust, not self-reliance.** Locke held that another's true opinion in one's head is not knowledge [@locke1690essay]; present-day autonomists call total self-reliance irrational and leave the individual the choice of whom to trust, reflective endorsement of trust, or the work of understanding [@fricker2006testimony; @zagzebski2012epistemic; @jager2016epistemic], and Dellsén values expert autonomy for what it does for the community's testimony [@dellsen2020epistemic] (note 30, findings 8 to 12, 45). [Marr:C] Strength: philosophical argument; Zagzebski's chapters and Jäger's thesis corrected by verifier.

**F1-10. Positions that make objectivity a community property name three things an isolated inquirer lacks.** Popper's Crusoe has nobody but himself to check his results and correct prejudices from his own history; objectivity is the inter-subjectivity of method ([@popper1945open], quotations checked by the verifier against the 1945 text). Longino adds that background assumptions are exposed only by people with other assumptions [@longino1990science; @longino2002fate]; Peirce defines truth by the convergence of inquirers [@peirce1878how] (note 30, findings 1, 2, 4, 5). The note records the opposite readings: Popper's wording grants Crusoe self-checking limited by blind spots; Goldman's veritism makes social procedures means valued for reliability, so that, by the note's own inference, an equally reliable lone method loses nothing [@goldman1999knowledge] (finding 7, corrected by verifier); Solomon denies that critical deliberation does the work [@solomon2001social]. [Marr:C] Strength: philosophical argument; contested.

**F1-11. Individual and group rationality can come apart.** Mayo-Wilson, Zollman and Danks prove that, under four stated criteria, methods rational for individuals can make a group irrational and conversely [@mayowilson2011independence] (note 30, finding 23); credit-seeking can bring a community closer to its optimal division of effort than truth-seeking [@kitcher1990division] (finding 18); individually "irrational" stubbornness can keep rival methods in play [@zollman2010epistemic] (finding 22); commitment to one's own hypothesis is described as functional for the community [@mitroff1974norms; @hull1988science] (note 29, findings 18, 21). [Marr:C] for the theorem and theses; the Zollman results are [Marr:A]. Strength: the Independence Thesis is the note's most robust result (Synthesis Q4). The "less communication helps" effect failed robustness checks [@rosenstock2017epistemic; @frey2020robustness] and was reversed in a human experiment [@mason2012collaborative]; the maverick and diversity results face critiques (note 30, findings 24 to 30). Hull's thesis is known from descriptions and reviews; whether partiality helps on net is unmeasured (note 29, finding 22).

**F1-12. Refutation reaches a conjunction, and the community is slow to act on it.** Collins's experimenters' regress says competence and outcome are judged together, so a replication alone is not an independent check [@collins1985changing]; Franklin reconstructs closure from calibration, a found error and failed replications [@franklin1994how]; Collins replies that the weighting was negotiated (note 29, findings 36, 37). Independent replication finds shrunken or absent effects [@opensciencecollaboration2015estimating; @errington2021investigating], reviewers find about 2.58 of 9 planted major errors [@schroter2008what], and failed replications barely change citation [@serragarcia2021nonreplicable] (findings 42 to 50). Many analysts on one dataset reach divergent results unexplained by expertise or priors [@silberzahn2018many; @breznau2022observing] (findings 40, 41). [Marr:A] for the measurements, [Marr:C] for the regress. Strength: the replication projects are contested in interpretation ([@gilbert2016comment; @anderson2016response], corrected by verifier); no study gives the share of errors found by authors, reviewers and later workers (finding 52).

**F1-13. Multiple discovery does not show that an individual was replaceable, and "the same discovery" is itself in question.** Lists of multiples were read as showing discoverers interchangeable [@ogburn1922are; @merton1961singletons]; a chance model reproduces the counts when outcomes depend on which individuals are at work [@simonton1979multiple] (corrected by verifier), so the lists cannot decide (note 29, findings 1 to 4, the last the note's inference). Historians found that the "discoverers" of energy conservation stated different, overlapping things [@kuhn1959energy] (finding 5). [Marr:C] Strength: Merton and Kuhn were seen only through secondary sources; no source estimates whether a discovery would have occurred without a named person.

**F1-14. Bibliometric measures do not identify who originated an idea or whether it was right.** Teams dominate authorship and are more cited [@wuchty2007increasing]; small teams score as more "disruptive" [@wu2019large], but the index is biased by citation inflation and database artefacts [@petersen2024disruption; @holst2026dataset], with a reply not seen [@park2026reply] (note 29, findings 8 to 14). [Marr:A] Strength: observational; the disruption measure is contested; finding 14 is the note's inference from definitions.

**F1-15. Dissent helps a group even when the dissenter is wrong, and lone dissenters' vindication has no base rate.** Pre-discussion dissent raised hidden-profile solution rates even when no member preferred the correct option [@schulzhardt2006group]; minorities move private and indirect measures more than public ones [@wood1994minority] (corrected by verifier) (note 28, findings 31, 33). Legends of the neglected lone discoverer have been corrected [@comfort2001tangled; @oreskes1999rejection], the strong Planck principle failed its Darwinian test [@hull1978plancks], and case lists of resisted Nobel work select on later vindication [@campanario2009rejecting] (note 29, findings 23 to 30). [Marr:A] for the experiments; mostly [Marr:C] for the historical theses. Strength: the dissent study is single; Oreskes, Comfort and Hull et al. are known from abstracts or reviews.

**F1-16. Whether a group can believe, know or have an ability apart from its members is contested.** Gilbert allows a group belief no member holds [@gilbert1987modelling]; List and Pettit show a coherent group must sometimes adopt a conclusion most members reject [@list2011group]; Lackey rejects Bird's knowledge held by science as a whole as cut off from action [@bird2010social; @lackey2021epistemology] (note 30, findings 34 to 38). A "collective intelligence" factor [@woolley2010evidence; @riedl2021quantifying] failed an independent replication that located group performance mostly in member IQ [@bates2017smart] (note 28, findings 36 to 39). [Marr:C] for the philosophical theses, [Marr:A] for the factor studies. Strength: unresolved on both fronts.

## 3. What it does not show

About individuals, the material does not license saying that one reasoner cannot criticise itself: F1-5 shows solitary correction, and the inner-crowd effect is replicated. It does not license saying that an anticipated or imagined critic is as good as an independent one either: F1-4 rests on one selective-laziness study, one devil's-advocate study and one inner-crowd comparison, and none tests an internal critic against an external one with identical content on background-assumption errors (note 30, What would settle it). The argumentative account's functional claim is untested by the experiments cited for or against it (note 28, C2). Popper's, Longino's and Peirce's claims about objectivity and truth are philosophical theses, not findings, and Goldman's instrumental reading is equally available. Nothing measures how often a lone dissenter is right (F1-15), whether a named individual was needed for a discovery (F1-13), or who inside a team originated an idea (F1-14).

About groups, the material does not license saying that groups reason better in general. Most "group superiority" results compare with the average individual, not the best member of a size-matched nominal group (note 28, Scope, [@kerr2004group]); the best-member advantage is clearest in one paradigm. Interacting groups lose to pooled individuals on idea generation, hidden profiles and sequential choice (F1-6). The group-level ability factor is contested (F1-16). The formal community models give how-possibly results whose robustness has failed more than once (F1-11), and their updating rules are each source's modelling assumption. The machine debate results are a parallel in measured outcomes, not evidence of shared mechanism (note 28, takeaway for key question 7). Communities sometimes resist under explicit standards (Oreskes, Thagard), so resistance is not by itself evidence of error.

Known only at second hand: Merton 1961, Kuhn 1959, Olby 1979, Hull 1988, Oreskes 1999, Comfort 2001, Thagard 1998 and Hull et al. 1978 (note 29), and two note 28 results reported at abstract level (findings 8, 23). The Jarvie reading of Popper is attributed but not in note 30's Sources. Many results in notes 28 and 29 are single studies by the notes' own tables.

## 4. Bearing on the baseline

| Finding | Baseline location | Relation | Kind of change it points to |
|---|---|---|---|
| F1-1 | Line 490, Reason use: response must depend on the represented connection, not grounds alone | supports the text as written | none |
| F1-1 | Lines 482 to 488, (K1) Bearing | supports the text as written | none |
| F1-2 | Line 510, Build: subhistory "owned by s"; line 530, Ownership; line 591, boundary declared | the text is silent | the owner's intent decides |
| F1-2 | Line 532, Episodes: difficulty, target, objection, response, without saying whether one system holds all four | the text is silent | clarify wording |
| F1-2 | Line 544, ProducedBy credits each contribution the history establishes | supports the text as written | none |
| F1-3 | Line 510, reconstruction by a learner is construction; relay is not | supports the text as written | none |
| F1-4 | Line 530, a critic the system anticipates or imagines is inside its boundary | the text is silent | the owner's intent decides |
| F1-4 | Line 613, Scrutinizability; line 618, (RC) | the text is silent | add a condition |
| F1-5 | Line 93, Conjecture, criticism, action; line 95, Recursive scrutiny | supports the text as written | none |
| F1-6 | Line 502, received claims and source reliability; line 607, history partly made by the system | the text is silent | add a condition |
| F1-7 | Line 279, a later record derived from the carrier is not an independent witness; line 502 | supports the text as written | none |
| F1-7 | Line 502, receipts counted without a rule for receipts sharing an upstream source | the text is silent | add a condition |
| F1-8 | Line 502, received leaf usable only with an independently held reliability leaf | the text says something different | the owner's intent decides |
| F1-9 | Line 559, Lineages: relay holds a dependence, (EK) holds for no one | supports the text as written | none |
| F1-10 | Line 95, any aspect can become a target; line 613, scrutinizability as a property of one system | challenges the text | the owner's intent decides |
| F1-10 | Line 65, objectivity lives in the physics and the fidelity facts; line 89, Explanatory realism | the text says something different | none |
| F1-11 | Lines 591 and 656, boundary and membership; Part XIII as properties of one system | the text is silent | add a condition |
| F1-12 | Line 500, (K3); line 502, a trusted source contradicting a held claim | supports the text as written | none |
| F1-12 | Line 198, no rule certifies a restriction; line 391, supports assessed are those actually written | supports the text as written | none |
| F1-12 | Line 498, withdrawing a premise removes a license | supports the text as written | none |
| F1-13 | Lines 514 to 517, (New) relative to s's own repertoire; line 514, sameness of content by recoding at grain ℓ | supports the text as written | none |
| F1-13 | Line 47 and line 544, no division of credit beyond what a history establishes | supports the text as written | none |
| F1-14 | Line 47, no merit function or ranking of thinkers | supports the text as written | none |
| F1-15 | Line 488, an adverse signal can open an episode before it is a criticism | supports the text as written | none |
| F1-16 | Line 49, institutions and lineages as possible members; lines 508 and 510, Deploy and Build for a system s | the text is silent | add a new notion |

Notes on the rows. On F1-4 and line 530: the sentence settles ownership, not efficacy; F1-4 does not contradict it, but a reader may take ownership of an imagined critic to mean that anticipation is sufficient for scrutiny or for (EK), and the evidence suggests that an own or assigned critic is weaker than an independent one. The baseline line reads:

Baseline line 530: "A critic the system anticipates or imagines is a process inside its boundary, so construction by anticipating criticism is owned."

On F1-8, the baseline takes a reductionist-leaning position on testimony:

Baseline line 502: "is usable only together with a leaf for the source's reliability on claims of that kind, held independently of the received claim."

Coady's argument (F1-8) is that such a reliability leaf is itself usually testimony-based, which would make few received leaves usable; Burge grants entitlement without it; Lackey's dualism is closest to the baseline. The material does not settle which is right. On F1-9, Locke's individualism and line 559 agree in substance:

Baseline line 559: "A member who holds the practice by relay holds a dependence with a rule's signature, not an account of why it works, and (EK) holds for no one."

On F1-10:

Baseline line 95: "Any aspect of a system's practice, a question, a contract, a transport, a method, an attention policy, can become a target"

Read as a claim that one system alone can make every aspect a target, it is challenged by Popper's and Longino's arguments about unrecognised prejudice and background assumptions; read as a requirement of the class, those arguments bear instead on which systems meet (RC). Popper's "objectivity" is inter-subjectivity of method, not the objectivity of line 65 (physics and fidelity facts); line 89 is a deliberate commitment:

Baseline line 89: "Whether a transport is faithful on a contract is independent of whether anyone accepts it."

On F1-13: two independent discoverers can each satisfy (New), since newness is relative to each system's own repertoire, and Kuhn's objection that "multiples" stated different things is what grain-relative sameness of contents (line 514) lets the semantics record.

Where findings meet. First, the ownership and boundary sentences (lines 510, 530, 591) meet F1-2, F1-4, F1-11 and F1-16: any declared boundary is allowed, including one around a group (line 49 names institutions), but nothing relates a group-bounded system's properties to its members', and the Independence Thesis says they need not follow either way. Second, line 502 meets F1-6, F1-7, F1-8 and F1-12: it blocks circular support and requires a reliability leaf, but has no rule for copied sources and takes a side on testimony. Third, scrutinizability and (RC) (lines 613 to 618) meet F1-4, F1-5 and F1-10: one system does criticise itself, independent critics catch what it misses, and the baseline is silent on whether scrutiny must be independent of the scrutinised system.

## 5. Bearing on open ledger items

The ledger's ids touched by these findings are few; nothing in the ledger is approved.

- **X13** (distinguish joint commitment, a group attitude, from the sum of members' states): F1-16 bears directly; Gilbert, List and Pettit, and Lackey give three incompatible accounts, and the discursive dilemma shows a group attitude can differ from members' proposition-wise majorities. F1-11 bears on the same distinction for rationality.
- **X14** (count receipts sharing an upstream source once): F1-7 supports the need directly (Goldman's conditional independence; jury theorems under correlation), and F1-6 gives behavioural cases (cascades, social influence) in which individually reasonable copying lowers group accuracy.
- **X12** (layered provenance including institutional authorization, in tension with line 89 unless modelled as Lic): F1-10 and F1-12 bear on the tension. The constructivist positions (Bloor, Latour, Collins) are the ones on which institutional processes are part of what makes a fact, which line 89 rejects; Franklin and Laudan support the line 89 side. The material does not decide.
- **X19** (check claims resting on package 1's books, for example interactive reasoning and post-hoc reasons from *The Enigma of Reason*): note 28 holds the experimental record for interactive reasoning (findings 5, 6, 9 to 13) and its critics (findings 12 to 14); it does not cite that book, so it can serve as a cross-check but not as the check X19 asks for.
- **X11** (define ProducesVia and Lic): F1-2 and F1-12 bear only in that distributed contributions (Dunbar) and negotiated weighting of evidence (Collins) are cases a definition of ProducesVia or Lic would have to handle; they supply no definition.
No finding bears on B7 or B10 beyond touching the lines they concern, nor on group A or group C.

## 6. Questions only the owner can answer

1. May the system s in Build, Ownership, Deploy and (EK) be a group of reasoners, such as a laboratory or a team, under a declared boundary; and if so, is any relation intended between what holds for the group and what holds for its members (F1-2, F1-11, F1-16)?
2. Does line 530's sentence on an anticipated or imagined critic settle only ownership, or is it also meant to say that criticism a system supplies to itself can complete a critical episode and support (EK) as an independent critic would (F1-4, F1-10)?
3. Is the source-reliability condition of line 502 meant as a reductionist commitment about testimony, and if Coady's argument is right that the reliability leaf is itself usually received, is it acceptable that few received claims would be usable (F1-8)?
4. Should receipts and received claims that share an upstream source, or that were formed by copying, count once, as X14 proposes, and is the semantics meant to represent cascades in which each copying step is reasonable (F1-6, F1-7)?
5. Is scrutinizability (line 613) meant to require that some critic not formed by the same history as the scrutinised aspect can reach it, or is self-scrutiny sufficient by intent (F1-10)?
