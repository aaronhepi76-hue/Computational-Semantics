---
title: "Audit 10: Register of gaps in the baseline, for the owner's revision"
created: 2026-12-10
status: draft
method: "LLM-assisted. Built from the twelve reports of the revision stock-take: three registrars merged the readers' findings into entries, one sceptic tried to refute each entry against the baseline, the underlying material and the ledger, and an editor wrote this file; the completeness critic that was planned did not run (section 8). Of the 59 registrar entries, 8 stood with correction and 51 did not: 12 are already open in the ledger, 16 were judged deliberate limits or requests for a different theory and are kept as choices of theory, and 23 did not stand for other reasons. The repository owner has not reviewed it. Nothing in it is approved, and it contains no amendment wording."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/audit/09_revision_stocktake/
  - semantics/spec/04_decision_brief.md
  - semantics/claude_fable_semantics.md
layer: semantics (audit; register of gaps for the revision; see ADR-0005)
---

# Audit 10: Register of gaps in the baseline, for the owner's revision

Nothing in this file edits the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. How to read this register

Terms. "The baseline" is `semantics/claude_fable_semantics.md` (the Claude Fable Semantics, CFS), and "line N" is a line of it. "The ledger" is the decisions ledger `semantics/spec/04_decision_brief.md`; its ids A1 to A17, B1 to B12, C1 to C10 and X1 to X20 name decisions already open, none approved. "The book" is Deutsch (2011), *The Beginning of Infinity*; it is not an authority over the baseline, and this register does not judge whether it is right. "The later text" is a later text of the semantics that the owner supplied after the readers had finished; audit 11 (`semantics/audit/11_later_text_comparison.md`) compares it with the baseline, and "later line N" is a line of its copy in the repository (see the note below). The kernel is the harness checking code and the IR its model format.

Note added on 2026-12-10, after the editor finished. The later text is now in the repository as `semantics/claude_fable_semantics_later_text.md`, where a twelve-line header precedes the supplied file. A script raised every later-line number in this register and in audit 11 by 12, so that "later line N" names line N of that file. Baseline line numbers were not changed. The method line above was corrected to say that the planned completeness critic did not run; the wording is otherwise the editor's.

Readers and reports. Twelve readers each wrote one report in `semantics/audit/09_revision_stocktake/`. A finding id names its report by prefix: LA is report 01 (ledger and audits), CD 02 (code), PI 03 (probe and interface), RV 04 (first literature review), E1 05 and E2 06 (research cluster E), F1 07 and F2 08 (research cluster F), and D1 to D4 09 to 12 (the book). Each report is one reader's reading; readings of the book were not checked independently.

What an entry is. Three registrars merged the findings into 59 candidate entries, ids A-01 to A-19, B-01 to B-20 and C-01 to C-20. One sceptic then gave each entry one verdict: stands, stands with correction, already in the ledger, deliberate limit, or does not stand. A sceptic's verdict is one sceptic's judgement, given under an instruction to reject whatever could not be confirmed. The sceptics read the baseline, the cited findings, and one step back into the research notes, the book or the code; they did not re-open the cited works, run any test or consult the owner. The owner can re-open any candidate that was rejected; sections 4 to 6 say where each went.

Where things are. Section 3 holds the gaps that stood, numbered G-01 onward under six themes. Section 4 holds choices of theory, numbered T-01 onward: places where the baseline is not defective by its own definitions but where the book or the research notes would take the theory elsewhere. Section 5 lists candidates already open in the ledger, section 6 those that did not stand, and section 7 minor points of wording. No file of owner-named gaps existed, and no completeness critic ran (section 8).

Kinds. Each gap has one kind: (a) the baseline leaves out something its own claims need; (b) it differs from the book in a way that matters to what it is for; (c) it conflicts with evidence the readers report; (d) it uses a term it never defines; (e) it claims more than its support; (f) it cannot be checked as written; (g) it is silent where a choice of reading is needed. No standing entry is of kind (b) or (c).

Marr tags ([Marr:C], [Marr:A], [Marr:I]) mark a restated empirical claim about cognition, as the reports give it. They are never the baseline's part-whole grain index ℓ.

## 2. Summary table

