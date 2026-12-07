---
title: "Digest of Chapter 10"
status: reviewed
date: 2026-12-07
sources: ["10"]
method: LLM-assisted digest of a reviewed chapter, see workflows/chapters.js
---

# Digest of Chapter 10: Formal versus functional competence, and impossible languages

## Thesis

In adults a language-selective network is separable from the multiple-demand (MD) and
theory-of-mind (ToM) networks, and the inferential core of arithmetic, deduction and belief
reasoning survives aphasia; this blocks the inference from fluent text to thought, but with
its linking premises it licenses only a necessity claim, not that thought lacks
language-like constituent structure [Marr:I → A]. The inference from fluent text to
knowledge of a grammar is unsupported, because the evidence offered measures string
distributions, and Mahowald et al.'s "formal competence" includes statistical regularities
whereas an I-language is a generative procedure [Marr:C]. The impossible-languages argument
is false in its popular "equal facility" form, but its narrow form, an asymmetry between
matched constituency-based and count-based non-adjacent dependencies, has not been tested in
any model, and a learning-speed difference is not the analogue of human neural selectivity
[Marr:A; Marr:I]. Language models use hierarchical information causally through sparse,
construction-specific, bounded mechanisms, none shown to be recursive [Marr:A]. The chapter
ends with eight conditions (C1–C8) for a model of linguistic competence; tested models fail
C1 and the rest are untested or unmet [Marr:C/A].

## Key claims

1. **Language is separable from reasoning networks.** Individually localised language
   regions show little response to arithmetic, working memory, control, music or code
   [@fedorenko2011functional; @fedorenko2013broad; @ivanova2020comprehension]; a non-verbal
   ToM task produced no language-network effect in 151 participants [@shain2023evidence].
   [Marr:I] Replicated; distribution disputed [@drijvers2025language; @fedorenko2025reply].
2. **Necessity, with limits.** Calculation including bracket equations, algebra, causal
   reasoning, ToM and logic survive severe aphasia [@varley2000evidence;
   @varley2005agrammatic; @klessinger2007algebra; @kean2026evidence] [Marr:A/I]; relational
   matrix reasoning and single-dimension categorisation do not [@baldo2010relational;
   @lupyan2013linking] [Marr:A/I]. Replicated with caveats (small patient samples).
3. **Network is not format.** The step from non-overlap [Marr:I] to format [Marr:A] needs
   four premises (locus, null, selectivity, format individuation); locus is unestablished,
   format individuation weakest. Chapter's inference.
4. **The language network builds constituents.** Activation scales with constituent size
   [@pallier2011cortical] [Marr:I]; intracranial activity drops at phrase closure and
   phrase-structure models beat transition-probability models [@nelson2017neurophysiological]
   [Marr:A/I]. Replicated with caveats; syntax is not separable from lexico-semantics by
   individual localisers [@fedorenko2020lack], contested by BA44 meta-analysis
   [@zaccarella2017reviewing] [Marr:I].
5. **Functional competence is patchy.** ToM successes on canonical vignettes
   [@kosinski2024evaluating; @strachan2024testing] [Marr:C] break under premise-relevant
   perturbations [@ullman2023large] (preprint) [@kim2023fantom; @gu2026simpletom;
   @dehaan2026evaluating] [Marr:C/A]. Replicated with caveats.
6. **The construct problem.** Approximating English strings does not show I-language
   competence [@mahowald2024dissociating; @katzir2023large; @murphy2026machine] [Marr:C].
   Conceptual argument. Brain-score predictivity [@schrimpf2021neural] is largely
   explained by length, position and autocorrelation [@feghhi2024large] (preprint) [Marr:I];
   single study.
7. **A human boundary on attainable grammars.** Structure-independent rules defeated every
   learner of Epun [@smith1993learning]; adults and children favour structure
   [@culbertson2014language; @crain1987structure] [Marr:C/A]; Broca's area rises for
   possible rules only [@tettamanti2002neural; @musso2003broca] [Marr:I]. Few, small studies
   from one circle; no independent replication.
8. **"Equal facility" is false as stated.** GPT-2 learned the natural rule earlier and more
   robustly than shuffles and count-based hop rules [@kallini2024mission], against
   [@chomsky2023noam] (non-peer-reviewed) [Marr:A]. Single study, strongest challenge.
