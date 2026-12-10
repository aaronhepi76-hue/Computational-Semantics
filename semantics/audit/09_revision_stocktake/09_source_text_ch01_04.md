---
title: "Revision stock-take 09: Deutsch (2011), chapters 1 to 4, against the baseline"
created: 2026-12-10
status: draft
method: "LLM-assisted. One reader, not independently checked. Chapters 1 to 4 (pages 1 to 106) of the book were read in full, with the baseline in full and the decision brief's summary table, group B, group C and section 7; chapters 5 to 18, group A's detail, the specs, the research notes and the other audits were left unread."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/claude_fable_semantics.md
  - semantics/spec/04_decision_brief.md
  - "Deutsch, David (2011). The Beginning of Infinity: Explanations that Transform the World. Chapters 1 to 4."
layer: semantics (audit; revision stock-take; see ADR-0005)
---

# Revision stock-take 09: Deutsch (2011), chapters 1 to 4, against the baseline

Nothing in this file edits the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read, and what was not

Terms used here. The baseline is `semantics/claude_fable_semantics.md`, the Claude Fable Semantics (CFS); line N means a line of it. The ledger is `semantics/spec/04_decision_brief.md`, whose ids (A1 to A17, B1 to B12, C1 to C10, X1 to X20) name decisions waiting for the owner. The book is David Deutsch, The Beginning of Infinity (2011), cited by page. A finding id has the form D1-n. Display tags such as (E), (R), (G), (EK) and (K2) are the baseline's own labels: (E) is its definition of an account, (R) of representation, (G) of origin, (EK) of created explanatory knowledge, (K2) of standing. A contract is the baseline's set of admitted changes a claim ranges over; a transport is its structure-preserving map between organizations.

I read the baseline in full, and the book's chapters 1 to 4 (pp. 1 to 106) in full, with their terminology lists and summaries. Of the ledger I read the summary table, group B, group C and section 7; not group A's detail. I did not read chapters 5 to 18, although chapters 1 to 4 defer points to them (emergence to chapter 5, universality to chapter 6, memes to chapter 15), nor any research note, other spec, audit or harness file. The book's claims are reported as the book's, not judged. The book assigns no Marr levels; where a claim concerns cognition, the tag is my assignment.

## 2. What it shows

Chapter 1, The Reach of Explanations

**D1-1.** Theories are not derived from experience; they are conjectures made from existing ideas, and experience serves to choose among theories already guessed (pp. 3 to 8, 32). Kind: argument. Strength: argued against empiricism; the book attributes the view to Popper (p. 4).

Deutsch p. 4: "They are guesses – bold conjectures."

**D1-2.** Induction is not a process that exists; the belief that an experience has been repeated is itself a theory, and the principle that the future resembles the past says nothing, since any law, true or false, asserts such a resemblance (pp. 5 to 7, 31). Kind: argument and definition (the terminology list defines induction as a non-existent process, p. 31).

Deutsch p. 7: "Thus the very idea that an experience has been repeated is not itself a sensory experience, but a theory."

**D1-3.** All observation is theory-laden: the senses say nothing, only interpretations do, and no amount of observing corrects a misconception until a better idea is thought of (pp. 8, 10, 18). A problem can arise purely theoretically, since expectations are theories too (p. 17). Kind: argument, with an empirical claim about perception (p. 10) [Marr:C].

**D1-4.** Fallibilism: there are no authoritative sources of knowledge and no reliable means of justifying ideas as true or probable; justificationism turns the search for truth into a search for certainty or endorsement (pp. 8 to 9, 31). Fallibilists expect their best explanations to mix truth and error and so try to improve them. Kind: definition and argument.

Deutsch p. 9: "Fallibilists expect even their best and most fundamental explanations to contain misconceptions in addition to truth"

**D1-5.** Prediction is not the purpose of science; there is no purely predictive theory. A rule of thumb is a predictive theory whose explanatory content is all background knowledge, and there is always an explanation of why it works and why it fails outside its narrow range (pp. 14 to 16, 30 to 31). Kind: definitions and argument.

Deutsch p. 15: "Solving it requires an explanation: a statement of the reality that accounts for the appearance."

