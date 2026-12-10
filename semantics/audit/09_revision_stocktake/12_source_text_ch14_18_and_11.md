---
title: "Revision stock-take 12: Deutsch (2011), chapters 14 to 18 and pages 302 to 303, against the baseline"
created: 2026-12-10
status: draft
method: "LLM-assisted. One reader, not independently checked. Chapters 14 to 18 (pages 353 to 459) and pages 302 to 303 of chapter 11 of the book were read in full, with the baseline in full and the decision brief's summary table, group B, group C and section 7; the rest of chapter 11, chapters 1 to 13, group A's detail, the specs, the research notes and the other audits were left unread."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/claude_fable_semantics.md
  - semantics/spec/04_decision_brief.md
  - "Deutsch, David (2011). The Beginning of Infinity: Explanations that Transform the World. Chapters 14 to 18, and chapter 11 pages 302 to 303."
layer: semantics (audit; revision stock-take; see ADR-0005)
---

# Revision stock-take 12: Deutsch (2011), chapters 14 to 18 and pages 302 to 303, against the baseline

Nothing in this file edits the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read, and what was not

Terms used here. The baseline is `semantics/claude_fable_semantics.md`, the Claude Fable Semantics (CFS); *line N* means a line of it. The ledger is `semantics/spec/04_decision_brief.md`, whose ids (A1 to A17, B1 to B12, C1 to C10, X1 to X20) name decisions waiting for the owner. The book is David Deutsch, The Beginning of Infinity (2011), cited by page. A finding id has the form D4-n. Display tags such as (E), (G), (EK), (P), (R), (U1) to (U3) and (RC) are the baseline's labels: (E) defines an account, (G) origin, (EK) created explanatory knowledge, (P) repair, (R) representation, (U1) to (U3) universality, (RC) recursive capacity. A contract is the baseline's set of admitted changes a claim ranges over; a transport is its structure-preserving map between organizations; provenance is the history kind of a transport (selected, constructed, induced, declared, accidental; lines 236 to 248). A meme, in the book, is an idea that is a replicator (p. 369).

I read the baseline in full; the book's chapters 14 (Why are Flowers Beautiful?), 15 (The Evolution of Culture), 16 (The Evolution of Creativity), 17 (Unsustainable) and 18 (The Beginning) in full, with their terminology lists and summaries; and pages 302 and 303 of chapter 11 (The Multiverse). Of the ledger I read the summary table, group B, group C and section 7, not group A's detail. I did not read the rest of chapter 11, chapters 1 to 13, any research note, spec, other audit or harness file. The book's claims are reported as the book's; I do not judge whether they are true. The book assigns no Marr levels; where a claim concerns cognition, the tag is my assignment.

## 2. What it shows

Chapter 11, pages 302 to 303

**D4-1.** Knowledge-creating entities are unusual channels of information flow: because the growth of knowledge is error-correction and there are more ways of being wrong than right, such entities become more alike across histories than other things do, and their effects need not diminish with distance (p. 302). Any other explanation-creator would rank with us (p. 303). Kind: argument, partly speculative; the book says it holds only so far as is known (p. 302).

Deutsch p. 302: "Since the growth of knowledge is a process of error-correction, and since there are many more ways of being wrong than right,"

Chapter 14, Why are Flowers Beautiful?

**D4-2.** Good music and good scientific explanations share one attribute, being hard to vary while still doing the job (p. 353). Design is shown where changing any detail would destroy the function (the watch), not where it survives alteration (the sun as timekeeper); flowers pass (p. 363). Kind: argument, with a criterion of method.

Deutsch p. 353: "Shaffer and Wheeler were describing the same attribute: being hard to vary while still doing the job."

**D4-3.** Elegance is the beauty in explanations; it is not the same as goodness or truth, since beautiful hypotheses are refuted, but truth is so often elegant that elegance is a useful heuristic when searching for fundamental truths, a regularity that itself needs explaining (p. 355). Kind: definition and argument, with an unsupported general claim about the history of science.

Deutsch p. 355: "Elegance is the beauty in explanations. It is by no means synonymous with how good, or how true, an explanation is."

**D4-4.** There are objective aesthetic truths; aesthetic values cannot be deduced from scientific theories, but they are linked to physical facts through explanations, and facts can criticize aesthetic theories (p. 354); artistic values are not subordinate to or derived from anything else (p. 366). Kind: argument; the book's summary calls flowers' cross-species appeal *evidence* (p. 368).

