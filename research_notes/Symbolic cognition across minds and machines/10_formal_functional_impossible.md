---
id: "10"
slug: formal_functional_impossible
title: Formal versus functional competence, impossible languages, and LLMs as theories of human language
cluster: C
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, PubMed, alphaXiv, Crossref, OpenAlex, arXiv API, LingBuzz, Consensus]
queries: ["Dissociating language and thought in large language models Mahowald", "Functional specificity for high-level linguistic processing Fedorenko Behr Kanwisher", "Broad domain generality frontal parietal Fedorenko Duncan Kanwisher", "computer code comprehension domain-general executive Ivanova", "Large languages impossible languages human brains Moro Greco Cappa", "Broca's area and the language instinct Musso", "Neural correlates acquisition natural language syntax Tettamanti", "Three reasons why AI doesn't model human language Bolhuis", "Priorless recurrent networks learn curiously", "Mission: Impossible Language Models", "Kallini do not compare impossible languages constituency Hunter", "Biasless language models learn unnaturally Ziv Lan Chemla", "Anything goes crosslinguistic impossible language learning", "Can language models learn typologically implausible languages", "LLM probabilities possible impossible language Leivada", "How linguistics learned to stop worrying and love the language models (BBS commentaries)", "Why large language models are poor theories Katzir", "Why linguistics will thrive Kodner Payne Heinz", "Rawski Baumont lingbuzz", "Large language models poverty of the stimulus Lan Chemla Katzir", "Large language models and theoretical linguistics Fox Katzir", "Systematic testing three language models Dentella", "Language models align with human judgments Hu Mahowald", "Testing AI language comprehension insensitivity meaning", "DALL-E 2 syntactic processes Leivada", "Fundamental principles of linguistic structure ChatGPT Murphy", "Climbing towards NLU Bender Koller", "Provable limitations meaning ungrounded form", "How poor is the stimulus Yedetore", "transformers recursive nested constructions Lakretz", "Evidence from formal logical reasoning language of thought Kean", "Pass p90 (2026-12-07): LingBuzz 008314 Milway record and PDF; Crossref and Vernon Press record of Artificial Knowledge of Language (Mendivil-Giro); Ziv Lan Chemla EACL 2026 full text (Milway citation); Kallini Potts commentary arXiv 2512.09394; Futrell Mahowald response arXiv 2604.09501; Kallini et al. 2024 appendices D and E; OpenAlex and Consensus: structure-dependent vs linear or counting rules in artificial language learning, agreement and marker placement, impossible-language learning in humans; Srinivas et al. 2025 PLSA full text; Harrigan Srinivas 2026 SSRN; Nowak Baggio 2017; Hunter 2025 arXiv full text; Katzir 2023 full text; McCoy BBS commentary arXiv 2605.10061"]
related_topics: ["01", "02", "06", "07", "09", "11", "12", "13"]
---

# Formal versus functional competence, impossible languages, and LLMs as theories of human language

## Scope

This note covers four connected literatures, read from the standpoint of the classical
computational and biolinguistic tradition fixed in the charter:

1. The distinction between **formal** and **functional linguistic competence** proposed by
   Mahowald, Ivanova, Blank, Kanwisher, Tenenbaum and Fedorenko (2024), and the
   neuroimaging and lesion evidence it rests on (the language network versus the
   multiple-demand and theory-of-mind networks).
2. The **impossible-languages argument** (Moro and colleagues): the human brain treats
   rules that violate structure dependence differently from rules that respect it, and the
   argument that large language models (LLMs) lack any analogue of that boundary. The
   note records the evidence for and against, including Kallini et al. (2024) and the
   critiques and failed generalisations that followed (honesty clause, charter §4.2).
3. The case, from generative linguistics and the symbolic camp, that LLMs are **not
   theories of human linguistic competence** (Katzir; Kodner, Payne & Heinz; Lan, Chemla &
   Katzir; Fox & Katzir; Rawski & Baumont; Bolhuis, Crain, Fong & Moro; Leivada, Dentella,
   Murphy, Marcus), including the 2025–2026 *Behavioral and Brain Sciences* (BBS) treatment
   of Futrell & Mahowald's target article.
4. **Form versus meaning** (Bender & Koller 2020) and its formal and philosophical
   sequels, and the question of what an LLM would have to show to count as a model of
   I-language rather than of E-language strings.

Left to other notes: the neurobiology and formal theory of Merge, structure dependence
and hierarchical syntax (02); language versus a language-independent LoT in human
uniqueness (06); comparative syntax in animals (07); the general architectural boundary
of reasoning and out-of-distribution failure (09); neurosymbolic and LLM-Modulo
architectures (11); causal abstraction and mechanistic interpretability as tests of
whether networks implement symbolic algorithms (12); internal disputes about the
language–thought relation and modularity (13).

Marr-level tags follow Marr's three levels of analysis [@marr1982vision]. Statistical
models enter only as the targets of symbolic-camp refutations (charter §4.1).
Where the symbolic case has met a serious empirical challenge, the challenge and the
response are reported (charter §4.2).

### Seed verification (corrections to the topic brief)

- Mahowald et al. 2024: confirmed, *Trends in Cognitive Sciences* 28(6):517–540.
- Fedorenko, Behr & Kanwisher 2011 (PNAS 108(39):16428–16433), Fedorenko, Duncan &
  Kanwisher 2013 (PNAS 110(41):16616–16621): confirmed.
- Ivanova et al. 2020: confirmed, *eLife* 9:e58906 (the brief's title is correct).
- Moro, Greco & Cappa 2023: confirmed, *Cortex* 167:82–85.
- Bolhuis, Crain, Fong & Moro 2024: confirmed, *Nature* 627(8004):489 (Correspondence).
  The same authors extended the argument in a 2026 BBS commentary (below).
- Mitchell & Bowers 2020: confirmed, COLING 2020, pp. 5147–5158.
- Kallini et al. 2024: confirmed, ACL 2024 (Long Papers), pp. 14691–14714.
- Chomsky, Roberts & Watumull 2023: New York Times opinion essay, 8 March 2023;
  non-peer-reviewed.
- Katzir 2023: confirmed, *Biolinguistics* 17, e13153.
- Kodner, Payne & Heinz 2023: confirmed as a preprint (arXiv:2308.03228; LingBuzz
  007485); not peer-reviewed.
- Lan, Chemla & Katzir 2024: confirmed, *Linguistic Inquiry*, advance online publication
  (Crossref pages 1–28), DOI 10.1162/ling_a_00533.
- Fox & Katzir 2024: confirmed, *Theoretical Linguistics* 50(1–2):71–76. It is a reply to
  Ambridge & Blything (2024) in the same issue.
- **Rawski & Baumont 2023: corrected.** No work titled "Modern language models are not
  models of language" by these authors exists. The work is Rawski & Baumont, "Modern
  Language Models Refute Nothing", LingBuzz 007203 (v1 March 2023, current November 2023),
  not peer-reviewed. The title in the brief resembles Veres (2021, arXiv:2112.07055), a
  different author.
- Dentella, Günther & Leivada 2023: confirmed, PNAS 120(51):e2309583120.
- Dentella, Günther, Murphy, Marcus & Leivada 2024: confirmed, *Scientific Reports*
  14:28083.
- Leivada, Murphy & Marcus 2023: confirmed, *Social Sciences & Humanities Open*
  8(1):100648.
- Bender & Koller 2020: confirmed, ACL 2020, pp. 5185–5198.
- Piantadosi 2023: circulated on LingBuzz (007180) in 2023; published as Piantadosi
  (2024), chapter 15 in Gibson & Poliak (eds.), *From fieldwork to linguistic theory: A
  tribute to Dan Everett*, Language Science Press, pp. 353–414. Used as target only.
- "Leivada, Dentella & Günther 2024" in the brief: two items match. One is the PNAS reply
  to Hu et al. (Leivada, Günther & Dentella 2024). The other is "Evaluating the language
  abilities of Large Language Models vs. humans: Three caveats" (*Biolinguistics* 18).
  Both are recorded.

## Key findings

Findings are grouped by the brief's six key questions. Each group opens with a takeaway
and closes with inferences and gaps (researcher.md format), inside the protocol's
numbered-claim format.

### KQ1. Formal vs functional competence: definitions, neural evidence, and what follows for LLM "reasoning"

**Takeaway.** Mahowald et al. separate the competence to get linguistic *form* right from
the non-linguistic capacities needed to *use* language (reasoning, world knowledge,
situation modelling, social cognition). They ground the split in a robust neural
dissociation: a left fronto-temporal language network that does not support arithmetic,
logic, code, music or mental-state reasoning, and separate multiple-demand and
theory-of-mind networks that do. For the symbolic camp the dissociation is welcome:
reasoning in humans does not run on linguistic form, so fluent text is no evidence of
reasoning. What the camp rejects is the paper's further claim that LLMs have mastered
formal competence in the sense of the human language faculty (KQ3, KQ4).

1. Mahowald et al. define **formal linguistic competence** as "the knowledge of rules and
   statistical regularities of language", that is, the capacities required to produce and
   comprehend a language by "getting the form of language right": phonotactics,
   productive morphology, knowledge of which words fit which syntactic slots, and syntax.
   They define **functional linguistic competence** as the "non-language-specific cognitive
   functions that are required when using language … in real-world circumstances",
   divided into formal reasoning, world knowledge, situation modelling and social
   reasoning (pragmatics, theory of mind). (Wording quoted from the arXiv v3 preprint of the
   TiCS paper, April 2024; the published wording may differ slightly.) [Marr:C]
   [Evidence:review] [@mahowald2024dissociating]
2. The distinction is motivated by two fallacies that the authors attribute to conflating
   language and thought: "good at language → good at thought" (fluency taken as
   intelligence) and its contrapositive "bad at thought → bad at language". [Marr:C]
   [Evidence:theoretical] [@mahowald2024dissociating]
3. In individually localised language regions (sentences > nonword lists), Fedorenko,
   Behr & Kanwisher found "little or no response" to arithmetic, working memory, cognitive
   control and music, the non-linguistic functions most often claimed to share these
   regions. [Marr:I] [Evidence:neuroimaging] [@fedorenko2011functional]
4. A separate set of frontal and parietal **multiple-demand (MD)** regions is engaged by the
   *same voxels* across tasks from arithmetic to working-memory storage to inhibition. These
   regions often lie directly next to domain-specific ones, including within Broca's area.
   [Marr:I] [Evidence:neuroimaging] [@fedorenko2013broad; @fedorenko2012language]
5. Comprehending computer code (Python; the graphical language ScratchJr) produced strong
   bilateral MD responses but weak or no language-network responses, even though code is
   "structurally similar to natural language". Independently, code comprehension shares
   fronto-parietal resources with formal logical inference. Explicit symbol manipulation in
   an artificial formal language therefore runs outside the language network. [Marr:I]
   [Evidence:neuroimaging] [@ivanova2020comprehension; @liu2020computer]
6. **Lesion evidence.** An agrammatic aphasic patient retained causal reasoning and
   theory-of-mind performance. Three men with large left perisylvian lesions and severe
   grammatical impairment kept all basic calculation procedures, including problems
   "involving recursiveness and structure-dependent operations" such as bracket equations.
   Recursive, structure-dependent computation in mathematics therefore does not depend on
   intact grammar. [Marr:A/I; the inference runs from a lesion dissociation (I) to separate
   procedures (A)] [Evidence:lesion] [@varley2000evidence; @varley2005agrammatic]
7. Deductive inference and algebraic reasoning dissociate from natural-language syntax in
   fMRI. In professional mathematicians, advanced mathematical reflection recruits brain
   networks distinct from the language areas.
   [Marr:I] [Evidence:neuroimaging] [@monti2009boundaries; @monti2012thought;
   @amalric2016origins]
8. The most direct recent test: the language network is not engaged during logical
   reasoning, and people with severe aphasia perform logic tasks normally. Inductive
   reasoning recruits the MD network; deductive reasoning draws on regions distinct from
   both the language and MD networks. The authors conclude that "the language of thought
   is not natural language". [Marr:I, with an inference to Marr:A about the format of
   reasoning representations] [Evidence:neuroimaging] [Evidence:lesion]
   [@kean2026evidence] (cross-reference 06, 13)
9. The language network is recruited, but not required, for non-verbal event semantics:
   it responded during plausibility judgements on pictures, yet two individuals with
   global aphasia judged the plausibility of pictured events close to control level
   while being severely impaired at sentence–picture matching. [corrected by verifier]
   [Marr:I] [Evidence:neuroimaging] [Evidence:lesion] [@ivanova2021language]
10. Synthesising reviews describe the "core" language network as strongly interconnected,
    independent of modality, causally important for language and language-selective. They
    describe it as plausibly storing linguistic knowledge and supporting the retrieval and
    combination of words and constructions, working closely with but distinct from the
    systems for knowledge and reasoning. [corrected by verifier] [Marr:I] [Evidence:review]
    [@fedorenko2016language; @fedorenko2024languageb]
11. A recent preprint from Dehaene's group reports distinct amodal networks, the same for
    written and spoken input, for (i) syntax and semantics, (ii) mathematical versus
    non-mathematical knowledge, (iii) geometry versus arithmetic and (iv) social knowledge.
    The result was replicated in adolescents. This fits domain-specific compositional
    systems ("languages of the brain") rather than one general language-based medium.
    [Marr:I] [Evidence:neuroimaging] [@moreno2025languages] (preprint)
12. Mahowald et al. conclude that LLMs "possess substantial formal linguistic competence, at
    least in English". They describe functional competence as "patchy", often dependent on
    specialised fine-tuning or coupling to external modules. They recommend architectural
    or emergent **modularity** for future systems. [Marr:C/A] [Evidence:review]
    [@mahowald2024dissociating]. The first conjunct is the claim the symbolic camp contests
    (findings 34–54). The second, and the call for modularity, converge with the
    symbolic camp's architectural proposals (cross-reference 11).
13. **What follows for LLM "reasoning".** On Mahowald et al.'s own framework, fluent
    linguistic output cannot be evidence of reasoning, because reasoning in humans is
    implemented in networks that do not process linguistic form (findings 3–9). Any claim
    that an LLM reasons therefore needs independent evidence at the level of functional
    competence: out-of-distribution, variable-binding and planning tests (cross-reference 09,
    11). [Marr:C] [Evidence:theoretical] [@mahowald2024dissociating; @fedorenko2016language]

**Inferences.**
- The neural dissociation supports two classical symbolic theses: Fodorian modularity of
  the input system for language [@fodor1983modularity], and a language of thought
  distinct from any natural language [@fodor1975language]. Kean et al. (2026) make the
  second point explicitly. The dissociation is therefore an asset to the symbolic camp's
  account of *thought*, independent of its account of *syntax*. [Marr:C/I]
- Mahowald et al.'s "formal competence" includes knowledge of "statistical regularities".
  That differs from Chomsky's competence, a mind-internal generative procedure or
  I-language [@chomsky1965aspects; @chomsky1986knowledge]. Mahowald et al. operationalise
  formal competence as the computations of the language network. Showing that an LLM
  approximates the *string distribution* of a language therefore does not show that it
  has formal competence in the I-language sense (KQ6). [Marr:C]
