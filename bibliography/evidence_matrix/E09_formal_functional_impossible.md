---
title: "Evidence matrix, E09: Formal versus functional competence and impossible languages"
status: reviewed
date: 2026-12-07
sources: ["10", "20", "15"]
method: LLM-assisted, see workflows/evidence.js; drafted, then adversarially audited (see Audit log)
---

## E09. Formal versus functional competence and impossible languages

This domain asks two questions. Can the competence to get linguistic *form* right be
separated from the symbolic operations used in reasoning? And is a learner's hypothesis
space limited to structure-dependent rules, so that rules stated over linear position or
word counts ("impossible languages") are not acquired as language? The human evidence is
strongest on the first question. In adults, the inferential core of deduction, algebra
and code do not engage the language network (the code evidence is from imaging only, and
the deduction imaging is contested), and severe agrammatism spares structure-dependent
calculation in one lesion study of three patients; the necessity claim for deduction is
weaker, resting on one stimulation study of 15 adults, which its authors call preliminary,
and indirectly on two aphasic patients who succeeded on rule induction and matrix
reasoning but were given no purely deductive task, and relational reasoning is not spared
in general [Marr:I]. None of these necessity results has been independently replicated. On Mahowald et al.'s
framework it follows that fluent output in a language is not by itself evidence of
truth-preserving inference [Marr:C]; that step assumes the human dissociation constrains
what formal competence consists of. The evidence on the second question is weaker. The
human impossible-language studies are few, small, group-level and from one research
circle, and their participants learned most impossible rules to high accuracy, so the
human contrast is one of neural recruitment and processing rather than of learnability.
The evidence from language models (LMs) is mixed: two cross-linguistic
extensions of the same method reach opposite conclusions. The symbolic claim that
survives is narrower than the public "equal facility" claim. The matched contrast between
constituency-based and count-based rules that would test for the human asymmetry has not
been run on any LM, and no such matched human study was located either, so the claim that
LMs lack that asymmetry is untested rather than confirmed.

Marr convention used below. Learnability and generalisation results (what a learner
acquires from given input, measured behaviourally or by perplexity and surprisal) are
tagged C: they characterise the class of grammars a learner attains. A row is tagged A
only where a manipulation bears on the internal representation or mechanism (ablation,
causal intervention, weight analysis, architecture varied with training data held
constant, or a formal proof about the learned network). It is tagged C/A where a contrast
between rules stated over hierarchical structure and rules stated over linear position is
used to infer the representation over which learnable rules are stated. Neural data are
tagged I. Where a row crosses levels, the "What it shows" cell states the linking
inference.