9. **Graded model preferences do not isolate structure dependence.** WordHop/NoHop
   confounds count with adjacency [@hunter2025kallini] [Marr:C]; only 28 of 54 pairs went in
   the expected direction across nine languages [@ziv2026biasless]; biases are weaker than
   humans' [@yang2025anything]; difficulty tracks complexity and locality
   [@bowers2026studies; @janarthan2026transformers]; reverse and hop gaps narrow at 14B
   parameters [@jia2026scaling] (preprint) [Marr:A]. Contested.
10. **Data-matched poverty of the stimulus.** LLMs violate the ATB generalisation children
    acquire [@katzir2023large] [Marr:C/A]; from child-sized input, networks fail ATB and
    parasitic gaps [@lan2024large] and prefer a linear yes/no rule [@yedetore2023poor]; only
    tree-structured models generalise hierarchically [@mccoy2020syntax] [Marr:A].
    Replicated with caveats; islands contested [@wilcox2024using].
11. **No typology, no competence–performance or grammaticality–likelihood distinction, no
    interpretable theory** [@katzir2023large; @kodner2023linguistics] (preprint)
    [@rawski2019free; @lidz2026llms] [Marr:C]. Contested [@futrell2025linguistics;
    @futrell2026fight]. Description-length networks learn aⁿbⁿ, aⁿbⁿcⁿ and addition
    exactly [@lan2022minimum] [Marr:A].
12. **Behavioural failures depend on read-out.** Yes-bias and instability
    [@dentella2023systematic], chance comprehension [@dentella2024testing] and failed
    syntax-to-meaning mapping [@leivada2023dall; @murphy2025fundamental] [Marr:C] versus
    high minimal-pair accuracy [@hu2024language] [Marr:C]. Contested.
13. **Nested dependencies fail as predicted.** LSTMs and Transformers fall below chance on
    embedded long-range agreement [@lakretz2021mechanisms; @lakretz2022transformers]
    [Marr:C], predicted by a one-dependency mechanism [@lakretz2019emergence] [Marr:A].
    Replicated with caveats.
14. **Hierarchy inside models is real but bounded.** Structure-sensitive behaviour
    [@linzen2016assessing; @gulordava2018colorless; @warstadt2020blimp] [Marr:C]; probes and
    interventions [@hewitt2019structural; @finlayson2021causal;
    @ravfogel2021counterfactual] [Marr:A]. Replicated; construction-specific, none recursive.
15. **Form and meaning.** Form-only training cannot learn meaning as reference
    [@bender2020climbing; @merrill2021provable] [Marr:C]; replies on conceptual role and
    grounding [@piantadosi2022meaning] (preprint) [@sogaard2023grounding;
    @coelhomollo2026vector] leave the generative argument [Marr:A] untouched. Contested.

## Strongest evidence

| Paradigm | Population or system | Manipulation | Result | Keys | Marr |
|---|---|---|---|---|---|
| Individual localisers and lesions | Adults; agrammatic and globally aphasic patients | Language vs arithmetic, logic, ToM; lesion dissociation | Language network unengaged; logic, calculation, belief reasoning intact | [@fedorenko2011functional; @varley2005agrammatic; @kean2026evidence; @shain2023evidence] | [Marr:I]; [Marr:A/I] |
| Constituent-size and intracranial parsing | Adults (fMRI, intracranial) | Constituent size; pseudowords; parser model comparison | Activity tracks constituents; drops at phrase closure | [@pallier2011cortical; @nelson2017neurophysiological] | [Marr:I]; [Marr:A/I] |
| Impossible-rule learning | Savant and four controls; adults | Possible, impossible, structure-independent rules | Count rules defeat all learners; Broca's rises for possible rules | [@smith1993learning; @tettamanti2002neural; @musso2003broca] | [Marr:C/A]; [Marr:I] |
| Impossible languages in models | GPT-2 small; nine and twelve languages | Shuffles, reversals, hop rules | Shuffles separated; hop gaps small; no systematic cross-language separation | [@kallini2024mission; @ziv2026biasless; @yang2025anything] | [Marr:A] |
| Data-matched generalisation | LSTMs, Transformers on child-sized input | ATB, parasitic gaps, question formation | Fail to acquire; linear rule preferred | [@lan2024large; @yedetore2023poor; @mccoy2020syntax] | [Marr:A] |
| Number units and nesting | LSTM and Transformer LMs; humans | Unit ablation; nested agreement | Ablation drops agreement 87.2% to 54.2%; models below, humans above chance on nesting | [@lakretz2019emergence; @lakretz2021mechanisms; @lakretz2022transformers] | [Marr:A]; [Marr:C] |

