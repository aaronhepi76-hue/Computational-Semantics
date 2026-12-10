---
title: "Audit 06: a reader's guide compared with the baseline, and three doubts about the kernel"
created: 2026-12-10
status: draft
baseline: "semantics/claude_fable_semantics.md (785 lines; not edited)"
method: "LLM-assisted. Four steps by separate agents: (1) one reading that checked each comparison claim against the baseline and the book text; (2) an independent check that tried to refute each doubt about the code by reading the baseline, the specs and the IR and kernel, and wrote a hand-off of experiments; (3) the experiments, written and run by a separate executor (scripts in 06_repro/); (4) a judging pass that read the scripts, re-ran all five, compared the outputs with the recorded ones, spot-checked the comparison verdicts and wrote this file. Not yet reviewed by the repository owner."
---

# Audit 06: a reader's guide compared with the baseline, and three doubts about the kernel

Nothing in this file edits the baseline, a spec, the IR or the kernel. Where a change could
follow, it is stated as a decision for the owner or as a candidate proposal for the author's
approval (`ADR-0005`). This file is not evidential content for the literature review.

## 1. Scope and method

**What was compared.** Two texts.

- The **baseline**, `semantics/claude_fable_semantics.md`. Line numbers below are lines of
  that file.
- The **book**: a user-supplied reader's guide to the baseline, "The Architecture of
  Explanation: A Reader's Guide to the Fable Semantics Revision", First Edition (Revision
  1.3), Version 1.0.0, 237 pages. The PDF is not held in the repository. Its extracted text
  was kept only in a git-ignored working area for this audit. "Book line" below means a line
  of that extracted text. These numbers serve this audit only and cannot be checked from the
  repository. The book cites the baseline as `Rev 1.3:NNN`. That number is the repository
  line minus 12.

The book cites companion files: verification logs, test scripts, a gap guide and a change
list. None is in the repository (`git ls-files` finds none). So the claims the book takes
from them could not be checked. This covers its property-test counts and its "Closed" gap
statuses.

**Claims checked.** A claims list (working input, git-ignored) held 30 comparison claims in
nine groups (ID, D, N, O, C, I, R, V, A). It also held six possible loose spots in the
baseline (group L) and three doubts about the repository's own code (group K). Each claim is
one reader's reading and was treated as possibly wrong.

**Steps.**

1. *Comparison check.* One agent read the baseline in full. It then searched the book text
   with whitespace collapsed and gave each claim a verdict: confirmed, partly, refuted or
   cannot check. A "partly" verdict comes with corrected wording.
2. *Refutation attempt on K1 to K3.* A second agent read the baseline, specs 02 and 03, the
   IR (`src/fable_harness/ir/`), the kernel (`src/fable_harness/kernel/`) and the notation
   probe (`docs/superpowers/spikes/2026-12-09-notation-probe/`). It tried to refute each
   doubt. It settled K3 by reading and specified five experiments for K1 and K2.
3. *Experiments.* A separate executor wrote and ran the scripts in `06_repro/`
   (`e1_reproduce.py` to `e5_query_sweep.py`, with `_common.py` and `_case2.py`). It
   recorded the output in `06_repro/out/*.json` and did not judge the results.
4. *Judging (this file).* All five scripts were read and re-run. Their JSON output was
   compared with the recorded output after removing timing fields: all five files are
   identical. At least eight step-1 verdicts were spot-checked against the baseline and the
   book, among them every confirmed claim in groups D and O. The K3 quotations were checked
   against the baseline, the specs and the code.

**Naming of the probe encodings.** The probe's six encodings are called P1 to P6 here, in
the order of `data/encodings.jsonl`. P1 and P2 encode question Q1, P3 and P4 encode Q2, and
P5 and P6 encode Q3. The probe's own cell identifiers are in that file.

## 2. The book compared with the baseline

**Counts (30 claims, groups ID to A):** confirmed 17, partly 13, refuted 0, cannot check 0.
The judging pass spot-checked 18 of the 30 verdicts and disagreed with none. Its checks
covered ID1 (two citations), D1, D2, D3, D4, N1, N4, O1, O2, O3, O4, O5, C3, I1, R2, A1, A2
and A3. Claim A3 is partly uncheckable: the test counts it concerns come from files the
repository does not hold.

The table gives each claim's final verdict. For "partly", the last column gives the
corrected wording. Book quotations are short and taken from text with whitespace collapsed.

### 2.1 Identity of the base text