| Id | Gap (at most fifteen words) | Baseline Parts | Kind | Owner's intent needed | Ledger | In the later text |
|---|---|---|---|---|---|---|
| G-01 | The value tolerance has no composition bound and no rule across groupings | V, VIII | (a) | no | none | open |
| G-02 | Provenance of a contract one party proposes and another only chooses is unstated | III, IV, X | (g) | yes | none (X7, X12 near) | partly closed |
| G-03 | A question whose constraints are still open cannot be represented | III, XVI | (g) | yes | none (X9, X4 near) | open |
| G-04 | Lic, Scope, Live, Prem, Result and ProducesVia are undefined, against Derivation 6 | IX, X, XI, XIV, XVI | (d) | yes | X11 in part | partly closed |
| G-05 | Lineage provenance when members design variants and others retain them is unstated | IV, X, XI | (g) | yes | none (B7, X12 near) | partly closed |
| G-06 | Problem, inside the definition of Deploy, is never defined | 0, X | (d) | yes | none (A9 near) | open |
| G-07 | Enable in (U1) and (U2) is undefined; Exec in (CT1) is unlisted | XII, XIII, XIV, XVI | (d) | no | none | open |
| G-08 | Line 37's at least half asserts a quantity the body never states | 0, XVI | (e) | yes | none | open |
| T-01 | Who judges plainly and genuine in the defeat conditions is left to criticism | I, XV | choice of theory | yes | none | open |
| T-02 | Self-criticism suffices; no critic independent of the history is required | X, XIII | choice of theory | yes | none (X7, X10 near) | partly closed |
| T-03 | Rivals agreeing on a contract stay underdetermined; hard-to-vary is no criterion | 0, V, VI, XVI | choice of theory | yes | X15 | open |
| T-04 | Universality is kept apart from creating explanations; no notion of a person | XII, XIII, XIV | choice of theory | yes | none | open |
| T-05 | Knowledge made by selection is unnamed; creativity is placed in construction | 0, IV, XI | choice of theory | yes | none | open |
| T-06 | Objectivity rests on physics and fidelity facts, not on a community | 0, I | choice of theory | yes | X12 near | open |
| T-07 | A received claim needs an independent reliability leaf, not an explanation | IX | choice of theory | yes | none | open |
| T-08 | No traditions of criticism, loss of scrutinizability or grading of error correction | 0, I, XIII | choice of theory | yes | none | partly closed |
| T-09 | Error correction is not a condition on unbounded capacities | XII, XIII | choice of theory | yes | none | open |
| T-10 | A complete response table or narrow rule of thumb counts as an account | V, XV | choice of theory | yes | none | open |
| T-11 | A stated scope may confine an explanation; no rule certifies a restriction | III, V | choice of theory | yes | A13 near | partly closed |
| T-12 | Worth, beauty and better problems are declared inputs, not supplied | 0, XI | choice of theory | yes | none | open |
| T-13 | Whether trained learners are selected or induced is left to application | 0, IV | choice of theory | yes | none (B8, C6 near) | open |
| T-14 | What evidence establishes a construction witness is left to the physical module | 0, IV, X | choice of theory | yes | none (X10 near) | open |
| T-15 | Representation needs a directed history as well as correspondence | 0, IV | choice of theory | yes | none | open |
| T-16 | Grain and graded-information measures are declared, not supplied by the world | 0, VII, XIV | choice of theory | yes | none | open |

## 3. Entries

### Theme 1. What an account is and how it is checked

#### G-01: The value tolerance is named but not developed

- **Gap:** Line 365 names a value tolerance (closeness under a declared metric on port values) whose error bound needs a declared modulus. It does not say how closeness between two relations is measured, how the tolerance meets the every-grouping clause of (F1), or what bound a composite meets, as (FC) does for standards.
- **Baseline:** line 365 with lines 359 to 373 ((FS), (FC), Part V) and (T2) at line 465 (Part VIII).

Baseline line 365: "A value tolerance, which replaces the equalities of (F1) and (F2) by closeness under a declared metric on port values, is a further option;"

- **Kind:** (a) omission.
- **Behind it:** RV-3 (report 04): the review chapters treat approximate number as analog and ratio-dependent [Marr:A], which they call a modelling constraint, not a counterexample.
- **Checked:** The sceptic read lines 357 to 373, 425 and 462 to 470 and the agenda item behind RV-3. Stands with correction: line 365 already ties the bound to a modulus, the measure of line 425 belongs to graded information, and LA-18 and D2-23 were removed.
- **Against:** The owner may mean the whole construction, distance between relations included, to be a declared input under line 650, with no composition result promised.
- **Ways to close it:**
  - Develop the measure between relations and a bound like (FC).
  - Declare the construction an input, with no composition result.
- **Touches:** (FS), (FC), (T2); graded composition after Derivation 11; the IR has no value tolerance.
- **Ledger:** none (B3 concerns coverage only).
- **Owner's intent needed:** no.
- **In the later text:** open; later line 396 repeats the bare option.
- **Made from:** A-15.

### Theme 2. Where correspondences and questions come from

#### G-02: A contract one party proposes and another only chooses

- **Gap:** The baseline does not say what provenance a contract has, or whose episode found it under line 194, when one party writes candidate contracts and another only chooses among them. Selected (line 240) seems not to apply, since the chooser represents the candidates, and Constructed (line 242) does not say whether choosing is preparing.
- **Baseline:** line 194 (Part III), lines 238 to 242 (Part IV), lines 510 and 530 (Part X).

Baseline line 194: "A claim that an episode *found* a question requires \(\rho_p=\text{constructed}\) for the contract in question, with the witness."

- **Kind:** (g) silent where a choice of reading is needed.
- **Behind it:** PI-10 (report 03): in the harness design a model proposes readings and a person chooses; one audit, on two verified sources, judges the choice the least evidenced step (a user study [Marr:A]). PI-9 (report 03): contract provenance defaulted to declared, a direct record.
- **Checked:** The sceptic read lines 194, 238 to 246, 510, 530 and 544, note 24 and the IR. Stands with correction: joint formation across turns is already attributed (lines 510, 530, 544), and E2-8 and E2-4 were dropped. Another sceptic judged the wider B-08 not to stand: a criticising chooser meets Constructed, and a declared author changes no verdict (lines 35, 279).
- **Against:** Line 510's last sentence may make a bare choice the filling of a format.
- **Ways to close it:**
  - State that a bare choice finds nothing.
  - State that a choice carried by represented criticism is the chooser's construction.
- **Touches:** contract provenance, Constructed, (G), Derivation 5, Attack E; IR fields the kernel never reads (CD-15).
- **Ledger:** none covers it; X7, X12 related.
- **Owner's intent needed:** yes.
- **In the later text:** partly closed; later line 209 records contributors and presumes no constructor, later line 582 allows several owners; a bare choice stays unclassed.
- **Made from:** C-08 (with B-08, judged not to stand).

#### G-03: A question whose constraints are still open

