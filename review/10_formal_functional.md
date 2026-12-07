---
title: "Formal versus functional competence, and impossible languages"
chapter: "10"
status: reviewed
date: 2026-12-07
sources: ["10", "02", "20", "15", "19"]
method: "LLM-assisted synthesis, see workflows/chapters.js"
---

# Formal versus functional competence, and impossible languages

## 1. Two inferences, four constructs, three levels

Discussion of large language models (LLMs) and human language often runs two inferences
together: from fluent text to thought, and from fluent text to knowledge of a grammar. This
chapter argues that human evidence that language and reasoning are implemented in separable
systems blocks the first inference, as the symbolic camp accepts (Sections 2 and 3); that
the second is unsupported, because the evidence offered for it measures the distribution of
strings, not the generative procedure that the classical tradition takes linguistic
competence to be (Sections 6 to 9); and that the impossible-languages argument is false in
its popular form, while its narrower form, an asymmetry between matched structure-based and
count-based rules, is unrefuted because no study of language models has tested it (Sections
4 and 5). Section 10 states what an LLM would have to show to model linguistic competence.

Four constructs must be kept apart.

- **Formal linguistic competence**, for Mahowald and colleagues, is "the knowledge of rules
  and statistical regularities of language", the capacities for "getting the form of
  language right": phonotactics, productive morphology, the fit of words to syntactic slots,
  and syntax [@mahowald2024dissociating] [Marr:C]. (Wording from the authors' final arXiv
  and PubMed Central versions; the typeset text was not checked.)
- **Functional linguistic competence** is the set of "non-language-specific cognitive
  functions that are required when using language … in real-world circumstances": formal
  reasoning, world knowledge, situation modelling, and social reasoning including theory of
  mind (ToM) [@mahowald2024dissociating] [Marr:C].
- An **I-language** is an internal, individual and intensional generative procedure that
  pairs hierarchical structures with sound and meaning; an **E-language** is a set of
  utterances. **Competence**, the knowledge the grammar characterises, contrasts with
  **performance**, its use under limits of memory and time [@chomsky1965aspects;
  @chomsky1986knowledge; @everaert2015structures] [Marr:C].
- An **impossible language**, in Moro's sense, is a logically possible rule system that no
  human grammar instantiates and that the language faculty does not acquire, paradigmatically
  a rule stated over linear positions or word counts ("rigid" distances) rather than over
  hierarchical constituents [@moro2008boundaries; @moro2016impossible] [Marr:C].

Formal competence in Mahowald et al.'s sense includes statistical regularities; an
I-language does not, and much of the dispute turns on that difference. Marr's three levels
[@marr1982vision] organise the evidence (Table 1). The impossible-language comparison has
usually set human neural selectivity (implementational) against LLM ease of learning
(behavioural, used as evidence about the algorithm); Section 5.3 separates them.

**Table 1. The chapter's questions by Marr level.**

| Question | Level | Evidence that bears on it directly |
|---|---|---|
| Does reasoning run on the machinery that processes linguistic form? | I, with a linking premise to A | Individual-subject fMRI localisers; lesions |
| Which class of grammars can a human learner attain? | C | Learnability asymmetries; typology |
| Does a learner's hypothesis space exclude count-based rules? | A | Matched rule-learning in humans and models |
| Does the brain respond selectively to possible rules? | I | fMRI of artificial-rule learning |
| Do language models represent hierarchical structure? | C (behaviour); A (probes, interventions) | Minimal pairs; probes; causal interventions |

## 2. Language and thought come apart in the human brain

**Thesis.** In adults, a left fronto-temporal network selective for language is separable
from the domain-general multiple-demand (MD) network and from the ToM network, and the core
of arithmetic, deduction and belief reasoning survives acquired aphasia, although relational
reasoning and some categorisation do not [Marr:I]. With stated linking premises this
supports only a necessity claim: the inferential core of these capacities does not require
the language network's computations [Marr:A]. It does not show that thought lacks
language-like constituent structure.

### 2.1 Selectivity, necessity and the ToM network

*Selectivity.* With language regions defined in each participant (sentences versus nonword
lists), Fedorenko, Behr and Kanwisher found "little or no response" in them to arithmetic,
working memory, cognitive control and music [@fedorenko2011functional] [Marr:I]. Frontal
and parietal MD regions respond across arithmetic, working memory and inhibition, often
directly beside language-selective ones, including inside Broca's area
[@fedorenko2013broad; @fedorenko2012language]. Computer code (Python; the graphical language
ScratchJr) drove strong MD but weak or no language-network responses, although code is
"structurally similar to natural language" [@ivanova2020comprehension], and code
comprehension shares fronto-parietal resources with formal logical inference
[@liu2020computer] [Marr:I]. Explicit symbol manipulation in an artificial formal language
therefore runs outside the language network.

*Necessity.* Lesions test necessity rather than recruitment. An agrammatic aphasic patient
retained causal reasoning and ToM performance [@varley2000evidence]; three men with large
left perisylvian lesions and severe agrammatism kept all basic calculation procedures,
including problems "involving recursiveness and structure-dependent operations" such as
bracket equations [@varley2005agrammatic]; and algebraic transformations survive severe
aphasia [@klessinger2007algebra] [Marr:A/I; the inference runs from a lesion dissociation
(I) to calculation procedures that do not require grammatical computation (A)]. In fMRI,
deduction and algebra dissociate from sentence processing [@monti2009boundaries;
@monti2012thought], and advanced mathematical reflection in professional mathematicians
recruits networks outside the language areas [@amalric2016origins] [Marr:I]. The most
direct recent test found the language network unengaged during inductive or deductive logic
and logic intact in severe aphasia, with induction recruiting the MD network and deduction
regions distinct from both [@kean2026evidence] [Marr:I]. Two people with global aphasia also
judged the plausibility of pictured events near control level [@ivanova2021language]
[Marr:I].

*Mentalising.* With networks defined in each participant, language and ToM regions are
distinct but synchronised [@paunov2019functionally]; with naturalistic stimuli, the ToM
network tracked mental-state content however it was conveyed, and the language network
tracked linguistic input with or without such content [@paunov2022differential]. In 151
participants, the language regions' greater response to false-belief vignettes was largely
due to linguistic confounds, and a non-verbal ToM task produced no language-network effect
[@shain2023evidence] [Marr:I]. One aphasic patient with impaired comprehension of complement
and relative clauses passed first-order and non-verbal second-order false-belief tasks; the
authors leave open a role for the semantics of belief reports [@apperly2006intact]
[Marr:A/I]. Reviews describe the core language network as modality-independent and
language-selective, plausibly storing linguistic knowledge and combining words, and
distinct from the systems for knowledge and reasoning [@fedorenko2016language;
@fedorenko2024languageb]; a preprint reports distinct amodal
networks for syntax and semantics, mathematics, and social knowledge [@moreno2025languages]
(preprint) [Marr:I].

### 2.2 What the language network computes