- The symbolic camp can accept the "bad at thought → bad at language" warning while
  rejecting the inference from good performance on strings to possession of a grammar.
  The two are logically independent.

**Gaps.**
- The neural evidence comes almost entirely from fMRI localisers and lesion case series.
  There is little intracranial or causal-stimulation evidence on whether the language
  network's computations are discrete and hierarchical (cross-reference 02, 08).
- The TiCS version's exact definitional wording was not checked against the publisher
  PDF; quotations above come from the arXiv v3 preprint.

### KQ2. Impossible languages and LLMs: the argument and the evidence for and against

**Takeaway.** The impossible-languages argument has a strong human neuroimaging base:
Broca's area tracks the learning of structure-dependent rules but not rigid, count-based
rules. In its strong public form ("LLMs learn possible and impossible languages with equal
facility") it is too strong. Kallini et al. (2024) found real but graded learnability
differences in GPT-2. Those differences, however, do not isolate structure dependence
(Hunter 2025), fail to generalise across nine languages (Ziv, Lan & Chemla 2026), are
partly explained by randomness, complexity or information locality (Bowers & Mitchell 2026;
Janarthan et al. 2026), and diminish at larger model sizes (Jia et al. 2026, preprint).
The defensible symbolic claim is narrower: no tested LLM shows the human asymmetry between
constituency-based and count-based dependencies.

14. **Concept.** An "impossible language", in Moro's sense, is a logically possible rule
    system that no human grammar instantiates and that the language faculty does not
    acquire. The paradigm case is rules stated over linear position or word counts (rigid
    distances) rather than hierarchical structure (relative, non-rigid positions). The
    boundaries of possible languages are taken as evidence of the brain's constraints on
    grammar ("the boundaries of Babel"). [Marr:C] [Evidence:theoretical]
    [@moro2008boundaries; @moro2016impossible; @everaert2015structures]
15. A behavioural precursor taught an invented language (Epun) to a polyglot savant
    ("Christopher") and to controls. Epun mixed possible rules, structure-dependent but
    linguistically impossible rules, and structure-independent (word-counting) rules.
    According to the full-text quotations recorded in note 02, the structure-independent
    rules "proved impossible for everyone", controls included. The controls, but not
    Christopher in the initial stages, managed the structure-dependent but impossible
    rules, which the authors attribute to general problem solving. The common retelling
    that controls solved the structure-independent rules as puzzles is not supported by
    the text. [corrected by verifier] [Marr:A] [Evidence:behavioural] [@smith1993learning]
16. **Tettamanti et al. 2002.** In fMRI with 14 adults learning grammatical and
    non-grammatical (unattested) rules, grammatical rules specifically activated a
    left-hemisphere network including Broca's area. Higher proficiency led to more Broca's
    activation for grammatical rules only. [Marr:I] [Evidence:neuroimaging]
    [@tettamanti2002neural]
17. **Musso et al. 2003.** German speakers learned "real" rules of Italian or Japanese and
    "unreal" rules that used the same lexicon but violated principles of Universal Grammar,
    for example rules referring to linear word position. Activation increased over time in
    Broca's area only during acquisition of real rules, independent of language. [Marr:I]
    [Evidence:neuroimaging] [@musso2003broca]
18. **Domain-general twist.** When the rigid versus non-rigid contrast was implemented in
    visuo-spatial sequences, acquisition of non-rigid "syntax" again activated left BA44,
    and rigid syntax did not. The authors conclude that "one single 'grammar without words'
    serves different higher cognitive functions". [Marr:I] [Evidence:neuroimaging]
    [@tettamanti2009syntax] (see Internal debates)
19. Human learners of an artificial language overwhelmingly favour abstract structural
    similarity to English over preserving surface word order. This is a behavioural
    signature of a bias toward structure over strings. [Marr:A] [Evidence:behavioural]
    [@culbertson2014language] (cross-reference 02)
20. **Moro, Greco & Cappa 2023** argue that "the existence of impossible languages for
    humans does not have any equivalent for LLM", "making them unsuitable models of
    the human language faculty, especially for a neurobiological point of view". The
    argument rests on two premises: the distinction between machines and humans, and that
    between competence and performance. [Marr:C/I] [Evidence:theoretical]
    [@moro2023large]
21. **Chomsky, Roberts & Watumull 2023** (non-peer-reviewed): LLMs "are incapable of
    distinguishing the possible from the impossible" and "learn humanly possible and
    humanly impossible languages with equal facility". The online text linked this claim
    to Mitchell & Bowers (2020). [Marr:C] [Evidence:theoretical] [@chomsky2023noam]
    (quoted via @bowers2026studies)
22. **Bolhuis, Crain, Fong & Moro 2024** (*Nature* correspondence) state that LLMs "should
    not be seen as being models of how human language works and is acquired". Their later
    BBS commentary spells out the reasons: LLMs analyse "externalized strings of words"
    whereas human language rests on "a mind-internal computational system that
    recursively generates hierarchical thought structures"; LLMs need vast data while the
    language system "grows with minimal external input"; and humans "can readily
    distinguish between real language and impossible languages". [Marr:C] [Evidence:theoretical]
    [@bolhuis2024three; @bolhuis2026large] (The full Nature text could not be retrieved;
    the three reasons are confirmed from the 2026 commentary abstract and arXiv text.)
23. **Mitchell & Bowers 2020.** Recurrent networks without linguistic priors learned number
    agreement just as readily in unnatural sentence structures "not found within any
    natural languages and which humans struggle to process". Analysis of the weights showed
    "a lack of a unified concept of number agreement", with substantial overlap between the
    weights handling natural and unnatural structures. [Marr:A] [Evidence:computational]
    [@mitchell2020priorless]
24. **Kallini et al. 2024 (challenge).** GPT-2 small was trained from scratch on perturbed
    versions of the roughly 100M-word BabyLM corpus. The perturbations were random and
    deterministic shuffles, local and even–odd shuffles, partial and full reversals, and
    count-based "hop" rules placing an agreement marker four tokens or four words after the
    verb. The paper's core finding is that "GPT-2 struggles to learn impossible languages
    when compared to English as a control, challenging the core claim". Perplexity separated
    the shuffles most clearly. For hop languages, perplexity differences were small, but
    targeted surprisal tests and interchange interventions showed the natural (NoHop)
    rule learned earlier and more robustly than the count-based rules. [Marr:A]
    [Evidence:computational] [@kallini2024mission]
25. **Hunter 2025 (formal critique).** The decisive WordHop versus NoHop comparison
    confounds *count-based versus constituency-based* rules with *non-adjacent versus
    adjacent* dependency. The linguistically relevant asymmetry is between count-based and
    constituency-based *non-adjacent* dependencies, illustrated with auxiliary inversion and
    hierarchical agreement. Kallini et al.'s comparison "leave[s] the issue untouched".
    Hunter proposes matched alternatives: markers at a constituency-defined offset versus
    a count-defined offset. [Marr:C] [Evidence:theoretical] [@hunter2025kallini]
26. **Ziv, Lan & Chemla 2026 (failed generalisation).** Kallini et al.'s method was extended
    to nine languages (Danish, English, Finnish, French, German, Greek, Hebrew, Italian,
    Russian) and six perturbations. Only 28 of 54 language–perturbation pairs went in the
    expected direction (two-sided binomial p = 0.892). Variance in learnability metrics was
    far higher across languages than across each language's possible and impossible
    variants, so "GPT-2 provides no systematic separation between the possible and the
    impossible". In several cases (e.g., English and Italian full reversal, most SWITCH
    perturbations) the impossible variant was learned *more* easily. [Marr:A]
    [Evidence:computational] [@ziv2026biasless]
27. **Yang et al. 2025 (partial support for Kallini).** Across 12 languages from 4 families,
    GPT-2 small "can largely distinguish attested languages from their impossible
    counterparts" but "does not achieve perfect separation between all the attested
    languages and all the impossible ones". For noun-phrase orders based on Greenberg's
    Universal 20, perplexity did not separate attested from unattested orders, though a
    generalisation test did. The authors conclude that LMs show "some human-like inductive
    biases", but "weaker than those found in human learners". [Marr:A]
    [Evidence:computational] [@yang2025anything]
28. **Xu et al. 2026.** In naturalistic counterfactual versions of English and Japanese, LMs
    learned "subtly implausible" word-order languages more slowly but "eventually reach
    similar performance on some metrics regardless of typological plausibility". These
    are typologically *implausible*, not humanly *impossible*, languages. Ziv et al. argue
    that the distinction matters because some typological tendencies have domain-general or
    functional sources. [Marr:A] [Evidence:computational] [@xu2026language;
    @ziv2026biasless]
29. **Bowers & Mitchell 2026 (BBS commentary).** Reviewing the literature, they report that
    "LMs often learn attested and many impossible languages equally well". The hard-to-learn
    impossible languages are "simply more complex (or random)". In Kallini et al. the
    hardest language was a random shuffle with "no structure to learn", and several
    impossible languages, including a Mitchell & Bowers one, were learned almost as easily
    as English. A learner that does well on some data distributions must do badly on
    others (no-free-lunch), so failures on *some* impossible languages are uninformative,
    and successes on others falsify the model. [Marr:A] [Evidence:review]
    [@bowers2026studies]
30. Further results point the same way. LLMs trained on backward-ordered scientific text
    performed as well as on forward text on a neuroscience benchmark (preprint). In a
    minimal-pair benchmark across 8 models, the results "do not reveal a unique surprisal
    signature for ungrammatical prompts" [corrected by verifier]: semantically odd
    sentences drew even higher surprisal, so string probability is not a reliable proxy
    for grammaticality or for the possible/impossible boundary (preprint). Pretrained billion-parameter models
    (Llama 3.2, Qwen 2.5) fine-tuned on Kallini-style impossible languages narrowed the
    perplexity gap with scale, to about 1–3% for reverse and hop languages at 14B, whereas
    GPT-2 (117M) degraded markedly; gaps for shuffle languages persisted at scale (about
    10–40% at 14B) (preprint). [corrected by verifier] [Marr:A]
    [Evidence:computational] [@luo2024beyond; @leivada2025large; @jia2026scaling]
31. **Linking hypotheses.** Transformers trained on impossible variants of English showed
    only gradual degradation in grammatical sensitivity (BLiMP), "mediated by the
    language's information locality", but pronounced failures in *generation* at longer
    lengths. The authors propose generative deficiency and transmission failure as the
    linking hypothesis between model behaviour and non-attestation. BLiMP accuracy tracked
    the training language's 4-local entropy, and non-local tasks degraded no faster than
    local ones. On this note's reading (not the authors' claim), the models' graded
    preferences track a domain-general locality measure rather than structure dependence
    as such. [corrected by verifier] [Marr:A] [Evidence:computational]
    [@janarthan2026transformers]
32. **The Kallini group's position by 2026.** Kallini & Potts (BBS commentary) propose a
    "phased research program in which LM architectures are iteratively refined to better
    discriminate between possible and impossible languages". This implicitly grants that
    current architectures do not yet discriminate adequately. [Marr:A]
    [Evidence:theoretical] [@kallini2026language]
33. Bowers (*Psychological Review*) lists three findings that suggest artificial networks
    lack human inductive biases. (a) Children, but not networks, create well-structured
    languages from degraded input. (b) Networks, but not humans, learn possible and
    impossible languages "in similar ways with similar facility". (c) Humans, but not
    networks, show a critical period, and adding an innate prior improved network–human
    alignment. [Marr:A] [Evidence:review] [@bowers2026successes]

**Inferences.**
- Read at Marr's computational level, the impossible-languages argument is a claim about
  the *class* of attainable grammars: structure-dependent, never count-based. Its test in
  any learner is an *asymmetry* between matched constituency-based and count-based rules
  [@hunter2025kallini], measured across languages [@ziv2026biasless], with complexity and
  randomness controlled [@bowers2026studies]. No published LLM study yet meets all three
  conditions. That is the precise state of the evidence: neither the strong "equal
  facility" claim nor Kallini et al.'s rebuttal has been established in the form the
  theory requires.
- Where LMs do show graded preferences, the evidence points to *information locality* and
  sequence complexity [@kallini2024mission; @janarthan2026transformers]. Those are
  domain-general processing properties, not to be confused with structure dependence. Even
  a robust ease-of-learning asymmetry would not by itself show a human-like boundary. The
  boundary is *hypothesised* to be categorical at the level of the language faculty:
  count-based rules lie "outside the capacity of the mental faculties that are recruited in
  naturalistic language development" [@hunter2025kallini]. The human evidence for it,
  however, is a difference in neural recruitment and response time, not in attainable
  accuracy (findings 16–17; addendum B4), and Hunter's test for any learner is a matched
  asymmetry, not a categorical gap (addendum, Round 2, S19). [corrected by verifier]
- The scaling result [@jia2026scaling] (preprint) cuts against using LM ease-of-learning
  as evidence of UG-like bias. Larger models narrow the possible/impossible gap rather
  than sharpening it, which is the opposite of what a human-like boundary predicts.

**Gaps.**
- No study has implemented Hunter's matched constituency-offset versus count-offset
  contrast in an LM. No human artificial-language study with this matched design was
  located either (see the addendum, R32). [corrected by verifier]
- The human impossible-language fMRI studies are few, adult, small-sample (e.g., n = 14)
  and from a small set of laboratories. I found no independent large-sample replication
  of Musso et al. (2003) with modern individual-subject localisers.
- Milway (LingBuzz 008314, dated August 2024; cited by Ziv et al. as 2025), a conceptual
  critique of Kallini et al., is now checked and recorded as a non-peer-reviewed
  manuscript (see the addendum, R19). [corrected by verifier]

### KQ3. LLMs as theories of linguistic cognition: the symbolic-camp replies

**Takeaway.** The replies to Piantadosi and to Futrell & Mahowald converge on five
arguments. (i) LLMs fail the minimal adequacy condition of reaching human generalisations
from human-sized data (ATB movement, parasitic gaps, auxiliary inversion). (ii) They
provide no explanation of typology. (iii) They draw no competence–performance distinction.
(iv) They draw no grammaticality–likelihood distinction. (v) A predictive artefact is not
an interpretable scientific theory. The strongest empirical form is the poverty-of-stimulus
evidence (Lan, Chemla & Katzir 2024; Yedetore et al. 2023). The 2025–2026 BBS exchange
sharpened rather than settled the dispute.

34. **Target (one sentence).** Piantadosi (2024; LingBuzz 2023) claimed that modern
    language models are better linguistic theories than generative proposals and that they
    "refute" Chomsky's approach. [Marr:C] [Evidence:theoretical] [@piantadosi2024modern]
    (target only)
35. **Katzir 2023**, first argument: a model of human linguistic cognition must at least
    reach human-like generalisations after training on comparable data. LLMs fail this
    "low bar". Ross's across-the-board (ATB) generalisation (a gap in one conjunct requires
    a gap in the other) was violated by ChatGPT/GPT-4 in exchanges dated 19 April 2023, and
    four LLMs failed it in earlier tests. Since children reliably acquire the constraint,
    they are "suitably biased" and LLMs are not. [Marr:C/A] [Evidence:theoretical]
    [Evidence:computational] [@katzir2023large]