Deutsch p. 366: "artistic values are not subordinate to, or derived from, anything else."

**D4-5.** Where creators such as Mozart showed no visible effort, the book infers from its theory that conjecture and error still occurred unseen (p. 356). Kind: argument from theory to an unobserved process [Marr:A].

Deutsch p. 356: "the effort, and the mistakes, did happen, invisibly, inside their brains."

**D4-6.** Biological co-evolution created knowledge: criteria evolved in insects and means of meeting them in flowers, and both had to be hard to vary to resist forgery (pp. 360 to 361). Across a gap with no shared genetic knowledge, the book guesses, objective beauty is the easiest hard-to-forge signal (p. 362). Kind: empirical claim about evolution, then a conjecture the book calls its own guess (p. 362).

Deutsch p. 360: "That is what gave flowers the knowledge of how to attract insects,"

**D4-7.** Beauty is of two kinds, parochial (local to a species, culture or person) and universal; creating the second requires knowledge with universal reach (p. 364). Humans are like a species in knowledge content, so communicating something new across the gap between persons pushes them to seek universal truths (pp. 364 to 365). Kind: argument; *reach* here means applicability across domains and minds.

Deutsch p. 364: "Creating either kind of beauty requires knowledge; but the second kind requires knowledge with universal reach."

**D4-8.** Pure art and pure science both seek objective truth through good explanations; in music the explanation is inexplicit, and is predicted to become expressible in words (pp. 365 to 366). Poetry and mathematics build variants of ordinary language to state things efficiently (p. 366). Kind: argument and prediction.

Deutsch p. 365: "the relevant knowledge is itself not expressed in words – it is inexplicit."

**D4-9.** Progress is unlimited only in the objective direction (p. 366). Self-expression conveys what is already there, while objective progress creates something new, with many errors per success (p. 367). Kind: argument.

Chapter 15, The Evolution of Culture

**D4-10.** A culture is a set of ideas that cause holders to behave alike; every idea has an inexplicit component, so two people rarely hold exactly the same idea, and a culture is a set of variants (pp. 369 to 370). Kind: definitions and empirical claims about people (schisms after founders die, p. 370) [Marr:C].

**D4-11.** A joke may evolve with no author, by imperfect retelling and selection for amusement; or its variations may be designed by many co-authors, in which case it would be misleading to say no one created it, although possibly no one understands why it is funny (pp. 372 to 373). Kind: argument with a plausibility claim.

Deutsch p. 373: "although the joke was indeed created by variation and selection, its funniness was the result of human creativity."

**D4-12.** Creativity is itself an evolutionary process within individual brains: conjecture is variation and criticism is selection, and blind variations and selections add up to creative thought at a higher level of emergence (p. 373). Kind: claim about humans, stated as known although the same page concedes its workings are unknown (p. 373) [Marr:A].

Deutsch p. 373: "we do know that it is itself an evolutionary process within individual brains."

**D4-13.** Holders often do not know why they enact a meme; the reason is objectively in the meme; native speakers follow grammatical rules they cannot state, and people give false explanations, even to themselves, of their own behaviour (pp. 374 to 375). Kind: empirical claim about humans, supported by examples of English usage only [Marr:C].

Deutsch p. 375: "people enacting all sorts of other memes often give false explanations, even to themselves, of why they are behaving in that way."

**D4-14.** A meme must be expressed as behaviour every time it replicates, because a recipient cannot see its representation in the holder's mind; it alternates between a brain form and a behaviour form, faces two selections per generation, and must contain knowledge of how to be assimilated and enacted (pp. 375 to 378). Kind: argument with empirical claims (p. 377).

Deutsch p. 375: "Each meme has to be expressed as behaviour every time it is replicated."

**D4-15.** Memes are *selfish*: the variant that spreads is the one best at displacing rivals, whether it benefits or harms its holders (pp. 378 to 379). Kind: argument.

**D4-16.** A static society changes too slowly for its members to notice (pp. 380, 396). Suppressing variants is a mopping-up operation; the primary method of stasis is to disable creativity and critical faculties in upbringing (pp. 381 to 382). Its memes evolve implicit knowledge of human vulnerabilities (pp. 382 to 384). Kind: argument with sweeping historical claims, including one the book says it can deduce without consulting history (p. 386) [Marr:C].