| Paradigm | Citation(s) | Population or system | Manipulation | Result | What it shows about symbols | Criteria | Marr | Strength | Status |
|---|---|---|---|---|---|---|---|---|---|
| E09.1 Individual-subject localisation of the language network and the multiple-demand (MD) network, with lesion follow-up | [@fedorenko2011functional; @fedorenko2012language; @fedorenko2013broad; @woolgar2018fluid]; reviews [@fedorenko2016language; @fedorenko2024languageb] | Healthy adults (fMRI); 80 patients with focal brain lesions | Language regions defined per participant (sentences > nonword lists), then probed with arithmetic, working memory, cognitive control and music; MD voxels probed across demanding tasks; lesion volume weighted by probabilistic MD versus language maps. Individual localisation rules out the group-averaging blur that merges neighbouring regions within Broca's area | Language regions show "little or no response" to arithmetic, working memory, cognitive control and music. The same MD voxels respond across arithmetic, working memory and inhibition, often directly next to language-selective subregions inside Broca's area. MD-weighted, not language-weighted, lesion volume predicts loss of fluid intelligence; the reverse holds for verbal fluency | The system that computes linguistic form is separable, at the implementational level, from the domain-general system recruited by demanding symbolic tasks. Reviews describe the language network as "causally important" for language and as plausibly storing linguistic knowledge, distinct from systems for knowledge and reasoning. Linking inference (I to C): that fluency in form is not evidence of reasoning follows only on the further premise that the human dissociation constrains what formal competence consists of. Most of this imaging comes from one laboratory and its collaborators; convergence from other laboratories comes through E09.2, E09.3 and E09.5 | I | I | A | established |
| E09.2 Code comprehension | [@ivanova2020comprehension; @liu2020computer] | Programmers reading Python; ScratchJr users; expert programmers in a separate laboratory | Code problems versus content-matched sentence problems; code compared, within the same participants, with formal-logic, symbolic-math, executive-control and language localisers. The content match rules out the reading that the language network handles any structured symbolic input | Strong bilateral MD responses to code. The language network responds "weakly or not at all", even when code is structurally similar to natural language. Code comprehension recruits a left fronto-parietal network that overlaps extensively with formal logic, less with math, and little with language, although the laterality of language and of code covaried across individuals | Manipulating an artificial formal symbol system runs outside the language network and shares resources with logical inference. The covarying laterality is a residual link between the two systems that the dissociation does not explain | V, I | I | A | established |
| E09.3 Algebra and advanced mathematics versus natural-language syntax | [@monti2012thought; @amalric2016origins; @amalric2019distinct]; [@moreno2025languages] (preprint) | Healthy adults; professional mathematicians; adults and adolescents (preprint) | Algebraic versus natural-language syntax in a double-dissociation design; mathematical versus non-mathematical statements, with the syntactic complexity of the statements tracked | Algebraic syntax recruits bilateral parietal regions and language syntax the language substrate (double dissociation). Mathematical statements activate a bilateral frontal, intraparietal and ventrolateral temporal network that spares language areas; language areas track only parsing complexity. The preprint reports distinct amodal networks for syntax and semantics, mathematical knowledge, geometry versus arithmetic, and social knowledge, replicated in adolescents | Hierarchical, rule-governed symbol manipulation in mathematics is computed by a network distinct from natural-language syntax. The inference to distinct procedures (Marr:A) assumes that separate networks carry separate formats. That is the weakest step, because separate networks could realise isomorphic formats; cross-domain structural priming between bracketed arithmetic and relative-clause attachment [@scheepers2011structural] has been read as evidence for a shared structural code, though a large-sample replication found no arithmetic-to-language priming [@tooley2026lack] (domain E06). The preprint does not contribute to the rating | V, H | I | A | established |
| E09.4 Agrammatic aphasia and structure-dependent calculation | [@varley2005agrammatic; @klessinger2007algebra; @varley2000evidence] | 3 men with large left perisylvian lesions and severe agrammatism; 1 man (SO) with severe aphasia; 1 patient with severe agrammatic aphasia | Loss of grammar; calculation requiring recursion and structure dependence (bracket equations); algebraic equivalence and transformation with numeric and abstract symbols (e.g. 8-(3-5)+3 versus b-(a-c)+a); causal reasoning and theory of mind | All basic calculation procedures intact, including bracket equations. SO judged, transformed and simplified algebraic expressions with similar success for numerals and letters. Causal reasoning and theory of mind preserved | Recursive, structure-dependent operations over variables do not depend on intact grammar in adults. Linking inference: a lesion dissociation (I) is taken as evidence for separate procedures (A). A single dissociation is enough for this non-necessity claim if the language loss is representational. The dissociation concerns adult processing; it does not show that the procedures were acquired without language. Five patients, one laboratory | V, H | A/I | B | single study (three patients), with one further algebra case from the same laboratory; not independently replicated |
| E09.5 Deductive reasoning without the language network | [@monti2009boundaries; @coetzee2022dissociating; @kean2026evidence] | Healthy adults (fMRI; 15 under continuous theta-burst stimulation, cTBS; 29 adults with individual localisers); two men with severe agrammatic aphasia and 40 age-matched controls | Logical (sentential-connective) versus linguistic inferences; cTBS inhibition of left BA44 and of left medial BA8; individual language localisers during syllogism, matrix-reasoning and rule-induction difficulty; rule induction and matrix reasoning in severe aphasia (no purely deductive task given) | Logical inference recruits core deduction regions (BA 10p, 8m) and linguistic inference perisylvian regions; both recruit shared frontoparietal support regions. In 15 adults, cTBS of left BA44 impaired linguistic but not deductive reasoning, and cTBS of left medial BA8 lowered deductive performance, but not significantly; the authors call this "preliminary causal evidence" and say that verifying it needs a larger sample. In individual-localiser fMRI the language network did not respond to deductive (syllogism) or matrix-reasoning difficulty and responded weakly but reliably to rule induction; induction recruited the MD network, and the syllogism contrast engaged neither network but frontal and parietal regions found by a whole-brain search. Two men with severe agrammatic aphasia performed like controls on rule induction and above age norms on matrix reasoning; the syllogism task, being verbal, was not given to them | The evaluation of deductive inferences does not require the language network, on weaker evidence than structure-dependent calculation or reorientation. This is a necessity claim, and only disruption tests it: the stimulation study is the one direct test, in 15 adults with one region of the network inhibited, and its authors call it preliminary; the imaging nulls bear on engagement, not necessity, and are contested; and the aphasia data are indirect for deduction, because the patients' only task with a deductive component, matrix reasoning, also taxes induction and visual pattern analysis, and the authors call for "nonverbal versions of purely deductive tasks". The frontal-lesion data cited by Monti and Osherson show only that language is not sufficient for deduction (E09.7). The positive claim that deduction runs in frontomedial "core" regions is less secure, because the BA8 effect was not significant and a meta-analysis did not find those regions consistently activated (E09.7). The step to "the language of thought is not natural language" (Marr:A) needs further linking premises (locus, null result, selectivity, format individuation), and format individuation is the weakest of them. Neither generating conclusions from premises nor any purely deductive task has been tested in aphasia. Imaging of deduction is contested (E09.7); the B rates the necessity claim for the inferential core as decisive only under stated assumptions: one small stimulation study, which its authors call preliminary, bears on the network only if inhibiting BA44 removes the language network's contribution, and the two-patient support is indirect: not A, because neither line has been replicated and no lesion study has given a purely deductive task; not C, because no disruption study contradicts it and the contest concerns imaging of engagement (E09.7) | I | I | B | single study (necessity: one stimulation study of 15 adults, with indirect two-patient lesion support; non-engagement found in two laboratories but contested, E09.7) |
| E09.6 Non-verbal event semantics | [@ivanova2021language] | Healthy adults (fMRI); two individuals with global aphasia | Semantic plausibility judgements on sentences and line drawings depicting simple agent–patient interactions, against a difficult perceptual control task; sentence–picture matching in the two individuals with aphasia | The language network responds robustly during the semantic task on pictures as well as sentences (more strongly for sentences). Yet both individuals with global aphasia judged the plausibility of pictured agent–patient events close to control level while severely impaired at sentence–picture matching | Activation of the network does not show that it is necessary ("recruited but not required"). Linking inference (I to A): preserved plausibility judgements after massive perisylvian damage show that combinatorial, event-level representations of who did what to whom can be built from non-verbal input without the language network. Two patients only | RF | A/I | B | single study |
| E09.7 Counter-evidence: language regions in deduction and relational reasoning | [@goel2000dissociation; @reverberi2007neural; @reverberi2010conditional; @prado2011brain; @wang2020deductive; @baldo2010relational; @baldo2005problem] | Healthy adults (fMRI); meta-analyses of 28 studies (382 participants) and of 38 articles; 107 left-hemisphere stroke patients | Content-laden versus content-free syllogisms; generating conclusions from propositional premises; integrating conditional and syllogistic premises; multilevel kernel-density and coordinate-based meta-analyses; lesion mapping of relational items in Raven's matrices | Content-based reasoning recruits a left temporal system. Conclusion generation engages left BA44/6 and BA40. BA44/45 is more active when syllogistic premises are encoded for reasoning than for recall, which the authors read as formal or linguistic representation. The first meta-analysis finds a left frontoparietal network including left IFG but not Monti's core regions; the authors call this "more consistent with Goel's account" and concede it cannot give "definitive evidence". The second finds left IPL, middle frontal, medial BA8, IFG (BA45/46), caudate and insula, read as stages beginning with decoding of linguistic information. In aphasia, relational Raven's items are disproportionately impaired, linked to left temporal and inferior parietal lesions, and card sorting is impaired | Language-related regions take part in some deduction (content-laden arguments, conclusion generation, some argument types) and in relational reasoning. This limits E09.5 to the core of inference evaluation: the necessity claim holds on convergent but thin evidence, not independently replicated, for reorientation and structure-dependent calculation, more weakly for formal deduction, and only as single-case or single-study extensions for belief attribution, event semantics, algebra and visual recursion, not for reasoning in general or exact-fact retrieval, and the verbal-working-memory or inner-speech account of the relational deficit is the authors' suggestion, not a tested account. The imaging is group-level, so IFG activation cannot be assigned to language-selective rather than neighbouring MD subregions (E09.1); the lesion result is the stronger challenge | I | I | C | contested |
| E09.8 Learning an invented language with impossible rules (Epun) | [@smith1993learning] | A polyglot savant ("Christopher") and a small control group | An invented language mixing possible rules, structure-dependent but unattested rules, and structure-independent (word-counting) rules | Structure-independent rules "proved impossible for everyone", which holds clearly only for the word-counting emphatic rule: on an impossible agreement rule that the abstract also classes as structure-independent, Christopher and one of the four controls were correct. The controls, but not Christopher at first, managed the structure-dependent impossible rules, which the authors attribute to general problem solving; Christopher "made some progress after prolonged exposure". The authors call their predictions "partially confirmed" and say the controls were too few for statistical comparison. The common retelling, that controls solved the counting rules as puzzles, is not supported [corrected by verifier] | Rules stated over linear counts were not acquired, while structure-dependent rules were learnable. Linking inference (C to A): the contrast between rule types identifies the representation over which learnable rules are stated. Rated C: the counting rules defeated even controls who solved other impossible rules by general problem solving, which fits a domain-general difficulty with counting as well as a language-specific boundary; the design is a single case with a small control group; and the quotations were checked only against a retyped 2001 transcription without the journal's pagination, the publisher's text being closed | H | C/A | C | single study |
| E09.9 Possible versus impossible rule learning in fMRI | [@tettamanti2002neural; @musso2003broca] | 14 healthy adults; German native speakers (8 analysed in each of two studies) | Learning rules that respect hierarchical structure versus "unreal" rules that refer to linear word position (rigid distances), with the same lexicon (Italian or Japanese words in Musso et al.) | Grammatical rules activate a left-hemisphere network including Broca's area, and higher proficiency raises Broca's activation for grammatical rules only. Activation in Broca's area rises over time only while real rules are acquired, whichever language supplies them. Musso's unreal rules were negation after the third word and question formation by reversing the whole string (Italian and Japanese), an indefinite article agreeing with the last noun of the phrase (Italian) and a past-tense suffix on the second word counting from the right (Japanese), so three of the six are count-based (the two negation rules and the Japanese past tense); they were learned to equally high accuracy (91.6% to 94%), with slower responses than real rules | A neural signature that separates structure-dependent from linear-position rules: selective recruitment of Broca's area over learning. Caveats: two small adult studies from one research circle; group-level analyses without individual language localisers, so the Broca's-area effect cannot be assigned to language-selective rather than neighbouring MD subregions (the argument applied to E09.7 applies here too). Because the unreal rules were learned, the boundary appears in neural recruitment and speed, not in learnability, and not every unreal rule is count-based | H | I | B | replicated with caveats |
| E09.10 Rigid versus non-rigid rules outside language | [@tettamanti2009syntax] | 16 native Italian speakers | Rigid (fixed-distance) versus non-rigid (relative-position) sequence rules in visuo-spatial material, compared with the same contrast in the group's earlier linguistic experiment | Acquiring non-rigid but not rigid "syntax" activated left BA44 in the visuo-spatial domain, as in the linguistic one; the authors conclude that "one single 'grammar without words' serves different higher cognitive functions" | Supports a structure-sensitive computation, but weakens the claim that the possible/impossible boundary is specifically linguistic. The cross-domain comparison is across experiments, and the analysis is group-level | H | I | B | single study |
| E09.11 Structure over surface order in artificial-language learning | [@culbertson2014language] | English-speaking adults | Noun-phrase input, impoverished, equally consistent with a grammar that preserves English linear order and one that preserves English abstract structure | Learners "overwhelmingly favor structural similarity over preservation of superficial order" | A learning bias toward hierarchical structure (an isomorphic mapping from meaning to form) over surface strings. Linking inference: a choice between grammars that generate the same strings reveals the structure learners assign (C to A) | H | C/A | B | single study |
| E09.12 Agreement in unnatural structures without linguistic priors | [@mitchell2020priorless] | LSTM language models without linguistic priors | Number-agreement learning in English versus unnatural structures found in no natural language (e.g. partially reversed), with analysis of the trained weights | Agreement learned as effectively in unnatural as in natural structures. Weight analysis shows "a lack of a unified concept of number agreement", with substantial overlap between the weights for natural and unnatural structures | A learner without structural priors lacks the human possible/impossible boundary for this construction, and its agreement success does not rest on a single, discrete number feature. Linking inference (C to A): the weight analysis bears on the internal basis. The behavioural result converges with later GPT-2 studies in which reversal languages were learned almost as easily as English, or more easily (E09.13, E09.14); the weight analysis is a single study | D, H | C/A | B | replicated with caveats |
| E09.13 Impossible-language learnability in GPT-2 (Kallini et al.) | [@kallini2024mission]; critique [@hunter2025kallini; @milway2024modern] (the latter a non-peer-reviewed manuscript); replies [@kallini2026language; @futrell2026fight] | GPT-2 small trained from scratch on perturbed versions of the roughly 100M-word BabyLM corpus | Perturbed English: random and deterministic shuffles, local and even–odd shuffles, partial and full reversals, and count-based "hop" rules that place an agreement marker 4 tokens or 4 words after the verb; measured by perplexity, targeted surprisal and interchange interventions | Impossible languages were learned less efficiently than English. Perplexity separated the shuffles most clearly. For hop rules, perplexity differences were small, but surprisal tests and interchange interventions showed the natural (NoHop) rule learned earlier and more robustly | Counter-evidence to the claim of "equal facility": GPT-2's learning biases partly favour attested over some impossible languages. Linking inference (C to A): the interchange interventions bear on how the agreement marker is computed. Hunter shows that the decisive WordHop versus NoHop contrast confounds count-based with non-adjacent dependency, so the constituency-versus-count asymmetry remains untested. His test is an asymmetry between matched constituency-based and count-based non-adjacent dependencies with other factors controlled, not a categorical gap: he grants that a learner, human or LLM, may show some success with count-based rules and specifies no metric and no cross-language or neural measure (the categorical element belongs to his hypothesis about the faculty); measurement across languages and control of complexity and randomness come from other authors (E09.14; Bowers and Mitchell, see Contested). Milway argues that impossibility is a difference of kind, not degree, so the degree-based results are inconclusive; Kallini's group and co-authors defend gradient notions of learning, noting that Musso's participants learned unreal rules to similar accuracy | H | C/A | C | contested |
| E09.14 Cross-linguistic extension of the Kallini method (null) | [@ziv2026biasless] | GPT-2 trained on 9 languages (Danish, English, Finnish, French, German, Greek, Hebrew, Italian, Russian) | 6 impossible perturbations per language (54 language–perturbation pairs); variance across languages compared with variance between each language's possible and impossible variants | 28 of 54 pairs in the expected direction (two-sided binomial p = 0.892). Learnability varied more across languages than between possible and impossible variants. The impossible variant was learned more easily for English and Italian full reversal and for most SWITCH perturbations | On the authors' reading, "GPT-2 provides no systematic separation between the possible and the impossible", so the Kallini asymmetry does not generalise. Rated C because a 12-language study with the same model reaches the opposite headline conclusion (E09.15): the cross-linguistic evidence is mixed | H | C | C | contested |
| E09.15 Typological plausibility and LM learnability | [@yang2025anything; @xu2026language] | GPT-2 small on 12 languages from 4 families; LMs on counterfactual English and Japanese | Impossible perturbations of attested languages; attested versus unattested noun-phrase orders (Greenberg's Universal 20); naturalistic word-order counterfactuals of varying typological plausibility | GPT-2 "can largely distinguish" attested languages from impossible counterparts but "does not achieve perfect separation". Perplexity does not separate attested from unattested noun-phrase orders, though a generalisation test does. Subtly implausible orders are learned more slowly but "eventually reach similar performance on some metrics" | Mixed: LM learning biases show some human-like preferences, "weaker than those found in human learners", and the 12-language result conflicts with the 9-language null of E09.14. Typologically implausible is not humanly impossible, because some typological tendencies have domain-general or functional sources | H | C | C | contested |
| E09.16 Grammatical sensitivity and generation in models trained on impossible English | [@janarthan2026transformers] | GPT-2-style transformers trained on impossible variants of English | BLiMP minimal pairs and free generation at increasing lengths; degradation related to the training language's 4-local entropy | Grammatical sensitivity (BLiMP) degraded only gradually, mediated by information locality, and non-local tasks degraded no faster than local ones. Generation failed markedly at longer lengths. The authors propose generative deficiency and transmission failure as the link between model behaviour and non-attestation | On this matrix's reading (not the authors' claim), the models' graded preferences track a domain-general locality measure rather than structure dependence. The authors' alternative places impossibility in generation and transmission rather than in learnability | H | C | C | single study |
| E09.17 Scale and reversal | [@jia2026scaling; @luo2024beyond] (both preprints) | Pretrained Llama 3.2 and Qwen 2.5 (up to 14B) versus GPT-2 (117M); LLMs trained on forward versus backward scientific text | Fine-tuning on Kallini-style impossible languages; training on reversed text, then testing on a neuroscience benchmark | The perplexity gap narrowed with scale to about 1–3% for reverse and hop languages at 14B, whereas GPT-2 degraded markedly; gaps for shuffle languages persisted (about 10–40% at 14B). Backward-trained models performed as well as forward-trained ones | Larger models narrow the possible/impossible gap rather than sharpening it, the opposite of a human-like boundary. Confound: the large models were pretrained on natural language before fine-tuning. Preprints, not yet peer-reviewed | H | C | C | single study |
| E09.18 Poverty of the stimulus for parasitic gaps and across-the-board movement | [@lan2024large; @katzir2023large] | The networks of Wilcox et al. (E09.19) and others trained on corpora roughly the size of children's input; ChatGPT/GPT-4 and four earlier LLMs | Tests of parasitic gaps and across-the-board (ATB) movement after training on child-sized input; training data artificially enriched with these constructions | Networks "do not succeed in acquiring or even adequately approximating wh-movement" from child-sized input; one model improved considerably with enriched data. ChatGPT/GPT-4 violated the ATB constraint in exchanges dated 19 April 2023 (anecdotal, not a controlled test), and four LLMs failed it in earlier tests | Generic learners do not reach children's generalisations about filler–gap dependencies from child-sized data. Enrichment-dependence supports the argument from the poverty of the stimulus (the authors say "albeit tentatively"). No published rejoinder was found | H, RF, S | C | B | single study |
| E09.19 Counter-evidence: filler–gap dependencies and islands learned by LMs | [@wilcox2024using]; general claim [@mahowald2024dissociating] | Autoregressive neural LMs, the smallest trained on about 90 million tokens of adult-directed text (about eight years of a child's input on the authors' estimate) | Surprisal-based factorial tests of filler–gap contingency, unboundedness and island constraints | Models acquire filler–gap contingency, unboundedness and island constraints | A subsymbolic success on a test the symbolic camp proposed. The authors take it as evidence against the poverty-of-stimulus argument "for this particular structure", not in general; Mahowald et al. state more broadly that LLMs "have already overturned claims about the fundamental impossibility of acquiring certain linguistic knowledge—including hierarchical structure and abstract categories". The input was not child-directed. Rated C because the evidence is mixed: the same networks fail on parasitic gaps and ATB movement (E09.18), and islands are the hardest BLiMP paradigms for LMs (E09.23). The island result itself has not been re-tested or rebutted | H, RF | C | C | contested |
| E09.20 Question formation from child-directed speech | [@yedetore2023poor]; contrary result [@mueller2023plant] | LSTMs and Transformers trained on CHILDES child-directed speech; encoder–decoder Transformers pretrained on child-directed speech, web text or Wikipedia (Mueller & Linzen) | Training input similar in quantity and content to children's; English yes/no question formation tests hierarchical versus linear generalisation; corpus genre and size, and model depth and width, varied | The CHILDES-trained LSTMs and Transformers captured surface statistics well but generalised "in a way more consistent with an incorrect linear rule than the correct hierarchical rule". In the second study, T5-style Transformers pretrained on 5 million words of English CHILDES ("a developmentally plausible amount of data", below the first study's 8.5 million words), then fine-tuned on ambiguous examples, preferred the hierarchical rule on a majority of question-formation items (0.73 for the best, 8-layer model; 0.49 for a 2-layer one), where web text needed 100 million words to reach "well over 50%"; passivisation reached 0.99, but every corpus was near ceiling from 10 million words; depth mattered more than width | For the architectures tested, child-sized input plus generic sequence-processing biases did not yield structure dependence; the authors conclude that human-like generalisation "requires stronger biases". Rated C because the second study, from an overlapping group, with a child-sized amount of child-directed speech, concludes that in cognitively plausible acquisition settings LMs "may be more data-efficient than previously thought"; its preference is a majority, not consistent, and follows task fine-tuning children do not receive, so the two child-scale studies point in opposite directions (linking inference: generalisation on ambiguous items (C) taken as the learned bias (A); no representation examined) | H, S | C | C | contested |
| E09.21 Built-in tree structure as the source of hierarchical generalisation | [@mccoy2020syntax; @wilcox2019structural]; qualified by [@mueller2023plant] | Sequence-to-sequence networks (nine recurrent-unit and attention combinations) versus tree-based models; recurrent neural network grammars (RNNGs) versus LSTMs; encoder–decoder Transformers | Architecture varied with training data held constant; question formation and tense reinflection; NPI licensing, filler–gap dependencies and islands; pretraining data and model depth varied (Mueller & Linzen) | A tree-structured architecture was "the only factor that consistently contributed a hierarchical bias" across both tasks, though a GRU with location-based attention and an SRN with content-based attention chose the hierarchical rule on question formation. With the same training data, RNNGs beat LSTMs on NPI licensing and filler–gap dependencies and learned many island constraints. Depth matters more than width, and pretraining T5-style models on 5 million words of child-directed speech induces a majority hierarchical preference on question formation (0.73) where web text needed 100 million words; on passivisation every corpus was near ceiling | Building hierarchical structure into the learner is the most dependable route to structure-dependent generalisation. Some non-tree configurations and data choices also induce a hierarchical bias, so the bias does not require explicit trees. Linking inference (C to A): because architecture is varied with training data held constant, the difference in generalisation is attributed to the architecture's representational bias | H, S | C/A | B | replicated with caveats |
| E09.22 Networks trained by minimum description length (MDL) | [@lan2022minimum; @katzir2023large] | Recurrent networks trained to minimise description length | An MDL objective instead of standard gradient training, on aⁿbⁿ, aⁿbⁿcⁿ, aⁿb²ⁿ, aⁿbᵐcⁿ⁺ᵐ and addition | The networks master these patterns, "often" with 100% accuracy, with formal proofs that the accuracy holds for every input. Katzir contrasts gradient-trained systems, including ChatGPT's failure (in an informal exchange) to notice the matched counts in aⁿbᵐcⁿdᵐ strings | An existence proof that a learning criterion corresponding to rational theory choice yields exact, inspectable grammars that generalise to all inputs (MDL is an information-theoretic measure). The proofs concern the learned network itself, hence A | V, H, S | A | B | single study |
| E09.23 Minimal-pair benchmarks of LM syntax | [@warstadt2020blimp; @marvin2018targeted; @hu2020systematic]; framework [@mahowald2024dissociating] | 5-gram, LSTM, Transformer-XL, GPT-2 (BLiMP); LSTM LMs with and without CCG supertagging; 20 combinations of model type and data size (SyntaxGym) | 67 BLiMP paradigms × 1,000 minimal pairs (96.4% human agreement); targeted agreement, reflexive and NPI pairs; 34 SyntaxGym test suites with training data of 1M–40M words | BLiMP overall: humans 88.6%, GPT-2 83.0%, LSTM 69.8%, Transformer-XL 69.6%, 5-gram 61.2%. Islands were hardest; NPIs and quantifiers were hard. The authors' log-linear extrapolation, for the LSTM and Transformer-XL only, puts human-level island and NPI performance at well over 10^20 tokens. LSTM LMs did poorly on many targeted constructions, and a large gap remained after supertagging. Architecture mattered more than data size for the corpora tested, and perplexity dissociated from syntactic generalisation | Substantial but incomplete structure sensitivity at Marr:C, replicated across three benchmarks from three groups. This is the basis of the claim that LLMs have "substantial formal linguistic competence, at least in English". Failures concentrate on islands and NPI licensing, and string likelihood dissociates from syntactic generalisation | H | C | B | replicated with caveats |
| E09.24 Long-distance agreement, including in nonsense sentences | [@linzen2016assessing; @gulordava2018colorless] | LSTMs with explicit number supervision or a language-model objective; RNN LMs in Italian, English, Hebrew and Russian | Subject–verb agreement across intervening material; nonsensical ("colorless green") sentences that remove semantic cues | High agreement accuracy only with explicit grammatical supervision; errors rose when sequential and structural cues conflicted and rose sharply under a plain language-model objective. RNN LMs made reliable long-distance agreement predictions even in nonsense sentences in four languages | A subsymbolic success on a hierarchical-agreement test, which its authors read as "deeper grammatical competence". Rated C because results are mixed across studies (the plain language-model objective failed in Linzen et al., and LSTM LMs did poorly on many targeted constructions in E09.23), and because the A-level reading is open to overlapping heuristics without a unified feature (E09.12) | D, H | C | C | contested |
| E09.25 Grammaticality judgements: prompted answers versus string probabilities | [@dentella2023systematic; @hu2024language]; replies [@leivada2024reply; @leivada2024evaluating; @leivada2025large] | GPT-3 (text-davinci-002 and -003) and ChatGPT; LMs scored on the same items by string probability | Prompted judgements on 8 phenomena (plural attraction, anaphora, centre embedding, comparatives, intrusive resumption, NPIs, adjective order, adverb order), 10 sentences × 10 repetitions (2,400 judgements); the same 80 sentences re-scored by comparing string probabilities within minimal pairs | Prompted read-out: above chance but variable on grammatical items, below chance on ungrammatical items, a yes-bias, unstable answers, no benefit from repetition. Probability read-out: high overall accuracy, capturing fine-grained variation in human judgements | The verdict depends on the read-out, and neither read-out directly measures a grammar. Reply: evaluating models by standards not applied to humans overestimates them, and in a preprint across 8 models string probabilities did "not reveal a unique surprisal signature for ungrammatical prompts" (semantically odd items drew higher surprisal) | H | C | C | contested |
| E09.26 Counter-evidence: LLM predictions of acceptability ratings | [@ambridge2024large]; reply [@fox2024large] | text-davinci-002 | Model predictions of human acceptability ratings for verb argument-structure alternations | Predictions correlate with human ratings at r ≈ 0.9; the authors claim that LLMs "themselves constitute theories of language acquisition and representation" | A subsymbolic system tracks graded acceptability for argument structure. Fox & Katzir give "methodological and empirical reasons to reject this suggestion out of hand" | RF | C | C | contested |
| E09.27 Comprehension of simple constructions | [@dentella2024testing] | 7 LLMs; 400 human participants (26,680 data points) | Comprehension questions about short texts with high-frequency constructions, asked repeatedly, with one-word or open-length replies | LLMs at chance as a group. Individually, three (Falcon, Llama2 and ChatGPT-4, the best at a mean of 0.83) were above chance and one (Bard) below. Answers wavered across repetitions, errors were "distinctly non-human", and humans outperformed the models | Unstable mapping from form to meaning on simple constructions in the seven prompted 2023–24 models tested; the group-level "chance" figure averages very different models. The authors suggest the deficit "may be due to" the lack of a compositional operator; this is an untested hypothesis about the algorithm (A). No published reply was found | RF, H | C | B | single study |
| E09.28 Syntax-to-image mapping | [@leivada2023dalle] | DALL·E 2 (text-to-image) | Prompts testing 10 phenomena: binding and coreference, passives, structural ambiguity, negation, compositionality and word order, quantification, double objects, coordination, ellipsis, comparatives | "Fails to accurately represent inferred meanings, performing at or near chance" | In DALL·E 2, syntactic structure, including who does what to whom, is not reliably mapped onto depicted meaning. The test concerns one text-to-image system and bears only indirectly on the formal competence of LMs | RF, H | C | B | single study |
| E09.29 Phrase structure, multiple parses and "Escher sentences" | [@murphy2025fundamental] | o3-mini-high | Generalising phrase-structure rules; comparatives with semantically illegal cardinality comparisons; rating and explaining acceptability; instructions to produce semantic versus syntactic violations | Passed some tests that linear, surface statistics can solve. Failed to generalise basic phrase-structure rules, failed on Escher sentences, misrated and misexplained acceptability, and could not tell semantic from syntactic violation instructions apart. Appeared "incapable of representing multiple parses" | In the one model tested, failures concentrate where hierarchical structure, rather than linear order, is required | H | C | B | single study |
| E09.30 Number units and nested agreement | [@lakretz2019emergence; @lakretz2021mechanisms; @lakretz2022transformers]; challenge [@lampinen2024can]; reply [@dentella2025language]; later test [@zhang2026humanlike] (preprint) | An LSTM language model (ablation); an Italian LSTM LM and human participants; Transformer LMs; Chinchilla 70B; 12 open-weight models and 42 English-speaking adults (preprint) | Single-unit ablation; nested constructions with short- versus long-range embedded dependencies; the long-range dependency lengthened by three words | Ablating either of two long-range number units (one at a time) brought agreement in incongruent conditions to near chance (e.g. 87.2% to 54.2%), and a separate syntax unit gates them. On nested constructions, the LSTM fell below chance on the embedded long-range dependency, where humans stayed above chance (marginally, p = 0.028). Transformers were near-perfect on short embedded dependencies; when three words lengthened the embedded dependency, causal models fell below chance in one incongruent condition and masked models in both, all staying above chance on the main dependency (behavioural only: no transformer mechanism was examined). On the same stimuli, Chinchilla 70B was also below chance zero-shot in two conditions, but with two-shot or eight-shot prompts it beat the human error rates in every condition, and a reanalysis put the humans near chance on first encounter (humans were tested in Italian and flagged violations; models were tested in English and chose a verb form); no mechanism is reported for it. A later preprint tested 12 open-weight models and 42 online participants in English at total depths of 1 to 10: zero-shot, most models were below chance at most intermediate depths, especially beyond depth three, while humans were above chance at 56 of 65 positions (mean accuracy 0.67, against 0.59 for the best model); Lampinen's own eight-shot prompt raised accuracy in all but one model, but the drop at intermediate depths persisted and the two best models reached parity with humans, not superiority; GPT-2 small fine-tuned on depths 1 to 5 generalised only weakly to depths 6 and 7 | The networks' agreement mechanism is sparse and holds one long-range dependency, so it does not implement recursive structure-building. Linking inference: the LSTMs' systematic below-chance behaviour (C) was predicted from the mechanism, which was identified post hoc by ablation (A), and the Transformer failure is evidence at the computational level only; the prediction is a test of that mechanism, not prior specification of it. Rated B: one group, and the human comparison is marginal. The prompted Chinchilla 70B result counts against the human–model contrast for that model; Dentella et al. reply in general terms that prompting may not give a fair comparison, and no reply from Lakretz's group was found. The preprint (not peer reviewed; no reply yet) limits both sides: the zero-shot below-chance pattern at intermediate depths recurs in most of 12 models, and prompting brings the best to parity with humans, not beyond, so neither failure nor superiority holds without naming the model, the prompt and the depth, and weak transfer to untrained depths gives no evidence of a depth-unbounded procedure | H, D | C/A | B | replicated with caveats (LSTM mechanism and prediction; the Transformer contrast depends on model, prompt and depth, and the latest test is a preprint) |
| E09.31 Structural probes and the critiques of probing | [@hewitt2019structural; @manning2020emergent; @tenney2019bert; @diegosimon2024polar]; critiques [@hewitt2019designing; @maudslay2021syntactic; @ravichander2021probing; @sinha2021masked; @elazar2021amnesic; @belinkov2022probing] | ELMo, BERT, GPT and RoBERTa representations | Linear probes for tree distance and depth; layer-wise probing of a pipeline of linguistic tasks; a probe for relation type and direction; control tasks with random labels; Jabberwocky (grammatical but meaningless) test sentences; properties planted as random noise; pretraining on shuffled word order; amnesic removal of a property | Under a linear map, squared distance and norm approximate parse-tree distance and depth, and do not in baselines; BERT's layers encode part of speech, parsing, named entities, semantic roles and coreference in roughly the order of the classical pipeline; the polar probe nearly doubles performance on relation type and direction. Critiques: popular probes are not selective. On Jabberwocky input one probe lost 15.4 UUAS points on average, and the probes' lead over baselines shrank (e.g. by 53% for BERT with one probe), though in most cases they still beat the baselines. Properties are encoded even when they are random noise. Shuffled-order models do surprisingly well on some parametric probes but markedly worse on non-parametric ones. High probe accuracy does not show that the model uses the property | Tree geometry can be decoded from LM representations (subsymbolic counter-evidence), but decodable is not the same as used, and probes do not fully isolate syntax. Causal tests carry the weight (E09.32) | H | A | C | contested |
| E09.32 Causal interventions on syntactic information | [@ravfogel2021counterfactual; @finlayson2021causal] | BERT variants; pretrained transformer LMs | AlterRep counterfactually alters whether a word is encoded as inside a relative clause; causal-mediation analysis of agreement | BERT variants "use RC boundary information during word prediction in a manner that is consistent with the rules of English grammar". Two distinct agreement mechanisms operate, depending on syntactic structure; larger models do not necessarily learn stronger syntactic preferences | Subsymbolic counter-evidence: hierarchical information is causally used, not merely decodable. But the mechanisms found are specific to constructions, and no intervention study has shown a recursive mechanism that handles two or more nested long-range dependencies | H | A | B | replicated with caveats |
| E09.33 Form versus meaning | [@bender2020climbing; @merrill2021provable]; challenges [@piantadosi2022meaning; @sogaard2023grounding; @coelhomollo2026vector] | The "octopus" thought experiment; formal analysis of ungrounded learners | Training on form only; access to "assertions" (textual cues to semantic equivalence) in languages where the same expression can take different values in different contexts | A system trained only on form "has a priori no way to learn meaning". For context-dependent languages, emulating meaning "can become uncomputable", and assertions "do not provide sufficient signal to fully emulate semantic representations" | Under its stated assumptions, string-level training does not fix meaning; the formal result is decisive only under those assumptions. Challengers argue that meaning can come from conceptual role (preprint), from co-occurrence structure stable across languages and modalities, or from referential grounding that meets teleosemantic conditions | RF, I | C | B | single study |
| E09.34 Counter-evidence and its re-analysis: brain scores for LMs | [@schrimpf2021neural]; re-analysis [@feghhi2024large] (preprint) | Transformer LMs (GPT2-XL) compared with fMRI (Pereira, Blank) and ECoG (Fedorenko) datasets | Re-analysis of the same three datasets with shuffled versus contiguous train–test splits and simple confound features (temporal autocorrelation; sentence length and position; static word embeddings) | Target claim: transformers predict "nearly 100%" of explainable neural variance. Re-analysis: under shuffled splits, a temporal-autocorrelation feature outperforms GPT2-XL. With contiguous splits, sentence length, position and static embeddings largely explain its score on Pereira, word position explains most of it on Fedorenko, and Blank is predicted at chance | High brain scores do not show shared computation. On this matrix's reading, a model of linguistic competence should instead predict selective neural signatures of structure (e.g. Broca's response to possible rules only, E09.9), which no LM study has tested. The re-analysis is a preprint | H | I | C | contested |