## Challenges and responses

- **Language regions in deduction** [@goel2000dissociation; @prado2011brain]. Response:
  language only encodes premises; baselines kept reading; prefrontal patients with intact
  language fail deduction; BA44 inhibition spares deduction [@monti2012logic;
  @reverberi2009cortical; @coetzee2022dissociating] [Marr:A/I]. Status: reply favoured for
  evaluation; conclusion *generation* [@reverberi2007neural] is untested in aphasia.
- **Reasoning that fails in aphasia** [@baldo2010relational; @baldo2005problem;
  @lupyan2013linking]. Response: verbal working memory and inner speech are facilitative
  [@baldo2015impaired]. Status: necessity claim restricted to arithmetic, deduction, belief
  attribution and logic [Marr:A].
- **Dissociation tests use, not competence** [@watumull2024language] [Marr:C]. Status:
  recursion outside language [@martins2015representing; @scheepers2011structural;
  @vandecavey2016domain] suggests a domain-general hierarchical code [Marr:A]; priming
  lacks a large independent replication.
- **Human impossible-language evidence.** Small, adult, one research circle; BA44 also
  responds to non-rigid visuo-spatial rules [@tettamanti2009syntax] [Marr:I]; children's
  errors track input [@ambridge2008structure] [Marr:A]. Responses: the errors are
  unsystematic and bear on the constraint's source, not existence; BA44 fits a
  domain-general, human-specific computation [@hauser2002faculty]. Status: unreplicated;
  no reconciliation with [@musso2003broca] found.
- **Kallini et al. against the argument.** Responses: adjacency confound
  [@hunter2025kallini]; no cross-language separation [@ziv2026biasless]; random languages
  are uninformative [@bowers2026studies]. Kallini and Potts propose
  iterative refinement of architectures [@kallini2026language]. Status: strong form false;
  narrow form untested.
- **Filler–gap and islands acquired** [@wilcox2024using]. Response: ATB and parasitic gaps
  not acquired [@lan2024large]; no counter-reply found. Child-directed pretraining induced a
  hierarchical bias [@mueller2023plant], in tension with [@yedetore2023poor]; no
  symbolic-camp reply recorded. Matched-data successes may not license prior claims
  [@bowers2026successes].
- **LLMs as theories** [@piantadosi2024modern; @ambridge2024large; @futrell2025linguistics].
  Replies: [@fox2024large; @bolhuis2026large; @lidz2026llms; @culbertson2026language];
  rejoinder [@futrell2026fight]. Status: data-matched failures survive the rejoinder; the
  defensible role is proxy neutral learner [@ziv2026large] [Marr:C/A].
- **Minimal-pair re-evaluation** [@hu2024language]. Response: unequal standards
  [@leivada2024reply; @leivada2024evaluating]. Status: neither read-out measures a grammar.
- **Hierarchy inside models.** Response: bounded, one-dependency mechanisms; probing
  critiques [@hewitt2019designing; @maudslay2021syntactic; @ravichander2021probing;
  @sinha2021masked]; structural OOD failure [@yao2022structural; @kim2022uncontrolled;
  @li2023slog], qualified by [@wu2023recogs; @bruns2025exploring] [Marr:A]. Status: two
  readings open, bounded approximation or a different non-recursive solution
  [@pavlick2023symbols; @smolensky2022neurocompositional; @fodor1990connectionism].

## Debates touched

- **Language as instrument of thought versus communication.** Fedorenko, Piantadosi and
  Gibson's view [@fedorenko2024languagea] against biolinguists [@bolhuis2026large;
  @everaert2015structures]. Fodorian theorists accept the dissociation; Merge-based accounts
  must place the generative procedure outside the perisylvian network, for example a
  Universal Generative Faculty [@hauser2017universal]. [Marr:C]
- **Language of thought versus natural language as vehicle.** Kean et al.'s conclusion
  [@kean2026evidence; @fodor1975language] is qualified to a necessity claim; language may
  still help build thought in development. [Marr:A]
- **Domain specificity of recursion.** BA44 for visuo-spatial rules and cross-domain
  priming point to a shared hierarchical code [@tettamanti2009syntax; @hauser2002faculty];
  one operation or several is open. [Marr:A; Marr:I]
- **Nativism and the poverty of the stimulus.** Data-matched failures support the argument
  [@lan2024large; @legate2002empirical; @kam2008bigrams; @berwick2011poverty]. [Marr:A]