| Claim | Verdict | Finding (corrected wording where partly) |
|---|---|---|
| ID1. The book is built on the baseline's text | confirmed | All 8 `Rev 1.3:NNN` citations and about 60 other line citations equal the repository line minus 12. Example: `Rev 1.3:656` gives line 668, Attack C. The 29 tagged displays and 9 inline laws match the book's appendix lists. The quoted equations match. |

### 2.2 The book states a condition more strongly (group D)

| Claim | Verdict | Finding (corrected wording where partly) |
|---|---|---|
| D1. Owned capability | confirmed | Line 593 says `Can` "requires an owned retained realization or …" (a necessary condition). Book line 4229: "a system owns capability ( Can ) for task T if and only if either of two physical conditions holds". |
| D2. Composition | partly | The book three times says faithful transports compose "unconditionally" (book lines 1160, 1193, 7474). This drops the baseline's hypothesis (line 775) that t′ is faithful on the translated contract (τ×σ)[C]. But its main statement (book line 1170) keeps a looser form, "with matching contracts". So the book contradicts itself rather than being uniformly stronger. |
| D3. Scrutinizability | confirmed | Line 613 asks only that "criticism can be directed at it". Book line 5275 requires that the target "receives genuine criticism carrying bearing ( (K1) )". |
| D4. Critical episode | confirmed | Line 532 asks for "a content-sensitive response". Book lines 4667 and 4760 gloss this as ReasonUse ("difficulty + pre-existing target + objection + ReasonUse"). ReasonUse (line 490) carries further conditions. |
| D5. Deployment | partly | The book adds "owned" and "inside boundary β" to Deploy's capability clause (book line 4401). Deploy is already indexed by β (line 508) and points to Part XII, where capability is attributed under a boundary and owned capability is defined (lines 591, 593). So the book spells out a link the baseline only implies. The baseline does not say that "retained capability" there means `Can`. |
| D6. (CT4) read as defining possibility | partly | In prose (book line 5143) and in Figure 13 (book line 5501) the book reads (CT4) as if it defined possibility. Its formal statements (book lines 5250, 7269) give the baseline's inclusion (line 600). Baseline line 597 is itself worded so that it invites the definitional reading. |
| D7. Tide bell, "100% reliable natural information" | partly | The book calls the baseline's all-or-nothing "information" by the name "natural information". Once (book line 971) it glosses identification as "100% reliable". Book line 964 says the all-or-nothing (I1) sense is meant, so no graded quantity is introduced. Still, the percentage invites the graded reading, which the baseline reserves for a declared measure (line 425). |

### 2.3 The book states something more narrowly (group N)

| Claim | Verdict | Finding (corrected wording where partly) |
|---|---|---|
| N1. Obligation in the question | confirmed | Line 186: "the set of obligations being addressed or protected". Book line 813: "An optional practical goal attached to the question". |
| N2. Query | confirmed | Book line 811 drops "component structure" and the codomain from line 180. The book's formal pointer (book line 1063) does not restore them. |
| N3. Edits as "pokes" | partly | The book often calls edits "pokes" (14 uses, e.g. book lines 534, 1109). Its defining passage (book line 534) still lists non-physical edits such as changing a rule, so the narrowing is one of metaphor and emphasis. The book does not restate line 71: "An admitted change need not be a physical intervention." |
| N4. Value domains (minor) | confirmed | Book line 2041 adds "downstream" (and "if and only if") to line 281. "Downstream" is a derived role in the baseline (lines 135 to 138), so the book's rule is narrower. |

### 2.4 The book leaves out a condition (group O)

| Claim | Verdict | Finding (corrected wording where partly) |
|---|---|---|
| O1. (EK) | partly | The book's (EK) leaves out `c ∈ Result(Δ)` (line 552) entirely; "Result" does not occur in the book. It replaces the explicit ordering conditions ξ ≺ ξ′ ⪯ e and e_c ⪯ e (line 551) with informal phrases. In particular, nothing in the book requires the repair and the origin event to come before the episode's delimiting event e. |
| O2. (U1), (U2) | partly | The book keeps χ and bounds it by usability (book lines 5411 to 5422, 5626). It leaves out the `Enable(s, ·, χ)` conjunct ("Enable" does not occur in the book) and the initial state ξ₀. Its (U2) also leaves out I_p and C_I (lines 628, 631). |
| O3. Part VI rules | confirmed | Neither "the supports assessed are the ones actually written" (line 391) nor the rule for a reassigned component (line 403) appears. Searches for "actually written", "reassign", "new candidate" and "Criticality" find nothing. |
| O4. Witnesses | confirmed | The rule that "a later record derived from the carrier is not a second, independent witness" (line 279) is absent. Searches for "independent witness", "later record", "derived from the carrier", "present access" and "provenance when" find nothing. |
| O5. Constitutive conjecture | confirmed | "Constitutive conjecture" occurs once, in passing (book line 6880). The four-part content of line 39 is never stated. Searches for "changes they admit", "change-fidelity alone" and "counts against the conjecture" find nothing. |