36. Katzir's further arguments. **Typology:** innate biases show up in universals such as
    the conjunct-gap constraint, the ban on adjunct questions out of relative clauses,
    regular (finite-state) phonology, and conservativity of determiners; LLMs explain none
    of them. **Competence vs performance:** an LLM's failure is always a failure of its
    knowledge, never a resource limitation that more time could repair, as it is for
    humans with centre-embedding. **Likely vs grammatical:** models prefer a frequent
    ungrammatical continuation over a grammatical unlikely one. **Generalisation:** shown
    strings of the form aⁿbᵐcⁿdᵐ, ChatGPT failed to notice the matching counts. [Marr:C]
    [Evidence:theoretical] [@katzir2023large; @chomsky1957syntactic]
37. Katzir contrasts gradient-trained networks with networks trained to minimise
    **description length** (MDL). MDL networks learn aⁿbⁿ, aⁿbⁿcⁿ, aⁿb²ⁿ, aⁿbᵐcⁿ⁺ᵐ and
    addition, often with 100% accuracy and with formal proofs that the accuracy holds for
    every input. This is an existence proof that a learning criterion corresponding to
    rational theory choice yields exact, transparent grammars where standard training does
    not. [Marr:A] [Evidence:formal] [Evidence:computational] [@lan2022minimum;
    @katzir2023large] (MDL is an information-theoretic measure; in scope under charter §4.1)
38. **Lan, Chemla & Katzir 2024** (*Linguistic Inquiry*) answer Wilcox, Futrell & Levy
    (2024), who argued that LMs acquire filler–gap dependencies and island constraints, which
    they took as evidence against the argument from the poverty of the stimulus (APS) "for
    this particular structure" [corrected by verifier]. Looking at parasitic
    gaps and ATB movement, they find that current networks "do not succeed in acquiring or
    even adequately approximating wh-movement" from corpora the size of children's input.
    One model improved considerably when training data were artificially enriched with these
    constructions, which suggests (tentatively, in the authors' words) that the failure
    reflects poverty of the input and so *supports* the APS. [Marr:A]
    [Evidence:computational] [@lan2024large; @wilcox2024using]
39. **Yedetore et al. 2023.** LSTMs and Transformers trained on child-directed speech from
    CHILDES, similar in quantity and content to children's input, captured surface
    statistics well. For English yes/no questions, however, they generalised "in a way more
    consistent with an incorrect linear rule than the correct hierarchical rule". Human-like
    generalisation "requires stronger biases than the general sequence-processing biases of
    standard neural network architectures". [Marr:C] [Evidence:computational]
    [@yedetore2023poor] (cross-reference 02) Linking inference: the rule adopted on
    ambiguous data is read as the learner's inductive bias. [Marr:C/A]
40. Earlier, among sequence-to-sequence networks trained on question formation, explicit
    tree structure in the architecture was the dependable source of hierarchical
    generalisation [@mccoy2020syntax]. [Marr:A] [Evidence:computational] (claim from title
    and secondary sources; abstract not retrieved)
41. **Kodner, Payne & Heinz 2023** (preprint). (1) Humans reach linguistic competence on
    "several orders of magnitude less data". (2) What LLMs reveal about human language is
    like what aeroplanes reveal about bird flight. (3) LLMs cannot be scientific theories
    because "scientific theories must provide interpretable explanations, not just
    predictions". (4) Deciding whether LLMs rival human capacities requires a separate
    theory of those capacities, which generative linguistics provides. [Marr:C]
    [Evidence:theoretical] [@kodner2023linguistics]
42. **Rawski & Baumont 2023** (non-peer-reviewed, LingBuzz): "MLMs like GPT are useful tools,
    but useless as theories". An earlier peer-reviewed version of the argument: any learner
    must constrain its hypothesis space (no free lunch), so a "general-purpose" learner
    without stated biases is not a theory of how humans learn. [Marr:C]
    [Evidence:theoretical] [@rawski2023modern; @rawski2019free]
43. **Fox & Katzir 2024** reply to Ambridge & Blything's target article "Large language
    models are better than theoretical linguists at theoretical linguistics". That article
    reported that text-davinci-002 predicts human acceptability ratings for verb
    argument-structure alternations at r ≈ 0.9 and claimed that LLMs "themselves constitute
    theories of language acquisition and representation". Fox & Katzir give "methodological
    and empirical reasons to reject this suggestion out of hand". Ziv et al. summarise
    them as the failure to respect the distinctions between competence and performance and
    between correctness and likelihood. [Marr:C] [Evidence:theoretical]
    [@fox2024large; @ambridge2024large; @ziv2026biasless]
44. **Ziv, Lan, Chemla & Katzir 2026** (*Journal of Language Modelling*) define the most
    defensible role for LLMs: **proxies** for relatively linguistically neutral theories of
    learning. Such proxies could help answer (a) whether a target theory acquires a pattern
    from a corpus and (b) whether it makes attested patterns easier to learn than unattested
    ones. "At present this help is quite limited." [Marr:C/A] [Evidence:theoretical]
    [@ziv2026large]
45. **The data gap.** Children receive orders of magnitude less linguistic input than LLMs
    [@frank2023bridging]. The BabyLM challenge was created to pretrain on developmentally
    plausible corpora of around 100M words or less [@warstadt2023findings]. Bowers argues
    that even matched-data successes do not license conclusions about human priors,
    because training environments and learning resources are poorly matched
    [@bowers2026successes]. [Marr:A] [Evidence:review]
46. **The BBS treatment (2025–2026).** Futrell & Mahowald's target article argues that LMs
    "serve as model systems and working proofs of concept for gradient, usage-based
    approaches to language" while not replacing linguistic theory
    [@futrell2025linguistics] (challenge). Symbolic-side commentaries:
    - Bolhuis, Moro, Crain & Fong: LLMs are "useless for linguistics" [@bolhuis2026large].
    - Murphy, Morosi, Leivada & Nevins: LMs have "not in fact demonstrated 'mastery' of
      syntax" and "obscure" neuroscientific explanation [@murphy2026machine].
    - Lidz & Howitt: LMs fall short of formal theory in explaining both the character of
      human languages and the trajectory of acquisition [@lidz2026llms].
    - Heinz & Rawski: the target article misrepresents opponents as "polarized extremes"
      [@heinz2026neutral].
    - Bowers & Mitchell: impossible-language studies falsify LMs as models of human
      language [@bowers2026studies].

    Culbertson, Kirby & Smith, writing from language evolution, add that LMs lack
    explanatory adequacy because "language is more than incremental prediction"
    [@culbertson2026language]. Two conciliatory commentaries matter for KQ6. McCoy argues
    that LMs "can also instantiate theories based on formal structures" of the generative
    kind [@mccoy2026strange]. Millière argues that causal abstraction can test "whether LMs
    converge on algorithms posited by linguistic theory" [@milliere2026keeping]. Futrell &
    Mahowald's response names two alleged errors of their critics: the "String Statistics
    Strawman" and the "As Good As It Gets Assumption" [@futrell2026fight]. [Marr:C]
    [Evidence:theoretical]

**Inferences.**
- The strongest symbolic arguments are empirical and data-matched: failure to reach
  ATB/parasitic-gap and auxiliary-inversion generalisations from child-sized input
  [@lan2024large; @yedetore2023poor]. Unlike in-principle arguments, these are robust to
  the reply that some future model might succeed, because the APS concerns what a
  *particular* hypothesis space yields from *particular* input.
- The "LLMs as proxies" stance [@ziv2026large] is a refinement inside the symbolic camp,
  not a concession. It uses networks as instruments to estimate what a neutral learner can
  extract, which is exactly what the APS needs, while denying that the networks are
  theories.

**Gaps.**
- Ambridge's BBS commentary and the target-article reply to the TL commentaries were not
  read in full.
- I found no published response by Wilcox, Futrell & Levy to Lan, Chemla & Katzir (2024).

### KQ4. Behavioural tests of LLM linguistic competence from the symbolic side, and the replies

**Takeaway.** Symbolic-side behavioural studies report instability, a yes-bias,
chance-level comprehension of simple constructions, failures on nested long-range
dependencies, and failures to map syntax onto meaning (text-to-image). The main reply
(Hu et al. 2024) is methodological: probability-based minimal-pair evaluation shows high
accuracy. The counter-reply is that this uses different standards for models than for
humans. The disagreement is therefore partly about what counts as a fair test of
competence (KQ6).

47. **Dentella, Günther & Leivada 2023.** Three models (GPT-3 text-davinci-002 and -003,
    ChatGPT) gave grammaticality judgements on 8 phenomena: plural attraction, anaphora,
    centre embedding, comparatives, intrusive resumption, NPIs, adjective order and adverb
    order. There were 10 sentences per phenomenon, each repeated 10 times: 800 judgements
    per model, 2,400 in total. Accuracy was above chance but variable for grammatical items
    and *below* chance for ungrammatical items. Answers were unstable, all models showed a
    yes-response bias, and repetition did not help. [Marr:A] [Evidence:computational]
    [@dentella2023systematic]
48. **Hu, Mahowald, Lupyan, Ivanova & Levy 2024 (challenge).** Re-evaluating the same 80
    sentences "using well-established practices" (comparing string probabilities within
    minimal pairs rather than prompting for judgements), they found that the models "not
    only achieve high accuracy overall, but also capture fine-grained variation in human
    linguistic judgments". [Marr:A] [Evidence:computational] [@hu2024language]
49. **Response.** Leivada, Günther & Dentella reply that applying different evaluation
    standards to humans and LLMs "overestimates AI performance" [@leivada2024reply].
    Their *Biolinguistics* paper names three caveats: **unlicensed generalisations**
    (treating one task as diagnostic of an underlying capacity because it is diagnostic
    in humans), the **human-like paradox** (attributing human-like abilities without human
    comparisons) and **double standards** (methods inapplicable to humans or scored
    differently) [@leivada2024evaluating]. A preprint adds that model log-probabilities
    give ungrammatical strings no distinctive surprisal signature [@leivada2025large].
    [Marr:A] [Evidence:theoretical]
50. **Dentella et al. 2024.** Seven state-of-the-art LLMs and 400 human participants answered
    comprehension questions about short texts with high-frequency constructions
    (n = 26,680 data points). Averaged across models, LLM accuracy was "at chance"; taken
    individually, three models (Falcon, Llama2 and ChatGPT-4, the best at a mean of 0.83)
    were above chance and at least one (Bard) was below it. The models wavered between
    repetitions, made "distinctly non-human errors", and were outperformed by humans. The
    authors argue that this "may be due to" the lack of "a compositional operator for
    regulating grammatical and semantic information". [corrected by verifier] [Marr:A]
    [Evidence:behavioural] [Evidence:computational] [@dentella2024testing]
51. **Leivada, Murphy & Marcus 2023.** DALL·E 2 was tested on 10 phenomena: binding and
    coreference, passives, structural ambiguity, negation, compositionality and word order,
    quantification, double objects, coordination, ellipsis and comparatives. It "fails to
    accurately represent inferred meanings, performing at or near chance", in contrast to
    young children who master these. [Marr:A] [Evidence:computational]
    [@leivada2023dalle]
52. **Murphy et al. 2025.** OpenAI's o3-mini-high passed some tests that rely on linear,
    surface statistics. It failed to generalise basic phrase-structure rules, failed on
    comparatives with semantically illegal cardinality comparisons ("Escher sentences"),
    failed to rate and explain acceptability correctly, and could not distinguish
    instructions to produce semantic versus syntactic violations. It appeared "incapable
    of representing multiple parses". [Marr:A] [Evidence:computational]
    [@murphy2025fundamental]
53. **Nested recursion.** In agreement tasks with nested dependencies, LSTM language models
    performed *below chance* on the embedded long-range dependency, whereas humans were
    above chance [@lakretz2021mechanisms]. Transformer LMs were near-perfect on short-range
    embedded dependencies but fell sharply below chance on long-range ones. Adding only
    three words to the embedded dependency moved them from near-perfect to below chance
    [@lakretz2022transformers]. [Marr:A] [Evidence:computational] [Evidence:behavioural]
    (cross-reference 02, 07)
54. **Challenge side (for balance).** Earlier work showed LSTMs tracking number agreement
    across intervening material when trained with explicit grammatical supervision; errors
    rose when sequential and structural cues conflicted, and rose sharply under a plain
    language-modelling objective [@linzen2016assessing] [corrected by verifier]. Later
    work found agreement tracking in language models, including in nonsensical
    "colorless green" sentences [@gulordava2018colorless], and these results are the basis
    of claims of formal competence [@mahowald2024dissociating]. The symbolic reply is
    that the same networks learn agreement equally well in unnatural structures and lack a
    unified agreement representation [@mitchell2020priorless], and that their errors are
    competence errors, not performance errors [@katzir2023large]. [Marr:A]
    [Evidence:computational]

**Inferences.**
- The Dentella–Hu exchange shows that a model's "judgements" depend on the read-out
  (prompted metalinguistic answer versus string probability). Neither read-out by itself
  measures a grammar. Probability comparisons measure E-language likelihood, which
  Katzir and Leivada et al. argue is distinct from grammaticality [@katzir2023large;
  @leivada2025large]. Prompted judgements add instruction-following noise.
- The failures that matter most to the symbolic case are structural and compositional:
  nested long-range dependencies [@lakretz2022transformers], meaning-sensitive
  comprehension [@dentella2024testing] and syntax-to-image mappings [@leivada2023dalle].
  These bear directly on hierarchical compositionality and role–filler binding (charter
  §2).

**Gaps.**
- I found no published reply to Dentella et al. (2024, *Scientific Reports*).
- Most symbolic-side tests use closed commercial models whose training data and
  post-training are unknown. Repeatability across model versions is not established.

### KQ5. Form versus meaning (Bender & Koller 2020) and its sequels

**Takeaway.** Bender & Koller argue that a system trained only on form "has a priori no
way to learn meaning", where meaning is the relation between expressions and something
outside them. Merrill et al. (2021) gave a formal result in the same direction. Critics
argue that conceptual-role or co-occurrence structure (Piantadosi & Hill; Søgaard), or
teleosemantic grounding (Coelho Mollo & Millière), can supply meaning or reference.
[corrected by verifier] The question bears on the semantic side of I-language and on
role–filler binding, not only on syntax.

55. Bender & Koller define meaning as the relation between linguistic form and something
    external to it (communicative intents, the world). They argue that a system trained
    only on form "has a priori no way to learn meaning", illustrated by the "octopus"
    thought experiment: an eavesdropper on a text-only channel who cannot handle a novel
    situation requiring grounded meaning. [Marr:C] [Evidence:theoretical]
    [@bender2020climbing]
56. **Formal support.** Merrill et al. studied whether "assertions" (textual contexts that
    give indirect clues to semantics) let an ungrounded system emulate meaning-preserving
    representations. For languages "where the same expression can take different values
    in different contexts", emulation "can become uncomputable". Assertions "do not provide
    sufficient signal to fully emulate semantic representations". [Marr:C]
    [Evidence:formal] [@merrill2021provable]
57. **Challenges.** Piantadosi & Hill argue (preprint) that LLMs likely capture aspects of
    meaning through conceptual role, the relations among internal states, without
    reference [@piantadosi2022meaning]. Søgaard argues that reference is "probably
    learnable from raw text alone", because higher-order co-occurrence statistics are
    stable across languages and modalities [@sogaard2023grounding]. Coelho Mollo & Millière
    pose the "vector grounding problem" (can LLMs' internal states be about extra-linguistic
    reality?) and argue that they can: LLMs can achieve referential grounding by meeting
    teleosemantic conditions (causal-informational relations to the world plus a selection
    history that gives those states the function of carrying that information), even
    without multimodality or embodiment [@coelhomollo2026vector] [corrected by verifier].
    [Marr:C] [Evidence:theoretical]
58. **Symbolic-camp position.** Behavioural evidence of "insensitivity to underlying meaning"
    [@dentella2024testing] and of failures to compose syntax into meaning
    [@leivada2023dalle; @murphy2025fundamental] is the empirical counterpart of the
    form/meaning argument. Bolhuis et al. state the generative version: meaning is fixed by
    mind-internal hierarchical structure, not by externalised strings [@bolhuis2026large].
    [Marr:C/A] [Evidence:theoretical]

**Inferences.**
- Bender & Koller's argument is about the *semantic relation* (a Marr:C notion). The
  generative argument is about the *structure-building procedure* that maps forms to
  interpretations. The two are complementary. An LLM could in principle fail either
  independently: it could match string distributions without hierarchical structure, or
  build structure without reference.
- Conceptual-role replies [@piantadosi2022meaning] do not touch the generative argument,
  which concerns compositional structure, not reference. A conceptual-role semantics still
  needs role–filler binding and systematic composition, which is where the behavioural
  failures concentrate.

**Gaps.**
- I did not find a direct reply by Bender & Koller to Søgaard (2023), or to Coelho Mollo &
  Millière.

### KQ6. What would an LLM have to show to count as a model of I-language (competence) rather than of E-language strings?

**Takeaway.** An I-language is a mind-internal generative procedure: a computational-level
object, with an algorithmic realisation, that pairs hierarchical structures with sound and
meaning [@chomsky1986knowledge; @everaert2015structures]. An LLM is trained on a sample of
E-language strings. The literature yields a set of necessary conditions. None is
sufficient on its own, and no current LLM meets all of them. The criteria below are
assembled from the cited sources; the ordering and synthesis are inferences of this note.

59. **C1. Matched-data generalisation.** After training on input comparable in quantity and
    kind to a child's, the model must reach the generalisations children reach (structure
    dependence, ATB, parasitic gaps, islands) and avoid those children never make
    [@katzir2023large; @lan2024large; @yedetore2023poor; @kodner2023linguistics;
    @frank2023bridging]. [Marr:A] [Evidence:theoretical]