- **Gap:** A question (line 177) has a fixed contract and query, and Derivation 5 makes a contract a content-organization without giving its ports value domains. So the baseline does not say whether a partly fixed question is a contract-organization with several solutions (line 129), or whether closing a constraint is constructing a new contract under Derivation 7 and line 528.
- **Baseline:** lines 177 and 202 (Part III); Derivations 5 and 7, lines 725 to 747 (Part XVI).

Baseline line 729: "Give it ports (the edits and their boundaries), components (the closure conditions), and admitted edits (add or remove a change; alter \(\mathcal Q\))."

- **Kind:** (g) silent where a choice of reading is needed.
- **Behind it:** E2-2 (report 06): ill-defined problems have open constraints the solver closes [Marr:C]; whether they need new mechanisms is unresolved, and no study measures formulation against an independent criterion. E2-4 (report 06): the notes hold no instance on which to test Attack E.
- **Checked:** The sceptic read note 24, Derivations 5 and 7 and lines 129 and 528. Stands with correction: kind (a) became (g), and E2-8 and E2-12 were dropped as bearing elsewhere.
- **Against:** If the ports take membership of each pair and the query as values, the solution set already is the family of admissible contracts.
- **Ways to close it:**
  - State that reading of Derivation 5, with closing a constraint as a construction.
  - Say question-finding is represented only once the question is fixed.
- **Touches:** Derivations 5 and 7, (G), (EK), Attack E; the IR question format.
- **Ledger:** none; X9, X4 adjacent.
- **Owner's intent needed:** yes.
- **In the later text:** open; later line 217 repeats line 202.
- **Made from:** A-10.

### Theme 3. Who reasons, who checks and who owns

#### G-04: Relation names in (K2), (G) and (EK) are undefined

- **Gap:** Lic, Scope, Live and Prem in (K2), and Result and ProducesVia in (EK), are defined nowhere, are not declared inputs (line 650) and are not in the dependence order (line 654), which omits (K2) too. Attempt (line 522) and the creative critical episode (line 532) have one-clause glosses. Derivation 6's claim therefore fails for them, and whether Lic is individual or social is open.
- **Baseline:** lines 492 to 498 ((K2), Part IX), 522 and 532 (Part X), 550 to 553 ((EK), Part XI), 650 and 654 (Part XIV).

Baseline line 735: "Every predicate in Parts II–XIII is defined from \(\Theta\) (including \(\operatorname{Org}_\ell\)) and, where invoked, \(\mathcal N\), together with declared indices and declared inputs."

- **Kind:** (d) undefined term.
- **Behind it:** LA-15 (report 01), a search by operator name; CD-14 (report 02), Parts IX to XI coded as caller booleans; PI-15 (report 03), one auditor. F2-2 (report 08, contested [Marr:C]), D1-4 and D3-13 only constrain a definition of Lic.
- **Checked:** The sceptic searched for each name and read `ir/criticism.py`. Stands with correction: the claim that line 498 partly excludes a justification reading was withdrawn.
- **Against:** The names may be meant as declared inputs; lines 480 and 544 may supply ProducesVia.
- **Ways to close it:**
  - Define each in Parts IX to XI.
  - Declare them, and place them and (K2) in the dependence order.
- **Touches:** (K2), (G), (EK), Derivation 6 (with G-07); `ir/criticism.py`.
- **Ledger:** X11 covers ProducesVia and Lic; X12 touches Lic.
- **Owner's intent needed:** yes.
- **In the later text:** partly closed; later lines 520 and 532 define reason use and relate authorization to a license; Lic and the rest stay undefined.
- **Made from:** C-02.

#### G-05: A lineage with designed variants or critical retention

- **Gap:** A lineage whose members design variants, retain by represented criticism, or hold inaccurate theories does not default to selected (line 240). The baseline does not say what provenance the retained practice has at the lineage in these mixed cases, nor whether "member of the history" means a participant, since H is a set of edit-boundary pairs.
- **Baseline:** lines 238 and 240 (Part IV), 510 (Part X), 544 and 559 (Part XI).

Baseline line 559: "A practice retained in a lineage by selection among variants of its carriers, which no member holds as a represented target, has selected provenance at the lineage and no owner."

- **Kind:** (g) silent where a choice of reading is needed.
- **Behind it:** D4-11 (report 12): a joke whose variations co-authors designed is not authorless, Deutsch (2011) pp. 372 to 373. D4-17 (report 12): retention by criticism under varying criteria, pp. 387 to 388. F2-5 (report 08): a transmission chain improved an artefact without causal understanding, one study [Marr:A].
- **Checked:** The sceptic read lines 238 to 252, 510, 544, 559, note 31 and p. 373. Stands with correction: default to selected was a misreading, since each designed variant is constructed for its designer. Another sceptic judged the wider B-04 not to stand: line 242 names the critic, and lines 510 and 544 split mixed histories.
- **Against:** Provenance may belong only to single-process transports (line 238).
- **Ways to close it:**
  - Record mixed lineages layer by layer (X12), or state that they have none of their own.
  - Make represented critical retention constructed.
- **Touches:** Lineages, clause order, ProducedBy, (EK), Attack D; IR provenance records, ledger C6.
- **Ledger:** B7, X12 related; neither names these cases.
- **Owner's intent needed:** yes.
- **In the later text:** partly closed; later lines 557 and 610 allow mixed histories and record pairs; designed lineages unclassed.
- **Made from:** C-13 (with B-04, judged not to stand).

### Theme 4. Knowledge, problems, progress and worth

#### G-06: "Problem" sits inside the definition of Deploy

- **Gap:** Deploy (line 508) requires a representation integrated into problem-directed activity, but the baseline never defines problem or says whether it is a question (line 177), the obligations O_p (line 186), a violation (line 288) or something else. Line 532's "recognized difficulty" is undefined likewise. At lines 69 and 510 the word is informal and replaceable.
- **Baseline:** lines 508 and 532 (Part X), 69 (Part 0); compare 177, 186, 288.