### 2.5 The book merges things the baseline keeps apart (group C)

| Claim | Verdict | Finding (corrected wording where partly) |
|---|---|---|
| C1. Omission restriction | partly | In some places (book lines 1595, 5005, 5048) the book takes the omission restriction from the primitive 𝒩, which the baseline does not do. There it also drops "set by a default" and "conventional" (line 435). Elsewhere its list of declared inputs (book line 6571) keeps the restriction separate and "normative or conventional", as lines 435 and 650 do. So the book is inconsistent. |
| C2. Normative relation widened | confirmed | Book line 261 makes 𝒩 cover "worth, duty, or merit". The book adds a terminal/instrumental distinction (book lines 4984, 5692). Lines 53, 561 and 646 have neither. |
| C3. Time index as a further index | confirmed | Book lines 268, 454, 6552, 6654 and 6744 add the time index to the four declared indices ("plus time index for reactive histories"). The baseline mentions a time index only in the reactive-history clause (line 607). |

### 2.6 Class definitions turned into verdicts about particular things (group I)

| Claim | Verdict | Finding (corrected wording where partly) |
|---|---|---|
| I1. "Verdict: YES / NO" on named systems | partly | The book gives four "Verdict: YES" and **three** (not two) "Verdict: NO" (book lines 2827 to 2910). It asserts the systems' provenances as given. But it repeats the baseline's disclaimer (book line 249), and the baseline itself uses pump and regulator examples (line 277). So the conflict is with the spirit of line 49 when applied to particular real systems. No stated rule is contradicted. |
| I2. Named historical persons placed in classes | confirmed | One named person is said to satisfy owned (G) and a creative critical episode (book lines 4811, 4839, 5563). Another is said to satisfy (EK) (book lines 4800, 5038). Both statements are declarative and go against lines 49 and 771. |

### 2.7 Same conclusion, different reason (group R)

| Claim | Verdict | Finding (corrected wording where partly) |
|---|---|---|
| R1. Phlogiston | partly | In its Chapter 3 example (book line 976) the book says the textbook carries no information "because phlogiston does not exist". The baseline gives no such reason. The book's Chapter 7 treatment (book line 2643) gives the baseline's structural reason: no faithful transport from the world to the false content (lines 275, 425). |
| R2. Precedence | confirmed | Book line 3640: "Because physical causation moves forward without loops, causal precedence is acyclic". Line 480 only stipulates acyclicity. Line 129 ("Cyclic constraints are admitted") keeps acyclicity a property of histories, not of organizations. |

### 2.8 Vocabulary and structure the book adds (group V)

| Claim | Verdict | Finding (corrected wording where partly) |
|---|---|---|
| V1. Added vocabulary | partly | The book adds "natural information", "cospan", "global section", "sheaf", "Lawvere metric-enriched" and a Constructor Theory attribution to two named authors. The baseline uses none of these. But it does use the related terms "solution presheaf", "limit" (line 127), "information" (line 425) and "constructor attribute" (line 581). The book presents the Lawvere and sheaf tools as outside the theory (book lines 1872, 5815, 6909). |
| V2. Six-tier dependence ladder | confirmed | Book lines 6618 to 6689 give six tiers with A/B sub-tiers and place inline laws in them. Line 654 is a single prose order that does not name the inline laws. |
| V3. Two nested branches of membership classes | partly | Both nestings follow from the baseline's definitions: (EK) includes a creative critical episode (line 550), and (U3) includes (RC) (line 634). The book adds only the branch names (book line 7033) and a claim of strict inclusion (book line 5563). |

### 2.9 Quotation and authority (group A)