The network dissociated from reasoning is not a store of word sequences: where tested
against sequential alternatives, its activity tracks hierarchical constituents (Chapter
02). Activation rose parametrically with constituent size, and in inferior frontal and
posterior temporal regions the effect survived replacing content words by pseudowords
[@pallier2011cortical] [Marr:I]. Intracranial high-gamma power rose with each word and
"decreased suddenly whenever words could be merged into a phrase", and phrase-structure
models beat transition-probability models at most sites [@nelson2017neurophysiological]
[Marr:A/I; the link is model comparison of parser node counts against site-wise activity].
That signature is a parser's reduce step, not the competence-level operation Merge (Chapter
02). Individual-subject fMRI found no region more engaged by syntactic than by
lexico-semantic processing [@fedorenko2020lack]; the biolinguistic reply cites meta-analytic
convergence on left Brodmann area 44 (BA44, part of Broca's area) and posterior temporal
cortex once word-list confounds are removed [@zaccarella2017reviewing] [Marr:I]. The formal
competence the human network implements thus includes incremental construction of
hierarchical constituents [Marr:A/I; by the parser-model comparison above], and that, not
string-level fit, is the standard a model of formal competence must meet.

### 2.3 Challenges and responses

*Language regions in deduction.* Competing imaging work finds language regions active in
deduction. Content-based syllogistic reasoning recruited a left temporal system
[@goel2000dissociation], and a meta-analysis of 28 studies found consistent left inferior
frontal activation, which its authors judged to fit Goel's account better than Monti's while
conceding that the data cannot give "definitive evidence" of syntactic processing
[@prado2011brain] [Marr:I]. Monti and Osherson reply that language's role "is confined to an
initial stage in which verbally presented information is encoded as non-verbal
representations", that the competing baselines did not remove reading, and that left
prefrontal patients with preserved language fail elementary deduction [@monti2012logic;
@reverberi2009cortical] [Marr:A/I]. Theta-burst inhibition of left BA44 impaired linguistic
reasoning but not deduction [@coetzee2022dissociating]; group-averaged imaging can blur
adjacent language-selective and MD regions [@fedorenko2012language]; and reverse inference
from activation to process is weak where selectivity is low [@poldrack2006cognitive]
[Marr:I]. Lesion and individual-localiser evidence thus favours the reply for deduction's
inferential core. One alternative stays open, as Monti and Osherson concede:
the *generation* of conclusions, as opposed to their evaluation, may draw on language
comprehension [@monti2012logic]. Generating conclusions from conditional and disjunctive
premises produced inference-specific activity in left frontal BA 44/6 and parietal BA 40
[@reverberi2007neural] [Marr:I], and conclusion generation has not been tested in severe
aphasia. The dispute over whether "language is widely distributed throughout the brain" or
a core, selective network [@drijvers2025language; @fedorenko2025reply] [Marr:I] bears on how
cleanly formal competence can be localised, not on the lesion evidence for necessity.

*Lesion counter-evidence.* Not every form of reasoning survives aphasia. Among 107
left-hemisphere stroke patients, those with aphasia were disproportionately impaired on the
relational items of Raven's matrices, with deficits mapped to left middle and superior
temporal gyri and inferior parietal lobule [@baldo2010relational]; card-sorting and Raven's
scores tracked language comprehension and naming, and articulatory suppression impaired
healthy adults on card sorting [@baldo2005problem]; and people with aphasia were selectively
impaired at categorising along a single dimension, in proportion to their naming deficit
[@lupyan2013linking] [Marr:A/I]. Baldo and colleagues suggest a facilitative role for verbal
working memory and inner speech [@baldo2015impaired]. These results fit lexical codes as
optional memory and selection aids rather than language as the medium of inference, but
they bar extending the necessity claim to reasoning in general: it holds for arithmetic,
deduction, belief attribution and Kean et al.'s logic tasks, not for relational matrix
reasoning or single-dimension categorisation [Marr:A].

*From network to format.* Kean et al. conclude that "the language of thought is not natural
language" [@kean2026evidence], and note 10 read the dissociation as support for a language
of thought distinct from natural language at the algorithmic level [@fodor1975language].
Following gap note 15, this chapter qualifies that reading. The step from network
non-overlap [Marr:I] to representational format [Marr:A] needs four linking premises:
natural-language representations would engage the localised network (locus); absence of
activation means absence of use (null); activated voxels are language-selective
(selectivity); and different networks imply different formats (format individuation).
Lesions support the null premise more strongly than imaging, because they test necessity,
and individual localisers answer the selectivity objection. The locus premise is not
established for an abstract syntax shared by language and thought, and format
individuation is the weakest, because at the algorithmic level a format is individuated by
the operations defined over it, not by its location. The dissociations therefore license
only a *necessity* claim: the inferential core of adult deduction, arithmetic and ToM does
not require the computations of the perisylvian language network [Marr:A/I]. They do not
show that thought lacks language-like constituent structure, or that it was not built with
the help of language (Chapter 07).

*What the dissociation means for language.* Fedorenko, Piantadosi and Gibson conclude that
language is "primarily a tool for communication" that "reflects, rather than gives rise to"
human cognitive sophistication [@fedorenko2024languagea]. Chomskyan biolinguists hold that
it is an instrument of thought, a "mind-internal computational system that recursively
generates hierarchical thought structures" [@bolhuis2026large; @everaert2015structures].
Watumull replies that language creates thoughts, "primarily" for communicating with
oneself, and that dissociation studies test the use of linguistic competence, not the
competence itself, so they do not refute the identification of thought with language
[@watumull2024language] [Marr:C]. Recursion outside language narrows the dispute: visual
recursion survived low- and high-load verbal interference [@martins2015representing], and
bracketing in arithmetic, structure in music and structured action descriptions primed
relative-clause attachment [@scheepers2011structural; @vandecavey2016domain] [Marr:A],
although most priming replications include Scheepers and no preregistered, large-sample,
independent replication is recorded. The parsimonious reading is a domain-general
hierarchical structure-building code that language uses but does not own [Marr:A]. That
divides the symbolic camp: Fodorian theorists can accept the dissociation outright, whereas
Merge-based accounts must locate the generative procedure outside the perisylvian network;
Hauser and Watumull's Universal Generative Faculty, a generative engine shared across
language, mathematics, morality and music, is one candidate [@hauser2017universal] (Chapter
13).

**Open problem.** Whether conclusion generation, as opposed to evaluation, survives severe
aphasia; and whether the hierarchical code shared across language, arithmetic and music is
one operation or several isomorphic ones.

## 3. What the dissociation does and does not show about language models

**Thesis.** For language models the dissociation has one consequence that the symbolic camp
accepts and supports one inference that it rejects. It accepts that fluent text is no
evidence of reasoning [Marr:C]. It rejects the inference from string-level success to formal
competence, because Mahowald et al.'s construct includes statistical regularities, whereas
the human language network builds hierarchical constituents (Section 2.2) [Marr:C/A].

Mahowald et al. motivate their distinction by two fallacies, "good at language → good at
thought" and "bad at thought → bad at language". They conclude that LLMs "possess
substantial formal linguistic competence, at least in English", that their functional
competence is "patchy" and often depends on specialised fine-tuning or external modules,
and that architectural or emergent modularity is needed [@mahowald2024dissociating]
[Marr:C/A]. On their own framework fluent output cannot show that a model reasons; that
needs independent evidence from out-of-distribution, variable-binding and planning tests
(Chapters 09 and 11) [Marr:C]. The call for modularity converges with the symbolic camp's
architectural proposals.

*Functional competence in practice: theory of mind.* The ToM literature shows where the
patches lie (Chapter 09). On canonical vignettes one model solved 75% of 40 false-belief
tasks [@kosinski2024evaluating], and another matched or exceeded 1,907 humans on indirect
requests, false beliefs and misdirection, though not on faux pas [@strachan2024testing]
[Marr:C]. When the premise changes but the surface does not (a transparent container, a
protagonist who cannot read), an earlier model kept the false-belief answer
[@ullman2023large] (preprint); models answered inconsistently across questions that require
the same belief [@kim2023fantom]; and models that reliably inferred a character's awareness
dropped sharply when asked to predict the character's behaviour [@gu2026simpletom]
[Marr:C/A; linking inference: failure under a premise-relevant change of input (C) is
evidence that the procedure (A) does not compute perceptual access]. Reasoning-trained
models were more robust than Ullman's model and than one model with reasoning switched off,
but none fully solved two of the variants, and the authors read the gains as robustness, not
a new ToM ability [@dehaan2026evaluating] [Marr:C]. The best-understood mechanism binds
character–object–state triples and retrieves them by reference, with a visibility update
when a sentence states what a character can observe [@prakash2026language] [Marr:A/I; the
link is an interchange intervention, which swaps internal states between inputs and tests
whether outputs change as a causal model predicts]; it was found in simplified
two-character stories whose prompts state how beliefs form, its generalisation is
preliminary, and inference of perceptual access is not shown. An explicit, graph-structured
belief state per character gave large zero-shot gains and out-of-distribution robustness
[@sclar2023minding] [Marr:A].

*The construct problem.* Mahowald et al. operationalise formal competence as what the human
language network computes but define it to include "statistical regularities", whereas
competence in Chomsky's sense is a mind-internal generative procedure [@chomsky1965aspects;
@chomsky1986knowledge]. Approximating the string distribution of English therefore does not
show formal competence in the I-language sense [Marr:C]; because the human network builds
hierarchical constituents, the relevant evidence is whether models do too (Sections 7 and
8). The two halves of Mahowald et al.'s conclusion are independent: the symbolic camp can
accept the warning against inferring "bad at language" from "bad at thought" while
rejecting the inference from success on strings to possession of a grammar
[@murphy2026machine; @katzir2023large].