Baseline line 508: "integrated into problem-directed activity and supporting the declared use task"

- **Kind:** (d) undefined term.
- **Behind it:** D1-6 (report 09): the book defines a problem as experienced conflicting ideas, Deutsch (2011) pp. 16 to 17, one reader. D2-8's table row and the term notes of reports 11 and 12 place it near question and recognized difficulty. E2-2 is background [Marr:C].
- **Checked:** The sceptic searched for the word and read p. 17. Stands with correction: the gap is real only inside the definition at line 508, on which (New), (EK) and membership depend; line 532 uses a different phrase; D2-8's finding itself concerns conjecture.
- **Against:** Adopting the book's definition would be a preference; if problem-directed means addressing O_p, the entry is wording only.
- **Ways to close it:**
  - Say which existing notion the two phrases name, or replace the word.
  - Add a defined notion.
- **Touches:** Deploy and its dependants, Episodes, Derivation 5, Attack E; no code.
- **Ledger:** none; A9 adjacent.
- **Owner's intent needed:** yes.
- **In the later text:** open; later line 549 keeps the wording.
- **Made from:** C-03.

### Theme 5. Capability, error correction and universality

#### G-07: Enable and Exec are not traced to the primitives

- **Gap:** (U1) and (U2) use Enable(s, T, χ), defined nowhere. Line 637 gives its natural reading but not as a definition, usability (line 605) has no enabling-condition argument, and the dependence order omits Enable, so Derivation 6 cannot be traced through (U1) and (U2). Exec in (CT1) is glossed only in prose, plausibly a datum of Θ's admitted processes (line 645) that the list does not name. The s of Enable is not related to the ξ0 of Can.
- **Baseline:** line 584 ((CT1), Part XII), 628, 631 and 637 (Part XIII), 645, 650, 654 (Part XIV), 735.

Baseline line 637: "In (U1) and (U2), \(\chi\) ranges over enabling conditions under which the enabled task is usable by the system (Part XII):"