| Claim | Verdict | Finding (corrected wording where partly) |
|---|---|---|
| A1. "by the paper's length" | confirmed | Book line 6755: "Nothing is protected by notation, by the paper's length, or by any version label". Line 662 says "by the availability of this document". The book reports this as what Part XV states, without quotation marks. |
| A2. "named verbatim as the most exposed case" | confirmed | Book line 6774. Line 666 says "the exposed case". |
| A3. "Closed" statuses and test counts | partly | The book's gap statuses and test counts come from companion files the repository does not hold, so they cannot be checked here. The book sometimes runs test counts together with proofs (book lines 1170, 1193). But it also states the fallibilist caveat (book line 6815), so the tests are not presented only as confirmation. |

### 2.10 Found in passing (not in the claims list)

- The book's dependence order (book line 6748 and its Tiers 4B and 5A) puts (K1) to (K3)
  above (R) and Deploy above usability. In the baseline (line 654), (K1) depends on (E)
  only, and Deploy depends on (R) and (CT1), with no dependence on usability.
- Book line 1164 refers to Revisions 1.1 and 1.2, which the baseline does not record. This
  could not be checked.

## 3. Loose spots in the baseline

None of L1 to L6 is covered by CFS-S01 to CFS-S12 in
`semantics/spec/01_cfs_strengthening_proposals.md`. A search of that file for lineage,
surprise, ReasonUse, recoding, tractability, population and unsettled finds nothing. Where a
loose spot is real, the text below phrases it as a candidate proposal for the author's
approval. These are not edits.

| Spot | Real? | Covered by | Note |
|---|---|---|---|
| L1. Whose contract in (R) | yes | none (CFS-S03 is adjacent but treats Derivation 11 only) | Lines 265 and 268 make the transport t: Org_ℓ(o) → c faithful on "c's contract". Part V (lines 180, 299 to 301) states fidelity on a contract of the source organization. No rule carries a contract on the content back to the carrier. |
| L2. Lineage history | partly | none | Line 559 calls the history "the record of comparisons among the variants". Line 240 makes H a set of edit–boundary pairs, H ⊆ C. Read charitably, the comparisons are retention events at the pairs of H, so the gap is in the wording and the typing. |
| L3. Population fixed before a test | partly | none | Line 607 gives a membership criterion for the population. But nothing requires the population to be stated before Derivation 3 is applied, whereas scopes and normal conditions must be fixed in advance (lines 200, 252). |
| L4. Surprise | partly | none | The restriction to selected or induced transports (lines 285 to 289) is a stated design choice. The smaller looseness has two parts. Derivation 4 (line 719) glosses C as "changes the world admits", while line 198 makes a contract a declared subset. And line 288 does not say which transport and contract the fidelity failure is judged on. |
| L5. ReasonUse and recoding | yes | none | Line 490 requires content-preserving recodings to go to the same transition. Line 472 says recodings can differ in tractability for a reader with given resources. ReasonUse has no resource index, so a resource-bounded responder can fail ReasonUse for a reason that line 472 treats as expected. |
| L6. Indices that are also inputs | partly | none | Boundary and continuity appear both as declared indices (line 652; not truth-apt, line 53) and as declared inputs whose absence leaves a verdict unsettled (line 650). For the contract the overlap is partial: line 650 lists its scope and the appropriateness of a restriction, not the contract itself. |