**D1-6.** A problem is a situation in which conflicting ideas are experienced, for instance a criterion that the best existing explanation fails to meet; solving a problem means creating an explanation without the conflict (pp. 16 to 17, 31). Kind: definition.

Deutsch p. 17: "I shall call a situation in which we experience conflicting ideas a problem."

**D1-7.** A good explanation is hard to vary: all its details play a functional role. Easily variable explanations, such as the Persephone and Freyr myths, are bad whether testable or not, testing does not correct them, and most false theories are rejected without experiment (pp. 19 to 26, 31). Kind: definition, argument and rule of method.

Deutsch p. 22: "If an explanation could easily explain anything in the given field, then it actually explains nothing."

Deutsch p. 24: "That is a good explanation – hard to vary, because all its details play a functional role."

**D1-8.** Testing is relative to rivals and background theory: an experiment needs two viable theories with conflicting predictions and relies on prior explanations (pp. 16, 18); what an observation refutes depends on the explanations available (pp. 95 to 96). Kind: rule of method and argument.

**D1-9.** A criterion for reality: a thing is to be taken as real if and only if it figures in our best explanation of something (pp. 23, 40). Kind: rule of method.

Deutsch p. 23: "we should conclude that a particular thing is real if and only if it figures in our best explanation of something."

**D1-10.** A good explanation is autonomous: its author cannot confine its predictions to a region of choice. Modifying the axis-tilt theory so that it claims seasons only for the known world, and says the same of elsewhere, keeps every known prediction but denies what the theory says about reality everywhere, turning it into a rule of thumb (pp. 27 to 28). Kind: argument.

Deutsch p. 28: "Yet because it is a good explanation – hard to vary – it is not yours to modify."

**D1-11.** Reach is the ability of some explanations to solve problems beyond those they were created to solve. It is fixed by content, more rigidly the harder the explanation is to vary, and found out only afterwards; rules of thumb and genetic knowledge have reach too (pp. 28 to 29, 33). Kind: definition and argument.

Deutsch p. 28: "It is the ability of some of them to solve problems beyond those that they were created to solve."

Deutsch p. 28: "It is not part of the creative process at all."

**D1-12.** Sustained growth of knowledge needs a tradition of criticism, very rare before the Enlightenment (pp. 12 to 13, 23). Being rational is seeking good explanations and actively pursuing error-correction by criticizing existing and new ideas (p. 31). Kind: historical claim, given without evidence in the text, and definition.

Chapter 2, Closer to Reality

**D1-13.** An experimental error is a mistake about a cause; to observe a thing is to attribute one's evidence accurately to it; truth is correspondence (pp. 37, 39). Kind: definitions.

Deutsch p. 39: "Scientific truth consists of such correspondence between theories and physical reality."

**D1-14.** Each added layer of instruments needs more theory; one misunderstood link in the chain can make the result arbitrarily misleading, while each layer, through its theory, also corrects errors (pp. 37 to 40). Kind: argument with illustrations.

**D1-15.** The same functionality can be achieved by different routes: computers play chess by exhaustive search and humans by creative thought, so a machine's mindless performance of a task does not make it mindless when people do it (pp. 36, 41). Kind: empirical claim about machines and humans, given as an aside without evidence [Marr:A].

Chapter 3, The Spark

**D1-16.** A person is defined as an entity that can create explanatory knowledge (pp. 56, 75). Kind: definition.

Deutsch p. 56: "people, whom I shall henceforward define as entities that can create explanatory knowledge."

**D1-17.** People are universal constructors, a consequence of the ability to create explanations, so every person has the same reach; a claim that some intelligence is qualitatively beyond human understanding is an appeal to the supernatural (pp. 58 to 60). Kind: argument, with the computational part deferred to chapter 6 (p. 60).

Deutsch p. 59: "But, since it is a consequence of the ability to create explanations, we do necessarily share it with any other people that might exist in the universe."

**D1-18.** Every physical transformation is either forbidden by the laws of nature or achievable given the right knowledge (pp. 55 to 56). A constructor causes transformations without net change to itself; a universal constructor can cause any physically possible transformation given the right information (p. 76). Kind: argument and definitions.