### Contested and counter-evidence rows

- **E09.1 (A, with a challenge noted).** Drijvers, Small and Skipper argue that language
  is widely distributed in the brain and that the localised network is not a natural kind
  [@drijvers2025language] (correspondence, non-peer-reviewed). Fedorenko, Ivanova and
  Regev reply in defence of a core, selective network [@fedorenko2025reply]. The
  challenge bears on how cleanly formal competence can be localised, not on the
  selectivity results themselves.
- **E09.5 (B, narrow claim; A before round 2).** The B rating covers only the
  non-necessity of the language network for evaluating deductive inferences. The positive
  claim that deduction runs in frontomedial "core" regions is weaker still: the BA8
  stimulation effect was not significant [@coetzee2022dissociating], and a meta-analysis
  did not find those regions consistently activated [@prado2011brain]. Common statement:
  imaging of deduction is contested. The frontal-lesion study shows that language is not
  sufficient for deduction (patients with preserved language impaired) and is not a test
  of deduction without language [@reverberi2009cortical; @monti2012logic] [Marr:A/I;
  linking inference: impaired deduction with spared language (I) shows non-sufficiency
  (A); only spared deduction with impaired or blocked language bears on necessity]. The
  necessity claim for the inferential core rests on one stimulation study, in which
  inhibiting BA44 in 15 healthy adults spared deduction and which its authors call
  "preliminary causal evidence" [@coetzee2022dissociating], and indirectly on two aphasic
  patients given no purely deductive task [@kean2026evidence]; imaging bears on
  engagement, not necessity; neither line has been independently replicated, and the
  claim is weaker than for reorientation and structure-dependent calculation, which are
  themselves convergent but thin. B, not A or C, for the reasons in the row. *Response (Kean et al.):* profound aphasia is rare, so evidence from "a
  handful of participants" is "precious and important", and milder cases might rely on
  residual language network [@kean2026evidence].