- **Kind:** (d) undefined term (for Exec, a primitive's content unstated).
- **Behind it:** LA-15 (report 01), a search by operator name its reader marked unchecked.
- **Checked:** The sceptic searched the baseline for Enable, enabling, Exec, execution and protocol. Stands with correction: smaller than stated, since line 637 gives Enable's natural reading.
- **Against:** The owner may confirm that line 637 is the definition and that Θ supplies Exec.
- **Ways to close it:**
  - Define Enable from usability under χ, and relate s to ξ0.
  - List Exec among Θ's contents.
- **Touches:** (CT1), (CT2), (U1) to (U3), Derivation 6 (with G-04); nothing implemented.
- **Ledger:** none; X11 covers other names.
- **Owner's intent needed:** no.
- **In the later text:** open; later lines 642 and 690 unchanged.
- **Made from:** B-20.

### Theme 6. What the text claims and what would defeat it

#### G-08: "At least half of creativity" states more than the body

- **Gap:** Line 37 says question-finding is at least half of creativity. The body's counterpart, line 731, says only that finding a question is on the same footing as answering one; nothing supplies a measure for "half", and line 47 refuses measures. So line 37 states more than the body, against line 57's promise that the front matter states nothing the body does not state more exactly.
- **Baseline:** lines 37, 47 and 57 (Part 0); line 731 (Derivation 5).

Baseline line 37: "question-finding is at least half of creativity"

Baseline line 731: "Finding the right question is a creative act on the same footing as answering one."

- **Kind:** (e) claims more than its support (the baseline's own body).
- **Behind it:** E2-3 (report 06): a meta-analysis of 40 studies gives a pooled correlation of .22 between problem finding and judged creativity, heterogeneous [Marr:C]; a correlation measures no share. E2-2 is context; PI-16 supports only the structural claim.
- **Checked:** The sceptic searched the body and read note 24. Stands with correction; restated as internal to the text, and D4-30 was dropped.
- **Against:** Read as emphasis it harms nothing, and Derivation 5 does not rest on it.
- **Ways to close it:**
  - Say "half" restates line 731's two acts.
  - Replace the quantity by the structural claim.
- **Touches:** Part 0 only.
- **Ledger:** none.
- **Owner's intent needed:** yes.
- **In the later text:** open; later line 37 unchanged.
- **Made from:** C-15.

## 4. Choices of theory

These are not defects of the baseline: in each, the baseline states or argues its position, and a sceptic judged the candidate a deliberate limit or a request for a different theory, or a registrar listed it as a deliberate difference. Whether to move the theory toward the book or the research notes, including on the role it gives a reasoning agent, is the owner's decision.

#### T-01: Who judges the defeat conditions

- **What the baseline does:** Attacks A, B and E turn on judged words (lines 664, 666, 677), and the judgement is left to fallible criticism.

Baseline line 93: "A criticism has a target and is itself conjectural."

- **What the book or the research notes say instead:** E1-5, E1-8, E1-10 (report 05): oracles check necessary conditions only, human references err (about 42% of two gold sets in one unreplicated study [Marr:A]), and formalisations are plural [Marr:C]. E2-4, E2-12 (report 06): no instance tests Attack E. Against: this concerns benchmarks, not refuting a theory.
- **What the sceptic found:** Does not stand; a named arbiter would be a different theory of criticism.
- **What moving would touch:** Attacks A, B, E; (K1).
- **In the later text:** open; Attack F (later line 742) repeats the unjudged words.
- **Made from:** B-02.

#### T-02: No critic independent of the criticised history is required

- **What the baseline does:** Lines 532 and 613 put no condition on who objects.

Baseline line 530: "A critic the system anticipates or imagines is a process inside its boundary, so construction by anticipating criticism is owned."

- **What the book or the research notes say instead:** F1-4 (report 07): own critics catch less than independent ones [Marr:A], mostly single studies; F1-10 (report 07): objectivity needs other inquirers [Marr:C], contested; F2-15, E2-12: machine proposers needed an outside checker [Marr:A]. Against: F1-5 reports self-correction and a replicated inner-crowd effect [Marr:A].
- **What the sceptic found:** Does not stand (two sceptics); the evidence concerns efficacy, and independence would change line 65's objectivity.
- **What moving would touch:** scrutinizability, (RC), Episodes, (EK); X7, X10.
- **In the later text:** partly closed; supplied criticism recorded (later lines 280, 524, 584), independence not required.
- **Made from:** B-13, C-05.

#### T-03: Agreeing rivals stay underdetermined; hard-to-vary is no criterion

- **What the baseline does:** Line 47 refuses ranking, line 347 elegance, and line 409 makes hard-to-vary a containment over accounts.

Baseline line 705: "Underdetermination of an account by a contract is not a failure of the semantics to decide; it is the semantics reporting that the contract does not contain the distinction."

- **What the book or the research notes say instead:** D3-22 (report 11): indistinguishable rivals are bad explanations, Deutsch (2011) pp. 315 to 316; D1-7 (report 09): hard-to-vary marks good explanation, pp. 19 to 26; D4-2, D1-25: it extends to designs. One reader each. Against: Attack C (line 668); Pres can take a purpose question as a job.
- **What the sceptic found:** Deliberate limit (A-05); a different theory (A-13).
- **What moving would touch:** Derivation 2, Attacks A and C, Pres; X15.
- **In the later text:** open (later lines 437, 778).
- **Made from:** A-05, A-13, registrars A and C's lists.

#### T-04: Universality is kept apart from creating explanations

- **What the baseline does:** (U3) is independent of (EK); line 637 denies that recursion entails universality; (CT4) is a containment.

Baseline line 656: "A single originative act does not place its author in the universal class."

- **What the book or the research notes say instead:** D1-16, D1-17 (report 09): a person creates explanatory knowledge and is therefore a universal constructor, Deutsch (2011) pp. 56 to 60; D2-21, D2-12, D4-24, D4-31, D1-18 (reports 09 to 12). Against: readers mark these as definition, guess or speculation, and a person-like class is already the knowledge-creation class intersected with (U3).
- **What the sceptic found:** Deliberate limit.
- **What moving would touch:** (U1) to (U3), membership, (EK), (RC), (CT4).
- **In the later text:** open (later line 720).
- **Made from:** B-12, registrars B and C's lists.

#### T-05: Knowledge by selection is unnamed; creativity lives in construction

- **What the baseline does:** Line 53 excludes a knowledge predicate; selection is a separate provenance (line 99).

Baseline line 35: "Creativity lives in construction."

- **What the book or the research notes say instead:** D1-23 (report 09): knowledge is information that keeps itself embodied, Deutsch (2011) p. 78; D1-28, D4-6, D4-16: replicators, flowers, memes; D1-24, D3-8: criticism is selection, p. 210. Against: D2-20 (report 10) reports the book's caution that selection in a program need not create knowledge.
- **What the sceptic found:** Deliberate limit; expressible as selected representation at a lineage with (CT2).
- **What moving would touch:** line 53, Derivation 6, (EK), Lineages, Attack D.
- **In the later text:** open (later line 597).
- **Made from:** C-12, registrars B and C's lists.

#### T-06: Objectivity rests on physics and fidelity facts

- **What the baseline does:** Line 65 places objectivity in the physics and the fidelity facts.

Baseline line 89: "Whether a transport is faithful on a contract is independent of whether anyone accepts it."

- **What the book or the research notes say instead:** F1-10 (report 07), F2-2 (report 08): this takes the realist side of a contested debate in which objectivity may be inter-subjective [Marr:C]. Against: LA-22 and F2-1: the verified material favours only the weakest social claim [Marr:C].
- **What the sceptic found:** Not put to a sceptic as an entry; T-02's and T-07's sceptics cite it as a stated side.
- **What moving would touch:** Parts 0 and I, Lic (G-04), X12.
- **In the later text:** open; later line 101 adds social realism on the same side (audit 11, section 5).
- **Made from:** registrar C's list.

#### T-07: A received claim needs an independent reliability leaf

- **What the baseline does:** Line 502 sets the condition below; line 93 frees belief and action from receipts.

Baseline line 502: "is usable only together with a leaf for the source's reliability on claims of that kind, held independently of the received claim."

- **What the book or the research notes say instead:** F1-8 (report 07): Coady, Hardwig, Burge and Lackey dispute such checking [Marr:C]; D3-14 (report 11): explain why the source spoke, Deutsch (2011) pp. 236 to 237. Against: E1-15, F2-6 support a separate source judgement [Marr:A].
- **What the sceptic found:** Does not stand; a stated side, and another rule is a preference.
- **What moving would touch:** Receipts, (K2), (K3).
- **In the later text:** open (later line 538).
- **Made from:** C-17.

#### T-08: No tradition of criticism, loss of scrutinizability or grading

- **What the baseline does:** Scrutinizability holds or fails at a state; line 47 refuses measures of worth.

Baseline line 613: "when there is an owned, admitted continuation in which a description of"

- **What the book or the research notes say instead:** D1-12 (report 09): growth needs a tradition of criticism, without evidence, Deutsch (2011) pp. 12 to 13; D3-10, D3-18 (report 11): judge institutions by error removal (p. 352), errors that block correction (pp. 230 to 235); D4-16, D4-28 [Marr:C]. Against: F1-6: interaction can destroy information [Marr:A].
- **What the sceptic found:** Does not stand (two sceptics); loss is expressible by state, grading is worth.
- **What moving would touch:** scrutinizability, (RC), Episodes, Lineages.
- **In the later text:** partly closed; later lines 544 and 612 name correction mechanisms.
- **Made from:** B-14, C-14.

#### T-09: Error correction is not a condition on unbounded capacities

- **What the baseline does:** (CT1) and (RC) are outcome conditions; errors that spoil an output fail (CT1).

Baseline line 621: "(RC) asks for depth at every finite length, together with criticism and operative return"

- **What the book or the research notes say instead:** D2-14 (report 10): without error correction all processing is bounded, Deutsch (2011) pp. 140 to 142, an argument with empirical claims. Against: (T2) concerns model-target error, not internal processing.
- **What the sceptic found:** Does not stand; the condition follows from (CT1) or imports the book's mechanism thesis.
- **What moving would touch:** (CT1) to (CT4), (RC), (U1) to (U3).
- **In the later text:** open (later line 683).
- **Made from:** B-15.

#### T-10: A complete table, or a narrow rule of thumb, is an account

- **What the baseline does:** Line 339 and Attack A accept a complete response table; line 347 a coarse dependence.

Baseline line 664: "A table that encodes the response to every admitted change fails none and is an account, so it is not a counterexample"

- **What the book or the research notes say instead:** D1-5 (report 09): no purely predictive theory, Deutsch (2011) pp. 14 to 16; D2-11 (report 10): a rule outranks a list, p. 126; RV-16 (report 04): non-peer-reviewed sources [Marr:C]. Against: contract width and line 713 separate rule from list.
- **What the sceptic found:** Deliberate limit.
- **What moving would touch:** (E), Attack A, Derivations 3 and 9.
- **In the later text:** open (later line 366).
- **Made from:** A-06.

#### T-11: A stated scope may confine an explanation

- **What the baseline does:** Any restriction stated before failure is admitted; its appropriateness is a declared input (line 650).

Baseline line 198: "What makes a restriction appropriate to the question asked is a substantive, criticizable part of the claim; the semantics records the restriction and supplies no rule that certifies it."

- **What the book or the research notes say instead:** D1-10 (report 09): predictions cannot be confined to a chosen region, Deutsch (2011) pp. 27 to 28; PI-7 (report 03): readings stated fairness criteria. Against: E1-9, E2-6, F1-12, LA-19 find the text supported.
- **What the sceptic found:** Deliberate limit; the book's case is a modified candidate failing (F1).
- **What moving would touch:** scope, non-vacuity, Derivation 7; A13.
- **In the later text:** partly closed; later line 219 makes an unreasoned exclusion a defect.
- **Made from:** A-07.

#### T-12: Worth, beauty and better problems are declared inputs

- **What the baseline does:** Lines 47 and 561 take worth as input; (P) ranks nothing.

Baseline line 544: "Their declaration makes no claim that the aims are worth pursuing, and (P) does not rank alternatives."

- **What the book or the research notes say instead:** D2-9, D4-4, D3-11: value and beauty are objective, Deutsch (2011) pp. 120 to 123, p. 354; D4-25, D4-30 (report 12): growth passes to better problems, pp. 446 to 447; F2-8 [Marr:C]. Against: E2-7 gives no reason to order revisions [Marr:A].
- **What the sceptic found:** Does not stand; new questions are representable, and ranking is excluded on purpose.
- **What moving would touch:** (P), (EK), Derivations 5 and 7.
- **In the later text:** open (later line 595).
- **Made from:** C-19, registrar C's list.

#### T-13: Classing trained learners is left to application

- **What the baseline does:** It gives a criterion and, by line 49, classes no particular system.

Baseline line 244: "A learner that retains among candidate transports by a condition is a selection process, and what it retains is selected."

- **What the book or the research notes say instead:** RV-4 (report 04): six syntheses find gradient training unclassed and untested; RV-7: preselected primitives [Marr:A], a test case; RV-5 [Marr:C/A].
- **What the sceptic found:** Deliberate limit; line 240 covers preselected primitives.
- **What moving would touch:** Selected and Induced clauses, Derivations 3 and 4, Attack D; B8, C6.
- **In the later text:** open (later line 262).
- **Made from:** B-06.

#### T-14: Evidence for a construction witness is left to the physical module

- **What the baseline does:** Line 510 says what a witness identifies; line 238 places provenance in physics.

Baseline line 49: "It does not prove that any human, machine, institution or lineage belongs to the classes defined."

- **What the book or the research notes say instead:** F2-11 (report 08): retrospective reports are weak, think-aloud defended [Marr:A]; E2-11 (report 06) [Marr:C]; D2-17 (report 10): an explanation of a program could settle origin, Deutsch (2011) pp. 156 to 158. Against: Derivation 9.
- **What the sceptic found:** Deliberate limit; another sceptic judged the overlapping B-09 not to stand (line 502).
- **What moving would touch:** Build, (G), (EK); `ConstructionWitness`; X10.
- **In the later text:** open (later line 553).
- **Made from:** C-04 (with B-09).

#### T-15: Representation needs a directed history

- **What the baseline does:** Line 43 derives reference from matter plus a directed history.

Baseline line 279: "Representation is a classification by history, not a causal power:"

- **What the book or the research notes say instead:** D1-13 (report 09): truth as correspondence, Deutsch (2011) pp. 37 and 39; its reader finds the baseline goes beyond the book, so this tells weakly.
- **What the sceptic found:** Not put to a sceptic; registrar B lists it as stated and argued.
- **What moving would touch:** (R), directed provenance.
- **In the later text:** open; later lines 43 and 297 keep it (editor's reading).
- **Made from:** registrar B's list.

#### T-16: Grain and graded-information measures are declared

- **What the baseline does:** Grain is a declared index (line 652); a measure is a declared input (line 425).

Baseline line 652: "Grain indexes the part–whole level at which an organization is read."

- **What the book or the research notes say instead:** D2-2 (report 10): levels of emergence, Deutsch (2011) pp. 107 to 108; D2-23: a measure from physical structure, pp. 175 to 180. One reader each; D2-23 asks no change.
- **What the sceptic found:** Not put to a sceptic; registrar A lists it as stated.
- **What moving would touch:** declared indices, Part VII.
- **In the later text:** open; later lines 716 and 453 keep both (editor's reading).
- **Made from:** registrar A's list.

## 5. Already open in the ledger

- **A-01** → A4 (with A3, A10, C8). The readers add PI-14 (report 03; an auditor's argument that Account's conditions are not monotone in the solution sets, line 405, so verdicts reading unstated parts should be unsettled) and E1-2 (report 05; omission of implicit structure was the commonest error in two studies of machine-written models [Marr:A]), both support for A4's option 2. The sceptic notes lines 113 and 656 already require every relation.
- **A-02** → A2 and B1 (CFS-S01). The readers add CD-5's record that audits 05 and 07 disagree on whether the text already rejects the two cases, and E1-13's workshop-preprint illustration [Marr:A].
- **A-03** → A5, A6, A8 and B1. The readers add only CD-6's framing that "restates" is the baseline's own undefined term, which A8 already concedes; the evidence is 46 constructed cases and no proof.
- **A-08** → A3 (option 3) and X7. PI-9 shows that obligations, contract provenance and the mode were also filled by default, so A3's list of indices should widen; lines 35 and 246 already name the declarer.
- **A-09, B-11, B-19** → X9. The readers add E1-10 (report 05; several defensible, non-equivalent formalisations of one argument, no multi-expert agreement study [Marr:C]); E1-7 (no algorithm certifies a formalisation against intent [Marr:C], so any place for informal requirements has no mechanical check); and a placement option, listing the reconstruction at line 650 if X9 is taken up. B-11's second half (text-only inputs) is not a gap: the coupling of line 256 admits any inputs. Decide X9 once for all three.
- **A-11** → A11 (option 3) and B1 (CFS-S04). Audit 05 checked line 140 as written; the readers add only a request that one clause say holding means restricting the solutions.
- **A-19** → B1 (CFS-S06) and B4. CD-13 adds that the one-kind claim at line 769 is unexecuted (witnesses W1-05a and W1-05b pending); the end-cell silence is real, the factoring half weaker than stated.
- **B-01** → X8. The readers add that provenance (lines 279 and 664) is the only stated guard and that an analyst's fitted map is a declared transport (line 246); the sceptic corrects the attribution of RV-2's generalisation result to the original paper, not the reply, and of CD-15, which concerns authorship fields.
- **C-16** → X14. E1-3 (report 05) extends the concern to checkers with correlated errors and no shared source [Marr:A] (one study, one contested experiment), and D3-27 argues for never counting receipts.
- **C-18** → X7. CD-15 adds evidence that encoders' choices decide kernel verdicts, a harness matter; the supplier of D is already recorded at the level of the question (lines 186, 194, 530). A-04 (section 6) overlaps.

## 6. Candidates that did not stand

- **A-04** (who supplies the target and the checker): line 89 makes fidelity independent of acceptance, line 502 governs what a check is worth as a receipt, and line 246 makes a declared transport the modeller's assertion; the record field is X7 (see C-18).
- **A-12** (reach in several senses): at lines 315, 713 and 715 reach is the ordinary verb; the one theoretical use, line 409, is fixed by its formula. A wording tidy-up at most (section 7).
- **A-14** (token causation): active routes (line 480) and ProducedBy (line 544) give token attribution relative to declared contrasts; normal conditions enter at lines 200, 435 and 650.
- **A-16** (five question kinds exhaustive?): line 180 admits any operation on solutions and component structure, line 190 names kinds by type, and line 202 makes a criticism its own question; the closure is the IR's (A9).
- **A-17 and C-20** (a superseded account living on): assembled from line 652, (FS), (T2), (FC), Derivation 11 and line 351; at most a name is missing. One caveat: no limit over a family of contracts is stated.
- **A-18** (recoding assumes a held convention): line 472 is scoped to declared conventions; a conjectured convention is a transport with a provenance (lines 238 to 246), and line 510 settles reconstruction and newly prepared bindings.
- **B-03** (retention inside the boundary): line 244 makes an internal learner a selection process, and line 240 excludes histories with represented targets, so a represented evaluator leads to Constructed.
- **B-04** (mixed histories default to selected): misreads lines 240 and 559; line 242 names the critic; see G-05.
- **B-05** (provenance relative to grain): transports at different grains are different transports (lines 226, 268, 281), and a claim at a new index is a new claim (lines 474, 652); line 250 already places selection beneath construction.
- **B-07** (ownership in constructed provenance): provenance belongs to the transport (line 238) and received content keeps its source's history (lines 472, 510); the IR's boundary check is a code departure beside C6.
- **B-08** (author of a reading one party writes and another chooses): see G-02.
- **B-09** (evidence of a provenance): Part IX (line 502) supplies the evidential apparatus, line 510 the witness's content, and lines 49 and 607 place standards in the physical module; see T-14.
- **B-10** (no expectation for constructed transports): expectation is general (lines 218, 220), and a constructed transport's failure is a failure of fidelity (lines 252, 273, 359); the residue is wording beside B9.
- **B-16 and C-01** (a group as the system): lines 49, 530 and 591 allow any boundary, line 652 makes group and member claims different claims, and the Independence Thesis (F1-11) supports stating no relation; group attitudes are X13.
- **B-17** (admissible recognizer): read in place, admissible means meeting the condition just stated (lines 605, 637); the boundary decides authorship (lines 530, 591).
- **B-18** (a checker the system can edit): lines 63 and 240 never let retention stand for fidelity, and line 502 refuses supports produced toward the conclusion; record-keeping is X7 and X10 (7E).
- **C-06** (efficacy of an anticipated critic): ownership is one conjunct; completing an episode is fixed by lines 485, 488, 532 and 549 to 553.
- **C-07** (whoever wrote it against outside contributions): an installed routine runs as the system's own, while its carried contents keep their source's history (lines 472, 510) and fail (New).
- **C-09** (what (New) compares against): RepSet (line 508) holds deployable contents, not expressible ones; a transport to a new target is new unless recoded at grain (lines 514, 528); field judgement is worth (lines 47, 561).
- **C-10** ((New) with an unrecoverable repertoire): through the dependence order (line 654) and line 279, membership of the prior repertoire is unknown, so (New) is not defaulted; a matter of signposting.
- **C-11** (nontrivial binding construction): line 510 gives a positive condition and Derivation 10 (line 767) an instance; the difficulty is evidential, and padding is X4.

## 7. Minor points of wording

- Line 325 does not name infinite regress among circular dependences (D2-22); line 140 uses "masks" undefined (LA-8); line 327 assigns a relabelling-only contract to non-circular dependence while the kernel refutes it under non-vacuity (CD-12).
- Lines 71 and 439 treat a proof as an organization on a formal contract; the book treats proof as a physical computation (D2-24, D2-25; wording only).
- Derivation 5 (lines 727 to 731) could say it establishes representability only (E2-4, E2-12).
- "Reach" at line 713 is used in a sense different from line 409 (D1-11; A-12).
- Line 597 invites reading (CT4) as a definition of possibility, while line 600 states an inclusion (LA-17).
- "Induced" (lines 35, 244, 285) names what the book's usage reserves for a process it denies (D1-2, D4-23).
- The primitive layer's ports are persistent things (line 216), while number covers pulses and actions [Marr:A/I] (RV-13); capacities that may form only through a received symbol system [Marr:A] have no stated layer (F2-4).
- No notion of one idea held as variants across holders, or of a replicator (D1-28, D4-10, D2-10); the Selected clause needs no cumulative selection (D1-29).
- Line 607 does not mention forecasts that depend on knowledge not yet created (D4-29, D3-1); line 275 is silent on knowingly false models used in construction (F2-13).
- Line 502 has no notion of how probing a test was (F2-8); it never names its commitment on testimony (C-17's sceptic).
- Line 45 and line 218 may seem to clash on selected transports' expectations (D3-21); explanations in one field bearing on another are not discussed (D2-6).
- "Nontrivial use respect" (line 508), "connected to its inquiry" (line 532) and "operative deliberative rule" (line 490) are undefined.
- Line 605 does not say in so many words that recognizing a completion means accepting only completions (B-17's sceptic).
- A sentence could say that owning a running process does not change the provenance of the contents it carries (C-07), and that (New) is unsettled where the repertoire is unknown (C-10).
- "Violation" could also be used of constructed transports (B-10's sceptic, beside B9); no named relation ties a question to the repair that occasioned it (C-19's sceptic).
- A blend of two accounts is a new candidate (lines 394, 403, 405; D3-29).

## 8. What this register does not cover

- No completeness critic ran: no file of critic's entries, merges or splits existed, so nothing in this register was checked for what the registrars missed. Parts I, II, VI, VII, VIII and XV of the baseline have no standing entry of their own; Part VIII is touched only through (T2) in G-01, and Part XV only by the choice of theory T-01. Some of these Parts carry open ledger items instead (for example A4 and A11 on Part II, X15 and C9 on Part VI, X3 on Part VII).
- No owner-named gaps file existed, so no entry is in the owner's words.
- The register covers only the baseline. It does not audit the later text (audit 11, section 8, lists problems seen there), the kernel, the IR or the witnesses, except where a reader cited them.
- Readers did not re-open cited works; sceptics went one step back but ran no test, and no second sceptic checked a verdict.
- The book was read in four parts by four readers, each unchecked; the register does not judge whether the book is right.

## 9. The later text

Of the eight standing entries, the later text closes none, partly closes three (G-02, G-04, G-05) and leaves five open (G-01, G-03, G-06, G-07, G-08); it makes none worse. Among the choices of theory it partly moves on three (T-02, T-08, T-11) and repeats T-01's unjudged words in its new Attack F. Audit 11 (`semantics/audit/11_later_text_comparison.md`) gives the status of every registrar entry in its section 4 and the ledger decisions the later text takes in its sections 3 and 7. This register remains a register of gaps in the baseline; which text is the baseline is the owner's decision.

Candidates no registrar entered, which the editor does not add as gaps: the sceptic of C-11 notes that "binding" is not tied to a Part II term (ports, components, anchors); the sceptics of A-17 and C-20 note that no limit over a family of contracts is stated; and the sceptic of B-03 notes that H in line 240 is a set of edit-boundary pairs, which cannot represent anything (folded into G-05).
