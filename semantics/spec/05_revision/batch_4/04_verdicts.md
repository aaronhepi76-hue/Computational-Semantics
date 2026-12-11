---
title: "CFS revision, batch 4 (the reasoner): the sceptic's verdicts on the amendments"
created: 2026-12-11
status: draft
method: "LLM-assisted. One fresh research agent built the candidate draft from the amendments, tried to find a counterexample to every derivation and attack the batch touches, checked every changed clause against the unchanged text, and checked that each amendment does what its finding and the recorded answer say and no more. An amendment the sceptic could not confirm does not stand. The sceptic did not run the kernel, the harness, the test suite or the earlier batches' scripts, did not search candidate universes beyond one port of two values per organization, and read the research notes only through the stock-take reports. No second sceptic checked a verdict, except in the re-check that the last section records if there was a repair round. The repository owner has not reviewed it. After one repair round a second sceptic re-checked the faulted amendments once; section 9 records the result."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
amendments: "semantics/spec/05_revision/batch_4/03_amendments.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 4 (the reasoner): the sceptic's verdicts on the amendments

This file judges the 58 amendments of batch 4 (`03_amendments.md`, amendments 4.01 to 4.58) and the derivations and attacks they touch; nothing here is approved, and the owner has reviewed none of it.

Terms. "The draft" is the candidate draft the sceptic built, `.superpowers/audit/2026-12-10-revision/revision/batch_4/candidate_sceptic/cfs_revision_draft.md`; because every amendment of this batch replaces a paragraph, its line numbers are those of the draft before the batch. "Later line N" is line N of the later text. "The analysis" is `01_analysis.md`. "The drafter's file" is `03_amendments.md`. A "candidate" is an explanatory candidate of Part V; "inert" is the word amendment 4.23 defines at draft line 572.

## 1. What was checked and what was not

The build succeeded: the script applied 162 amendments (batches 1 to 4) to the later text, 870 lines in and 873 out, with no refusal. I read the later text's Parts 0 to XVI as they stand in the draft, every paragraph of the draft that an amendment of batch 4 changed, the amendments file in full, the analysis in full (sections 3 to 5 closely), the audit verdicts on A-04, C-01 and C-02, and the stock-take reports 06, 07 and 08 at the findings named below. I checked the book only at the pages quoted.

I re-derived Derivations 5 and 6, the substantive test of Part X with its inertness clause, Attacks A, E and F, the closing paragraph of Derivation 10, the provenance clauses of Part IV with the lineage paragraph, and the completion rule over the inputs this batch declares, before reading the drafter's section 4. I ran the drafter's two scripts (`b4d_inert_prior_amended.py`, `b4d_reasoner_amended.py`); both exit 0. I wrote two scripts:

- `scripts/sceptic/sk_b4_inert_cases.py`: a complete enumeration over a universe of one target port and one model port of two values each, with one or two model edits and boundaries and every model relation, testing the inertness characterization of draft line 572. It finds two counterexamples (claims 1 and 3, proofs by example) and two controls (claims 2 and 4, evidence on that universe only). It runs in well under a second.
- `scripts/sceptic/sk_b4_text_checks.py`: textual checks on the draft (the completeness of the list at draft line 712, draft line 538 against draft line 540, draft line 742 against draft line 582) and a finite model of the completion rule for the institutional record of draft line 612.

Not checked: Derivation 11 and the Parts that batches 1 to 3 repaired, except where an amended paragraph reads them; the kernel; batch 3's episode scripts; the research notes themselves; and any universe larger than the one above.

## 2. Verdicts on the amendments

| Amendment | Verdict | Reason in one sentence |
|---|---|---|
| 4.01 | stands | Part 0 now names its contrast class as Derivation 5 does. |
| 4.02 | stands | The quantity goes and the sentence says what Derivation 5's consequence says. |
| 4.03 | stands | The role paragraph gives the same verdicts without the word "settled". |
| 4.04 | stands with correction | A setting factor may be a port, but only components can be declared background, so a port factor held fixed has no way to be marked. |
| 4.05 | stands | The collective knower is pointed at a system under a group boundary, and nothing else changes. |
| 4.06 | stands | A bare chooser of a contract gives it no provenance, as the answer recorded for R4.3 says. |
| 4.07 | stands | The Induced clause's learner now meets the Selected clause's condition that nobody represents the candidates or the condition. |
| 4.08 | stands | A represented choice among candidates the chooser did not prepare gives no provenance, and the reach ruling 2 asks for is stated. |
| 4.09 | stands | "Cause" is replaced by the active route and use of Part IX. |
| 4.10 | stands | The restatement judgment is a declared input, reached by the completion rule, and a positive verdict must state it. |
| 4.11 | stands | The Leibniz example states the judgment with a ground. |
| 4.12 | stands | An informal requirement is pointed at the rule of draft line 542. |
| 4.13 | stands with correction | The cross-reference introduces "the parts of the response that take those roles", which nothing defines. |
| 4.14 | stands | "Until" goes, so reason use and ownership no longer conflict. |
| 4.15 | stands | The four names of (K2) are declared inputs. |
| 4.16 | stands | A license may come from the system's own practice or from the declared setting. |
| 4.17 | stands | Independence is read at the declared relation's grain. |
| 4.18 | stands with correction | "Shared origin changes no verdict" is contradicted by draft line 538, where the usability of a received leaf reads independence. |
| 4.19 | stands | Two loose terms are pointed at a history event and an organization. |
| 4.20 | stands with correction | It leaves Deploy with a conjunct that is neither defined, an index nor a declared input, so Derivation 6 as stated is false and the text does not say so where the claim is made. |
| 4.21 | stands | Deployment, the repertoire and (New) are read at the claim's setting, as the answer recorded for R4.6 says. |
| 4.22 | stands | The witness is required against every prior contract in the repertoire before the episode. |
| 4.23 | does not stand | Its characterization of inert pairs is refuted twice: a no-op pair at a boundary whose unedited pair is not in the contract, and a renamed duplicate under a query that reads the pair, are both called inert and are not. |
| 4.24 | stands | "Does work" is pointed at the substantive test. |
| 4.25 | stands | The boundary decides ownership; the setting records conditions. |
| 4.26 | stands | "Owning the understanding" is pointed at deployment. |
| 4.27 | stands with correction | ProducesVia asks only that the route pass through the carrier, not that it run through the carrier's representation of c, which is looser than the option's "through deployment of the account". |
| 4.28 | stands | Designers and critics are held to one condition, the two-boundary reading is stated, and an outside designer is not in the selection history. |
| 4.29 | stands with correction | It states the practice's provenance only where nothing prepared the variants, and leaves unsaid what the practice is at the lineage when a process of Part IV's kinds prepared them without a witnessed episode. |
| 4.30 | stands | The collective subject is pointed at a system under an institutional boundary. |
| 4.31 | does not stand | Its "unsettled" clause can never apply, because (EK) reads no part of the record and a stated record is not a missing input, so C-06's own case (an institution meeting (EK) with no responsibility organization) still has two readings. |
| 4.32 | stands with correction | "Only by an owned retained realization" is narrower than Owned capability, which also admits an owned finite construction of one. |
| 4.33 | stands | A supplied recognizer is the system's own only inside the boundary. |
| 4.34 | stands | Enable is defined from usability; usability takes no enabling condition as an argument, which is a nit. |
| 4.35 | stands | Executions are placed among the physical module's admitted processes. |
| 4.36 | stands | The judgment is listed. |
| 4.37 | stands | The four standing inputs are listed. |
| 4.38 | stands with correction | The listed record has no verdict that reads it until 4.31 is repaired; its entry must follow whatever the repaired 4.31 makes the record. |
| 4.39 | does not stand | The list it calls complete omits declared inputs that the text names elsewhere: the declared use task of Deploy, the declared contrasts of an active route, and the probability or measure of worth of draft line 45. |
| 4.40 | stands | The sketch sentence is a conditional that claims only what Derivation 11 proves. |
| 4.41 | stands | (E) depends on the judgment. |
| 4.42 | stands | (K2), Result and ProducesVia are placed. |
| 4.43 | stands | Deploy depends on the declared setting. |
| 4.44 | stands | The witness depends on every prior contract, and so on Deploy. |
| 4.45 | stands | The substantive test depends on (F1), (F2) and (A). |
| 4.46 | stands | Enable is placed. |
| 4.47 | stands | The collective candidate is pointed at a group under a group boundary. |
| 4.48 | stands | Attack E's padding is the inert addition by definition, which does not rest on 4.23's faulty characterization. |
| 4.49 | stands with correction | It misstates draft line 582: a final presenter "does not inherit ownership of every contribution", not "inherits no contribution". |
| 4.50 | stands | Derivation 5's claim is limited to fixed contracts and queries. |
| 4.51 | stands with correction | "As every representation claim does" is false where a claim omits its class, which draft line 248 makes a missing input; the proof must say the representation declares them. |
| 4.52 | stands | The proof's witness is against every prior contract. |
| 4.53 | stands with correction | Its example of an inert pair, "the target's relations are those of the unedited pair", has the same fault as 4.23. |
| 4.54 | stands | Derivation 10 states the judgment with a ground; the ground omits the initial-state components, a nit. |
| 4.55 | stands | The step to (EK) states its hypotheses; the letter o names the carrier here and the obligation in (EK), a nit. |
| 4.56 | stands | The table's verdict is conditional on the stated judgment. |
| 4.57 | stands | The balances' verdict is conditional on the stated judgment. |
| 4.58 | stands | Attack A's table is an account only with the judgment stated. |