Deutsch p. 382: "The primary method is always – and can only be – to disable the source of new ideas, namely human creativity."

**D4-17.** Rational memes rely on recipients' critical faculties to be replicated; anti-rational memes rely on disabling them (p. 396). Ideas that survive many generations of unpredictably varying criteria are truths with reach, and rational memes depend on criticism for faithful replication (pp. 387 to 388); each kind replicates worse in a society of the other kind (pp. 389 to 390). Kind: definitions and argument.

Deutsch p. 388: "they positively rely on such criticism for their faithful replication."

**D4-18.** The contrast between *evolution* and *heroic inventors* makes sense only in a static society; in a dynamic one innovations emerge from individual minds, and evolution largely within one mind is creativity, not meme evolution (p. 394). Kind: argument.

Deutsch p. 394: "when evolution takes place largely within an individual mind, it is not meme evolution. It is creativity by a heroic inventor."

**D4-19.** Hidden memes can be detected indirectly: signs are behaviour faithfully repeated, behaviour that persists when its justification disappears, and one's own bad explanations of it (p. 395). Institutions should be judged by whether they set up conditions for anti-rational memes (p. 396). Kind: rule of method.

Chapter 16, The Evolution of Creativity

**D4-20.** Creativity evolved rapidly while innovation was almost absent for many thousands of years, so it was not selected for innovation; sexual selection is implausible because creativity is hard to evolve and hard to assess, and it evolved only once (pp. 399 to 402). Kind: empirical claims about human evolution, asserted from the palaeontological record without citation [Marr:C].

**D4-21.** Memes cannot be acquired by imitation, since *imitate Popper* has infinitely many interpretations and one must already know the idea to imitate the behaviour (pp. 403 to 404). Humans instead explain behaviour: a student may acquire a lecture's meme without repeating a sentence, or recover it through a reporter's misconceptions (pp. 409 to 410). Kind: argument with empirical claims about learners [Marr:C].

Deutsch p. 404: "There are infinitely many possible interpretations of ‘imitate Popper’, each defining a different behaviour for the imitator."

Deutsch p. 410: "Rather than imitating behaviour, a human being tries to explain it – to understand the ideas that caused it"

**D4-22.** Parrots and apes avoid the ambiguity of copying by inborn criteria that fix one meaning per copiable action; a parrot repeating Popper's sentences transmits them as the air does, without acquiring them (pp. 405 to 406). On the book's report of Byrne's *behaviour parsing*, apes connect known elements by simple statistical patterns, without explanatory knowledge (pp. 407 to 409). Kind: empirical claims about animals, second-hand (Byrne is named, not cited), with mirror neurons offered as a probable mechanism (p. 405) [Marr:A].

Deutsch p. 406: "The sound of the meme would be there, but its meaning would not."

**D4-23.** Acquiring a meme and doing science pose the same problem, discovering a hidden explanation from evidence; the imitation view repeats the error of empiricism, inductivism and Lamarckism, instruction from the environment (p. 411). Memes are not derived but created afresh by the recipient (p. 412). Kind: argument.

Deutsch p. 412: "They are created afresh by the recipient. They are conjectural explanations,"

**D4-24.** Human creativity evolved to replicate memes faithfully, and the same mechanism creates new knowledge, a jump to universality (pp. 411 to 412); creativity is a property of software, a combination of genes and memes (pp. 414 to 415), and is necessary and sufficient for human meme replication, so bodily adaptations are not functionally necessary (p. 416). Kind: argument and conjecture (the book calls it speculation, p. 415, and a rough reconstruction, p. 412) [Marr:I].

Deutsch p. 415: "my speculation is that the creativity program is not entirely inborn. It is a combination of genes and memes."

Chapter 17, Unsustainable

**D4-25.** *Sustain* means both providing what is needed and preventing change (pp. 421 to 422, 441). Solving a problem creates new problems; only progress is sustainable (pp. 422, 436). Kind: definition and argument.

Deutsch p. 422: "You have to live the solution, and to set about solving the new problems that this creates."

**D4-26.** *Poor resource management* explains almost nothing, since anything is a resource; Caesar's death as *imprudent iron management* misses the point; a collapse is explained by why errors went uncorrected (p. 423). Kind: argument about what makes an explanation good.

