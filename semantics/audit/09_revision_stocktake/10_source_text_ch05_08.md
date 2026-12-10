---
title: "Revision stock-take 10: Deutsch (2011), chapters 5 to 8, against the baseline"
created: 2026-12-10
status: draft
method: "LLM-assisted. One reader, not independently checked. Read the whole baseline, chapters 5 to 8 of the book (pages 107 to 195) and sections 2 and 4 to 7 of the decisions ledger, leaving unread the research notes, specs, audits, code and the rest of the book."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/claude_fable_semantics.md
  - semantics/spec/04_decision_brief.md
  - "David Deutsch (2011), The Beginning of Infinity: Explanations that Transform the World, chapters 5 to 8"
layer: semantics (audit; revision stock-take; see ADR-0005)
---

# Revision stock-take 10: Deutsch (2011), chapters 5 to 8, against the baseline

Nothing in this file edits the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read, and what was not

The baseline is the Claude Fable Semantics, `semantics/claude_fable_semantics.md`, read in full (785 lines). The book is David Deutsch, *The Beginning of Infinity* (2011). I read four chapters in full:

- chapter 5, The Reality of Abstractions (pages 107 to 124);
- chapter 6, The Jump to Universality (pages 125 to 147);
- chapter 7, Artificial Creativity (pages 148 to 163);
- chapter 8, A Window on Infinity (pages 164 to 195).

From the decisions ledger, `semantics/spec/04_decision_brief.md`, I read sections 2 and 4 to 7. Of section 3 (Group A) I read only the summary table's one-line entries.

I did not read the rest of the book, the research notes, the other specs, the audits, the code or the tests. My copy of the text had lost the pictograms (pages 125 to 126), the Roman-numeral glyphs (pages 128 to 130) and the figures (pages 167 to 176). Where an argument depends on them, I read it from the prose around them.

The book gives no Marr-level tags, and I assign none. Its statements about chatbots and artificial evolution describe programs up to about 2009.

## 2. What it shows

Each finding gives the book's claim, its pages, the kind of claim it is, and how strongly the book itself puts it. The ids D2-1 to D2-26 are used again in sections 4 and 5.

**D2-1.** On pages 107 and 122 to 123, whatever our best explanation refers to must be taken to exist. This covers numbers, right and wrong, and causation, which page 124 calls an abstraction. Page 118 adds that at the level of reversible low-level laws, cause and effect can be swapped. Kind: rule of method and argument, firmly asserted. What abstractions exist *as* is left open (page 123).

**D2-2.** A level of emergence is a set of phenomena that can be explained well in terms of each other, without analysis into constituents (pages 107 to 108; glossary, page 123). Reductionism and holism are both rejected (pages 109 to 110 and 124). Explanations of one phenomenon at different levels can coexist (page 118). Kind: definition and argument. That all levels jointly imply each other is only a guess (page 111).

**D2-3.** In Hofstadter's domino computer (pages 115 to 118), tracing the falls back to the on switch is true but answers a predictive question. The explanation sought is that 641 is prime.

Deutsch p. 116: "But it is not the explanation we were looking for because it is addressing a different question"

Kind: argument. The author grants that the physical explanation is also true, and is needed to show why primality matters to that arrangement (page 117).

**D2-4.** The primality explanation is defended by what it does that rival explanations do not.

Deutsch p. 118: "It explains more than any explanation purely in terms of those laws. And no known variant of it can do the same job."

Kind: a criterion of method, stated but not defined.

**D2-5.** Newton's theory was progress although no force of gravity exists (pages 111 to 113). Sweeping away a theory's entities is not sweeping away its whole explanation. Its true predictions were true because it expressed some truth, and it lives on as a limiting case. Kind: argument from the history of science, illustrated, not derived.

**D2-6.** Explanations, not predictions, are what get varied.

Deutsch p. 113: "it is the explanations in existing theories, not the predictions, that have to be creatively varied in order to conjecture the next theory."

Explanations in one field also affect how theories in other fields are judged (page 113). Kind: rule of method.

**D2-7.** In evolution, every generation must survive its tests. Criticism in the mind lets theories die in our place (page 114, citing Popper).

Deutsch p. 114: "the intermediate explanations leading a scientist from one good explanation to the next need not be viable at all."

The book says this is why explanation escapes parochialism and genes and rules of thumb do not. Kind: argument.