### 4.01: stands

Checked: old and new differ only in "in which questions are inputs" becoming "that takes questions only as inputs" (draft line 35), the wording of Derivation 5's consequence (draft line 805). Reason: closes C-14's first part; no verdict reads Part 0.

### 4.02: stands

Checked: draft line 35 against draft line 805, which says finding the right question is a creative act on the same footing as answering one. Reason: carries out R4.13, option A, and removes the one quantity Part 0's refusal of measures (draft line 45) excludes.

### 4.03: stands

Checked: under the old wording a role was settled when every way of settling its unknown parts gave one verdict; each such way gives hold or fail, so "holds where every way makes it hold, fails where every way makes it fail, unknown otherwise" gives the same three verdicts. I searched the draft for "settled": the other uses (draft lines 180, 366, 413, 714, 779) are ordinary or the completion rule's. Reason: W4.2 is carried out and no verdict moves.

### 4.04: stands with correction

Checked: the new sentence makes a factor said to matter "a component or port of the target", and a factor held fixed "declared background of \(D\)". Declared background is a set of components:

Draft line 127: "partitions a declared set of background components"

Draft line 197: "a factor held fixed is declared background of \(D\) (Part II)"

So a factor that is a port, held fixed, has no way to be marked as the sentence requires. The rest carries out R4.1, option A, including the marking role the option gives \(\zeta_p\) and the declared index where the setting is outside the target. Reason: one sentence cannot be met for a port factor.

What a correct amendment must do: say how a port factor held fixed is marked, for example that its assigning component is declared background, or that the factor is held by a boundary condition of the contract; or restrict the sentence to component factors.

### 4.05: stands

Checked: the sentence still only denies; the gloss names the one notion of a group the text has (draft line 652). Reason: wording only, as W4.7 describes.

### 4.06: stands

Checked: G-02's case (one party writes, another chooses) is decided by the new clause; the Selected clause (draft line 260) is not reached, because a set of written contracts with no variation operator is not a population in its sense. A non-representing retention process acting on a varied population of contracts would still give selected provenance, and the clause's "participant who only chooses" is naturally read as a representing chooser, as 4.08 says expressly. Reason: carries out R4.3, option A, for contracts.

### 4.07: stands

Checked: before the amendment the Induced clause called every learner that retains by a condition a selection process, which the Selected clause's ban on a member who represents \(t\), \(H\) or \(\rho\) contradicted for a learner that represents its condition. The amendment removes the contradiction in the direction the analysis gives for R4.3, option A. Reason: it is the reading option A states, and no other clause reads the sentence.

### 4.08: stands

Checked: read with the clauses in order (draft line 258), a represented choice among unprepared candidates satisfies no clause and the transport is accidental; among candidates a selection or an episode prepared, the transport keeps that provenance. Ruling 2's demand is met: the sentence names the transport that the choice leaves without a provenance of its own and says what follows (draft lines 292 and 311). "Prepared" is used here for every producing process of the clauses, while Part IV uses it technically for construction; the phrase "no process of these kinds prepared" is read as "produced", which makes a selected transport prepared by its selection. Reason: carries out R4.3, option A; the drafter's script confirms the order of the clauses.

### 4.09: stands

Checked: "cause" (a predicate Part 0 denies, draft line 51) is replaced by an active route and use, both defined in Part IX. Reason: wording only.

### 4.10: stands

Checked: with the judgment a declared input, the completion rule (draft line 714) compares a way of supplying it that says no component restates the answer with one that says some does; where every other condition holds the two give different verdicts and the account is unsettled, and where another condition fails both give "fails". The excluded case of N4-01, an account with no verdict, is no longer possible. Reason: carries out R4.2, option A, with the requirement on positive verdicts that the option names.

### 4.11: stands

Checked: the ground says each component is an entry, a product of entries or a sum of such products. The full sum is the determinant, which with the determinant–invertibility link held fixed is equivalent to singularity, so a critic could say it restates the answer; the text's own reply (its relation is the general sum, and the singularity follows from cancellation under skewness and oddness) is available, and the judgment is criticizable by draft line 362. Reason: the judgment is stated, as 4.10 requires.

### 4.12: stands

Checked: draft line 542 already says that capture of an informal target needs its own leaves. Reason: wording only.

### 4.13: stands with correction

Checked: the amendment sends the objection's four roles "to the parts of the response that take those roles":

Draft line 522: "to the parts of the response that take those roles"

Nothing in the text says which parts of a response suborganization take the role of a target, a defect, grounds or a connection, so the undefined name moves rather than goes; the word "roles" also now has two senses near Part II's derived roles. The rule-component half is sound. Reason: N4-07 is only half closed.

What a correct amendment must do: define the preservation through the map itself, for example that the map sends the parts of the represented objection that carry its target, alleged defect, grounds and connection to distinct parts of the response suborganization, and that the dependence required in the next sentence runs from the part that receives the connection; and avoid "roles" for these four.

### 4.14: stands

Checked: draft line 580 says outside work stays outside however executed; the old "until" said the reverse for reasons. Reconstruction (draft line 555) makes a new organization of the system's, which is not the supplied reason, so it does not conflict. Reason: wording only, determined by draft line 580.

### 4.15: stands

Checked: the four names are listed at draft line 712 and placed at draft line 718. "Scope" now names two declared inputs (a contract's and a standing claim's), each with its own Part. Reason: carries out R4.4, option A, for (K2).

### 4.16: stands

Checked: the sentence permits two sources and requires none; no verdict reads the source. Reason: W4.5.

### 4.17: stands

Checked: the grain of the relation is declared (4.39). Reason: W4.6.

### 4.18: stands with correction

Checked: the new sentence says no verdict counts receipts, which I found true, and then that shared origin changes no verdict, which does not follow:

Draft line 538: "held independently of the received claim"

Draft line 540: "No verdict of the semantics counts receipts, so shared origin changes no verdict"

The usability of a received leaf (draft line 538) is a verdict, and its reliability leaf must be held independently of the received claim; two leaves derived from one report are dependent (draft line 540), so shared origin can make a received leaf unusable, and so change \(R^+_s\). The stock-take's F1-8 reads draft line 538 the same way (`07_cluster_F_individual_and_community.md`). Reason: the amendment adds a claim the recorded option does not need, and the claim conflicts with an unchanged line.

What a correct amendment must do: keep "No verdict of the semantics counts receipts" and "it is recorded for criticism of a claim that its receipts are independent", and either drop "so shared origin changes no verdict" or except the independence that draft line 538 requires.

### 4.19: stands

Checked: both glosses name notions the text has. Reason: wording only.

### 4.20: stands with correction

Checked: the sentence says the two phrases are read in their ordinary sense and that neither is a predicate. "Integrated into problem-directed activity" remains a conjunct of Deploy, so whether Deploy holds turns on an ordinary-language judgment that is neither defined from \(\Theta\), an index nor a declared input, while 4.39 calls the list of declared inputs complete:

Draft line 549: "neither phrase is a predicate of the semantics (Derivation 6)"

Draft line 809: "together with declared indices and declared inputs"

So Derivation 6, unchanged at draft line 809, is false for Deploy, and with it for (New), (G) and (EK), which read Deploy; Part 0 (draft line 51) and draft line 710 say everything else is derived. The drafter's section 9, item 4, reports this as a narrowing, but the narrowing is stated only at draft line 549, and the cross-reference there to Derivation 6 suggests the reverse. Reason: R4.11's option B is carried out, but the text now contradicts itself at Derivation 6.

What a correct amendment must do: make draft lines 549 and 809 agree, either by saying in Derivation 6's claim that the ordinary-sense conjunct of Deploy is outside it, or by making the judgment that the representation is integrated into problem-directed activity a declared input of a deployment claim. Each changes what Derivation 6 claims, and the first narrows T-01; this is a point for the owner (section 5).