**D1-19.** Humans differ from other species in the kind of knowledge they can use (explanatory, not rule of thumb) and in how they create it; ape cultural knowledge, such as new nut-cracking methods, is of essentially the same type as genetic knowledge (pp. 58 to 59). Kind: argument with an empirical claim about animals, no evidence given [Marr:C].

Deutsch p. 58: "and in how they create it (conjecture and criticism of ideas, rather than the variation and selection of genes)."

**D1-20.** Scientific knowledge is a working model in one physical system of another, not a superficial image; the increasing faithfulness of the resemblance constitutes the creation of knowledge (p. 72). Kind: definition by example.

Deutsch p. 72: "an explanatory theory that embodies the same mathematical relationships and causal structure."

**D1-21.** Only explanatory knowledge can build an instrument adapted to detect something never yet detected, as SETI's is (pp. 73 to 74). Kind: argument.

Deutsch p. 73: "Non-explanatory systems cannot cross the conceptual gap that an explanatory conjecture crosses, to engage with unexperienced evidence or non-existent phenomena."

**D1-22.** Problems are inevitable and soluble: there is no ultimate explanation, deeper explanations create more problems, and an unproblematic state is one without creative thought (pp. 62 to 65). Kind: argument, and a prediction about future problems.

Deutsch p. 64: "Nothing can be explained only in terms of itself."

Chapter 4, Creation

**D1-23.** Knowledge is information which, once physically embodied in a suitable environment, tends to cause itself to remain so; it is very unlikely to arise except through the error-correcting processes of evolution or thought (pp. 78, 95). Kind: definition.

Deutsch p. 95: "forms of information which, once they are embodied in a suitable physical system, tend to remain so while most variants of them do not."

**D1-24.** Human and biological knowledge are both created by evolution in a broad sense, variation alternating with selection. They differ in that biological knowledge is non-explanatory with limited reach, and mutations are random while conjectures can be intentional (pp. 78 to 79, 105). Kind: argument.

Deutsch p. 78: "In the case of human knowledge, the variation is by conjecture, and the selection is by criticism and experiment."

**D1-25.** Adaptations, like explanations, are hard to vary while still serving their function; being useful for a purpose is not a sign of design, so the knowledge used to tell time by the sun is in us and our sundials, not in the sun (pp. 78, 84 to 86, 106). Kind: definition and argument (via Paley).

Deutsch p. 78: "good adaptations, like good explanations, are distinguished by being hard to vary while still fulfilling their functions."

**D1-26.** Evolution optimizes neither species nor individual function but a gene's ability to spread against rivals; an optimal nesting date can be displaced, and the peacock's tail is believed harmful (pp. 89 to 92). Kind: thought experiment and empirical claim (the peacock case hedged by the book itself).

**D1-27.** Lamarckism has the logic of inductivism, both supposing new knowledge already present in experience; changes within a lifetime happen only where an adaptation for making them already exists, so they cannot explain how that adaptation's knowledge was created (pp. 87 to 89, 106). Kind: argument with an empirical claim about organisms.

Deutsch p. 89: "But the truth is always that knowledge must be first conjectured and then tested."

**D1-28.** A replicator is anything that contributes causally to its own copying; memes are ideas that are replicators, and in most the real replicator is abstract, one idea across physical forms. Explanatory theories vary mainly through creativity: hearers conjecture meanings and amend what they receive, and hardness to vary lets them detect transmission errors (pp. 93 to 95). Kind: definitions and empirical claims about people [Marr:C].

Deutsch p. 94: "they make creative amendments, spurred by their own criticism."

**D1-29.** Any explanation of a knowledge-laden thing must say how its knowledge was created; creationism, spontaneous generation, Lamarckism and purely anthropic accounts fail this, and an anthropic account's single act of selection, unlike evolution, cannot create purposeful structure (pp. 79 to 87, 103 to 104). Kind: argument and rule of method.