Candidate proposals (for the author's approval, not edits):

- **CP-L1.** State in (R) whether "c's contract" is a contract on the content, carried back
  to Org_ℓ(o) by a stated rule, or a contract on the carrier's organization under the
  usual reading of Part V.
- **CP-L2.** Give the lineage history of line 559 the same type as H in line 240. Or state
  how a record of comparisons determines a set of edit–boundary pairs.
- **CP-L3.** Add to Part IV or XII a timing rule for the population that matches the rule
  for scopes and normal conditions. Or say explicitly that no such rule is intended.
- **CP-L4.** In the definition of surprise, name the transport and contract on which
  fidelity fails. Align the wording of Derivation 4 with line 198.
- **CP-L5.** Say whether ReasonUse's recoding clause is relative to the responder's
  resources. One option is a resource index, as line 472 requires for tractability claims.
  Another is to restrict the clause to recodings the responder can apply.
- **CP-L6.** State how a declared index relates to a declared input. For example: an index
  that has not been declared counts as a missing input in the sense of line 650.

## 4. The three doubts about the code

### K1. Missing declared input: "unsettled" or "refuted"?

**What the baseline says.** Line 650 (declared inputs) includes "the scope of a contract
and what makes a restriction appropriate (Part III)". It ends: "where the input is missing,
the verdict is unsettled and the semantics says so rather than choosing the input from the
verdict wanted." The baseline also pulls the other way. Line 327 says every excluded edit
"is excluded by a stated scope, not silently". Line 345 says a silently narrowed contract
"fails non-vacuity", which supports "refuted".

**What the specs say.** Spec 02, line 610 (VerdictEnvelope semantics, item 4): "`unsettled`"
when a "declared input (`O`, `P`, `scope_exclusions`, `normal_conditions`, …) is missing or
incomplete". Spec 03, line 39, says the same for missing Θ, 𝒩 or declared inputs.

**What the code does.**

- No code path in `src/fable_harness/kernel/` builds a verdict with status `unsettled`. The
  word appears only in the `Literal` type of the two `_make_verdict` helpers
  (`f2_a_nc_nv.py` line 129; `f1_portfolio.py` line 1943). Both always set
  `unsettled_reasons=[]` (`f2_a_nc_nv.py` line 150; `f1_portfolio.py` line 1959).
- `eval_nonvacuous` (`f2_a_nc_nv.py` line 3839) returns `refuted` with defect kind
  `silent_exclusions` (line 3994) when an admitted edit is outside C and has no
  `ScopeExclusion`. `check_account` (line 4061) passes this through. Its
  `require_scope_exclusions` flag (line 4072) turns the check off.
- `QuestionIR` (`ir/question.py` lines 101, 103) makes `scope_exclusions` and
  `obligations_O` required fields. Leaving one out raises a validation error. An empty list
  is accepted without comment.
- When no indices are passed, `_default_indices` (`f2_a_nc_nv.py` line 117) fills boundary
  and continuity with `"declared_default"`. It does not report this as unsettled.

**Evidence.** Command: `python3 semantics/audit/06_repro/e4_missing_input.py`. It was re-run
in the judging pass, and its output is identical to the recorded output. The start case is
the constructed case of Experiment 2 in its fallback form (Γ = cu, cf, ch, cw, cv). Its
summary lines:

```
start_2a_fallback_form status=certified NonVacuous=True ... unsettled_reasons=[]
4a status=refuted NonVacuous=False nv_defect_kind=silent_exclusions ... unsettled_reasons=[]
4b status=certified NonVacuous=True ... unsettled_reasons=[]
4c status=certified NonVacuous=True ... unsettled_reasons=[]
4d status=refuted NonVacuous=False nv_defect_kind=silent_exclusions ... unsettled_reasons=[]
4e scope_exclusions field left out False ValidationError 1 validation error for QuestionIR
4e obligations_O field left out False ValidationError 1 validation error for QuestionIR
4f status=refuted NonVacuous=True ... unsettled_reasons=[]
```

The runs were:

- **4a.** The pair (del_w, b0) was removed from C and no scope exclusion was given. Result:
  `refuted`, with counterexample "Admitted edit(s) ['del_w'] excluded from C without stated
  ScopeExclusion."
- **4b.** A scope exclusion was added. Result: certified.
- **4c.** The scope check was turned off. Result: certified without the input.
- **4d.** `eval_nonvacuous` called directly. Result: `refuted`, missing edit `del_w`.
- **4e.** The question was built without one of the two fields. The IR refused to construct
  it, so no verdict was given.
- **4f.** k_cu was left out of Γ and both background lists. Result: refuted, on F2 and A.

No run returned `unsettled`. The script does what the hand-off asked.

As for the six probe verdicts, none depends on a line-650 input that was missing. In every
probe encoding, all admitted edits are in C, and NonVacuous was true in all six. The step-2
reading of this point was checked against the E1 output.

**Verdict: partly.**

- *Confirmed:* the kernel never answers `unsettled`. When the scope of the contract is
  missing, it answers `refuted`. Experiment 4a could have shown `unsettled` and did not.
  This conflicts with spec 02 line 610 and spec 03 line 39 whatever one makes of the
  baseline.
- *Not shown:* that the baseline calls for `unsettled` in this case. Lines 327 and 345
  support `refuted` for a silent exclusion, and line 650 supports `unsettled`. The baseline
  does not settle which governs.
- *Not supported:* that the probe's six `refuted` verdicts are instances of K1.
- *Out of scope for line 650:* the clause about a part whose behaviour "has not been
  stated". The baseline has the interpretation supply each component's relation as part of
  D (lines 113 onward). An unstated relation is not among the inputs line 650 lists. That
  half belongs to K2.

### K2. Unstated parts written as unconstrained make non-circularity fail

**What the baseline says.** Line 325 (non-circular dependence): "There exists (a,b) ∈ C
that removes or replaces a nonempty block of Γ … and that does not itself set the queried
port, under which the answer profile changes or ceases to be determined in the claimed way."
Line 127: "A deleted component imposes the full relation on its ports." Line 433 says the
same of a deletion, adding that it "would leave the effect unconstrained rather than absent".
Neither line licenses the full relation for a part whose behaviour was never stated.

**What the code does.**

- `RelationSpec` (`ir/organization.py` line 50) is `ExtRel | SymFiniteRel | SMTRel |
  FullRel`. `FullRel` (line 44) has the docstring "Total footprint relation used for
  component deletion and exogenous inputs". So "not stated" cannot be told apart from
  "unconstrained".
- In mode `strengthened_v1`, `eval_noncircular` (`f2_a_nc_nv.py` line 2519) applies the NC++
  clause of CFS-S01. Spec 03 §4.3 calls the relevant part NC-2b′; the code labels it
  "NC-2b". NC-2b′ requires a pair whose edit changes the factor's answer and does not "touch
  only clamps". A component k is a clamp when k alone already gives the target's baseline
  answer (spec 03 line 239; rule NC-F, line 232). The failure branch observed here is the
  one whose reason string reads "lacks answer variation outside standalone clamping
  component(s)" (`f2_a_nc_nv.py` line 3635). This audit calls it branch (iv).

**Evidence.** All five scripts were re-run, and the outputs are identical to the recorded
ones.

- **E1.** `python3 semantics/audit/06_repro/e1_reproduce.py`
  - All six `check_status` strings match `data/encodings.jsonl` character for character.
  - In all six, `strengthened_v1` refutes with NC-2b branch (iv), and the clamping
    components equal the whole factor. `strict_baseline` refutes with NC-3, with the reason
    "No contract edit replaces a block of Gamma while altering the query answer."
  - At every pair whose edit sets no queried port, the answer profile on D is the same set.
    This was computed by brute-force enumeration and cross-checked against the kernel's
    finite evaluator wherever that evaluator answered.
  - Components with baseline `full_rel`: 7, 9, 8, 6, 3 and 5 in P1 to P6, 38 in all,
    matching the probe report's "38 of the 43 parts".
  - Most edits that set no queried port are no-ops at the relation level, and the rest act
    on parts whose effect another unconstrained part absorbs.
- **E2.** `python3 semantics/audit/06_repro/e2_contrast.py`. This is a constructed case:
  y = m, m = u, and the edits are set_u1, rep_f and del_w.
  - In the main configuration, 2a failed F1 (counterexample k_cf, edit 1, forward). The one
    allowed fallback was therefore used (k_cu moved into Γ).
  - Fallback results: 2a and 2b certified. 2c (the output part `ch` unconstrained) and 2e
    (the probe's pattern) were refuted, NC-2b (iv), and `strict_baseline` also refuted
    them with NC-3. In 2c and 2e the profile is {0,1} at every pair.
  - In 2d (the upstream part `cf` unconstrained at baseline, while `rep_f` still gives it
    m = 1), `strengthened_v1` refutes with NC-2b (iv) and lists every Γ component as a
    clamp. Yet the profile moves from {0,1} to {1} under `rep_f`, an edit that replaces a
    block of Γ and sets no queried port. `strict_baseline` certifies 2d, with the warning
    `BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK`.
  - The scripts do not show why every component counts as a clamp in 2d. It is consistent
    with the clamp definition: when the baseline answer is the whole domain {0,1}, any
    single component already "gives" it. This is an inference, not an observation.
- **E3.** `python3 semantics/audit/06_repro/e3_probe_stated.py`. Query, contract, Γ and
  background were held fixed.
  - P5: in 3A-1, NC-2b (iv) remains and F1 becomes false. In 3A-2, NonCircular becomes true
    in both modes, but F1 is false.
  - P3: in 3B-1, NC-2b (iv) remains with clamp `k_guard1` only, while `strict_baseline`
    certifies. The edit `replace_step1_guard` replaces a block of Γ and changes the profile,
    yet the strengthened clause refutes. In 3B-2, NonCircular becomes true in both modes,
    and F1 is still false with the original counterexample.
  - No variant reaches `certified` at the level of `check_account`.
- **E5.** `python3 semantics/audit/06_repro/e5_query_sweep.py`. 45 single-port production
  questions were posed across the six encodings. NonCircular was true for 0 of 45, all with
  branch (iv). `strict_baseline` refuted 43 and certified the two P3 questions over `phi1`
  and `phi2`, with the clamp warning. No question was classified `misposed`.

**Whether the scripts test what was asked.**

- E1, E2, E3 and E5 follow the hand-off. E2 used the one fallback the hand-off allows and
  records both configurations.
- The answer profile was computed by an independent enumeration rather than by the kernel's
  `finite_proj_set`, which returns nothing for symbolic relations. The hand-off allowed
  this.
- E5 varies the question only over single-port production questions. "Whatever the question
  is" was therefore tested on that family only.

**Verdict: partly (core confirmed).**

- *Core confirmed.* On the probe material, non-circularity fails because of how the parts
  were encoded, not because of the questions. Each of three experiments could have refuted
  this and did not:
  - 2c could have certified;
  - E5 could have found a passing port;
  - E3 could have left NonCircular unchanged. In fact, stating behaviour flipped it in 3A-2
    and 3B-2 with the question held fixed.
- *Qualification 1: the mechanism is broader than stated.* The constant answer comes from
  three things together: unconstrained parts at or upstream of the output, edits that
  replace `full_rel` by `full_rel`, and edits on queried ports, which the baseline's own
  clause excludes.
- *Qualification 2: a second cause.* The strengthened clamp rule refutes even where an
  admitted edit replaces a block of Γ and moves the answer (2d, 3B-1). `strict_baseline`
  certifies both.
- *Qualification 3: the six verdicts are not fully explained.* "The six `refuted` verdicts
  follow from the encoding" holds for NonCircular only. F1 is false in P2, P3 and P6 and
  stays false in every P3 variant. Why was not traced. E2's main configuration shows F1
  failing even in an exact mirror when a component sits in the subnetwork background.
- *Qualification 4: strict mode.* Under `strict_baseline`, "whatever the question" fails
  for 2 of 45 questions.

### K3. Question kinds

**What the baseline says.**

- Line 180: "𝒬 is a specified set-theoretic operation on D, its solutions and its component
  structure, with codomain Y_p".
- Line 190 lists "production, identification, obstruction, rule-status or
  purpose-achievement" as kinds of question. These kinds are "fixed by the type of 𝒬 and
  the shape of C, not by a label". Nothing says the list is exhaustive.
- Part VI (lines 379 to 409) defines (S), (B) and (D) over a candidate account and "a
  declared restriction operation" (line 379), not as queries of a question.

**What the spec and code do.**

- `QueryAST = Union[QProd, QId, QObs, QRule, QPurposeAR]` (`ir/question.py` line 82).
- Spec 02 §2.5 (heading at line 250; line 252) and spec 03 line 217 call this "the closed
  5-variant `QueryAST`".
- Spec 02 invariant I-01 (line 49) gives the reason: queries "MUST parse into closed
  Pydantic ASTs". No spec sentence says that this narrows line 180.
- The finite non-circularity path accepts only `QProd`, `QRule` and `QId`
  (`kernel/finite_eval.py` line 1464).
- Part VI is routed to a separate tool. `CheckSupportInput` (`ir/mcp_schemas.py` lines 139
  to 150) is registered as `check_support` (line 213). No handler for it exists anywhere in
  `src/`: a search finds only the schema and its export in `ir/__init__.py`.
- `tests/fable_harness/normative_coverage.json` marks W4-02, W4-03 and W4-04 as "pending
  Milestone M3 clingo_support.py". No file of that name exists under
  `src/fable_harness/kernel/`.

**Evidence.**

- Commands: `grep -n "QueryAST\s*=" src/fable_harness/ir/question.py`;
  `grep -rn "check_support\|CheckSupportInput" src --include=*.py`;
  `grep -n '"W4-0[234]"' -A6 tests/fable_harness/normative_coverage.json`.
- The quotations from steps 1 and 2 were checked line by line against the baseline
  (lines 180, 190, 379, 391, 403), spec 02 (lines 49, 250, 252, 610), spec 03 (lines 39,
  217) and the code. All match.

**Verdict: partly.**

- *Confirmed:* the code is narrower than line 180. It has a closed union of five query types
  with fixed codomains. A query over component structure, a function of the solution set
  other than a projection or partition, or a combination of kinds cannot be posed.
- *Not a narrowing:* Part VI's supports, critical blocks and boundary pairs are not queries
  of a question in the baseline, so their absence from `QueryAST` does not narrow line 180.
  The real gap there is that the tool the spec routes them to is not implemented.
- *What the specs do and do not say:* they declare the closure on purpose but do not declare
  it as a restriction relative to the baseline.

## 5. What follows

Each item names the artifact it touches and the decision the owner would face. No fix is
made here, and no code is recommended.

| Item | Artifact touched | Decision for the owner |
|---|---|---|
| D1, D3, D4, N1, N2, N4, O3, O4, O5, C2, C3, I2, R2, V2, A1, A2 (confirmed) and D2, D5, D6, D7, N3, O1, O2, C1, I1, R1, V1, V3, A3 (partly) | The book, which is outside the repository. No repository artifact is touched. | Whether to treat the book as a reliable guide to the baseline. If it is used, whether to keep a list of the places where it states the baseline more strongly, more narrowly or with conditions left out, and the places where it cites unverifiable companion files. |
| ID1 (confirmed) | None. | None. The book and the baseline share a text. |
| L1, L5 (real); L2, L3, L4, L6 (partly) | The proposals list (`semantics/spec/01_cfs_strengthening_proposals.md`). | Whether to take up any of CP-L1 to CP-L6 as new proposals, and at which tier. |
| K1 (partly) | Spec 02 (line 610) and spec 03 (line 39) against the kernel (`f2_a_nc_nv.py`). Also the baseline (lines 327, 345 against 650). | Which reading governs a missing scope: `refuted` for a silent exclusion, as the kernel and lines 327 and 345 have it, or `unsettled`, as line 650 and the specs have it. Then whether the specs or the kernel are to change. Also whether `require_scope_exclusions=False`, which certifies without the input, should be reported as a verdict given an assumption. Also whether the default indices should be recorded as assumed. |
| K2 (partly) | The IR (`FullRel` stands for both "deleted" and "not stated"). CFS-S01 and spec 03 rule NC-F (the clamp definition, approved 2026-12-08). The probe report. | (a) Whether the IR should be able to mark a part's behaviour as not stated, separately from the full relation that line 127 assigns to a deleted part. (b) Whether NC-2b′ should refute where an admitted edit replaces a block of Γ and moves the answer (2d, 3B-1), given that `strict_baseline` certifies those cases and line 325 does not require the refutation. (c) Whether the probe report's sentence "whether that causes the result was not tested" should now be qualified. The cause of NonCircular failing has been tested and lies in the encoding. The cause of F1 failing in three encodings has not been traced. |
| K3 (partly) | The IR (`QueryAST`), specs 02 and 03 (§2.5 and section 6.2), and the kernel (no `check_support` handler). | Whether to state in spec 02 that the closed five-variant `QueryAST` is a deliberate restriction relative to baseline line 180, and which questions it leaves out. Separately, whether the unimplemented Part VI tool should be listed as a known gap wherever the harness is described as covering Part VI. |

## 6. Limits

- **The book.** The book is not in the repository. Book line numbers refer to a text
  extracted from a PDF, with page headers and broken lines, searched with whitespace
  collapsed; they cannot be checked from the repository. The judging pass spot-checked 18
  of the 30 comparison verdicts, not all 30. Step 1 checked about 60 of the book's
  citations to the baseline, not every one.
- **The companion files.** The files the book cites (verification logs, test scripts, gap
  guide, change list) are absent. So no test count or "Closed" status in the book was
  checked. No network was used.
- **K1.** Only one declared input from line 650 was varied: the scope of the contract.
  Repair obligations, the Part VI restriction operation, attribution boundaries, standards,
  measures and the omission restriction were not tested, because `check_account` takes none
  of them as an input.
- **K2.**
  - The question sweep covered single-port production questions only.
  - The stated behaviours in Experiment 3 are one choice among readings consistent with the
    responses. Other choices could give other results, so E3 shows that the verdict depends
    on the encoding, not what a "right" encoding yields.
  - Why F1 is false in P2, P3 and P6, and in the main configuration of Experiment 2, was
    not traced.
  - That every component counts as a clamp in 2d when the baseline answer is the whole
    domain is an inference from the clamp definition. No experiment isolated it.
- **The runtime.** The scripts run under the repository's `.venv` interpreter, because the
  system interpreter has no `z3`. The full test suite was not run.
- **K3.** K3 was settled by reading and by text search of `src/`. No code was run for it.
- **Spec 01.** The spec 01 proposals were searched for coverage of L1 to L6 by keyword and
  heading. They were not read in full.