- **E09.7 (C, counter-evidence to E09.5).** Imaging places left IFG in content-laden
  deduction, conclusion generation and categorical arguments [@goel2000dissociation;
  @reverberi2007neural; @reverberi2010conditional; @prado2011brain; @wang2020deductive].
  Aphasia predicts impairment on relational reasoning [@baldo2010relational].
  *Response:* Monti and Osherson confine language to encoding verbal premises. They
  attribute the IFG effects to baselines that do not remove reading, and they cite
  prefrontal patients with preserved language who fail elementary deductions, so language
  is not sufficient for deduction [@monti2012logic; @reverberi2009cortical].
  Group-level IFG activation can blur neighbouring language-selective and MD subregions
  [@fedorenko2012language]. Loss of fluid intelligence tracks MD damage, not language
  damage [@woolgar2018fluid]. Two men with severe agrammatic aphasia matched controls on
  rule induction and exceeded age norms on matrix reasoning, though no purely deductive
  task was given to them [@kean2026evidence]; on matrix reasoning this disagrees with the
  107-patient relational deficit [@baldo2010relational], two selected cases against a
  group, and no analysis compares the samples.
  Still open: whether *generating* conclusions engages language comprehension. Monti and
  Osherson raise this reconciliation and argue against it (checked against the authors'
  revised manuscript, not the published text), and no aphasia study has tested it. The
  relational-reasoning lesion overlap [@baldo2010relational], with impaired card sorting
  [@baldo2005problem], is real and not fully answered. Common statement on scope: the
  necessity claim holds on convergent but thin evidence, not independently replicated,
  for reorientation (a small aphasia series [@bek2010language], with dual-task studies
  from several laboratories whose results are mixed, domain E06) and structure-dependent
  calculation (one lesion study of three patients [@varley2005agrammatic]), more weakly
  for formal deduction (one stimulation study of 15 adults and two aphasic patients
  [@coetzee2022dissociating; @kean2026evidence]), and only as single-case or single-study
  extensions for belief attribution (three single cases [@varley2000evidence;
  @varley2001severe; @apperly2006intact]), event semantics (E09.6), algebra [@klessinger2007algebra] and
  visual recursion [@martins2015representing]; not for reasoning in general or the
  retrieval of exact arithmetic facts [@dehaene1999sources]; and the verbal-working-memory
  or inner-speech account is the authors' suggestion [@baldo2015impaired], not a tested
  account [Marr:A/I].
