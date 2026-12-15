---
title: "Construction side 01: what the canonical text says of how questions, conjectures and accounts are produced"
created: 2026-12-15
status: draft
method: "LLM-assisted. The canonical text (semantics/claude_fable_semantics.md, 883 lines) was read in full, once, in order, and two sections of the decision ledger were read (the owner's decisions from 2026-12-10 and the closing batch's list of what is open). No code, spec, test, research document or earlier audit was read, and nothing was run except text searches of the canonical text; every status in this report is therefore 'stated' or 'absent' from the text, and nothing here says whether anything is specified, built or shown to work. The repository owner has not reviewed this report."
sources:
  - semantics/claude_fable_semantics.md
  - semantics/spec/04_decision_brief.md (sections "Decisions the owner has taken (from 2026-12-10)" and "Closing batch: what is open after it")
  - .superpowers/audit/2026-12-15-construction-side/brief_common.md
  - .superpowers/audit/2026-12-15-construction-side/brief_a_text.md
layer: semantics (audit of the construction side; see ADR-0005)
---

# Construction side 01: what the canonical text says of how questions, conjectures and accounts are produced

## 1. What was read and what was not

The most important limit first: this report is about the canonical text only. It says what the text
states about construction. It does not say whether anything is specified, built or shown to work; readers
B and C cover that.

Read in full, in order: the canonical text, `semantics/claude_fable_semantics.md`, lines 1 to 883. In
`semantics/spec/04_decision_brief.md`, two sections: "Decisions the owner has taken (from 2026-12-10)"
(Decisions 1 to 6, ledger lines 551 to 723) and "Closing batch: what is open after it" (ledger lines 1574
to about 1615). A search command run to find those sections also printed three table rows that lie
outside them (ledger lines 791, 794 and 1469: rows R5.3 and R5.6 and ruling 3 of the closing batch). They
are used only where Decision 6's own reading points to them, and they are marked when used.

Searched in the canonical text, with `grep`: the words conjecture, heuristic, search, generate, propose
and guess. Results: "conjecture" or "conjectural" at lines 33, 37, 91, 584 and 843; "search" only in the
navigation header (line 17); "generated" only of artifacts, supports and supplies (lines 280, 536, 540,
584); "guessed" once (line 374); "propose" once, of a criticism's grounds (line 512). The words
"heuristic" and "search" (as a procedure) do not occur in the theory.

Not read: the first text, the later text, the specs under `semantics/spec/` other than the two ledger
sections, `semantics/research/`, the other audits, `src/fable_harness/`, the tests, the probe. No command
other than text search was run.

## 2. Findings

**F1. The text characterises construction only by what a finished history must contain, never by how a
candidate is produced.** Every construction-side predicate (Build, New, Attempt, Origin, the provenance
clause "Constructed", substantive question construction, the complete and the creative critical episode)
is a condition on a recorded history and the contents in it (lines 264, 553 to 584). None gives, requires
or excludes a procedure for producing a candidate. In Marr's terms the text gives a computational-level
characterisation of what counts as construction and no algorithmic one [Marr:C]. The text says so in its
own way: the two responses to a violation are told apart by witnesses, not by how they came about.

Canonical text line 797: "the semantics distinguishes them by their witnesses, not by their outcomes."

**F2. The only generating machinery the text defines belongs to selection, and selection is by
definition not construction.** The "Selected" clause has a population of candidate transports, a
variation operator μ, a finite history and a retention condition, and it counts a hill-climber as a
population present one member at a time (line 260). But a selected transport has no represented target
and no criticism in its history (line 272), and the construction response is distinguished from the
selection response not by adding structure but by a represented target open to criticism:

Canonical text line 325: "What distinguishes it is not that it adds structure, which selection can also do, but that its target is represented and open to criticism."

So variation, population and retention, the parts a generator would use, are stated for selection only.
The "Constructed" clause (line 264) has no variation operator, no population and no search: it requires
an episode whose construction witness prepares the transport, and a represented target carried to a
process other than the one that exploits it, "in particular to a critic".

**F3. Choosing among candidates one did not prepare is not construction, and a candidate no named
process prepared is accidental.** This is the passage that bears most directly on a "proposer plus
critic" design.

Canonical text line 270: "A choice or retention of a transport by a participant or process that represents it, among candidates that the chooser did not prepare, prepares nothing, however critical the choice"