**D2-8.** Knowledge of abstractions comes from conjecture and criticism, not observation. Most rejected theories are rejected untested (pages 119 to 120).

Deutsch p. 120: "experience provides problems only by bringing already-existing ideas into conflict. It does not, of course, provide theories."

Page 191 defines problems as conflicts between ideas. Kind: definition and argument.

**D2-9.** Factual and moral explanations are connected, so facts can criticize moral explanations. Right and wrong are objective, and beauty is claimed objective too, in a later chapter (pages 120 to 123). Kind: argument, with steps marked as guesses (pages 121 and 123).

**D2-10.** Reach belongs to the knowledge, not to whatever carries it.

Deutsch p. 123: "The reach of ideas into the world of abstractions is a property of the knowledge that they contain, not of the brain in which they may happen to be instantiated."

A theory can have infinite reach without its originator knowing (page 123). Kind: definition.

**D2-11.** A writing rule that brings in words no one explicitly added has reach, and reach always has an explanation (page 126). An alphabet covers possible words not yet coined (pages 126 to 127).

Deutsch p. 126: "Since a rule works by exploiting regularities in the language, it implicitly encodes those regularities, and so contains more knowledge than the list."

Kind: argument with historical illustration.

**D2-12.** A system can become universal in a domain by accident.

Deutsch p. 127: "A small change in a system to meet a parochial purpose just happened to make the system universal as well."

Universality is relative to a domain and comes in a hierarchy (page 128). The examples run from alphabets and numerals to microprocessors (pages 126 to 140), and innovators rarely sought universality before the Enlightenment (pages 146 to 147). Kind: historical claims and a pattern drawn from them. Several are hedged: as some historians' belief (page 127), as the author's suspicion (page 127), or as a possibility (page 133).

**D2-13.** It was the numeral system that did the arithmetic, its users running its rules as a computer runs a program. The system survived by getting itself copied (pages 129 to 130).

Deutsch p. 130: "knowledge is information which, when it is physically embodied in a suitable environment, tends to cause itself to remain so."

Kind: definition and argument.

**D2-14.** No analogue computer is universal. Errors accumulate, and a wrong analogue value cannot be told from a right one; digital systems correct each step back to an allowed value (pages 140 to 142).

Deutsch p. 140: "Without error-correction all information processing, and hence all knowledge-creation, is necessarily bounded."

So every jump to universality occurs in a digital system (pages 142 and 147). Kind: argument, with empirical claims about speech and hearing.

**D2-15.** The genetic code stopped evolving while organisms continued, and its reach went unused for over a billion years. The cause is unknown, and the author guesses at a lesser universality (pages 142 to 145). People are universal explainers and therefore universal constructors (page 146). Kind: claims about the history of life (the origin-of-life sketch is offered as only one possibility, page 143) and a thesis about people.

**D2-16.** A universal computer can simulate a brain, so artificial intelligence is possible in principle. Lovelace's objection misses the universality of physics (pages 137 to 138 and 148). What is missing is the program, not resources (pages 152 to 153). Kind: argument from universality.

**D2-17.** The Turing test is behaviourist (pages 155 and 157 to 158).

Deutsch p. 155: "judging whether something is a genuine AI will always depend on explanations of how it works."

The question is who created the knowledge in the utterances. One joke can be evidence for thinking or against it, depending on the best explanation of how the program works, and such an explanation could settle the matter before any output exists (page 156). Kind: rule of method.

**D2-18.** To test whether a person understands, rephrase the question or ask a related one, and check whether the replies change accordingly (page 155). Kind: rule of method.

**D2-19.** A chatbot's built-in trick is like a muscle strengthening within a lifetime: the knowledge of each response, and of when to give it, was already present (page 158).

Deutsch p. 158: "but in fact all the knowledge was created earlier and elsewhere."

Accumulating tricks is compared to Lamarckism. Kind: argument by analogy.

**D2-20.** Variation and selection in a program need not create knowledge.

Deutsch p. 160: "But is it evolution in the more important sense of the creation of knowledge by variation and selection?"

The programmer's creativity, built into a subroutine language with reach, is the more obvious explanation (pages 160 to 161). The proposed test removes the designer: random programs, mutated only by natural processor errors (pages 161 to 162).

Deutsch p. 162: "the language (of subroutines) would have to evolve along with the adaptations that it was expressing."

Kind: argument, an experiment proposed but not run, and a doubt the author states as his own. He grants that the plateau after success is no conclusive criticism (page 161).