- **E09.8 (C, single case study).** The counting rules "proved impossible for everyone"
  [@smith1993learning], including controls who handled other impossible rules by general
  problem solving. That fits a domain-general difficulty with counting as well as a
  language-specific boundary, and the design (one savant, four controls) cannot separate
  the two. The authors call their predictions "partially confirmed"; Christopher and one
  control handled an impossible agreement rule that the abstract classes as
  structure-independent; and the quotations rest on a retyped transcription.
- **E09.9 (B, caveat).** The human fMRI studies are few, small and adult, and come from
  one research circle [@tettamanti2002neural; @musso2003broca]. They are group-level and
  did not use individual language localisers, so the selectivity argument this matrix
  uses against group-level IFG findings in E09.7 [@fedorenko2012language] applies to them
  too. No large-sample replication with individual-subject localisers was found. The
  unreal rules were learned to 91.6% to 94% accuracy, and only three of Musso's six are
  count-based [@musso2003broca]. No human study matching a constituency-defined against a
  count-defined offset was located (7 December 2026). In the nearest design, adults
  learned an unattested linear pattern above chance with no significant hierarchical
  advantage in the language task [@srinivas2025pattern] (peer review not established);
  a later preprint from the same group reports a hierarchical advantage of similar size in
  linguistic and non-linguistic tasks, which it calls domain-general
  [@harrigan2026preferential]. *Response:* adults can learn unattested patterns with
  faculties outside the language system; Hunter grants that a human "may show some
  success at learning and applying a count-based rule, perhaps by recruiting other mental
  faculties to the task" (p. 644) [@hunter2025kallini; @smith1993learning]. On this
  matrix's inference from the human studies, not on Hunter's statement, the decisive
  human evidence is therefore the neural and processing signature, not accuracy.
- **E09.10 (B, complicates the human impossible-language claim).** The BA44 signature of
  non-rigid rules also appears for visuo-spatial sequences [@tettamanti2009syntax]. That
  fits a structure-sensitive computation but weakens the claim that the boundary
  belongs to the language faculty in particular [@musso2003broca; @moro2016impossible].
  No published response from the Moro group to this point was found. Ziv et al. restrict
  "impossible" to violations of specifically linguistic biases [@ziv2026biasless].
- **E09.13 (C).** The challenge is that GPT-2 struggles with impossible languages
  [@kallini2024mission], with partial support from [@yang2025anything; @xu2026language].
  *Responses:* the Hop comparison confounds count-based with non-adjacent dependency
  [@hunter2025kallini]. Milway argues, in a non-peer-reviewed manuscript, that the
  continuum treats impossibility as a matter of degree rather than kind, so the results
  are inconclusive [@milway2024modern]; his two appendix readings each omit a
  qualification that Kallini et al. report, and no reply naming him was found. Kallini
  and Potts opt for gradient notions of learning [@kallini2026language], and Futrell and
  Mahowald add that Musso's participants learned the unreal variant to similar accuracy
  [@futrell2026fight]. The effect does not generalise across nine languages
  [@ziv2026biasless]. The hardest impossible languages are random or more complex, and
  several others are learned almost as easily as English [@bowers2026studies]. By 2026
  the Kallini group proposes iteratively refining architectures "to better discriminate
  between possible and impossible languages", which grants that current ones do not yet
  discriminate adequately [@kallini2026language]. The camp owes a concession: the
  unqualified "equal facility" claim [@chomsky2023noam] (non-peer-reviewed) is not true of
  every impossible language. The claim that LLMs lack any analogue of the human boundary
  [@moro2023large; @bolhuis2024three] has to be restated as Hunter's matched asymmetry:
  an asymmetry between constituency-based and count-based non-adjacent dependencies with
  confounds controlled, not a categorical gap [@hunter2025kallini]. Measurement across
  languages [@ziv2026biasless] and control of complexity and randomness
  [@bowers2026studies] are further conditions from those authors, not from Hunter, and
  demanding a categorical or neural signature is this matrix's inference from the human
  studies.
