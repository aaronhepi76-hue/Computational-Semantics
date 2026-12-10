---
title: "Revision stock-take 11: Deutsch (2011), chapters 9, 10, 12 and 13, against the baseline"
created: 2026-12-10
status: draft
method: "LLM-assisted. One reader, not independently checked. Read the whole baseline, chapters 9, 10, 12 and 13 of the book (pages 196 to 257 and 305 to 352) and the summary table and the C and X lists of the decisions ledger, leaving unread chapter 11, the rest of the book, the research notes, specs, audits and code."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/claude_fable_semantics.md
  - semantics/spec/04_decision_brief.md
  - "David Deutsch (2011), The Beginning of Infinity: Explanations that Transform the World, chapters 9, 10, 12 and 13"
layer: semantics (audit; revision stock-take; see ADR-0005)
---

# Revision stock-take 11: Deutsch (2011), chapters 9, 10, 12 and 13, against the baseline

Nothing in this file edits the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read, and what was not

The baseline is the Claude Fable Semantics, `semantics/claude_fable_semantics.md`, 785 lines, read in full. Its Part 0 (lines 29 to 83) states what it claims and what it deliberately does not claim; I treat those limits as limits, not gaps. The book is Deutsch (2011). I read four chapters in full: chapter 9, "Optimism" (pp. 196 to 222); chapter 10, "A Dream of Socrates" (pp. 223 to 257); chapter 12, "A Physicist's History of Bad Philosophy" (pp. 305 to 325); and chapter 13, "Choices" (pp. 326 to 352). From the decisions ledger, `semantics/spec/04_decision_brief.md`, I read the summary table of section 2 (lines 80 to 110), the C list (lines 444 to 453) and the X table (lines 473 to 494), not the option analyses.

I did not read chapter 11 or any other chapter; where these chapters point elsewhere (chapters 8, 15 and 16) I report the pointer, not the content. I read no research note, spec, audit or code. Chapter 10 is a dialogue, and its afterword (pp. 253 to 254) says the theory presented is largely Popper's with the author's additions. The book assigns no Marr-level tags and I assign none. A finding below is a claim of the book, numbered D3-1, D3-2 and so on.

## 2. What it shows

**D3-1 (pp. 197 to 198; definition and argument).** The course of any phenomenon significantly affected by future knowledge cannot be predicted, even probabilistically, because no explanation can predict the content of its successors. Following Popper, "prediction" names conclusions from good explanations and "prophecy" names claims to know the not yet knowable.

Deutsch p. 197: "The future of civilization is unknowable, because the knowledge that is going to affect it has yet to be created."

**D3-2 (p. 214; argument).** In the story of the prisoner and the talking horse, a person who will escape by a new idea cannot know that idea now, so planning must not assume it will never exist.

Deutsch p. 214: "if our prisoner is going to escape by creating a new idea, he cannot possibly know that idea today"

**D3-3 (p. 199; argument with a historical example).** Michelson and Morley did not recognise what their result meant; an anomaly's significance is known only in the light of a later explanation, and existing misconceptions bias intuition.

Deutsch p. 199: "Observations are theory-laden."

**D3-4 (p. 200; argument).** Leibniz's best-of-all-possible-worlds theory is a bad explanation because it can call any observed sequence "best", and an equally easy variant calls it "worst"; in such a world rational thought could not find true explanations.

**D3-5 (pp. 201 to 204; definitions and argument).** Blind optimism proceeds as if bad outcomes will not happen; blind pessimism, the precautionary principle, avoids whatever is not known to be safe. Both are prophetic, and pessimism about one part of current knowledge is optimism about another, since current knowledge mixes truth and misconception.

**D3-6 (p. 202; definition).** Wealth is the repertoire of physical transformations one is capable of causing.

**D3-7 (pp. 203, 210; assertion).** There is only one kind of person, universal explainers and constructors, and only one way of making progress, conjecture and criticism. The text asserts both here and refers to other chapters for support.

Deutsch p. 203: "there can be only one type of person: universal explainers and constructors."