**D4-27.** Achieving physical transformations the laws allow is a matter of knowing how; knowledge converts landscapes into resources; resources afford opportunities but cannot create ideas (pp. 424 to 425, 429 to 430). Kind: argument with undocumented historical claims.

**D4-28.** No resource strategy, political system or scientific method guarantees good outcomes, so the only rational policy is to judge institutions, plans and ways of life by how well they correct mistakes (p. 436). Kind: rule of method.

Deutsch p. 436: "The only rational policy, in all three cases, is to judge institutions, plans and ways of life according to how good they are at correcting mistakes:"

**D4-29.** Forecasts that depend on future human responses are almost pure prophecy, unlike conditional climate predictions, because they depend on knowledge not yet created (pp. 438 to 439); every prediction carries an implicit proviso that new knowledge may intervene (p. 457). Kind: rule of method.

Chapter 18, The Beginning

**D4-30.** Knowledge is never *nearly there*; fundamental discoveries bring new modes of explanation (p. 444), and growth of knowledge is best framed as a passage from problems to better problems, which embody more knowledge (pp. 446 to 447). Kind: argument and prediction.

Deutsch p. 444: "the most fundamental discoveries have always, and will always, not only consist of new explanations, but use new modes of explanation."

**D4-31.** Since humans are already universal explainers, there can be no superhuman mind as such, only faster thinking with more memory; humans and AIs will be equal in every important sense (p. 456). Kind: argument from universality, with predictions.

Deutsch p. 456: "Universality implies that, in every important sense, humans and AIs will never be other than equal."

**D4-32.** The book leaves open what separates a simulation of a person from a recording of that simulation (p. 459), and says only one way of thinking can make progress, seeking good explanations through creativity and criticism (p. 459). Kind: open question; argument.

Deutsch p. 459: "a computer simulation of a person (which must be a person, because of universality) and a recording of that simulation (which cannot be a person)"

## 3. What it does not show

The material is one author's argued synthesis, not a study; it names researchers (Byrne, Watanabe, Hunt, Blackmore) without references in the text I read. Several central claims are flagged by the book itself as guesses: objective beauty as the flowers' signal (D4-6), the creativity program as partly memetic (D4-24), and the scenario of creativity's evolution, offered as a reconstruction (D4-24). Pages 302 to 303 are explicitly speculative (D4-1).

The book does not engage the baseline's distinctions. Its *evolution* covers both selection and creativity (D4-12, D4-18), so it cannot settle how the baseline's selected and constructed provenances apply to minds. Its *knowledge* includes genetic and memetic adaptations (D4-6, D4-16), so its claims cannot be read straight onto (EK). Its universality claims (D4-24, D4-31) are asserted of humans, not derived.

Empirical claims made without evidence in the text, for a later check against the research notes:

- Elegance is a reliable heuristic for fundamental truth; refuted beautiful hypotheses are usually replaced by more beautiful ones (p. 355).
- Sparrows prefer harmonious to discordant music (Watanabe, named only, p. 356).
- Most humans in most cultures reliably find unfamiliar flowers beautiful, but not roots or leaves (p. 361); humans have an inborn liking for symmetry (p. 362).
- Inexplicit ideas cannot be transmitted exactly; schisms typically follow founders' deaths (p. 370); most attempts to start a religion fail (p. 377).
- Holders commonly give false explanations of their own behaviour (pp. 375, 397) [Marr:C].
- Meme evolution is far faster than gene evolution (pp. 379 to 380).
- Every society before the present West was static or soon destroyed; primitive societies were static and unpleasant (pp. 386, 397); static societies raise children to disable creativity (p. 382).
- Creativity evolved rapidly, only once, while innovation stayed imperceptibly slow; Homo erectus made camp fires (pp. 399 to 401).
- Apes learn complex behaviour by behaviour parsing using statistical patterns; apes cannot imitate sounds; mirror neurons support imitation (pp. 405 to 408) [Marr:A].
- Deaf, blind and paralysed people acquire and create ideas to a more or less full extent (p. 416).
- The llama-barrier and other biogeographical explanations are false; the Soviet system lost because its ideology was false (pp. 426 to 428).
- Almost no one is creative in fields about which they are pessimistic (p. 446).

The book reports one dissent, Hunt's account of Easter Island (p. 418), and declines to adjudicate it. No replication or failed replication is reported.