**D1-30.** Creation is unpredictable: no predictive process could reveal a discovery's content before it is made, or it would be that discovery. Creative thought and biological evolution are the only processes of unpredictable creation (pp. 104 to 105). Kind: argument, with an explanation deferred to chapter 5.

Deutsch p. 104: "Before a discovery is made, no predictive process could reveal the content or the consequences of that discovery."

## 3. What it does not show

The chapters argue; they do not demonstrate. Hard to vary (D1-7, D1-25) and reach (D1-11) are informal: nothing says who counts an explanation's variants, how close a variant must be, against which rivals it still accounts equally well, or how reach is compared. Neither can serve as a criterion the baseline fails; each is a notion the baseline may or may not want. The chapters give no account of finding a question; problems arise from conflicts among ideas (D1-6). Universality (D1-17) is argued by calling the alternative supernatural, with its computational half deferred to chapter 6; unpredictability (D1-30) is deferred to chapter 5.

The book flags some points itself: the neo-Darwinian principle is commonly criticized as too obvious or false (p. 93); its replicator differs from Dawkins's (p. 93); the peacock case is hedged (p. 91); extinction figures are very approximate (p. 49); views on Edison (p. 36) and myth adoption (p. 21) are given as guesses. The thesis that only the Enlightenment sustained knowledge growth (D1-12) rests on the book's reading of history and on chapters 9 and 15, unread here.

Empirical claims made without evidence in the text, for a later check against the research notes:

1. Humans are born with inborn expectations, ideas and an ability to improve on them (pp. 4, 19) [Marr:C].
2. The brain attaches interpretations, such as location, to nerve signals, placing them in the world (p. 10) [Marr:C].
3. People with anatomically modern brains discovered almost nothing for thousands of generations (p. 11); only one community ever sustained knowledge growth (p. 23).
4. Scientists test only the few theories they judge good explanations, and most false theories are rejected without experiment (p. 25) [Marr:C].
5. A young child may be unmystified by a trick that mystifies an adult (p. 17) [Marr:C].
6. Computers play chess by exhaustive search, and humans reach similar play by a different, creative route (p. 36) [Marr:A].
7. Pre-scientific human knowledge consisted of rules of thumb, only a little less parochial than biological knowledge (p. 55).
8. Other species have all the knowledge they need genetically encoded, and no non-human organism can create or use explanatory knowledge; ape cultural knowledge is of the same type as genetic knowledge (pp. 50, 59) [Marr:C].
9. Hearers typically understand an idea as what makes most sense to them or what they expect or fear, and often amend received explanations (p. 94) [Marr:C].
10. Random transmission errors in a good explanation are easier for the receiver to detect and correct than errors in a rule of thumb (p. 94) [Marr:C].
11. Within-lifetime changes in organisms happen only through existing adaptations (p. 88).
12. Our species narrowly escaped extinction at least once, on genetic evidence (p. 49); about one chance in a thousand per century of a large impact (p. 62).

## 4. Bearing on the baseline

