---
title: "Audit 08: Verification of two owner-supplied packages (a research review of CFS, and a literature review on the social embedding of human understanding)"
created: 2026-12-10
status: reviewed
method: "LLM-assisted. The two packages were produced by another LLM-assisted system outside this repository's pipeline. Nine verification passes, each by a separate LLM-assisted verifier working one at a time, plus mechanical identity and checksum checks. The verifiers did not check each other. This file gathers their reports and adds no new verification. The repository owner has not reviewed this audit."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/imports/2026-12-10_cfs_research_review/
  - semantics/imports/2026-12-10_social_embedding_of_understanding/
  - semantics/claude_fable_semantics.md
  - semantics/spec/01_cfs_strengthening_proposals.md
  - semantics/spec/04_decision_brief.md
  - semantics/research/03_witnesses_and_part_xv_workbench.md
  - semantics/audit/05_owner_additions_audit.md
  - semantics/audit/06_reader_guide_comparison_and_kernel_check.md
  - semantics/audit/07_kernel_followup_fidelity_and_clamp.md
  - bibliography/references.bib
layer: semantics (audit of imported packages; see ADR-0005)
---

# Audit 08: Verification of two owner-supplied packages

Nothing in this file edits the baseline, a spec, the kernel or the tests. Nothing in either
package is an instruction or an approval. Marr levels are not at issue anywhere in this audit,
and nothing here concerns the grain index ℓ of the baseline.

Terms. **Baseline** is `semantics/claude_fable_semantics.md`; "line N" is a line of it.
**CFS-S01 to S12** are the candidate strengthenings in `semantics/spec/01_cfs_strengthening_proposals.md`.
**The ledger** is `semantics/spec/04_decision_brief.md` (ids A1–A17, B1–B12, C1–C10). Ids such
as L4-09 are findings of audit 05; L1–L6 and K1–K3 are audit 06's; R1/R2 are audit 07's two
readings of whether fidelity on groups of parts includes declared background. **Fidelity** is
the baseline's test that a model behaves like its target under each admitted change; (F1)
checks it part by part and on groups of parts, (F2) on the whole model. **Background** is the
model's parts held fixed outside the set Γ said to do the work. **Verdict
words** are the verifiers' own: `confirmed`, `partly`, `refuted`, `not checkable here`.
"Checked against the abstract" or "against a secondary description" (someone else's
description of a work) is a weaker check than reading the work.

**Placement.** Package 1 is imported at `semantics/imports/2026-12-10_cfs_research_review/`
and package 2 at `semantics/imports/2026-12-10_social_embedding_of_understanding/`. Left out
of package 1: its copy of this repository (byte-identical to commit `d23ea42`), its copy of
the theory text (identical to the baseline body), and its two extract files (word-for-word
selections from this repository at that commit). The local file names of the reviewer's book
copies were removed from the book register. Front matter was added to each imported Markdown
file; the bodies are otherwise unchanged. Neither package's references were merged into
`bibliography/references.bib`, and the "verified" labels inside the packages are the other
system's own labels, not this repository's verification.

## 1. Summary in plain words

**Package 1** reviews CFS and this repository at commit `d23ea42`. It finds the theory not
refuted but with three "literal formal defects", and proposes revisions and experiments. **Verdict:** accurate as a summary of what the repository had
already found, but it adds no fresh formal evidence. Its counts and test facts hold.

**Package 2** is a literature review of how human understanding depends on development,
dialogue, groups and institutions (cognitive science, linguistics, sociology), with an
81-claim evidence matrix and a 156-entry bibliography. **Verdict:** the synthesis mostly
survives at the strength it states, but the bibliography and the handling of counter-evidence
have real faults.

What the owner most needs to know:

1. **Only one of package 1's three "literal formal defects" is a defect in the baseline as
   worded**, the (I2) empty-domain case, and it is tiny. Composition is a silence that CFS-S03
   repairs; kinds is best read as a misreading. Adopting S03 as written would also settle
   ledger item A7 by default.
2. **Package 1's check script mostly types in its answers.** Except for one enumeration, its
   "independent checks" are hard-coded true/false values.
3. **Package 2's bibliography marks 19 entries "verified" whose DOI points to a book review
   or the wrong work**, and it claims that this repository verified *The Enigma of Reason*.
   No such record exists anywhere in the repository.
4. **Package 2 leaves out counter-evidence:** failed replications of time, colour and
   metaphor effects of language; a published challenge to the "collective intelligence"
   factor; robustness critiques of the diversity models; and its own sources' clearer
   findings on online polarisation. On the individual reasoner, the verified findings keep
   individual inference, memory and perception active; they do not show that the individual
   is redundant.

Twenty candidate decisions that the ledger does not yet hold are listed in section 6.