The chosen transport keeps the provenance its preparation gave it; the choice is recorded as an
evaluation; and "a transport that no process these clauses name prepared is accidental" (line 270). For
contracts the same rule is stated at line 209. For lineages it is spelled out (line 610): retention by
represented criticism is not selection at the lineage, prepares nothing, and a practice whose retained
variants were prepared by no process the clauses name is accidental:

Canonical text line 610: "a practice whose retained variants no process that Part IV's clauses name prepared, as when they arose by unintended variation"

An accidental transport makes nothing represent (lines 270, 311).

**F4. The text does not settle whether an unrepresenting generator and a representing critic, inside one
episode and one boundary, together construct.** Line 264 allows the represented target to be held by a
process "other than the one that exploits it, in particular to a critic", which reads as if a critic in
the episode could supply what the generator lacks. Line 270 says that a process that chooses among
candidates it did not prepare prepares nothing. The text does not define "prepare", does not say whether
two processes of one system count as one preparer, and does not say whether the generating process's
output, taken with a critic's later choice, is a construction witness in the sense of Build (line 553:
a subhistory owned by the system that "prepares a represented organization", "contains a nontrivial
binding construction" and is not a composition of content-preserving transfers). This is the pivotal
open point for T1. It is my reading of two passages side by side; the text does not state the conflict.

**F5. Question-finding is represented only once a question is fully formed; the finding of an open
question is expressly not claimed.**

Canonical text line 35: "a question whose constraints are still open is not represented as a content, and its finding is not claimed"