| Finding | Baseline location | Relation | Kind of change it points to |
|---|---|---|---|
| D1-1 | Line 93; line 35; Part X Build, line 510 | the baseline matches | none |
| D1-2 | Line 35, line 244 (induced provenance); line 285 (by induction) | the baseline differs (uses induced and by induction for history-computed transports, a word the book reserves for a non-existent process) | clarify wording |
| D1-3 | Part IV, surprise, lines 285 to 291; receipts, line 502 | the baseline differs (surprise defined only for selected or induced transports; the book's violated expectations include theories) | the owner's intent decides |
| D1-4 | Part I, lines 89, 91, 93; (K2), line 495; receipts, line 502; line 47 | the baseline differs (licenses and receipts look like justification though line 498 denies they bear on truth) | define a term |
| D1-5 | Line 45; Part V, line 339; Derivation 9; line 347 | the baseline differs (a rule of thumb faithful on a narrow contract can satisfy (E); no notion of background knowledge) | the owner's intent decides |
| D1-6 | Lines 69, 508, 510, 532; question tuple, line 177 | the baseline omits (problem used, never defined; a question is not a conflict of ideas) | define a term |
| D1-7 | Hard-to-vary, line 409; Part VI (B), (D); line 347; line 47 | the baseline differs (hard to vary is a containment fact, not a condition of (E) or of goodness) | the owner's intent decides |
| D1-8 | (K3), line 500; receipts, line 502 | the baseline matches | none |
| D1-9 | Lines 47, 53 | the baseline omits (deliberately: no ranking, no best explanation) | none |
| D1-10 | Part III scope, lines 198, 200; non-vacuity, line 327 | the baseline differs (any stated scope is admitted; no rule judges a restriction) | the owner's intent decides |
| D1-11 | Line 409; QRange, line 347; Derivation 3 corollary, lines 713, 715 | the baseline differs (reach used for job count, and reaches for history extent, not origin-relative) | define a term |
| D1-12 | Ownership, line 530; lineages, line 559 | the baseline omits (no tradition of criticism; criticism is individual or a declared boundary) | the owner's intent decides |
| D1-13 | Accuracy and tracking, lines 256, 273; line 35 | the baseline goes beyond the book (representation needs directed provenance as well as correspondence) | none |
| D1-14 | Derivation 11; (FC), line 371; line 373 | the baseline matches | none |
| D1-15 | Line 45; Derivation 9, line 755 | the baseline matches | none |
| D1-16 | Part XIII; membership, line 656 | the baseline omits (no person; capacity classes instead) | the owner's intent decides |
| D1-17 | (U1) to (U3), lines 625 to 637; line 656 | the baseline differs (keeps universality apart from knowledge creation; the book derives one from the other) | the owner's intent decides |
| D1-18 | Part XII tasks, line 579; (CT1), (CT4); barriers, line 623 | the baseline differs (states (CT4) as containment, not the book's converse) | none |
| D1-19 | Two provenances, lines 99, 250; lineages, line 559 | the baseline matches | none |
| D1-20 | Transports and (F1), (F2), Part V; line 45 | the baseline goes beyond the book (adds directed history, contract and question) | none |
| D1-21 | Derivation 3 and its consequence, line 715; line 510 | the baseline matches | none |
| D1-22 | Non-circular dependence, line 325; line 532; (U2) | the baseline matches | none |
| D1-23 | Line 53; (EK), lines 546 to 557; (CT1), (CT2) | the baseline differs (knowledge by episode and account, not by self-maintenance) | add a new notion |
| D1-24 | Provenance clause order, lines 238 to 244; line 512 | the baseline differs (criticism is not called selection; the Selected clause is read first) | clarify wording |
| D1-25 | Line 409; selected provenance, line 240 | the baseline omits (no hard-to-vary test for selected transports) | the owner's intent decides |
| D1-26 | Line 63; line 240; designed error, line 273 | the baseline matches | none |
| D1-27 | Induced provenance, line 244 | the baseline matches | none |
| D1-28 | Occurrences and contents, line 210; Derivation 8; Build, line 510 | the baseline differs (allows relay; has no replicator notion) | add a new notion |
| D1-29 | Accidental provenance, line 248; line 279; selected provenance, line 240 | the baseline differs (no requirement that selection be cumulative) | add a condition |
| D1-30 | (New), line 517; line 35 | the baseline differs (newness is repertoire-relative, not unpredictability; selection is not creation) | the owner's intent decides |

Several findings meet at line 409, where hard to vary and the baseline's only use of reach sit together (D1-7, D1-11, D1-25): the baseline has more jobs shrinking the preserved variants, while the book runs the dependence the other way, the harder to vary the more rigidly reach is fixed. A second meeting point is the provenance block, lines 238 to 250, with line 285: D1-2, D1-24, D1-27 and D1-29 all bear on how Selected, Induced and Constructed are worded and in what order they are read. A third is the scope rule (line 198) with (E)'s acceptance of coarse accounts (line 347), where the book's line between explanation and rule of thumb has no counterpart (D1-5, D1-10). A fourth is Part XIII with line 656, where the book binds explanation-creating capacity to universality and the baseline separates them (D1-16, D1-17).

Baseline line 409: "More reach constrains variation; the containment need not be strict; counting jobs is not a warrant."

Baseline line 637: "Recursion does not entail universality; a historical extension does not certify it; a finite performance record does not establish it."

Terms used in different senses (question 4). Explanation: for the book a statement about what is there and how and why (p. 30); for the baseline a question-relevant organization of dependencies held to a target by a transport (line 33). Problem: replaced by the question tuple of line 177, while the word itself is used undefined (lines 69, 508, 510). Reach: see D1-11. Knowledge: defined by the book through self-perpetuation (D1-23); the baseline refuses a knowledge predicate (line 53) and defines only (EK). Person: absent; the baseline has systems and membership classes. Creativity: for the book the capacity to create explanations (p. 30), with evolution also called creation (p. 105); for the baseline it lives in construction only and includes question-finding (lines 35, 37).

Baseline line 35: "Creativity lives in construction."

Criticism: for the book error-correction, counted as selection in a broad sense (pp. 31, 78); for the baseline an object with target, defect, grounds and connection whose bearing is an account (K1, line 487). Universality: for the book the reach of any explanation-creating entity (p. 59); for the baseline the class (U3) under declared boundary and resources. Induction: the baseline's induced and by induction (lines 244, 285) name history-computed transports, a sense the book's glossary denies (p. 31). Rule of thumb, background knowledge, parochialism and good or bad explanation have no counterpart term; the nearest are a coarse account on a narrow contract (line 347), declared background (line 299) and a limit outside normal conditions (line 273).

## 5. Bearing on open ledger items

X15 (record which rival each added job rules out, beyond line 409): D1-7 and D1-25 bear on it directly, since the book defines hard to vary by rival variants that account equally well; D1-11 too, since the book ties reach to content, not to a count of jobs.

X11 (define ProducesVia and the license Lic of (K2)) and X12 (institutional authorization against line 89): D1-4, whose fallibilism denies that any source or criterion licenses an idea as true.

X12, X13 (joint commitment as a group attitude) and B7 (type of the lineage history, line 559): D1-12, a collective tradition of criticism with no counterpart in the ownership rule or lineages.

B9 (name the transport and contract on which surprise fails): D1-3 and D1-6 raise a further question, whether surprise should be confined to selected or induced transports at all.

C6 (the code marks every induced transport undirected): D1-27 supports the baseline's reading that an induced transport takes its builder's kind; it settles no code question.

A3, A12 and A13 (silent exclusion; question fidelity on the stated scope; a new id after a dropped pair): D1-10, since the book holds that a restriction made to avoid predictions destroys an explanation even when stated in advance.

B10 (ReasonUse's recoding clause and resources): D1-28, whose abstract replicator is one idea across physical forms, like Derivation 8's recoding, with nothing on tractability.

A9 (five closed question kinds): D1-6, since a conflict between a criterion and an explanation is not obviously one of the kinds of line 190.

X8 (admitted translation maps) is touched by D1-20, and B1 (through CFS-S05 on QRange) by D1-11. No finding bears on A1, A2, A4 to A8, A10, A11, A14 to A17, B2 to B6, B8, B11, B12, C1 to C5, C7 to C10, X1 to X7, X9, X10, X14 or X16 to X20.

## 6. Questions only the owner can answer

1. Is reach at line 409 meant in the book's origin-relative sense, problems solved beyond those an explanation was created for, or as breadth on a contract (QRange, line 347)? The answer decides whether a revision needs a term tied to the construction history in (G).
2. May a stated scope confine an explanation without penalty (lines 198, 327), or does the owner adopt the book's argument (pp. 27 to 28) that a restriction chosen to avoid a good explanation's predictions makes it a rule of thumb, even when stated before any failure?
3. Is hard to vary to stay a containment remark outside (E) (line 409), or to become a way of comparing accounts, which line 47's refusal of a merit function would then have to accommodate?
4. Is universality (U3) meant to stay independent of the capacity for (EK), against the book's claim that it follows from that capacity (p. 59), and is a counterpart for the book's person wanted?
5. Should creation and knowledge stay confined to construction and (EK) (lines 35, 53, 546), or should the baseline name what the book calls knowledge created by selection, information that keeps itself embodied (pp. 78, 95, 105)?