**D2-21.** Thinking must be universal; special-purpose thinking does not count.

Deutsch p. 157: "My guess is that every AI is a person: a general-purpose explainer."

Imitation comes in degrees, so better imitation is no path to artificial intelligence (page 157). Whatever can already be programmed has nothing to do with intelligence in Turing's sense (page 154). Kind: a conjecture, labelled a guess.

**D2-22.** Infinite regress is a bad explanation.

Deutsch p. 174: "what it leaves unexplained is effectively the same as what it purports to explain in the first place."

The lost puppy (pages 174 to 175) and the glossary (page 194) illustrate it. Kind: argument and definition.

**D2-23.** Over infinite sets, proportions and probabilities change under relabelling. They need a measure supplied by physical structure (pages 175 to 180 and 194).

Deutsch p. 178: "Scientific explanations cannot possibly depend on how we choose to label the entities referred to in the theory."

Kind: argument.

**D2-24.** Physics, not mathematics, decides what is finite, computable, provable and simple (pages 182 to 187). Proof is a computation that establishes a truth given a theory of how the computer works (pages 188 and 194).

Deutsch p. 188: "Proof theory is a science: specifically, it is computer science."

Mathematical truth itself stays independent of physics (page 188). Kind: definition and argument.

**D2-25.** Proof mainly rules out false explanations (page 189).

Deutsch p. 191: "One does not understand a mathematical proposition merely by proving it true."

Proving a question undecidable solves the mathematician's problem without answering the question. A failed attempt yields a theorem about why that approach fails (page 192). Kind: argument and rule of method.

**D2-26.** The book's conjecture about solubility:

Deutsch p. 192: "if the question is interesting, then the problem is soluble."

Its corollaries: insoluble problems are uninteresting, and in the long run the line between interesting and boring is objective. Future ideas cannot be prophesied (pages 192 to 193).

Deutsch p. 193: "Gaining or losing interest in particular problems or sub-problems is part of the creative process and itself constitutes problem-solving."

Kind: an explicit conjecture.

## 3. What it does not show

These chapters argue and illustrate; they do not test. Several central claims are guesses or conjectures by the book's own account: D2-2, D2-9, D2-15, D2-21 and D2-26. The book does not test the baseline and gives no formal criterion of explanation. D2-4 is stated, not defined. The verdicts on chatbots and artificial evolution (D2-17 and D2-19 to D2-21) concern programs up to about 2009, and the experiment in D2-20 is proposed, not reported.

The following empirical claims are made without evidence in the text. They need setting against the repository's research notes:

- most rejected theories are rejected untested, and experience supplies problems, not theories (pages 119 to 120);
- holders of immoral doctrines almost always hold factual falsehoods too (page 121);
- the alphabet was invented once (page 127, reported as some historians' view); the dates of positional and Babylonian numerals (page 131); Archimedes' motives (page 133, speculative);
- humans tell apart only about seven loudness levels, and analogue speech would be unintelligible (page 142);
- the history of the genetic code (pages 143 to 145), and Adleman's DNA computer as arguably the fastest of its day (page 145);
- Eliza fooled users who kept confiding in it after being told (page 149);
- template outputs lose their resemblance to human thought exponentially (page 150);
- chatbots were no better than Eliza, and the progress toward thinking machines in 58 years was nil (pages 150 to 152);
- mirror self-recognition, tool use and signalling would follow from a simple pattern-recognition program (page 154; no program or source given);
- evolutionary programs stop improving once their aim is reached (page 161);
- most mathematical questions are undecidable though few are known to be, and nearly all researchers believe P is not equal to NP (pages 186 and 191).

The book also qualifies itself, and the honesty clause asks that this be reported. The physical explanation of the dominoes is also true (page 117). Biological evolution also reaches plateaus (page 161). The point that other physics would make other truths provable rests on a thought experiment (page 186).

Two of the book's modelling assumptions are reported here but not adopted: that a universal computer can simulate any physical object to any accuracy (page 142), and that probability in a multiverse rests on a physical measure (pages 179 to 180).

## 4. Bearing on the baseline

| Finding | Baseline location | Relation | Kind of change it points to |
|---|---|---|---|
| D2-1 | lines 53, 79, 160 to 166 | differs: causes are signature patterns relative to a contract; it takes no position on which abstractions exist | the owner's intent decides |
| D2-2 | lines 347, 652 | differs: grain is a declared index, not a feature of the world | clarify wording |
| D2-3 | lines 71, 190, 347 | matches | none |
| D2-4 | lines 47, 347, 409 | differs: it defines containment and breadth but declines to rank | the owner's intent decides |
| D2-5 | lines 91, 299, 362, 474; Derivation 11 | omits: there is no relation by which a predecessor lives on in a successor | add a new notion |
| D2-6 | lines 45, 293, 510 | matches on varying organizations; omits links between fields | the owner's intent decides |
| D2-7 | lines 240, 250, 293 | differs: it separates selection from construction by a represented target, not by viability | clarify wording |
| D2-8 | lines 93, 488, 510, 532, 544 | omits a defined notion of problem | define a term |
| D2-9 | lines 47, 561 to 573 | differs, by deliberate limit: worth is a declared input | none |
| D2-10 | lines 210, 347, 409 | matches on content against carrier; uses the word reach in other senses | define a term |
| D2-11 | lines 339, 713 | differs: a complete table can be an account on its contract | the owner's intent decides |
| D2-12 | lines 625 to 637, 656 | omits domain-relative universality and any threshold | the owner's intent decides |
| D2-13 | lines 530, 559, 591 | differs: attribution is made within a declared boundary; there is no knowledge predicate | clarify wording |
| D2-14 | lines 281, 370, 466, 583 to 589, 617 | omits error correction as a condition on unbounded processes | add a condition |
| D2-15 | lines 49, 634 | differs: it defines classes and asserts no membership | none |
| D2-16 | lines 97, 605, 637 | goes beyond the book: usability and ownership are needed as well as possibility | none |
| D2-17 | lines 279, 530, 593, 755 | matches on outputs; differs on whether a design explanation settles origin before any history | the owner's intent decides |
| D2-18 | lines 490, 510 | matches | none |
| D2-19 | lines 244, 472, 510 | matches | none |
| D2-20 | lines 35, 99, 240, 607 | matches on population restriction; differs on whether selection creates knowledge | the owner's intent decides |
| D2-21 | lines 508, 532, 656 | differs: creative and knowledge-creating episodes need no universality | the owner's intent decides |
| D2-22 | lines 325, 654 | matches on circularity; does not name regress | clarify wording |
| D2-23 | lines 47, 359, 425, 751 | matches on invariance and the need for a measure; differs on its source (declared, not physical) | none |
| D2-24 | lines 71, 275, 439, 472, 502, 579 to 605 | matches on resource-relative tractability; differs: a proof is a content on a formal contract, not a physical process | clarify wording |
| D2-25 | lines 190, 202, 347, 429, 439 | matches on obstruction answers and replacement questions; differs in letting a proof be an account | clarify wording |
| D2-26 | lines 95, 561, 623, 731 | differs: interest and worth are declared inputs, and there is no solubility claim | none |

Three rows need more than the table gives.

**D2-7.** The baseline places the difference between selection and construction here:

Baseline line 293: "What distinguishes it is not that it adds structure, which selection can also do, but that its target is represented and open to criticism."

The book places it in freedom from viability. The two do not conflict, but the baseline's hill-climber (line 240) keeps only improving variants, which is the viability constraint the book attributes to evolution.

**D2-19 and D2-20.** The baseline already holds the book's point about knowledge that comes from outside:

Baseline line 472: "A section of a carrier filled from another source keeps that other source's history, whatever it happens to match."

Line 530, on processes inside the system, reads:

Baseline line 530: "a process that runs inside the boundary is the system's own today whoever wrote it"

Read beside the book's chatbot, the two lines can seem to conflict. The baseline's (New) and Build conditions (lines 510 to 517) probably resolve the conflict, but the text does not say so.

**D2-4 and D2-21.** On these, the baseline deliberately stops short of the book:

Baseline line 409: "More reach constrains variation; the containment need not be strict; counting jobs is not a warrant."

Baseline line 656: "A single originative act does not place its author in the universal class."

**Where the findings meet.** Four places in the baseline gather several findings:

- Part V near line 347 (coarse grain, proofs, depth, breadth): D2-2, D2-3, D2-4 and D2-25.
- Part IV's provenance clauses and the two responses to violation (lines 240 to 250 and 293): D2-7, D2-13, D2-19 and D2-20.
- Part XIII with Part XII's usability (lines 605 and 615 to 637): D2-12, D2-14, D2-15, D2-16 and D2-21.
- Part XI's normative relation with Part 0 (lines 47 and 561 to 573): D2-9 and D2-26.

**Terms used in a different sense.** The book and the baseline use these words differently.

- *Problem.* The book defines a problem as a conflict between ideas (pages 120 and 191). The baseline has no such term; its nearest notions are questions (line 177), obligations (line 544), violations and surprise (lines 288 to 289), and a recognized difficulty (line 532).
- *Explanation.* The book judges an explanation good or bad, by its reach and by how hard it is to vary (pages 110 and 118). The baseline puts Account, five conditions (line 332), in its place, and ranks no account above another (line 347).
- *Reach.* In the book, reach is how far an idea extends beyond the cases it was made for. The baseline uses the word for a set of jobs (line 409), for what a history fixes (line 713) and for what a contract reaches (line 315). Its nearest counterpart to the book's sense is QRange (line 347).
- *Knowledge.* In the book, knowledge is information that tends to keep itself embodied, and genes have it (pages 111 and 130). The baseline has no knowledge predicate (line 53) and defines only created explanatory knowledge, (EK) (line 554).
- *Person.* In the book a person is a universal explainer (pages 146 and 157). The baseline does not use the term.
- *Creativity.* The book means conjecture and criticism in thought. The baseline puts creativity in the constructed provenance and Origin, (G) (lines 35 and 525).
- *Criticism.* In the book, criticism is mostly not experimental testing (page 120). In the baseline, a criticism bears on its target only through an account of the defect it alleges, (K1) (line 485).
- *Universality.* The book's universality is relative to a domain and ranked in a hierarchy (page 128). The baseline has one pair of universal classes, limited to usable enabling conditions (lines 625 to 637).
- *Level of emergence.* In the book this is a feature of the world. Its counterpart in the baseline, the grain ℓ, is a declared index (line 652).
- *Error.* The book's error is something to be corrected. The baseline splits error into designed error, malfunction and limit (line 273).
- *Proof.* In the book a proof is a physical computation (page 194). In the baseline it is an organization assessed on a formal contract (lines 71 and 439).

## 5. Bearing on open ledger items

The ledger, `semantics/spec/04_decision_brief.md`, approves nothing. The links below are the ledger items these findings touch.

| Ledger items | What they cover | Findings that touch them |
|---|---|---|
| X15 | rivals ruled out by each added job | D2-4 |
| X7, X12 | who wrote an account's evaluator; layered provenance | D2-17, D2-19, D2-20 (whose knowledge a result carries) |
| C6 | directedness of induced transports | D2-19 (the builder carries the knowledge) |
| B8 | fixing the population before Derivation 3 is applied | D2-20 (a designer's language fixes the population) |
| B7 | the lineage history | D2-13 |
| B5, X8 | the relabelling gate; admitted translation maps | D2-23; B5's driver-side option also resembles the rephrasing test of D2-18 |
| B10 | ReasonUse relative to resources | D2-18, D2-24 |
| B3 | a declared measure | D2-23 (weak) |
| A14, A17, B12 | functions allowed in relations, timeouts, limits | D2-24 (weak: what is true is kept apart from what a process can establish) |
| A6 | restating the answer | D2-22 (weak) |
| A9, X4 | question kinds; question-finding | D2-25, D2-26 |
| X2, X3 | Derivation 11's conditions; the (T2) clauses | D2-5, D2-14 |
| X16 | justification for Θ | D2-24 |

No other ledger item is touched.

## 6. Questions only the owner can answer

1. Should the baseline have a notion of knowledge made by selection, which the book counts in genes and rules of thumb? Or is the absence of a knowledge predicate (line 53) meant to rule it out? The answer decides whether D2-13 and D2-20 call for a new notion.
2. May a system that is not universal belong to the creative-episode and knowledge-creation classes, as line 656 now allows? Or does the owner share the view in D2-21 that thinking requires universality?
3. Should *problem*, meaning a conflict between ideas, be a defined notion? And should interest and worth stay declared inputs (lines 47 and 561), against D2-26's claim that interestingness is objective?
4. Is error correction (D2-14) meant to be a condition on (RC) and (U1) to (U3)? Or does (CT2) already carry it?
5. Should a derivation receipt or a proof-account carry the reliability of the physical process that produced it (D2-24)? Or does Part VII's formal contract abstract from that on purpose?