60. **C2. A possible/impossible asymmetry with the right shape.** [corrected by verifier:
    "categorical" removed from the heading; see the addendum, Round 2, S19] The model must
    show, across many languages [@ziv2026biasless; @yang2025anything], a learnability
    asymmetry between matched constituency-based and count-based dependencies
    [@hunter2025kallini]. The asymmetry must not reduce to randomness, complexity or
    locality [@bowers2026studies; @janarthan2026transformers], and must not shrink with
    scale [@jia2026scaling]. Human evidence suggests the relevant signature is a difference
    in neural recruitment (Broca's area engaged selectively by possible rules), not merely
    slower learning [@musso2003broca; @tettamanti2002neural]. [corrected by verifier]
    Hunter requires an asymmetry, not a categorical gap. Asking that the asymmetry also be
    categorical, or show beyond learning curves, is this note's inference from the human
    evidence, not Hunter's condition. [corrected by verifier]
    [Marr:C/A] [Evidence:theoretical]
61. **C3. A competence–performance separation.** The model's errors on hard constructions
    (centre embedding, nested agreement) must behave like performance errors: recoverable
    with more resources and dissociable from its stored knowledge [@katzir2023large;
    @fox2024large; @lakretz2021mechanisms]. [Marr:C/A] [Evidence:theoretical]
62. **C4. Grammaticality independent of likelihood.** The model must represent
    well-formedness separately from string probability, as humans do with "colorless green
    ideas" [@chomsky1957syntactic; @katzir2023large; @leivada2025large]. [Marr:C]
    [Evidence:theoretical]
63. **C5. Discrete, hierarchical, mechanistically verified representations.** Behaviour is
    not enough. The internal causal structure must be shown to implement the posited
    grammar's categories and structure-dependent operations: unified agreement features
    rather than overlapping heuristics [@mitchell2020priorless], with an abstraction map
    from network states to derivations of the kind causal abstraction can test
    [@milliere2026keeping; @mccoy2026strange]. Without such a map, at most the model
    *implements* an I-language that must be stated independently, which is Kodner et al.'s
    point that a separate theory is required [@kodner2023linguistics]. [Marr:A/I; the link
    is an abstraction map from implementation to algorithm] [Evidence:theoretical]
    (cross-reference 12)
64. **C6. Compositional form–meaning mapping.** The model must interpret novel combinations
    systematically and stably across repetitions and read-outs
    [@dentella2023systematic; @dentella2024testing; @leivada2023dalle; @bender2020climbing].
    [Marr:C/A] [Evidence:theoretical]
65. **C7. Explanatory adequacy.** The model must explain why languages have the properties
    they have, including typological universals and the developmental trajectory of
    acquisition, in interpretable terms [@kodner2023linguistics; @rawski2023modern;
    @lidz2026llms; @culbertson2026language; @dupre2021deep]. A model with around 10¹¹
    parameters that predicts judgements but states no principle does not meet this
    condition [@katzir2023large]. [Marr:C] [Evidence:theoretical]
66. **C8. Neurobiological linking (optional but strong).** Claims that LLM activations
    "predict" language-network responses are not evidence of shared computation unless
    confounds are removed. Re-analysis of an influential dataset found that a trivial
    temporal-autocorrelation feature outperformed LLMs under shuffled splits. With
    contiguous splits, LLM brain scores were largely explained by sentence length, position
    and static word embeddings [@feghhi2024large] (preprint), against the target claim
    [@schrimpf2021neural]. An I-language model should instead predict the *selective*
    neural signatures of structure (e.g., Broca's response to possible rules only).
    [Marr:I] [Evidence:computational]
67. **Pro-LM position on these criteria (honesty).** Millière (2026 handbook chapter;
    preprint 2024) argues that dismissing LMs via the competence/performance distinction
    "may be premature", and
    that controlled learning conditions plus causal interventions could constrain
    hypotheses about acquisition and competence [@milliere2024language]. Earlier
    exchanges set out the same tension [@pater2019generative; @linzen2019linguistics;
    @rawski2019free; @baroni2022proper]. [Marr:C] [Evidence:theoretical]

**Inferences.**
- C1–C4 are behavioural and can be tested now. C5 is mechanistic and is where the
  I-language/E-language distinction becomes operational. An LLM's string behaviour can
  match an I-language's weak generative capacity without sharing its strong generative
  capacity (the structures assigned). Only an internal analysis can show strong
  equivalence.
- If an LLM met C1–C6, a principled response open to the symbolic camp would be that the
  model's inductive biases and representations *are* a (perhaps novel) theory of the
  language faculty. It would then have to be stated and evaluated as such. That would
  vindicate, not refute, the claim that competence is a structured, biased, mind-internal
  system. This response is this note's inference: no passage in Katzir (2023) or McCoy
  (2026) states it, and Katzir treats matched-data success as only a weak necessary
  condition (see the addendum, R51). [corrected by verifier]

**Gaps.**
- No paper states these criteria as a single checklist. The list is this note's
  synthesis and should be presented as such.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------|------|--------|
| fedorenko2011functional | fMRI, individual-subject functional localisation | Healthy adults | Language localiser vs arithmetic, WM, cognitive control, music | Little or no language-region response to non-linguistic tasks | A language-selective system separate from domain-general computation | I | replicated (reviewed in fedorenko2024languageb; challenged by drijvers2025language) |
| fedorenko2013broad | fMRI, single-subject overlap | Healthy adults | Several demanding tasks (arithmetic, WM, inhibition) | Same MD voxels engaged across tasks | Domain-general workspace distinct from the language network | I | replicated |
| ivanova2020comprehension | fMRI, code comprehension | Programmers (Python); ScratchJr users | Code vs content-matched sentence problems | MD strong bilateral; language network weak or none | Formal-language symbol manipulation runs outside the language network | I | replicated (convergent: liu2020computer) |
| varley2005agrammatic | Neuropsychological case series | 3 men with large left perisylvian lesions | Calculation, incl. bracket equations | Intact recursive, structure-dependent calculation despite agrammatism | Recursion in mathematics is not parasitic on grammar | A/I | replicated (convergent: varley2000evidence, kean2026evidence) |
| kean2026evidence | fMRI plus aphasia behaviour | Healthy adults; people with severe aphasia | Inductive and deductive logic tasks | No language-network engagement; intact logic in aphasia | Reasoning representations are not natural-language representations | I (to A) | single study (convergent with monti2009boundaries) |
| tettamanti2002neural | fMRI, rule learning | 14 healthy adults (Italian) | Grammatical vs unattested (rigid) rules | Left network incl. Broca's area for grammatical rules; proficiency effect only there | The brain distinguishes structure-dependent from rigid rules | I | replicated (musso2003broca; same research circle) |
| musso2003broca | fMRI, rule learning | German native speakers | "Real" Italian/Japanese rules vs UG-violating "unreal" rules, same lexicon | Activation rises over time in Broca's area only for real rules | Neural signature of the possible/impossible boundary | I | replicated (conceptual; tettamanti2002neural) |
| tettamanti2009syntax | fMRI, visuo-spatial "syntax" | 16 Italian adults | Rigid vs non-rigid sequence rules, non-linguistic | BA44 for non-rigid rules in the visuo-spatial domain as well | The non-rigid (hierarchical/relative) computation may be domain-general | I | single study |
| mitchell2020priorless | RNN agreement learning | LSTM language models | Natural vs unnatural (e.g., partially reversed) structures | Agreement learned equally; no unified number concept | Learners without priors lack the human boundary | A | replicated (partial-reversal success in kallini2024mission, ziv2026biasless) |
| kallini2024mission | LM ease-of-learning | GPT-2 small, BabyLM-based corpora | Shuffle, Reverse and Hop perturbations of English | Impossible languages learned less efficiently; count-based Hop learned more slowly | Claimed: LM biases partly align with possible languages | A | contested (hunter2025kallini; failed generalisation in ziv2026biasless; partial support in yang2025anything) |
| ziv2026biasless | Cross-linguistic LM ease-of-learning | GPT-2, 9 languages | 6 impossible perturbations per language | 28/54 in expected direction (p = 0.892); no separation | No sensitivity to impossibility | A | single study (failed replication of kallini2024mission's generalisation) |
| yang2025anything | Cross-linguistic LM ease-of-learning | GPT-2 small, 12 languages | Impossible perturbations; Universal 20 NP orders | Partial separation; perplexity fails for NP orders | Biases weaker than human | A | contested |
| janarthan2026transformers | LM grammaticality vs generation | GPT-2-style models | Impossible English variants; BLiMP; generation | Gradual BLiMP decline tracking locality; generation failures | Preferences track locality, not structure dependence | A | single study |
| yedetore2023poor | Hierarchical generalisation | LSTMs, Transformers trained on CHILDES | English yes/no question formation | Linear-rule generalisation preferred | Child-sized data plus generic biases do not yield structure dependence | C/A | replicated (convergent with mccoy2020syntax) |
| lakretz2022transformers | Nested-agreement tests | Transformer LMs (humans in lakretz2021mechanisms) | Short- vs long-range embedded dependencies | Below-chance long-range embedded agreement | No robust recursive structure-building | A | replicated (RNNs: lakretz2021mechanisms) |
| lan2024large | Poverty-of-stimulus test | Several LMs on child-sized corpora | Parasitic gaps, ATB movement | Failure; improvement with enriched data | Supports the APS for wh-movement | A | single study (contests wilcox2024using) |
| dentella2023systematic | Prompted grammaticality judgements | GPT-3 (two versions), ChatGPT | 8 phenomena × 10 sentences × 10 repetitions | Below-chance on ungrammatical items; yes-bias; instability | No stable grammatical knowledge in the prompted read-out | A | contested (hu2024language) |
| dentella2024testing | Comprehension questions | 7 LLMs; 400 humans | Short texts, high-frequency constructions | LLMs at chance as a group (3 of 7 above chance individually); non-human errors [corrected by verifier] | No compositional form–meaning mapping | A | single study |
| leivada2023dalle | Text-to-image syntax | DALL·E 2 | 10 syntactic and semantic phenomena | At or near chance | Syntax not mapped to inferred meaning | A | single study |

## Challenges and responses

1. **Kallini et al. (2024): GPT-2 struggles with impossible languages.**
   Challenge: [@kallini2024mission]; partial support [@yang2025anything; @xu2026language].
   Responses: the decisive Hop comparison confounds count-based rules with non-adjacency
   [@hunter2025kallini]. The effect does not generalise across nine languages
   [@ziv2026biasless]. The hard impossible languages are random or more complex, while
   many others are learned as easily as English [@bowers2026studies]. String
   probabilities do not track grammaticality [@leivada2025large]. Grammatical sensitivity
   in models trained on impossible languages degrades only gradually, tracking the
   language's information locality, and the authors locate impossibility in generation
   and transmission failure rather than unlearnability [@janarthan2026transformers].
   Larger pretrained models fine-tuned on these languages narrow the gap, nearly closing
   it for reverse and hop languages but not for shuffles [@jia2026scaling] (preprint).
   [corrected by verifier] Concession owed: the unqualified "equal facility" claim
   [@chomsky2023noam] is not true of every impossible language. The symbolic claim must
   be stated as Hunter's matched asymmetry.
2. **Hu et al. (2024): LLMs align with human judgements on the Dentella items.**
   Challenge: [@hu2024language]. Response: double standards in evaluation
   [@leivada2024reply; @leivada2024evaluating], and probability is not grammaticality
   [@leivada2025large; @katzir2023large]. Status: unresolved and methodological.
3. **Wilcox, Futrell & Levy (2024): LMs learn filler–gap dependencies and islands, against
   the APS for this particular structure.** [corrected by verifier] Challenge: [@wilcox2024using]. Response: parasitic gaps and ATB are not
   learned from child-sized data, and enrichment helps, which supports the APS
   [@lan2024large].
4. **Mahowald et al. (2024) and Futrell & Mahowald (2025): LLMs have formal competence and
   are proofs of concept for usage-based theory.** Challenge:
   [@mahowald2024dissociating; @futrell2025linguistics; @futrell2026fight]. Responses:
   [@bolhuis2026large; @murphy2026machine; @lidz2026llms; @heinz2026neutral;
   @bowers2026studies; @katzir2023large; @kodner2023linguistics]. Futrell & Mahowald's
   rejoinder calls the "LLMs are just string statistics" objection a strawman
   [@futrell2026fight]. The symbolic camp's empirical reply (KQ3, KQ4) does not depend on
   that objection: it rests on data-matched generalisation failures.
5. **Ambridge & Blything (2024): LLMs are better theories than verbal linguistic theories.**
   Challenge: [@ambridge2024large]. Response: [@fox2024large].
6. **Brain-score claims that transformer models capture "nearly 100%" of explainable
   neural variance.** Target: [@schrimpf2021neural]. Refutation: re-analysing the same
   three datasets, Feghhi et al. find that under shuffled train–test splits a
   temporal-autocorrelation feature outperforms GPT2-XL; with contiguous splits, its brain
   score on the Pereira fMRI dataset is largely explained by sentence length, sentence
   position and static word embeddings, word position explains most of it on the
   Fedorenko ECoG dataset, and it predicts the Blank fMRI dataset at chance
   [@feghhi2024large] (preprint). [corrected by verifier]
7. **Meaning from form.** Challenge: [@piantadosi2022meaning; @sogaard2023grounding;
   @coelhomollo2026vector]. Response: [@bender2020climbing; @merrill2021provable], plus
   the behavioural failures of composition [@dentella2024testing; @leivada2023dalle].
8. **The language network is not a natural kind.** Drijvers, Small & Skipper argue that
   "language is widely distributed throughout the brain" [@drijvers2025language].
   Fedorenko, Ivanova & Regev reply in defence of a core, selective network
   [@fedorenko2025reply]. This bears on how cleanly formal competence can be localised.
9. **Methodological caveats on the human impossible-language studies.** They are few,
   small-sample adult learning studies from one research circle
   [@tettamanti2002neural; @musso2003broca]. The non-rigid-rule effect in BA44 also
   appears for non-linguistic visuo-spatial sequences [@tettamanti2009syntax]. That is
   compatible with a structure-sensitive computation but weakens the claim that the
   boundary is language-specific. No published response from the Moro group to this
   specific point was found.
10. **Mahowald et al. (2024): LLMs "have already overturned" impossibility claims about
    acquisition.** [added in verification pass p91, round 2; see the addendum, S20]
    Challenge: "LLMs have already overturned claims about the fundamental impossibility of
    acquiring certain linguistic knowledge—including hierarchical structure and abstract
    categories—from the statistics of linguistic input alone". The sentence opens the
    second paragraph of the subsection "Using LLMs as models of formal linguistic
    competence in humans", in the section "LLMs have largely mastered formal linguistic
    competence in English", of the PMC author manuscript (PMC11416727). It cites
    Piantadosi's LingBuzz paper (007180), later published as [@piantadosi2024modern]. The
    authors continue that if language modelling improves, "including learning from more
    realistic kinds and amounts of data", this "would allow testing more general versions
    of this 'poverty of the stimulus' argument" [@mahowald2024dissociating]. [Marr:C/A;
    the link is that what a learner without built-in structure attains from given input is
    evidence about which biases acquisition needs] [Evidence:theoretical]
    Response: the poverty-of-stimulus argument concerns the input children actually
    receive, in which the decisive evidence is present but insufficient
    [@legate2002empirical]. On that reading (the chapters' and this note's, not a quoted
    claim), success from corpora far larger than a child's does not bear on it, and the
    relevant test is generalisation from comparable data [@katzir2023large]. On
    child-sized input, LSTMs and Transformers generalised English yes/no questions "in a
    way more consistent with an incorrect linear rule" [@yedetore2023poor]. Tested on
    parasitic gaps and ATB extraction, networks "do not succeed in acquiring or even
    adequately approximating wh-movement" [@lan2024large]. Mahowald et al.'s own Box 3
    grants that "some evidence suggests that a model's training dataset would need to
    be unrealistically large to handle some constructions in a human-like way", "without
    stronger priors", citing Yedetore et al. (2023) among others, before stating "reason
    for optimism" from small-corpus (BabyLM) results [@mahowald2024dissociating]. [Marr:A]
    [Evidence:computational] Limits of the reply: the matched-data results are mixed. LMs
    acquired filler–gap dependencies and island constraints, against the APS "for this
    particular structure" [@wilcox2024using]. Pretraining encoder–decoder Transformers on
    child-directed speech "induces a hierarchical bias using an order-of-magnitude less
    data" than web text or Wikipedia [@mueller2023plant]. Status: contested. The reply
    holds for the constructions and learners tested at child scale, not beyond them.

## Internal debates

1. **Is the impossible-language boundary specifically linguistic?** Musso et al. (2003)
   and Moro (2016) treat it as a property of the language faculty (UG). Tettamanti et al.
   (2009) find the same BA44 signature for non-linguistic non-rigid sequences ("grammar
   without words"). Ziv et al. (2026) restrict "impossible" to violations of *specifically
   linguistic* biases, excluding typological tendencies with domain-general or functional
   sources [@musso2003broca; @moro2016impossible; @tettamanti2009syntax;
   @ziv2026biasless]. (cross-reference 02, 13)
2. **Language and thought.** The dissociation evidence (KQ1) supports a language of thought
   distinct from natural language [@fodor1975language; @kean2026evidence]. Fedorenko,
   Piantadosi & Gibson go further: language is "primarily a tool for communication rather
   than thought" [@fedorenko2024language]. Chomskyan biolinguists hold instead that
   language is an instrument of thought that "recursively generates hierarchical thought
   structures" [@bolhuis2026large]. Watumull's rejoinder holds that language is not "for"
   communication and "creates thoughts" [@watumull2024language]. The symbolic camp is
   divided here. Fodorian LoT theorists can accept the dissociation outright; Merge-based
   accounts must reconcile it with intact reasoning in global aphasia (cross-reference 06,
   13).
3. **Useless, proxy or instrument?** Bolhuis et al. hold that LLMs are "useless for
   linguistics" [@bolhuis2026large]. Katzir's group uses LLMs as proxies for neutral
   learners, potentially helpful but at present of "quite limited" help [corrected by
   verifier], and as instruments for strengthening the APS [@ziv2026large; @lan2024large]. McCoy and Millière hold that LMs can instantiate and
   test generative theories [@mccoy2026strange; @milliere2026keeping].
4. **Probabilities and learning in grammar.** Katzir keeps probabilities out of the grammar
   but allows non-probabilistic grammars to be learned by compression or MDL
   [@katzir2023large; @lan2022minimum]. Leivada et al. treat string probabilities as
   unreliable proxies for grammatical knowledge [@leivada2025large]. Both reject
   likelihood as competence, but differ on whether information-theoretic learning
   criteria belong in a theory of acquisition.
5. **Whether "formal competence" is the right construct.** Mahowald et al.'s formal
   competence includes statistical regularities; I-language does not
   [@mahowald2024dissociating; @chomsky1986knowledge]. Symbolic critics who accept the
   formal/functional split (for thought) reject the identification of formal competence
   with string-level performance (for syntax) [@murphy2026machine; @katzir2023large].

## Open questions

- Does any LM architecture show a learnability asymmetry between a constituency-offset and
  a count-offset marker placement, matched on the logic Hunter (2025) lays out (both
  dependencies non-adjacent, other factors controlled), across at least eight
  typologically diverse languages, with complexity and locality controlled? Whether the
  asymmetry must also be categorical, or show beyond learning curves, is this note's
  further question, not Hunter's condition. [corrected by verifier; see the addendum,
  Round 2, S19]
- With modern individual-subject localisers and n > 40, does the Musso/Tettamanti Broca
  signature for possible versus impossible rules replicate, and is it confined to the
  language network or shared with MD regions?
- Trained on about 10⁷–10⁸ words of child-directed speech, does any network without an
  explicit hierarchical bias acquire ATB and parasitic-gap constraints? Does
  enrichment-dependence match the frequency of these constructions in children's input?
- If an LM's errors on centre-embedded or nested-agreement sentences are given extra
  computation (more layers, recurrence or test-time resources), do they recover as human
  performance errors do, separating competence from performance?
- Can causal abstraction find, in a trained LM, a single variable for grammatical number
  that mediates agreement across natural *and* unnatural structures, or does the overlap
  reported by Mitchell & Bowers (2020) persist?
- Under matched read-outs and repetition protocols applied identically to humans and
  models, do the Dentella et al. (2023) yes-bias and instability survive?
- Does an LM's internal state predict language-network responses beyond sentence length,
  position and static embeddings when tested on contiguous splits, and does it predict the
  *selective* response to structure (e.g., possible > impossible rules)?

## Addendum: honesty and verification pass (2026-12-07)

Pass p90 (LLM-assisted), covering residual items R19, R32 and R51 of
`workflows/residuals_triage_2026-12-07.json`. New works are recorded in
`bibliography/verification/10_formal_functional_impossible_p90.json`. Checks of existing
works are appended to their records in `_p2` (Katzir 2023; Kallini et al. 2024; Kallini &
Potts 2026; Futrell & Mahowald 2026) and `_p3` (McCoy 2026). These entries supersede the
KQ2 *Gaps* remark on Milway and the KQ6 attribution of the "would then be a theory"
response; both are also corrected in place.

**R19 (source). Milway's conceptual critique of Kallini et al. (2024).**

- B1. *Record.* The work is Daniel (Dan) Milway, "On modern language models, impossible
  languages, and anti-science", LingBuzz 008314. LingBuzz lists one version, dated August
  2024; the PDF is headed 2 August 2024. It is a **non-peer-reviewed manuscript**. Ziv,
  Lan & Chemla cite it as "Milway, 2025" and group it with Hunter (2025) as work
  contesting the Kallini et al. approach "conceptually", alongside Leivada et al. (2025)
  "empirically" [@ziv2026biasless]. The LingBuzz date is 2024, so this note's earlier
  "2025" is corrected [corrected by verifier]. LingBuzz gives it as a chapter for a volume
  edited by J.-L. Mendívil-Giró. That volume has appeared (*Artificial Knowledge of
  Language*, Vernon Press, 2026), with Milway's chapter 4 under the same title. The
  published chapter was not read and is not what is cited here. [@milway2024modern]
- B2. *Challenge to Kallini et al., from the symbolic side.* Milway argues that the
  generative notion of an impossible language marks a difference of *kind*: such a
  language "could not be acquired as actual languages are acquired". He reads the human
  studies as showing that possible and impossible languages "are learned by different
  parts of the brain"; he cites Smith & Tsimpli's monograph on the savant rather than the
  1993 Epun paper [@smith1995mind; @musso2003broca; @tettamanti2002neural]. The
  test he derives is that a model that "can learn both possible and impossible languages
  in the same way" cannot be "an accurate model of the human language faculty". Kallini
  et al.'s impossibility continuum, he argues, "takes (im)possibility to be a difference
  in degree rather than kind", so its results "are inconclusive". He adds that two of
  their appendix results "support the impossible languages critique". Constituency probes
  did not separate the *Reverse and *Hop models, wherever their languages lay on the
  continuum. Each deterministic-shuffle model also recognised its own shuffle better than
  the others, so GPT-2 "was able to learn" languages that generativists and
  non-generativists "might agree" are impossible. He grants that "to the extent that
  impossible languages are learnable, they are learnable, not by UG, but by some other
  component". He traces the degree reading to an empiricist conception of learning.
  [Marr:C/A; the link is that a computational-level boundary on the class of acquirable
  grammars is tested through algorithmic-level learning measures] [Evidence:theoretical]
  [@milway2024modern; @kallini2024mission]
- B3. *Fidelity of Milway's appendix readings, checked against Kallini et al.'s appendices
  D and E.* Both readings rest on reported results, but each leaves out a qualification.
  On constituency probes, Kallini et al. report no clear trend with positional encodings.
  Without positional encodings, however, PartialReverse had significantly lower probe
  accuracy up to 2K training steps. The authors suggest that the *Hop perturbations "were
  too weak to fundamentally affect the models' representations of latent linguistic
  structure". On the deterministic shuffles, Kallini et al. state themselves that GPT-2
  "is better at learning shuffling patterns when they are deterministic, invertible
  functions". Milway's point is a reinterpretation of that reported result, not a new
  finding. [Marr:A] [Evidence:computational] [@kallini2024mission]
- B4. *Response from the Kallini group, not addressed to Milway by name.* No reply citing
  Milway was found. Kallini & Potts cite Hunter's constituency critique as an open question
  but do not cite Milway [@kallini2026language]. On degree versus kind they grant that
  "LMs do not inherently define a binary notion of 'learning a language'". They list
  three options: posit such a distinction for them, change them in fundamental ways, or
  "change our conception of what it means to learn a language, to allow for more gradient
  notions of learning". They state: "Our own view is that human language learning is
  itself gradient and fluid, so we would likely opt for (3)" [@kallini2026language].
  Futrell & Mahowald, co-authors of Kallini et al., hold that "learning only possible
  languages is not a prerequisite for a model and its inductive biases to be
  informative". They add: "It is not even clear that humans have this property; subjects
  in Musso et al. (2003) learn the impossible variant of Italian to a similar level of
  accuracy and at a similar rate as the real language". On their view LMs argue "against
  the view that the biases required for language learning must be narrowly linguistic and
  categorically hard" [@futrell2026fight]. McCoy, writing as a conciliator, reports that
  when a generative theory was distilled into a network, "the notion of impossibility in
  the generative theory became improbability inside its neural instantiation". He reads
  this as two Marr levels: discrete at the computational level, gradient at the
  algorithmic level [@mccoy2026strange]. [Marr:C/A; the link is McCoy's mapping of the
  generative theory to the computational level and the network to the algorithmic level]
  [Evidence:theoretical]
  - *Check on the Musso point.* Note 02's full-text check of Musso et al. (R67) found
    equally high final accuracy for real and unreal rules, but faster reaction times for
    the real-rule tasks (P < 0.03). The dissociation reported is neural (Broca's-area
    increase for real rules only), not one of learnability [@musso2003broca]. "A similar
    level of accuracy" is therefore correct; "at a similar rate" was not checked and does
    not hold for reaction times. [Marr:I] [Evidence:neuroimaging]
  - *Internal debate.* Hunter, on the symbolic side, does not require a categorical
    learnability gap. In the arXiv version he writes that "given a simple enough
    artificial grammar-learning experiment, a human may well show some success at
    learning and applying a count-based rule, perhaps by recruiting other mental
    faculties". For him, "the critical issue is an asymmetry between count-based and
    constituency-based rules" [@hunter2025kallini]. Milway's kind criterion (a component
    other than the language faculty does the learning) and Hunter's matched asymmetry are
    therefore two different tests, and neither requires that count-based rules be
    unlearnable [@milway2024modern; @hunter2025kallini]. On this note's reading (an
    inference, not the authors' claim), the human "difference in kind" is attested as a
    difference in neural recruitment and processing rather than in attainable accuracy.
    A model test of "kind" therefore needs a linking hypothesis beyond learning curves,
    which is what criterion C2 (finding 60) asks for. [Marr:C/A] [Evidence:theoretical]

**R32 (check). Has a human artificial-language study used a matched constituency-offset
versus count-offset design?**

- B5. *Outcome: no such human study was located.* Searches: OpenAlex and Consensus
  queries on structure-dependent versus linear or counting rules in artificial language
  learning, on agreement and marker placement, and on impossible-language learning; a web
  search for human tests of Kallini-style Hop languages; and the human studies cited by
  Hunter (2025), Mitchell & Bowers (2020) and Kallini & Potts (2026). The human studies
  usually cited for the possible/impossible boundary use count-based rules: a negation
  word after the third word, a past-tense suffix on the second word from the right, and
  an emphatic suffix on the third word. In the published descriptions consulted (note 02,
  R22 and R67), none sets a count-defined placement against the same marker at a matched,
  non-adjacent, constituency-defined offset. That is the contrast Hunter proposes for
  language models [@musso2003broca; @smith1993learning; @tettamanti2002neural;
  @hunter2025kallini]. Kallini & Potts add that artificial-language experiments "happen
  in highly limited settings and cannot avoid influences from participants' own
  languages" [@kallini2026language]. The open question in Chapter 02 should therefore
  read "no such human study was located". [Marr:A] [Evidence:behavioural]
- B6. *Nearest human designs, none matched in Hunter's sense.*
  - Nowak & Baggio (2017) used finite-state artificial grammars in which function words
    occupied fixed string positions, always followed a content word ("flexible"), or were
    free. Adults (N = 84) recognised the fixed and flexible grammars better. Kindergarten
    children (N = 100) recognised the flexible and free grammars better, "consistent with
    the attested distribution of function and content words in natural languages". The
    design contrasts a position-defined rule with an adjacency-defined one, not with a
    constituency-defined offset. [Marr:A] [Evidence:developmental]
    [@nowak2017developmental]
  - Srinivas et al. (2025) is a proceedings paper whose peer review was not established.
    In it, 120 adults learned either a hierarchical grammar, with contiguous, embedded
    constituents, or a "linear" grammar whose "constituents" were alternating,
    non-consecutive positions. Both grammars had deletion and movement, and transitional
    probabilities were controlled. Learning took place in a language task or in a
    shape-sequence task. Both patterns were learned above chance. The hierarchical
    advantage was significant for shapes (81.0% vs 66.0%) but not for language (69.6% vs
    63.5%, p = 0.21). The authors call this "puzzling" and attribute the language-task
    null mainly to task set-up. [Marr:A] [Evidence:behavioural] [@srinivas2025pattern]
    - *Challenge.* In this single study, a linguistically unattested pattern was learned
      above chance in a language task, with no reliable hierarchical advantage. This
      counts against the claim that learners exclude non-hierarchical hypotheses from
      the outset.
    - *Later evidence from the same group (preprint, abstract only).* Across three
      experiments, one linguistic and two non-linguistic, hierarchical structures "were
      learned more successfully than the alternative, non-hierarchical structures to a
      comparable degree across all three tasks". The authors conclude that the bias is
      "domain-general" [@harrigan2026preferential]. This supports a hierarchical learning
      bias but cuts against its language-specificity, in line with the domain-general
      BA44 result [@tettamanti2009syntax] (Internal debates 1).
    - *Symbolic-camp response.* The standing reply to above-chance learning of unattested
      patterns is that adults can learn them with faculties outside the language system.
      Hunter grants this for count-based rules in simple artificial-grammar experiments
      [@hunter2025kallini], and Smith et al. attribute their controls' success on
      structure-dependent impossible rules to central problem solving
      [@smith1993learning]. On that reply, the decisive human evidence is the neural and
      processing signature, not accuracy (B4). [Marr:A] [Evidence:behavioural]

**R51 (check). Did Katzir or McCoy state that a model meeting the criteria "would then be
a theory"?**

- B7. *Outcome: no. The response is this note's inference and is now marked as such in
  the KQ6 inferences* [corrected by verifier]. Katzir's full text contains no such
  passage. Two related passages point elsewhere. First, matched-data adequacy "is just a
  necessary condition of adequacy, and it is a weak one: a model could be very different
  from us and still make the same distinctions that we make after similar training".
  Second, footnote 5 says that building linguistic biases into LLMs "would amount to
  reversing Piantadosi's idea: Rather than using LLMs as a linguistic theory one would be
  using linguistic theory to design LLMs" [@katzir2023large]. The first passage cuts
  against treating success on criterion C1 as sufficient. The second places the theory in
  the linguistics that designs the model, not in the trained model. McCoy's full text has
  no such statement either. He argues that LMs "can also instantiate theories based on
  formal structures" when a generative theory is distilled into them by meta-learning. He
  leaves open "whether existing LMs indeed have formal structural influences, and whether
  the relevant structures align with existing generative theories"
  [@mccoy2026strange]. He writes as a conciliator, not for the symbolic camp. [Marr:C]
  [Evidence:theoretical]

### Round 2

Pass p91 (LLM-assisted), round 2 of the honesty and verification pass, covering items S19
and S20 of `workflows/residuals2_triage_2026-12-07.json`. No new works were added to the
bibliography, so no `_p91` record file was needed. The checks are appended to the existing
records of Hunter (2025) in `_p2` and Mahowald et al. (2024) in `_p3`. Legate & Yang
(2002) and Mueller & Linzen (2023), already verified for notes 02 and 20, are newly cited
here and added to the Sources list.

**S19 (consistency). What a fair learnability test requires (Hunter 2025).**

- B8. *Outcome: Hunter's test is a matched asymmetry, not a categorical gap.* The version
  of record (*Computational Linguistics* 51(2), read in full) and the arXiv preprint carry
  the same sentence: "Rather than any raw measure of successful learning of any single
  kind of rule, the critical issue is an asymmetry between count-based and
  constituency-based rules" (p. 644). Two concessions on the same page precede it. First,
  "given a simple enough artificial grammar-learning experiment, a human may show some
  success at learning and applying a count-based rule, perhaps by recruiting other mental
  faculties to the task". Second, a proponent of a human-like ill-suitedness to
  count-based rules in LLMs "is not committed to the prediction that an LLM will always
  show zero evidence of having extracted any count-based rule from training data". (The preprint reads "may well
  show" and "precisely zero evidence".) The contrast must be between count-based and
  constituency-based *non-adjacent* dependencies, and "Testing for such an asymmetry
  obviously requires controlling for other factors" (p. 644). Section 3 (pp. 647–649)
  sketches two candidate designs (Tables 2 and 3). It also names unresolved issues: which
  constituent is the verb's sister; whether a composition of constituency-based relations
  is itself constituency-based; and the uniform category of the word before the marker in
  NoHop-like rules. Hunter adds: "I make no attempt to resolve all these issues here". The
  categorical element in his text belongs to the hypothesis about the faculty, not to the
  test. Count-based rules are "humanly impossible—outside the capacity of the mental
  faculties that are recruited in naturalistic language development", and "no human's
  linguistic development would ever give rise to such a language in the first place"
  (p. 644 and its footnote 2). Even the faculty claim is put comparatively on p. 642: the
  faculty accommodates constituency-based non-adjacent dependencies "to a degree that does
  not hold for count-based non-adjacent dependencies". Hunter specifies no metric and
  makes no demand for cross-language measurement or neural measures. [Marr:C/A; the link
  is that a computational-level hypothesis about the class of attainable grammars is
  tested through an algorithmic-level contrast in learning between matched rule types]
  [Evidence:theoretical] [@hunter2025kallini]
- B9. *The single statement every chapter should make.* A fair test of any learner, model
  or human, is an asymmetry between matched constituency-based and count-based
  non-adjacent dependencies, with adjacency and other confounds controlled. Hunter does
  not require the asymmetry to be categorical, and he grants that humans may learn
  count-based rules with some success in simple artificial-grammar experiments
  [@hunter2025kallini]. Two further conditions come from other sources, not from Hunter:
  measurement across languages [@ziv2026biasless], and control of complexity and
  randomness [@bowers2026studies]. The human contrast comes from two small adult fMRI
  studies from one research circle, and it lies in neural recruitment and response time,
  not accuracy. In Musso et al., real and unreal rules were learned to equally high
  accuracy, responses to real rules were faster, and Broca's-area activation increased
  over time for real rules only [@musso2003broca] (addendum B4). In Tettamanti et al.,
  Broca's activation rose with proficiency for grammatical rules only
  [@tettamanti2002neural]. No human study with Hunter's matched design was located
  (addendum B5). Demanding a categorical signature, or one beyond learning curves, is
  therefore this review's inference from that human evidence. It must be marked as such
  and not attributed to Hunter. On this note's reading, Hunter's test is compatible with
  the Kallini group's gradient notion of learning [@kallini2026language]: both sides
  accept that a learner may show some success with count-based rules. They differ on
  whether the right asymmetry has been tested and on what it would show about the
  faculty. [Marr:C/A; the link is as in B8] [Evidence:theoretical]
- B10. *Which current wordings are wrong, and how.*
  - Chapter 10, §5.2, is right in substance ("does not require a categorical gap"). Its
    "(preprint wording)" is unnecessary, because the version of record has the same
    sentence on p. 644, and the page should be cited.
  - Chapter 10's Open questions ("a categorical learnability asymmetry ... matched as
    Hunter (2025) specifies") and digest 10 ("a categorical asymmetry ... matched as Hunter
    specifies") attribute a categorical requirement to Hunter's specification, which
    contradicts §5.2. They should ask for "an asymmetry ... matched as Hunter specifies".
    Any categorical or beyond-learning-curve condition should be marked as the chapter's
    own further condition.
  - Chapter 02, §8, says a fair test of any learner "needs a matched asymmetry" (Hunter),
    "measured across languages" (Ziv et al.), "with complexity and randomness controlled"
    (Bowers & Mitchell), "and a categorical signature, not merely slower learning". The
    last item carries no source but reads as part of the cited standard. It goes beyond Hunter, and it is in tension with his statement that
    the issue is an asymmetry rather than raw learning success. It should be marked as the
    chapter's inference, as the following sentence already does for the linking
    hypothesis.
  - Chapter 02's Open questions and digest 02 ask for "a categorical asymmetry, in
    accuracy or in neural recruitment" in human learners. No source predicts a categorical
    accuracy asymmetry. Hunter grants some human success with count-based rules, and Musso
    et al. report equally high accuracy. Those items should ask for "an asymmetry in
    accuracy, response time or Broca's-area recruitment", as Chapter 10's human open
    question already does.
  - Note 02 states nothing on this point and needs no change. In this note, three passages
    are corrected in place: the second KQ2 inference, the heading and wording of
    criterion C2 (finding 60), and the first open question.

**S20 (notes fix). Mahowald et al.'s "overturned" statement.**

- B11. *Fix applied: the statement is now Challenges item 10.* Round 1 (R50) restored it in
  the chapters from a chapter-stage check, but not in this note. The quotation was
  re-checked in the PMC author manuscript (PMC11416727). The sentence opens the second
  paragraph of the subsection "Using LLMs as models of formal linguistic competence in
  humans", within the section "LLMs have largely mastered formal linguistic competence in
  English". It reads: "LLMs have already overturned claims about the fundamental
  impossibility of acquiring certain linguistic knowledge—including hierarchical structure
  and abstract categories—from the statistics of linguistic input alone". Its reference is
  Piantadosi's LingBuzz paper 007180, published as [@piantadosi2024modern]. The next
  sentence looks ahead to further tests: "If language modeling continues
  to improve (including learning from more realistic kinds and amounts of data; Box 3),
  this would allow testing more general versions of this 'poverty of the stimulus'
  argument" [@mahowald2024dissociating]. The page in the version of record (*Trends in
  Cognitive Sciences* 28(6), 517–540) was not checked. [Marr:C/A; the link is that what a
  learner without built-in structure attains is evidence about which biases acquisition
  needs] [Evidence:theoretical]
  - *Symbolic-camp response, as the chapters give it.* The argument concerns the input
    children actually receive, in which the decisive evidence is insufficient
    [@legate2002empirical]. The test is therefore generalisation from comparable data
    [@katzir2023large]. On child-sized input, models generalised yes/no questions linearly
    [@yedetore2023poor] and failed on parasitic gaps and ATB extraction [@lan2024large].
    Mahowald et al.'s own Box 3 ("Limitations of LLMs as human-like language learners and
    processors") grants that "a model's training dataset would need to be unrealistically
    large to handle some constructions in a human-like way", "without stronger priors".
    Among the works it cites for this is Yedetore et al. (2023). [Marr:A]
    [Evidence:computational]
  - *Limits of the response.* Filler–gap dependencies and islands were acquired by LMs
    [@wilcox2024using], and child-directed pretraining induced a hierarchical bias in
    deeper encoder–decoder Transformers [@mueller2023plant]. The reply therefore holds for
    the constructions and learners tested at child scale. Status: contested. [Marr:A]
    [Evidence:computational]