**D3-8 (p. 210; argument, bearing on terms).** Induction, instrumentalism and Lamarckism share the mistake of expecting knowledge "by fiat with few errors". The book's own description of how knowledge is made uses the word "selection" for the criticism of ideas.

Deutsch p. 210: "process of variation and selection that is making a continual stream of errors and correcting them."

**D3-9 (pp. 208 to 209; rule of method).** Policies, like scientific theories, are derived from nothing; they are conjectures, to be judged by how good they are as explanations, not by their source.

Deutsch p. 209: "They are conjectures. And we should choose between them not on the basis of their origin, but according to how good they are as explanations: how hard to vary."

**D3-10 (pp. 209 to 212, 344 to 345, 352; rule of method and definition).** Popper replaced "what are the best sources?" with "how can we detect and eliminate error?", and in politics replaced "who should rule?" with how to remove bad rulers and policies without violence. Institutions, themselves included, are judged by how easily they let errors be detected and removed (Popper's criterion, p. 352); elections choose which experiments to abandon (pp. 344 to 345); and only a society expecting its knowledge to grow can meet the criterion (p. 212).

Deutsch p. 211: "systems of government are to be judged not for their prophetic ability to choose and install good leaders and policies, but for their ability to remove bad ones"

**D3-11 (pp. 212 to 213; principle and argument).** The principle of optimism holds that every evil is due to lacking knowledge. It is offered first as a way of explaining failure, and is said to follow from the explicability of the world. Page 213 adds a caveat: within a given time and resources, physics either forbids eliminating an evil or permits a way.

Deutsch p. 212: "All evils are caused by insufficient knowledge."

Deutsch p. 213: "If something is permitted by the laws of physics, then the only thing that can prevent it from being technologically possible is not knowing how."

**D3-12 (pp. 215 to 216; argument).** A hard problem is not an improbable one. Hardness counts against a means but can count for an objective, because it promises new knowledge; the moon project's expectation of success was not a probability judgement.

**D3-13 (pp. 226 to 227, 252; argument).** Justified belief is a chimera: beliefs can be justified only by other beliefs, fallibly, with a regress, while objective knowledge is attainable without it.

**D3-14 (pp. 236 to 237; argument).** Trust in a source does not settle what to believe. For a reported fact one explains why the source says it, so one may believe an enemy and doubt a friend; an argument persuades whatever its source.

Deutsch p. 237: "What matters in all cases is the explanation you create, within your own mind, for the facts, and for the observations and advice in question."

**D3-15 (pp. 239, 254 to 255; argument and an empirical claim about humans).** Understanding what another person means is itself guessing; a misunderstanding of a ship captain's directions came from the hearer, so correct understanding does too. The afterword generalises: communicating even mundane ideas is guesswork on both sides, and the default should be that misunderstandings are ubiquitous.

Deutsch p. 239: "When we hear something being said, we guess what it means, without realizing what we are doing."

**D3-16 (pp. 233, 239 to 240; definition of a process and rule of method).** All knowledge arises by one process: a guess, then criticism, then alteration or abandonment, with alterations themselves guessed and criticised. Choosing propositions as candidates for immunity already required criticising them, so fallibilism applies to itself. Most guesses are not new knowledge (p. 239).

Deutsch p. 240: "Only when we fail in these attempts either to reject or to improve an idea do we provisionally accept it."

**D3-17 (pp. 240 to 242; argument).** Sensory input is needed in the criticism of conjectures, not in their source; the result is a "waking dream" that corresponds to reality and through which one gains control of it. A footnote on p. 241 says experience is a virtual-reality rendering inside the brain.

Deutsch p. 241: "But is that input needed in the source of your dream, or only in your ongoing criticism of it?"

**D3-18 (pp. 230 to 232, 235; argument in dialogue).** Sparta enforces immunity from criticism, so its errors entrench themselves. An error that bans debate blocks its own correction; Socrates asks whether not destroying the means of correcting mistakes is the only moral imperative, and the dialogue leaves the question unanswered.

Deutsch p. 235: "This is a rare and deadly sort of error: it prevents itself from being undone."

**D3-19 (pp. 255 to 257; argument).** Scientists learn a theory, not its originator's opinions, and a good theory passes faithfully through chains of learners because it is hard to vary: learners who criticise their guesses arrive at the theory the originator had. Original sources are seldom the best sources.

Deutsch p. 257: "That is how the theory manages to be passed faithfully from generation to generation, despite no one caring about its faithfulness one way or the other."

**D3-20 (pp. 308, 310 to 311, 324; definitions and argument).** Bad philosophy is first defined as actively preventing the growth of knowledge (p. 308) and later as denying the possibility, desirability or existence of progress (p. 324). Its hallmark is claiming to stand outside criticism. "Because I say so" explains anything, concerns who spoke rather than what was said, turns a request for explanation into one for justification, confuses authority with power, and exempts itself from criticism (p. 311).

Deutsch p. 308: "philosophy that is not merely false, but actively prevents the growth of other knowledge."

**D3-21 (pp. 307, 314 to 316; argument).** Splitting a theory into predictive rules of thumb and an "interpretation" makes no sense, since applying a rule needs an explanation of when it applies.

Deutsch p. 315: "without an explanation it is impossible to recognize the circumstances under which a rule of thumb is supposed to apply"

Deutsch p. 316: "Since explanationless prediction is actually impossible"

**D3-22 (pp. 315 to 316; argument).** Rivals that make the same predictions as the explanation of fossils, such as dinosaurs as palaeontologists' sensations, are rejected though empirically indistinguishable, because they are bad explanations.

Deutsch p. 316: "all of them are general-purpose means of denying anything."

**D3-23 (pp. 316 to 317, 321 to 323; rule of method).** A measurement claim needs an explanatory theory linking the proxy to the quantity of interest. Every link in a chain of proxies adds error, a report without an accuracy estimate is meaningless, and without explanation-based error correction false results drown out true ones (p. 323).

Deutsch p. 317: "one can claim to have measured a quantity only when one has an explanatory theory of how and why the measurement procedure should reveal its value"

**D3-24 (pp. 318 to 320, 323; argument with an imagined study).** In the imagined heritability study, a correlation called "heritable" is read as "genetically determined", although how genes affect happiness may itself depend on knowledge, which may change. A theory predicting behaviour cannot allow for knowledge creation, so it is prophecy biased to pessimism. A definition cannot be false, and naming a quantity does not make it what the name suggests.

**D3-25 (pp. 320 to 321; argument with an empirical example).** Without an explanatory theory of qualia, behavioural studies cannot settle whether an entity has a mind; two stag-hunting studies reached opposite readings without contradicting each other.

**D3-26 (pp. 327 to 338; reports of mathematical results).** The book states Balinski and Young's theorem and Arrow's theorem, paraphrasing Arrow's five axioms (pp. 336 to 337), and concludes that no rule makes a group a decision-maker with self-consistent preferences. It gives no proofs.

**D3-27 (pp. 340 to 341; argument).** If an individual chose by "weighing" evidence, each piece of evidence would act as a voter, Arrow's theorem would make all thinking irrational, and an internal "dictator" would start a regress. The book concludes that the weighing model is wrong, not the theorem.

**D3-28 (pp. 340 to 342; definition and argument).** Deciding is problem-solving: to choose an option is to choose its explanation, and arguments are judged as explanations, not justifications. Choosing among fixed options is only the closing phase, a "perspiration" phase that ties down details by non-creative means, as when an architect calculates a height after creating a design.

Deutsch p. 340: "To choose an option is to choose its explanation."

Deutsch p. 341: "At the heart of decision-making is the creation of new options and the abandonment or modification of existing ones."

**D3-29 (pp. 341 to 342, 346; argument).** Because good explanations are hard to vary, they are discrete: blending two is usually worse than either, and a better blend needs further creativity. A compromise policy shields both sides' explanations, because when it fails no one learns, since no one held it.

Deutsch p. 342: "something halfway between them is usually worse than either of them separately."

**D3-30 (p. 345; assertion).** Social-choice models assume no participant persuades another or creates new preferences, whereas real deliberation changes both options and preferences. Adding creativity to the model is not possible at present.

Deutsch p. 345: "Because it is not known how to model a creative process. Such a model would be a creative process: an AI."

## 3. What it does not show

These chapters argue; they seldom demonstrate. The book calls some central historical claims guesses: the link between optimism and "mini-enlightenments" (p. 216) and Athens's decline (p. 218). Chapter 10 is, by the author's account (pp. 253 to 254), a vehicle for a Popperian theory with additions, and its moral conclusion is left unanswered (p. 235). D3-7 and D3-11 rest on positions argued in chapters I did not read. The two definitions of bad philosophy (D3-20) are not reconciled in the text. The no-go theorems (D3-26) are reported, not proved; whether the paraphrase of Arrow's axioms is faithful cannot be checked from this material. D3-30's claim that creativity cannot now be modelled is an assertion, and it concerns generative models, not structural definitions.

Empirical claims made in these pages without evidence in the text, for a later check against the repository's research notes:

- Most civilisations were destroyed, nearly all could have been saved by a little more knowledge, and most practised the precautionary principle (p. 202).
- Genetic studies suggest a human population bottleneck about 70,000 years ago (p. 206; no study named).
- A one-kilometre asteroid strikes about once in 250,000 years, and mini ice ages can come with a few years' warning (pp. 207 to 208).
- Knowledge in the fields relevant to ageing is growing exponentially (p. 213).
- Sparta had no knowledge-creating people apart from occasional generals; Athens lost its optimism after 404 BCE (p. 218).
- Children have always learned language by making, criticising and testing conjectures (p. 311; argued in chapter 16, which I did not read).
- Misunderstanding in communication is ubiquitous, whatever the intelligence or intent of the parties (pp. 254 to 255).
- Experience is a virtual-reality rendering wholly inside the brain (p. 241, footnote).
- Physics teaching does not use original papers (p. 255; personal recollection).
- Psychology still favours stimulus-response rules over explanation (p. 316).
- The two stag-hunting studies of 1997 and 1998 reached the findings described (pp. 320 to 321; reported, not cited).
- Every one of eight recent Danish elections showed a paradox (p. 339; attributed to a named political scientist, without a reference); the FDP's coalition record in Germany (pp. 339 to 340); Israel's 1992 election (p. 348); Manitoba in 1926 and the following election (p. 348).
- After elections the Senate and the House are rarely controlled by different parties (p. 350).
- Plurality voting tends to avoid, and quickly undo, its theoretical paradoxes (p. 348).

## 4. Bearing on the baseline

| Finding | Baseline location | Relation | Kind of change it points to |
|---|---|---|---|
| D3-1 | lines 47, 291, 715 (Derivation 3) | the baseline differs: underdetermination is proved only for selected transports at unseen changes; it has no prediction/prophecy distinction for constructed knowledge | the owner's intent decides |
| D3-2 | line 517 (New) | the baseline matches: (New) makes content new only if nothing equivalent was deployable before the event | none |
| D3-3 | lines 142, 289, 502 | the baseline matches: observations are downstream ports, and an evidence leaf is an interpreted claim | none |
| D3-4 | lines 325, 327, 409 | the baseline matches in part: non-circular dependence and Pres exclude answers that do not move; it has no named "explains anything" test | clarify wording |
| D3-5 | line 93 | the baseline matches: a thinker may act on an appraisal without certifying it; it states no policy for the unknowable | no counterpart needed |
| D3-6 | lines 597 to 603 (CT3, CT4), 508 | the baseline matches in structure: capability grades and RepSet play the role of a repertoire | none |
| D3-7 | lines 49, 625 to 637 (U1 to U3), 656 | the baseline goes beyond the book in precision but claims less: it defines a universal class and proves no one belongs | none |
| D3-8 | lines 240, 242, 250 | the baseline differs: "selected" excludes represented targets; the book's "selection" includes criticism of ideas | define a term |
| D3-9 | lines 279, 347, 268 (R) | the baseline matches for (E), which ignores origin; it differs by making origin decide representation and creativity | clarify wording |
| D3-10 | lines 95, 613, 559, 591 | the baseline omits: scrutinizability is per system; no criterion grades how easily a practice or institution lets errors be removed | add a new notion |
| D3-11 | lines 561, 605, 623, 637 | the baseline differs: it separates possibility from usability, defines barriers without denying them, and takes "evil" only as a declared normative input | the owner's intent decides |
| D3-12 | lines 47, 731 | the baseline matches: no probability and no worth of a question | no counterpart needed |
| D3-13 | lines 53, 93, 495 (K2) | the baseline matches on unjustified conjecture; its undefined license Lic may be read as justification | define a term |
| D3-14 | line 502 | the baseline differs: a received claim needs a reliability leaf; the book asks for an explanation of why the source said it | clarify wording |
| D3-15 | lines 472, 510, 751 | the baseline differs: recoding assumes a declared convention the reader applies; relay involves no guessing | add a condition |
| D3-16 | lines 93, 532 | the baseline matches on the episode; closing is a decision with no acceptance condition | none |
| D3-17 | lines 240, 510 | the baseline matches for construction (a first representation needs no prior observation); it goes beyond the book with an input-shaped selected layer | none |
| D3-18 | lines 95, 613, 618 (RC) | the baseline omits an error, or change, that removes an aspect's scrutinizability | add a new notion |
| D3-19 | lines 409, 510 | the baseline matches on reconstruction versus relay; it does not link hard-to-vary to convergent reconstruction | add a new notion |
| D3-20 | lines 95, 190, 662 | the baseline matches: any aspect may become a target; questions with different queries are different questions | none |
| D3-21 | lines 45, 218, 287, 761 | the baseline differs: selected transports carry expectations without an account, as S0 does in Derivation 10 | clarify wording |
| D3-22 | lines 347, 699 to 705 | the baseline differs: candidates agreeing on a contract are reported as underdetermined, not ruled out | the owner's intent decides |
| D3-23 | lines 163, 421 to 425, 373, 502 | the baseline matches, and goes beyond the book in precision: identification as factorisation; errors add along chains | none |
| D3-24 | lines 190, 339, 607 | the baseline matches: identification is not production; names settle nothing; feedback-reactive targets need a time index | none |
| D3-25 | line 755 (Derivation 9) | the baseline matches: output descriptions, including emitted text, do not determine accounts | none |
| D3-26 | lines 47, 559 | the baseline omits group preference; nothing in it presupposes a will of the group | no counterpart needed |
| D3-27 | lines 359, 502 | the baseline matches: no weighing of evidence; supports generated from a conclusion do not count | none |
| D3-28 | lines 510, 525 (G), 544, 727 to 731 | the baseline omits choice; it matches on the perspiration phase, since filling a format is not construction | add a new notion |
| D3-29 | lines 394, 403, 405 | the baseline matches in part: a blend is a new candidate assessed on its own; it makes no discreteness claim | none |
| D3-30 | lines 49, 77, 745, 771 | the baseline goes beyond the book: it characterises the class of creative episodes without modelling how one is generated | clarify wording |

Several findings meet at three places. First, acquisition at line 510 (reconstruction against relay) and line 472 (recoding under a declared convention) is matched by D3-19 and pressed by D3-15 (interpretation is guessing) and D3-14 (explain the source rather than trust it). Second, scrutinizability and recursive capacity (lines 95, 613 to 621) are the baseline's nearest counterpart to D3-10, D3-18 and D3-20, all of which concern whether errors can be found and removed. The baseline states the capacity for one system; the book adds two things. It grades how easily errors can be removed, and it warns of errors that destroy the capacity itself. Third, the baseline's refusal to rank (lines 47, 347, 409) meets D3-9, D3-22, D3-28 and D3-29, where the book uses hard-to-vary as a criterion of choice. The baseline treats this as a deliberate limit; the owner must say whether it stays one.

On terms, the baseline uses several of the book's words in other senses. *Problem*: the book's problem corresponds roughly to the baseline's question (Part III) and to the "recognized difficulty" of an episode (line 532); the baseline has no problem apart from a question. *Explanation*: the book's good explanation is hard to vary; the baseline replaces it by Account (E), which has no hard-to-vary conjunct and ranks nothing (line 347); hard-to-vary survives only as the containment Pres (line 409). *Reach*: the book's reach (pp. 197, 306, 351) is nearest to the query range QRange (line 347). *Knowledge*: the book's objective knowledge needs no justification; the baseline has no knowledge predicate (line 53), only created explanatory knowledge, an event (EK). *Person*: the book's universal explainer; the baseline speaks of systems under a boundary and continuity (line 591) and never says "person". *Creativity*: the book places it in conjecture, including the guessing of meanings (D3-15); the baseline places it only in construction with a witness (line 35). *Criticism*: for the book, any attempt to find flaws; for the baseline, a structured object that bears only when an account of the defect exists (K1, line 485). *Universality*: the book asserts it of all persons (p. 203); the baseline defines it (U1 to U3) and asserts it of no one. *Selection*: see D3-8. *Prediction*: the book reserves it for conclusions from good explanations; the baseline's expectations (line 218) include those of selected transports with no account.

## 5. Bearing on open ledger items

Nothing in the ledger is approved. The following ids are touched.

- **X11** (define `ProducesVia` and the license Lic in (K2)): D3-13 bears on Lic. On the book's view Lic should not be a justification of the premise; line 498 already says withdrawing a license does not falsify a conclusion.
- **X14** (count receipts sharing an upstream source once): D3-27 argues against weighing evidence by count, D3-14 against trusting a source as such. Both favour a rule in which numbers do not stand in for explanation; neither supplies it.
- **X13** (joint commitment against the sum of members' states): D3-26 and D3-30 deny a self-consistent group will built from members' preferences, yet describe convergence through persuasion. That favours keeping group attitudes apart from aggregates without saying how.
- **X12** (layered provenance, including institutional authorization): D3-10 treats institutions as error-removing structures, and D3-20 treats appeals to authority as bad philosophy. This tells against modelling authorization as warrant and is neutral on modelling it as Lic.
- **X15** (record which rival each added job rules out): D3-22 and D3-29 use hard-to-vary to rule out named rivals, the information X15 would record.
- **X8** (restrict admitted translation maps): D3-4 and D3-22 describe theories that fit anything, the informal counterpart of a transport faithful only because its maps are arbitrary.
- **X16** (a mechanistic justification for what Θ supplies): D3-23 demands an explanatory theory of each measuring link, the same demand made of Org at line 281.
- **B10** (whether ReasonUse's recoding clause is relative to resources): if interpreting a recoding is guessing (D3-15), recovery depends on the reader, which favours a reader-relative clause at line 490.
- **A3** (a missing declared input gives "unsettled"): D3-11's "evil" is, for the baseline, a normative input (line 561), so a claim in the book's form stays unsettled until N is declared.

No finding touches the A items on kernel modes and budgets, B2 to B9, B11, B12, or any C item; those concern code, specs and wording, not the book's subject matter.

## 6. Questions only the owner can answer

1. Should the baseline state a counterpart of Popper's criterion, a grade of how easily an aspect's errors can be found and removed, together with a notion of change that removes scrutinizability (D3-10, D3-18)? Or is per-system scrutinizability (line 613) meant to be the whole of it?
2. Is understanding a message (D3-15) meant to count as construction, as relay, or as filling a format (line 510)? Should recoding (line 472) keep assuming a convention the reader already has?
3. Is the refusal to rank (lines 47, 347) meant to cover hard-to-vary as a criterion of choice between empirically equivalent rivals (D3-22, D3-29)? Or should Pres (line 409) be allowed to decide such cases?
4. Should the baseline represent choice and the creation of options (D3-28) as a notion of its own? Or is question-finding (Derivation 5) meant to cover it?
5. Is "selection" meant to exclude, by definition, the criticism of ideas that the book calls variation and selection (D3-8, line 250)? If so, should the revision say that it uses the word in a narrower sense than this source?