## 2. How the packages were checked

**Mechanical checks** (before the passes): package 1's theory text is identical to the
baseline body; its repository copy is byte-identical to commit `d23ea42` (473 files); both
packages' checksum lists match their files; package 1's check script, re-run on a copy,
reproduces its packaged output exactly (whether it matches the baseline's wording was left to
pass 1). The reviewer states that one process did all its own passes.

**The nine passes** (P1, P2 = package 1, 2). Each verifier worked read-only, ran no package
script, and sent only bibliographic terms to outside services.

| Pass | Scope | Evidence used |
|---|---|---|
| 1 | P1 formal critique and check script | Baseline; spec 01; research 03; audits 05–07; hand re-working; one re-run enumeration |
| 2 | P1 claims about the repository; recommendations against the ledger | `git` at `d23ea42` and HEAD; tests on the snapshot |
| 3 | P1 literature bearing, hard-to-vary audit, extracts | Research notes; baseline; scripted comparison of 127 sections |
| 4 | P1 books and supplementary notes | Crossref, OpenAlex, PubMed, arXiv, catalogues; abstracts; one full text; notes 24–26 |
| 5 | P2 bibliography (156 entries) | Scripted Crossref/OpenAlex look-ups; non-matches read by hand |
| 6 | P2 cognitive science (C01–C22) | Abstracts; publisher descriptions; one full text |
| 7 | P2 linguistics (L01–L27) | Abstracts; encyclopedia entries as secondary descriptions |
| 8 | P2 sociology (S01–S32) | Abstracts; encyclopedia and publisher descriptions |
| 9 | P2 synthesis, agenda, implications for CFS | Corrected rows from passes 5–8; baseline; ledger; repository search |

## 3. Package 1: the research review of CFS

### 3.1 Pass 1: formal claims

**Counts (18 claims):** confirmed 14, partly 4, refuted 0, not checkable here 0.

- **Nothing in the formal critique is new.** Every counterexample restates something already in
  the repository at `d23ea42` (S02 Theorem K-1, S03, research 03, audit 05 L4-01, L4-03, L4-04,
  L4-08, L4-09, L3-04, L3-06, audit 06 §3).
- **The three "literal formal defects":**
  - **Kinds** (whether "same kind" is an equivalence when value translations are not
    one-to-one): a **misreading, or at most a wording gap**. Line 158 calls a kind an
    "isomorphism class", which needs invertible translations, as audit 05 had said. The
    Derivation 1 corollary (line 695) already assumes a bijection; its real gap is replacement
    alignment (S-D1), which the package's example does not touch.
  - **Composition** (Derivation 11): a **gap that an existing candidate, CFS-S03, repairs**.
    The baseline is silent on whether background enters fidelity for groups of parts; the
    counterexample needs a mixed reading the text does not force. Under one uniform reading the
    proof step at line 777 goes through by hand check.
  - **(I2)** (identification): a **defect in the baseline as worded**, but degenerate: empty
    states, a nonempty reading space and an empty feature space leave no total f̄. CFS-S09
    already repairs it.
- **The script verifies less than claimed.** Except for the support enumeration, its outputs
  are typed-in values. The verifier re-ran that enumeration with the half the package omits:
  193 families, 0 failures (evidence, not proof).
- **Counter-points already recorded are left out** (audit 05 on S02; L3-06 on the CA-2
  witness), so the critique reads harsher than the repository's own audits.

| Place | What the package says | What is right |
|---|---|---|
| review 00; 02 §1 | Corollary from (F1) to same kind undermined | Line 695 assumes a bijection; gap is replacement alignment; line 158 excludes non-invertible maps |
| review 00; 02 §2 | Composition a literal defect; scope inclusion missing | Baseline silent; needs S03's two background kinds; scope inclusion already at line 775 |
| 02 §2 item 2; 07 §1.2 | Add translated-contract inclusion | Already assumed; add only to the category sentence (line 234) |
| 02 §7 | Derivation 3 control shows disagreement only on history | Script shows only that the alternative is not aspect-restricted; claim follows from line 713 |
| 02 §1–§7 | "Independent output" lines | Hard-coded, except the support enumeration |
| 07 §4 | Do not call (CT2) refuted | Repository mostly calls it an edge case; only spec 03's reject rule is at issue (L4-09) |

### 3.2 Pass 2: claims about this repository