**S22 (bibliography). Wilcox, Futrell and Levy's training sizes.** Recorded at the
bibliography rebuild of 2026-12-07 (round 2); the check is now also stored in the
wilcox2024using record (`_p4`).

- B12. *Outcome: the chapters' figures come from the authors' manuscript.* The training
  sizes and failures the chapters give for [@wilcox2024using] were checked against the
  authors' manuscript (LingBuzz 006327, dated November 2021), not the *Linguistic Inquiry*
  version of record, whose full text is closed. The smallest of the four models, GRNN,
  "was trained on 90 million tokens of English Wikipedia" (p. 13). The authors estimate
  that at "≈ 11-million words per year" it "has the linguistic experience comparable to a
  8-year-old" (p. 14, sec. 3.4). JRNN was trained on the One Billion Word Benchmark and
  GPT-2 and GPT-3 on about 8 billion and 500 billion tokens, and "all models were trained
  on newswire or similar adult-directed text" (pp. 13–14). The authors also report
  failures: GRNN showed no significant subject-island effect (p. 33), and "all models
  show lower power in the sentential subject and subject experiments" (p. 36). [Marr:C/A;
  linking inference: which generalisations a learner reaches from given input is evidence
  about its inductive bias] [Evidence:computational]

### Round 3, sync stage (2026-12-07)

