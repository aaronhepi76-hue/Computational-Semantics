---
id: "33"
slug: hard_to_vary_explanation_criteria
title: "Hard to vary: Deutsch's criterion for good explanations, its analyses and critics, its neighbouring criteria, and mechanical procedures that test whether each part of a structured object does work"
cluster: E
status: draft
created: 2026-12-15
method: LLM-assisted literature search; see workflows/
tools: [web search, Crossref, OpenAlex, arXiv API, alphaXiv, Google Books API]
queries: ["hard to vary explanation", "hard-to-vary explanations Deutsch", "Deutsch good explanation hard to vary", "learning explanations that are hard to vary", "Beginning of Infinity review Deutsch", "logic of experimental tests Everettian quantum theory", "Deutsch on the epistemic problem in Everettian quantum theory", "Szollosi Newell intuitive scientists statistical explanations decision making", "Szollosi Donkin arrested theory development", "explanatory virtues framework mechanistic interpretability Deutschian", "Popper Deutsch explanation criticism hard to vary", "Zahar why did Einstein's programme supersede Lorentz's", "Leplin concept of an ad hoc hypothesis", "Hunt 2012 on ad hoc hypotheses", "Schindler coherentist conception of ad hoc hypotheses", "Hitchcock Sober prediction accommodation overfitting", "Forster Sober simpler more unified less ad hoc", "Kitcher explanatory unification stringency", "Kitcher explanation conjunction unification", "Woodward Hitchcock explanatory generalizations", "Kyburg 1965 hexed salt", "Hawthorne Fitelson irrelevant conjunction", "Schurz relevant deduction replacement criterion", "Schurz relevance as difference-making", "Gemes Schurz hypothetico-deductivism", "Strevens Depth kairetic", "Craver mutual manipulability", "Baumgartner Gebharter fat-handedness", "Thagard explanatory coherence", "DeMillo Lipton Sayward hints on test data selection", "Jia Harman mutation testing survey", "Black Okun Yesha mutation operators specifications", "Liffiton Sakallah minimal unsatisfiable subsets", "Papadimitriou Wolfe complexity of facets", "Liberatore redundancy in logic CNF", "Beer Ben-David Eisner Rodeh vacuity", "Kupferman Vardi vacuity detection", "Gurfinkel Chechik robust vacuity", "Maoz Shalom inherent vacuity GR(1)", "Chockler Kupferman Vardi coverage metrics", "Zeller Hildebrandt delta debugging", "Weiser program slicing", "Morris factorial sampling plans", "Saltelli perfunctory sensitivity analysis", "Bellman Astrom structural identifiability", "Gutenkunst sloppy parameter sensitivities", "Transtrum sloppiness emergent theories", "Jonas Kording microprocessor", "Giaever functional profiling yeast genome", "ablation studies artificial neural networks", "Plotkin note on inductive generalization", "Richards Mooney FORTE theory refinement", "Oppenheimer Zalta computationally discovered simplification", "Batterman Rice minimal model explanations", "Miller Popper qualitative verisimilitude"]
related_topics: ["12", "22", "23", "24", "26", "29", "30", "32"]
---

# Hard to vary: Deutsch's criterion for good explanations, its analyses and critics, its neighbouring criteria, and mechanical procedures that test whether each part of a structured object does work

## Scope

This note asks (a) what David Deutsch means by calling an explanation "hard to vary",
stated from his own texts with page references; (b) how the criterion has been
analysed, formalised, used, defended and criticised in published work; (c) which older or
neighbouring criteria it overlaps with or differs from (Popper on content and ad hoc
modification, Lakatos on progressive programmes, accommodation versus prediction,
unification, invariance, parameter counting, relevance conditions on explanation,
coherence); and (d) which procedures in logic, formal verification, software testing,
modelling and machine learning take a structured object and test whether each part does
work by varying or removing it. It ends with a list of separately testable conditions the
literature supports and a list of things the literature says cannot be captured
mechanically.

It leaves to other notes: AGM belief revision, truth-maintenance systems and the
complexity of revision (note 24, KQ4); mutation analysis as a measure of oracle strength
and the oracle problem (note 23); computer-assisted analysis of philosophical arguments,
including premise reduction and vacuity checks on Anselm's argument (note 26); causal
abstraction and interventions on network components (note 12); Popper's and Lakatos's
fallibilism and Mayo's severe tests (note 32, KQ1).

Conventions. `[Marr:C]` marks a claim about what makes an explanation good or what a
criterion requires; `[Marr:A]` a claim about a procedure or representation by which the
criterion is tested or approximated. No claim in this note concerns physical realisation,
so `[Marr:I]` is not used. Evidence tags follow the protocol: `[Evidence:theoretical]` for
philosophical argument, `[Evidence:formal]` for definitions and theorems,
`[Evidence:computational]` for implemented systems and benchmark experiments.

**Framing (charter §4.1).** Several neighbouring criteria have been formalised in
statistical or Bayesian terms (overfitting, information criteria, probabilistic accounts
of irrelevant conjunction, gradient agreement across data sets). Each is reported plainly
as a rival formalisation, with the non-probabilistic replies where the literature gives
them; none is adopted as the account of what explanation is. Information-theoretic
quantities used as measures (description length, Kolmogorov complexity) are in scope.

**How thin the literature is.** Published academic work that analyses Deutsch's criterion
directly is small: one physics-methodology paper by Deutsch, one critical note on it, one
exploratory journal paper, one machine-learning conference paper that borrows the phrase,
one preprint that formalises it, and its use as a premise in a few psychology methodology
papers. No sustained critique in a philosophy-of-science journal was found. Most
published critical discussion is in blogs and forums, which are not cited here. The
neighbouring and mechanical literatures, by contrast, are large and mature.

## Key findings

### KQ1. What Deutsch means by "hard to vary"

**Takeaway.** In the primary text the criterion is introduced by example, not by
definition. Unpacked, Deutsch's discussion contains at least four separable demands:
(1) no detail can be replaced by another while the account still accounts equally well;
(2) the account cannot easily be adapted to fit contrary observations; (3) its parts are
constrained by, and testable through, knowledge independent of the explanandum; (4) its
parts do work in explaining other phenomena. He explicitly distinguishes the criterion
from simplicity and from testability, treats it as comparative and relative to existing
knowledge, and in later work declines to give precise criteria.

1. The core definition, in the chapter glossary of *The Beginning of Infinity*: a good
   (bad) explanation is "An explanation that is hard/easy to vary while still accounting
   for what it purports to account for" (Deutsch 2011, p. 31). The chapter summary adds
   that good explanations are hard to vary "in the sense that changing the details would
   ruin the explanation" (p. 32). [Marr:C] [Evidence:theoretical] [@deutsch2011beginning]