### 4.21: stands

Checked: (New)'s repertoire is a union of RepSet over earlier states, each now read at the claim's setting, so a content deployed earlier only with a tutor is out of the solitary repertoire; the drafter's script shows it. Derivation 10's paragraph keeps its hypothesis that \(c\) is not in the prior repertoire, and its question may leave the setting null (draft line 197). Reason: carries out R4.6, option A.

### 4.22: stands

Checked: the excluded case of C-04 (a claimant choosing the weaker prior) is excluded by "for every such \(c_0\)". A prior on an unrelated target passes trivially; a prior that contains the constructed contract and more makes a narrowing substantive when the removed pair is not inert, which agrees with Part III (draft line 213). Where the repertoire holds no contract-content the test is met vacuously; this case and the unchanged last sentence of draft line 572 ("the prior organization actually available") are listed in section 4. Reason: carries out R4.8, option A.

### 4.23: does not stand

Checked: the first two sentences carry out R4.7, option A: inertness is read through the candidates that satisfy (F1), (F2) and (A). The third sentence then gives a characterization from the target's solutions alone, and it is false in two cases.

Draft line 572: "or under the unedited pair of that boundary, is inert"

Draft line 348: "where \(\nu_p\) may also read the pair and \(\gamma_p\) does not"

Case B. Target: one port \(u\in\{0,1\}\), one component \(k\) with \(L_k(1,b_0)=\{0\}\) and \(L_k(1,b_1)=\{1\}\); an edit \(a\) that replaces nothing; query: the values \(u\) takes. Smaller contract \(\{(1,b_0)\}\); added pair \((a,b_1)\), whose solutions are those of the unedited pair \((1,b_1)\), which is not in the contract. The sentence calls it inert. But a candidate with one port, one component anchored to \(k\), the identity port map and \(\sigma(b_0)=B_1\), whose relation at \((1,B_1)\) is \(\{0\}\) and at every other model pair is empty, satisfies (F1), (F2) and (A) on \(\{(1,b_0)\}\) and has no translation of \((a,b_1)\) that satisfies them. Removing the pair changes the candidates, so it is not inert: the pair adds a new boundary condition. With \((1,b_1)\) in the contract the pair is inert on the universe searched.