## 4. Bearing on the baseline

| Finding | Baseline location | Relation | Kind of change it points to |
|---|---|---|---|
| D4-1 | Part I realism, line 89; Part XII, line 579 | No counterpart needed (multiverse convergence is outside the class) | None |
| D4-2 | Hard-to-vary, line 409; (B) and (D), lines 388, 394 | Baseline differs: hard-to-vary is defined over accounts of explanatory jobs under a declared variation family, not over any design for a function | The owner's intent decides |
| D4-3 | (E) remarks, line 347; line 439 | Baseline matches on elegance not being goodness; omits elegance as a search heuristic | None |
| D4-4 | (N), lines 561 to 573; line 73 | Baseline matches on non-derivation; differs in staying agnostic where the book claims objectivity and criticism by facts | The owner's intent decides |
| D4-5 | Derivation 9, line 755; line 279 | Baseline differs: it refuses to infer process from output | None |
| D4-6 | Provenance, line 240; (EK), line 549; line 559 | Baseline differs: *knowledge* is narrower, created explanatory knowledge needing construction | Define a term |
| D4-7 | Line 409; QRange, line 347 | Baseline differs: *reach* means more questions answered, not universality across minds | Define a term |
| D4-8 | Recoding and tractability, line 472; port values, line 129 | Baseline matches on notation and tractability; omits an explicit/inexplicit distinction | The owner's intent decides |
| D4-9 | (New), line 517; relay, line 510 | Baseline matches: conveying existing content is not new | None |
| D4-10 | Occurrences and contents, line 210; line 514 | Baseline omits shared ideas held as variants across holders | Add a new notion |
| D4-11 | Clause order, line 238; lineages, line 559; ProducedBy, line 544 | Baseline matches on authorless lineages; leaves open the provenance of a lineage with constructed variations and selective retention | Add a condition |
| D4-12 | Lines 250, 512; Attack D, line 673; grain, line 652 | Baseline differs: construction is not selection; whether provenance is grain-relative is unstated | The owner's intent decides |
| D4-13 | Reason use, line 490; Derivation 9, line 755 | Baseline matches | None |
| D4-14 | Lineages, line 559; recoding, line 472 | Baseline omits a carrier that alternates between forms | The owner's intent decides |
| D4-15 | Line 63; retention, line 240 | Baseline matches | None |
| D4-16 | Scrutinizability, line 613; (U1) to (U2), lines 628 to 637 | Baseline omits practices that disable criticism, though enabling conditions can carry them | The owner's intent decides |
| D4-17 | Retention, line 240; Derivation 3, lines 709 to 715; (K1), line 485 | Baseline omits retention by criticism, and what varied criteria do to underdetermination | Add a new notion |
| D4-18 | Ownership, line 530; boundary, line 591 | Baseline matches, with a declared boundary in place of *an individual mind* | None |
| D4-19 | Recursive scrutiny, line 95; receipts, line 502 | No counterpart needed (heuristics, not definitions) | None |
| D4-20 | Lines 49, 771 | No counterpart needed (the baseline claims no membership) | None |
| D4-21 | Relay and reconstruction, line 510 | Baseline matches closely | None |
| D4-22 | Induced provenance, line 244; formats, line 510 | Baseline matches: a fixed format filled is not construction | None |
| D4-23 | Induced provenance, line 244; line 510 | Baseline goes beyond the book: it admits a provenance computed from a carrier's history, which the book's rejection of induction does not name | Clarify wording |
| D4-24 | Line 97; (RC), line 618; line 637 | Baseline differs: it defines the class and does not certify membership | None |
| D4-25 | (P), line 541; (CA), line 595 | Baseline omits problems created by a repair; matches in applying retention to the enabling organization, not to contents | Add a new notion |
| D4-26 | Omissions, line 435; questions, line 190 | Baseline matches | None |
| D4-27 | Tasks, line 579; usability, line 605; (CT4), line 600 | Baseline matches on possibility against capability; differs in treating resource reach as a declared contract, not as relative to knowledge | Clarify wording |
| D4-28 | Episodes, line 532; (RC), line 618 | Baseline omits any grading of error-correcting capacity | The owner's intent decides |
| D4-29 | Time index, line 607; Derivation 3, line 715 | Baseline matches partly (reflexive targets); omits a horizon set by future knowledge | Add a condition |
| D4-30 | Derivation 5, lines 725 to 731; line 39 | Baseline matches on questions as contents; goes beyond the book in claiming a full characterization where the book expects new modes of explanation | The owner's intent decides |
| D4-31 | (U1) to (U3), lines 625 to 637; (CT3), (CT4), lines 597 to 603 | Baseline differs: usability ties universality to resources within reach | The owner's intent decides |
| D4-32 | Table of observed answers, line 339; Derivation 9, line 755 | Baseline goes beyond the book: it separates an organization from its output record, for explanation, not personhood | None |