Derivation 5 (lines 799 to 805) repeats this. Its proof is an encoding: a contract with its query, target
coupling and obligations is given ports, components and admitted edits, so that it is an organization
and can be the content c of (G). It is a representability theorem. It contains no procedure for finding
a question and shows no question being found; its conclusion is conditional ("provided that the
construction is substantively question-changing ... and the other conjuncts hold", line 801). The
early phase of inquiry, a puzzle whose contract and query are not yet fixed, lies outside the text.

**F6. The worked constructions are the author's, built to show that definitions can be met; none is
constructed by a reasoner in the text's sense.** Part VII "Exact constructions" (lines 441 to 471) gives
the shadow, the two balances, the obstruction invariant, eliminative explanation, the odd-order
skew-symmetric matrices and constitutive rules. Each is stipulated ("Stipulate", line 445) and checked
against (E); no episode, owner, witness or newness is assigned to any of them. Derivation 10 (lines 833
to 847) is the one place where a reasoner's construction is modelled, and it is conditional throughout
("If \(S_1\) and \(r\) were built by a subhistory ...", line 843). It states what S1 is, not how a system
arrives at S1 from the surprise. The text says what the derivation is for:

Canonical text line 847: "This episode is a relative-consistency witness for the class. It is not a claim that any actual infant, animal, or program has been shown to instantiate it."

The closing batch lists Derivation 10 as still carrying a fault of wording (the hypothesis on the
repertoire at line 843) and as not stating the states at which repair and deployment are read (ledger,
"Closing batch: what is open after it").

**F7. Conjecture needs no justification and its origin is not described.**

Canonical text line 91: "An idea may be entertained without justification."

Constructed correspondences are those "produced by an episode of conjecture and criticism" (line 33).
The conjectural objection is one of four parts of a complete critical episode (line 584). In Derivation 10
the conjectural objection is a criticism of the old model ("no predictor from earlier occupancy fits both
runs", line 843), not the conjecture of the new model. Nowhere does the text say where a conjecture comes
from, how variants of it are produced, how a search space is bounded, or how a candidate is chosen for
trial. (E) "does not exclude a true mechanism guessed for bad reasons" and assesses the reasons elsewhere
(line 374). The text declines to supply a merit function, a probability of truth or a ranking (line 45),
which are what a selector among conjectures would ordinarily use; where a claim needs one, it is a
declared input (line 712).

**F8. "Origin" in the text means an originative act, not a source of conjectures.** (G) at line 576 is the
conjunction Attempt ∧ New ∧ Build. Attempt (line 574) needs only that an active route carry c to a
candidate for p or to the answer a candidate gives; it does not need the candidate to be an account.
So an origin can be a failed conjecture. Fidelity enters the construction side only in (EK) (lines 601
to 608), which adds Account, Repair, Deploy and ProducesVia. The construction side and the verifying
conditions of Part V are therefore deliberately decoupled until knowledge is claimed.

**F9. Newness is newness to the reasoner, relative to what it could deploy before the episode, and no one
judges it except through stated inputs.** (New) at lines 559 to 563 reads the repertoire RepSet before e,
the union of what the system could deploy at earlier states, up to a structure-preserving recoding at the
content's grain (≡_ℓ, Derivation 8). It is not novelty to a community or to history. The repertoire reads
Deployment (line 549), which reads a use task and the judgment that a representation is integrated into
problem-directed activity; so a verdict of newness reads those inputs for every prior content and is
unsettled where one is missing (line 563). A notation that makes known content tractable is not new at the
content's grain but can be new, and originative, at the carrier's grain (line 563). Deployment is read at
the declared participant setting, so content deployed earlier only with outside help is not in the
repertoire in a setting without that help (line 551).

**F10. A creative critical episode is defined; the owner's Decision 6 settles that it includes a complete
critical episode and adds one qualification the text does not carry.** Line 584 defines a complete critical
episode (a recognized difficulty, a target available before its criticism, a conjectural objection, a
content-sensitive response), with the recognized difficulty a criticizable judgment and a declared input.
A creative critical episode is a complete critical episode of s whose change is Δ and which contains an
instance of (G) within the episode, connected to its inquiry by having its content in Result(Δ). What must
be new is the content c of that instance, new relative to the reasoner's prior repertoire (F9). Who judges:
the predicates are derived, but three of their inputs are stated judgments (recognized difficulty,
integration into problem-directed activity, and for (EK) non-restatement), and closing the episode is a
decision:

Canonical text line 584: "Closing an episode is a decision, not a proof."

Decision 6 (ledger, 2026-12-15) chose "yes": a creative critical episode is a complete critical episode.
The owner added that it "should be relative to what the LLM already knows and can verify externally".
The ledger's reading is that "relative to what the LLM already knows" is what (New) already says, and that
"can verify externally" is not in the newness clause; ruling 3 of the closing batch (ledger line 1469,
outside my two sections) added no condition. In the canonical text the nearest passages are the
recognizer of a usable task, which must not presuppose the capability attributed (line 664), the rule that
a capability shown only with an external prompt, tool or critic belongs to that setting (line 551), and
the receipt rules of Part IX (lines 536 to 542). None of them is a condition on a creative critical
episode. Decision 6 also presupposes that "what the LLM already knows" can be read as a repertoire; the
text reads the repertoire through deployment, and says nothing about how it would be enumerated.

**F11. Construction is owned within a declared boundary, and a self-anticipated critic counts as the
system's own.**

Canonical text line 580: "A critic the system anticipates or imagines is a process inside its boundary, so construction by anticipating criticism is owned."

Outside work stays outside: a diagnosis, a decisive question or an instruction about what to read
remains an outside contribution however it is executed (lines 276 and 580); a final presenter does not
inherit ownership (line 582); help is recorded rather than treated as self-generated (line 584).

**F12. The text allows construction from nothing observed, but does not define the problem it starts
from.**

Canonical text line 555: "A first representation may be constructed from an available problem without prior observation of what it represents."

The same permission is in Part 0 (line 67) and is used for contracts (line 572). But the text says, of
problem-directed activity:

Canonical text line 549: "the semantics defines no notion of a problem"

So "an available problem", which construction may start from, is not an organization, a question or a
declared input of the text. A machine could not check that a construction started from one.

**F13. Several terms on which Build rests are not fixed.** Build (line 553) reads "prepares", "a
represented organization", "explanatory use", "a nontrivial binding construction", "relevant to that use"
and "not a composition of content-preserving transfers". Of these, "represented" is fixed (carried as input
to a process other than the one that exploits it, lines 264 and 508), and content-preserving recoding is
fixed by Derivation 8. "Binding" and "nontrivial" are fixed only by a negative case and a sufficient case:

Canonical text line 555: "is not by itself a nontrivial binding construction; a binding is constructed when the episode prepares one the format did not already supply."

Reconstruction and relay are told apart by a behavioural test (line 555): reconstruction responds to
changes of the source's constraints as the source does, including at changes the message did not encode;
relay factors through the content received. The dependence order says Build depends on "histories and
(E)" (line 718), but the definition at line 553 does not say where (E) is read. I could not find that
link in the text; it may be meant through "explanatory use".

**F14. Substantive question construction is exact relative to a set of candidates the text does not
name.** Lines 565 to 572 require, against every prior contract in the repertoire, a local difference and
an edit that removes exactly it, and four clauses of which one must hold. The test is then made exact:

Canonical text line 572: "Removing a difference meets a clause only when it changes which candidates satisfy (F1), (F2) and (A) for the question"

An inert addition is defined precisely (line 572). But "which candidates" ranges over candidates in
general ("the candidates decide each case"), not over a declared set, while Part VI assesses only written
supports:

Canonical text line 419: "the supports assessed are the ones actually written, not a support someone could write in their place."

So the construction-side test quantifies over possible candidates and the verifying side over written
ones. A machine check of substantiveness would need a declared candidate set or map class, which the
text does not require here (it requires a declared map class for claims that range over transports,
line 248; whether that covers this quantifier is not said).

**F15. Capability, recursion and universality concern the organization that enables inquiry, not the
discovery.**

Canonical text line 656: "A first discovery is not a repeatable task; retention is applied to the inquiry-enabling organization."

Scrutinizability (line 675) and recursive capacity (line 680) require an owned continuation in which any
aspect, contracts and transports included, becomes a represented target and can be criticized with
operative return. Universality of conjecture, (U2) at line 693, asks that every coherently posed
advanceable challenge be advanceable under some enabling condition the system can use (line 699). These
state what a universal constructor of explanations must be able to do; they give no procedure. On formats:

Canonical text line 683: "It gives depth only if that place accepts the format's own outputs, or if the system can write targets into an external notation and read them back."

**F16. Social and distributed production is a matter of recording, not of a different mechanism.** Part IV
(lines 274 to 284) and Part X (lines 580 to 584) require the history to record which contributor supplied
which carrier, binding, criticism or evaluation, and under what boundary. Agreement among artifacts of one
process is not independent evidence (line 280). Nothing in these passages describes how a group produces a
candidate; they say how its production is credited.

**F17. Where the construction passages pull against each other or against Part V.** Besides F4 (prepare
versus choose), F13 (Build and (E)) and F14 (possible versus written candidates):

- (a) Line 35 promises that "the semantics represents both" the finding and the answering of a question,
  and calls finding "a creative act on the same footing as answering one"; Derivation 5 and line 35 itself
  then exclude every question whose constraints are still open. On the text's own terms the two are on the
  same footing only after the question is fixed.
- (b) Derivation 11 says "accounts can be built in stages" (line 882), but only fidelity composes; question
  fidelity, non-circular dependence and non-vacuity are "checked for each candidate" (line 882). Staged
  construction does not inherit being an account.
- (c) Newness needs the full prior repertoire with its deployment inputs (F9), while every Part V condition
  reads only the candidate, its transport and its contract. A verifier can be closed over supplied data; a
  newness check cannot, unless the repertoire is supplied as data, which the text does not make a declared
  input (it reads it through Deploy).
- (d) Derivation 9 (line 831) bars inferring an account from outputs and adds that "The same holds for
  attribution from emitted text". Construction, ownership and provenance are read from histories, so a
  system's emitted text alone cannot establish that it constructed anything. This does not conflict with
  Part V; it limits what evidence a construction claim can rest on.
- (e) Normal conditions of a constructed transport are "the scope stated in its construction" (line 282),
  fixed before failure, which matches Part III's ban on narrowing after failure (line 213). I found no
  conflict here.

## 3. Inventory

All statuses are about the canonical text. "Absent" means absent from the canonical text; no other file
was searched.

| Item | Status | Evidence | What it limits |
|---|---|---|---|
| Constructed provenance, Con(t;h,e) | stated (definition) | line 264; directed form line 293 | Construction needs an episode, a witness and a represented target held by a process other than the exploiter; no procedure |
| Selected provenance: population, variation operator, retention | stated (definition) | line 260; physical form line 668 | The only generating machinery in the text; its products are selected, never constructed (line 272) |
| Induced provenance, builder N | stated (definition) | line 266 | A builder's outputs take its provenance; whether a given generator is a builder is not decided by the text |
| Choice among candidates one did not prepare | stated (condition) | lines 209, 270, 610 | A critic that only chooses prepares nothing; unprepared candidates are accidental |
| Selection response versus construction response | stated (definition) | line 325; Derivation 4 consequence line 797 | Only the construction response can be originative |
| Constructed contract; finding a question requires it | stated (definition) | line 207 | A claim of question-finding needs a constructed contract with its witness |
| Question-finding | stated (definition via (G); theorem Derivation 5) | lines 35, 578, 799 to 805 | Only for a question whose contract and query are fixed |
| Open question, constraints not fixed | stated (explicit non-claim) | lines 35, 801 | Not represented; its finding not claimed |
| Substantive question construction; inert addition | stated (condition) | lines 565 to 572 | Exact relative to a candidate set the text does not name (F14) |
| Build, construction witness | stated (definition) | line 553 | "Prepares", "nontrivial binding", "explanatory use" not fixed (F13) |
| Reconstruction versus relay | stated (definition) | line 555 | Behavioural test at changes the message did not encode |
| Construction from an available problem | stated (remark) | lines 67, 555, 572 | "Problem" undefined (line 549) |
| Newness (New) | stated (definition) | lines 559 to 563 | Relative to the reasoner's prior deployable repertoire; unsettled where a deployment input is missing |
| Attempt | stated (definition) | line 574 | Needs a candidate, not an account |
| Origin (G) | stated (definition) | line 576 | Attempt, New and Build; an origin need not succeed |
| Ownership | stated (definition) | lines 580 to 582 | Boundary decides; outside diagnoses and questions stay outside |
| Complete critical episode | stated (definition, with declared judgment) | line 584 | Recognized difficulty is a stated judgment |
| Creative critical episode | stated (definition); owner's Decision 6 | line 584; ledger Decision 6 | Must be a complete episode containing an instance of (G) whose content is in Result(Δ) |
| "Can verify externally" (Decision 6) | absent (no condition in the text) | ledger Decision 6 and ruling 3; nearest text lines 551, 664 | Open until the owner says whether a condition is meant |
| Created explanatory knowledge (EK) | stated (definition) | lines 601 to 608 | The first point at which the construction side reads (E) |
| Signal with a target opening an episode | stated (remark) | line 516 | An adverse signal opens an episode before it is a criticism |
| Reason production, evaluation, use | stated (definition) | lines 520 to 526 | Use needs dependence through the represented connection |
| Scrutinizability, recursive capacity (RC) | stated (definition) | lines 675 to 683 | Depth needs a format that accepts its own outputs or an external notation |
| Universality of conjecture (U2), achievement CanAdv | stated (definition) | lines 656, 693, 699 | Capability is of the inquiry-enabling organization, not of a discovery |
| Notation new at the carrier's grain | stated (remark) | line 563 | A tractability gain is not new content at the content's grain |
| Staged building of accounts | stated (theorem consequence, Derivation 11) | line 882 | Only fidelity composes |
| Derivation 10, two-layer episode | stated (worked construction, conditional) | lines 833 to 847 | Relative-consistency witness only; how S1 is reached is not stated |
| Part VII exact constructions | stated (worked constructions by the author) | lines 441 to 471 | Show definitions can be met; no episode or newness |
| Merit function, probability of truth, ranking | stated (explicit non-claim; declared input) | lines 45, 712 | No built-in selector among conjectures |
| Worth of a found question | stated (remark; normative relation) | lines 614, 805 | Finding says nothing about worth |
| Procedure for producing a conjecture (origin, variation, search, selection for construction) | absent | whole canonical text; word search in section 1 | Nothing on the conjecture side can be executed from the text alone |
| Definition of "problem" | absent (expressly) | line 549 | Construction "from an available problem" cannot be checked |

## 4. What this report does not show

- It does not show whether any item is specified, built or shown to work. I read no spec beyond two ledger
  sections, no code and no test, and ran nothing but text searches.
- It does not check the mathematics of Derivations 5, 7 and 10; it reports what they claim and assume.
- It does not compare the canonical text with the first or the later text, so it cannot say what the
  revision changed on the construction side.
- F4, F13 (the link from Build to (E)) and F17(a) and (c) are my readings of passages side by side. The
  text does not state those tensions; another reader may resolve them.
- It does not use the literature; the text cites none on this side, and I searched none.

## 5. Bearing on a specification of the conjecture side

**What could be reused as it is.** The checking side of construction is largely there: the record a
construction claim must produce (episode, witness, boundary, owner, represented target, active route), the
predicates that judge the record ((New), Attempt, (G), the complete and the creative critical episode,
(EK)), the exact test against inert or relabelled questions (line 572), the reconstruction/relay test
(line 555), the rule that choosing is not preparing (line 270), and the contract-as-organization encoding
of Derivation 5. A conjecture-side spec could take these as its acceptance conditions: what a produced
candidate and its history must show.

**What would have to change or be fixed.** For a machine to check a construction claim, the text would
need: a fixed sense of "prepare" and of "nontrivial binding" (F13); a ruling on F4 (does a critic in the
episode make a generator's output constructed, or does line 270 govern); a named candidate set or map
class for the substantiveness test (F14); a way to supply the prior repertoire as data, with its
deployment inputs (F9, F17(c)); and a stated link from Build to (E) (F13).

**What is missing.** Any procedure for producing a candidate (F1, F2, F7); any treatment of a question
whose constraints are still open (F5); any notion of a problem (F12); any selector among conjectures other
than declared inputs or the normative relation (F7). The text does not forbid any procedure, so these are
gaps to be filled, not conflicts.

**T1 (a language model cannot be used as a blind proposer).** For: the text gives a blind proposer no
creative standing by itself. Blind variation retained by an unrepresented condition is selection
(lines 260, 272), and selection is never originative (line 325); a representing critic that only chooses
among candidates it did not prepare prepares nothing, and candidates no named process prepared are
accidental (lines 270, 610). Emitted text cannot establish construction (line 831). Against: the text does
not forbid any proposer. Line 264 lets the represented target be held by a process other than the one
that exploits it, "in particular to a critic", so a generator plus critic inside one boundary may jointly
meet the Constructed clause; whether it does turns on the undefined "prepare" (F4). A proposer inside the
boundary is the system's own "whoever wrote it" (line 580); a proposer outside is an outside contribution,
which is permitted and only credited to the setting (lines 551, 580). And the text cannot classify a
language model's generation at all without a recoverable history (line 311). So the text does not
establish T1; it establishes that a proposer's outputs carry whatever provenance their preparation had, and
that a critic's choice adds none.

**T2 (creativity left to the machine, which may need to organise itself).** For: (G) and (EK) attribute
origin only to owned subhistories (line 553, 580); help from outside is credited to the setting, not to
the system (line 551); recursive capacity asks for owned continuations in which the system's own
contracts, transports, methods and attention policy become targets with operative return (lines 93, 675
to 683); capability is retained at the inquiry-enabling organization (line 656). These are close to a
demand that the machine organise its own inquiry. Against: the text requires none of this for a creative
critical episode or for (EK) beyond ownership of the constructing subhistory; Decision 1 records that a
single reasoner may construct alone and that help need only be recorded; and an anticipated critic counts
as owned (line 580), so self-organisation is allowed, not required. The text says nothing on whether the
machine "may require" to organise itself; it says what must be owned for credit.

**T3 (a symbolic dictionary that is not quite mathematics and can do what a conjecturer does).** My
material bears on it only partly. For: the text's objects are organizations, contracts and transports,
which are already a symbolic, typed vocabulary with admitted edits, and Derivation 5 shows that a question
can be such an object; a format whose content place accepts its own outputs gives depth (line 683); a new
notation can be an originative construction at the carrier's grain (line 563). Against: filling the slots
of a format is "not by itself a nontrivial binding construction" (line 555), so a dictionary that only
fills its own slots does not construct; and a recoding that preserves content does not preserve
tractability (line 500), so the value of a dictionary would be a resource claim with its own index, not a
semantic one. The text says nothing on whether a conjecturer needs a dictionary, or on what "not quite
mathematics" would be.

## 6. Questions only the owner can answer

1. When a generator that does not hold the target proposes and a critic in the same episode and boundary
   chooses, is the result constructed (line 264) or does the critic's choice prepare nothing (line 270)?
   Options: constructed when the critic holds the target; constructed only when the generator itself holds
   it; decided by a new definition of "prepare".
2. Should the text represent the finding of a question whose constraints are still open (line 35)?
   Options: keep it outside, as now; add a notion of a partly fixed question; leave it to a spec of the
   conjecture side outside the text.
3. Does "can verify externally" in Decision 6 add a condition? Options: no, as ruling 3 reads it; a
   condition on the creative critical episode; a condition on the objection or the response only.
4. Over which candidates does the substantiveness test of line 572 range? Options: all candidates under the
   declared map class; a declared candidate set; the candidates actually written, as Part VI does.
5. Should the prior repertoire that (New) reads be a declared input, so that a newness verdict can be
   checked from supplied data? Options: yes; no, it is read through deployment as now (row R5.6, outside my
   sections, records that a declared-input option was not taken).
6. Should "problem" be defined, given that construction may start from "an available problem"? Options:
   keep it in its ordinary sense; make it a declared input; define it as a question with open constraints.
7. Should the text say anything about how conjectures are produced, or should that stay wholly in a
   harness spec? Options: text silent, as now; a non-binding remark; a defined class of proposal processes.