Case Q. Target: one port \(u\in\{0,1\}\), \(L_k(1,b_0)=\{0,1\}\), and edits \(a'\) and \(a\) that each set \(u\) to \(\{0\}\); a query whose reading reads the pair, \(\nu(z,(e,b))=(z,d(e))\) with \(d(a')=0\) and \(d(a)=1\), which draft line 348 allows. Smaller contract \(\{(1,b_0),(a',b_0)\}\); added \((a,b_0)\), a renamed duplicate in the sentence's sense. A candidate whose model admits only the identity and the image of \(a'\) cannot translate \(a\): translating it as \(a'\) makes the induced reading ill defined at that model pair, and as the identity fails (F2). So the pair is not inert, though the answer at \(a\) differs and clause 1 would plainly count it.

Both cases are found by `sk_b4_inert_cases.py` (claims 1 and 3). Section 4's proof sketch in the drafter's file covers neither: its first half assumes the added pair's boundary is already translated and that (A) reads only solutions, and its second half's "copy" candidate admits composites of the images, at which it does not fail. The drafter's script searches one boundary and a query that does not read the pair. Reason: it breaks the substantive test's characterization (counterexamples above), which Derivation 5's proof (4.53) repeats.

What a correct amendment must do: keep the first two sentences and the invariance-contrast sentence, and restrict the characterization to a pair whose matched pair is in the contract, the unedited pair included only where it is in the contract at that boundary, and whose answer at the pair, read as (A) reads it, is the answer at the matched pair; and either prove the "any other added pair is not inert" sentence for composite edits or state it for single edits only.

### 4.24: stands

Checked: wording only.

### 4.25: stands

Checked: the sentence states the relation draft lines 580 and 666 already use; "makes none of them the system's own" says what the setting does, not what the boundary may include. Reason: W4.8.

### 4.26: stands

Checked: Part X treats deployment as understanding ("A system may understand a false theory", draft line 549). Reason: wording only.

### 4.27: stands with correction

Checked: Result is defined as the option says. ProducesVia asks only that the active route pass through the carrier:

Draft line 608: "that passes through the carrier by which \(s\) deploys \(c\) (Part X)"

Draft line 595: "a repair produced through use of an account are three different attributions"

A route can pass through a carrier by way of another content it carries, or of its physical state, without depending on its representation of \(c\); an active route requires dependence only on "the represented distinction" of its input (draft line 508). The option reads "production whose active route passes through deployment of the account". Reason: the definition is looser than the recorded option and than draft line 595's third attribution.

What a correct amendment must do: require that the route pass through the carrier's representation of \(c\), for example that it depend there on a distinction the transport by which the carrier represents \(c\) translates, so that holding that representation fixed while the rest of the carrier changes leaves the repair as it was.

### 4.28: stands

Checked: points (a) to (c) of N4-04. The variant condition differs from Part IV's constructed clause (which asks that the variant or its target be represented, draft line 264), but "is not thereby constructed" leaves Part IV's clause in force, so no conflict follows. Reason: W4.9 is carried out; the two-boundary reading is what the answer recorded for R3.6 needs.

### 4.29: stands with correction

Checked: the clause reaches the variant's provenance and the practice's provenance where no process of Part IV's kinds prepared the variants. It does not say what the practice is at the lineage when a member's selected builder, or an episode without the practice represented, prepared the retained variant:

Draft line 610: "and gives the practice no provenance of its own (Part IV)"

Draft line 258: "has exactly one provenance"

Read with 4.08's "keeps the provenance its preparation gave it", the practice may take the variant's provenance at the lineage; read with the clauses in order, it is accidental there, since Selected and Constructed fail for the lineage. Ruling 2 asks that the option's reach be stated exactly. Reason: one case of the reach is left open.

What a correct amendment must do: say, for a practice whose retained variant a process of Part IV's kinds prepared without such an episode, which provenance the practice has at the lineage; and keep the sentence reporting the accidental case.

### 4.30: stands

Checked: wording only, read with 4.31's first sentence.

### 4.31: does not stand

Checked: the paragraph now says that knowledge is attributed to an institution only by (EK) with the institution as \(s\), and that a record missing one organization leaves the attribution unsettled where its verdict depends on it.

Draft line 612: "a record that does not show one of them leaves the attribution unsettled wherever its verdict depends on it"

Draft line 714: "An input is missing when it is one of these or of the inputs above and has not been stated"

No conjunct of (EK) (draft lines 599 to 608) reads the record, so under the completion rule an attribution read as (EK) never depends on it and the clause never applies; and a record that has been stated but shows no organization for, say, responsibility is not a missing input, so it cannot be "unsettled" by draft line 714 at all. If the sentence is instead read as making the record's showing a further condition of the attribution, the five are conditions, which is option B. On C-06's own case, an institution that meets (EK) and has no organization for responsibility, the amended words still give both readings. `sk_b4_text_checks.py` encodes the completion rule for both readings. The drafter's script encodes the second reading, which the words do not require. Reason: it fails to close its finding, and its operative clause conflicts with draft line 714.

What a correct amendment must do: say what the attribution's verdict is in each of three cases: the record not stated (unsettled exactly where a stated verdict reads it), the record stated and showing all five, and the record stated and showing that one is absent; and say which verdict reads the record. If option A means that such an institution still knows when (EK) holds (as the analysis's test of its recommendation implies), then the record is read by no verdict, and the text must say it is recorded for criticism, as for shared origin; that is a different reading of the recorded answer and goes to the owner (section 5).

### 4.32: stands with correction

Checked: the routes are now those the boundary declaration identifies, and the sentence says it states a necessary condition. Its last clause narrows group capability:

Draft line 652: "the capability is attributed to the group only by an owned retained realization under its boundary"

Draft line 654: "requires an owned retained realization or an owned, physically admitted, finite construction of one"

Reason: the new clause conflicts with the unchanged definition of owned capability.

What a correct amendment must do: end with "and the capability is attributed to the group only as owned capability under its boundary (Owned capability, below)", or name both alternatives.

### 4.33: stands

Checked: agrees with draft line 580. Reason: W4.8.

### 4.34: stands

Checked: Enable is defined from usability, closing G-07's first part. Usability (draft line 664) is written without an enabling condition, so "usable under \(\chi\)" must be read as usability with the retained realization taken at \(\chi\), as (CT1) takes it; and "enabling condition" is still used to define Enable. These are nits. Reason: carries out R4.12, option A.

### 4.35: stands

Checked: (CT1)'s Exec now has a source in \(\Theta\). Reason: carries out R4.12, option A.

### 4.36 and 4.37: stand

Checked: each adds one entry, word for word as the paragraph's other entries are written.

### 4.38: stands with correction

Checked: the entry lists a record that no verdict reads (4.31). Reason: the entry is sound only once 4.31 says which verdict reads the record. What a correct amendment must do: follow the repaired 4.31; if the record is read by no verdict, say so in the entry.

### 4.39: does not stand

Checked: the grain entry is sound. The last sentence calls the list complete:

Draft line 712: "These, with the inputs of graded and scoped claims in the next paragraph, are the complete list of declared inputs (Derivation 6)."

The text names other declared inputs that neither paragraph lists:

Draft line 549: "supporting the declared use task \(U\) as a retained capability (Part XII)"

Draft line 508: "nonconstant dependence on the represented distinction under the declared contrasts"

Draft line 45: "Where a claim needs one of these, the semantics takes it as a **declared input** and marks the place"

Draft line 45's "these" include a probability of truth, a merit function and a measure of worth; draft line 714 lists only a measure over admitted states for information. The independently specified input domains and challenge classes of draft lines 648, 656 and 687 are a further candidate. Because draft line 714 makes an input missing only when it is "one of these or of the inputs above", a claim missing its use task or its contrasts is not unsettled by the rule. The drafter's section 10 noted draft line 45 and left it. Reason: the sentence it adds is false, and it conflicts with unchanged lines 45, 508 and 549.

What a correct amendment must do: keep the grain entry; either drop the completeness sentence or add the missing inputs (the use task of a deployment claim, the contrasts of an active route, the inputs of draft line 45, and the specified domains of Parts XII and XIII if they are inputs) and then call the list complete.

### 4.40: stands

Checked: the sentence now concludes fidelity only for the composite under Derivation 11's conditions. "Where they fail, background compatibility among them" reads as an example set in apposition, which is awkward; "for instance where background compatibility fails" would read better. Reason: W4.10 and the C-05 sentence are carried out.

### 4.41 to 4.46: stand

Checked: each adds the entries its decision needs, and the order remains well founded: substantive question construction depends on Deploy through the repertoire, Deploy on (R), (CT1) and the setting, and none of these on Build or (G). The record of 4.31 and the shared-origin relation are not placed; that agrees with neither being read by a verdict (sections 4 and 5).

### 4.47: stands

Checked: wording only.

### 4.48: stands

Checked: the attack's padding is "an inert addition or relabelling (Part X)", which is the candidate-based definition of draft line 572's first two sentences, not the faulty characterization. Reason: R4.7, option A.

### 4.49: stands with correction

Checked: the listed forced attributions are in the body, except one, which is misstated:

Draft line 742: "that a final presenter inherits no contribution it reports (Part X)"

Draft line 582: "A final presenter does not inherit ownership of every contribution it reports."

The third disjunct is now "cannot in principle", which agrees with draft line 638. Reason: one example misstates the body. What a correct amendment must do: write "that a final presenter does not inherit ownership of every contribution it reports (Part X)".

### 4.50: stands

Checked: "is not represented as a content" carries out option B's wording. It reads as a denial that the semantics represents such a question; the recursive-scrutiny commitment (draft line 93) says any aspect of practice can become a target. "Is not claimed to be represented" would avoid the tension; a nit. Reason: R4.10, option B.

### 4.51: stands with correction

Checked: the pair-valued encoding is coherent if the components relate each pair-value to the target's relations under it; the drafter's script confirms three contracts on one target. One clause overstates:

Draft line 803: "as every representation claim does"

Draft line 248: "an undeclared class is a missing input wherever the verdict depends on it"

Reason: a representation claim may omit its class, which then is a missing input. What a correct amendment must do: write "declares its map class and its interpretation (Part IV)", or "as a representation claim must for its verdict to be settled".

### 4.52: stands

Checked: matches 4.22.

### 4.53: stands with correction

Checked: "and so which candidates satisfy" reads as a consequence where draft line 572 makes it a requirement ("and with it" would be exact). Its example has 4.23's fault:

Draft line 803: "or a pair under which the target's relations are those of the unedited pair"

Case B of 4.23 is such a pair and is not inert. Reason: the proof repeats a false characterization. What a correct amendment must do: follow the corrected 4.23 (the unedited pair in the contract at that boundary, the answer unchanged).

### 4.54: stands

Checked: the judgment is stated with a ground for the persistence components and the readout; the initial-state components, which fix the occupancy at the first step, are not mentioned, though they are independent boundary inputs in the sense of draft line 354. "It" in "no component of it" refers to the candidate of \(S_1\), whose judgment \(r\) carries to the content's candidate (Derivation 8). Reason: W4.13.

### 4.55: stands

Checked: with Result and ProducesVia as 4.27 defines them, the stated hypotheses give \(c\in\operatorname{Result}(\Delta)\) and ProducesVia; under the correction asked of 4.27 the paragraph would also need the route to run through \(o\)'s representation of \(c\), which its hypothesis "passes through \(o\)" does not state. In (EK) and ProducesVia the letter \(o\) names an obligation, and in this paragraph the carrier; a nit that a reader can trip on. Deployability is asserted, not derived, as before this batch. Reason: R4.4, option A, as drafted.

### 4.56 to 4.58: stand

Checked: each positive verdict is now conditional on the stated judgment, which is what 4.10 requires; none decides whether a table's entries restate the answer. They are numbered out of line order, which the build accepts.

## 3. Derivations and attacks

| Derivation or attack | The drafter's status | Result | Counterexample or reason | Script |
|---|---|---|---|---|
| Derivation 5 (draft lines 799 to 805) | holds with a hypothesis the amended text states | confirmed | The existential claim holds with the pair-valued encoding; the proof's example of an inert pair (4.53) is false at a new boundary (case B), which no step of the claim needs. | `sk_b4_inert_cases.py`; drafter's `b4d_inert_prior_amended.py` |
| Substantive question construction (draft lines 565 to 572) | holds as stated | refuted | Case B (no-op at a boundary whose unedited pair is not in the contract) and case Q (renamed duplicate under a pair-reading query) are called inert and are not. | `sk_b4_inert_cases.py` claims 1 and 3 |
| Attack E (draft line 740) | holds as stated | confirmed | It reads inertness through the candidates, not through the faulty characterization. | none |
| Derivation 6 (draft lines 807 to 813) | holds with a hypothesis the amended text states | refuted | Deploy's ordinary-sense conjunct (draft line 549) is neither defined, an index nor a declared input, and the claim at draft line 809 is unqualified; the hypothesis the drafter cites is stated at draft line 549, not in the claim. | none (textual) |
| The completion rule (draft line 714) over this batch's inputs | holds as stated | refuted for the institutional record; confirmed for the judgment | No verdict reads the record, so it never makes an attribution unsettled; a stated record that lacks an organization is not missing. For the restatement judgment the rule gives unsettled exactly where the verdict depends on it. | `sk_b4_text_checks.py` |
| Part IV's provenance clauses and Attack D | holds as stated | confirmed | Each transport keeps exactly one provenance under the order of the clauses. | drafter's `b4d_reasoner_amended.py` |
| (R) and lineages (draft lines 286 to 311, 610) | holds as stated | confirmed, with a gap | The accidental case and its consequence hold; the provenance at the lineage of a practice whose variant a process prepared without a witnessed episode is not stated (4.29). | drafter's `b4d_reasoner_amended.py` |
| Derivation 3 | holds as stated | confirmed | No population, history or retention condition changes. | none |
| Derivation 7 | holds as stated | confirmed | The prior contracts are fixed by the episode's index. | none |
| Derivation 8 | holds as stated | confirmed | The judgment is label-blind by draft line 362; the new inputs are carried by "among them". | none |
| Derivation 10, closing paragraph (draft line 843) | holds with a hypothesis the amended text states | confirmed | The judgment and the hypotheses for Result and ProducesVia are stated; under 4.27 as drafted the step follows. If 4.27 is corrected, the hypothesis "through an active route that passes through \(o\)" must become one that runs through \(o\)'s representation of \(c\). | none |
| Attack A (draft line 727) | holds as stated | confirmed | The complete table is an account only with the judgment stated, so it is no counterexample; the defence now rests on a stated judgment (section 5). | none |
| Attack F (draft line 742) | holds as stated | confirmed, with a correction | The forced attributions are in the body except the final presenter's, which 4.49 misstates; the in-principle reading agrees with draft line 638. | `sk_b4_text_checks.py` |
| The sketch sentence (draft line 716) | holds with a hypothesis the amended text states | confirmed | It claims what Derivation 11 proves. | none |
| Derivation 11 | not claimed | confirmed | No amendment touches it. | none |

My counterexample search for Part IV's provenance clauses tried a learner that represents its condition and prepares no candidate (accidental by 4.08), a represented chooser among candidates of a selected builder (selected-induced kept), and a designer outside the comparisons with blind retention (selected at the lineage, constructed at the designer); each comes out as the amended clauses say. For Derivation 10 I re-derived the step to (EK) from draft line 608 and found it follows on the stated hypotheses, with deployment asserted.

## 4. Conflicts with the unchanged text

1. Draft line 540 (4.18) against draft line 538: shared origin can change the usability of a received leaf.
2. Draft line 712 (4.39) against draft lines 45, 508 and 549: the list called complete omits declared inputs those lines name.
3. Draft line 549 (4.20) against draft line 809 (Derivation 6), draft line 51 and draft line 710: Deploy keeps a conjunct that is not derived from primitives, indices or declared inputs.
4. Draft line 612 (4.31) against draft line 714: a stated record is not a missing input, and no verdict reads the record.
5. Draft line 652 (4.32) against draft line 654: group capability is narrowed to retained realization.
6. Draft line 742 (4.49) against draft line 582: the final presenter's attribution is misstated.
7. Draft line 197 (4.04) against draft line 127: a port factor held fixed cannot be declared background.
8. Draft line 572, third sentence (4.23), against draft line 348: the characterization ignores a query that reads the pair.

### Sibling clauses left open

- Draft line 572, last sentence (unchanged): "A contract constructed from an available problem is assessed against the prior organization actually available". Under 4.22 the prior contracts are the contract-contents of the repertoire; an available problem that is not a contract-content is a second, singular prior, and where the repertoire holds no contract-content the test of draft line 565 is met vacuously. The case is a contract constructed from a problem by a system that has never deployed a contract. The answer recorded for R4.8 does not cover a prior that is not in the repertoire, so this is left open, not a fault of 4.22.
- Draft line 280 (unchanged): "Agreement among artifacts generated by one process is not independent evidence." It speaks of independence beside the shared-origin relation without saying what verdict reads it; the same question as draft line 538 for 4.18.
- Draft line 569 and 570 (clauses 3 and 4, unchanged): under 4.23's gate a difference meets them only by changing (F1), (F2) or (A) candidates, so a difference only in the obligations or the target coupling never meets clause 4, although clause 4 names exactly those. The recorded answer covers the gate; whether clauses 3 and 4 still do any work is left open (section 5).
- Draft line 595 (unchanged): "a repair produced through use of an account" is the third attribution; with ProducesVia defined through the carrier (4.27), "use of an account" is not tied to the use defined in Part IX.

## 5. Changes in what the theory claims without a decision

- 4.31 as drafted: on one reading it makes the five organizations conditions of an institutional attribution, which is option B of R4.9 and moves toward T-08, which is decided to stay; on the other it makes them inert. Either way, what it claims is not what option A states, because option A cannot be drafted as worded (see below).
- 4.39's completeness sentence makes the completion rule blind to the inputs it omits: a claim missing its declared use task or its declared contrasts is no longer unsettled by draft line 714, which before the batch was at least arguable from the open list.
- 4.18's "so shared origin changes no verdict" narrows draft line 538 if read as governing it.

No other amendment marked "wording" changes a verdict that I could find.

### Answers left to the recommendation

For each answer, what check h found, with what the research and the book show for and against. Bracketed Marr tags are those the stock-take gives.

- **R4.1 (option A).** The analysis's evidence holds (Part I at draft line 99, draft line 197). A consequence it did not state: once a factor said to matter is a component of \(D\), every account of that question must be faithful to the factor's edits, so a claim that a social factor matters can no longer be made of a target whose account models the factor coarsely; and a port factor held fixed has no marking (4.04). The stock-take's F1-2 says the text is silent on whether one system holds all parts of an episode, and F2-2 that whether reason is social in constitution is contested [Marr:C]; neither bears on where a factor sits. The book: nothing found.
- **R4.2 (option A).** For: draft lines 213 and 712 treat the appropriateness of a scope the same way. A consequence the analysis did not state: Attack A's defence against the complete table (draft line 727) now rests on a judgment the claimant states and the semantics never checks, so sufficiency is safe only relative to a stated judgment; a critic who holds that a table's entries restate the answer reverses the verdict without any condition failing. The research and the book: nothing found on this formal point.
- **R4.3 (option A).** The drafter's section 9, item 1, reports the consequence ruling 2 asks for, and I confirm it: a practice of blind variants kept by members' represented criticism is accidental at the lineage and represents nothing there (draft lines 311 and 610), while one kept by unrepresented comparisons is selected and can represent (draft line 292). A further consequence: under 4.07 a proposer paired with a separately written checker that represents its condition (the stock-take's F2-15, FunSearch with a human-written evaluator [Marr:A]) is not a selection process, so its retained programs take whatever provenance their generation gave, and accidental if none. F2-12 reports that blind against sighted variation is unresolved and may not be an empirical dispute, which neither supports nor refutes the option. The book counts against treating a holder's critical choice as giving nothing:

  Deutsch p. 379: "namely the holder’s choice of whether to enact it or not"

  and the drafter's quotations from pages 32, 341 and 394 count for it. Reported for the owner: the reach left open in 4.29.
- **R4.4 (option A).** For: draft line 595 distinguishes production through use of an account. Against the definition as drafted: the route need only pass through the carrier (4.27). F2-2 records that whether a license is a social status is open [Marr:C]; declaring it an input decides nothing, which agrees with the option.
- **R4.5 (option B).** Against: the stock-take's F1-7 (combining sources helps only when they are independent [Marr:C]) and F1-8 (a received leaf needs an independently held reliability leaf; individuals' ability to discharge dependence on testimony is unresolved [Marr:C]) bear on draft line 538, which reads independence; so the option's premise that no verdict reads shared origin is doubtful, and the amendment's "so shared origin changes no verdict" is false on that line (4.18). For: no predicate counts receipts.
- **R4.6 (option A).** For: draft lines 524 and 551, and F1-5 (a single reasoner can correct itself [Marr:A]). Against: F1-4 (an assigned or imagined critic is weaker than an independent one [Marr:A]) and F2-14 (the field may decide what counts as new [Marr:C]), which the text already declines. Consequence stated by the analysis: origin can be credited for a content met before with help. Not stated: E2-11 (novelty can be shown absent but not present [Marr:C]) means that the repertoire read at a setting, and so (New), can rarely be certified for a machine; the option makes the setting a further thing the record must show.
- **R4.7 (option A).** The analysis's evidence holds. Consequences it did not state: (a) under the gate of draft line 572, clauses 3 and 4 do work only by changing (F1), (F2) or (A) candidates, so a constructed question that differs from every prior only in its obligations or its target coupling is never substantive, although clause 4 names exactly those (draft line 570); (b) the solution-based characterization the drafter wrote is false (4.23). The audit sceptic on A-04 found that clause 3, read literally, is met by any added pair; option A reverses that reading, which is a choice and not a repair. The research and the book: nothing found.
- **R4.8 (option A).** Consequences: the drafter's two (a duplicate-padded prior defeats the construction; an empty repertoire passes vacuously); and E2-11 again: a test against every prior in the repertoire needs the whole repertoire, which for a machine cannot be certified [Marr:C]. The book: nothing found.
- **R4.9 (option A).** The option cannot be drafted soundly as worded (4.31): "a record missing one leaves the verdict unsettled where it depends on it" never applies, because no verdict reads the record, and the analysis's own test of the recommendation ("an institution with no mechanism of correction" can know when (EK) holds) implies that none should. The research: F1-16 reports that whether a group can know apart from its members is contested and that a collective-intelligence factor failed an independent replication [Marr:C]; the stock-take's D4-28 notes no grading of error correction. The book weighs institutions by correction:

  Deutsch p. 211: "the institutions of science are structured so as to avoid entrenching"

  which tells for making correction more than a record, and so against the option; Decision 1 tells for it.
- **R4.10 (option B).** Against: the stock-take's E2-2 identifies ill-defined problems with problems whose constraints are open [Marr:C], and E2-3 and E2-4 tie problem finding and the weaknesses of machine discovery to formulation [Marr:C], [Marr:A]; so the case the option leaves unrepresented is the central one in the research on problem finding. Part 0 still says the semantics represents question-finding without the restriction:

  Draft line 35: "can be found as well as answered, and the semantics represents both"

  Draft line 801: "a question whose constraints are still open is not represented as a content"

  For: least change, and the claim is existential.
- **R4.11 (option B).** Consequence: Derivation 6 is false for Deploy as stated (4.20). The book defines the word the option leaves ordinary:

  Deutsch p. 191: "Problems are conflicts between ideas"

  The analysis declined to offer that definition; the owner may wish to see it.
- **R4.12 (option A).** Nothing found for or against beyond the nits of 4.34.
- **R4.13 (option A).** For: E2-3 reports that problem finding predicts creativity reliably but weakly (pooled r = .22 in a meta-analysis [Marr:C]); no study measures a share, which supports removing the quantity. Against: nothing found.

## 6. The table of outcomes

Every one of the fifteen audit findings appears exactly once, with N4-01 to N4-07 and carried items 1, 3 and 5. Corrections:

- C-06 is marked "amended"; on my verdict 4.31 does not close it.
- C-10 is marked "amended"; 4.18 needs the correction above before its second part is closed.
- C-02 is marked "amended"; it is closed for Lic, Scope, Prem, Live, Result, ProducesVia, Enable and Exec, but the problem words of Deploy leave Derivation 6 false as stated (4.20), and the completeness claim of 4.39 is false.
- A-04 and C-01 are marked "amended" by 4.23; the definition carries the recorded answer, but its characterization does not stand.
- N4-07 is half closed (4.13).
- Carried item 3's reason holds: draft line 248 places (R) among the claims other than mechanistic ones, which decides the point batch 3 left open.
- Carried items 1 and 5: I found no use in this batch's parts that conflicts with the definitions, or that reads a Part II role ("represented input" at draft line 508 and "each input" at draft line 664 are ordinary words). Their outcome is right.

## 7. The sentences that restate the batch

- Part 0, draft line 51 ("Everything else is derived"), and draft line 710: with the ordinary-sense conjunct of Deploy, these say more than holds (4.20). Missed.
- Part 0, draft line 45: names declared inputs that draft line 712 now calls absent from a complete list (4.39). Missed.
- Part 0, draft line 35: restates question-finding without the restriction to fixed contracts that Derivation 5 now makes (4.50); a reader can reconcile them by reading "a question" as fixed, so this is a nit.
- Part XIV, draft lines 712, 714, 716 and 718: agree with the body except as said under 4.38 and 4.39.
- Part XV, draft lines 727, 740 and 742: agree with the body except the final presenter (4.49).
- Part VI, draft line 413: unchanged and consistent with the judgment as an input.

The drafter's section 9 rightly sends back items 1 to 11. Missing from it, and with no later batch to go to: R4.9's option cannot be drafted as worded (4.31); the completeness claim of draft line 712 is false (4.39); "shared origin changes no verdict" conflicts with draft line 538 (4.18); Derivation 6 is false as stated, not merely narrowed (4.20); clauses 3 and 4 lose their own work under R4.7's gate; and the reach of R4.3 at the lineage for prepared but unwitnessed variants (4.29).

## 8. What this check did not cover

- The inertness search covers one port of two values per organization, one or two model edits and boundaries, single edits only; claims 1 and 3 are counterexamples, claims 2 and 4 are evidence on that universe. Composite edits, partly exposed anchors, other port maps and assembly background were not searched.
- The pair-valued encoding of Derivation 5 was not re-searched; I relied on the drafter's script for it.
- Derivation 11 and the paragraphs batches 1 to 3 repaired were read only where an amended paragraph reads them.
- The research notes were read only through the stock-take reports 06 to 08, and the book only at pages 191, 211 and 379 and at the drafter's quotations.
- No kernel, harness or test code was run, and no earlier batch's script was run.

## 9. Re-check after the repair round

A second sceptic, LLM-assisted, re-checked once every item the first sceptic faulted. In this section *the draft* is the candidate draft built after the repair round from the later text and the amendment files of batches 1 to 4, `.superpowers/audit/2026-12-10-revision/revision/batch_4/candidate_recheck/cfs_revision_draft.md` (168 amendments applied, no refusal; its body is the same as the repair agent's candidate). Draft line numbers in this section are lines of that file, and they agree with the line numbers used above, because no line moved. *Ruling k* is ruling k of batch 4 in the ledger, section 8. The owner has reviewed none of the amendments.

Method. I read the repair round (section 11 of `03_amendments.md`), every corrected and new amendment as it stands in the draft, the clauses each one reads (Part II at draft lines 111 and 125 to 129, Part IV at draft lines 244 to 270 and 292 to 311, Part V at draft lines 334 to 348, Parts IX to XIV, and Derivations 5, 6 and 10), and the rulings. I ran the repair round's scripts (`b4r_inert_sufficient.py`, `b4r_reasoner_repaired.py`, and `b4r_text_checks.py` with the draft's path as argument) and the first sceptic's `sk_b4_inert_cases.py`; each exits 0. I wrote one script, `scripts/sceptic/sk_b4r_recheck.py`, which runs in about a second: part 1 searches the sufficient condition for an inert pair over every port map on a three-value port (a universe the repair round did not search), and part 2 is a finite model of the completion rule for the institutional case. Part 1 finds no counterexample in 640 duplicate cases and 352 no-op cases; that is evidence on that universe, not a proof. I did not re-read the research notes, the stock-take or the book, because no ruling or correction in this round turns on a reading I could not take from section 9 of the amendments file, which quotes them.

| Item | First verdict | After the repair | Reason in one sentence |
|---|---|---|---|
| 4.04 | stands with correction | repaired | A port factor held fixed is now marked with what Parts II and III give: its assigning component is declared background, or the contract admits no pair that changes it. |
| 4.13 | stands with correction | repaired | The map now sends the parts of the objection that carry its four elements to distinct parts of the response, and the undefined *parts that take those roles* is gone. |
| 4.18 | stands with correction | repaired | The false clause is withdrawn and the verdicts that read independence of origin are named, the received leaf of draft line 538 among them. |
| 4.20 | stands with correction | repaired | The integration judgment is a declared input of a deployment claim, so every conjunct of Deploy is a primitive, an index, a declared input or defined, and Derivation 6 holds as stated. |
| 4.23 | does not stand | repaired | The description is now a sufficient condition that both counterexamples fail, a wider search finds no case that meets it and is not inert, and the unproved converse is withdrawn. |
| 4.27 | stands with correction | repaired | ProducesVia now requires the route to run through the carrier's representation of the content, in the sceptic's words. |
| 4.29 | stands with correction | repaired | The practice's provenance at the lineage is now stated from the process that prepared the retained variant, case by case, and each case agrees with Part IV's clauses read in order. |
| 4.31 | does not stand | repaired | The verdict is now stated for each of the three cases and the clause can apply, though one phrase, taken from ruling 4, says *a conjunct depends* where the completion rule says *the verdict depends*. |
| 4.32 | stands with correction | repaired | Group capability is attributed only as owned capability, which draft line 654 defines. |
| 4.38 | stands with correction | repaired (withdrawn) | The separate entry for an institutional record is withdrawn, as ruling 4(e) says, and no verdict needs it. |
| 4.39 | does not stand | repaired | The completeness sentence is withdrawn, the missing inputs are listed, and an input another Part names as declared is read by the completion rule. |
| 4.49 | stands with correction | repaired | The final presenter's attribution is in the words of draft line 582. |
| 4.51 | stands with correction | repaired | The proof says that the representation of the contract-content declares its class and interpretation, and no longer that every representation claim does. |
| 4.53 | stands with correction | repaired | Derivation 5's examples now meet the condition of draft line 572, and *and with it* is written. |
| Substantive question construction (derivation row) | refuted | repaired | The refuted characterization is now a sufficient condition that holds on every case searched, and no converse is claimed. |
| Derivation 6 (derivation row) | refuted | repaired | With the two judgments declared inputs, every predicate the batch takes up reaches the primitives, the indices or the declared inputs. |
| Completion rule over this batch's inputs (derivation row) | refuted for the record | repaired | No record is listed any more; an unstated institutional organization is an unsupplied part of an organization, which draft line 714 makes missing. |
| Conflicts with the unchanged text, 1 to 8 (section 4 above) | eight conflicts | repaired | Each of the eight is removed by the corrected amendment that answers it; the check of each is under that amendment. |
| Sibling clauses left open (section 4 above) | four left open | repaired | Draft lines 280 and 595 are tied to the text's notions (4.61, 4.60), and the two clauses that ruling 5 leaves as they are are reported to the owner in section 9 of the amendments file. |
| Changes in what the theory claims without a recorded answer (section 5 above) | three | repaired | 4.31 no longer makes the five organizations conditions, 4.39 no longer blinds the completion rule, and 4.18's clause is withdrawn. |
| Table of outcomes (section 6 above) | five rows wrong | repaired | C-02, C-06, C-10, A-04, C-01 and N4-07 now name the amendments that close them, and each of those amendments stands. |
| Restating sentences (section 7 above) | three missed | repaired | Draft lines 51 and 710 hold under the corrected 4.20, draft line 45's inputs are listed, and draft line 35 is left by ruling 11. |
| Section 9 of the amendments file (section 7 above) | six items missing | repaired | Items 1 to 4, 6, 7, 8, 9 and 11 of that section now report each point the first sceptic named. |

### 4.04

Checked: the case the objection names, a setting factor that is a port and is held fixed. The new sentence gives two ways of marking it, both from Parts II and III: where a component assigns the port (each port is assigned by at most one component, draft line 111), that component is declared background, which draft line 127 permits; where no component assigns it, the contract holds it fixed.

Draft line 197: "a port that no component assigns is held fixed by the contract, whose stated scope admits no pair that changes it"

No new marking is introduced, and the owner's sentence (*must admit a change to it or mark the factor as fixed background*) is kept. Section 9, item 8 of the amendments file reports both consequences: declaring the assigning component background holds fixed every port it assigns, and every account of a question whose target holds a factor said to matter must be faithful to the factor's edits.

Reason: the objection's case now has a marking, and nothing else in the sentence changed.

### 4.13

Checked: draft line 522 now says that the map sends the parts of the represented objection that carry its target, alleged defect, grounds and connection, the four elements Bearing names (draft line 512), to distinct parts of the response suborganization, and that the dependence runs from the part that receives the connection. The word *roles* is not used for the four. The rule half is unchanged:

Draft line 522: "the rule component by which the response suborganization operates"

*Distinct parts* is an ordinary word for components or ports of the suborganization; it introduces no undefined name the verdict reads.

Reason: N4-07 is closed in both halves.

### 4.18

Checked: draft line 540 against draft line 538. The withdrawn clause is gone, and the option is kept:

Draft line 540: "No verdict of the semantics counts receipts, and shared origin is recorded for criticism of a claim that its receipts are independent."

The paragraph then names where a verdict reads the relation: the rule that a reconstructed record or generated support is not a receipt (draft line 536), the received leaf's independently held reliability leaf (draft line 538), and the rule that a later record is no independent witness to a carrier's history (draft line 311). Amendment 4.63 places the relation in the dependence order under the usability of a receipt and the recovery of a carrier's history (draft line 718), and amendment 4.61 points draft line 280 at the relation without making it a verdict place, which agrees with *No verdict ... counts receipts*. The case of the objection, a received leaf whose reliability leaf shares its origin, is now unusable by a verdict the paragraph names.

Reason: the conflict with draft line 538 is removed, and the recorded option (R4.5, option B) is drafted without the withdrawn clause.

### 4.20

Checked: draft line 549 now makes the judgment that a representation is integrated into problem-directed activity a declared input of a deployment claim, stated with its ground, with the completion rule applied:

Draft line 549: "and a declared input of a deployment claim (Part XIV), as the use task \(U\) is"

The reference to Derivation 6 is gone. The judgment is listed at draft line 712 (amendment 4.64) and placed under Deploy at draft line 718 (amendment 4.62). Derivation 6's claim (draft line 809) is unchanged and now holds for Deploy, and so for (New), (G) and (EK), which read it. Draft line 51 (*Everything else is derived*) and draft line 710 also hold, since what is not derived is a primitive, an index or a declared input. The companion judgment of a recognized difficulty (amendment 4.59, draft line 584) is drafted the same way, as ruling 3 asks. The only positive verdict in this batch's parts that reads Deploy, Derivation 10's step to (EK), now states both judgments as hypotheses (amendment 4.65). Derivation 10 also opens with a sentence that the episode deploys a representation (draft line 843); that sentence describes the episode and gives no verdict, so I do not count it as a positive verdict, but the final check may wish to read it.

Reason: Derivation 6 holds as stated, which was the objection.

### 4.23

Checked: the two counterexamples, the controls, the ruling and the sufficient direction.

Draft line 572: "An unchanged answer alone does not make a pair inert"

The sufficient condition now requires a matched pair in the contract at the same boundary (the unedited pair only where it is itself in the contract), equal solutions for each set of active components and for the whole, and readings that agree solution by solution. Case B fails the first requirement and case Q the third; the controls meet the condition and are inert (`b4r_inert_sufficient.py`, claims 1 to 4). The repair departs from ruling 5's words: the ruling asked for equal answers, and the repair asks for equal readings. I agree with the departure. Case Q' of `b4r_inert_sufficient.py` (claim 5) is a renamed duplicate whose readings differ while the operation on sets of readings forgets the difference, so the answers agree, and it is not inert: translating it as the matched pair makes the induced reading ill defined at one model pair (draft line 348), and the identity fails (F2). A condition that is sufficient must therefore be at least as strong as the repair's; the stronger condition entails the ruling's, so nothing the ruling meant to admit as inert is wrongly excluded from the description, which is in any case only sufficient.

I re-derived the sufficient direction: translate the added pair as the matched pair; each side of (F1) and (F2) is the side at the matched pair; the induced reading stays well defined, because the two pairs share one translation and their readings agree; and the induced answer is the matched pair's, which is the added pair's. The argument needs no composition condition on a transport's translation of edits, because Part IV states none (draft lines 244 to 250; the one-to-one conditions of draft line 764 are hypotheses of Derivation 2's corollary only). My script searched what the repair round did not, every port map on a three-value port, many-to-one maps included: 640 duplicate cases and 352 no-op cases meet the condition, and every candidate on the smaller contract extends (`sk_b4r_recheck.py`, claims 1 and 2). This is evidence, not a proof; composite edits and partly exposed anchors were not searched. The converse (*any other added pair is not inert*) is withdrawn, as ruling 5(b) asks, and the invariance-contrast sentence is stated as the ruling words it.

Reason: the description that was refuted is now a sufficient condition that both counterexamples fail and that holds on every case searched.

### 4.27

Checked: draft line 608 requires that the active route run through the representation of \(c\) by the deploying carrier, and says what that means: at the carrier the route depends on a distinction that the representing transport translates, so that holding the representation fixed while the rest of the carrier changes leaves the repair as it was. These are the first sceptic's words. Draft line 595's third attribution now points at ProducesVia (amendment 4.60), and Derivation 10's hypothesis is that the route runs through \(q\)'s representation of \(c\) (amendment 4.55).

Reason: the definition is the recorded option's *through deployment of the account*.

### 4.29

Checked: draft line 610 now gives the practice, at the lineage, the provenance that Part IV's clauses, read in order under the lineage's boundary, give it from the process that prepared the retained variant.

Draft line 610: "no clause before the accidental one applies, and the practice is accidental at the lineage"

I read each case against draft lines 258 to 270. An episode whose construction witness prepares the variant with the practice or its target represented meets the Constructed clause; a member's selected or constructed builder meets the Induced clause and gives its kind; an episode without a represented target meets neither Constructed nor Induced, Selected fails because a member of the retaining history represents the practice, and Declared does not apply, so the practice is accidental; unintended variation is accidental. Retention by represented criticism adds nothing, as draft line 270 (amendment 4.08) says. The general sentence also covers a case the list does not name: a member's selection process that prepared the variant gives the practice selected provenance at the lineage, since the critics are not in that selection's history. The text does not list this case, but it follows from the general sentence, so I do not count it as a gap. The repair's script gives the five named cases. Section 9, item 1 of the amendments file reports the consequence ruling 6 asks for, without softening it: a practice kept by represented criticism gets less at the lineage than one kept by comparisons nobody represents only where its retained variants arose by unintended variation or were prepared in an episode without a represented target.

Reason: the case left open is now stated, and the accidental sentence and its consequence are kept.

### 4.31

Checked: the three cases ruling 4 names, and the case the first sceptic built.

Draft line 612: "the attribution is unsettled exactly where a conjunct of (EK) depends on it (Part XIV)"

Draft line 714: "depends on its missing inputs when two joint ways of supplying them, each consistent with what has been supplied, give different verdicts"

The clause can now apply: an organization the attribution does not state is an unsupplied part of the institution's organization, which draft line 714 makes a missing input, and the text names one conjunct that reads one organization (deployment, through the retrieval routes of draft line 652), which ruling 4(d) allows. Where all five are stated, and where one is stated absent, the verdict is (EK)'s; so C-06's case, an institution that meets (EK) and has no organization for correction, is attributed knowledge, and the paragraph no longer has two readings. The five are not conditions of the attribution, so the change toward option B is gone.

One phrase does not match the completion rule. Where an unstated organization is read by one conjunct and another conjunct of (EK) fails, draft line 714 gives a settled negative verdict, but draft line 612, read literally, says the attribution is unsettled, because a conjunct depends on it (`sk_b4r_recheck.py`, claim 4; the repair's own script, `b4r_reasoner_repaired.py`, gives the settled negative verdict, which is the reading of draft line 714). The phrase is ruling 4(c)'s own wording, and the same ruling says that the general rule of Part XIV applies *and nothing more*, so the paragraph's citation of Part XIV points the reader to the right rule. Under the instruction for this round, a ruling's wording is not a fault of the repair, so I judge the amendment repaired and report the phrase as a doubt for the owner and for the final check. Changing *a conjunct of (EK) depends on it* to *its verdict depends on it* would remove the doubt and change no verdict that draft line 714 gives.

Reason: the clause applies, the three cases have stated verdicts, and the one wording point is the ruling's and goes to the owner.

### 4.32

Checked: draft line 652 against draft line 654.

Draft line 652: "the capability is attributed to the group only as owned capability under its boundary (Owned capability, below)"

Owned capability admits an owned retained realization or an owned finite construction of one, so the narrowing is gone.

Reason: the conflict is removed in the sceptic's words.

### 4.38

Checked: the amendment is withdrawn, and the list at draft line 712 names no record of an institutional attribution (`b4r_text_checks.py`). The statement of the five organizations belongs to the boundary declaration, which the list already names, and an unstated organization is missing under draft line 714. Section 5 of the amendments file gives C-06 the outcome *amended* by 4.31 alone, which is right now that 4.31 stands.

Reason: the withdrawal is what ruling 4(e) asks, and the finding has the right outcome.

### 4.39

Checked: the sentence that called the list complete is withdrawn. The list now holds the declared use task and the integration judgment (draft line 549), the contrasts of an active route (draft line 508), the judgment of a recognized difficulty (draft line 584), the convention of a declared recoding (draft line 500), the input domain and the starting configurations (draft lines 648 and 656), and Part 0's inputs (draft line 45), and it ends:

Draft line 712: "An input that another Part names as declared, stated or independently specified for a claim is an input of that claim as the listed ones are"

So a claim missing its use task or its contrasts is unsettled by draft line 714 where its verdict depends on the input, which removes the change the first sceptic reported. `b4r_text_checks.py` gives every line of the theory that uses the words declared, stated, specified or supplied a disposition, and I ran it on my draft: every claim holds. Two small points remain for the final check, and neither is a fault of the repair. First, the list says of Part 0's inputs that no definition of the semantics reads them; a measure of worth is not the normative relation, which draft line 614 takes as a declared input wherever a claim invokes worth, so the sentence is true, but a reader may confuse the two. Second, the explanatory contents and challenges of draft line 687 are *specified independently of the candidate*; the repair does not list them, and the new last sentence reads them as inputs if they are specified for a claim, so the completion rule is not blind to them either way.

Reason: the false completeness claim is gone and the omitted inputs are listed or reached.

### 4.49

Checked: draft line 742 now says *that a final presenter does not inherit ownership of every contribution it reports (Part X)*, the words of draft line 582. The other forced attributions are in the body: anticipated or imagined critics are inside the boundary (draft line 580), relay gives (EK) to no one (draft line 610), outside contributions stay outside (draft line 580), and no individual capability is inferred from a group's (draft line 652).

Reason: the misstatement is corrected.

### 4.51

Checked: draft line 803.

Draft line 803: "A representation of the contract-content declares its map class and its interpretation (Part IV)."

In an existential proof this states what the representation used declares; it makes no claim about representation claims in general.

Reason: the false clause is removed.

### 4.53

Checked: Derivation 5's examples at draft line 803 are now a renamed duplicate that the query reads as it reads the pair it duplicates, and a pair whose solutions and readings are those of the unedited pair of a boundary at which that pair is in the contract. Each meets the sufficient condition of draft line 572 (a renamed duplicate has the matched pair's solutions, as draft line 572 says). *And with it* is written.

Reason: the examples now meet the corrected condition.

### Derivation and attack rows

Checked: Derivation 6 holds as stated (see 4.20). The completion rule reaches every input this batch declares: the restatement judgment, the two judgments of ruling 3 (`b4r_reasoner_repaired.py` gives unsettled where the judgment is unstated and the rest holds, and a settled negative verdict where another condition fails), the inputs of 4.39, and an unstated institutional organization (see 4.31 for the one wording point). The substantive test's sufficient condition holds on every case searched (see 4.23). Derivation 10's closing paragraph follows on its stated hypotheses with ProducesVia as corrected: \(q\) represents \(c\) and the history of \(\Delta\) produced \(q\), so \(c\in\operatorname{Result}(\Delta)\); the route runs through \(q\)'s representation of \(c\), so ProducesVia holds; and the two judgments are stated, so Deploy and the complete episode have what they read. Deployability is still asserted, and the declared use task of Deploy is not named in the paragraph, as before this batch.

Reason: each refuted row now holds on the text as amended.

### Conflicts, sibling clauses, unrecorded changes, table and restating sentences

Checked: each of the eight conflicts of section 4 above is removed by the corrected amendment that answers it (4.18, 4.39, 4.20, 4.31, 4.32, 4.49, 4.04 and 4.23, in that order). Of the four sibling clauses, draft line 280 now points at the shared-origin relation (4.61), draft line 595 at ProducesVia (4.60), and the last sentence of draft line 572 and clauses 3 and 4 are left as they are by ruling 5 and reported in section 9, items 2 and 3 of the amendments file, in plain words: a question that differs from every prior only in its inquiry obligations or target coupling meets no clause unless the candidates change, and an empty repertoire is met with nothing to compare. The three unrecorded changes of section 5 above are gone (see 4.31, 4.39 and 4.18). The table of outcomes now names amendments that stand for C-02, C-06, C-10, A-04, C-01 and N4-07. Draft lines 51 and 710 hold (see 4.20); draft line 45's inputs are listed (see 4.39); draft line 35 is left by ruling 11. Section 9 of the amendments file now states each item the first sceptic found missing, including the consequences ruling 11 lists for R4.2, R4.3, R4.6, R4.8 and R4.10.

Reason: each point is answered by an amendment that stands or by a report that ruling 5 or ruling 11 asks for.

### New amendments and small corrections

Checked: 4.59 to 4.65 and the corrections of 4.34, 4.40, 4.54 and 4.55. Each new amendment changes only what its ruling names: 4.59 (draft line 584) mirrors 4.20 for the judgment of a recognized difficulty; 4.60 and 4.61 add one cross-reference each and are marked *wording*, which is right, since neither changes a verdict; 4.62 and 4.63 add entries to the dependence order, which stays well founded (Deploy depends on (R), (CT1), the setting, the use task and the judgment, none of which depends on Deploy); 4.64 adds the two judgments to the list; 4.65 states the judgments as hypotheses of Derivation 10's step to (EK). 4.34 (draft line 699) says how usability is read under an enabling condition; 4.40 (draft line 716) reads plainly; 4.54 adds the initial-state components to the ground. 4.55 names the carrier \(q\), so (EK)'s obligation \(o\) is no longer overloaded in the paragraph, but the paragraph still names the carrier's contract with the letter of Part IV's general notation:

Draft line 843: "its contract \(C_o\) is the set of pairs"

Draft line 299 uses \(C_o\) for the contract of a carrier written \(o\); in a paragraph whose carrier is \(q\), \(C_q\) would match. This is a nit the rename brought, and it changes no verdict.

Reason: the new amendments do what their rulings ask, with the one nit above for the final check.

### Open after the repair round

- Draft line 612 (amendment 4.31): the phrase *unsettled exactly where a conjunct of (EK) depends on it*, which is ruling 4(c)'s wording, disagrees with draft line 714 where an unstated organization is read by one conjunct and another conjunct fails; draft line 714 gives a settled negative verdict there. This is a doubt about the ruling's wording for the owner and the final check, not a fault of the repair; replacing the phrase by *its verdict depends on it* changes no verdict of draft line 714.
- Draft line 843 (amendment 4.55): the carrier's contract is still written \(C_o\) after the carrier was renamed \(q\); a nit for the final check.
- Draft line 572 (amendment 4.23): the sufficient condition rests on a hand argument and finite searches with single edits only; composite edits and partly exposed anchors were not searched by either round. The repair's departure from ruling 5's words (equal readings instead of equal answers) is a point the owner may wish to confirm.
- The points that the repair round itself sends to the owner with no later batch (section 11 of `03_amendments.md`): clauses 3 and 4 under ruling 5's gate, the empty repertoire and the last sentence of draft line 572, the classes of draft line 687, and draft line 714's list of verdict kinds. They are consequences of recorded answers and rulings, not faults found in this round.