*Brain scores.* A related argument infers shared computation from transformer activations
predicting language-network responses, reportedly "nearly 100%" of explainable variance
[@schrimpf2021neural] (target). Re-analysing the same three datasets, Feghhi et al. found
that under shuffled train–test splits a feature encoding only temporal autocorrelation
outperformed GPT2-XL; with contiguous splits, sentence length, sentence position and static
word embeddings largely explained the score on the main fMRI dataset, with a small further
share from sense-specific embeddings and contextual representations of sentence structure,
word position explained most of it on the intracranial dataset, and the third dataset was
predicted at chance [@feghhi2024large] (preprint) [Marr:I]. Confounded predictivity is no
evidence of shared computation; a model of I-language should predict the *selective*
signatures of structure discussed next.

**Open problem.** Whether a model's theory-of-mind successes survive premise-relevant
perturbations once intervention shows its belief-tracking mechanism computing perceptual
access.

## 4. Impossible languages in human learners and brains

**Thesis.** The boundary of possible languages is a computational-level claim about the
class of grammars a human can attain: rules stated over hierarchical structure, never over
linear counts [Marr:C]. The human evidence is of two kinds: behavioural learnability, which
bears on the learner's hypothesis space [Marr:A; linking inference: which rules a learner
acquires from given input, and how readily, is evidence about how its learning procedure
ranks hypotheses; the same link licenses the algorithmic tags on model learnability in
Section 5], and selective neural recruitment, an implementational correlate [Marr:I]. Both
support the boundary, on few studies.

*Behavioural evidence.* Smith, Tsimpli and Ouhalla taught the invented language Epun to
Christopher, a polyglot savant with impaired general ("central") cognition, and to four
controls. Epun mixed possible rules, structure-dependent but linguistically impossible
rules, and structure-independent rules, such as an emphatic suffix on "the third
orthographic word" of the clause. All learned the possible rules; "Structure-independent
operations proved impossible for everyone", and the controls "all admitted to being baffled"
by the word-counting rule. The structure-dependent impossible rules "were within the
abilities of the control group but proved beyond Christopher in the initial stages", which
the authors attribute to central problem solving [@smith1993learning] [Marr:C/A]. (The
retelling that the controls solved the word-counting rule as a puzzle is not supported by
the text; the quotations rest on note 02's reading of the full text, which the verifier
could not re-check against the paywalled article.) Adults given noun-phrase patterns
consistent with an order-preserving and a structure-preserving grammar "overwhelmingly
favor[ed] structural similarity over preservation of superficial order"
[@culbertson2014language], and children aged 3 to 5 "unerringly hypothesize
structure-dependent rules" for yes/no questions [@crain1987structure] [Marr:C/A] (Chapter
02).

*Neural evidence.* Fourteen adults learning novel rules showed selective activation of a
left network including Broca's area for hierarchical but not rigid-position rules
[@tettamanti2002neural] [Marr:I]. In German speakers who learned real rules of Italian or
Japanese and "unreal" rules built from the same lexicon but violating principles of
Universal Grammar (UG), "Increase of activation over time in Broca's area was specific for
'real' language acquisition only, independent of the kind of language" [@musso2003broca]
[Marr:I]. When the rigid versus non-rigid contrast was moved to visuo-spatial sequences,
non-rigid rules again activated left BA44 and rigid rules did not; the authors conclude that
"one single 'grammar without words' serves different higher cognitive functions"
[@tettamanti2009syntax] [Marr:I].

**Challenges and responses.** The fMRI studies are few, adult, small (n = 14 in Tettamanti
et al. 2002; 16 in Tettamanti et al. 2009) and from one research circle; no independent
large-sample replication with individual-subject localisers has been found
[@tettamanti2002neural; @musso2003broca] [Marr:I]. The Epun study rests on one savant and
four controls. "Unreal" rules may also simply be harder to learn; that they are handled by
non-linguistic systems, by contrast, is Smith et al.'s own prediction, not a confound.
Two elicited-production studies found that children occasionally make canonical
structure-dependence errors and that their auxiliary-doubling errors track surface
co-occurrences in the input, and concluded that the data do not support structure
dependence as an innate constraint [@ambridge2008structure] [Marr:A]. Note 02
observes that these errors are not systematic and that the argument concerns the source of
the constraint rather than its existence; the reply on the source, the argument from the
poverty of the stimulus, is taken up in Section 6. The main complication is internal: Tettamanti et al. (2009), with Moro as co-author, find the BA44 signature for
visuo-spatial sequences [@tettamanti2009syntax], which weakens the claim that the boundary
is specific to language; no work reconciling it with Musso et al. (2003) was found. The
result fits the suggestion that the core recursive computation may be domain-general in use
while still human-specific [@hauser2002faculty], and it matches the cross-domain priming of
Section 2.3.

**Open problem.** Whether the Broca's-area signature for possible versus impossible rules
replicates with preregistered rule sets, individual-subject localisers and samples above
40, and whether it is confined to the language network or shared with MD regions.

## 5. Impossible languages and language models

### 5.1 The argument and its strong form

**Thesis.** The argument that LLMs lack a counterpart to the human boundary was stated in a
strong form, equal facility for possible and impossible languages, which is false as
stated. The narrower form the theory needs, a human-like asymmetry between matched
constituency-based and count-based dependencies, has been neither shown nor tested in any
language model, so the studies offered against the argument do not refute it [Marr:A].

Moro, Greco and Cappa argue that "the existence of impossible languages for humans does not
have any equivalent for LLM", "making them unsuitable models of the human language faculty"
[@moro2023large] [Marr:C/I]. Chomsky, Roberts and Watumull wrote, in an opinion essay whose online text
linked the claim to Mitchell and Bowers (2020), that LLMs "learn humanly possible and
humanly impossible languages with equal facility" [@chomsky2023noam] (non-peer-reviewed)
[Marr:C]. Bolhuis, Crain, Fong and Moro add that LLMs analyse "externalized strings of
words", need vast data whereas the language system "grows with minimal external input", and
cannot "distinguish between real language and impossible languages" [@bolhuis2024three;
@bolhuis2026large] [Marr:C]. In Mitchell and Bowers's study, recurrent networks without
linguistic priors learned number agreement as readily in unnatural structures, "not found
within any natural languages", as in natural ones, with "a lack of a unified concept of
number agreement" [@mitchell2020priorless] [Marr:A].

### 5.2 Kallini et al. (2024) and what followed

Kallini and colleagues trained GPT-2 small from scratch on perturbed versions of a corpus of
about 100 million words: random, deterministic, local and even–odd shuffles, partial and
full reversals, and count-based "hop" rules that place an agreement marker four tokens or
four words after the verb. They report that "GPT-2 struggles to learn impossible languages
when compared to English as a control, challenging the core claim". Perplexity, a measure of
how poorly a model predicts held-out text, separated the shuffles most clearly; for the hop
languages its differences were small, but targeted surprisal tests (surprisal is a word's
negative log probability in context) and interchange interventions showed the natural
(NoHop) rule learned earlier and more robustly than the count-based rules
[@kallini2024mission] [Marr:A]. It is the strongest challenge to the argument; four lines of work qualify it.

*Does the comparison test structure dependence?* Hunter argues that the decisive comparison,
WordHop (marker four words after the verb) versus NoHop (marker adjacent to it), confounds
count-based versus constituency-based rules with non-adjacent versus adjacent dependency.
The relevant asymmetry is between count-based and constituency-based *non-adjacent*
dependencies, as in auxiliary inversion, so the comparison "leave[s] the issue untouched";
he proposes a marker at a constituency-defined offset versus one at a count-defined offset
[@hunter2025kallini] [Marr:C].