- Marr tag (round 3, item T07, proposed by the chapter 02 pass): finding 39 tagged the
  question-formation result of Yedetore et al. [Marr:A]. It is a behavioural result, now
  tagged [Marr:C], and the step to the learners' inductive bias is stated as a linking
  inference [Marr:C/A], as in Chapter 02 Section 3 and Chapter 10 Section 6. The landmark
  row now gives C/A. No source was re-read for this change; the yedetore2023poor record
  (`10_formal_functional_impossible_p4.json`) holds the round-3 full-text check of its
  Sections 4.1, 6.4 and 7.

## Sources

- [@ambridge2024large] Ambridge, B., & Blything, L. (2024). Large language models are better than theoretical linguists at theoretical linguistics. *Theoretical Linguistics*, 50(1–2), 33–48. https://doi.org/10.1515/tl-2024-2002 — verified
- [@amalric2016origins] Amalric, M., & Dehaene, S. (2016). Origins of the brain networks for advanced mathematics in expert mathematicians. *PNAS*, 113(18), 4909–4917. https://doi.org/10.1073/pnas.1603205113 — verified
- [@baroni2022proper] Baroni, M. (2022). On the proper role of linguistically oriented deep net analysis in linguistic theorising. In S. Lappin & J.-P. Bernardy (Eds.), *Algebraic Structures in Natural Language* (pp. 1–16). CRC Press. https://doi.org/10.1201/9781003205388-1 — corrected (editor order was reversed: the volume is edited by S. Lappin & J.-P. Bernardy)
- [@bender2020climbing] Bender, E. M., & Koller, A. (2020). Climbing towards NLU: On meaning, form, and understanding in the age of data. *Proceedings of ACL 2020*, 5185–5198. https://doi.org/10.18653/v1/2020.acl-main.463 — verified
- [@bolhuis2024three] Bolhuis, J. J., Crain, S., Fong, S., & Moro, A. (2024). Three reasons why AI doesn't model human language. *Nature*, 627(8004), 489. (Correspondence.) https://doi.org/10.1038/d41586-024-00824-z — verified
- [@bolhuis2026large] Bolhuis, J. J., Moro, A., Crain, S., & Fong, S. (2026). Large language models are not about natural language. *Behavioral and Brain Sciences*, 49, e201. (Commentary on Futrell & Mahowald.) https://doi.org/10.1017/S0140525X26104622 ; arXiv:2512.13441 — verified
- [@bowers2026studies] Bowers, J. S., & Mitchell, J. (2026). Studies with impossible languages falsify LMs as models of human language. *Behavioral and Brain Sciences*, 49, e202. (Commentary.) https://doi.org/10.1017/S0140525X26104579 ; arXiv:2511.11389 — verified
- [@bowers2026successes] Bowers, J. S. (2026). The successes and failures of artificial neural networks (ANNs) highlight the importance of innate linguistic priors for human language acquisition. *Psychological Review*, 133(4), 994–1005 (advance online 2025). https://doi.org/10.1037/rev0000595 — verified
- [@chomsky1957syntactic] Chomsky, N. (1957). *Syntactic Structures*. Mouton. (Monograph.) — verified
- [@chomsky1965aspects] Chomsky, N. (1965). *Aspects of the Theory of Syntax*. MIT Press. (Monograph.) — verified
- [@chomsky1986knowledge] Chomsky, N. (1986). *Knowledge of Language: Its Nature, Origin, and Use*. Praeger. (Monograph.) — verified
- [@chomsky2023noam] Chomsky, N., Roberts, I., & Watumull, J. (2023, March 8). Noam Chomsky: The false promise of ChatGPT. *The New York Times* (opinion). https://www.nytimes.com/2023/03/08/opinion/noam-chomsky-chatgpt-ai.html — non-peer-reviewed; verified
- [@coelhomollo2026vector] Coelho Mollo, D., & Millière, R. (2026). The vector grounding problem. *Philosophy and the Mind Sciences*, 7(1). https://doi.org/10.33735/phimisci.2026.12307 — verified
- [@culbertson2014language] Culbertson, J., & Adger, D. (2014). Language learners privilege structured meaning over surface frequency. *PNAS*, 111(16), 5842–5847. https://doi.org/10.1073/pnas.1320525111 — verified
- [@culbertson2026language] Culbertson, J., Kirby, S., & Smith, K. (2026). Language models do not yet achieve explanatory adequacy because language is more than incremental prediction. *Behavioral and Brain Sciences*, 49, e205. (Commentary.) https://doi.org/10.1017/S0140525X26104683 — verified
- [@dentella2023systematic] Dentella, V., Günther, F., & Leivada, E. (2023). Systematic testing of three Language Models reveals low language accuracy, absence of response stability, and a yes-response bias. *PNAS*, 120(51), e2309583120. https://doi.org/10.1073/pnas.2309583120 — verified
- [@dentella2024testing] Dentella, V., Günther, F., Murphy, E., Marcus, G., & Leivada, E. (2024). Testing AI on language comprehension tasks reveals insensitivity to underlying meaning. *Scientific Reports*, 14, 28083. https://doi.org/10.1038/s41598-024-79531-8 — verified
- [@drijvers2025language] Drijvers, L., Small, S. L., & Skipper, J. I. (2025). Language is widely distributed throughout the brain. *Nature Reviews Neuroscience*, 26(3), 189. https://doi.org/10.1038/s41583-024-00903-0 — verified
- [@dupre2021deep] Dupre, G. (2021). (What) can deep learning contribute to theoretical linguistics? *Minds and Machines*, 31(4), 617–635. https://doi.org/10.1007/s11023-021-09571-w — verified
- [@everaert2015structures] Everaert, M. B. H., Huybregts, M. A. C., Chomsky, N., Berwick, R. C., & Bolhuis, J. J. (2015). Structures, not strings: Linguistics as part of the cognitive sciences. *Trends in Cognitive Sciences*, 19(12), 729–743. https://doi.org/10.1016/j.tics.2015.09.008 — verified
- [@fedorenko2011functional] Fedorenko, E., Behr, M. K., & Kanwisher, N. (2011). Functional specificity for high-level linguistic processing in the human brain. *PNAS*, 108(39), 16428–16433. https://doi.org/10.1073/pnas.1112937108 — verified
- [@fedorenko2012language] Fedorenko, E., Duncan, J., & Kanwisher, N. (2012). Language-selective and domain-general regions lie side by side within Broca's area. *Current Biology*, 22(21), 2059–2062. https://doi.org/10.1016/j.cub.2012.09.011 — verified
- [@fedorenko2013broad] Fedorenko, E., Duncan, J., & Kanwisher, N. (2013). Broad domain generality in focal regions of frontal and parietal cortex. *PNAS*, 110(41), 16616–16621. https://doi.org/10.1073/pnas.1315235110 — verified
- [@fedorenko2016language] Fedorenko, E., & Varley, R. (2016). Language and thought are not the same thing: Evidence from neuroimaging and neurological patients. *Annals of the New York Academy of Sciences*, 1369(1), 132–153. https://doi.org/10.1111/nyas.13046 — verified
- [@fedorenko2024language] Fedorenko, E., Piantadosi, S. T., & Gibson, E. A. F. (2024). Language is primarily a tool for communication rather than thought. *Nature*, 630(8017), 575–586. https://doi.org/10.1038/s41586-024-07522-w — verified
- [@fedorenko2024languageb] Fedorenko, E., Ivanova, A. A., & Regev, T. I. (2024). The language network as a natural kind within the broader landscape of the human brain. *Nature Reviews Neuroscience*, 25(5), 289–312. https://doi.org/10.1038/s41583-024-00802-4 — verified
- [@fedorenko2025reply] Fedorenko, E., Ivanova, A. A., & Regev, T. I. (2025). Reply to 'Language is widely distributed throughout the brain'. *Nature Reviews Neuroscience*, 26(3), 190–191. https://doi.org/10.1038/s41583-024-00904-z — verified
- [@feghhi2024large] Feghhi, E., Hadidi, N., Song, B., Blank, I. A., & Kao, J. C. (2024). What are large language models mapping to in the brain? A case against over-reliance on brain scores. arXiv:2406.01538. https://arxiv.org/abs/2406.01538 — preprint; verified
- [@fodor1975language] Fodor, J. A. (1975). *The Language of Thought*. Thomas Y. Crowell (reissued by Harvard University Press, 1979). (Monograph.) — verified
- [@fodor1983modularity] Fodor, J. A. (1983). *The Modularity of Mind*. MIT Press. (Monograph.) https://doi.org/10.7551/mitpress/4737.001.0001 — verified
- [@fox2024large] Fox, D., & Katzir, R. (2024). Large language models and theoretical linguistics. *Theoretical Linguistics*, 50(1–2), 71–76. https://doi.org/10.1515/tl-2024-2005 — verified
- [@frank2023bridging] Frank, M. C. (2023). Bridging the data gap between children and large language models. *Trends in Cognitive Sciences*, 27(11), 990–992. https://doi.org/10.1016/j.tics.2023.08.007 — verified
- [@futrell2025linguistics] Futrell, R., & Mahowald, K. (2025). How linguistics learned to stop worrying and love the language models. *Behavioral and Brain Sciences*, 49, e198 (target article, online 24 July 2025). https://doi.org/10.1017/S0140525X2510112X ; arXiv:2501.17047 — verified
- [@futrell2026fight] Futrell, R., & Mahowald, K. (2026). You can't fight in here! This is BBS! *Behavioral and Brain Sciences*, 49, e224. (Authors' response.) https://doi.org/10.1017/S0140525X26105123 — verified
- [@gulordava2018colorless] Gulordava, K., Bojanowski, P., Grave, E., Linzen, T., & Baroni, M. (2018). Colorless green recurrent networks dream hierarchically. *Proceedings of NAACL-HLT 2018*, 1195–1205. https://doi.org/10.18653/v1/N18-1108 — verified
- [@harrigan2026preferential] Harrigan, K., & Srinivas, S. (2026). Preferential learning of language-attested over unattested structures across learning domains. SSRN preprint. https://doi.org/10.2139/ssrn.6818321 — preprint; verified (abstract only)
- [@heinz2026neutral] Heinz, J., & Rawski, J. (2026). You can't be neutral on a moving train. *Behavioral and Brain Sciences*, 49, e209. (Commentary.) https://doi.org/10.1017/S0140525X26104798 ; LingBuzz 009922 — verified
- [@hu2024language] Hu, J., Mahowald, K., Lupyan, G., Ivanova, A., & Levy, R. (2024). Language models align with human judgments on key grammatical constructions. *PNAS*, 121(36), e2400917121. https://doi.org/10.1073/pnas.2400917121 — verified
- [@hunter2025kallini] Hunter, T. (2025). Kallini et al. (2024) do not compare impossible languages with constituency-based ones. *Computational Linguistics*, 51(2), 641–650. https://doi.org/10.1162/coli_a_00554 (preprint arXiv:2410.12271) — verified
- [@ivanova2020comprehension] Ivanova, A. A., Srikant, S., Sueoka, Y., Kean, H. H., Dhamala, R., O'Reilly, U.-M., Bers, M. U., & Fedorenko, E. (2020). Comprehension of computer code relies primarily on domain-general executive brain regions. *eLife*, 9, e58906. https://doi.org/10.7554/eLife.58906 — verified
- [@ivanova2021language] Ivanova, A. A., Mineroff, Z., Zimmerer, V., Kanwisher, N., Varley, R., & Fedorenko, E. (2021). The language network is recruited but not required for nonverbal event semantics. *Neurobiology of Language*, 2(2), 176–201. https://doi.org/10.1162/nol_a_00030 — verified
- [@janarthan2026transformers] Janarthan, R., Haley, C., & Goldwater, S. (2026). When transformers learn "impossible" languages, what do they learn? *Proceedings of the 30th Conference on Computational Natural Language Learning (CoNLL 2026)*, 421–434. https://doi.org/10.18653/v1/2026.conll-main.24 (preprint arXiv:2606.30815) — verified
- [@jia2026scaling] Jia, Y., Zhang, C., Ma, C., Ouyang, Z., Yang, I., & Vosoughi, S. (2026). Scaling makes it possible: How large models master impossible languages. arXiv:2611.02015. https://arxiv.org/abs/2611.02015 — preprint; verified
- [@kallini2024mission] Kallini, J., Papadimitriou, I., Futrell, R., Mahowald, K., & Potts, C. (2024). Mission: Impossible language models. *Proceedings of ACL 2024 (Long Papers)*, 14691–14714. https://doi.org/10.18653/v1/2024.acl-long.787 — verified
- [@kallini2026language] Kallini, J., & Potts, C. (2026). Language models as tools for investigating the distinction between possible and impossible natural languages. *Behavioral and Brain Sciences*, 49, e211. (Commentary.) https://doi.org/10.1017/S0140525X26104737 — verified
- [@katzir2023large] Katzir, R. (2023). Why large language models are poor theories of human linguistic cognition: A reply to Piantadosi. *Biolinguistics*, 17, e13153. https://doi.org/10.5964/bioling.13153 (earlier LingBuzz 007190) — verified
- [@kean2026evidence] Kean, H. H., Fung, A., Jaggers, P., Chen, J., Rule, J. S., Benn, Y., Tenenbaum, J. B., Piantadosi, S. T., Varley, R. A., & Fedorenko, E. (2026). Evidence from formal logical reasoning reveals that the language of thought is not natural language. *PNAS*, 123(28), e2520095123. https://doi.org/10.1073/pnas.2520095123 (bioRxiv 10.1101/2025.07.26.666979.) — corrected (the DOI given was the bioRxiv preprint's; the PNAS DOI 10.1073/pnas.2520095123 is added)
- [@kodner2023linguistics] Kodner, J., Payne, S., & Heinz, J. (2023). Why linguistics will thrive in the 21st century: A reply to Piantadosi (2023). arXiv:2308.03228; LingBuzz 007485. https://arxiv.org/abs/2308.03228 — preprint; verified
- [@lakretz2021mechanisms] Lakretz, Y., Hupkes, D., Vergallito, A., Marelli, M., Baroni, M., & Dehaene, S. (2021). Mechanisms for handling nested dependencies in neural-network language models and humans. *Cognition*, 213, 104699. https://doi.org/10.1016/j.cognition.2021.104699 — verified
- [@lakretz2022transformers] Lakretz, Y., Desbordes, T., Hupkes, D., & Dehaene, S. (2022). Can transformers process recursive nested constructions, like humans? *Proceedings of COLING 2022*, 3226–3232. https://aclanthology.org/2022.coling-1.285 (arXiv:2110.07240) — verified
- [@lan2022minimum] Lan, N., Geyer, M., Chemla, E., & Katzir, R. (2022). Minimum description length recurrent neural networks. *Transactions of the ACL*, 10, 785–799. https://doi.org/10.1162/tacl_a_00489 — verified
- [@lan2024large] Lan, N., Chemla, E., & Katzir, R. (2024). Large language models and the argument from the poverty of the stimulus. *Linguistic Inquiry*, advance online publication. https://doi.org/10.1162/ling_a_00533 — verified
- [@legate2002empirical] Legate, J. A., & Yang, C. D. (2002). Empirical re-assessment of stimulus poverty arguments. *The Linguistic Review*, 19(1–2), 151–162. https://doi.org/10.1515/tlir.19.1-2.151 — verified (record in note 02; cited here from pass p91)
- [@leivada2023dalle] Leivada, E., Murphy, E., & Marcus, G. (2023). DALL·E 2 fails to reliably capture common syntactic processes. *Social Sciences & Humanities Open*, 8(1), 100648. https://doi.org/10.1016/j.ssaho.2023.100648 — verified
- [@leivada2024evaluating] Leivada, E., Dentella, V., & Günther, F. (2024). Evaluating the language abilities of Large Language Models vs. humans: Three caveats. *Biolinguistics*, 18, e14391. https://doi.org/10.5964/bioling.14391 — verified
- [@leivada2024reply] Leivada, E., Günther, F., & Dentella, V. (2024). Reply to Hu et al.: Applying different evaluation standards to humans vs. Large Language Models overestimates AI performance. *PNAS*, 121(36), e2406752121. https://doi.org/10.1073/pnas.2406752121 — verified
- [@leivada2025large] Leivada, E., Montero, R., Morosi, P., Moskvina, N., Serrano, T., Pantelidou, N., Aguilar, M., & Günther, F. (2025). Large language model probabilities cannot reliably distinguish between possible and impossible language. arXiv:2509.15114. https://arxiv.org/abs/2509.15114 — preprint; verified
- [@lidz2026llms] Lidz, J., & Howitt, K. (2026). LLMs are not children: They have to earn our love. *Behavioral and Brain Sciences*, 49, e210. (Commentary.) https://doi.org/10.1017/S0140525X26104695 — verified
- [@linzen2016assessing] Linzen, T., Dupoux, E., & Goldberg, Y. (2016). Assessing the ability of LSTMs to learn syntax-sensitive dependencies. *Transactions of the ACL*, 4, 521–535. https://doi.org/10.1162/tacl_a_00115 — verified
- [@linzen2019linguistics] Linzen, T. (2019). What can linguistics and deep learning contribute to each other? Response to Pater. *Language*, 95(1), e99–e108. https://doi.org/10.1353/lan.2019.0015 — corrected (pages added; the DOI given, 10.1353/lan.2019.0001, is an earlier Project MUSE record without volume or pages; the issue version of record is 10.1353/lan.2019.0015)
- [@liu2020computer] Liu, Y.-F., Kim, J., Wilson, C., & Bedny, M. (2020). Computer code comprehension shares neural resources with formal logical inference in the fronto-parietal network. *eLife*, 9, e59340. https://doi.org/10.7554/eLife.59340 — verified
- [@luo2024beyond] Luo, X., Ramscar, M., & Love, B. C. (2024). Beyond human-like processing: Large language models perform equivalently on forward and backward scientific text. arXiv:2411.11061. https://arxiv.org/abs/2411.11061 — preprint; verified
- [@mahowald2024dissociating] Mahowald, K., Ivanova, A. A., Blank, I. A., Kanwisher, N., Tenenbaum, J. B., & Fedorenko, E. (2024). Dissociating language and thought in large language models. *Trends in Cognitive Sciences*, 28(6), 517–540. https://doi.org/10.1016/j.tics.2024.01.011 (preprint arXiv:2301.06627) — verified
- [@marr1982vision] Marr, D. (1982). *Vision: A computational investigation into the human representation and processing of visual information*. W. H. Freeman. (Monograph; source of the Marr-level tags.) — verified (subtitle added)
- [@mccoy2020syntax] McCoy, R. T., Frank, R., & Linzen, T. (2020). Does syntax need to grow on trees? Sources of hierarchical inductive bias in sequence-to-sequence networks. *Transactions of the ACL*, 8, 125–140. https://doi.org/10.1162/tacl_a_00304 — verified
- [@mccoy2026strange] McCoy, R. T. (2026). Not-so-strange love: Language models and generative linguistic theories are more compatible than they appear. *Behavioral and Brain Sciences*, 49, e214. (Commentary.) https://doi.org/10.1017/S0140525X26104750 — verified
- [@merrill2021provable] Merrill, W., Goldberg, Y., Schwartz, R., & Smith, N. A. (2021). Provable limitations of acquiring meaning from ungrounded form: What will future language models understand? *Transactions of the ACL*, 9, 1047–1060. https://doi.org/10.1162/tacl_a_00412 — verified
- [@milliere2024language] Millière, R. (2026). Language models as models of language. In R. M. Nefdt, G. Dupre, & K. H. Stanton (Eds.), *The Oxford Handbook of Philosophy of Linguistics* (pp. 496–544). Oxford University Press. https://doi.org/10.1093/oso/9780198879640.003.0025 (preprint arXiv:2408.07144, 2024) — corrected (cited as a 2024 preprint; the chapter was published in 2026, details added; key kept)
- [@milliere2026keeping] Millière, R. (2026). Keeping it real: Language models implement algorithms to solve linguistic tasks. *Behavioral and Brain Sciences*, 49, e216. (Commentary.) https://doi.org/10.1017/S0140525X26104749 — verified
- [@milway2024modern] Milway, D. (2024). On modern language models, impossible languages, and anti-science. LingBuzz 008314 (manuscript dated August 2024; chapter version in J.-L. Mendívil-Giró (Ed.), *Artificial Knowledge of Language*, Vernon Press, 2026, not read). https://ling.auf.net/lingbuzz/008314 — non-peer-reviewed; corrected (year 2025 in Ziv et al. and in this note's earlier gap remark; LingBuzz gives August 2024)
- [@mitchell2020priorless] Mitchell, J., & Bowers, J. (2020). Priorless recurrent networks learn curiously. *Proceedings of COLING 2020*, 5147–5158. https://doi.org/10.18653/v1/2020.coling-main.451 — verified
- [@monti2009boundaries] Monti, M. M., Parsons, L. M., & Osherson, D. N. (2009). The boundaries of language and thought in deductive inference. *PNAS*, 106(30), 12554–12559. https://doi.org/10.1073/pnas.0902422106 — verified
- [@monti2012thought] Monti, M. M., Parsons, L. M., & Osherson, D. N. (2012). Thought beyond language: Neural dissociation of algebra and natural language. *Psychological Science*, 23(8), 914–922. https://doi.org/10.1177/0956797612437427 — verified
- [@moreno2025languages] Moreno, A., Amalric, M., Pietrantoni, M., Becuwe, S., Thirion, B., Pallier, C., Dehaene-Lambertz, G., & Dehaene, S. (2025). Languages of the brain: fMRI dissection of the amodal networks for language, mathematics, and social knowledge. bioRxiv. https://doi.org/10.64898/2025.12.19.695075 — preprint; verified
- [@moro2008boundaries] Moro, A. (2008). *The Boundaries of Babel: The Brain and the Enigma of Impossible Languages*. MIT Press. https://doi.org/10.7551/mitpress/9780262134989.001.0001 — verified
- [@moro2016impossible] Moro, A. (2016). *Impossible Languages*. MIT Press. https://doi.org/10.7551/mitpress/9780262034890.001.0001 — verified
- [@moro2023large] Moro, A., Greco, M., & Cappa, S. F. (2023). Large languages, impossible languages and human brains. *Cortex*, 167, 82–85. https://doi.org/10.1016/j.cortex.2023.07.003 — verified
- [@mueller2023plant] Mueller, A., & Linzen, T. (2023). How to plant trees in language models: Data and architectural effects on the emergence of syntactic inductive biases. *Proceedings of ACL 2023 (Long Papers)*, 11237–11252. https://doi.org/10.18653/v1/2023.acl-long.629 — verified (record in note 20; cited here from pass p91)
- [@murphy2025fundamental] Murphy, E., Leivada, E., Dentella, V., Montero, R., Günther, F., & Marcus, G. (2025). Fundamental principles of linguistic structure are not represented by ChatGPT. *Biolinguistics*, 19, e19021. https://doi.org/10.5964/bioling.19021 — corrected (R. Montero added as fourth author, per Crossref)
- [@murphy2026machine] Murphy, E., Morosi, P., Leivada, E., & Nevins, A. (2026). Machine yearning: LLMs do not capture formal linguistic structure and obscure neuroscientific inquiry. *Behavioral and Brain Sciences*, 49, e217. (Commentary.) https://doi.org/10.1017/S0140525X26104634 — verified (article number e217 added)
- [@musso2003broca] Musso, M., Moro, A., Glauche, V., Rijntjes, M., Reichenbach, J., Büchel, C., & Weiller, C. (2003). Broca's area and the language instinct. *Nature Neuroscience*, 6(7), 774–781. https://doi.org/10.1038/nn1077 — verified
- [@nowak2017developmental] Nowak, I., & Baggio, G. (2017). Developmental constraints on learning artificial grammars with fixed, flexible and free word order. *Frontiers in Psychology*, 8, 1816. https://doi.org/10.3389/fpsyg.2017.01816 — verified (abstract only)
- [@pater2019generative] Pater, J. (2019). Generative linguistics and neural networks at 60: Foundation, friction, and fusion. *Language*, 95(1), e41–e74. https://doi.org/10.1353/lan.2019.0009 — verified
- [@piantadosi2022meaning] Piantadosi, S. T., & Hill, F. (2022). Meaning without reference in large language models. arXiv:2208.02957. https://arxiv.org/abs/2208.02957 — preprint; verified
- [@piantadosi2024modern] Piantadosi, S. T. (2024). Modern language models refute Chomsky's approach to language. In E. Gibson & M. Poliak (Eds.), *From fieldwork to linguistic theory: A tribute to Dan Everett* (pp. 353–414). Language Science Press. https://doi.org/10.5281/zenodo.12665933 (earlier LingBuzz 007180, 2023) — target only; verified
- [@rawski2019free] Rawski, J., & Heinz, J. (2019). No free lunch in linguistics or machine learning: Response to Pater. *Language*, 95(1), e125–e135. https://doi.org/10.1353/lan.2019.0021 — verified
- [@rawski2023modern] Rawski, J., & Baumont, L. (2023). Modern language models refute nothing. LingBuzz 007203. https://lingbuzz.net/lingbuzz/007203 — non-peer-reviewed; verified (title corrected from the brief)
- [@schrimpf2021neural] Schrimpf, M., Blank, I. A., Tuckute, G., Kauf, C., Hosseini, E. A., Kanwisher, N., Tenenbaum, J. B., & Fedorenko, E. (2021). The neural architecture of language: Integrative modeling converges on predictive processing. *PNAS*, 118(45), e2105646118. https://doi.org/10.1073/pnas.2105646118 — target only; verified
- [@smith1993learning] Smith, N., Tsimpli, I.-M., & Ouhalla, J. (1993). Learning the impossible: The acquisition of possible and impossible languages by a polyglot savant. *Lingua*, 91(4), 279–347. https://doi.org/10.1016/0024-3841(93)90002-E — verified
- [@smith1995mind] Smith, N., & Tsimpli, I.-M. (1995). *The Mind of a Savant: Language Learning and Modularity*. Oxford: Blackwell. — verified (record in note 02's verification files; cited here only as the work Milway cites)
- [@sogaard2023grounding] Søgaard, A. (2023). Grounding the vector space of an octopus: Word meaning from raw text. *Minds and Machines*, 33(1), 33–54. https://doi.org/10.1007/s11023-023-09622-4 — verified
- [@srinivas2025pattern] Srinivas, S., Harrigan, K., Burnham, A., Voivoda, N., & Wilkins, B. (2025). Pattern deduction in linguistically attested and unattested grammars. *Proceedings of the Linguistic Society of America*, 10(1), 5955. https://doi.org/10.3765/plsa.v10i1.5955 — verified (proceedings paper; peer review not established)
- [@tettamanti2002neural] Tettamanti, M., Alkadhi, H., Moro, A., Perani, D., Kollias, S., & Weniger, D. (2002). Neural correlates for the acquisition of natural language syntax. *NeuroImage*, 17(2), 700–709. https://doi.org/10.1006/nimg.2002.1201 — verified
- [@tettamanti2009syntax] Tettamanti, M., Rotondi, I., Perani, D., Scotti, G., Fazio, F., Cappa, S. F., & Moro, A. (2009). Syntax without language: Neurobiological evidence for cross-domain syntactic computations. *Cortex*, 45(7), 825–838. https://doi.org/10.1016/j.cortex.2008.11.014 — verified
- [@varley2000evidence] Varley, R., & Siegal, M. (2000). Evidence for cognition without grammar from causal reasoning and 'theory of mind' in an agrammatic aphasic patient. *Current Biology*, 10(12), 723–726. https://doi.org/10.1016/S0960-9822(00)00538-8 — verified
- [@varley2005agrammatic] Varley, R. A., Klessinger, N. J. C., Romanowski, C. A. J., & Siegal, M. (2005). Agrammatic but numerate. *PNAS*, 102(9), 3519–3524. https://doi.org/10.1073/pnas.0407470102 — verified
- [@warstadt2023findings] Warstadt, A., Mueller, A., Choshen, L., Wilcox, E., Zhuang, C., Ciro, J., Mosquera, R., Paranjape, B., Williams, A., Linzen, T., & Cotterell, R. (2023). Findings of the BabyLM Challenge: Sample-efficient pretraining on developmentally plausible corpora. *Proceedings of the BabyLM Challenge at CoNLL 2023*, 1–34. https://doi.org/10.18653/v1/2023.conll-babylm.1 — corrected (pages are 1–34 per the ACL Anthology and the PDF, not 1–6 as in Crossref; the byline spells the eighth author Paranjape, Anthology metadata has Paranjabe)
- [@watumull2024language] Watumull, J. (2024). Language is a "quite useless" tool: A rejoinder to Fedorenko, Piantadosi, and Gibson's "Language is primarily a tool for communication rather than thought". *Biolinguistics*, 18, e15229. https://doi.org/10.5964/bioling.15229 — verified (article number e15229 added)
- [@wilcox2024using] Wilcox, E. G., Futrell, R., & Levy, R. (2024). Using computational models to test syntactic learnability. *Linguistic Inquiry*, 55(4), 805–848. https://doi.org/10.1162/ling_a_00491 — verified
- [@xu2026language] Xu, T., Kuribayashi, T., Oseki, Y., Cotterell, R., & Warstadt, A. (2026). Can language models learn typologically implausible languages? *Transactions of the ACL*, 14, 588–611. https://doi.org/10.1162/tacl.a.640 (preprint arXiv:2502.12317, 2025) — verified
- [@yang2025anything] Yang, X., Aoyama, T., Yao, Y., & Wilcox, E. (2025). Anything goes? A crosslinguistic study of (im)possible language learning in LMs. *Proceedings of ACL 2025 (Long Papers)*, 26058–26077. https://doi.org/10.18653/v1/2025.acl-long.1264 — verified
- [@yedetore2023poor] Yedetore, A., Linzen, T., Frank, R., & McCoy, R. T. (2023). How poor is the stimulus? Evaluating hierarchical generalization in neural networks trained on child-directed speech. *Proceedings of ACL 2023 (Long Papers)*, 9370–9393. https://doi.org/10.18653/v1/2023.acl-long.521 — verified
- [@ziv2026biasless] Ziv, I., Lan, N., & Chemla, E. (2026). Biasless language models learn unnaturally: How LLMs fail to distinguish the possible from the impossible. *Proceedings of EACL 2026 (Long Papers)*, 5393–5403. https://doi.org/10.18653/v1/2026.eacl-long.249 (arXiv:2510.07178) — verified
- [@ziv2026large] Ziv, I., Lan, N., Chemla, E., & Katzir, R. (2026). Large language models as proxies for theories of human linguistic cognition. *Journal of Language Modelling*, 14(2). https://doi.org/10.15398/jlm.457 (arXiv:2502.07687, 2025) — verified