- **Classical architecture and implementation.** Whether model mechanisms implement a
  grammar or merely permit systematic behaviour [@fodor1988connectionism;
  @fodor1990connectionism]; causal abstraction could decide [@milliere2026keeping].
  [Marr:A/I]

## Verdicts on the criteria

Discreteness enters only via boundary-versus-gradient and grammaticality-versus-likelihood;
addressable memory is not addressed directly.

| Criterion | Population or system | Verdict | Marr |
|---|---|---|---|
| Discreteness | Humans | Boundary between rule types (acquisition vs non-acquisition); grammaticality distinct from probability [@smith1993learning; @chomsky1957syntactic] | [Marr:C/A]; [Marr:C] |
| | Language models | Gradient of learning speed; preference for frequent ungrammatical strings [@kallini2024mission; @katzir2023large; @leivada2025large] (preprint) | [Marr:C/A] |
| Operations over variables | Aphasic adults | Algebra and calculation procedures intact [@klessinger2007algebra; @varley2005agrammatic] | [Marr:A/I] |
| | Recurrent networks | No unified agreement representation [@mitchell2020priorless] | [Marr:A] |
| | Description-length networks | Exact grammars provably correct for every input [@lan2022minimum] | [Marr:A] |
| Role–filler binding | Language models | Syntax-to-meaning and binding failures [@dentella2024testing; @leivada2023dall; @murphy2025fundamental]; triple binding in simplified ToM stories [@prakash2026language] | [Marr:C]; [Marr:A/I] |
| | Children | Succeed where the image model fails [@leivada2023dall] | [Marr:C] |
| Hierarchical recursion | Adults | Constituent building in the language network; bracket equations survive agrammatism; visual recursion survives verbal interference [@pallier2011cortical; @nelson2017neurophysiological; @varley2005agrammatic; @martins2015representing] | [Marr:I]; [Marr:A/I]; [Marr:A] |
| | Children | Structure-dependent hypotheses [@crain1987structure] | [Marr:C/A] |
| | LSTM and Transformer LMs | Hierarchical information used causally but bounded; below chance on nesting; no recursive mechanism [@lakretz2019emergence; @lakretz2021mechanisms; @lakretz2022transformers] | [Marr:A]; [Marr:C] |
| | Tree-structured models, RNNGs | Hierarchical generalisation; better on structural tests [@mccoy2020syntax; @wilcox2019structural] | [Marr:A] |
| Systematic OOD generalisation | Language models | Very low structural generalisation; 0% on deeper centre embedding [@yao2022structural; @kim2022uncontrolled; @li2023slog]; linear rule from child-sized input [@yedetore2023poor] | [Marr:C]; [Marr:A] |
| | Compositional parser; compiled program | 99.5–100% on deeper embedding; a transformer-expressible solution exists [@li2023slog; @bruns2025exploring] | [Marr:C]; [Marr:A] |
| | Structured belief state | Zero-shot ToM gains and OOD robustness [@sclar2023minding] | [Marr:A] |
| Truth-preserving inference | Adults | Deduction and logic outside the language network; intact in aphasia; generation untested [@monti2009boundaries; @kean2026evidence] | [Marr:I]; [Marr:A/I] |
| | Language models | Fluent text is no evidence of reasoning; functional competence patchy [@mahowald2024dissociating] | [Marr:C] |
| Addressable memory | Language models | Nearest: retrieval of bound triples by reference, single study [@prakash2026language] | [Marr:A/I] |

## Open questions

- Does any architecture show a categorical asymmetry between constituency-offset and
  count-offset marker placement, matched as Hunter specifies, across eight or more diverse
  languages, with complexity and locality controlled?
- Does the Broca's-area signature for possible rules replicate (preregistered, individual
  localisers, n > 40), and is it confined to the language network?
- Does any network without explicit hierarchical bias acquire ATB and parasitic gaps from
  10⁷ to 10⁸ words of child-directed speech?
- Do model errors on centre-embedded or nested agreement recover with extra computation, as
  human performance errors do?
- Can causal abstraction find one number variable across natural and unnatural structures,
  or a mechanism keeping two nested dependencies separate?
- Do the yes-bias and instability survive identical read-outs and repetition protocols for
  humans and models?
- Do severely aphasic people generate valid conclusions, and do relational deficits vanish
  without verbal working-memory demands?
- Does a model predict the language network's selective response to structure beyond
  length, position and static embeddings?
- With unseen content words, are a model's interpretations of novel combinations stable
  and child-like?