*Does it generalise across languages?* Across nine languages and six perturbations, Ziv, Lan
and Chemla found only 28 of 54 language–perturbation pairs in the expected direction
(two-sided binomial p = 0.892), more variance across languages than between possible and
impossible variants, and several impossible variants learned *more* easily: "GPT-2 provides
no systematic separation between the possible and the impossible" [@ziv2026biasless]
[Marr:A]. A twelve-language study gives partial support: GPT-2 small "can largely
distinguish attested languages from their impossible counterparts", but perplexity failed to
separate attested from unattested noun-phrase orders (Greenberg's Universal 20), although a
generalisation test did, and the biases are "weaker than those found in human learners"
[@yang2025anything] [Marr:A]. "Subtly implausible" word orders were learned more slowly but
eventually similarly on some metrics, which the authors read as typologically aligned
learning preferences [@xu2026language] [Marr:A]; such orders are
typologically *implausible*, not humanly *impossible*, so the result bears on typology
rather than on the boundary.

*What makes the hard languages hard?* Bowers and Mitchell report that "LMs often learn
attested and many impossible languages equally well", and that the hard ones are "simply
more complex (or random)", such as Kallini et al.'s random shuffle with "no structure to
learn"; failures on some impossible languages are then uninformative, and successes on
others falsify the model [@bowers2026studies] [Marr:A]. Transformers trained on impossible
variants of English declined only gradually in grammatical sensitivity, "mediated by the
language's information locality", but failed markedly in generation at longer lengths, which
the authors propose as the link to non-attestation [@janarthan2026transformers] [Marr:A].
On note 10's reading, not the authors' claim, graded preferences here track a domain-general
locality measure rather than structure dependence.

*Does the gap survive model size?* Pretrained models fine-tuned on Kallini-style languages
narrowed the perplexity gap to about 1–3% for reverse and hop languages at 14 billion
parameters, while shuffle gaps persisted at about 10–40% [@jia2026scaling] (preprint)
[Marr:A]; models trained on backward-ordered scientific text performed as well as on
forward text [@luo2024beyond] (preprint). Kallini and Potts now argue that language models
have "strong potential as investigative tools" for the distinction, within a "phased
research program in which LM architectures are iteratively refined to better discriminate
between possible and impossible languages" [@kallini2026language] [Marr:A]; on note 10's
reading, not theirs, the programme implicitly grants that current architectures do not yet
discriminate adequately.

### 5.3 Keeping the levels apart

The human–model comparison has usually been run across Marr levels, which is the main
reason the debate has not converged (Table 2).

**Table 2. The impossible-language comparison, level by level.**

| Measure | Humans | Language models | Level | Comparable as reported? |
|---|---|---|---|---|
| Whether count-based rules are acquired as grammar at all | Epun: structure-independent rules defeated every learner; structure-dependent impossible rules learned only by controls with intact central cognition [@smith1993learning] | Count-based hop rules are learned, more slowly [@kallini2024mission] | A | Partly: the human result is acquisition versus non-acquisition, the model result a difference in speed |
| Preference for structure over surface order | Strong preference when two grammars fit the same input [@culbertson2014language] | Weak, language-dependent biases [@yang2025anything; @ziv2026biasless] | A | Partly: the closest model test (Universal 20 orders) separated attested orders by generalisation but not by perplexity [@yang2025anything]; no study has used Hunter's matched contrast |
| Selective internal recruitment for possible rules | Broca's area rises for possible rules only [@musso2003broca; @tettamanti2002neural] | Untested: would require showing a distinct mechanism for possible rules | I in humans; A/I in models | No: ease of learning is not the analogue of selective recruitment |
| Population-level non-attestation | Typology [@moro2016impossible] | Generation and transmission failure [@janarthan2026transformers] | C | A proposed linking hypothesis, not a test |
| Robustness to learner capacity | Not applicable | Reverse/hop gap narrows with size; shuffle gap persists [@jia2026scaling] (preprint) | A | No human analogue; size confounded with pretraining |

Three consequences follow.

First, human neural selectivity is not the analogue of a model's slower learning. The fMRI
evidence concerns which tissue is recruited while rules are acquired [Marr:I]; a perplexity
curve is a behavioural measure used to infer a learning procedure [Marr:A]. The nearest
model-internal analogue would be a distinct mechanism for possible but not count-based
rules, which interchange interventions [@kallini2024mission] and causal abstraction
(Chapter 12) could supply but have not for a matched contrast [Marr:A/I; the link is an
abstraction map from network states to rule-specific variables].

Second, even a robust ease-of-learning asymmetry in a model would not by itself show a
human-like boundary. In the human data the boundary separates rule types, not learning
rates: structure-independent rules defeated every learner of Epun, structure-dependent but
impossible rules were mastered only by learners with intact general problem solving
[@smith1993learning], and Broca's recruitment distinguished rule types [@musso2003broca]. A
model that learns all rules, some faster, has a gradient where the human faculty has a
boundary [Marr:C/A].

Third, on note 10's inference, the size result cuts against reading model ease of learning
as a grammar-specific bias: a human-like boundary predicts sharper discrimination in a
better learner, but larger models narrowed the reverse and hop gaps [@jia2026scaling]
(preprint) [Marr:A]; size and pretraining on natural text are confounded.

**Defensible claim.** The "equal facility" claim [@chomsky2023noam] is false at least for
random shuffles [@kallini2024mission]. A human-like boundary would show as an asymmetry
between matched constituency-based and count-based non-adjacent dependencies
[@hunter2025kallini], across many languages [@ziv2026biasless; @yang2025anything], with
randomness, complexity and locality controlled [@bowers2026studies;
@janarthan2026transformers]. No published study meets all three conditions [Marr:A].

**Open problem.** No study has implemented Hunter's matched constituency-offset versus
count-offset contrast in a language model, in any language.

## 6. Language models are not theories of I-language

**Thesis.** The replies of generative linguists to claims that LLMs are linguistic theories
converge on five arguments: models fail to reach human generalisations from human-sized
data; they explain no typology; they draw no competence–performance distinction; they draw
no grammaticality–likelihood distinction; and a predictive artefact is not an interpretable
theory [Marr:C]. Bolhuis et al.'s three reasons (Section 5.1) restate the first, the
I-language/E-language contrast behind the fourth, and the impossible-language argument. The
strongest is the empirical, data-matched form of the argument from the poverty of the
stimulus (APS) [Marr:A; linking inference: what a learner generalises from fixed input is
evidence about its inductive bias].

*The target.* Piantadosi claimed that language models are better linguistic theories than
generative proposals and "refute" Chomsky's approach [@piantadosi2024modern] (target only);
Ambridge and Blything reported acceptability predictions for verb argument-structure
alternations at r ≈ 0.9 and claimed that LLMs "themselves constitute theories of language
acquisition and representation" [@ambridge2024large] (target).

*Matched-data generalisation.* Katzir argues that a model of human linguistic cognition must
at least reach human-like generalisations from comparable data, a "low bar" that LLMs fail:
Ross's across-the-board (ATB) generalisation, that a gap in one conjunct requires a gap in
the other, was violated by a chat model in April 2023 and by four LLMs in earlier tests;
children acquire it reliably, so they are "suitably biased" and the models are not
[@katzir2023large] [Marr:C/A]. Wilcox, Futrell and Levy reported that language models
acquire filler–gap dependencies (between a fronted phrase and its gap), their unboundedness
and island constraints (bans on gaps inside constituents such as relative clauses), against
the APS "for this particular structure" [@wilcox2024using]. Lan, Chemla and Katzir reply with
parasitic gaps (a gap licensed only by another gap, as in *Which paper did you file __
without reading __?*) and ATB movement: networks "do not succeed in acquiring or even
adequately approximating wh-movement" from child-sized corpora, and one model improved
considerably when the data were enriched with these constructions, which tentatively
suggests that the failure reflects poverty of the input and *supports* the APS
[@lan2024large] [Marr:A]. LSTMs and Transformers trained on a child's quantity of
child-directed speech generalised yes/no questions "in a way more consistent with an
incorrect linear rule than the correct hierarchical rule" [@yedetore2023poor], and among
sequence-to-sequence networks only tree-structured models chose the hierarchical
generalisation for both question formation and tense reinflection [@mccoy2020syntax]
[Marr:A]. The decisive evidence is present in the input but far too rare to suffice
[@legate2002empirical], and a bigram learner's success on one construction fails on related
ones [@kam2008bigrams; @berwick2011poverty] (Chapter 02).

*Typology, competence and likelihood.* On Katzir's account innate biases show up in
universals that LLMs do not explain: the conjunct-gap constraint, the ban on adjunct
questions out of relative clauses, the finite-state character of phonology and the
conservativity of determiners. An LLM's failure is always one of knowledge, never a
resource limitation, as human failure on centre-embedding is; models prefer a frequent
ungrammatical continuation to a grammatical but unlikely one; and a chat model shown strings
of the form aⁿbᵐcⁿdᵐ missed the matching counts [@katzir2023large; @chomsky1957syntactic]
[Marr:C]. Networks trained to minimise description length (an information-theoretic
measure), by contrast, learn aⁿbⁿ, aⁿbⁿcⁿ, aⁿb²ⁿ, aⁿbᵐcⁿ⁺ᵐ and addition, often at 100% accuracy
with proofs that it holds for every input [@lan2022minimum; @katzir2023large] [Marr:A]: a
learning criterion corresponding to rational theory choice yields exact, transparent
grammars.

*Theories versus tools.* Kodner, Payne and Heinz argue that humans reach competence on
"several orders of magnitude less data", that LLMs reveal about language what aeroplanes
reveal about bird flight, and that "scientific theories must provide interpretable
explanations, not just predictions" [@kodner2023linguistics] (preprint) [Marr:C]. Any
learner must constrain its hypothesis space, so a learner without stated biases is no
theory of human learning [@rawski2019free]; such models are "useful tools, but useless as
theories" [@rawski2023modern] (non-peer-reviewed) [Marr:C]; and Fox and Katzir reject
Ambridge and Blything's proposal "out of hand" on methodological and empirical grounds
[@fox2024large]. The input gap [@frank2023bridging] motivated pretraining on 100 million
words or fewer [@warstadt2023findings]; Bowers argues that even matched-data successes do not
license conclusions about human priors, because learning environments remain poorly matched
[@bowers2026successes] [Marr:A].

*The 2025–2026 exchange.* Futrell and Mahowald present language models as "model systems and
working proofs of concept for gradient, usage-based approaches to language"
[@futrell2025linguistics] (challenge). Symbolic-side commentaries reply that LLMs are
"useless for linguistics" [@bolhuis2026large], have "not in fact demonstrated 'mastery' of
syntax" [@murphy2026machine], explain neither typology nor acquisition [@lidz2026llms], lack
explanatory adequacy [@culbertson2026language], are falsified by impossible-language studies
[@bowers2026studies], and that the target casts opponents as "polarized extremes"
[@heinz2026neutral] [Marr:C]. Conciliatory commentaries hold that models "can also
instantiate theories based on formal structures" [@mccoy2026strange] and that causal
abstraction can test "whether LMs converge on algorithms posited by linguistic theory"
[@milliere2026keeping]. Futrell and Mahowald answer with a "String Statistics Strawman"
charge [@futrell2026fight] [Marr:C]; the data-matched failures do not depend on the position
it targets [@lan2024large; @yedetore2023poor].

**Table 3. Arguments that language models are not theories of I-language.**

| Argument | Proponents | Strongest evidence | Reply | Marr |
|---|---|---|---|---|
| Matched-data generalisation | @katzir2023large; @lan2024large | ATB and parasitic gaps not acquired from child-sized input; linear generalisation from child-directed speech [@yedetore2023poor] | Filler–gap and islands acquired [@wilcox2024using] | A |
| Typology | @katzir2023large; @lidz2026llms | No account of conjunct-gap, adjunct-island or conservativity universals | Models as proofs of concept [@futrell2025linguistics] | C |
| Competence vs performance | @katzir2023large; @fox2024large | Failures are not resource-sensitive | Dismissal "may be premature" [@milliere2024language] | C/A |
| Grammaticality vs likelihood | @katzir2023large; @leivada2025large (preprint) | Frequent ungrammatical strings preferred; no distinctive surprisal signature of ungrammaticality | "String Statistics Strawman" [@futrell2026fight] | C |
| Interpretable theory | @kodner2023linguistics; @rawski2019free | A predictive artefact states no principle | Models can instantiate formal theories [@mccoy2026strange] | C |

*Challenges and responses.* Wilcox et al.'s filler–gap results are a real challenge for
islands, and no reply by them to Lan et al. was found. In encoder–decoder Transformers pretrained and
then fine-tuned on question formation and passivisation, pretraining on child-directed
speech induced a hierarchical bias with about an order of magnitude less data than web text
or Wikipedia, and depth mattered more than width; the authors suggest that in cognitively
plausible settings such models may be more data-efficient than previously thought
[@mueller2023plant] [Marr:A, by the link stated in the thesis]. This sits in tension with Yedetore et al.'s result, and no symbolic-camp reply
specific to it is recorded; the test that matters is whether such a bias extends to ATB and
parasitic gaps at child-sized input. The broader question of what networks can contribute to
linguistic theory was debated earlier [@pater2019generative; @linzen2019linguistics;
@rawski2019free; @baroni2022proper]. The most defensible symbolic-camp role for LLMs is that
of **proxy**, a stand-in for a relatively linguistically neutral learner that could help
decide whether a target theory acquires a pattern from a corpus; "At present this help is
quite limited" [@ziv2026large] [Marr:C/A]. Networks then estimate what a neutral learner can
extract, which the APS needs, without being theories.

**Open problem.** Whether any network without an explicit hierarchical bias acquires ATB and
parasitic-gap constraints from 10⁷ to 10⁸ words of child-directed speech.

## 7. Behavioural tests of grammatical competence

**Thesis.** Behavioural studies from the symbolic side report instability, a yes-bias,
chance-level comprehension of simple constructions, failures on nested long-range
dependencies and failures to map syntax onto meaning [Marr:C]. The main reply is
methodological, and the dispute is partly about which read-out measures competence. Only
failures that survive a change of read-out bear on the algorithm.

Dentella, Günther and Leivada asked three models for 2,400 grammaticality judgements on
eight phenomena, from plural attraction to negative polarity items. Accuracy was above
chance but variable for grammatical items and *below* chance for ungrammatical ones; answers
were unstable, all models showed a yes-bias, and repetition did not help, in contrast to 80
humans on the same tasks [@dentella2023systematic] [Marr:C]. Hu, Mahowald, Lupyan, Ivanova
and Levy re-evaluated the same 80 sentences by comparing string probabilities within minimal
pairs (sentences that differ only in grammaticality) instead of prompting for judgements,
and found that the models "not only achieve high accuracy overall, but also capture
fine-grained variation in human linguistic judgments" [@hu2024language] [Marr:C]. Leivada,
Günther and Dentella reply that applying different evaluation standards to humans and
models "overestimates AI performance" [@leivada2024reply], and warn against unlicensed
generalisations from tasks diagnostic in humans [@leivada2024evaluating] [Marr:C].

In a comprehension study of seven models and 400 humans on short texts built from
high-frequency constructions, accuracy averaged across models was "at chance"; three models
were individually above chance (the best at 0.83) and at least one below, and the models
wavered between repetitions and made "distinctly non-human errors". The authors suggest this
"may be due to" the lack of "a compositional operator for regulating grammatical and
semantic information" [@dentella2024testing] [Marr:C]. A text-to-image model tested on ten
phenomena, including binding, passives, negation and quantification, performed "at or near
chance", unlike young children [@leivada2023dall] [Marr:C]. A reasoning-trained model passed
some tests that rely on surface statistics but failed to generalise basic phrase-structure
rules, failed on comparatives with illegal cardinality comparisons ("Escher sentences"), and
appeared "incapable of representing multiple parses" [@murphy2025fundamental] [Marr:C]. On
nested agreement, LSTM language models were below chance on the embedded long-range
dependency where humans were above chance [@lakretz2021mechanisms], and Transformers fell
below chance when three words were added to an embedded dependency
[@lakretz2022transformers] [Marr:C]. The LSTM failure was predicted from an identified
single-dependency mechanism (Section 8.4).

**Interpretation.** The Dentella–Hu exchange shows that a model's "judgements" depend on the
read-out, and neither read-out measures a grammar [Marr:C]: probability comparisons measure
the likelihood of strings in an E-language, which Katzir and Leivada et al. argue is
distinct from grammaticality [@katzir2023large; @leivada2025large] (the second a preprint),
and prompted judgements add instruction-following noise. The failures that matter most are
structural and compositional, bearing on hierarchical compositionality and role–filler
binding [Marr:C/A; linking inference: a systematic failure on a class of structures that
survives a change of read-out is evidence that the procedure lacks the operation that builds
them]. The nested-agreement failures meet that condition best, because a mechanism predicts
them. No reply to the comprehension study was found, and most symbolic-side tests use closed
commercial models whose training data are unknown, so repeatability across versions is not
established.

**Open problem.** Whether the yes-bias and instability survive identical read-outs and
repetition protocols for humans and models.

## 8. Counter-evidence: hierarchical syntax inside language models

**Thesis.** Trained language models show substantial structure-sensitivity in behaviour
[Marr:C], and probes and causal interventions find sparse, construction-specific mechanisms
that use hierarchical information [Marr:A]. This is the strongest counter-evidence to the
claim that models represent only strings. The symbolic camp answers that the mechanisms are
bounded and none is shown to be recursive, that probing critiques remove much of the
correlational evidence, and that the causal evidence leaves two readings open.

### 8.1 Behaviour

LSTMs trained with explicit number supervision tracked subject–verb agreement across
intervening material, though errors rose when sequential and structural cues conflicted and
rose sharply under a plain language-modelling objective [@linzen2016assessing]; LSTM language
models later tracked agreement in nonsensical "colorless green" sentences in four languages
[@gulordava2018colorless] [Marr:C]. These results underlie claims of formal competence
[@mahowald2024dissociating]. Targeted minimal pairs found LSTMs far below humans on many
constructions [@marvin2018targeted]; on BLiMP (67 paradigms of 1,000 minimal pairs) accuracy
was 88.6% for humans, 83.0% for GPT-2 and 61.2% for a 5-gram model, with island effects
hardest [@warstadt2020blimp] [Marr:C]. Across twenty model and data combinations of 1 to 40
million words, architecture mattered more than data size and perplexity dissociated from
syntactic generalisation [@hu2020systematic]; recurrent neural network grammars, which build
explicit structure, beat matched LSTMs on polarity licensing and filler–gap dependencies
[@wilcox2019structural] [Marr:A; linking inference: architectures that encode tree structure
perform better on structure-dependent tests].

### 8.2 Probes and interventions

A linear transformation of contextual embeddings makes squared distance approximate
parse-tree distance and squared norm approximate tree depth [@hewitt2019structural];
individual attention heads track specific syntactic relations [@manning2020emergent]; and a
probe that reads relation type and direction from angles and distances recovers dependency
labels and direction [@diegosimon2024polar] [Marr:A].

Causal evidence is stronger than decoding. In a trained LSTM language model, long-distance
number information was carried largely by two "number units"; ablating either brought
agreement in incongruent conditions to around chance (from 87.2% to 54.2% for the singular
unit), and a separate syntax unit tracked the dependency and gated them; the authors
conclude that such models are, "to some extent, implementing genuinely syntactic processing
mechanisms" [@lakretz2019emergence] [Marr:A]. Causal mediation found two agreement
mechanisms depending on sentence structure, and larger models did not necessarily show
stronger syntactic preferences [@finlayson2021causal]. Counterfactual interventions on
whether a word is inside a relative clause changed agreement predictions as grammar
predicts [@ravfogel2021counterfactual]; removing a property and measuring the effect shows
whether it is used, not just decodable [@elazar2021amnesic] [Marr:A].

### 8.3 The critiques of probing

Expressive probes reach high accuracy on control tasks that assign random labels to word
types, so selectivity, the gap between task and control accuracy, is the better measure
[@hewitt2019designing]; decodable information is not necessarily used information, which
interventions test [@belinkov2022probing]. Syntactic probes did worse on Jabberwocky
sentences, well formed but meaningless, in every setting; they mostly still beat baselines,
but their lead shrank substantially (by 53% for one probe on BERT), so they "do not properly
isolate syntax" [@maudslay2021syntactic]. Models encode properties their training task does
not need, which calls "into question the interpretation of absolute claims on probing tasks"
[@ravichander2021probing]; and models pretrained on shuffled word order did surprisingly well
on some parametric syntactic probes, though markedly worse on minimal pairs
[@sinha2021masked] [Marr:A].

### 8.4 The symbolic camp's response, and what remains

The response has four parts. First, the best causal evidence shows sparse,
construction-dependent mechanisms, and the documented one has a capacity of one long-range
dependency: it predicted, and testing confirmed, failure on nested constructions
[@lakretz2019emergence; @lakretz2021mechanisms; @lakretz2022transformers] [Marr:A]. No
intervention study shows a mechanism that keeps two or more nested long-range dependencies
separate. Second, in the 2020 BLiMP evaluation the largest gaps were on islands, with polarity
licensing and quantifiers also hard [@warstadt2020blimp], but later
factorial tests found filler–gap dependencies and islands acquired [@wilcox2024using], so
this part of the reply rests on the data-matched failures of Section 6. Third, networks
without priors learn agreement as readily in unnatural structures and lack a unified
agreement representation [@mitchell2020priorless], and their errors are failures of
knowledge rather than of resources [@katzir2023large] [Marr:A]. Fourth, structural
generalisation to unseen configurations remains hard without built-in structure (Chapter
09). Pretrained sequence-to-sequence models "achieve very low accuracy in generalizing to
linguistic structures that were not seen in training" [@yao2022structural]; fine-tuned T5
models scored 0–5.3% on the structural cases of a semantic-parsing benchmark
[@kim2022uncontrolled] (preprint); and with standard logical forms every Transformer scored
0% on deeper centre embedding, where a compositional parser scored 99.5–100% [@li2023slog]
[Marr:C]. Three qualifications apply: with variable-free logical forms pretrained models
exceeded 70% overall, though deeper centre embedding stayed below 10%, and the parser scored
0% on two other cases [@li2023slog]; some failures trace to incidental features of the
logical forms [@wu2023recogs]; and a hand-written program compilable into a transformer
solves the structural splits [@bruns2025exploring] (preprint), which shows that a
transformer-expressible procedure exists, not that training finds it [Marr:A].

The residual is real: interventions show causal use of hierarchical information
[@ravfogel2021counterfactual; @finlayson2021causal], and two readings remain open [Marr:A].
The mechanisms may be a bounded approximation to a symbolic grammar, as a performance system
would be, or a different, non-recursive solution that coincides with grammar on common
constructions. Pavlick argues that recent empirical work undermines the
assumption that models lack symbolic structure, so ruling them out as models of human
language understanding on that ground, or for lack of grounding, is premature; the matter is
"first and foremost an empirical question" [@pavlick2023symbols]; Smolensky and colleagues
argue that compositional structure can be encoded in continuous vectors, as in
tensor-product representations [@smolensky2022neurocompositional] [Marr:A/I; the link is an
implementational encoding of a classical algorithm]. The classical position accepts
networks that implement a classical architecture [@fodor1988connectionism], but holds that
an architecture which merely permits systematic representations has not explained
systematicity [@fodor1990connectionism] (Chapter 01). Causal abstraction could decide
between the readings (Chapter 12).

**Open problem.** Whether causal intervention can find, in any trained language model, a
mechanism that keeps two nested long-range agreement dependencies separate.

## 9. Form and meaning

**Thesis.** The argument that a system trained only on form cannot learn meaning concerns the
relation between expressions and the world [Marr:C]; the generative argument concerns the
procedure that maps forms to interpretations [Marr:A]. Replies to the first do not touch
the second.

Bender and Koller define meaning as the relation between linguistic form and something
outside it, such as communicative intents or the world, and argue that a system trained only
on form "has a priori no way to learn meaning" [@bender2020climbing] [Marr:C]. Merrill and
colleagues show that where "the same expression can take different values in different
contexts", emulating meaning from textual assertions "can become uncomputable"
[@merrill2021provable] [Marr:C].

*Challenges.* Models may capture aspects of meaning through conceptual role, the relations
among internal states [@piantadosi2022meaning] (preprint); reference may be "probably
learnable from raw text alone", because higher-order co-occurrence structure is stable
across languages and modalities [@sogaard2023grounding]; and model states may achieve
referential grounding by meeting teleosemantic conditions [@coelhomollo2026vector]
[Marr:C]. No direct reply by Bender and Koller to Søgaard or to Coelho Mollo and Millière was
found.

*The symbolic position.* Insensitivity to underlying meaning [@dentella2024testing] and
failures to compose syntax into meaning [@leivada2023dall; @murphy2025fundamental] are the
empirical counterpart of the form–meaning argument. In the generative version meaning is
fixed by mind-internal hierarchical structure, not by externalised strings
[@bolhuis2026large] [Marr:C/A], and well-formedness has long been distinguished from
probability: "colorless green ideas sleep furiously" is grammatical and improbable
[@chomsky1957syntactic] [Marr:C].

*Interpretation.* A model could match string distributions without building hierarchical
structure, or build structure without reference. Conceptual-role and grounding replies
concern reference; a conceptual-role semantics still needs role–filler binding and
systematic composition, which is where the failures of Section 7 concentrate [Marr:A].

**Open problem.** Whether a model's interpretation of novel combinations stays stable across
repetitions and read-outs when content words are replaced by unseen strings.

## 10. What a language model would have to show

**Thesis.** The literature yields a set of necessary conditions for treating a language model
as a model of I-language rather than of E-language strings. None is sufficient alone, and no
tested model meets them all: tested models fail C1, and several conditions are untested
[Marr:C/A]. The list is note 10's synthesis; no single paper states it as a checklist.

An I-language pairs hierarchical structures with sound and meaning [@chomsky1986knowledge;
@everaert2015structures]. A grammar's *weak generative capacity* is the set of strings it
generates; its *strong generative capacity* is the set of structures it assigns. A model's
string behaviour can match an I-language's weak generative capacity without sharing its
strong generative capacity: behaviour can test the first, and only an internal analysis can
establish the second [Marr:A/I; the link is an abstraction map from network states to
derivations].

**Table 4. Conditions for a model of linguistic competence.**

| Condition | Content | Sources | Level | Current status |
|---|---|---|---|---|
| C1 Matched-data generalisation | Reach children's generalisations (structure dependence, ATB, parasitic gaps, islands) from child-sized input | @katzir2023large; @lan2024large; @yedetore2023poor; @kodner2023linguistics; @frank2023bridging | A | Not met for ATB and parasitic gaps; contested for islands [@wilcox2024using] |
| C2 A boundary of the right shape | Asymmetry between matched constituency- and count-based dependencies, across languages, not reducible to complexity or locality, and not shrinking with model size | @hunter2025kallini; @ziv2026biasless; @yang2025anything; @bowers2026studies; @janarthan2026transformers; @jia2026scaling | C/A | Untested in the required form |
| C3 Competence–performance separation | Errors on hard constructions recover with more resources, like performance errors | @katzir2023large; @fox2024large; @lakretz2021mechanisms | C/A | Untested |
| C4 Grammaticality independent of likelihood | Well-formedness represented separately from string probability | @chomsky1957syntactic; @katzir2023large; @leivada2025large | C | Evidence against (preprint) |
| C5 Mechanistically verified structure | Internal causal structure implements the grammar's categories and operations, with an abstraction map to derivations | @mitchell2020priorless; @milliere2026keeping; @mccoy2026strange; @kodner2023linguistics | A/I | Partial and bounded mechanisms only |
| C6 Compositional form–meaning mapping | Stable interpretation of novel combinations across repetitions and read-outs | @dentella2023systematic; @dentella2024testing; @leivada2023dall; @bender2020climbing | C/A | Not met in tested systems |
| C7 Explanatory adequacy | An interpretable explanation of universals and the course of acquisition | @kodner2023linguistics; @rawski2023modern; @lidz2026llms; @culbertson2026language; @dupre2021deep | C | Not met |
| C8 Neural linking (optional) | Predicts selective neural signatures of structure beyond length, position and static embeddings | @feghhi2024large; @musso2003broca; @tettamanti2002neural | I | Not shown |

C1 to C4 and C6 are behavioural and testable now [Marr:C/A]; by Section 5.3, a behavioural
asymmetry satisfies C2 only as a necessary condition, because the human signature is
selective recruitment [@musso2003broca; @tettamanti2002neural], whose model-internal
analogue belongs to C5. C5 is where the I-language/E-language distinction becomes
operational. Without an abstraction map from network states to derivations, a model at most
*implements* an I-language that must be stated independently, which is Kodner et al.'s
point that a separate theory is required [@kodner2023linguistics] [Marr:A/I]; causal
abstraction could supply the map [@milliere2026keeping] (Chapter 12), and current evidence
meets C5 only for single, bounded constructions (Section 8).

If a model met C1 to C6, the principled response, stated by Katzir and by McCoy, would be
that its inductive biases and representations *are* a theory of the language faculty,
perhaps a novel one, to be stated and evaluated as such [@katzir2023large;
@mccoy2026strange] [Marr:C], which would vindicate the claim that competence is a structured,
biased, mind-internal system. Pro-model authors hold that dismissing models via the
competence–performance distinction "may be premature" [@milliere2024language], that deep
networks should be treated as theories predicting acceptability [@baroni2022proper], and
that the question is empirical [@pavlick2023symbols] [Marr:C]; the conditions specify what
that empirical case must contain.

## Summary

- [Marr:I] In adults a language-selective network is separable from the multiple-demand
  and theory-of-mind networks, and arithmetic, deduction and belief reasoning survive
  acquired aphasia, though relational reasoning and dimension-selective categorisation do
  not. With stated linking premises this licenses only a necessity claim at [Marr:A], not
  that thought lacks language-like constituent structure.
- [Marr:C] Fluent text is therefore no evidence of reasoning, and functional competence in
  language models is patchy: theory-of-mind successes on canonical vignettes often fail
  under premise-relevant perturbations. Because Mahowald et al.'s "formal competence"
  includes statistical regularities, string-level success does not establish an I-language.
- [Marr:A/I] Human impossible-language evidence supports a boundary on attainable grammars,
  in learnability (A) and Broca's-area recruitment (I), but rests on few, small studies, and
  BA44's selectivity for non-rigid rules extends beyond language.
- [Marr:A] "Equal facility" for possible and impossible languages is false as stated, but
  Kallini et al.'s graded differences do not isolate structure dependence, fail to
  generalise across nine languages and track complexity and locality. The matched
  constituency-versus-count contrast has not been tested in any model, and a learning-speed
  difference is not the analogue of human neural selectivity [Marr:I].
- [Marr:A] The strongest case that language models are not theories of I-language is
  data-matched failure on ATB, parasitic gaps and auxiliary inversion from child-sized
  input, with no competence–performance or grammaticality–likelihood distinction [Marr:C].
- [Marr:C] Symbolic-side behavioural tests report instability, a yes-bias and failures on
  nested dependencies and syntax-to-meaning mapping, but results depend on the read-out; the
  form–meaning argument about reference leaves the generative argument about structure
  building [Marr:A] untouched.
- [Marr:A] Language models use hierarchical information causally, but the mechanisms found
  are sparse and construction-specific, the best-documented one handles one long-range
  dependency at a time, and probing critiques remove much of the correlational evidence.
- [Marr:C/A] A model of linguistic competence would need matched-data generalisation, a
  correctly shaped possible/impossible asymmetry, a competence–performance separation,
  grammaticality independent of likelihood, verified structure with an abstraction map to
  derivations, and compositional form–meaning mapping. Tested models fail the first; the
  rest are unshown.

## Open questions

- Does any architecture show a categorical learnability asymmetry between constituency-offset
  and count-offset marker placement, matched as Hunter (2025) specifies, across at least
  eight typologically diverse languages, with complexity and information locality
  controlled?
- With preregistered rule sets, individual-subject localisers and n > 40, does the
  Broca's-area signature for possible versus impossible rules replicate in adults and
  school-age children, and is it confined to the language network?
- Trained on about 10⁷ to 10⁸ words of child-directed speech, does any network without an
  explicit hierarchical bias acquire ATB and parasitic-gap constraints?
- Given extra computation (more layers, recurrence or test-time resources), do a model's
  errors on centre-embedded or nested-agreement sentences recover as human performance
  errors do?
- Can causal abstraction find a single number variable that mediates agreement across
  natural *and* unnatural structures, contrary to Mitchell and Bowers (2020), or a mechanism
  that keeps two nested long-range dependencies separate?
- Under identical read-outs and repetition protocols for humans and models, do the yes-bias
  and instability reported by Dentella et al. (2023) survive?
- Do people with severe aphasia *generate* valid conclusions from verbal premises at control
  level, and do their relational-reasoning deficits disappear when verbal working-memory
  demands are removed?
- Does a model's internal state predict the language network's *selective* response to
  structure (possible > impossible rules) beyond sentence length, position and static
  embeddings?
- When content words are replaced by unseen strings, does a model's interpretation of novel
  combinations (agent and patient, scope, binding) stay stable across repetitions and
  read-outs, and match children's interpretations of the same items?

## Review log

### Evidence and honesty review

- Citation keys: all 155 keys checked; each is in `bibliography/references.bib` with verification `verified` or `corrected`.
- Spot-checks against abstracts or full text (OpenAlex, PubMed, PubMed Central, arXiv, Crossref): Mahowald et al. 2024, Fedorenko et al. 2011, Varley et al. 2005, Kean et al. 2026, Tettamanti et al. 2002 and 2009, Musso et al. 2003, Moro et al. 2023, Culbertson and Adger 2014, Ambridge et al. 2008, Mitchell and Bowers 2020, Kallini et al. 2024, Hunter 2025, Ziv et al. 2026, Yang et al. 2025, Xu et al. 2026, Janarthan et al. 2026, Jia et al. 2026, Bowers and Mitchell 2026, Kallini and Potts 2026, Katzir 2023, Kodner et al. 2023, Lan et al. 2024, Wilcox et al. 2024, Yedetore et al. 2023, Mueller and Linzen 2023, Dentella et al. 2023 and 2024, Hu et al. 2024, Kosinski 2024, Lakretz et al. 2019 and 2022, Schrimpf et al. 2021, Feghhi et al. 2024.
- §1: Mahowald et al. definitions confirmed against the PubMed Central author manuscript; the hedge on the wording was updated.
- §2.1: Apperly et al. stated as a single patient, with non-verbal second-order false belief and the authors' open role for belief-report semantics (verification record).
- §2.3: Restored Reverberi et al. (2007), conclusion generation activating left BA 44/6 and BA 40, as a challenge to the open "generation" alternative; Monti and Osherson's concession is now attributed to them.
- §2.3: "Lesions secure the null premise, localisers secure selectivity" softened to the gap note's "supports more strongly" and "answers the selectivity objection".
- §2.3: Watumull's reply restated as the verified full text gives it: the competence–performance argument against dissociation studies, with "primarily" as the only quoted word. The unsupported clause about communicative use was removed.
- §2.3: Cross-domain priming flagged as provisional: no preregistered, independent, large-sample replication is recorded, and most replications include Scheepers. "Action structure" corrected to "structured action descriptions".
- §2.3: The Hauser and Watumull Universal Generative Faculty is described as one candidate generative engine; the paper's verified record does not support a claim about where it sits in the brain.
- §3: Strachan et al. limited to the three tests on which GPT-4 matched humans, with the faux-pas exception. De Haan et al.'s robustness claim narrowed to their actual comparisons, with the authors' "robustness, not a new ability" reading. Prakash et al. qualified to simplified stories, with generalisation preliminary. "Restores robustness" (Sclar et al.) changed to what the source reports.
- §3: Feghhi et al. restated per dataset ("sentence position", not "word position", on the main fMRI dataset). Restored the small residual they attribute to contextual representations of sentence structure.
- §4: Ambridge et al. misrepresented: the chapter said children do not make the canonical structure-independent error, but the abstract reports occasional structure-dependence errors. Rewritten with the note 02 observation and the symbolic reply.
- §4: "Unreal rules are harder" restored as a genuine limit; note 02 says only the non-linguistic-systems reading is Smith et al.'s prediction.
- §4: The Smith et al. quotations are flagged as resting on note 02's full-text reading, which the verifier could not re-check.
- §4: "No response from the Moro group" corrected: Moro co-authored Tettamanti et al. (2009), whose authors read it as a domain-general "grammar without words".
- §5.1: Mitchell and Bowers no longer called "the empirical source" of the equal-facility claim; the chapter now says the essay's online text linked the claim to them.
- §5.2: Hunter "shows" changed to "argues", and the Bowers and Mitchell falsification inference is attributed to them. Added Xu et al.'s own conclusion (typologically aligned preferences). Kallini and Potts's main claim ("strong potential as investigative tools") restored, and the "implicitly grants" inference marked as note 10's.
- §6: Mueller and Linzen given their setup (encoder–decoder pretraining, then fine-tuning) and the authors' data-efficiency conclusion.
- §7: Dentella et al.'s human comparison (n = 80) added. Leivada et al. (2025) marked as a preprint in the text and in Table 5.
- §8: "Bounded and non-recursive" softened to "no recursive mechanism yet found". Hu et al. (2020) data range stated.
- §8.2: Lakretz et al. (2019) ablation corrected to one unit at a time, and the authors' conclusion ("to some extent ... genuinely syntactic processing mechanisms") restored.
- §8.4: BLiMP "gaps persist" re-dated to the 2020 evaluation, with Wilcox et al.'s later island acquisition noted. SLOG 0% qualified to standard logical forms, with the variable-free results and the compositional parser's own 0% cases restored.
- §8.4: Pavlick's substantive counter-argument restored: recent evidence undermines the "lacks symbolic structure" objection.
- Summary: ToM and mechanism bullets aligned with the corrected text ("best-documented mechanism", reasoning-model robustness).
- Framing (charter §4.1): no sentence frames cognition in any of the excluded ways, and there is no scaling narrative or deflationary framing. Schrimpf et al. is used only as a refuted target, and the Jia et al. size result is used only against the claim that a language model has a human-like boundary.

### Argument, levels and coverage review

- §1: Chapter thesis on impossible languages corrected from "survives" to "unrefuted because untested in any language model", matching §5.
- §2: Thesis and necessity claim narrowed to what survives aphasia; the lesion-to-procedure inference now states its link (I to A).
- §2.3: Coverage: added gap note 15's lesion counter-evidence (Baldo et al. 2005, 2010, 2015; Lupyan and Mirman 2013); the necessity claim is now confined to arithmetic, deduction, belief attribution and Kean et al.'s logic tasks.
- §2.2: Conclusion about incremental constituent building tagged A/I with the parser-model link; BA44 defined at first use.
- §2.3: "This divides the symbolic camp" moved so it no longer labels Fedorenko, Piantadosi and Gibson as symbolic-camp authors; Hauser and Watumull restored as "one candidate", per the honesty review.
- §3: Thesis linked to Section 2.2 and to Sections 7 and 8; interchange intervention defined; ToM paragraph compressed with all qualifiers kept; open problem added.
- §4: Thesis states the learnability-to-algorithm linking inference used for A tags here and in §5; the poverty-of-the-stimulus reply now points to §6 instead of repeating it.
- §4: Table of human impossible-language paradigms removed as duplicating the prose; later tables renumbered (the earlier log's "Table 5" refers to the old numbering).
- §5.1: Thesis no longer says the narrow claim "survives"; it says it is untested, so the studies against it do not refute it.
- §5.2: Perplexity, surprisal, WordHop and NoHop defined; Yang et al. corrected (Universal 20 separated by generalisation, not perplexity); size result (Jia et al., preprint) given its own subparagraph.
- §5.3: Table 2 Culbertson row and new capacity row added; the "second consequence" corrected: in Smith et al. structure-dependent impossible rules were mastered by controls, so the human boundary separates rule types, not learning rates.
- §6: Thesis maps Bolhuis et al.'s three reasons onto the five arguments and states the APS linking inference; filler–gap, island and parasitic gap defined; "Heinz objects" corrected to Heinz and Rawski; Mueller and Linzen tagged A by that link; earlier debate (Pater; Linzen; Rawski and Heinz; Baroni) added.
- §7: Behavioural results retagged C (were A); minimal pair defined; interpretation states the read-out-invariance linking inference; LSTM failure linked to the mechanism in §8.4.
- §8: Table of internal evidence removed as duplicating §8.2–8.3; SLOG and Pavlick passages compressed with every honesty-review qualification kept.
- §9: Ambiguous "either" replaced by the named replies (Søgaard; Coelho Mollo and Millière).
- §10: Thesis says tested models fail C1 and several conditions are untested; C2 adds the model-size criterion.
- Summary: cut from 10 to 8 bullets; added §7 and §9 conclusions; Marr tags corrected (ToM bullet C, human impossible-language bullet A/I).
- Open questions: aphasia question extended to relational reasoning under reduced verbal working memory; form–meaning question added.
- Length: body reduced from about 10,450 to under 9,000 words by compressing every section; no citation key and no honesty qualifier was removed.
- Cross-references: "Chapter 01, 02, 07, 09, 11, 12, 13" checked against `docs/03_search_plan.md`; all match.