2. The worked contrast is the Persephone myth of the seasons versus the axis-tilt theory.
   The myth is easy to vary because a different story (Persephone escapes and takes
   revenge each spring; or the Norse Freyr's wars) accounts for the same observations and
   is refuted by the same ones, while asserting very different things about reality
   (pp. 19–21). Deutsch locates the flaw in the connection of parts to the phenomenon:
   "The reason those myths are so easily variable is that their details are barely
   connected to the details of the phenomena" (p. 21). If the details that could be
   replaced are ignored, both myths reduce to the same core ("the gods did it", p. 21).
   [Marr:C] [Evidence:theoretical] [@deutsch2011beginning]
3. Variation that preserves predictions and variation that changes them are tied
   together: "whenever it is easy to vary an explanation without changing its
   predictions, one could just as easily vary it to make different predictions if they
   were needed" (p. 21). Hence "If an explanation could easily explain anything in the
   given field, then it actually explains nothing" (p. 22), and for such theories
   experimental testing "is almost useless for correcting their errors" (p. 22).
   [Marr:C] [Evidence:theoretical] [@deutsch2011beginning]
4. The axis-tilt theory is "a good explanation – hard to vary, because all its details
   play a functional role" (p. 24). The reasons he gives are of three kinds: its premises
   (surfaces tilted away from radiant heat are heated less; a spinning sphere keeps its
   axis direction) can be tested independently of the seasons and explained by geometry,
   heat and mechanics; the same tilt also explains where the sun appears in the sky
   through the year; and no substitution (the moon for the sun) or addition (how a sun god
   feels) can be made without breaking the account or doing nothing (p. 24). If the theory
   had been refuted, "No easily implemented change" could have rescued it (p. 25).
   [Marr:C] [Evidence:theoretical] [@deutsch2011beginning] *Inference (this note):* the
   example bundles four conditions that need not coincide: non-replaceability of parts,
   resistance to accommodation, independent support of parts, and reuse of parts across
   explananda (see the closing section).
5. Simplicity is not the criterion. Removing superfluous or arbitrary features sometimes
   turns a bad explanation into a good one, but Occam's razor is called a misconception,
   because "there are plenty of very simple explanations that are nevertheless easily
   variable (such as 'Demeter did it')" (pp. 25–26); assumptions "beyond necessity" make a
   theory bad by definition, but what is "necessary" is itself contested (p. 26).
   [Marr:C] [Evidence:theoretical] [@deutsch2011beginning]
6. The criterion is relative to existing knowledge and to the problem: "The best
   explanations are the ones that are most constrained by existing knowledge" (p. 26),
   and a formerly good explanation that is falsified "is no longer a good explanation,
   because the problem has expanded" (p. 26). It is also graded by scope: the explanation
   of a set of interference experiments "in isolation isn't as hard to vary as the full
   theory" (p. 306). [Marr:C] [Evidence:theoretical] [@deutsch2011beginning]
7. The criterion is extended beyond science: adapted genes and good designs are hard to
   vary "while still fulfilling their functions" (p. 78; Paley's watch, p. 85); good
   explanations are hard to vary "even without being tested", so transmission errors in
   them are easier to detect (p. 94); policies and decisions should be judged by "how hard
   to vary" their explanations are (p. 209); and in aesthetics Deutsch identifies
   Wheeler's "how could it have been otherwise?" with the same attribute (pp. 26, 353).
   [Marr:C] [Evidence:theoretical] [@deutsch2011beginning]
8. Two further consequences bear directly on mechanisation. First, good explanations are
   "discrete": a good explanation "is hard to mix with a rival explanation", something
   halfway between two is usually worse than either, and "Mixing two explanations to
   create a better explanation requires an additional act of creativity" (p. 342).
   Second, Deutsch allows a non-creative phase: in complex decisions "the creative phase
   is often followed by a mechanical, perspiration phase in which one ties down details of
   the explanation that are not yet hard to vary but can be made so by non-creative
   means" (p. 342). [Marr:C/A] [Evidence:theoretical] [@deutsch2011beginning] Linking
   inference: the computational-level claim (good explanations are isolated points
   separated by worse ones) implies an algorithmic one (local edits of a good explanation
   should degrade it; local search from a bad one need not reach a good one).
9. The criterion was first presented to a general audience in a 2009 talk, "A new way to
   explain explanation" (TEDGlobal 2009), with the same seasons example; the book
   expands it (non-peer-reviewed; listed only to date the idea). [Marr:C]
   [Evidence:theoretical] [@deutsch2009new] *The Fabric of Reality* (1997) was not
   consulted for this note, and whether it uses the phrase was not checked.
10. In his one peer-reviewed methodological paper on the topic, Deutsch replaces the
    phrase by three criteria: an explanation is bad, or worse than a rival or variant, to
    the extent that "(i) it seems not to account for its explicanda; or (ii) it seems to
    conflict with explanations that are otherwise good; or (iii) it could easily be
    adapted to account for anything (so it explains nothing)". He says that "we shall not
    need precise criteria here", that the relations "better" and "truer" are only partial
    orders, and later that "explanation itself cannot be defined unambiguously, because
    ... new modes of explanation can always be invented" (Deutsch 2016, §2 and §4). The
    paper also states that most theories consistent with the evidence are never tested
    but "rejected as bad explanations" (§2). [Marr:C] [Evidence:theoretical]
    [@deutsch2016logic]

### KQ2. Published analyses, formalisations, uses and criticisms

**Takeaway.** Every formal reconstruction so far must first fix a space of permitted
variants and a measure of how far a variant is from the original; Deutsch supplies
neither. Reconstructions differ sharply: as edit distance at a local optimum of fit minus
complexity, as the size of the set of equally good models, as agreement of learning
signals across environments. The main criticisms are that the defining relation
("accounts for") is left undefined, that the criterion has not been formalised, and that
ad-hocness judgements of the neighbouring kind resist definition.

11. Bradley argued that Deutsch's criterion (i) is circular in use: Deutsch says a theory
    on which every outcome happens fails to explain a repeated outcome because it "seems
    not to account for" it, but since the theory says that outcome will occur, it is not
    explained why it fails to account for it; defining expectation via problems and
    problems via explanation "does not seem to have helped" (Bradley 2017, accepted
    manuscript pp. 3–6). He also argued that Popper's methodology, and Deutsch's
    additions about explanation, can be embedded in a Bayesian methodology, so nothing
    Popperian can be solved that a Bayesian cannot solve. [Marr:C]
    [Evidence:theoretical] [@bradley2017deutsch] The second argument is a rival
    probabilistic formalisation and is reported, not adopted (charter §4.1); Deutsch's
    paper argues the reverse, that probabilistic credences can be eliminated from
    methodology [@deutsch2016logic]. No published reply by Deutsch to Bradley was found.
12. Elton's exploratory paper states that, to its author's knowledge, the principle had
    not been formalised, and makes the first explicit analytic distinction: *internal*
    variability (how much a theory can be varied while still giving the same predictions)
    versus *external* variability (how much it must be varied to fit new,
    out-of-distribution data). He proposes measuring the first by the size of the
    "Rashomon set" of equally good models and the second by the conditional Kolmogorov
    complexity of the change needed, conceding that the latter is incomputable and that
    the former has "no easy way" of being computed. He also notes that the criterion
    needs a restricted class of permitted variants, "otherwise every explanation can be
    varied into any other". [Marr:C/A] [Evidence:theoretical] [@elton2021applying]
    (Journal version in *Cognitive Systems Research*; text read in the arXiv version.)
    The paper's further claims about two learning systems in the brain are speculative
    and framed in terms this note does not adopt; they are not reported.
13. Ayonrinde and Jaburi (preprint) give an explicit formal definition: with variants
    generated by edit operations (insertions, deletions, substitutions, transpositions of
    symbols), an explanation E is hard to vary if it is at a local maximum of
    hv(E) = log Acc(E) − k(E), for a complexity measure k; their rubric's top grade
    "Checks for interdependencies among components to ensure that each part is essential
    and load-bearing" (§3.3; Table 2). They classify the full computational trace of a
    network as not hard to vary because small changes to single weights typically leave
    performance unchanged (Appendix B). [Marr:C/A] [Evidence:theoretical]
    [@ayonrinde2025evaluating] *Inference:* this definition turns the criterion into a
    local accuracy–complexity optimum, which is close to the simplicity reading that
    Deutsch rejects (item 5), and it depends on the symbol language in which edits are
    counted (compare item 33).
14. Parascandolo and colleagues borrowed the phrase for a machine-learning method: they
    formalise "consistency" of a loss minimum across training environments and propose
    a gradient mask that keeps only update directions on which all environments agree
    (a logical AND rather than an average), arguing that averaging favours "patchwork"
    solutions that combine different strategies for different examples. [Marr:A]
    [Evidence:computational] [@parascandolo2021learning] This is a statistical-learning
    operationalisation and a rival reading (invariance of a fitted function across data
    sets), reported as such. It captures Deutsch's resistance to accommodation only in the
    sense that one rule must serve all environments; it does not examine parts of an
    explanation.
15. Use as a premise in psychology methodology: Szollosi and Donkin argue that good
    theories are hard to vary in Deutsch's 2016 sense ("They explain what they are
    supposed to explain, they are consistent with other good theories, and they are not
    easily adaptable to explain anything"), that an abundance of flexible theories better
    explains psychology's replicability problems than the lack of a
    confirmatory–exploratory distinction, and that criticism by argument should be
    emphasised over methods reforms (abstract). [Marr:C] [Evidence:theoretical]
    [@szollosi2021arrested] Szollosi, Donkin and Newell argue that probabilistic concepts
    in explanations of learning and decision-making "may and often does conceal essential,
    nonprobabilistic steps", and recast those steps as hypothesis generation and
    evaluation, with two experiments (abstract). [Marr:C/A] [Evidence:theoretical]
    [Evidence:behavioural] [@szollosi2023toward] This is the main published reply, from
    within psychology, to the probabilistic rival framings in items 11 and 14.
16. A neighbouring scepticism applies with full force: Hunt reviewed attempts by Popper,
    Leplin, Holton and others to define "ad hoc hypothesis" and concluded that the term is
    unhelpful, that ad-hocness judgements rest on individual scientists' aesthetic senses,
    and that a hypothesis judged ad hoc can be retroactively judged not ad hoc after new
    data (abstract). [Marr:C] [Evidence:theoretical] [@hunt2012ad] Because Deutsch's
    demand (2), resistance to accommodation, is a demand that explanations not be
    rescued ad hoc, Hunt's argument is the strongest published reason to doubt that it
    can be given a fixed definition. Schindler defends a coherentist conception against
    such scepticism: a hypothesis is ad hoc, roughly, when it is introduced to save a
    theory but does not cohere with that theory or with background theories (preprint
    abstract and book-chapter title seen; text not read). [Marr:C] [Evidence:theoretical]
    [@schindler2018coherentist]

### KQ3. Neighbouring criteria: overlap and difference

**Takeaway.** Hard-to-varyness overlaps most with (a) Popper's and Lakatos's conditions
on ad hoc rescue and independent testability, (b) relevance conditions that ask whether
each premise can be replaced or removed while the derivation survives, and (c)
unification, where the problem of spurious unification by conjunction is the same problem
as Deutsch's idle details. It differs from parameter counting and simplicity, which
Deutsch rejects, and from invariance, which concerns the generalisation, not its parts.

17. **Popper.** Popper ranked theories by degree of falsifiability and identified
    simplicity with it, and he ruled that auxiliary hypotheses are acceptable only if
    they do not reduce a theory's falsifiability, against "conventionalist stratagems"
    that save a theory from refutation (*Logic of Scientific Discovery*, §20 and ch. VII).
    [Marr:C] [Evidence:theoretical] [@popper1959logic] *Overlap:* Deutsch's demand (2).
    *Difference:* Deutsch holds that testable bad explanations are no better than
    untestable ones (2011, p. 25), so content alone is not sufficient for him.
18. **Lakatos and Zahar.** Lakatos judged research programmes, not single theories:
    progressive if each modification predicts novel facts some of which are corroborated,
    degenerating otherwise; he distinguished three kinds of ad hoc move (no excess
    content; excess content not corroborated; not generated by the programme's positive
    heuristic). Zahar developed the heuristic notion of novelty in a case study of
    Einstein and Lorentz. [Marr:C] [Evidence:theoretical]
    [@lakatos1970falsification; @zahar1973why] *Overlap:* the third kind of ad hoc move is
    the closest older notion to an easily varied detail: a change motivated by the
    anomaly, not by the theory's own structure. *Difference:* Lakatos's unit is a
    sequence of theories over time; Deutsch's criterion is applied to a single
    explanation at a time.
19. **Accommodation versus prediction.** Hitchcock and Sober argue that accommodation is
    defective only when the method of accommodating fails to guard against overfitting
    (abstract). Forster and Sober argue, using Akaike's information criterion, that
    simpler, more unified or less ad hoc curves can be expected to predict more
    accurately. [Marr:C] [Evidence:theoretical]
    [@hitchcock2004prediction; @forster1994how] Both are statistical formalisations and
    are reported as rivals (charter §4.1). Deutsch's reply in kind is that methodology
    needs no credences and that the overwhelming majority of rival theories are rejected
    without test as bad explanations [@deutsch2016logic]. *Overlap:* both camps penalise
    adjustability. *Difference:* the statistical accounts count adjustable parameters;
    Deutsch's account concerns whether a detail is connected to the phenomenon, and a
    one-parameter story ("the gods did it") can be maximally easy to vary.
20. **Description length.** The minimum-description-length principle scores a model by
    the length of the shortest description of the model plus the data given the model
    [@rissanen1978modeling]. [Marr:C] [Evidence:formal] It is an information measure
    (in scope), but Deutsch's own counterexample in item 5 is an argument that brevity and
    hard-to-varyness come apart.
21. **Unification.** Friedman proposed that explanation increases understanding by
    reducing the number of independent phenomena that must be accepted as brute
    [@friedman1974explanation]; Kitcher showed that conjoining laws defeats such counting
    [@kitcher1976explanation], and his own account measures unification by argument
    patterns, using the *stringency* of a pattern (how tightly it constrains what may be
    substituted into it) to block trivial patterns [@kitcher1981explanatory]. [Marr:C]
    [Evidence:theoretical] *Overlap:* Deutsch's demand (4), reuse of parts across
    explananda (the tilt explains both seasons and the sun's path), and the conjunction
    problem is the unification theorist's version of an idle detail. *Difference:*
    stringency limits how a pattern may be filled; it does not test whether each part of
    a single explanation is needed.
22. **Invariance.** Woodward and Hitchcock hold that a generalisation explains when it is
    invariant under some range of interventions, and that explanatory depth grows with
    the range of invariance [@woodward2003explanatory; @woodward2003making]. [Marr:C]
    [Evidence:theoretical] *Overlap:* Deutsch's "reach" (2011, pp. 27–28) and invariance
    both reward explanations that hold beyond the cases that suggested them.
    *Difference:* invariance concerns robustness of the explanatory generalisation to
    changes in the world, not resistance of the explanation's parts to change.
23. **Relevance conditions.** Kyburg's "hexed salt" example (hexed salt dissolves in
    water; all salt dissolves) shows that a deductively valid argument with true premises
    can contain an explanatorily idle premise [@kyburg1965salmons]. [Marr:C]
    [Evidence:theoretical] Schurz's replacement criterion makes the idea exact: a valid
    inference is premise-relevant iff no single predicate occurrence in the premises can
    be replaced by an arbitrary other predicate salva validitate, and conclusion-relevant
    iff no predicate in the conclusion can be so replaced on some of its occurrences; the
    simpler premise form is equivalent to "every premise is needed", ∀P∈Γ: Γ−{P} ⊬ A
    (Schurz 2023, definitions (7) and (14); first given in Schurz 1991). Schurz applies
    the criterion to explanation, confirmation, verisimilitude and unification, and notes
    that Strevens's account of explanatory relevance is built on premise relevance.
    [Marr:C] [Evidence:formal] [@schurz1991relevant; @schurz2023relevance] Gemes
    criticised Schurz's use of the criterion for hypothetico-deductive confirmation and
    defended a rival content-part account [@gemes1994schurz]. A probabilistic treatment
    of irrelevant conjunction also exists [@hawthorne2004resolving] and is reported only
    as a rival formalisation. *Overlap:* Schurz's criterion is the closest published
    formal analogue of "every detail plays a functional role"; it is literally a
    replacement test. *Difference:* it tests whether parts are needed for a derivation,
    not whether alternative parts would serve as well (Deutsch's Persephone-versus-Freyr
    case is a case of replaceable but non-idle parts).
24. **Difference-making accounts of explanation.** Strevens's kairetic account builds an
    explanation from a causal model by removing every detail that does not make a
    difference to the explanandum, abstracting as far as entailment allows
    [@strevens2008depth]. [Marr:C] [Evidence:theoretical] Batterman and Rice argue that
    minimal models explain precisely by showing why most details are irrelevant
    (universality) [@batterman2014minimal]. [Marr:C] [Evidence:theoretical] *Overlap:*
    both remove idle detail. *Tension:* a minimal-model explanation is one whose
    target's details *can* be varied without effect; insensitivity of an outcome to a
    detail of the system is then a mark of a good explanation, not a bad one (see item 37).
25. **Mechanistic constitutive relevance.** Craver's mutual-manipulability account treats
    a part as a component of a mechanism when intervening on the part changes the
    phenomenon and intervening on the phenomenon changes the part
    [@craver2007explaining]; Baumgartner and Gebharter argue that interventions on a
    whole are "fat-handed" (they change the parts too), so the test cannot be run as a
    clean interventionist test and must be replaced by an abductive inference
    [@baumgartner2016constitutive]. [Marr:C] [Evidence:theoretical] *Overlap:* a
    removal-and-observe test for whether a part does work. *Limit:* interventions on
    wholes and parts are not independent.
26. **Coherence.** Thagard's theory of explanatory coherence includes a simplicity
    principle by which an explanation's support falls with the number of co-hypotheses it
    needs, and implements acceptance as constraint satisfaction in the program ECHO
    [@thagard1989explanatory]. [Marr:C/A] [Evidence:computational] ECHO's network
    implementation is reported as a constraint-satisfaction algorithm, not as an account
    of cognition. *Overlap:* penalising auxiliary hypotheses; tight coupling of parts.
    *Difference:* counting co-hypotheses is a size measure, open to the objection in
    item 5. Schindler's coherentist account of ad hocness (item 16) is the coherence
    view applied to rescue hypotheses.
27. **Verisimilitude as a warning.** Miller showed that Popper's qualitative definition of
    verisimilitude, which compares theories by their true and false consequences, cannot
    rank any false theory above another [@miller1974poppers]. [Marr:C] [Evidence:formal]
    *Inference:* the first attempt to mechanise a Popperian comparison of content failed
    on a formal counterexample; any syntactic measure of how "variable" an explanation
    is should be tested against comparable counterexamples before use.

### KQ4. Mechanical procedures that vary or remove parts and observe what breaks

**Takeaway.** Many mature procedures exist. They share a template: fix an object made of
parts, fix a property (entailment, satisfaction, a passing test suite, model output),
then remove or replace each part and check whether the property survives. They differ in
what counts as a part, what counts as a replacement, and what counts as surviving, and
these choices drive both cost and verdict. Known limits recur across fields: verdicts
depend on how the object is written; replacement spaces must be fixed in advance;
redundancy and robustness make a working part look idle; and the general problems range
from NP-complete to undecidable. Only a few authors connect the procedure to explanation
quality: Schurz, Strevens, Oppenheimer and Zalta, Ayonrinde and Jaburi, and one preprint
on specifications.

**A. Logic and proof**

28. *Premise and axiom irredundancy.* Varied: deletion of a clause or premise. Still
    works: the set entails the same consequences (is equivalent). Liberatore classified
    the problems: checking that a CNF formula is irredundant is NP-complete; verifying
    that a subset is an irredundant equivalent subset is D^p-complete; deciding whether
    one of size at most k exists is Σ2p-complete; deciding whether a clause belongs to
    every irredundant equivalent subset is NP-complete and to some is Σ2p-complete
    (Theorems 1–5; arXiv version's Table 1). [Marr:A] [Evidence:formal]
    [@liberatore2005redundancy] *Limit:* a formula can have many irredundant equivalent
    subsets, so "the" necessary parts are not unique.
29. *Minimal unsatisfiable cores.* Varied: deletion of constraints. Still works:
    unsatisfiability. Deciding whether a CNF is minimally unsatisfiable is DP-complete
    [@papadimitriou1988complexity]; all minimal unsatisfiable subsets can be enumerated
    through their hitting-set duality with minimal correction sets, but there may be
    exponentially many [@liffiton2008algorithms]. [Marr:A] [Evidence:formal]
    [Evidence:computational] *Connection to explanation:* in an explanation by
    refutation (a theory plus data is inconsistent), a minimal core names the jointly
    responsible parts; several cores mean several minimal culprits.
30. *Premise reduction in reconstructed arguments.* Oppenheimer and Zalta's reconstruction
    of Anselm's argument had three non-logical premises; a prover found a valid
    derivation from one, which they presented as a computationally discovered
    simplification; Garbacz replied that the result reflects the chosen representation
    (note 26, items 2–3). [Marr:C] [Evidence:formal] [@oppenheimer2011computationally]
    This is the clearest published case of a removal test applied to a philosophical
    explanation-like argument, and the reply is the representation-dependence objection.
31. *Axiom independence and reverse mathematics.* An axiom is independent when it is not
    derivable from the others, shown by building a model of the others in which it
    fails; reverse mathematics asks, theorem by theorem, which set-existence axioms are
    needed, and finds that many theorems are equivalent over a weak base system to one of
    a few subsystems [@simpson2009subsystems]. [Marr:C] [Evidence:formal] *Cost:*
    independence of first-order axioms is undecidable in general; in practice it is
    shown by finite model search or by hand. Computer-assisted independence checks for
    variants of Gödel's ontological argument are in note 26 (item 6).
32. *Replacement relevance.* Varied: each predicate occurrence, replaced by an arbitrary
    predicate of the same arity. Still works: classical validity. *Cost:* one validity
    test per occurrence and replacement class; decidable where the logic is decidable,
    but for full first-order logic the set of relevant inferences is not recursively
    enumerable, because relevance depends on the *non*-validity of other inferences
    (Schurz 2023, §4, example (22)). *Limits:* the criterion is hyperintensional: it is
    not invariant under logically equivalent reformulation, so Schurz applies it to a
    normal form of "content elements" when assessing explanations; relevant inference is
    not transitive. [Marr:A] [Evidence:formal] [@schurz2023relevance]
33. *Generalisation by anti-unification.* Plotkin defined the least general
    generalisation of clauses under subsumption (the dual of the most general unifier),
    which keeps what instances share and replaces what differs by variables
    [@plotkin1970note]. [Marr:A] [Evidence:formal] *Inference:* the variables of a least
    general generalisation mark exactly the positions on which the instances disagree,
    that is, the positions a hypothesis covering all the instances leaves free to vary.
    No published work connecting this to explanatory quality was found.

**B. Formal verification**

34. *Vacuity detection.* Beer, Ben-David, Eisner and Rodeh introduced vacuity: a
    specification is vacuously satisfied in a model if some subformula can be replaced
    by any other formula without changing satisfaction (the standard example is "every
    request is followed by an acknowledgement" in a system with no requests)
    [@beer2001efficient]. Kupferman and Vardi gave a general method for CTL* that checks
    whether every subformula affects the truth value and produces "interesting
    witnesses"; for subformulas of pure polarity, replacing the subformula by true or
    false suffices, so the check costs one extra model-checking run per subformula
    [@kupferman2003vacuity] (method as summarised in later work; text not read). Armoni
    and colleagues, as reported by Gurfinkel and Chechik, showed that syntactic vacuity is
    not robust for LTL (it changes under semantically irrelevant changes such as adding
    atomic propositions); Gurfinkel and Chechik propose bisimulation vacuity and give
    efficient algorithms for fragments [@gurfinkel2012robust]. [Marr:A] [Evidence:formal]
    *Connection:* vacuity is the verification-community name for an idle part of a
    specification relative to a model.
35. *Inherent vacuity.* Maoz and Shalom define vacuity of a specification without any
    model (an element of a GR(1) specification that can be removed or weakened without
    changing what the specification allows), detect it by reduction to LTL
    satisfiability, localise causes with "vacuity cores", and report that such vacuities
    are common in published specifications and that removing them can cut synthesis time
    [@maoz2020inherent]. [Marr:A] [Evidence:computational] This is the closest procedure
    to testing whether each part of a *theory* (rather than of a theory-model pair) does
    work.
36. *Coverage.* The dual question, which parts of the *model* the specification actually
    constrains, is answered by coverage metrics that mutate the model (for example flip
    a proposition's value in a state) and check whether the verdict changes
    [@chockler2001coverage]. [Marr:A] [Evidence:formal] A survey of such sanity checks
    is Kupferman (2006, not cited here; record confirmed). A 2026 preprint argues that
    satisfying a temporal-logic specification does not show which clause mattered, proves
    that weakening a clause and retraining can fail to reveal a causal role, and proposes
    an audit that separates forced, chosen and redundant clauses
    [@bacchiani2026satisfaction] (preprint; abstract only). [Marr:A]
    [Evidence:computational]

**C. Software and specifications**

37. *Mutation analysis.* Varied: small syntactic changes (mutants) of a program. Still
    works: the test suite passes. A mutant that no test kills shows the tests do not
    pin down that part [@demillo1978hints]. Survey: the cost is one suite run per mutant,
    and deciding whether a surviving mutant is equivalent to the original program is
    undecidable in general (the "equivalent mutant problem") [@jia2011analysis].
    Mutation operators have also been defined for formal specifications, to generate
    tests from them [@black2000mutation]. Empirical validity of mutants as a stand-in for
    real faults is partial (note 23, item 10). [Marr:A] [Evidence:formal]
    [Evidence:computational] *Inference:* mutation analysis measures how hard to vary the
    program is *relative to its checks*: a suite with many surviving mutants leaves the
    program easy to vary while still passing.
38. *Delta debugging and slicing.* Delta debugging removes parts of a failing input
    until a "1-minimal" input remains (removing any single remaining part loses the
    failure); the case study reduced 95 browser actions to 3 in 139 automated runs
    [@zeller2002simplifying]. Program slicing removes statements that cannot affect a
    chosen variable at a chosen point [@weiser1984program]. [Marr:A]
    [Evidence:computational] [Evidence:formal] *Limit:* 1-minimality is local; a
    smaller set may exist that is not reachable by single deletions.

**D. Models, parameters and components**

39. *Sensitivity analysis.* Varied: model inputs or parameters. Still works: output
    within tolerance. One-at-a-time screening estimates each factor's elementary effect
    [@morris1991factorial]; global variance-based methods vary all factors together
    [@saltelli2008global]. Saltelli and Annoni argue that one-at-a-time analyses, still
    common, explore a vanishing fraction of a high-dimensional input space and miss
    interactions [@saltelli2010how]. [Marr:A] [Evidence:computational]
40. *Identifiability.* A parameter is structurally identifiable if ideal, noise-free
    input–output data determine it [@bellman1970structural]. [Marr:C] [Evidence:formal]
    *Inference:* a non-identifiable parameter is the modelling form of Deutsch's demand
    (1) failing: the parameter can be varied while every prediction stays the same.
41. *Sloppiness as a counterexample.* Gutenkunst and colleagues found, across
    seventeen systems-biology models, that sensitivities to parameter combinations are
    spread over many orders of magnitude, so most individual parameters are poorly
    constrained by data while the model's collective predictions remain usable
    [@gutenkunst2007universally]. Transtrum and colleagues argue that this "sloppiness"
    explains why simple effective theories emerge from complicated mechanisms in physics
    and biology [@transtrum2015perspective] (their framework uses the Fisher information
    metric as a measure; reported as a measure only). [Marr:C/A] [Evidence:computational]
    *Bearing:* a model whose output is insensitive to most of its parameters is "easy to
    vary" in the parameter sense, yet can be predictive and can be the basis of a good
    higher-level explanation. Insensitivity of output to a part therefore does not by
    itself show that the explanation is bad; it may show that the explanation is
    pitched at the wrong level (compare item 24).
42. *Ablation, lesion and knockout.* Ablation in machine learning removes components of
    a trained model and measures the change in performance, by analogy with lesion
    studies in neuroscience [@meyes2019ablation] (preprint). Applying lesions and other
    neuroscience methods to a simulated microprocessor identified transistors whose
    removal stopped particular games but did not reveal how the processor computes
    [@jonas2017could]. Systematic gene deletion in yeast found that only a minority of
    genes (roughly a fifth) are essential for growth in rich medium
    [@giaever2002functional]. [Marr:A] [Evidence:computational] *Limit:* redundancy and
    compensation make working parts look idle, and necessity for an output is not an
    account of the part's role. Circuit-level criteria in interpretability (faithfulness,
    completeness, minimality, which ablate subsets of components and are known to be in
    tension) are summarised by Ayonrinde and Jaburi (§4.1.3) [@ayonrinde2025evaluating];
    causal-abstraction methods are in note 12.
43. *Theory revision as blame assignment.* FORTE revises a first-order Horn-clause
    theory to fit examples by locating possible errors in the theory, proposing revisions
    from a library of operators (from propositional refinement, first-order induction
    and inverse resolution), applying the best and repeating [@richards1995automated].
    [Marr:A] [Evidence:computational] AGM postulates, minimal change and the complexity
    of revision are in note 24 (KQ4). *Connection:* a revision system decides which
    parts of a theory to change in the light of data; read in reverse, the parts it never
    needs to touch across many data sets are the parts that are not easy to vary.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about the criterion | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------------|------|--------|
| deutsch2011beginning | Worked example (seasons) | n/a (argument) | Substitute myth details; modify axis-tilt theory | Myth details replaceable; tilt theory not | Primary statement of the criterion | C | single study (book) |
| deutsch2016logic | Criteria (i)–(iii) for bad explanation | n/a | n/a | Criteria stated without precise definitions | Author declines a precise definition | C | single study |
| bradley2017deutsch | Critical note | n/a | n/a | "Accounts for" left undefined; circular in use | Main published objection | C | contested (no reply found) |
| elton2021applying | Conceptual formalisation | n/a | n/a | Internal vs external variability; measures incomputable or unknown | First explicit decomposition | C/A | single study |
| ayonrinde2025evaluating | Formal definition (preprint) | n/a | Edit operations on explanations | Local maximum of log-accuracy minus complexity | One formalisation; language-dependent | C/A | single study (preprint) |
| schurz2023relevance | Replacement criterion | n/a | Replace predicate occurrences | Relevance = no replacement salva validitate | Exact formal analogue of "every part does work" | A | contested (Gemes) |
| liberatore2005redundancy | Irredundancy of CNF | n/a | Delete clauses | NP- to Σ2p-complete problems | Cost of removal tests in logic | A | replicated (standard results) |
| beer2001efficient | Vacuity in model checking | Hardware designs | Replace subformula | Vacuous passes detected | Idle parts of specifications | A | replicated; definition refined (gurfinkel2012robust) |
| maoz2020inherent | Inherent vacuity | Published GR(1) specs | Remove/weaken spec elements | Vacuities common | Model-free test of spec parts | A | single study |
| demillo1978hints | Mutation analysis | Programs | Small syntactic mutants | Surviving mutants expose weak tests | Hard to vary relative to checks | A | replicated (survey jia2011analysis) |
| gutenkunst2007universally | Parameter sensitivity spectra | 17 biology models | Vary parameters | Sloppy spectra; predictions survive | Insensitivity ≠ idle | C/A | replicated (transtrum2015perspective) |
| jonas2017could | Lesions on a processor | MOS 6502 simulation | Remove transistors | Lesions uninformative about computation | Limits of ablation | A | single study |

## Challenges and responses

**To "hard to vary" as a usable criterion**

- *Challenge (undefined core relation):* "accounts for" is not defined, and the chain of
  definitions in Deutsch's methodology is circular in use [@bradley2017deutsch].
  *Response:* Deutsch states that precise criteria are not needed and that explanation
  cannot be defined unambiguously [@deutsch2016logic]; this concedes the point for
  mechanisation while denying that methodology requires it. No direct reply to Bradley
  was found.
- *Challenge (no variant space):* without a restricted space of permitted variants,
  every explanation can be varied into any other [@elton2021applying]. *Response:* none
  in Deutsch's texts; formalisers fix a space (edit operations,
  [@ayonrinde2025evaluating]; model classes, [@elton2021applying]), which makes the
  verdict depend on the chosen language.
- *Challenge (ad-hocness is aesthetic and retroactive):* [@hunt2012ad]. *Response:*
  coherentist conception [@schindler2018coherentist].
- *Challenge (probabilistic subsumption):* anything Popperian methodology does, a
  Bayesian methodology can do [@bradley2017deutsch]; statistical accounts of
  accommodation explain the cost of adjustability as overfitting
  [@hitchcock2004prediction; @forster1994how]. (Rival formalisations; charter §4.1.)
  *Response:* methodology without credences [@deutsch2016logic]; probabilistic
  explanations conceal the nonprobabilistic generation and evaluation of hypotheses
  [@szollosi2023toward].

**To removal and replacement tests as measures of explanatory work**

- *Challenge (formulation dependence):* replacement relevance is hyperintensional
  [@schurz2023relevance]; syntactic vacuity is not robust [@gurfinkel2012robust]; premise
  reduction may reflect the representation, not the argument (note 26,
  [@oppenheimer2011computationally]). *Response:* normal forms (content elements,
  [@schurz2023relevance]) and semantic definitions (bisimulation vacuity,
  [@gurfinkel2012robust]).
- *Challenge (robustness and redundancy):* sloppy models predict well while most
  parameters are unconstrained [@gutenkunst2007universally; @transtrum2015perspective];
  minimal-model explanations succeed because details are irrelevant
  [@batterman2014minimal]; knockouts and lesions miss redundant or distributed function
  [@giaever2002functional; @jonas2017could]. *Response:* separate the parts of the
  explanation from the parameters of the modelled system (item 41); no published
  procedure does this automatically.
- *Challenge (intractability):* irredundancy and minimal unsatisfiability are NP-hard or
  worse [@liberatore2005redundancy; @papadimitriou1988complexity]; equivalent mutants are
  undecidable [@jia2011analysis]; relevance in full first-order logic is not recursively
  enumerable [@schurz2023relevance]; Kolmogorov-based measures are incomputable
  [@elton2021applying]. *Response:* decidable fragments, enumeration with bounds, and
  practical solvers work on many real instances [@liffiton2008algorithms;
  @maoz2020inherent].

## Internal debates

- **Simplicity versus hard-to-varyness:** Deutsch rejects Occam's razor
  [@deutsch2011beginning]; formalisers repeatedly re-introduce a complexity term
  [@ayonrinde2025evaluating; @elton2021applying]; MDL treats brevity as the measure
  [@rissanen1978modeling].
- **Relevance criteria versus relevance logics, and Schurz versus Gemes:**
  [@schurz1991relevant; @schurz2023relevance; @gemes1994schurz].
- **Ad hocness definable or not:** [@hunt2012ad] versus [@schindler2018coherentist];
  Lakatos's three kinds [@lakatos1970falsification].
- **Idle detail versus irrelevant detail:** removing non-difference-makers improves an
  explanation [@strevens2008depth], and irrelevance of details is itself explanatory
  [@batterman2014minimal]; whether these agree with Deutsch's demand that "all details
  play a functional role" depends on whether "details" means parts of the explanation or
  features of the target.
- **Constitutive relevance by intervention:** [@craver2007explaining] versus
  [@baumgartner2016constitutive].

## Open questions

- Given a fixed formal language and a fixed set of explananda, do the four conditions
  extracted from Deutsch's example (non-replaceability, resistance to accommodation,
  independent support, reuse) come apart on real scientific explanations? A corpus study
  that scores the same explanations on each would settle whether one criterion or four
  are at stake.
- Is there a reformulation-invariant version of "each part does work" that is both
  decidable for a useful fragment and agrees with replacement relevance on standard
  examples (hexed salt, tacking, Persephone/Freyr)?
- Does inherent-vacuity detection, applied to formalised scientific theories rather than
  to reactive specifications, find idle parts that domain experts agree are idle?
- Can a procedure distinguish an idle part of an explanation from a robust, irrelevant
  detail of the modelled system (sloppiness, universality) without being told the level
  of description?
- For Deutsch's discreteness claim: are blends of two well-formalised rival explanations
  measurably worse on fit and on the four conditions than either rival?

## What would settle it

- **Whether the criterion is one thing:** independent scoring of a set of formalised
  historical explanation pairs (good and bad by community verdict) on replacement
  relevance, prediction-preserving variants within a fixed language, edit distance to
  accommodation of contrary data, independent support, and reuse; correlations near one
  support a single criterion, low correlations support a bundle.
- **Formulation dependence:** applying each mechanical test to several logically
  equivalent axiomatisations of the same theory; stable verdicts across them would
  answer the hyperintensionality and robustness objections for that test.
- **Idle versus robust:** cases where the answer is known (sloppy models whose effective
  theory is known; minimal models with known universality class) used as benchmarks for
  any proposed test.
- **Bradley's objection:** a definition of "accounts for" that does not reduce to
  entailment of the outcome, under which an everything-happens theory fails to account
  for a repeated result; or a proof that no such definition exists.

## Considerations for a mechanical procedure

Each condition below is separately testable given a fixed formal language, a fixed set of
explananda, a fixed background theory, and a fixed space of permitted variants. None is
defined by Deutsch with that precision; each is a reconstruction supported by the cited
literature.

1. **No idle part (premise relevance).** Removing any single part breaks the derivation
   of some explanandum. Sources: Deutsch's "all its details play a functional role"
   [@deutsch2011beginning]; [@schurz2023relevance]; [@kyburg1965salmons];
   [@liberatore2005redundancy]. Counter-examples and limits: verdict changes under
   equivalent reformulation [@schurz2023relevance]; several incomparable minimal subsets
   [@liberatore2005redundancy; @liffiton2008algorithms]; redundancy that serves
   robustness [@giaever2002functional].
2. **No idle sub-part (replacement relevance or vacuity).** Replacing any sub-part by an
   arbitrary alternative (or by true/false where polarity is fixed) breaks a derivation
   or a satisfaction. Sources: [@schurz2023relevance]; [@beer2001efficient];
   [@kupferman2003vacuity]; [@maoz2020inherent]. Limits: syntactic versions are not
   robust [@gurfinkel2012robust]; undecidable or non-r.e. beyond decidable fragments
   [@schurz2023relevance].
3. **No prediction-preserving variant.** No permitted variant of a part yields the same
   predictions on all explananda (the Persephone/Freyr test). Sources:
   [@deutsch2011beginning] pp. 20–21; internal variability [@elton2021applying];
   structural identifiability [@bellman1970structural]. Limits: requires a fixed variant
   space [@elton2021applying]; sloppy and minimal models are predictive despite many such
   variants at the parameter level [@gutenkunst2007universally; @batterman2014minimal].
4. **Resistance to accommodation.** No small permitted edit lets the explanation fit a
   designated contrary observation while keeping its fit to the rest. Sources:
   [@deutsch2011beginning] pp. 21–22, 25; [@deutsch2016logic] criterion (iii);
   [@popper1959logic]; [@lakatos1970falsification]; edit-distance formalisation
   [@ayonrinde2025evaluating]; external variability [@elton2021applying]. Limits: edit
   distance is language-relative; the Kolmogorov version is incomputable
   [@elton2021applying]; ad hoc judgements may be retroactive [@hunt2012ad].
5. **Independent support of parts.** Each part is entailed or constrained by background
   knowledge, or testable, independently of the explananda it is used to explain.
   Sources: [@deutsch2011beginning] pp. 24, 26; [@lakatos1970falsification]
   (excess content); [@schindler2018coherentist] (coherence with background). Limits:
   new theories may initially lack such support; whether it later arrives can reverse
   the verdict [@hunt2012ad].
6. **Reuse across explananda.** Parts figure in the explanation of more than one
   phenomenon, under a pattern stringent enough to exclude conjunction tricks. Sources:
   [@deutsch2011beginning] p. 24; [@friedman1974explanation]; [@kitcher1981explanatory].
   Limit: [@kitcher1976explanation] (conjunction defeats counting).
7. **Consistency with other good explanations.** Sources: [@deutsch2016logic] criterion
   (ii); [@thagard1989explanatory]. Limit: requires a prior list of "good" explanations,
   which is itself the output of the judgement.
8. **Checks that pin the object down.** Where the object is tested by a suite of checks,
   the suite kills mutants of each part. Sources: [@demillo1978hints];
   [@jia2011analysis]; [@black2000mutation]; note 23. Limit: equivalent mutants are
   undecidable [@jia2011analysis]; this measures the checks as much as the object.
9. **Discreteness (blends are worse).** Combining parts of two rival good explanations
   yields something worse than either. Source: [@deutsch2011beginning] p. 342. Limit:
   no test of this claim was found in the literature.

**What the literature says cannot be captured mechanically, and why**

- **The space of variants.** Every test needs a fixed space of permitted replacements
  and a distance; the criterion itself does not supply one, and without one every
  explanation can be varied into any other [@elton2021applying]. Deutsch holds that
  creating a better explanation from rivals needs "an additional act of creativity"
  and that new modes of explanation can always be invented
  [@deutsch2011beginning; @deutsch2016logic].
- **The explanatory relation itself.** "Accounts for" has no definition that has
  survived criticism [@bradley2017deutsch]; Deutsch declines to give one
  [@deutsch2016logic].
- **The creative phase.** Deutsch allows only a "mechanical, perspiration phase" that
  ties down details once a good explanation exists (2011, p. 342)
  [@deutsch2011beginning]; generating the explanation is not mechanised on his view.
- **Ad-hocness judgements.** Possibly aesthetic and revisable after the fact
  [@hunt2012ad] (contested by [@schindler2018coherentist]).
- **Level of description.** Telling an idle part of an explanation from a robust,
  irrelevant detail of the target requires a judgement about the level at which the
  explanation is pitched [@batterman2014minimal; @transtrum2015perspective].
- **Decidability and cost.** Equivalent-mutant detection is undecidable
  [@jia2011analysis]; relevance in full first-order logic is not recursively enumerable
  [@schurz2023relevance]; Kolmogorov measures are incomputable [@elton2021applying];
  minimal unsatisfiability and irredundancy are DP-complete and NP-complete or harder
  [@papadimitriou1988complexity; @liberatore2005redundancy].
- **Formulation.** Syntactic tests change verdict under equivalent rewriting
  [@schurz2023relevance; @gurfinkel2012robust]; a mechanical procedure can fix a normal
  form, but choosing the normal form is not itself settled by the procedure.

## Gaps

- No peer-reviewed philosophy-of-science article devoted to analysing or criticising
  "hard to vary" was found; Bradley 2017 is the only published critique located, and it
  targets the 2016 criteria. Critical discussion in blogs and forums exists and is not
  cited.
- *The Fabric of Reality* (1997) was not consulted. Szollosi and Donkin (2019,
  *Computational Brain & Behavior* 2:190–192, "Neglected sources of flexibility in
  psychological theories: from replicability to good explanations") and Szollosi and
  Newell (2020, *Trends in Cognitive Sciences* 24:1008–1018) were confirmed to exist but
  not read; whether they use the criterion was not checked, so they are not cited.
- Texts not read beyond abstracts or summaries: Popper 1959, Lakatos 1970, Zahar 1973,
  Friedman 1974, Kitcher 1976 and 1981, Woodward 2003, Craver 2007, Strevens 2008,
  Thagard 1989, Schindler 2018, Kupferman and Vardi 2003, Beer et al. 2001, Chockler et
  al. 2001, Richards and Mooney 1995, Simpson 2009. Claims about them are limited to
  their central, widely reported theses.
- Leplin (1975, *Studies in History and Philosophy of Science* 5:309–345) and Grünbaum
  (1976, *BJPS* 27:329–362) on ad hoc hypotheses were confirmed to exist but not read;
  Kupferman (2006, "Sanity checks in formal verification", CONCUR, LNCS) likewise.
- Cost of structural-identifiability testing and of least-general-generalisation
  computation is not covered by the sources consulted.

## Sources

Confirmation records are given for each key; all are `unverified` pending the verifier.

- [@deutsch2011beginning] Deutsch, D. (2011). *The Beginning of Infinity: Explanations That Transform the World*. New York: Viking. ISBN 9780670022755. Confirmed by two catalogue records: Choice review record (doi:10.5860/choice.49-2024, OpenAlex) and AMS Notices book review (Faris 2012, doi:10.1090/noti821). Page references to the 2011 Viking edition. unverified
- [@deutsch2009new] Deutsch, D. (2009). *A new way to explain explanation* [Talk]. TEDGlobal 2009, Oxford. https://www.ted.com/talks/david_deutsch_a_new_way_to_explain_explanation. non-peer-reviewed; confirmed on ted.com and TED blog session notes. unverified
- [@deutsch2016logic] Deutsch, D. (2016). The logic of experimental tests, particularly of Everettian quantum theory. *Studies in History and Philosophy of Modern Physics*, 55, 24–33. doi:10.1016/j.shpsb.2016.06.001. OpenAlex record; text read in arXiv:1508.02048v3 (section numbers from that version). unverified
- [@bradley2017deutsch] Bradley, D. (2017). Deutsch on the epistemic problem in Everettian quantum theory. *Studies in History and Philosophy of Modern Physics*, 57, 111–114. doi:10.1016/j.shpsb.2016.10.006. Crossref; accepted manuscript read (White Rose eprint 110104). unverified
- [@elton2021applying] Elton, D. C. (2021). Applying Deutsch's concept of good explanations to artificial intelligence and neuroscience – An initial exploration. *Cognitive Systems Research*, 67, 9–17. doi:10.1016/j.cogsys.2020.12.002. Crossref; text read in arXiv:2012.09318v2. unverified
- [@parascandolo2021learning] Parascandolo, G., Neitz, A., Orvieto, A., Gresele, L., & Schölkopf, B. (2021). Learning explanations that are hard to vary. *International Conference on Learning Representations (ICLR 2021)*. arXiv:2009.00329. Confirmed by arXiv API, OpenAlex and iclr.cc poster listing. unverified
- [@ayonrinde2025evaluating] Ayonrinde, K., & Jaburi, L. (2025). Evaluating explanations: An explanatory virtues framework for mechanistic interpretability. arXiv:2505.01372. preprint; text read via alphaXiv. unverified
- [@szollosi2021arrested] Szollosi, A., & Donkin, C. (2021). Arrested theory development: The misguided distinction between exploratory and confirmatory research. *Perspectives on Psychological Science*, 16(4), 717–724. doi:10.1177/1745691620966796. OpenAlex; abstract read. unverified
- [@szollosi2023toward] Szollosi, A., Donkin, C., & Newell, B. R. (2023). Toward nonprobabilistic explanations of learning and decision-making. *Psychological Review*, 130(2), 546–568. doi:10.1037/rev0000355. OpenAlex; abstract read. unverified
- [@hunt2012ad] Hunt, J. C. (2012). On ad hoc hypotheses. *Philosophy of Science*, 79(1), 1–14. doi:10.1086/663238. Crossref; abstract read. unverified
- [@schindler2018coherentist] Schindler, S. (2018). A coherentist conception of ad hoc hypotheses. *Studies in History and Philosophy of Science Part A*, 67, 54–64. doi:10.1016/j.shpsa.2017.11.011. Crossref; PhilSci-Archive preprint record (14055); abstract fragments only. unverified
- [@popper1959logic] Popper, K. R. (1959). *The Logic of Scientific Discovery*. London: Hutchinson. Routledge Classics edition 2002/2005, doi:10.4324/9780203994627 (Crossref). Text not read for this note. unverified
- [@lakatos1970falsification] Lakatos, I. (1970). Falsification and the methodology of scientific research programmes. In I. Lakatos & A. Musgrave (Eds.), *Criticism and the Growth of Knowledge* (pp. 91–196). Cambridge University Press. doi:10.1017/CBO9781139171434.009. Crossref. unverified
- [@zahar1973why] Zahar, E. (1973). Why did Einstein's programme supersede Lorentz's? (I). *British Journal for the Philosophy of Science*, 24(2), 95–123. doi:10.1093/bjps/24.2.95. Crossref (part II: 24(3), 223–262). unverified
- [@hitchcock2004prediction] Hitchcock, C., & Sober, E. (2004). Prediction versus accommodation and the risk of overfitting. *British Journal for the Philosophy of Science*, 55(1), 1–34. doi:10.1093/bjps/55.1.1. Crossref; abstract read. unverified
- [@forster1994how] Forster, M., & Sober, E. (1994). How to tell when simpler, more unified, or less ad hoc theories will provide more accurate predictions. *British Journal for the Philosophy of Science*, 45(1), 1–35. doi:10.1093/bjps/45.1.1. Crossref. unverified
- [@rissanen1978modeling] Rissanen, J. (1978). Modeling by shortest data description. *Automatica*, 14(5), 465–471. doi:10.1016/0005-1098(78)90005-5. Crossref. unverified
- [@friedman1974explanation] Friedman, M. (1974). Explanation and scientific understanding. *Journal of Philosophy*, 71(1), 5–19. doi:10.2307/2024924. Crossref. unverified
- [@kitcher1976explanation] Kitcher, P. (1976). Explanation, conjunction, and unification. *Journal of Philosophy*, 73(8), 207–212. doi:10.2307/2025559. OpenAlex. unverified
- [@kitcher1981explanatory] Kitcher, P. (1981). Explanatory unification. *Philosophy of Science*, 48(4), 507–531. doi:10.1086/289019. Crossref. unverified
- [@woodward2003making] Woodward, J. (2003). *Making Things Happen: A Theory of Causal Explanation*. Oxford University Press. doi:10.1093/0195155270.001.0001. Crossref. unverified
- [@woodward2003explanatory] Woodward, J., & Hitchcock, C. (2003). Explanatory generalizations, part I: A counterfactual account. *Noûs*, 37(1), 1–24. doi:10.1111/1468-0068.00426. Crossref (part II, Hitchcock & Woodward, 37(2), 181–199, doi:10.1111/1468-0068.00435). unverified
- [@kyburg1965salmons] Kyburg, H. E., Jr. (1965). Salmon's paper. *Philosophy of Science*, 32(2), 147–151. doi:10.1086/288034. Crossref. unverified
- [@hawthorne2004resolving] Hawthorne, J., & Fitelson, B. (2004). Discussion: Re-solving irrelevant conjunction with probabilistic independence. *Philosophy of Science*, 71(4), 505–514. doi:10.1086/423626. OpenAlex. unverified
- [@schurz1991relevant] Schurz, G. (1991). Relevant deduction: From solving paradoxes towards a general theory. *Erkenntnis*, 35(1–3), 391–437. doi:10.1007/BF00388295. Crossref. unverified
- [@schurz2023relevance] Schurz, G. (2023). Relevance as difference-making: A generalized theory of relevance and its applications. *Philosophical Studies*, 181(9), 2279–2316. doi:10.1007/s11098-023-01988-6. OpenAlex; open-access full text read. unverified
- [@gemes1994schurz] Gemes, K. (1994). Schurz on hypothetico-deductivism. *Erkenntnis*, 41(2), 171–181. doi:10.1007/BF01128826. Crossref. unverified
- [@strevens2008depth] Strevens, M. (2008). *Depth: An Account of Scientific Explanation*. Cambridge, MA: Harvard University Press. JSTOR doi:10.2307/j.ctv1dv0tnw (Crossref lists 2011 for the digital edition); review records (Levy 2011, *Biology & Philosophy*). unverified
- [@batterman2014minimal] Batterman, R. W., & Rice, C. C. (2014). Minimal model explanations. *Philosophy of Science*, 81(3), 349–376. doi:10.1086/676677. Crossref. unverified
- [@craver2007explaining] Craver, C. F. (2007). *Explaining the Brain: Mechanisms and the Mosaic Unity of Neuroscience*. Oxford: Clarendon Press. Chapter doi:10.1093/acprof:oso/9780199299317.003.0007 (Crossref); reviews in *European Journal of Philosophy* and *Metascience*. unverified
- [@baumgartner2016constitutive] Baumgartner, M., & Gebharter, A. (2016). Constitutive relevance, mutual manipulability, and fat-handedness. *British Journal for the Philosophy of Science*, 67(3), 731–756 (online 2015). doi:10.1093/bjps/axv003. OpenAlex. unverified
- [@thagard1989explanatory] Thagard, P. (1989). Explanatory coherence. *Behavioral and Brain Sciences*, 12(3), 435–467. doi:10.1017/S0140525X00057046. Crossref. unverified
- [@miller1974poppers] Miller, D. (1974). Popper's qualitative theory of verisimilitude. *British Journal for the Philosophy of Science*, 25(2), 166–177. doi:10.1093/bjps/25.2.166. Crossref. unverified
- [@liberatore2005redundancy] Liberatore, P. (2005). Redundancy in logic I: CNF propositional formulae. *Artificial Intelligence*, 163(2), 203–232. doi:10.1016/j.artint.2004.11.002. Crossref; arXiv cs/0211031 abstract and Table 1 read. unverified
- [@papadimitriou1988complexity] Papadimitriou, C. H., & Wolfe, D. (1988). The complexity of facets resolved. *Journal of Computer and System Sciences*, 37(1), 2–13. doi:10.1016/0022-0000(88)90042-6. Crossref. unverified
- [@liffiton2008algorithms] Liffiton, M. H., & Sakallah, K. A. (2008). Algorithms for computing minimal unsatisfiable subsets of constraints. *Journal of Automated Reasoning*, 40(1), 1–33. doi:10.1007/s10817-007-9084-z. Crossref. unverified
- [@oppenheimer2011computationally] Oppenheimer, P. E., & Zalta, E. N. (2011). A computationally-discovered simplification of the ontological argument. *Australasian Journal of Philosophy*, 89(2), 333–349. doi:10.1080/00048401003674482. Crossref; existing key in note 26. unverified
- [@simpson2009subsystems] Simpson, S. G. (2009). *Subsystems of Second Order Arithmetic* (2nd ed.). Cambridge University Press. doi:10.1017/CBO9780511581007. Crossref. unverified
- [@plotkin1970note] Plotkin, G. D. (1970). A note on inductive generalization. In B. Meltzer & D. Michie (Eds.), *Machine Intelligence 5* (pp. 153–163). Edinburgh University Press. Confirmed by scanned chapter on aitopics.org and by the anti-unification survey of Cerna & Kutsia (arXiv:2302.00277). unverified
- [@beer2001efficient] Beer, I., Ben-David, S., Eisner, C., & Rodeh, Y. (2001). Efficient detection of vacuity in temporal model checking. *Formal Methods in System Design*, 18(2), 141–163. doi:10.1023/A:1008779610539. Crossref. unverified
- [@kupferman2003vacuity] Kupferman, O., & Vardi, M. Y. (2003). Vacuity detection in temporal model checking. *International Journal on Software Tools for Technology Transfer*, 4(2), 224–233. doi:10.1007/s100090100062. OpenAlex (conference version CHARME'99, LNCS 1703, 82–96). unverified
- [@gurfinkel2012robust] Gurfinkel, A., & Chechik, M. (2012). Robust vacuity for branching temporal logic. *ACM Transactions on Computational Logic*, 13(1), 1–32. doi:10.1145/2071368.2071369. Crossref; arXiv:1002.4616 abstract read. unverified
- [@maoz2020inherent] Maoz, S., & Shalom, R. (2020). Inherent vacuity for GR(1) specifications. *Proceedings of ESEC/FSE 2020*, 99–110. doi:10.1145/3368089.3409669. OpenAlex; abstract read. unverified
- [@chockler2001coverage] Chockler, H., Kupferman, O., & Vardi, M. Y. (2001). Coverage metrics for temporal logic model checking. In *TACAS 2001*, LNCS 2031, 528–542. doi:10.1007/3-540-45319-9_36. Crossref (journal version *Formal Methods in System Design* 28 (2006) 189–212, doi:10.1007/s10703-006-0001-6). unverified
- [@bacchiani2026satisfaction] Bacchiani, L. (2026). Satisfaction is not explanation: Auditing vacuity and training influence in temporal-logic-guided reinforcement learning. arXiv:2609.27743. preprint; arXiv API and OpenAlex; abstract only. unverified
- [@demillo1978hints] DeMillo, R. A., Lipton, R. J., & Sayward, F. G. (1978). Hints on test data selection: Help for the practicing programmer. *Computer*, 11(4), 34–41. doi:10.1109/C-M.1978.218136. Crossref. unverified
- [@jia2011analysis] Jia, Y., & Harman, M. (2011). An analysis and survey of the development of mutation testing. *IEEE Transactions on Software Engineering*, 37(5), 649–678. doi:10.1109/TSE.2010.62. Crossref. unverified
- [@black2000mutation] Black, P. E., Okun, V., & Yesha, Y. (2000). Mutation operators for specifications. In *Proceedings ASE 2000* (pp. 81–88). IEEE. doi:10.1109/ASE.2000.873653. Crossref; abstract read. unverified
- [@zeller2002simplifying] Zeller, A., & Hildebrandt, R. (2002). Simplifying and isolating failure-inducing input. *IEEE Transactions on Software Engineering*, 28(2), 183–200. doi:10.1109/32.988498. Crossref; abstract read. unverified
- [@weiser1984program] Weiser, M. (1984). Program slicing. *IEEE Transactions on Software Engineering*, SE-10(4), 352–357. doi:10.1109/TSE.1984.5010248. Crossref. unverified
- [@morris1991factorial] Morris, M. D. (1991). Factorial sampling plans for preliminary computational experiments. *Technometrics*, 33(2), 161–174. doi:10.1080/00401706.1991.10484804. Crossref. unverified
- [@saltelli2008global] Saltelli, A., Ratto, M., Andres, T., Campolongo, F., Cariboni, J., Gatelli, D., Saisana, M., & Tarantola, S. (2008). *Global Sensitivity Analysis: The Primer*. Chichester: Wiley. doi:10.1002/9780470725184 (Crossref issue date 2007). unverified
- [@saltelli2010how] Saltelli, A., & Annoni, P. (2010). How to avoid a perfunctory sensitivity analysis. *Environmental Modelling & Software*, 25(12), 1508–1517. doi:10.1016/j.envsoft.2010.04.012. Crossref. unverified
- [@bellman1970structural] Bellman, R., & Åström, K. J. (1970). On structural identifiability. *Mathematical Biosciences*, 7(3–4), 329–339. doi:10.1016/0025-5564(70)90132-X. Crossref. unverified
- [@gutenkunst2007universally] Gutenkunst, R. N., Waterfall, J. J., Casey, F. P., Brown, K. S., Myers, C. R., & Sethna, J. P. (2007). Universally sloppy parameter sensitivities in systems biology models. *PLoS Computational Biology*, 3(10), e189. doi:10.1371/journal.pcbi.0030189. Crossref. unverified
- [@transtrum2015perspective] Transtrum, M. K., Machta, B. B., Brown, K. S., Daniels, B. C., Myers, C. R., & Sethna, J. P. (2015). Perspective: Sloppiness and emergent theories in physics, biology, and beyond. *Journal of Chemical Physics*, 143(1), 010901. doi:10.1063/1.4923066. Crossref; abstract read. unverified
- [@meyes2019ablation] Meyes, R., Lu, M., de Puiseau, C. W., & Meisen, T. (2019). Ablation studies in artificial neural networks. arXiv:1901.08644. preprint; arXiv API. unverified
- [@jonas2017could] Jonas, E., & Kording, K. P. (2017). Could a neuroscientist understand a microprocessor? *PLoS Computational Biology*, 13(1), e1005268. doi:10.1371/journal.pcbi.1005268. Crossref; existing key in references.bib. unverified
- [@giaever2002functional] Giaever, G., Chu, A. M., Ni, L., Connelly, C., Riles, L., Véronneau, S., et al. (2002). Functional profiling of the *Saccharomyces cerevisiae* genome. *Nature*, 418(6896), 387–391. doi:10.1038/nature00935. Crossref. Proportion of essential genes stated approximately; abstract not seen. unverified
- [@richards1995automated] Richards, B. L., & Mooney, R. J. (1995). Automated refinement of first-order Horn-clause domain theories. *Machine Learning*, 19(2), 95–131. doi:10.1007/BF01007461. Crossref; abstract via UT Austin publication page. unverified