Three places carry several findings. First, the provenance clauses (lines 238 to 250, 512) and Attack D (line 673) meet D4-11, D4-12, D4-17, D4-18 and D4-23: the book calls creativity variation and selection within a brain, while the baseline makes construction a provenance irreducible to selection.

Baseline line 238: "The clauses are read in order, and the first that applies is"

A lineage of designed variants retained by others' choices may thus read as *selected*. Second, lines 347 and 409 meet D4-2, D4-6, D4-7 and D4-17. Third, lines 541, 559 and 625 to 637 meet D4-16, D4-24, D4-25, D4-28 and D4-31.

On terms. *Knowledge*: the book applies it to genes, memes and flowers (pp. 360, 382); the baseline reserves the creative sense for (EK), and line 559 says (EK) holds for no one in a lineage. *Creativity*: the book's is an evolutionary process within a brain (p. 373); the baseline's lives in construction.

Baseline line 35: "Creativity lives in construction."

*Reach*: the book's is breadth of application across domains and minds (pp. 364, 388); the baseline's is added explanatory jobs and query range.

Baseline line 409: "More reach constrains variation; the containment need not be strict; counting jobs is not a warrant."

*Criticism*: the book's includes any selection of ideas in a mind (p. 373); the baseline's needs an account of the defect (K1). *Problem*: the book's can be ranked as better (p. 446); the baseline's question has provenance but no ranking except through (N) (line 731). *Universality*: the book's is a fact about humans; the baseline's is a class defined with usable enabling conditions (line 637). *Person* (p. 416) has no baseline counterpart. The book's *imitation*, copying behaviour (p. 417), is near the baseline's relay.

Baseline line 510: "Reconstruction by a learner is construction; relay is not."

## 5. Bearing on open ledger items

- B7 (type of the lineage history, line 559): D4-11, D4-14 and D4-17 describe lineage histories of enactments and choices in two physical forms, which bears on whether they have the type of H.
- B8 (when a population is fixed): D4-17's retention criteria vary unpredictably over time, which bears on fixing them before Derivation 3 is applied.
- B10 (ReasonUse and recoding): D4-8 and D4-31 treat efficient notation and faster thinking as differences in tractability, not content, as line 472 does.
- X11 (ProducesVia undefined): D4-11's co-authored joke is a case of crediting many contributions to one outcome.
- X12 (layered provenance): D4-11, D4-12 and D4-14 describe histories mixing designed variation, selective retention and two carrier forms.
- X13 (joint commitment): D4-10's culture as variants of an idea across holders is a near case, though not a group attitude.
- X15 (which rival each added job rules out): D4-2 and D4-6 apply hard-to-vary to signals against forgery, where the rivals (forgers) are named.
- X9 (informal requirements): D4-8's inexplicit knowledge is a candidate case.

No finding touches A1 to A17, C1 to C10, or B1's proposals CFS-S01 to CFS-S12 directly.

## 6. Questions only the owner can answer

1. Is a transport's provenance relative to grain, so that what is variation and selection at a fine grain within a brain (D4-12) can be construction at a coarser grain, or is there exactly one provenance whatever the grain?
2. When members design variants and others' choices retain them (D4-11, D4-17), should the lineage's provenance be selected, constructed, or a mixed kind, given that the clauses are read in order?
3. Is the baseline's use of *knowledge* deliberately confined to (EK), so that what the book calls knowledge in genes, memes and flowers (D4-6, D4-16) is selected representation and nothing more?
4. Should the normative relation (N) remain a declared input silent on objectivity, or be open to criticism by facts through explanations, as the book claims for aesthetics (D4-4)?
5. Should the semantics represent the new problems a repair creates, or compare problems as better or worse (D4-25, D4-30), or is that a deliberate limit under Part 0?