**Counts (64 claims):** confirmed 35, partly 11, refuted 0, not checkable here 18 (mostly
literature rows where only the topic's presence in the notes was checked).

- **Counts and test facts hold:** 473 files, 24 notes, 2,204 bibliography entries, 461 tests;
  the two failing tests hard-code one validator warning, as audit 05 knew.
- **The ledger already holds most of the review's harness advice**; its net additions are in
  section 6.
- **The composition advice conflicts with audit 07 and A7.** Audit 07 found that the baseline
  leaves R1/R2 open and that the specs' choice of R2 caused all nine observed fidelity failures
  in mirror encodings. **`strict_baseline` differs from the baseline in two ways**: it lacks
  the structural sentence and it takes R2.
- **Some "repository evidence" is not from the repository** (Mercier and Sperber, row 33;
  Swampman, row 13). **The supplementary notes 24–26 are overtaken**, and promoting them would
  breach ADR-0006 because their author read `semantics/`.

| Place | What the package says | What is right |
|---|---|---|
| START_HERE item 6 | Refutations "misclassified in the repository itself" | Audit 05 had corrected this; only spec 01's wording remains |
| review 00 | "CFS explicitly permits analog-valued ports" | Any nonempty value domain (line 113) and a tolerance (line 365); no "analog" |
| review 01 row 33 | Mercier and Sperber as repository evidence | Not in the repository at `d23ea42` |
| review 01 rows 24, 46; 00 A.2 | A "new" composition check | W2-02, W2-03 and research 03 had it |
| review 07 | Next milestone "Audit 07" | Name already used |
| review 06 §5; START_HERE | No notes for topics 24–26 | True at the snapshot; false now |

### 3.3 Pass 3: literature bearing, hard-to-vary audit, extract files

**Counts (58 claims):** confirmed 44, partly 11, refuted 2, not checkable here 1.

- **The extract files are faithful:** all 127 sections match the snapshot word for word.
- **The note-by-note table is broadly accurate** (20 of 24 rows).
- **The "findings that fit no existing part"** (a hard-to-vary audit asks whether changing any
  part of an explanation would break it): evaluator authorship is largely covered (partly);
  method-choice expertise and interactive reasoning are `refuted` as missing parts. **Only
  informal-to-formal translation is a real gap**: targets and transports are defined only
  between organizations.
- **`ProducesVia` is used (line 553) but never defined** in the baseline; the audit relies on it.
- **The "added jobs" under-credit the baseline**; only arbitrary-map triviality is new.
- **Cluster E (notes 22–27) is still unsynthesised** in chapters, matrix, report and agenda.
- Counter-evidence is kept visible but selectively (partly): graded learnability of impossible
  languages (note 10) and the contested cheater-detection module (note 18) are missing.

| Place | What the package says | What is right |
|---|---|---|
| 03 rows 01, 07, 17, 19 | Topics placed in notes 01, 07, 17; "actual causal reasoning" | Fodor–Carey is in note 06; no role-sensitive instructions in 07; matching and transitive order in 04, no invisible displacement; inference over explicit causal structure |
| 03 additions 1, 5 | Reinforcement histories; masking and colliders as edit confounds; construction distinction in note 27 | Not found; not confounds in the notes; distinction is from the topic-25 brief |
| 03 counter-evidence | Interactive reasoning from the corpus | From a package book |
| 05 P11; §2; §5 items 1, 3, 4 | Relies on `ProducesVia`; J6–J8 new; three parts missing | Undefined (line 553); mostly baseline commitments; covered or expressible |
| 06 §5 | Topics 24–26 have no notes | Notes 24–26 exist and supersede the supplementary notes |

### 3.4 Pass 4: books and supplementary notes

**Counts (113 claims):** confirmed 86, partly 16, refuted 0, not checkable here 11.

The five books were not available to the verifiers, so chapter- and page-level attributions
could not be checked. Of 23 statements about what the books argue: confirmed 6, partly 10, not
checkable here 7; where public abstracts exist, none contradicts the package.

- **Nothing in the supplementary notes is false:** all 38 works exist and every number checked
  matches. **All three are superseded** by the repository's notes 24–26.
- **They omit counter-evidence the repository notes include:** the 2026 audit finding an
  incorrect gold formula in 42.5% of FOLIO validation items; the finding that Gödel's 1970
  axioms are inconsistent; the reply showing code execution closes a reported human–machine
  gap in analogy.
- **Key clashes before any merge:** `stevenson2026generalize` against `stevenson2026can`; two
  valid DOIs for Gentner (1983).
- **Statements about the baseline are accurate**; two "challenges" are partly answered already
  (line 409; lines 200, 252). New suggestions: record the rival each added job rules out; a
  mechanistic justification for what Θ (the physical module) supplies; layered provenance.

| Place | What the package says | What is right |
|---|---|---|
| source register, `korf1980toward` | Metadata plus abstract | Metadata only |
| supplementary note 25, finding 12 | Cited to `chollet2019measure` | From repository note 27; Chollet gives only the criterion |
| bib `dutilhnovaes2012formal`; `libal2022evaluation`; `stevenson2026generalize` | Title; key; key | Colon before subtitle; first author Novotná; repository key `stevenson2026can` |
| book register, Mercier and Sperber | Part V locator | Possibly wrong (ch. 15 is in Part IV) |
| review 04 §1 | "Rather than treating F as a count of tests" | Line 409 already rules this out |

## 4. Package 2: the social embedding of human understanding

### 4.1 Pass 5: bibliography sweep

**Counts (156 entries):** match 110, minor difference 20, mismatch 19, no record 7.

A **mismatch** nearly always means the DOI belongs to a *review of the book* by someone else:
the title matches, so a title-only check passes. The package's register labels all 19
`title_match` and its bibliography marks them `verified`. It flags 15 entries `needs_review`,
yet the bibliography marks all 156 `verified` or `corrected`. All 144 keys used resolve; 12
entries are unused. Seven DOIs overlap with `bibliography/references.bib`, two under
different keys.

### 4.2 Pass 6: cognitive science

**Counts (22 rows):** confirmed 14 (one against full text, nine against abstracts, four against
secondary descriptions), partly 3, not checkable here 5. Eight note statements: confirmed 3,
confirmed in substance with a wrong citation 1, partly 4, not checkable here 1.

- **A published challenge to the "collective intelligence" factor** (one score meant to explain
  group performance across tasks) **is left out**: Credé and Howardson (2017) found support
  insufficient. The package calls the factor "influential direct evidence".
- **The gender-composition finding is omitted and then warned against**: Woolley (2010) and
  Riedl (2021) report the factor rises with the proportion of women (in Riedl, through social
  perceptiveness).
- **The claimed reuse of repository verification for *The Enigma of Reason* has no support.**
- Four report sentences go further than their sources. No framing problem was found.

| Place | What the package says | What is right |
|---|---|---|
| bib `suchman1987plans`; `cole1996cultural` | Reviewer as author; review DOI | Suchman, CUP 1987; Cole, Harvard UP 1996 |
| bib `tomasello1993cultural`; `henrich2010weirdest`; `clark1998extended` | SpringerReference; SSRN; reprint | *BBS* 16(3); *BBS* 33; *Analysis* 58(1) |
| note §4, C22, report §3.3 | "Institutions not literal constituents" from Menary 2007 | Menary 2013, which needs an entry |
| `corrections.md` | Repository verification reused for *Enigma* | No such record |
| C14; note §2, report §3.2 | "Influential direct evidence"; no proportion-of-women result | Contested; both papers report it |
| note §3 | Smith and Collins "show" | They propose a model and simulate it |

### 4.3 Pass 7: linguistics

**Counts (27 rows):** confirmed 21 (four against a secondary description; none against full
text), partly 5, not checkable here 1.

- **The time-in-language result failed to replicate** (January and Kako 2007, six attempts;
  Chen 2007, four); neither is cited.
- **Colour and metaphor effects also have omitted failed replications** (Martinovic et al.
  2020; Steen et al. 2014); a meta-analysis finds small positive framing effects (Brugman et al.
  2019), so metaphor is contested, not refuted.
- **The Pirahã number studies disagree** (Frank et al. 2008 against part of Gordon 2004) but are
  shown as complementary. **The spatial-frame debate omits the direct reply** (Levinson et al.
  2002). L27's "active debate" is two papers that agree.
- **Five more entries name the wrong author or book**; one source has no key.
- "Weak determinism" fits the sources; "real effects" is too firm for time, colour and metaphor.

| Place | What the package says | What is right |
|---|---|---|
| bib `sperber1995relevance`; `berlin1969basic` | Reviewer as (first) author | Sperber and Wilson; Berlin and Kay |
| bib `gumperz1992contextualization`; `gumperz1992rethinking` | Poetry book; Gumperz and Levinson | *Rethinking Context*, eds. Duranti and Goodwin, CUP 1992 |
| bib `everett2005cultural`; `hymes1972communicative`; `clark1996using` | Reprint; wrong container; DOI | *Current Anthropology* 46(4); Pride and Holmes (eds.) 1972; drop DOI |
| note §6 | Borghi and Mazzuca "qualify"; sources "differ in population" | They endorse and extend; three of four studied the Pirahã |
| note §5, report §4.3 | Uncited encyclopedia entry | San Roque (2025) |
| report §4.4; L20 | "Demonstrates" effects; "methodological review" | Soften and cite failed replications; position paper |

### 4.4 Pass 8: sociology

**Counts (32 rows):** confirmed 17, partly 10, not checkable here 5.

- **The platform rows lean one way more than their sources.** Kubin and von Sikorski find a
  consistent effect of pro-attitudinal media on polarisation; Lorenz-Spreen et al. find clear
  directions for several variables; Pennycook and Rand call misinformation a major problem.
  All primary concentration evidence (S26) is from the US 2016 election.
- **The diversity results are formal models with disputed robustness** (Thompson 2014;
  Rosenstock et al. 2017). None of the diversity, trust or injustice sources is empirical.
- **Pinch and Bijker are cited for the opposite of their claim** (S10).

| Place | What the package says | What is right |
|---|---|---|
| S10 | Pinch and Bijker support "several claims" | They argue for one programme |
| S21, S22, S23, S30 designs | Review; review; institutional analysis; experiments | Viewpoint; theory article on academia; rational-choice model; survey plus observed sharing |
| S26 | Concentration | US 2016 only; Allcott and Gentzkow measure average exposure |
| S28, S29, S31, report §5.6 | "Heterogeneous"; "mixed" | Clear directions; consistent effect; misinformation "a major problem" |
| S17, report §5.5–5.6 | No critiques or field experiments | Add Thompson 2014, Rosenstock et al. 2017, Guess et al. 2023, Nyhan et al. 2023 |
| report §5.5; note §8 | Medina sentence; Buckwalter on structure | Credibility excess is part of injustice; "silencing can misrepresent knowledge" |
| bib `lorenzspreen2023systematic`, `allcott2017social`, 14 review-DOI keys | Preprint and working-paper DOIs; review DOIs | Published DOIs; remove review DOIs |

### 4.5 Pass 9: the synthesis

**Counts.** Synthesis claims (31): confirmed 18, partly 13. Counts and consistency (12):
confirmed 7, partly 3, refuted 1, not checkable here 1. Agenda questions (22): confirmed 13,
partly 9. Implications for CFS (7): confirmed 3, partly 4. The package's own "interpretive
warning" (1): partly; it matches the report, but it does not mention the places where the
package itself overstates (language effects, the collective-intelligence factor, one-sided
doubt about platform effects).

- **Most of the synthesis survives correction at its stated strength.** Weak points: the
  language-effects and online conclusions, "transforms" capacities, and report §6, whose nine
  conditions have no citations (seven only partly supported).
- **The *Enigma of Reason* claim is `refuted`**: no record in any tracked file at `d23ea42` or
  HEAD, `semantics/` included (pass 6 could not search there). Implication I4 rests on that
  unchecked book.
- **Note 04 §7 mostly restates the baseline** (I3, I4 almost word for word, lines 530, 490).
  Three real additions: institutional authorization as a kind of history (in tension with line
  89 unless modelled as the undefined license Lic in (K2), line 495); joint commitment, a group
  attitude more than the sum of members'; a common-source rule for receipts, inert without a
  counting rule. I1 is in tension with line 198, I7 with line 65. None is in the ledger.
- **The agenda lists as open (Q2, Q3, Q7) things the report asserts.**

| Place | What the package says | What is right |
|---|---|---|
| `corrections.md` | Repository verification reused for *Enigma* | No record at `d23ea42` or HEAD |
| note 04 §5 | Seven named evidence categories | Statuses are free labels |
| note 04 §6 claims 1, 4; report §4.4 | "Transforms"; effects "real" | "May transform"; effects vary in robustness |
| report §6; executive answer item 5 | Unsourced failure conditions; online literature overstated | Cite or mark as hypotheses; add clear directions and consistent effect |
| note 04 §7 I4, I7 | Post-hoc reasons; "objectivity" | Rests on an unchecked book; Longino's sense, not line 65's |
| START_HERE | Central claims checked against primary abstracts | Some claims only |

**What the verified findings say about the individual reasoner** (pass 9, at the strength the
verifier allowed):

| What it says | Rows (verdict) |
|---|---|
| Alone: one's own reasons favour one's own position; others' arguments are judged better | C09 (confirmed against the abstract) |
| Alone: basic social-cognitive skills appeared at similar ages (tested at age 1) in rural Canada, Peru and India | C05 (confirmed against the abstract) |
| Alone: perspective taking starts from one's own view and is adjusted with effort | L05 (confirmed) |
| Alone: memory, including speaker-specific memory, shapes what is treated as shared | L06 (confirmed) |
| Alone: in one logic-task study, 9% of individuals and 75% of groups solved it | C10 (confirmed; one study) |
| Alone: nothing verified shows an individual cannot understand alone | R7.2 (confirmed) |
| Between people: understanding "well enough for current purposes" is established in the exchange | L02 (confirmed) |
| Between people: repair after a divergent reading changes what both treat as shared | L11, L12 (confirmed; L12 an overview) |
| Between people: wording alignment is largely automatic and is not shared meaning | L03 (confirmed) |
| Between people: discussion can expose errors and pool information, under conditions | C11 (confirmed, full text) |
| Between people: discussion favours information all already hold | C12 (confirmed; a meta-analysis agrees) |
| Between people: a single "group intelligence" score is disputed | C14, C15 (partly) |
| Between people: pretence and picture skills tracked culture-specific experience | C06 (confirmed; experience not manipulated) |
| Between people: knowing who knows what | C16 (not checkable) |
| Institutions: a distributed task does not by itself make a distributed knower | S13 (confirmed) |
| Institutions: complex knowledge requires depending on experts | S15 (confirmed; an argument) |
| Institutions: community criticism is one route to objectivity | S11 (confirmed; philosophical) |
| Institutions: reward structures can keep poor methods in use | S24 (confirmed; model plus meta-analysis); S23 (partly; model) |
| Institutions: reforms have only "some evidence" behind them | S25 (confirmed) |
| Institutions: credibility can be distorted by prejudice and by excess | S19, S20 (confirmed; philosophical) |
| Institutions: that individuals reshape practices is asserted, not verified | L19 (partly); agenda Q3 open |

In the verifier's words, individual inference, memory and perception stay active constraints;
some error correction and some establishment of shared meaning happen in exchange and in
institutions, only under conditions. Nothing verified shows that the individual reasoner is
redundant or is not where reasoning happens.

## 5. Review recommendations against the decisions ledger

Reproduced in full from pass 2. Status words: **done** (where); **in brief** (id, and whether
the wording matches); **overtaken** (by what); **open, not in brief**. "Brief" is the ledger.

| Rec | Gist | Status | Brief id / note |
|---|---|---|---|
| 1.1 | Rewrite S02 (full value bijections, replacement and port-setting alignment); prove Derivation 1 corollary; hypothesis-drop controls | in brief, wording differs | B1 asks only whether to adopt S02 (and notes that the (K) checker is not built). The proof and the acceptance controls are not in the brief. Part 01 says the corollary already assumes bijection (L695). |
| 1.2 | Rewrite S03: one background definition; compatibility, nonempty anchors, exposure, scope inclusion; reprove Derivation 11 | in brief, wording differs | A7 (R1 vs R2), A8 (what may be background), B1. The review takes S03 as the starting point. Audit 07 and A7 instead say the baseline leaves R1/R2 open and the owner's intent decides. A7's recommendation is not S03 as written. Derivation 11 conditions are not a separate item. |
| 1.3 | (I2): define f̄ on g[Z] or state the totality assumption | in brief, wording differs | Only inside B1, as part of S09. S09 also bundles a (CT2) change that L4-09 rejects, so the (I2) clause has no separate decision. |
| 2 | Do not adopt S07; first test whether `Build` already rejects padding; else write a new clause with a witness and a near-neighbour control | in brief, wording differs | B1 cites L4-08 but gives no option to withdraw or replace S07 and no `Build` test. |
| 3.1 | Whose contract in (R) | in brief, matches | B6 |
| 3.2 | Lineage history type | in brief, matches | B7 |
| 3.3 | Population fixed before Derivation 3 | in brief, matches | B8 |
| 3.4 | Name transport and contract in surprise | in brief, matches | B9 |
| 3.5 | Resource-index ReasonUse or restrict recodings | in brief, matches | B10 (same two options) |
| 3.6 | Undeclared index = missing input | in brief, matches | A3 option 3 (CP-L6) |
| 4.1 | S04: include masked dependence or defend alternative | in brief, matches | A11. Its options 1 and 3 are the review's two choices. The brief recommends option 2, "report untested". |
| 4.2 | S05: restrict to in-scope solutions, incl. NC path | in brief, matches | A12 option 1 |
| 4.3 | S09: remove redundant restatements; don't call (CT2) refuted | in brief, wording differs | Only B1, which cites L4-09. There is no item to drop the redundant clauses. |
| 4.4 | S10: encode witness under one causal-abstraction definition (L3-06) | open, not in brief | B1's table calls S10 "mostly a note"; L3-06 is not cited. |
| 4.5 | S12: split proved, cited and conjectured; withdraw "exact FPT" (L3-04, L3-05) | open, not in brief | A15 and B12 cite S12 only for deadlines. L3-04 and L3-05 are not cited anywhere in the brief. |
| 5.1 | Rename `strict_baseline` or implement structural sentence | in brief, wording differs slightly | A2. The brief recommends renaming now and adding a literal mode after A7. The review does not see the R2 dependence. |
| 5.2 | No machine default for grain/boundary/continuity without a recorded assumption (L4-15) | in brief, matches | A3 option 3 |
| 5.3 | Choose `refuted` vs `unsettled` for missing scope | in brief, matches | A3 (recommends: unsettled if absent, refuted if silently excluded) |
| 5.4 | Deleted vs unstated behaviour in the IR | in brief, matches | A4 |
| 5.5 | Declare five-variant QueryAST as a deliberate restriction | in brief, matches | A9 option 1 |
| 5.6 | Mark unimplemented tools (Part VI support) as absent | in brief, matches | C9 (goes ahead unless the owner objects) |
| 5.7 | Keep original contract and evaluator ids after failure or narrowing | in brief, partly | A13 covers contract ids. Evaluator ids are not in the brief, and the harness has no evaluator-id concept. |
| 6.1–6.5 | Notes 22, 23, 27: claim-fidelity review; evidence matrix; revise chapters 09, 11–13; cluster-E agenda questions; report limitations and CFS section | open, not in brief | The brief covers semantics only. No `review/`, `reports/`, `agenda/` or matrix file changed after `d23ea42`. The search plan says "Cluster E has no chapter yet". ADR-0006 applies: these are evidential layers, so the CFS material goes only in the marked relation section, and their authors may not read `semantics/`. |
| 6 (24–26) | Treat supplementary notes as a start; finish topics 24–26 | overtaken | The repository now has its own notes 24, 25 and 26 with verification records (commits `13c75fa`, `3aa82a2`, `f433664`). |
| 7A | Map-class / power-set fidelity experiment | open, not in brief | Related to agenda Q-37 (a bound on alignment maps). |
| 7B | Translation-fidelity experiment | open, not in brief | |
| 7C | Method-construction experiment | open, not in brief | |
| 7D | Interactive-criticism experiment | open, not in brief | It would inform B10, which says the evidence does not choose the form. |
| 7E | Evaluator-revision audit | open, not in brief | |
| W1 | Keep Derivation 3's population qualification | consistent with brief; no decision needed | B8 adds a timing rule and does not remove the qualification. |
| W2 | Keep full structural non-restatement clause | in brief, matches | A2 |
| W3 | Do not call empty tasks a (CT2) counterexample | consistent; no separate item | B1 cites L4-09. |
| W4 | Graded standard is not a refutation of exact fidelity | consistent; no decision needed | Already in the baseline (L365). B3 concerns coverage, not this. |
| W5 | Failed paradigms do not refute a class with no membership claim | consistent; no decision needed | L771 |
| W6 | Do not replace baseline before proof, controls, approval | consistent | ADR-0005; B1 ("nothing approved") |
| M | Next milestone named "Audit 07" | open, not in brief; name clash | See finding 2. |

(In this table "Part 01" is pass 1, "L695" is line 695 of the baseline, and "finding 2" is
pass 2's finding that "Audit 07" is already taken.)

## 6. Candidate additions to the decisions ledger

Open decisions the verifiers identified that the ledger does not yet hold, duplicates merged.
None has options or a recommendation yet; nothing here is approved. "P1" is package 1 and "P2"
package 2; file paths are inside each package.

| Id | Decision in one plain sentence | Source (this audit; package file) | Touches |
|---|---|---|---|
| X1 | Decide CFS-S02 on its own: full value bijections, replacement and port-setting alignment, a proof of the Derivation 1 corollary, hypothesis-drop controls. | §3.1, §5 rec 1.1; P1 `review/07` §1.1 | B1 |
| X2 | After A7, state Derivation 11's conditions: compatibility, nonempty anchors (empty-anchor case unanalysed), exposure, scope inclusion in the category sentence (line 234). | §3.1, §5 rec 1.2; P1 `review/07` §1.2 | A7, A8, B1 |
| X3 | Split CFS-S09 so the (I2) domain clause and dropping redundant metric/Lipschitz clauses are decided apart from the (CT2) change L4-09 rejects. | §3.1, §5 recs 1.3, 4.3; P1 `review/07` §1.3, §4 | B1 |
| X4 | Withdraw or replace CFS-S07, after testing whether `Build` already rejects padding; give any new clause a witness and a near-neighbour control. | §3.1, §5 rec 2; P1 `review/07` §2 | B1 |
| X5 | Encode CFS-S10's CA-2 witness under one named causal-abstraction definition before calling it verified (L3-06). | §5 rec 4.4; P1 `review/07` §4 | B1 |
| X6 | Make CFS-S12 separate proved, cited and conjectured complexity results and withdraw "exact FPT" (L3-04, L3-05). | §5 rec 4.5; P1 `review/07` §4 | B1, A15, B12 |
| X7 | Record who wrote an account's evaluator, and keep evaluator ids after failure or narrowing as contract ids are kept. | §3.3, §5 rec 5.7; P1 `review/07` §5, `review/05` §5 | A13 |
| X8 | Declare or restrict the translation maps admitted in fidelity, against arbitrary-map triviality, and test this (experiment 7A). | §3.3, §5 rec 7A; P1 `review/07` §7A, `review/05` §2 | none |
| X9 | Give informal requirements a place, since targets and transports are defined only between organizations. | §3.3; P1 `review/05` §5 | none |
| X10 | Decide whether to run any of experiments 7B–7E (translation fidelity, method construction, interactive criticism, evaluator revision). | §5 recs 7B–7E; P1 `review/07` §7 | B10 (7D) |
| X11 | Define `ProducesVia` (line 553) and the license Lic in (K2) (line 495), which the baseline uses but never defines. | §3.3, §4.5; P1 `review/05` §3; P2 `notes/04` §7 | none |
| X12 | Record provenance as a layered history of distinct events, including institutional authorization (in tension with line 89 unless modelled as Lic); pass 4 calls layered provenance new, while pass 9 finds four of its five kinds already in the baseline. | §3.4, §4.5; P1 `review/04`; P2 `notes/04` §7 (I2) | B7, C6 |
| X13 | Distinguish joint commitment, a group attitude, from the sum of members' states. | §4.5; P2 `notes/04` §7 (I5) | none |
| X14 | Count receipts sharing an upstream source once, with a rule for counting receipts, without which independence changes no verdict. | §4.5; P2 `notes/04` §7 (I6) | none |
| X15 | Record which rival each added job rules out, beyond line 409. | §3.4; P1 `review/04` §1 | none |
| X16 | Require a mechanistic justification for what Θ supplies. | §3.4; P1 `review/04` §2 | none |
| X17 | Synthesise cluster E (notes 22, 23, 27) into chapters, matrix, report and agenda, under ADR-0006. | §3.3, §5 recs 6.1–6.5; P1 `review/07` §6 | none (evidential layers) |
| X18 | Decide whether any package reference enters `bibliography/references.bib` through the normal pipeline, after settling key clashes and removing review DOIs. | §3.4, §4.1; P1 `supplementary/references.bib`; P2 `references/references.bib` | none |
| X19 | Check claims resting on package 1's books (for example interactive reasoning and post-hoc reasons from *The Enigma of Reason*) against the books before any use. | §3.2–§3.4, §4.5; P1 `review/04` §4; P2 `notes/04` §7 (I4) | none |
| X20 | Take up the review's consolidated formal amendment as a milestone, and name it so as not to clash with audit 07. | §3.2, §5 row M; P1 `review/07`, "Suggested single next milestone" | B1, B2 |

## 7. What was not checked

**Package 1.**

- Derivation 11: no full model of a single-reading counterexample and no proof that none
  exists (only the step at line 777, under one reading); the empty-anchor case was not
  analysed. Audit 05's S04 and S05 scripts, the 459 passing tests and the audit 06 reruns were
  not re-run.
- Eighteen literature rows were checked only for the topic's presence in the notes, not for
  whether the notes support the reading. Research gaps 4–6 and the hard-to-vary audit's
  harness claims (narrowing guard, receipts) were not checked.
- The books were not available, so chapter- and page-level attributions could not be checked.
  Korf (1980), Gick and Holyoak (1980, 1983) and Novotná and Libal (2022) had no abstract; the
  OECS "Analogy" entry and the package's search logs were not examined.

**Package 2.**

- Whether books without a DOI exist as printed; page, volume and issue numbers; original data
  for reprints. The comparison with the package's stored records used its register file, not its raw records.
- Many books were checked only against secondary descriptions or not at all (among them
  Vygotsky, Scribner and Cole, Suchman, Luria, Bruner, *The Enigma of Reason*, Grice, Sperber
  and Wilson, Berlin and Kay, Hymes, Silverstein). Only one full text was read (Bang and Frith 2017).
- No abstract: Apicella et al. 2020, Hollingshead 1998, Wegner 1987, Kronmüller and Barr 2015
  (L08), and Bates and Gupta 2017, a likely further challenge to the collective-intelligence
  factor, unread. Sociology rows S01, S02, S04, S07 and S08 had no reachable description;
  Collins 1990, Sztompka, Lynch, Merton, Habermas and de Ridder were not checked.
- Candidate counter-evidence left out because unread: Everett and Madora (2012); a 2024
  comment replying to Budak et al.; "Is preregistration worthwhile?". One encyclopedia host was
  unreachable and two search services were exhausted or rate-limited.
- Pass 9 re-checked no source; every evidence verdict is inherited with its limits. It scanned
  ledger group A only for boundary, input and narrowing items, so a missed match is possible.

**Across all passes.** The verifiers did not check each other, and the owner has not reviewed
this audit. Whether the baseline should gain any addition is the owner's decision.