- **E09.14 and E09.15 (C, the cross-linguistic extensions disagree).** Ziv et al. find no
  separation between possible and impossible variants across nine languages
  [@ziv2026biasless]. Yang et al. find that GPT-2 "can largely distinguish" attested from
  impossible languages across twelve, though not perfectly and with biases "weaker than
  those found in human learners" [@yang2025anything]. Neither settles the question, and
  no study reconciling them was found. Implausible word orders are eventually learned to
  similar levels on some metrics [@xu2026language]. *Response:* typological
  implausibility is not impossibility [@ziv2026biasless].
- **E09.16 (C).** The authors' linking hypothesis, generation and transmission failure
  [@janarthan2026transformers], is an alternative to reading these results as evidence
  that the models lack the boundary. The claim that preferences "track locality, not
  structure dependence" is this matrix's inference, not the authors'.
- **E09.17 (C).** These are preprints. Their direction (the gap shrinks with scale)
  cuts against using LM ease of learning as evidence of a bias like Universal Grammar
  [@jia2026scaling]. The shuffle gaps persist, and the comparison is confounded because
  the large models were pretrained on natural language. Backward-trained models
  performing like forward-trained ones [@luo2024beyond] fits the claim that LMs often
  learn attested and impossible languages equally well [@bowers2026studies].
- **E09.19 (C, subsymbolic success).** The claim is that LMs learn filler–gap
  dependencies and islands, against the poverty-of-stimulus argument for this structure
  [@wilcox2024using]. *Response:* parasitic gaps and ATB movement are not learned from
  child-sized data, and enriching the data helps, which supports the argument
  [@lan2024large]. Islands are the hardest BLiMP paradigms for LMs [@warstadt2020blimp].
  The reply tests other wh-constructions; it does not re-test the island result, which
  stands for the structures tested. No published rejoinder from Wilcox, Futrell and Levy
  was found. Their smallest model saw about 90 million tokens of adult-directed text,
  about eight years of a child's input on their estimate. Mahowald et al. hold that LLMs
  "have already overturned claims about the fundamental impossibility of acquiring certain
  linguistic knowledge—including hierarchical structure and abstract categories"
  [@mahowald2024dissociating]. *Response:* the argument from the poverty of the stimulus
  concerns the input children actually receive, where the decisive evidence is present but
  too rare [@legate2002empirical; @berwick2011poverty], not acquisition from any input;
  matched to child-sized input, models fail on question formation, parasitic gaps and ATB
  movement [@yedetore2023poor; @lan2024large], although deeper T5-style models pretrained
  on a child-sized amount of child-directed speech reached a majority hierarchical
  preference on question formation after task fine-tuning (E09.20) [@mueller2023plant].
  Mahowald et al. themselves add that
  improved models, "including learning from more realistic kinds and amounts of data",
  would allow tests of "more general versions" of the argument
  [@mahowald2024dissociating].
- **E09.20 (C, contested data-matched failure).** CHILDES-trained LSTMs and Transformers
  generalise question formation linearly [@yedetore2023poor]. Pretraining deeper T5-style
  encoder–decoder Transformers on 5 million words of child-directed speech, an amount
  below the 8.5 million words Yedetore et al. place near the low end of a three-year-old's
  input, gives a majority hierarchical preference on question formation (0.73 for the best
  model), where web text needed 100 million words to reach "well over 50%"; those authors
  read this as a sign that LMs "may be more data-efficient than previously thought"
  [@mueller2023plant] [Marr:C]. *Response:* no reply specific to the study was found; the
  symbolic camp's comparison is with children, who "unerringly hypothesize
  structure-dependent rules" between ages 3 and 5 [@crain1987structure], which a 0.73
  majority falls short of (the notes' inference); the models were also fine-tuned on
  ambiguous examples children do not receive, and on passivisation every corpus was near
  ceiling. The two studies differ in architecture and evaluation, so the data-matched
  failure holds only for the architectures Yedetore et al. tested.
- **E09.21 (B, qualified).** Depth and child-directed-speech pretraining induce a majority
  hierarchical preference (0.73 on question formation) in encoder–decoder Transformers
  without explicit trees [@mueller2023plant]. This qualifies the claim that only built-in trees do so
  [@mccoy2020syntax] and puts E09.20 in contest. It does not bear on the parasitic-gap and
  ATB failures in E09.18, which concern different constructions.
- **E09.23 (B, partial subsymbolic success).** LMs approach human accuracy on many
  minimal pairs [@warstadt2020blimp], and this is the empirical base of the
  formal-competence claim [@mahowald2024dissociating] and of the view of LMs as proofs of
  concept for usage-based theories [@futrell2025linguistics; @futrell2026fight].
  *Responses:* the gaps concentrate on islands and NPIs [@warstadt2020blimp], and
  perplexity dissociates from syntactic generalisation [@hu2020systematic]. LMs have
  "not in fact demonstrated 'mastery' of syntax" [@murphy2026machine]. Formal competence
  in Mahowald et al.'s sense includes statistical regularities, which a mind-internal
  generative procedure does not [@chomsky1986knowledge; @katzir2023large].
- **E09.24 (C, subsymbolic success).** The claim is that agreement is tracked across
  intervening material and in nonsense sentences [@linzen2016assessing;
  @gulordava2018colorless]. *Response:* the same kind of network learns agreement
  equally well in unnatural structures and lacks a unified number representation
  [@mitchell2020priorless]. Its errors are errors of knowledge, not resource limits
  [@katzir2023large]. Linzen et al.'s own results required explicit supervision, and
  LSTM LMs did poorly on many targeted constructions [@marvin2018targeted].
- **E09.25 (C).** The challenge is a re-scoring by probability that finds high accuracy
  [@hu2024language]. *Response:* double standards [@leivada2024reply;
  @leivada2024evaluating], and probability is not grammaticality [@katzir2023large;
  @leivada2025large] (preprint). The dispute is methodological and unresolved.
- **E09.26 (C, subsymbolic success).** The challenge is acceptability prediction at r ≈
  0.9 [@ambridge2024large]. *Response:* this conflates performance with competence and
  likelihood with correctness [@fox2024large; @ziv2026biasless].
- **E09.31 (C, subsymbolic counter-evidence).** Tree geometry, a pipeline-like layer
  order and relation labels can be decoded [@hewitt2019structural;
  @manning2020emergent; @tenney2019bert; @diegosimon2024polar]. *Response:* the critiques
  of probing [@hewitt2019designing; @maudslay2021syntactic; @ravichander2021probing;
  @sinha2021masked; @belinkov2022probing]. The evidential weight therefore shifts to
  interventions (E09.32).
- **E09.32 (B, subsymbolic counter-evidence).** Interventions show that hierarchical
  information is used causally [@ravfogel2021counterfactual; @finlayson2021causal].
  *Response:* the mechanisms are bounded and construction-specific, and the documented
  agreement mechanism fails on nesting in LSTMs [@lakretz2021mechanisms], and zero-shot
  transformers fail behaviourally in some conditions, with no mechanism examined
  [@lakretz2022transformers]. That failure is not universal in large prompted models: a
  70B model given two or eight examples beat human error rates on the nested stimuli
  [@lampinen2024can], with no mechanism reported and with humans and model tested in
  different languages and response formats; critics of human-like grammatical
  competence in language models reply that prompting may not give a fair human
  comparison [@dentella2025language]. A later preprint, not peer reviewed, found most of
  12 open-weight models below chance at intermediate depths zero-shot where
  English-speaking adults were mostly above chance, and Lampinen's own eight-shot prompt
  brought the two best models to parity with humans, not beyond, in agreement judgements
  [@zhang2026humanlike]; the failure
  and its reversal are both specific to model, prompt and depth. Two readings
  remain open: a bounded approximation to a
  grammar, or a different, non-recursive solution that coincides with grammar on common
  constructions.
- **E09.33 (B, challenged).** Meaning may be captured through conceptual role
  [@piantadosi2022meaning] (preprint), through reference learnable from cross-modal
  co-occurrence structure [@sogaard2023grounding], or through teleosemantic grounding
  [@coelhomollo2026vector]. *Response:* behavioural failures of composition
  [@dentella2024testing; @leivada2023dalle; @murphy2025fundamental]. The generative
  version holds that meaning is fixed by mind-internal hierarchical structure, not by
  externalised strings [@bolhuis2026large]. Conceptual-role replies do not reach the
  argument about structure-building, which still needs role–filler binding. No reply by
  Bender and Koller to these critics was found.
- **E09.34 (C, refuted counter-evidence).** The target claim [@schrimpf2021neural] is
  undercut by the confound re-analysis [@feghhi2024large] (preprint, not yet
  peer-reviewed).

### Strongest in this domain

1. **E09.1, language network versus MD network** [Marr:I]
   [@fedorenko2011functional; @fedorenko2013broad; @fedorenko2012language;
   @woolgar2018fluid]. Individual-localiser studies, with lesion evidence from 80
   patients, separate the network for linguistic form from the network for demanding
   symbolic computation, and individual localisation rules out the group-averaging
   artefact. Most of the imaging is from one laboratory and its collaborators; the
   cross-laboratory convergence comes from rows E09.2, E09.3 and E09.5.
2. **E09.2, code comprehension** [Marr:I] [@ivanova2020comprehension; @liu2020computer].
   Two independent laboratories, one with a content-matched control, show that
   manipulating a formal symbol system runs in the MD and logic networks, not in the
   language network.
3. **E09.3, algebra and mathematics** [Marr:I] [@monti2012thought; @amalric2016origins;
   @amalric2019distinct]. A double dissociation between algebraic and linguistic syntax
   (one study) converges with a second laboratory's finding that advanced mathematics in
   professional mathematicians spares language areas, which track only parsing
   complexity; the non-engagement of the language network by mathematics is thus found
   across laboratories, though the two studies test different contrasts rather than
   repeat one finding. The step to distinct formats [Marr:A] is the weak link.
4. **E09.5, deduction without the language network (B since round 2)** [Marr:I]
   [@monti2009boundaries; @coetzee2022dissociating; @kean2026evidence]. fMRI from two
   laboratories, one with individual localisers, places deduction outside the language
   network, and cTBS of left BA44 spared deduction in 15 adults (called preliminary by its
   authors); imaging bears on engagement, not necessity, and is contested (E09.7); the
   aphasia evidence is two patients given no purely deductive task, so the necessity claim
   for the inferential core of deduction rests mainly on one stimulation study, not
   independently replicated. The rating covers that non-necessity claim, not
   the location of a deductive "core" and not reasoning in general (relational reasoning,
   E09.7).
5. **E09.23, minimal-pair benchmarks of LM syntax** [Marr:C] [@warstadt2020blimp;
   @marvin2018targeted; @hu2020systematic]. Rated B, but the best-replicated row on the
   LM side: three benchmarks from three groups show substantial but incomplete structure
   sensitivity, with failures concentrated on islands and NPI licensing and a dissociation
   between perplexity and syntactic generalisation. It cuts both ways: it is the base of
   the formal-competence claim and of the symbolic camp's failure profile.

The strongest mechanistic row on the LM side is E09.30 [Marr:C/A]
[@lakretz2019emergence; @lakretz2021mechanisms; @lakretz2022transformers], rated B: a
sparse agreement mechanism found post hoc by ablation predicted below-chance failure on
nested long-range dependencies, with a similar behavioural failure in some conditions in
zero-shot Transformers whose mechanism was not examined, but all three studies come from
one group, the human advantage on the same constructions was marginal, and a large
prompted model (Chinchilla 70B) given two or eight examples beat human error rates on those
stimuli [@lampinen2024can]. A later preprint found most of 12 models below chance at
intermediate depths zero-shot, with prompting bringing the best two to parity with
humans, not superiority [@zhang2026humanlike].

No impossible-language row reaches A. The human fMRI evidence is small-sample,
group-level and from one research circle; the two cross-linguistic LM extensions
disagree (E09.14, E09.15); and no LM study, and no human study located, has run the
matched contrast between constituency-defined and count-defined offsets that Hunter's
test requires, an asymmetry with confounds controlled rather than a categorical gap
[@hunter2025kallini]. The human participants learned the unreal rules to high
accuracy [@musso2003broca], so the human boundary is attested in neural recruitment and
processing (faster responses to real rules; Broca's-area activation rising for real
rules only), not in learnability.

### Audit log

- Front matter: status set to reviewed; method notes the audit.
- Opening paragraph: stated the I-to-C linking inference behind "fluency is not evidence of reasoning"; replaced the vacuous "no tested LM shows the asymmetry" with the accurate "the matched contrast has not been run, so the claim is untested"; noted that the cross-linguistic LM extensions disagree.
- Marr convention: learnability and generalisation results re-tagged C (the class of grammars attained), per the rule that behavioural success is C unless the manipulation identifies the mechanism; A kept only for ablation, intervention, weight analysis, architecture manipulation or proofs about the learned network; C/A where a structure-versus-position contrast is used to infer the representation.
- Marr re-tags: E09.8 A to C/A; E09.12 A to C/A; E09.13 A to C/A; E09.14, E09.15, E09.16, E09.17, E09.18, E09.19, E09.20 A to C (perplexity, surprisal or generalisation behaviour only); E09.21 A to C/A with the linking inference stated; E09.6 I to A/I with the lesion-to-representation inference stated.
- E09.1 (A kept): added the I-to-C linking premise and the note that most imaging comes from one laboratory and its collaborators, with cross-laboratory convergence via E09.2, E09.3 and E09.5.
- E09.2 (A kept): spot-checked against the Liu et al. abstract; added that overlap with math was lower and that language and code laterality covaried across individuals.
- E09.3 (A kept): noted that the preprint does not contribute to the rating; added cross-domain structural priming [@scheepers2011structural] as the evidence behind the flagged format-individuation weakness, with its contested replication left to domain E06.
- E09.4 (B kept): criteria V, H, I narrowed to V, H (causal reasoning and theory of mind are not truth-preserving inference); added that the dissociation concerns adult processing, not acquisition.
- E09.5 (A kept for the narrow non-necessity claim): spot-checked the cTBS and Kean et al. abstracts; added the non-significant BA8 cTBS result and the meta-analytic failure to find the core regions, so the rating is confined to "does not require the language network".
- E09.7 (C kept): added the 38-article meta-analysis [@wang2020deductive] from note 15; added that the imaging is group-level, so the selectivity reply applies, and that the relational-reasoning lesion overlap is not fully answered.
- E09.8 B to C: single case with a small control group; the counting rules defeated controls who used general problem solving, so a domain-general difficulty reading is as well supported as a language-specific boundary; verification relied on secondary full-text quotations.
- E09.9 (B kept): spot-checked both abstracts; added the group-level selectivity caveat for symmetry with E09.7, and removed "not merely slower learning", which the abstracts do not report.
- E09.10 (B kept): corrected the design; the linguistic arm was the group's earlier experiment, not part of this study.
- E09.12 (B kept): spot-checked; named the convergent GPT-2 reversal results behind "replicated with caveats" and marked the weight analysis as single-study.
- E09.14 B to C, status single study to contested: spot-checked; a 12-language study with the same model (E09.15) reaches the opposite headline conclusion, so rating the congenial null above the uncongenial positive was asymmetric.
- E09.15 (C kept): recorded the conflict with E09.14.
- E09.17: marked the row as preprints in the What-it-shows cell.
- E09.18 (B kept): spot-checked; marked the ChatGPT/GPT-4 exchanges as anecdotal and named the networks tested.
- E09.19 (C kept): spot-checked; stated the reason for C (mixed with E09.18 and with BLiMP's island results) and that the island result itself has not been rebutted.
- E09.20 B to C, status single study to contested: Mueller & Linzen (verified abstract, spot-checked) find that child-directed-speech pretraining induces a hierarchical bias and conclude LMs "may be more data-efficient than previously thought" in plausible settings; the data-matched failure is restricted to the architectures tested.
- E09.21 (B kept): the contested entry no longer says Mueller & Linzen leave E09.20 untouched.
- E09.22: marked Katzir's ChatGPT example as informal; stated why the row is tagged A.
- E09.23 (B kept): added "for the corpora tested" (verification record) and that the result is replicated across three groups.
- E09.24 (C kept): stated the mixed-replication reason (Linzen et al.'s objective failure, Marvin & Linzen's poor results) rather than only the alternative reading.
- E09.25 (C kept): quoted the preprint's abstract wording, as the verification record requires.
- E09.27 (B kept): spot-checked; restricted the claim to the seven prompted 2023–24 models and noted that the group-level chance figure averages very different models.
- E09.28 (B kept): spot-checked; restricted the claim to DALL·E 2 and noted its indirect bearing on LM formal competence.
- E09.29 (B kept): restricted the claim to the one model tested.
- E09.30 (B kept): added that the nested-agreement model was an Italian LSTM and that the human margin above chance was marginal (p = 0.028), per the verification record.
- E09.31 (C kept): added the layer-ordering probing result [@tenney2019bert] from note 20, which no row covered.
- E09.33 (B kept): criteria I to RF, I (the note ties form and meaning to role–filler binding); stated that the formal result is decisive only under its assumptions.
- E09.34 (C kept): marked the proposed selective-signature test as this matrix's reading.
- Strongest list: E09.30 replaced by E09.23 (better replicated across groups, and it cuts both ways); E09.30 kept as the strongest mechanistic LM row with its one-group and marginal-human caveats; E09.1 and E09.5 entries narrowed.
- Coverage: compositional-generalisation benchmarks, reasoning models and olympiad proofs from note 20 belong to domain E08 or E10 and were not added; recursion outside language from note 15 is covered in E06 and is cross-referenced in E09.3.
- Keys: every key checked against references.bib; all have verification verified or corrected. Online spot-checks (OpenAlex or Europe PMC abstracts) covered E09.2, E09.5, E09.6, E09.9, E09.11, E09.12, E09.13, E09.14, E09.18, E09.19, E09.20, E09.21, E09.27 and E09.28.
- 2026-12-07 pass, R01 (source added, cross-domain): E09.3 now reports that a large-sample
  replication found no arithmetic-to-language priming (tooley2026lack) instead of calling
  the replication contested.
- 2026-12-07 pass, R24 and R25 (consistency; check): E09.5 status and strongest entry are
  scoped to the necessity claim for the inferential core of deduction, imaging of
  deduction contested; the E09.7 entry no longer says Monti and Osherson concede a role
  for conclusion generation (they argue against it; checked against their revised
  manuscript) and names the prefrontal patients (reverberi2009cortical).
- 2026-12-07 pass, R41 (consistency): E09.7 and its contested entry give the common
  aphasia statement (card sorting, baldo2005problem; small reorientation series,
  bek2010language; necessity for reorientation, formal deduction and arithmetic only;
  inner-speech account untested, baldo2015impaired); intro narrowed to match.
- 2026-12-07 pass, R22 (check, corrected): E09.8 restricts "proved impossible for
  everyone" to the word-counting rule, adds that Christopher and one control handled the
  impossible agreement rule, the "partially confirmed" predictions and Christopher's
  progress, and says the quotations rest on a retyped transcription; C kept.
- 2026-12-07 pass, R67 and R29 (check; canonical key): E09.9 lists Musso's unreal rules
  (three of six count-based), the 8 participants analysed per study and the 91.6% to 94%
  accuracy, so the contrast is neural, not learnability; key musso2003broca throughout;
  intro and strongest note updated.
- 2026-12-07 pass, R32 (check, confirmed): the intro, the E09.9 entry and the strongest note
  say no matched constituency-offset versus count-offset human study was located, and add
  the nearest designs (srinivas2025pattern; harrigan2026preferential, preprint) with the
  symbolic-camp reply.
- 2026-12-07 pass, R19 (source added): E09.13 adds Milway's non-peer-reviewed critique
  (milway2024modern), the fidelity limits of his appendix readings, and the Kallini-side
  replies (kallini2026language, futrell2026fight); no reply naming Milway found.
- 2026-12-07 pass, R50 (restore) and R21 (consistency): E09.19 restores Mahowald et al.'s
  "have already overturned" claim as counter-evidence (mahowald2024dissociating), with the
  camp's matched-data reply (legate2002empirical, berwick2011poverty, yedetore2023poor,
  lan2024large) and the authors' own proviso; Wilcox et al.'s adult-directed input size
  stated.
- 2026-12-07 pass, R59 and R64 (consistency; source added): E09.30 states that the LSTM
  mechanism was identified post hoc and then used to predict, adds the two-shot Chinchilla
  70B result that beat human error rates on the nested stimuli (lampinen2024can) with the
  general reply (dentella2025language); status scoped (large-Transformer contrast
  contested); B kept.
- 2026-12-07 checker (R64, checked_corrected outcome not applied by the pass): E09.30,
  its contested entry, the Strongest paragraph and the introduction now limit the
  transformer nesting failure to the conditions reported (causal models below chance in
  one incongruent condition, masked models in both, all above chance on the main
  dependency), state that no transformer mechanism was examined, and add Lampinen's limits
  (humans in Italian flagging violations, models in English choosing a verb form). Dentella
  et al. are described as critics of human-like grammatical competence in language models,
  not as the generative camp. The introduction no longer says aphasia spares code. The
  E09.19 entry gives Mahowald et al.'s realistic-data remark as their conditional.
- 2026-12-07 round 2, S09 (check corrected): E09.5's population, manipulation, result and
  status cells, the E09.7 contested entry and the introduction replace "aphasic patients
  succeed on logic" with what Kean et al. tested: two men with severe agrammatic aphasia,
  rule induction and matrix reasoning, no purely deductive task (kean2026evidence); the
  matrix-reasoning disagreement with Baldo et al.'s 107-patient series is stated.
- 2026-12-07 round 2, S16 (consistency resolved): the E09.5 contested entry states that the
  frontal-lesion study shows non-sufficiency of language for deduction, not necessity
  (reverberi2009cortical; monti2012logic), with the linking inference.
- 2026-12-07 round 2, S17 (consistency resolved): the E09.7 contested entry states the
  necessity claim in tiers (replicated for reorientation and structure-dependent
  calculation; weaker for deduction; single cases or single studies for belief
  attribution, event semantics, algebra and visual recursion; not for reasoning in
  general or arithmetic-fact retrieval).
- 2026-12-07 round 2, S09, S16 and S17 (matrix): E09.5 downgraded from A to B. With the
  aphasia leg giving no deductive task and the lesion study showing only non-sufficiency,
  the necessity claim for deduction rests on one stimulation study, and the chapters call
  it weaker; status now "replicated with caveats". The Strongest list moves E09.5 from
  second to fourth with "B since round 2" and no longer says three methods converge.
- 2026-12-07 round 2, S14 (consistency resolved): E09.19, E09.20 and E09.21 and their
  contested entries state Mueller and Linzen's data size (5 million words of CHILDES,
  below Yedetore et al.'s 8.5 million), that 0.73 is a majority hierarchical preference
  after fine-tuning on ambiguous examples, that web text needed 100 million words to reach
  "well over 50%", and that passivisation was at ceiling for every corpus; "an order of
  magnitude less data" removed; the camp's comparison with children (crain1987structure)
  added as response.
- 2026-12-07 round 2, S15 (consistency resolved; source added): E09.30 names Chinchilla
  70B as the prompted model and adds the later preprint (zhang2026humanlike, not peer
  reviewed): most of 12 open-weight models below chance zero-shot at intermediate depths
  where English-speaking adults were mostly above chance, and an eight-shot prompt giving
  the two best models parity with humans, not superiority, with weak transfer to untrained
  depths. Status rescoped (the Transformer contrast depends on model, prompt and depth); B
  kept. The E09.32 contested entry and the Strongest mechanistic paragraph updated to
  match; Dentella et al.'s reply and the absence of a Lakretz reply kept.
- 2026-12-07 round 2, S19 (consistency resolved): E09.13's "What it shows", the E09.9 and
  E09.13 contested entries and the impossible-language paragraph state Hunter's test as
  an asymmetry between matched constituency-based and count-based non-adjacent
  dependencies with confounds controlled, not a categorical gap; Hunter's concession that
  humans may learn count-based rules with some success is quoted; cross-language
  measurement (ziv2026biasless) and complexity control (bowers2026studies) are attributed
  to those authors; the demand for a neural or processing signature is marked as this
  matrix's inference. C and "contested" kept.
- 2026-12-07 round 2, checker: E09.13's cross-reference for cross-language measurement and
  complexity control now points to E09.14 and the Contested section, since there is no
  single E09.13 contested entry (no change to Strength or status).
- 2026-12-07 round 3, T05 (Strength review): E09.5 kept at B, not reverted to A. Round 2 lowered it from A without a triage request; this pass checked the decision against the scale. A requires replication across laboratories with a decisive manipulation; for necessity the only disruption test is one stimulation study (15 healthy adults, one region of the network inhibited, called "preliminary causal evidence" by its authors, who ask for a larger sample; full text checked, record in note 15's verification file), the lesion support is indirect (two patients given no purely deductive task) and the imaging bears on engagement and is contested (E09.7), so A is not met. C is not warranted either: no disruption study contradicts the claim, and the contest concerns imaging of engagement, which this row does not rate. B fits as a strong single study decisive only under the stated assumption. Status "replicated with caveats (...)" → "single study (necessity: one stimulation study of 15 adults, with indirect two-patient lesion support; non-engagement found in two laboratories but contested, E09.7)"; population, result and "What it shows" cells give the sample and the authors' caveat, and "the stimulation test converts the imaging nulls into a test of necessity" is replaced by "only disruption tests it ... the imaging nulls show non-engagement, not necessity" (note 15, Round 3, T01).
- 2026-12-07 round 3, T02 (consistency): E09.4 Status "replicated with caveats" → "single study (three patients), with one further algebra case from the same laboratory; not independently replicated" (B kept): "replicated" is now used only for an independent replication of the same finding, and no independent lesion replication was located (note 15, Round 3, T02).
- 2026-12-07 round 3, T02: E09.3's strongest entry no longer says the double dissociation "is replicated ... by a second laboratory"; it says that the one-study double dissociation converges with a second laboratory's advanced-mathematics finding, so that non-engagement by mathematics is found across laboratories though the studies test different contrasts (A and "established" kept for that non-engagement claim). E09.7's "What it shows" and the contested entry's common statement on scope replace "holds on replicated evidence" with "convergent but thin evidence, not independently replicated", with each line's sample; the domain introduction says the same and that none of the necessity results has been independently replicated.
- 2026-12-07 round 3, T01/T04: the E09.5 contested and strongest entries give the stimulation sample and the authors' caveat and say that imaging bears on engagement, not necessity; the E09.7 common statement gives belief attribution as three single cases (varley2001severe added).
- 2026-12-07 round 3, adversarial check (T05/T01): B confirmed for E09.5 (not A, for the reasons above; not C, since no disruption study contradicts the necessity claim). The row's justification called the stimulation study "a strong single study"; its authors call it preliminary and name the sample of 15 as a limitation, so the cell now rates the claim as "decisive only under stated assumptions" (one small stimulation study, bearing on the network only if inhibiting BA44 removes the network's contribution; indirect two-patient support), the other B clause of the scale. "The imaging nulls show non-engagement" now "bear on engagement, not necessity, and are contested"; the strongest entry's "imaging shows non-engagement" now "imaging bears on engagement". Strength and Status unchanged. Matrix-sync: copy the E09.5 "What it shows" cell.
- 2026-12-07 round 3, sync stage (T06, proposed by the group that re-read Lampinen 2024): E09.30's Result cell and the E09.30 contested and Strongest entries now say that Chinchilla beat the human error rates with two-shot or eight-shot prompts (the published paper used three prompts of each kind; lampinen2024can record, pass p92), and that the prompt with which the preprint's two best models reached parity was Lampinen's own eight-shot prompt, in agreement judgements (zhang2026humanlike record, S5.4). Strength B and Status unchanged.
- 2026-12-07 round 3, sync stage: the assembled `bibliography/evidence_matrix.md` now carries the E09 introduction, rows E09.4, E09.5, E09.7 and E09.30 and the Strongest list as they stand here; its shortened E09.1/E09.5, E09.7 and E09.31-E09.34 contested entries were rewritten to match (B for E09.5 with its reasons; convergent-but-thin common statement; three single cases; Lampinen's prompts).
- 2026-12-08, editorial sync (E11, LLM-assisted): E09.9's Result cell now says "an indefinite article agreeing with the last noun of the phrase" and "a past-tense suffix on the second word counting from the right", and names the three count-based unreal rules (the two negation rules and the Japanese past tense), as in the musso2003broca record (pp. 775-776) and Chapters 02 and 10. Strength and Status unchanged; copied to the assembled matrix.
