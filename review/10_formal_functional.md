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
count-based rules, is unrefuted because no study has tested it, in language models or, as
far as a search could find, in human learners (Sections 4 and 5). The human evidence is
itself weaker as a boundary on learnability than it is usually reported to be: adults
learned most of the count-based rules tested to high accuracy, and the clearest human contrast lies in
neural recruitment and processing (Section 4). Section 10 states what an LLM would have to
show to model linguistic competence.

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
from the domain-general multiple-demand (MD) network and from the ToM network [Marr:I].
When language is lost or blocked, landmark-geometry reorientation and structure-dependent
calculation survive on convergent evidence that is thin in each line and not independently
replicated; formal deduction has weaker support (one stimulation study of 15 adults, two
aphasic patients who were given no purely deductive task, and imaging that reports
non-engagement and is contested);
belief attribution, event semantics and visual recursion rest on single cases or single
studies; and relational matrix reasoning and some categorisation are impaired in aphasic
groups, although two selected cases scored above age norms on matrix reasoning
[Marr:A/I]. With stated linking premises this supports only a necessity claim, as strong
for each capacity as its evidence: the inferential core of these capacities does not
require the language network's computations [Marr:A]. It does not show that thought lacks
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
direct recent test combined imaging with two patients. In 29 healthy adults (17 to 23 per
task) with individually localised language regions, the language network did not respond to deductive
difficulty in syllogisms (with words or with nonwords) or to matrix-reasoning difficulty,
and responded only weakly, though reliably, to rule induction (its response to sentences
was more than four times stronger); induction recruited the MD network, and the syllogism
contrast engaged neither network but frontal and parietal regions found by a whole-brain
search. Two men with severe agrammatic aphasia, with large left inferior frontal and
temporal lesions and sentence comprehension at or below chance, performed like 40
age-matched controls on number-list rule induction and above age norms on matrix
reasoning. The syllogism task, being verbal, was not given to them, so no purely deductive
task was tested in aphasia; matrix reasoning "taxes both deductive and inductive
reasoning" [@kean2026evidence] [Marr:I]. Two people with global aphasia also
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

*Language regions in deduction.* The imaging evidence is contested. Monti and colleagues
found deductive load engaging "core" regions in left rostral and medial frontal cortex
outside the language areas [@monti2007functional; @coetzee2018core], and inference with
sentential connectives recruiting those regions while matched linguistic inference
recruited perisylvian cortex [@monti2009boundaries] [Marr:I]. Content-based syllogistic reasoning,
by contrast, recruited a left temporal system [@goel2000dissociation], and a meta-analysis
of 28 studies (382 participants) found the left inferior frontal gyrus consistently
recruited and Monti's core regions (left rostrolateral prefrontal cortex and medial BA 8)
not; its authors judged this to fit Goel's account better than Monti's, while conceding
that the data cannot give "definitive evidence" of syntactic processing [@prado2011brain]
[Marr:I]. Monti and Osherson reply that language's role "is confined to an initial stage in
which verbally presented information is encoded as non-verbal representations"
[@monti2012logic] [Marr:A/I]. In their revised manuscript (the published text was not
reachable, so the page numbers are the manuscript's), they argue that Goel et al.'s
baseline allowed deduction before the conclusion appeared and did not filter out reading
(§1.2.3, pp. 5–6); that the left inferior frontal site Prado et al. found for conditional
(modus tollens) arguments lies in a medial "deep frontal operculum" proposed to serve
articulatory planning and subvocal rehearsal, not in the lateral sections implicated in
syntax (§3.2, p. 14; [@prado2010recomposing]); and that "prefrontal patients with preserved
language skills" are impaired on elementary deductions, which "seems to indicate that
linguistic resources are not sufficient for deductive inference" (§4, p. 15)
[@monti2012logic]. In the lesion study
they cite, left lateral and medial frontal lesions impaired elementary deduction and right
frontal lesions did not; left lateral patients were impaired only when working memory was
also impaired, medial patients whatever their working memory, and medial patients also lost
metadeductive sensitivity to proof difficulty [@reverberi2009cortical] [Marr:A/I]. Because
Monti and Osherson describe these patients as having preserved language and no aphasic
group is reported, the study shows that language is not sufficient for deduction and that
deduction depends on non-linguistic frontal resources; it does not test whether deduction proceeds
without language [Marr:A/I; linking inference: impaired deduction with spared language (I)
shows that language is not sufficient (A); only spared deduction with impaired or blocked
language bears on necessity]. Imaging, on either side, shows whether the language network
is engaged, not whether it is needed. The necessity test comes from elsewhere: in 15
healthy adults, continuous theta-burst inhibition of left BA44 impaired linguistic
reasoning but not deduction, a result its authors call "preliminary causal evidence" that
needs a larger sample, and the study inhibited one region of the network
[@coetzee2022dissociating]; and Kean et al.'s two aphasic patients succeeded on rule
induction and matrix reasoning but were given no purely deductive task [@kean2026evidence]
[Marr:I]. Against the imaging that favours a linguistic role, group-averaged imaging can
blur adjacent language-selective and MD regions [@fedorenko2012language], and reverse
inference from activation to process is weak where selectivity is low
[@poldrack2006cognitive] [Marr:I]. One small stimulation study and indirect aphasia data
thus support a necessity claim, more weakly than for reorientation or arithmetic: the
inferential core of deduction does not require the language network [Marr:A/I; the link
runs from a dissociation (I) to inferential procedures that do not use the network's
computations (A)]. The aphasia support is indirect, because the patients' only task with a
deductive component also taxes induction and, on note 15's reading, visual pattern
analysis, and the authors call for "nonverbal versions of purely deductive tasks"
[@kean2026evidence]. For deduction the claim therefore rests on one stimulation study of 15
adults and indirect two-patient aphasia data, neither independently replicated, with which
the imaging of non-engagement is consistent without testing it; and it covers only the
inferential core:
language regions may still serve verbal encoding, content-laden reasoning and the generation of conclusions [@goel2000dissociation;
@reverberi2007neural]. Generating conclusions from conditional and disjunctive premises
produced inference-specific activity in left frontal BA 44/6 and parietal BA 40
[@reverberi2007neural] [Marr:I]. Monti and Osherson raise the possibility that having to
*generate* rather than evaluate a conclusion engages linguistic mechanisms, and argue
against it: it "cannot explain" why the generation task of Prado et al. did not activate the
inferior frontal sections reported by Reverberi and colleagues (§4, p. 15)
[@monti2012logic]. They do not concede it, but the empirical question stays open, because
neither conclusion generation nor any purely deductive task has been tested in severe
aphasia. The dispute over whether "language is widely distributed throughout the brain" or
a core, selective network [@drijvers2025language; @fedorenko2025reply] [Marr:I] bears on how
cleanly formal competence can be localised, not on the stimulation and aphasia evidence for
necessity.

*Lesion counter-evidence.* Not every form of reasoning survives aphasia. People with severe
agrammatic or global aphasia reoriented using landmark and geometric cues like healthy
controls, even during a concurrent verbal task [@bek2010language] (a small lesion series),
and in healthy adults verbal shadowing disrupted reorientation only with incidental
learning or unclear instructions, and not in a larger room, and spatial tasks disrupted it
at least as much, in studies from more than one laboratory [@ratliff2008language;
@hupbach2007spatial; @bek2013dual], so the dual-task evidence is mixed and is not a
replicated test of necessity; Kean et al.'s two aphasic
patients performed like controls on rule induction and above age norms on matrix reasoning
[@kean2026evidence] [Marr:A/I]. But among 107
left-hemisphere stroke patients, those with aphasia were disproportionately impaired on the
relational items of Raven's matrices, with deficits mapped to left middle and superior
temporal gyri and inferior parietal lobule [@baldo2010relational]; card-sorting and Raven's
scores tracked language comprehension and naming, and articulatory suppression impaired
healthy adults on card sorting [@baldo2005problem]; and people with aphasia were selectively
impaired at categorising along a single dimension, in proportion to their naming deficit
[@lupyan2013linking] [Marr:A/I]. The necessity claim therefore holds on convergent but
thin evidence, which no laboratory has independently replicated, for landmark-geometry
reorientation (one small lesion series, with dual-task evidence that is mixed) and for
structure-dependent calculation (three men with severe agrammatism and algebra in one
further case from the same laboratory [@varley2005agrammatic; @klessinger2007algebra],
with imaging that shows arithmetic, algebraic syntax (one study) and advanced mathematics
sparing the language network [@fedorenko2011functional; @monti2012thought;
@amalric2016origins], which bears on engagement and does not test bracketed calculation as
such); on weaker evidence for formal deduction
(above); and only as single-case or single-study extensions for belief attribution (three
single cases [@varley2000evidence; @varley2001severe; @apperly2006intact]), event semantics (two patients [@ivanova2021language]) and visual
recursion (one dual-task study in healthy adults, which blocks verbal resources but does
not remove the language network [@martins2015representing]). It does not hold for
reasoning in general, nor for the retrieval of exact arithmetic facts, which bilingual
training studies indicate are stored in a language-specific format [@dehaene1999sources;
@spelke2001language] [Marr:A]. On matrix reasoning the two sets of results disagree about
one task family in different samples: Kean et al.'s two patients scored above age norms,
whereas the aphasic patients in Baldo et al.'s group of 107 were disproportionately
impaired on its relational items. The open question is why two selected cases differ from
a group, not why formal logic and matrix reasoning differ, and no analysis compares the
samples. Kean et al. reply that profound linguistic impairment is rare, so evidence of
intact cognition in such cases is "precious and important, even if it comes from a handful
of participants"; that patients with milder aphasia would be less informative because they
might be "relying on the remaining portions of the language network"; and that
correlations between language and cognitive impairment can reflect "the proximity between
the language areas and other cognitive areas", since stroke damage "does not respect
functional boundaries", so dissociations weigh more than associations [@kean2026evidence].
That the relational deficits lie in verbal working memory or inner speech is Baldo and
colleagues' suggestion [@baldo2015impaired], not a tested account. The reply from those
who hold that a non-linguistic code comes first is that fluid-intelligence loss tracks
damage to the MD network rather than to the language network: in 80 patients, lesion
volume weighted by MD maps, but not by language maps, predicted the fluid-intelligence
deficit, with the opposite pattern for verbal fluency [@woolgar2018fluid] [Marr:I]. That
result concerns a fluid-intelligence score and network-weighted lesion volume, whereas
Baldo et al. analysed relational items and lesion sites, so the two have not been
reconciled.

*From network to format.* From imaging in 29 adults and the two aphasic patients, Kean et
al. conclude that "the language of thought is not natural language", while stating that
their study "does not speak to" a role for language in acquiring logical concepts
[@kean2026evidence], and note 10 read the dissociation as support for a language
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
only a *necessity* claim: the inferential core of adult reorientation and arithmetic and,
on weaker evidence, of deduction (with belief attribution resting on three single cases) does
not require the computations of the perisylvian language network [Marr:A/I]. They do not
show that thought lacks language-like constituent structure, or that it was not built with
the help of language (Chapter 07).

*What the dissociation means for language.* Fedorenko, Piantadosi and Gibson conclude that
language is "primarily a tool for communication" that "reflects, rather than gives rise to"
human cognitive sophistication [@fedorenko2024language]. Chomskyan biolinguists hold that
it is an instrument of thought, a "mind-internal computational system that recursively
generates hierarchical thought structures" [@bolhuis2026large; @everaert2015structures].
Watumull replies that language creates thoughts, "primarily" for communicating with
oneself, and that dissociation studies test the use of linguistic competence, not the
competence itself, so they do not refute the identification of thought with language
[@watumull2024language] [Marr:C]. Recursion outside language narrows the dispute: visual
recursion survived low- and high-load verbal interference [@martins2015representing], and
recursive, structure-dependent arithmetic survives agrammatism [@varley2005agrammatic]
[Marr:A/I]. Bracketing in arithmetic, structure in music and structured action descriptions
were reported to prime relative-clause attachment [@scheepers2011structural;
@vandecavey2016domain] [Marr:A], but the arithmetic effect failed a large-sample
replication. Two replication experiments with Scheepers et al.'s stimuli and design (273
calculus students; the in-person one preregistered) and an exponent-prime variant (108)
found no arithmetic-to-language priming: in the combined replication data shifts were 1–2
percentage points against 5–15 in the original, and Bayes factors favoured the model without
priming by 1.5 to 14.4 times [@tooley2026lack]. In a second laboratory, arithmetic fillers
taken from Scheepers et al. were followed by 42.4% versus 42.2% high-attachment completions
after high- versus low-attachment equations (p = .95) [@lau2023representation] [Marr:A].
Only the arithmetic-to-language direction was retested; the music, action and
language-to-arithmetic effects were not. No reply by Scheepers and colleagues or by other
structural-priming researchers was found (searched 7 December 2026). On note 15's reading,
the moderators reported for the original effect (none in psychology students, none after a
reminder of operator precedence) do not obviously explain the null, since the replication
sampled calculus students without such a reminder, online and in person [@tooley2026lack;
@lau2023representation]. The replicators do not treat the published effects as false
positives; they hold that cross-domain priming may be real but smaller and more fragile than published, its size
probably inflated by publication bias [@tooley2026lack]. Cross-domain priming is therefore
contested. The dual-task and agrammatic-arithmetic results above show hierarchical
structure-building without language; they do not test whether that structure-building uses
a code shared with language, a question the dual-task authors call open
[@martins2017cognitive] [Marr:A]. What bears on a shared code is one exploratory lesion
correlation between visual and linguistic embedding in a mildly impaired cohort
[@martins2019recursive] and the music and action primes, which have not been retested
[@vandecavey2016domain]; BA44's response to non-rigid visuo-spatial rules (Section 4)
[@tettamanti2009syntax] shows a shared locus [Marr:I], not a shared code [Marr:A]. A
domain-general hierarchical structure-building code that language uses but does not own
[Marr:A] is therefore an inference, which note 15 marks as its own, not a result; to call
it the parsimonious reading would be a judgement about that inference, and it now rests on
thinner evidence than before. That divides the symbolic camp: Fodorian theorists can accept
the dissociation outright, whereas Merge-based accounts must locate the generative procedure
outside the perisylvian network. One candidate is the Universal Generative Faculty that
Hauser and Watumull propose as "the source of our expressive power in language,
mathematics, morality, and music" [@hauser2017universal] (Chapter 13); only this title-level
claim is used, because the paper's text and abstract were not accessible.

**Open problem.** Whether purely deductive reasoning, tested non-verbally and in more than
two patients, and conclusion generation, as opposed to evaluation, survive severe aphasia;
why two selected aphasic cases score above age norms on matrix reasoning when aphasic
patients as a group are impaired on its relational items; whether cross-domain
structural priming survives preregistered, large-sample tests in the music, action and
language-to-arithmetic directions; and whether the hierarchical code shared across
language, arithmetic and music is one operation or several isomorphic ones.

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
(Chapters 09 and 11) [Marr:C]. On this chapter's inference, following note 10, the call
for modularity converges with the symbolic camp's architectural proposals, such as
Marcus's call for hybrid architectures [@marcus2020next] (non-peer-reviewed essay) that
represent operations over variables explicitly [@marcus2001algebraic] (Chapter 11). The
convergence is partial: Mahowald et al. allow the modularity to be emergent rather than
built in, and the grounds differ, the dissociation between formal and functional
competence in one case and the demands of generalisation over variables in the other
[Marr:A].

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
favour structure-based rules, on few, small studies, but unequally. Behaviourally, only a
word-counting rule defeated every learner tested; adults learned other count-based and
linear rules to high accuracy, and no human study has set a constituency-defined against a
count-defined offset. The clearest human contrast is neural and in processing speed.

*Behavioural evidence.* Smith, Tsimpli and Ouhalla taught the invented language Epun to
Christopher, a polyglot savant with impaired general ("central") cognition, and to four
controls, first-year linguistics undergraduates. Epun mixed possible rules,
structure-dependent but linguistically impossible rules, and structure-independent rules,
such as an emphatic suffix on "the third orthographic word of the sentence". All learned the
possible rules; "Structure-independent operations proved impossible for everyone", and the
controls "all admitted to being baffled" by the emphatic marker (§5.1, §5.3). The
structure-dependent impossible rules "were within the abilities of the control group but
proved beyond Christopher in the initial stages", though he "made some progress after
prolonged exposure"; the authors attribute the controls' success to central problem solving
[@smith1993learning] [Marr:C/A]. Two qualifications limit the summary that
structure-independent rules defeated every learner. The abstract groups with the counting
rule an agreement rule that "again violated putatively universal generalisations";
Christopher translated that impossible pattern correctly and generalised it, and one of the
four controls "got the agreement (impossibly) correct" (§5.3); the authors attribute
Christopher's success to his unusual sensitivity to morphology. And the authors call their
predictions "partially confirmed", adding that "the paucity of controls makes it impossible
to provide statistically significant comparisons" (§3; Appendix B). The clear human failure
is therefore on the word-counting rule [@smith1993learning] [Marr:C/A]. (The quotations were
checked against a retyped 2001 transcription of the article on a university course site,
not against the typeset *Lingua* version, which was not reachable; the transcription has no
*Lingua* page breaks, so section numbers are given instead of pages.) Adults given
noun-phrase patterns consistent with an order-preserving and a structure-preserving grammar
"overwhelmingly favor[ed] structural similarity over preservation of superficial order"
[@culbertson2014language], and children aged 3 to 5 "unerringly hypothesize
structure-dependent rules" for yes/no questions [@crain1987structure] [Marr:C/A] (Chapter
02).

*The matched contrast in humans.* No human artificial-language study was located that sets
the same marker at a constituency-defined versus a count-defined non-adjacent offset, the
contrast Hunter proposes for language models (Section 5.2); the rules of Smith et al.,
Musso et al. and Tettamanti et al. are stated over counts, positions or linear order, without
matched offsets
[@smith1993learning; @musso2003broca; @tettamanti2002neural; @hunter2025kallini] [Marr:A].
The nearest designs complicate the boundary. Adults recognised finite-state strings better
when function words held fixed positions or always followed a content word, whereas
kindergarten children did better on the flexible and free grammars that match the attested
distribution in natural languages [@nowak2017developmental]; the contrast is position
against adjacency, not constituency [Marr:A]. In a proceedings paper whose peer review was
not established, 120 adults learned a hierarchical grammar with contiguous, embedded
constituents or a "linear" grammar whose units were alternating, non-consecutive positions,
in a language task or a shape-sequence task. Both were learned above chance; the
hierarchical advantage was significant for shapes (81.0% versus 66.0%) but not for language
(69.6% versus 63.5%, p = 0.21), which the authors call "puzzling" and attribute mainly to
task set-up [@srinivas2025pattern] [Marr:A]. A preprint from the same group, read only in
abstract, reports hierarchical structures learned better than non-hierarchical ones "to a
comparable degree" across one linguistic and two non-linguistic tasks, a bias its authors
call domain-general [@harrigan2026preferential] (preprint) [Marr:A]. The Srinivas et al.
result, a single study, counts against the claim that learners exclude non-hierarchical
hypotheses from the outset; the preprint supports a hierarchical learning bias but not its
specificity to language [Marr:A; the link, as in the thesis, is that which rules learners
acquire, and how readily, is evidence about how their learning procedure ranks
hypotheses]. The symbolic camp's standing
reply is that adults can learn unattested patterns with faculties outside the language
system: Hunter grants that "given a simple enough artificial grammar-learning experiment, a
human may show some success at learning and applying a count-based rule, perhaps by
recruiting other mental faculties to the task" (p. 644) [@hunter2025kallini], and Smith et
al. credit their controls' success to central problem solving [@smith1993learning]. On
that reply, and on this chapter's inference rather than Hunter's statement, the decisive
human evidence is the neural and processing signature, not accuracy.

*Neural evidence.* Fourteen adults learning novel rules showed selective activation of a
left network including Broca's area for hierarchical but not rigid-position rules
[@tettamanti2002neural] [Marr:I]. In German speakers who learned real rules of Italian or
Japanese and "unreal" rules built from the same lexicon but violating principles of
Universal Grammar (UG), "Increase of activation over time in Broca's area was specific for
'real' language acquisition only, independent of the kind of language" [@musso2003broca]
[Marr:I]. There were three unreal rules per language: negation after the third word
(Italian and Japanese), questions formed by reversing the whole word string (both), an
indefinite article agreeing with the last noun of the phrase (Italian) and a past-tense
suffix on the second word counting from the right (Japanese) (pp. 775–776). Only three of
the six count word positions (the two negation rules and the Japanese past tense); two are
reversals and one is agreement with the linearly last noun, so comparisons with
count-based impossible languages for models hold for half the set. Behaviourally the
unreal rules were learned to "equally high" accuracy (91.6% and 94%, against 97% for the real rules), though responses
were slower than on the real rules (p. 776), and eight participants were analysed per
language (p. 779). The dissociation is in neural recruitment and response speed, not in
attained accuracy [@musso2003broca] [Marr:I]. When the rigid versus non-rigid contrast was moved to visuo-spatial sequences,
non-rigid rules again activated left BA44 and rigid rules did not; the authors conclude that
"one single 'grammar without words' serves different higher cognitive functions"
[@tettamanti2009syntax] [Marr:I].

**Challenges and responses.** The fMRI studies are few, adult, small (n = 14 in Tettamanti
et al. 2002; 16 in Tettamanti et al. 2009; 8 analysed per language in Musso et al. 2003)
and from one research circle; no independent large-sample replication with
individual-subject localisers has been found [@tettamanti2002neural; @musso2003broca]
[Marr:I]. The Epun study rests on one savant and four controls, and its authors call their
predictions only partially confirmed. "Unreal" rules may also simply be harder: in Musso et
al. they reached slightly lower accuracy and were answered more slowly, so difficulty is not
excluded as a source of the neural difference; that they are handled by non-linguistic
systems, by contrast, is Smith et al.'s own prediction, not a confound.
Two elicited-production studies found that children occasionally make canonical
structure-dependence errors and that their auxiliary-doubling errors track surface
co-occurrences in the input, and concluded that the data do not support structure
dependence as an innate constraint [@ambridge2008structure] [Marr:A]. Note 02
observes that these errors are not systematic and that the argument concerns the source of
the constraint rather than its existence; the reply on the source, the argument from the
poverty of the stimulus, is taken up in Section 6. The main complication is internal: Tettamanti et al. (2009), with Moro as co-author, find the BA44 signature for
visuo-spatial sequences [@tettamanti2009syntax], which weakens the claim that the boundary
is specific to language; no published response from the Moro group to this point was
found [corrected by verifier]. The
result fits the suggestion that the core recursive computation may be domain-general in use
while still human-specific [@hauser2002faculty], and the domain-general hierarchical
learning bias reported above [@harrigan2026preferential] (preprint); the cross-domain
priming of Section 2.3, once offered as convergent evidence, is now contested.

**Open problem.** Whether the Broca's-area signature for possible versus impossible rules
replicates with preregistered rule sets, individual-subject localisers and samples above
40, and whether it is confined to the language network or shared with MD regions; and
whether a human study with matched constituency-offset and count-offset markers shows an
asymmetry in accuracy, response time or neural recruitment.

## 5. Impossible languages and language models

### 5.1 The argument and its strong form

**Thesis.** The argument that LLMs lack a counterpart to the human boundary was stated in a
strong form, equal facility for possible and impossible languages, which is false as
stated. The narrower form the theory needs, a human-like asymmetry between matched
constituency-based and count-based dependencies, has been neither shown nor tested in any
language model, so the studies offered against the argument do not refute it [Marr:A]. Nor
has the matched contrast been run in humans (Section 4), so the human side of the
comparison is itself inferred from unmatched rules.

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
[@kallini2024mission] [Marr:A; linking inference as in Section 4: which rules a learner
acquires, and how readily, is evidence about how its procedure ranks hypotheses]. It is the
strongest challenge to the argument; five lines of work qualify it.

*Does the comparison test structure dependence?* Hunter argues that the decisive comparison,
WordHop (marker four words after the verb) versus NoHop (marker adjacent to it), confounds
count-based versus constituency-based rules with non-adjacent versus adjacent dependency.
The relevant asymmetry is between count-based and constituency-based *non-adjacent*
dependencies, as in auxiliary inversion, so the comparison "leave[s] the issue untouched";
he proposes a marker at a constituency-defined offset versus one at a count-defined offset
[@hunter2025kallini] [Marr:C].

*Is impossibility a difference of degree?* In a manuscript posted to LingBuzz in August
2024 and not peer reviewed (a chapter version, not read here, has since appeared in an
edited volume), Milway argues that the generative notion marks a difference of
kind, a language that "could not be acquired as actual languages are acquired", whereas
Kallini et al.'s continuum "takes (im)possibility to be a difference in degree rather than
kind", so their results are "inconclusive"; a model that "can learn both possible and
impossible languages in the same way" cannot be "an accurate model of the human language
faculty" [@milway2024modern] [Marr:C/A; the link is that a computational-level boundary on
acquirable grammars is tested through algorithmic-level learning measures]. He reads two of
Kallini et al.'s appendix results as supporting the critique: constituency probes did not
separate the reversal and hop models, and each deterministic-shuffle model recognised its
own shuffle best. Each reading omits a qualification: without positional encodings one
partial-reversal model had significantly lower probe accuracy early in training, Kallini et
al. suggest the hop perturbations were too weak to affect latent structure, and they
themselves report that the deterministic shuffles reached lower perplexity than the
random, irreversible shuffle, so that GPT-2 "is better at learning shuffling patterns when
they are deterministic, invertible functions", while English, the local shuffles and the
even–odd shuffle still had lower perplexity than the deterministic shuffles (their Section
4.2 and Appendix E) [@kallini2024mission] [Marr:A]. Milway's second reading thus
reinterprets a result the authors report rather than adding one. No reply naming Milway
was found. Kallini and Potts grant
that language models "do not inherently define a binary notion of 'learning a language'";
holding that "human language learning is itself gradient and fluid", they would likely
change "our conception of what it means to learn a language" [@kallini2026language]. Futrell and
Mahowald, co-authors of Kallini et al., argue that "learning only possible languages is not
a prerequisite" for a model to be informative, and that it "is not even clear that humans
have this property", since Musso et al.'s participants learned the impossible variant of
Italian "to a similar level of accuracy" [@futrell2026fight] [Marr:C/A; the same link as
for Milway]; Musso et al.'s text
confirms the accuracy but reports slower responses on unreal rules (Section 4). McCoy, a
conciliator, reports that when a generative theory was distilled into a network, "the
notion of impossibility in the generative theory became improbability inside its neural
instantiation", which he reads as discreteness at the computational level and gradience at
the algorithmic level [@mccoy2026strange] [Marr:C/A]. On the symbolic side, Hunter does not
require a categorical gap either. In the version of record, as in the preprint: "Rather
than any raw measure of successful learning of any single kind of rule, the critical issue
is an asymmetry between count-based and constituency-based rules", to be tested between
matched non-adjacent dependencies with other factors controlled, and a proponent of a
human-like bias "is not committed to the prediction that an LLM will always show zero
evidence of having extracted any count-based rule" (p. 644) [@hunter2025kallini]. The
categorical element in his text belongs to the hypothesis about the faculty, that
count-based rules are "humanly impossible", not to the test, for which he specifies no
metric and no cross-language or neural measure [@hunter2025kallini] [Marr:C/A; the link is
that a computational-level hypothesis about attainable grammars is tested through an
algorithmic-level learning contrast between matched rule types]. Milway's test of kind (a
component other than the language faculty does the learning) and Hunter's matched
asymmetry are thus different tests, and neither requires count-based rules to be
unlearnable. On note 10's reading, Hunter's test is compatible with Kallini and Potts's
gradient notion of learning: both sides accept that a learner may show some success with
count-based rules, and they differ on whether the right asymmetry has been tested and on
what it would show about the faculty. On this chapter's reading, not the authors', the
human difference in kind is attested as a difference in neural recruitment and processing
rather than in attainable accuracy (Section 4), so a model test of kind needs a linking
hypothesis beyond learning curves; that condition, like measurement across languages
[@ziv2026biasless] and control of complexity [@bowers2026studies], is not Hunter's.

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
| Whether count-based rules are acquired as grammar at all | Epun: the word-counting rule defeated every learner, but Christopher and one of four controls mastered an impossible agreement rule [@smith1993learning]; adults learned Musso et al.'s unreal rules to 92–94% accuracy, more slowly than real ones [@musso2003broca] | Count-based hop rules are learned, more slowly [@kallini2024mission] | A | Partly: in both, most count-based rules are learned; the human failure is clear for one rule, and the symbolic reply credits human success to faculties outside language |
| Preference for structure over surface order | Strong preference when two grammars fit the same input [@culbertson2014language]; no significant hierarchical advantage in one language task [@srinivas2025pattern]; a domain-general hierarchical bias [@harrigan2026preferential] (preprint) | Weak, language-dependent biases [@yang2025anything; @ziv2026biasless] | A | Partly: the closest model test (Universal 20 orders) separated attested orders by generalisation but not by perplexity [@yang2025anything]; no study, human or model, has used Hunter's matched contrast |
| Selective internal recruitment for possible rules | Broca's area rises for possible rules only [@musso2003broca; @tettamanti2002neural], at similar accuracy in Musso et al. | Untested: would require showing a distinct mechanism for possible rules | I in humans; A/I in models | No: ease of learning is not the analogue of selective recruitment |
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

Second, ease of learning is a weak place to look for the human boundary, so even a robust
ease-of-learning asymmetry in a model would not by itself show a human-like one. Human
learners also learned most impossible rules: Musso et al.'s adults reached high accuracy on
unreal rules, more slowly [@musso2003broca]; Christopher and one control mastered Epun's
impossible agreement rule, controls mastered its structure-dependent impossible rules, and
only the word-counting rule defeated everyone [@smith1993learning]. Where the human data
separate rule types, they do so mainly in neural recruitment, with Broca's area rising for
real rules only [@musso2003broca; @tettamanti2002neural], and in processing speed. On the
symbolic reply, impossible rules that humans learn are learned by faculties outside the
language faculty [@smith1993learning; @hunter2025kallini; @milway2024modern], so a boundary
on what that faculty attains can coexist with graded learnability across the whole mind. A
model that learns all rules, some faster, therefore resembles human behaviour more closely
than the strong argument allowed; what it has not been shown to have is a distinct
mechanism for possible rules [Marr:C/A; the chapter's inference from the human pattern].

Third, on note 10's inference, the size result cuts against reading model ease of learning
as a grammar-specific bias: a human-like boundary predicts sharper discrimination in a
better learner, but larger models narrowed the reverse and hop gaps [@jia2026scaling]
(preprint) [Marr:A]; size and pretraining on natural text are confounded.

**Defensible claim.** The "equal facility" claim [@chomsky2023noam] is false at least for
random shuffles [@kallini2024mission]. A human-like boundary would show as an asymmetry
between matched constituency-based and count-based non-adjacent dependencies
[@hunter2025kallini], across many languages [@ziv2026biasless; @yang2025anything], with
randomness, complexity and locality controlled [@bowers2026studies;
@janarthan2026transformers]. No published study meets all three conditions, and no human
study with the matched contrast was located to calibrate what a human-like asymmetry looks
like [Marr:A]. Whether impossibility is a difference of kind or of degree is itself
disputed [@milway2024modern; @kallini2026language; @futrell2026fight].

**Open problem.** No study has implemented Hunter's matched constituency-offset versus
count-offset contrast in a language model, in any language, or in human learners.

## 6. Language models are not theories of I-language

**Thesis.** The replies of generative linguists to claims that LLMs are linguistic theories
converge on five arguments: models fail to reach human generalisations from human-sized
data; they explain no typology; they draw no competence–performance distinction; they draw
no grammaticality–likelihood distinction; and a predictive artefact is not an interpretable
theory [Marr:C]. Bolhuis et al.'s three reasons (Section 5.1) restate the first, the
I-language/E-language contrast behind the fourth, and the impossible-language argument. The
strongest is the empirical, data-matched form of the argument from the poverty of the
stimulus (APS) [Marr:A; linking inference: what a learner generalises from fixed input is
evidence about its inductive bias], although the child-scale evidence is mixed: models fail
on ATB and parasitic gaps; on yes/no question formation one study found a linear
generalisation, while in another pretraining on 5 million words of child-directed speech
induced a majority, though not a consistent, hierarchical preference; and some models
acquire filler–gap dependencies and islands from adult-directed text.

*The target.* Piantadosi claimed that language models are better linguistic theories than
generative proposals and "refute" Chomsky's approach [@piantadosi2024modern] (target only);
Ambridge and Blything reported acceptability predictions for verb argument-structure
alternations at r ≈ 0.9 and claimed that LLMs "themselves constitute theories of language
acquisition and representation" [@ambridge2024large] (target).

*The learnability challenge.* Mahowald et al. state that LLMs "have already overturned
claims about the fundamental impossibility of acquiring certain linguistic
knowledge—including hierarchical structure and abstract categories—from the statistics of
linguistic input alone", and add that improved models, "including learning from more
realistic kinds and amounts of data", would allow tests of "more general versions" of the
APS [@mahowald2024dissociating] (challenge) [Marr:C/A; the link is that what a learner
without built-in structure attains is evidence about which biases acquisition needs]. The
symbolic reply has two parts. On the formulation used in Chapter 02, the argument does not
claim that the knowledge cannot be acquired from any input; it rests on premises about
children's input, in which the decisive evidence is present but far too rare to suffice, and
about what a learner without the relevant bias would do with it [@chomsky1980rules;
@legate2002empirical], so success from corpora far larger than a child's does not bear on
it. The relevant test is therefore matched-data learning, which Mahowald et al.'s own
proviso about realistic amounts of data anticipates and which Katzir defends below
[@katzir2023large]; there, models trained on child-sized input fail on parasitic gaps and
ATB extraction and, in one study, on structure dependence in yes/no questions
[@yedetore2023poor; @lan2024large] (below)
[Marr:C/A; the behavioural failures (C) bear on the learners' biases (A) by the linking
inference stated below]. The reply does not settle the matter, because the matched-data results are
themselves mixed: filler–gap dependencies and islands were acquired from about a late
childhood's quantity of adult-directed text, and pretraining on a child-scale corpus of
child-directed speech induced a majority hierarchical preference in question formation
[@wilcox2024using; @mueller2023plant] (*Challenges and responses* below).

*Matched-data generalisation.* Katzir argues that a model of human linguistic cognition must
at least reach human-like generalisations from comparable data, a "low bar" that LLMs fail:
Ross's across-the-board (ATB) generalisation, that a gap in one conjunct requires a gap in
the other, was violated by a chat model in April 2023 and by four LLMs in earlier tests;
children acquire it reliably, so they are "suitably biased" and the models are not
[@katzir2023large] [Marr:C/A]. Wilcox, Futrell and Levy reported that language models
acquire filler–gap dependencies (between a fronted phrase and its gap), their unboundedness
and island constraints (bans on gaps inside constituents such as relative clauses), against
the APS "for this particular structure" [@wilcox2024using]. Their input was adult-directed:
in the authors' manuscript (LingBuzz 006327), the smallest of four models, which performed
like the largest, was trained on 90 million tokens of English Wikipedia, which the authors
equate with an eight-year-old's input at about 11 million words a year, and the other three
on roughly one billion to hundreds of billions of tokens; they also report some acquisition
failures, and all four models were weakest on subject and sentential-subject islands
[@wilcox2024using] [Marr:C/A; linking inference: which generalisations a learner reaches
from given input is evidence about its inductive bias]. Lan, Chemla and Katzir reply with
parasitic gaps (a gap licensed only by another gap, as in *Which paper did you file __
without reading __?*) and ATB movement: networks "do not succeed in acquiring or even
adequately approximating wh-movement" from child-sized corpora, and one model improved
considerably when the data were enriched with these constructions [@lan2024large]
[Marr:C]; the authors take this as tentative evidence that the failure reflects poverty of
the input and *supports* the APS, a conclusion about the learner that rests on the linking
inference stated below [Marr:C/A]. LSTMs and Transformers trained on a child's quantity of
child-directed speech generalised yes/no questions "in a way more consistent with an
incorrect linear rule than the correct hierarchical rule" [@yedetore2023poor], and among
sequence-to-sequence networks only tree-structured models chose the hierarchical
generalisation for both question formation and tense reinflection [@mccoy2020syntax]
[Marr:C]. Linking inference: the rule a learner adopts on ambiguous data reveals its
inductive bias, so these behavioural results bear on the learners' biases [Marr:C/A]. The
decisive evidence is present in the input but far too rare to suffice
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
| Matched-data generalisation | @katzir2023large; @lan2024large | ATB and parasitic gaps not acquired from child-sized input; linear generalisation from child-directed speech [@yedetore2023poor] | Filler–gap and islands acquired, smallest model on 90 million tokens of adult-directed text [@wilcox2024using]; majority (0.73) hierarchical preference in question formation after pretraining on 5 million words of child-directed speech [@mueller2023plant]; impossibility claims "overturned" [@mahowald2024dissociating] | C/A |
| Typology | @katzir2023large; @lidz2026llms | No account of conjunct-gap, adjunct-island or conservativity universals | Models as proofs of concept [@futrell2025linguistics] | C |
| Competence vs performance | @katzir2023large; @fox2024large | Failures are not resource-sensitive | Dismissal "may be premature" [@milliere2024language] | C/A |
| Grammaticality vs likelihood | @katzir2023large; @leivada2025large (preprint) | Frequent ungrammatical strings preferred; no distinctive surprisal signature of ungrammaticality | "String Statistics Strawman" [@futrell2026fight] | C |
| Interpretable theory | @kodner2023linguistics (preprint); @rawski2023modern (non-peer-reviewed); @rawski2019free | A predictive artefact states no principle ("useful tools, but useless as theories" [@rawski2023modern]); a learner without stated biases is no theory of human learning [@rawski2019free] | Models can instantiate formal theories [@mccoy2026strange] | C |

*Challenges and responses.* Wilcox et al.'s filler–gap results are a real challenge for
islands, at an input size comparable to late childhood though not child-directed, and no
reply by them to Lan et al. was found. Mueller and Linzen pretrained T5-style
encoder–decoder Transformers from scratch on 5 million words of English child-directed
speech from CHILDES, which they call "a developmentally plausible amount of data", and then
fine-tuned them on 100,000 examples consistent with both a linear and a hierarchical rule.
The amount is child-scale: it is below the 8.5 million words that Yedetore et al. place
"near the lower end" of the 10 to 33 million words American children hear by age 3
[@yedetore2023poor]. On question formation the best model (8 encoder and 8 decoder layers)
moved the main auxiliary in 0.73 of generalisation items, against 0.49 for a 2-layer
model, a majority rather than a consistent hierarchical preference; Simple Wikipedia and
web text needed 100 million words (web text then scored 0.67, though in the authors' plot
it was already about 0.54 at 10 million), and Wikipedia 1 billion, to reach "well over
50%", which is the basis of the authors' "order-of-magnitude less
data". On passivisation the
child-directed model moved the object in 0.99 of items, but models pretrained on every
corpus were at or near ceiling from 10 million words, so that task shows little advantage
for child-directed data. Depth mattered more than width; only English, two transformations
and T5-like models were tested; and the authors suggest that in cognitively plausible
settings such models may be more data-efficient than previously thought
[@mueller2023plant] [Marr:C/A; linking inference: the rule a pretrained model adopts on
ambiguous fine-tuning data (C) is taken as evidence of the bias pretraining induced (A); no
representation was examined]. This sits in tension with Yedetore et al.'s linear
generalisation at a similar scale, from overlapping authors; both set-ups add task training
that children do not receive. No symbolic-camp reply specific to the study is recorded. On
note 20's inference, a 0.73 majority falls short of the near-categorical profile of
children aged 3 to 5, who "unerringly hypothesize structure-dependent rules"
[@crain1987structure] [Marr:C], and the test that matters is whether such a bias extends
to ATB and parasitic gaps at child-sized input. The child-scale evidence thus points both
ways: linear generalisation of yes/no questions from about a child's input of
child-directed speech [@yedetore2023poor] and failure on parasitic gaps and ATB extraction
from child-sized corpora [@lan2024large], but a majority hierarchical preference in
question formation after child-directed pretraining [@mueller2023plant] and filler–gap
dependencies and islands from 90 million tokens of adult-directed text [@wilcox2024using]
[Marr:C/A; linking inference as in the thesis: what a learner generalises from fixed input
is evidence about its inductive bias]. The broader question of what networks can contribute to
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
chance", unlike young children [@leivada2023dalle] [Marr:C]. A reasoning-trained model passed
some tests that rely on surface statistics but failed to generalise basic phrase-structure
rules, failed on comparatives with illegal cardinality comparisons ("Escher sentences"), and
appeared "incapable of representing multiple parses" [@murphy2025fundamental] [Marr:C]. On
nested agreement, LSTM language models were below chance on the embedded long-range
dependency where humans were above chance [@lakretz2021mechanisms], and when three words
lengthened an embedded dependency, causal Transformers fell below chance in one incongruent
condition and masked ones in both, while all stayed above chance on the main dependency
[@lakretz2022transformers] [Marr:C]. The LSTM failure was predicted from an identified
single-dependency mechanism (Section 8.4); the Transformer study is behavioural and reports
no mechanism. Lampinen challenges the comparison. Zero-shot, a 70-billion-parameter model
was also below chance in two conditions, but with two-shot prompts of short nested
sentences it beat the human error rates in every condition, as it did with eight-shot
prompts (mostly nested sentences), and a reanalysis of the human
data (55 participants) found humans not clearly above chance on the hardest structures on
first encounter. He notes that humans were tested in Italian and the models in English, and
that whether such models could learn these structures from a human-like amount of language
experience "remains to be seen" [@lampinen2024can] [Marr:C]. No reply by Lakretz and
colleagues was found; critics reply in general terms that it is not clear that trying
several prompts makes the comparison with humans fair [@dentella2025language]. A later
preprint, not peer reviewed, whose authors include Lampinen, took one of his eight-shot
prompts to synthetic centre-embeddings of total depth 1 to 10: zero-shot, most of 12
open-weight models were below chance at most intermediate depths where 42 English-speaking
adults were above chance at 56 of 65 positions, and with the prompt the drop at
intermediate depths persisted and the two best models reached parity with humans, not
superiority [@zhang2026humanlike] [Marr:C]. Its authors describe Lampinen's result as
superiority on shallow centre-embedding and theirs as a test at greater depths; that the
two need not conflict, since the models, stimuli, human samples and tasks differ, is this
chapter's inference. In the preprint's sentence-completion task, by contrast, proprietary
post-trained models outperformed humans at depths 2 to 4 before converging with them from
depth 5 [@zhang2026humanlike] [Marr:C]. The below-chance Transformer result therefore holds
for zero-shot evaluation of the models tested; prompted superiority in agreement
judgements holds for the long-nested stimuli and, on the preprint's evidence, was not
found at greater depths, where prompting gave parity.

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
dependency: it predicted, and testing confirmed, failure on nested constructions in LSTMs
[@lakretz2019emergence; @lakretz2021mechanisms] [Marr:A]. Transformers also failed
zero-shot, with no mechanism identified, but not under a short prompt on the long-nested
stimuli; at greater depths a preprint finds the drop at intermediate depths persisting
under the prompt, with the best two models at parity with humans in agreement judgements,
not superiority [@lakretz2022transformers; @lampinen2024can; @zhang2026humanlike]
(Section 7) [Marr:C]. No
intervention study shows a mechanism that keeps two or more nested long-range dependencies
separate. Second, in the 2020 BLiMP evaluation the largest gaps were on islands, with polarity
licensing and quantifiers also hard [@warstadt2020blimp], but later
factorial tests found filler–gap dependencies and islands acquired, from 90 million tokens
of adult-directed text upwards [@wilcox2024using], so this part of the reply rests on the
data-matched failures of Section 6. Third, networks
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
logical forms [@wu2023recogs]; and hand-written flat programs (19 rules plus masking) in
RASP, a programming language whose operations transformers can express, run in the RASP
interpreter, reached near-perfect scores on most COGS and ReCOGS_pos structural splits (for
example 98.4 on `pp_recursion` and 99.9 on `cp`; on `obj_pp_to_subj_pp`, 100 on COGS but 92.2
on ReCOGS_pos) [@bruns2025exploring] (preprint), which shows that a transformer-expressible
procedure exists, not that training finds it [Marr:A].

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
failures to compose syntax into meaning [@leivada2023dalle; @murphy2025fundamental] are the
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
tested model meets them all: tested models fail C1 on ATB and parasitic gaps, the evidence
on yes/no question formation and islands is contested, and several conditions are
untested [Marr:C/A]. The list is note 10's synthesis; no single paper states it as a
checklist.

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
| C1 Matched-data generalisation | Reach children's generalisations (structure dependence, ATB, parasitic gaps, islands) from child-sized input | @katzir2023large; @lan2024large; @yedetore2023poor; @kodner2023linguistics; @frank2023bridging | A | Not met for ATB or parasitic gaps; contested for yes/no question formation, between a linear generalisation from child-directed speech [@yedetore2023poor] and a majority (0.73), not consistent, hierarchical preference after 5 million words of child-directed pretraining [@mueller2023plant], which on note 20's inference falls short of children's near-categorical structure dependence [@crain1987structure]; contested for islands (adult-directed input of 90 million tokens or more) [@wilcox2024using] |
| C2 A boundary of the right shape | Asymmetry between matched constituency- and count-based dependencies, across languages, not reducible to complexity or locality, and not shrinking with model size | @hunter2025kallini; @ziv2026biasless; @yang2025anything; @bowers2026studies; @janarthan2026transformers; @jia2026scaling | C/A | Untested in the required form, in models or in humans |
| C3 Competence–performance separation | Errors on hard constructions recover with more resources, like performance errors | @katzir2023large; @fox2024large; @lakretz2021mechanisms | C/A | Untested |
| C4 Grammaticality independent of likelihood | Well-formedness represented separately from string probability | @chomsky1957syntactic; @katzir2023large; @leivada2025large | C | Evidence against (preprint) |
| C5 Mechanistically verified structure | Internal causal structure implements the grammar's categories and operations, with an abstraction map to derivations | @mitchell2020priorless; @milliere2026keeping; @mccoy2026strange; @kodner2023linguistics | A/I | Partial and bounded mechanisms only |
| C6 Compositional form–meaning mapping | Stable interpretation of novel combinations across repetitions and read-outs | @dentella2023systematic; @dentella2024testing; @leivada2023dalle; @bender2020climbing | C/A | Not met in tested systems |
| C7 Explanatory adequacy | An interpretable explanation of universals and the course of acquisition | @kodner2023linguistics; @rawski2023modern; @lidz2026llms; @culbertson2026language; @dupre2021deep | C | Not met |
| C8 Neural linking (optional) | Predicts selective neural signatures of structure beyond length, position and static embeddings | @feghhi2024large; @musso2003broca; @tettamanti2002neural | I | Not shown |

C1 to C4 and C6 are behavioural and testable now [Marr:C/A]; by Section 5.3, and on this
chapter's inference rather than Hunter's specification, which asks only for the matched
asymmetry, a behavioural asymmetry satisfies C2 only as a necessary condition, because the
human signature is selective recruitment [@musso2003broca; @tettamanti2002neural], whose
model-internal analogue belongs to C5. C5 is where the I-language/E-language distinction
becomes operational. Without an abstraction map from network states to derivations, a model at most
*implements* an I-language that must be stated independently, which is Kodner et al.'s
point that a separate theory is required [@kodner2023linguistics] [Marr:A/I]; causal
abstraction could supply the map [@milliere2026keeping] (Chapter 12), and current evidence
meets C5 only for single, bounded constructions (Section 8).

If a model met C1 to C6, one principled response, on this chapter's inference rather than a
position stated in the sources, would be that its inductive biases and representations
*are* a theory of the language faculty, perhaps a novel one, to be stated and evaluated as
such, which would vindicate the claim that competence is a structured, biased,
mind-internal system [Marr:C]. The sources point elsewhere. Katzir calls matched-data
adequacy "just a necessary condition of adequacy, and it is a weak one: a model could be
very different from us and still make the same distinctions that we make after similar
training", and says that building linguistic biases into language models would mean "using
linguistic theory to design LLMs" rather than using them as a theory [@katzir2023large]
[Marr:C]; read this way, the theory would lie in the linguistics that designed the model,
not in the trained model. McCoy, a conciliator, argues that models "can also instantiate
theories based on formal structures" when a generative theory is distilled into them, and
leaves open whether existing models have such structure [@mccoy2026strange] [Marr:C/A].
Pro-model authors hold that dismissing models via the competence–performance distinction
"may be premature" [@milliere2024language], that deep
networks should be treated as theories predicting acceptability [@baroni2022proper], and
that the question is empirical [@pavlick2023symbols] [Marr:C]; the conditions specify what
that empirical case must contain.

## Summary

- [Marr:I] In adults a language-selective network is separable from the multiple-demand
  and theory-of-mind networks. When language is lost or blocked, reorientation and
  structure-dependent arithmetic survive on convergent evidence that is thin in each line
  and not independently replicated; formal deduction has weaker support (one stimulation
  study of 15 adults, called preliminary by its authors, two aphasic patients who were
  given no purely deductive task, and contested imaging, which shows engagement, not
  necessity); belief attribution, event semantics and visual
  recursion rest on single cases or single studies; relational matrix reasoning and
  dimension-selective categorisation are impaired in aphasic groups, and why two selected
  cases score above age norms on matrix reasoning where an aphasic group is impaired is
  untested.
  Frontal lesions that spare language impair deduction, which shows that language is not
  sufficient for it, not that deduction proceeds without it. With stated linking premises
  this licenses only a necessity claim at [Marr:A], not that thought lacks language-like
  constituent structure.
  A hierarchical code shared with language is an inference, not a result: the dual-task
  and agrammatic-arithmetic results do not test it, one exploratory lesion correlation
  bears on it, and regional overlap shows a shared locus. Cross-domain structural priming,
  once evidence for such a code, failed a large-sample replication and is contested.
- [Marr:C] Fluent text is therefore no evidence of reasoning, and functional competence in
  language models is patchy: theory-of-mind successes on canonical vignettes often fail
  under premise-relevant perturbations. Because Mahowald et al.'s "formal competence"
  includes statistical regularities, string-level success does not establish an I-language.
- [Marr:A/I] Human impossible-language evidence favours structure-based rules, in
  learnability (A) and Broca's-area recruitment (I), but rests on few, small studies. Only a
  word-counting rule defeated every learner; adults learned other count-based and linear
  rules to high accuracy, so the clearest human contrast is neural and in processing speed;
  no human study has used a matched constituency- versus count-offset design; BA44's
  selectivity for non-rigid rules extends beyond language, and a preprint reports the
  hierarchical learning bias outside language too.
- [Marr:A] "Equal facility" for possible and impossible languages is false as stated, but
  Kallini et al.'s graded differences do not isolate structure dependence, fail to
  generalise across nine languages and track complexity and locality. Whether
  impossibility is a difference of kind or of degree is disputed. The matched
  constituency-versus-count contrast has not been tested in any model or human, and a
  learning-speed difference is not the analogue of human neural selectivity [Marr:I].
- [Marr:A] The strongest case that language models are not theories of I-language is
  data-matched failure on ATB and parasitic gaps from child-sized input, with no
  competence–performance or grammaticality–likelihood distinction [Marr:C].
  The child-scale evidence is mixed (a linear generalisation of auxiliary inversion from
  child-directed speech in one study, but a majority, not consistent, hierarchical
  preference in question formation after 5 million words of child-directed pretraining in
  another; filler–gap dependencies and islands from 90 million tokens of adult text), and
  the claim that models have overturned impossibility claims is answered by the
  matched-data formulation of the poverty-of-the-stimulus argument.
- [Marr:C] Symbolic-side behavioural tests report instability, a yes-bias and failures on
  nested dependencies and syntax-to-meaning mapping, but results depend on the read-out
  and, for nested dependencies in Transformers, on prompting; the
  form–meaning argument about reference leaves the generative argument about structure
  building [Marr:A] untouched.
- [Marr:A] Language models use hierarchical information causally, but the mechanisms found
  are sparse and construction-specific, the best-documented one handles one long-range
  dependency at a time, and probing critiques remove much of the correlational evidence.
- [Marr:C/A] A model of linguistic competence would need matched-data generalisation, a
  correctly shaped possible/impossible asymmetry, a competence–performance separation,
  grammaticality independent of likelihood, verified structure with an abstraction map to
  derivations, and compositional form–meaning mapping. Tested models fail the first on
  ATB and parasitic gaps, with question formation and islands contested; the rest are
  unshown.

## Open questions

- Does any architecture show a learnability asymmetry between constituency-offset and
  count-offset marker placement, matched as Hunter (2025) specifies, across at least eight
  typologically diverse languages (Ziv et al.'s condition), with complexity and information
  locality controlled (the condition of Bowers and Mitchell and of Janarthan et al.), and,
  as this chapter's further condition rather than Hunter's, with a distinct internal
  mechanism for the constituency-based rule rather than only a difference in learning
  curves?
- In human artificial-language learning, does a marker at a constituency-defined offset
  versus a count-defined offset produce an asymmetry in accuracy, response time or
  Broca's-area recruitment? No such human study was located.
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
- Does an independent stimulation study, larger than 15 adults and inhibiting language
  regions beyond BA44, again spare deduction while impairing language tasks?
- In samples larger than two, do people with severe aphasia solve non-verbal versions of
  purely deductive tasks and *generate* valid conclusions at control level? Why did Kean et
  al.'s two patients score above age norms on matrix reasoning when aphasic patients as a
  group are impaired on its relational items, and do those relational deficits disappear
  when verbal working-memory demands are removed, or track MD rather than language damage
  when lesions are weighted by network maps?
- Does cross-domain structural priming survive preregistered, large-sample replication in
  the music-to-language, action-to-language and language-to-arithmetic directions?
- Does a model's internal state predict the language network's *selective* response to
  structure (possible > impossible rules) beyond sentence length, position and static
  embeddings?
- When content words are replaced by unseen strings, does a model's interpretation of novel
  combinations (agent and patient, scope, binding) stay stable across repetitions and
  read-outs, and match children's interpretations of the same items?

## Relation to the semantics and harness (non-evidential)

This section relates the evidence above to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and the harness (`src/fable_harness/`). It is
non-evidential (ADR-0006): no new empirical claim or citation key. CFS "does not prove
that any human, machine, institution or lineage belongs to the classes defined" (Part 0,
"What this document does not claim") and makes no claim about linguistic competence, so
this evidence can test or constrain uses of CFS, not confirm or refute a definition. Marr
tags describe the evidence; the grain ℓ is a part–whole index, not a Marr level.

### Bearing on the Claude Fable Semantics

1. **Part III, "The respect is the query".** Draws on Sections 8.2–8.3: decodable is not
   necessarily used; removing a property tests use [@hewitt2019designing;
   @belinkov2022probing; @elazar2021amnesic] [Marr:A]. *Test case.* A measure that
   identifies an outcome "answers the identification question; whether the measured part
   also produces the outcome is the production question". Probes ask the first;
   interventions [@ravfogel2021counterfactual], the second.
2. **Part 0, "What this document does not claim"; Part XVI, Derivation 9.** Draws on
   Section 10: strings can match weak without strong generative capacity [Marr:A/I]; "a
   model could be very different from us and still make the same distinctions"
   [@katzir2023large] [Marr:C]. *Analogy.* "Fidelity is over component structure under
   change, not over outputs"; equal input–output projections cannot settle an account
   claim, "attribution from emitted text" included.
3. **Part XVI, Derivation 2, "Consequence".** Draws on Section 8.4's two open readings,
   bounded approximation to a grammar or a non-recursive solution coinciding with it on
   common constructions [@ravfogel2021counterfactual; @finlayson2021causal] [Marr:A].
   *Test case, under a reading.* If both fit, "the contract does not contain the
   distinction. The remedy is a finer contract"; the open questions on nesting and
   resources name such contracts.
4. **Part XVI, Derivation 3; Part IV, "Provenance".** Draws on Section 6: on data
   consistent with linear and hierarchical rules, the rule adopted reveals the learner's
   bias [@yedetore2023poor; @mccoy2020syntax; @mueller2023plant] [Marr:C/A]. *Test case,
   under a reading.* Where the population admits no differing survivor, "the population
   fixes it"; the poverty-of-stimulus design has this shape. Part IV does not say
   whether network training is selection.
5. **Part VIII, "Recoding".** Draws on Section 5.2: on perturbed versions of one corpus,
   NoHop was learned earlier and more robustly than hop rules [@kallini2024mission];
   reverse and hop gaps narrowed with size [@jia2026scaling] (preprint) [Marr:A].
   *Analogy.* Recodings of one content can differ in "which can be learned"; a
   tractability claim "carries a resource index". Calling them recodings is
   this section's reading.

### Bearing on the harness

6. **`check_account` (`src/fable_harness/kernel/f2_a_nc_nv.py`, M2); baseline sanity echo
   (`validate_and_echo_organization`, `kernel/algebra_checks.py`, M1; Tool 4, spec 02
   §3.3–3.4, server M4 pending).** Draws on unstable, read-out-dependent judgements
   (Section 7) [@dentella2023systematic; @hu2024language] [Marr:C]. *Motivates;
   constrains.* The kernel, not model judgement, gives verdicts, but on whatever IR the
   model writes. The echo returns baseline solutions without comparing IR and problem, and
   misses dead mechanism replacements (Audit 05, L5-01); spec 00 §1.1 overstates
   Planetarium (L9-05); the default finite NC++ path certifies a multi-factor "bell beside
   tide" when π is a value map (L7-01).
7. **`infer_respect` (`src/fable_harness/kernel/roles.py`, M1; spec 02 §2.5).** Draws on
   Section 8.2 [@elazar2021amnesic] [Marr:A]. *Motivates rule 1(b), constrains rule 1(a).*
   A port-setting edit counts toward production only if it "actually varies" the target; a
   mechanism-replacing edit counts unchecked, even a dead one (L5-01).
8. **Metamorphic relabelling gate (spec 02 §3.3, Tool 8, and §3.4; M4 pending).** Draws
   on condition C6 (Section 10) and Jabberwocky probes (Section 8.3)
   [@maudslay2021syntactic] [Marr:A]. *Constrains.* Motivated by model label-sensitivity,
   the gate relabels finished IR, testing kernel equivariance (Derivation 8), not a
   model's translation of relabelled input. Only trial-count fields and
   `RelabellingInvarianceError` exist; `check_account` runs no trials.

### Tensions and counter-evidence

- **Translation into IR (strongest constraint on the harness).** Sentence-to-logical-form
  mapping failed on unseen structures: 0–5.3% on structural cases, 0% on deeper
  centre embedding with standard forms [@kim2022uncontrolled; @li2023slog] (the first a
  preprint), partly owing to logical-form features [@wu2023recogs] [Marr:C]. Writing
  CFS-IR is such a mapping, and the kernel checks the IR, not its fidelity to the problem,
  so a consistent mistranslation can be certified. Against this, a transformer-expressible
  procedure exists [@bruns2025exploring] (preprint), and the evidence concerns
  trained parsers, not prompted drivers.
- **Interpretability (genuine tension for CFS).** For Kodner et al. and Rawski and Baumont
  (neither peer reviewed), a predictive artefact is no theory [@kodner2023linguistics;
  @rawski2023modern] [Marr:C]. Part V ("What (E) excludes") counts a table that "genuinely
  encodes an organization's response to every admitted change" as "an account". A model
  meeting (E) on linguistic edits would count without a separately stated theory. Attack A
  (Part XV) needs more: a case that "plainly provides no account".
- **C5 versus (F1) (constrains).** C5 asks for an abstraction map via causal abstraction
  [@milliere2026keeping]. Candidate CFS-S10 (spec 01 §5, awaiting approval) holds that
  whole-model abstraction lacks (F1)'s every-grouping condition, unchecked mechanically
  (Audit 05, L3-06). If so, a C5 map alone is no faithful transport in CFS's sense, and
  bounded mechanisms [@lakretz2019emergence] [Marr:A] support only scoped claims.
- **Form and meaning (unresolved).** CFS derives reference from "matter plus a history
  directed at a target" (Part 0), reaching the carrier "only through its inputs" (Part IV,
  "Targets and directed provenance"). It does not exclude textual inputs, so it settles
  neither [@bender2020climbing] nor the replies [@sogaard2023grounding;
  @coelhomollo2026vector] [Marr:C].
- **Checked, not found.** Causal mediation and prompted parity on nested agreement
  [@finlayson2021causal; @lampinen2024can; @zhang2026humanlike] (the last a preprint)
  [Marr:C/A] cut against a kernel rationale of model syntactic incompetence, which spec
  00 §1.1 does not give. A missing "unified concept of number agreement"
  [@mitchell2020priorless] [Marr:A] is a mechanism claim a finer contract tests, not
  Attack C.

### Candidate follow-ups for the semantics area

- `semantics/research/`: the poverty-of-stimulus design as a Derivation 3 witness;
  whether interpretability (C7) lies outside (E).
- `semantics/spec/`: a W-suite pair separated by a nested-dependency contract; relabelling
  of driver input (C6); translation tests on novel structures, including deep
  `ExprDAG` formulas (I-06).
- `semantics/audit/`: a measured effect in `infer_respect` rule 1(a); dead-entry rejection
  (L5-01).

Proposals cite primary sources, not this section.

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

### Honesty and verification pass (2026-12-07)

Items R01, R19, R20, R21, R22, R23, R24, R25, R29, R32, R41, R50, R51, R57, R60 and R67 of `workflows/residuals_triage_2026-12-07.json`, applied from the verifiers' outcomes, the note addenda (notes 02, 10, 15) and the `*_p90.json` records.

- §1: Thesis now says the matched constituency/count contrast is untested in humans as well as models, and that the human evidence is weaker as a learnability boundary than usually reported (R32, R22, R67).
- §2: Thesis lists reorientation among capacities that survive aphasia and narrows "relational reasoning" to relational matrix reasoning (R41).
- §2.3: Deduction imaging stated as contested: Monti et al.'s core regions outside the language areas set against Prado et al.'s meta-analysis (28 studies, 382 participants; Monti's core regions not consistently activated) (R24).
- §2.3: Monti and Osherson's baseline, deep-frontal-operculum and lesion points stated with section and page references to their revised manuscript, marked as not the published text (R25).
- §2.3: "Left prefrontal patients" corrected to "prefrontal patients"; lesion data now cited to Reverberi et al. (2009) with its medial versus left-lateral pattern, not to Monti and Osherson (R24, R25).
- §2.3: "As Monti and Osherson concede" corrected: they raise the generation-versus-evaluation reconciliation and argue against it; the empirical question (generation in aphasia) stays open (R25).
- §2.3: "Lesion and individual-localiser evidence favours the reply" replaced by a necessity claim for deduction's inferential core, supported by lesion, stimulation and aphasia data, called replicated only as an inference across two literatures (R24).
- §2.3: Lesion paragraph: Bek et al. (2010) reorientation added as a small lesion series; necessity claim restated for reorientation, formal deduction, arithmetic and belief attribution; the unanalysed task-difference reading removed; verbal working memory marked as Baldo et al.'s untested suggestion; Woolgar et al. (2018) added as the reply from the non-linguistic-code side, with the unreconciled difference in method (R41).
- §2.3: Cross-domain priming: Tooley and Dawkins (2026) failed large-sample replication (273 plus 108 participants; Bayes factors 1.5–14.4 for no priming) and Lau (2023) null added; no reply found; status lowered to contested; the shared-code case re-based on dual-task, agrammatic-arithmetic and BA44 results (R01).
- §2.3: Hauser and Watumull restricted to the title-level claim; "generative engine" removed (R23).
- §2 open problem: priming replication in the untested directions added (R01).
- §4: Thesis distinguishes behavioural from neural evidence: only a word-counting rule defeated every learner; the clearest contrast is neural and in processing speed (R22, R67, R32).
- §4: Smith et al. quotations marked as checked against a retyped non-publisher transcription, with section numbers; added Christopher's progress after prolonged exposure, the impossible agreement rule mastered by Christopher and one control, "partially confirmed" and the paucity of controls; "of the clause" corrected to "of the sentence" (R22).
- §4: New paragraph: no human matched-offset study located; Nowak and Baggio (2017), Srinivas et al. (2025; peer review not established) as a challenge and Harrigan and Srinivas (2026, preprint) reported, with the symbolic reply (R32).
- §4: Musso et al.'s unreal rules listed from the full text (three of six count-based); unreal rules learned to equally high accuracy with slower responses; eight analysed per language; dissociation stated as neural, not learnability (R67).
- §4: Challenges: Musso et al.'s sample size and the difficulty confound updated; Epun's partial confirmation added; priming no longer called convergent (R67, R22, R01).
- §4 open problem: a matched-offset human study added (R32).
- §5.1: Thesis adds that the matched contrast has not been run in humans (R32).
- §5.2: Milway's non-peer-reviewed critique (LingBuzz, August 2024) added with the omitted qualifications of his appendix readings and the responses of Kallini and Potts, Futrell and Mahowald (with the Musso accuracy check), McCoy and Hunter; "four lines of work" now five (R19).
- §5.2: In-sentence linking inference added to the first algorithmic tag on model learnability (R57).
- §5.3: Table 2 rows on acquisition, preference and recruitment corrected (R22, R67, R32).
- §5.3: Second consequence rewritten: human learners also learned most impossible rules; the human contrast is neural and in processing speed; the symbolic reply locates such learning outside the language faculty (R22, R67, R19).
- §5.3: Defensible claim and open problem extended to the missing human study and the degree-versus-kind dispute (R32, R19).
- §6: Restored Mahowald et al.'s statement that LLMs "have already overturned" impossibility claims, as a challenge, with the symbolic reply (APS formulation of Chapter 02; matched-data failures) and the authors' own proviso about realistic data (R50).
- §6: Wilcox et al.'s training data stated from the authors' manuscript (smallest model 90 million tokens of adult-directed Wikipedia text; weakest on subject islands) (R21).
- §6: Thesis and Challenges give the common statement of child-scale evidence (Yedetore et al.; Lan et al.; Mueller and Linzen; Wilcox et al.) (R21).
- §6: "[Marr:A, by the link stated in the thesis]" replaced by [Marr:C/A] with the linking inference in the sentence, for Mueller and Linzen and for Wilcox et al. (R57).
- §6: Table 3 reply column extended (R21, R50).
- §8.4: Bruns restated: flat RASP programs (19 rules plus masking) run in the RASP interpreter, near-perfect on most splits, 92.2 on ReCOGS_pos `obj_pp_to_subj_pp` (R60); Wilcox et al.'s input size added (R21).
- §10: Table 4 C1 and C2 status updated (R21, R32).
- §10: "Stated by Katzir and by McCoy" withdrawn; the "would then be a theory" response marked as the chapter's inference; Katzir's "weak" necessary condition and footnote 5 and McCoy's conciliatory position added (R51).
- Summary: bullets on dissociation, human impossible-language evidence, model impossible languages and data-matched learning updated (R01, R19, R21, R22, R24, R32, R41, R50, R67).
- Open questions: matched human study, priming replication and network-weighted lesion analysis added (R32, R01, R41).
- Keys: only the canonical `musso2003broca` is cited; `musso2003brocas` is not (R29). No change needed.
- R20: the chapter attributes no workspace formulation of Merge, so no change was needed.

### Adversarial check of the honesty and verification pass (2026-12-07)

- R01, §2.3: "With Scheepers et al.'s stimuli and design" now governs only the two replication experiments, not the exponent-prime variant; the 1–2 point shift is attributed to the combined replication data; Lau's 42.4% versus 42.2% now says "after high- versus low-attachment equations" (verification record); the note 15 point that the reported moderators (psychology students; a reminder of operator precedence) do not obviously explain the null is added.
- R24/R25, §2.3 and digest: "connective-specific" site (the patcher's gloss) replaced by Prado et al.'s left inferior frontal site for conditional (modus tollens) arguments; Monti and Osherson's "linguistic resources are not sufficient" sentence (§4, p. 15, verification record) added to make the lesion point's logic explicit.
- R32, §4: "These results challenge…" narrowed to the single Srinivas et al. study, with the preprint supporting the bias but not its language-specificity (note 10, B6); in-sentence linking inference added (R57). "Puzzling" confirmed in the Srinivas et al. abstract.
- R19, §5.2: the published 2026 chapter version of Milway's manuscript (not read) is now mentioned (verification record); Kallini and Potts "would likely" change the conception of learning (their "would likely opt for (3)"); linking inference added to the Futrell and Mahowald tag (R57).
- R50, §6: the symbolic reply now states that matched-data results are themselves mixed (Wilcox et al.; Mueller and Linzen), so the reply does not settle the challenge; digest status set to contested.
- R21/R57, §6 Challenges: the closing child-scale sentence retagged [Marr:C/A] with its linking inference. Wilcox et al.'s sizes (GRNN 90 million Wikipedia tokens, about an 8-year-old at 11 million words a year; JRNN about one billion words; GPT-2 and GPT-3 billions to hundreds of billions of tokens; all models weakest on subject and sentential-subject islands) re-checked against the LingBuzz 006327 manuscript.
- R64 (relevant outcome missed by the pass; note 20 addendum says the condition-specific scope applies wherever the result is restated), §7, §8.4, Summary, digest claim 13, strongest-evidence and verdict rows: Lakretz et al. (2022) narrowed to below chance in one (causal) or both (masked) incongruent conditions, above chance on the main dependency; Lampinen (2024) added as a challenge (two-shot prompt beats human error rates; human data not clearly above chance at first; his caveats), with the response (no reply by Lakretz and colleagues; Dentella et al. 2025 on fair comparison); the LSTM mechanism claim kept to LSTMs.
- R60, §8.4: the "(19 rules plus masking)" parenthesis moved to qualify the programs, not RASP.
- Summary: "the hierarchical learning bias extend[s] beyond language" hedged to a preprint report; §1 "most count-based rules" narrowed to "most of the count-based rules tested".
- Digest: claim 7 marks Srinivas et al. as a single study and Harrigan and Srinivas as a preprint report; claim 9 attributes the degree-versus-kind objection to Milway instead of stating it as a reading of impossibility.

### Honesty and verification pass, round 2 (2026-12-07)

Items S09, S14, S16, S17 and S19 of `workflows/residuals2_triage_2026-12-07.json`, applied from the verifiers' outcomes in `workflows/residuals2_verify_outcomes_2026-12-07.json`, the Round 2 addenda of notes 10, 15 and 20, and the rebuilt `references.bib`. No item for this chapter was marked not verified.

- S09/S17, §2 thesis: the single list of capacities that "survive acquired aphasia" replaced by evidence tiers: reorientation and structure-dependent calculation replicated; formal deduction weaker (imaging, one stimulation study, two aphasic patients without a purely deductive task); belief attribution, event semantics and visual recursion single cases or studies.
- S09, §2.1: Kean et al. (2026) restated from the full-text check: fMRI in 29 adults (no language-network response to deductive or matrix difficulty, a weak but reliable response to rule induction); two men with severe agrammatic aphasia at control level on rule induction and above age norms on matrix reasoning; the syllogism task not given to them, so no purely deductive task was tested in aphasia.
- S16, §2.3: Reverberi et al. (2009) restated as showing that language is not sufficient for deduction (frontal patients with preserved language impaired; medial patients also lost metadeductive sensitivity), not as a test of deduction without language, with the linking inference stated; the necessity claim for deduction now rests on BA44 stimulation and the two aphasic patients, called weaker than for reorientation and arithmetic, with the authors' call for non-verbal purely deductive tasks.
- S16, §2.3: "Calling that claim replicated" now spans imaging and the stimulation and two-patient aphasia data (lesion data removed); the generation question extended to purely deductive tasks; the localisation dispute now said to bear not on the stimulation and aphasia evidence.
- S09/S17, §2.3 lesion counter-evidence: "performed formal logic tasks normally" replaced by the two patients' tasks; dual-task reorientation evidence from more than one laboratory added (Ratliff and Newcombe 2008; Hupbach et al. 2007; Bek et al. 2013).
- S17, §2.3: the necessity claim restated by tier, with samples (three agrammatic men and one algebra case for calculation; two single cases for belief attribution; two patients for event semantics; one dual-task study for visual recursion, which does not remove the language network), and excluding reasoning in general and exact-fact retrieval (Dehaene et al. 1999; Spelke and Tsivkin 2001).
- S09, §2.3: "Why formal logic survives aphasia when relational matrix reasoning does not" corrected: Kean et al.'s patients were tested on matrix reasoning, so the open question is why two selected cases differ from Baldo et al.'s group; Kean et al.'s reply (rarity of profound aphasia; residual network in milder cases; anatomical proximity, so dissociations weigh more than associations) added.
- S09/S17, §2.3 "From network to format": Kean et al.'s conclusion attributed to imaging plus two patients, with their statement that the study "does not speak to" language's role in acquiring logical concepts; the necessity claim restated by tier.
- S09, §2 open problem and Open questions: purely deductive non-verbal tasks in more than two patients, and the two-cases-versus-group discrepancy on matrix reasoning, added.
- S19, §4: Hunter's concession quoted from the version of record (p. 644) instead of the preprint wording; the decisive-neural-evidence sentence marked as this chapter's inference, not Hunter's.
- S19, §5.2: "(preprint wording)" dropped and p. 644 cited; Hunter's test stated as a matched asymmetry with confounds controlled and no metric, cross-language or neural measure, the categorical element placed in his faculty hypothesis; note 10's reading that the test is compatible with Kallini and Potts's gradient notion added; the beyond-learning-curve, cross-language and complexity conditions marked as not Hunter's.
- S19, §10: C2's "necessary condition only" reading marked as the chapter's inference, not Hunter's specification.
- S19, Open questions: "categorical learnability asymmetry ... matched as Hunter (2025) specifies" corrected to "learnability asymmetry"; the cross-language, complexity and internal-mechanism conditions attributed to Ziv et al., to Bowers and Mitchell and Janarthan et al., and to the chapter.
- S14, §6 thesis, learnability challenge and Table 3: Mueller and Linzen's result restated as a majority, not consistent, hierarchical preference in question formation after 5 million words of child-directed speech.
- S14, §6 Challenges: size and qualifiers added from the full-text check (5 million words of CHILDES, "developmentally plausible", below the 8.5 million words Yedetore et al. place near the low end of a three-year-old's input; 0.73 against 0.49 main-auxiliary accuracy; 100 million words (web text then 0.67) and 1 billion for other corpora to reach "well over 50%"; passivisation at ceiling for every corpus; English, two tasks, T5 only); the linking inference now states that no representation was examined; overlapping authorship and task training children do not receive noted; note 20's inference against children's near-categorical structure dependence (Crain and Nakayama 1987) added.
- S14, Table 4 C1 and Summary: the Mueller and Linzen qualification carried into the status cell and the data-matched bullet.
- Summary: the dissociation bullet restated with the evidence tiers, the two-patient deduction evidence, the cases-versus-group discrepancy and Reverberi et al. as non-sufficiency (S09, S16, S17).
- Digest: thesis, claim 2 (evidence tiers, two patients, Kean et al.'s reply, exact-fact retrieval excluded), claim 9 (Hunter's matched asymmetry, not a categorical gap), claim 10 and the filler–gap challenge (Mueller and Linzen's size and qualifiers), the localiser-and-lesion evidence row, the deduction and aphasia challenges (Reverberi et al. as non-sufficiency; necessity resting on stimulation and two patients; cases versus group), the language-of-thought debate, the truth-preserving-inference verdict and two open questions aligned with the chapter (S09, S14, S16, S17, S19).

### Adversarial check of the honesty and verification pass, round 2 (2026-12-07)

- S09/S17, §2 thesis, Summary and digest (thesis, claim 2): "relational matrix reasoning ... do not survive" narrowed to impairment in aphasic groups, since the same passages now report two selected cases above age norms on matrix reasoning (note 15, Challenge 12).
- S09, §2.1: the fMRI sample of Kean et al. given per task (17 to 23 of the 29 adults; note 15, finding 78).
- S16, §2.3: "described as having preserved language" attributed to Monti and Osherson (note 15, S16); the BA44 and two-patient necessity tests separated from the replies to the imaging (group averaging; reverse inference), which the new "The necessity test comes from elsewhere" had made read as necessity tests.
- S16/S17, §2.3 and digest deduction challenge: "Calling the claim replicated" replaced by convergence across imaging and one stimulation study plus two-patient aphasia data, not replication, so that "replicated" is reserved for reorientation and arithmetic as in the thesis and note 15's S17 status; "lesion support" for the two patients renamed "aphasia support", and "visual pattern analysis" marked as note 15's reading.
- S14, §6 Challenges: web text at about 0.54 after 10 million words added (note 20, D3), so that "needed 100 million words to reach 'well over 50%'" is not read as below 50% at 10 million.
- Digest claim 2: reorientation under verbal interference qualified (shadowing disrupts it with incidental learning or unclear instructions; not in a larger room), with hupbach2007spatial; BA44 stimulation added to the deduction evidence; deduction status restated as weaker rather than "single study". Strongest-evidence row and deduction challenge: the two patients were above age norms on matrix reasoning, not at control level.

### Honesty and verification pass, round 3 (2026-12-07)

Outcomes of `workflows/residuals3_items_2026-12-07.json` for this chapter (items T01, T02,
T03 and T04; statements settled in note 15, Round 3; LLM-assisted).

- T02 (consistency), §2 thesis: "survive on replicated evidence" replaced by "convergent evidence that is thin in each line and not independently replicated"; deduction's support reordered so that the stimulation study (15 adults) and the two patients come first and imaging is said to show non-engagement and to be contested.
- T01 (consistency), §2.3 language regions in deduction: deductive load cited to monti2007functional and coetzee2018core, and the contrast of logic with linguistic inference to monti2009boundaries alone; a sentence states that imaging on either side shows engagement, not necessity; the stimulation result carries its sample (15 healthy adults), the authors' "preliminary causal evidence" and the single region inhibited; "Stimulation and aphasia data thus support" now "One small stimulation study and indirect aphasia data"; the closing sentence no longer counts imaging as one of two converging necessity literatures and says neither necessity line is independently replicated.
- T02, §2.3 lesion counter-evidence: "holds on replicated evidence" replaced by convergent but thin evidence that no laboratory has independently replicated, with each line's sample (one small lesion series and mixed dual-task evidence for reorientation, spatial tasks disrupting it at least as much; three men and one algebra case from the same laboratory for calculation); the imaging cited there (`fedorenko2011functional` added, `amalric2016origins`) said to bear on engagement and not to test structure-dependent calculation as such.
- T04 (check), §2.3 and "From network to format": belief attribution rests on three single cases (`varley2001severe` added), not two.
- T03 (check), §2.3 Watumull paragraph: "the case for a shared hierarchical code now rests on the dual-task and agrammatic-arithmetic results above and on BA44's response" and "The parsimonious reading remains" replaced: the dual-task and arithmetic results show structure-building without language and do not test a shared code (`martins2017cognitive`); one exploratory lesion correlation (`martins2019recursive`) and the unretested music and action primes (`vandecavey2016domain`) bear on it; BA44's response shows a shared locus [Marr:I], not a shared code [Marr:A]; "parsimonious" attributed to note 15 as a judgement about an inference.
- Summary first bullet: the same tiers, the stimulation sample and the shared-code statement; Open questions: an independent, larger stimulation study added.
- Digest: thesis, key claim 2, the shared-code claim, the strongest-evidence and deduction-challenge entries, the language-of-thought debate, the truth-preserving-inference verdict and the open questions aligned.

- Sync stage (T06, proposed by the group that re-read Lampinen 2024 and corrected by its adversarial check), §7: Chinchilla beat the human error rates "with two-shot prompts ... as it did with eight-shot prompts (mostly nested sentences)" (three prompts of each kind; `lampinen2024can` record, pass p92). A paragraph on the preprint (`zhang2026humanlike`, not peer reviewed, Lampinen a co-author) is added: one of his eight-shot prompts at total depths 1 to 10; zero-shot, most of 12 open-weight models below chance at most intermediate depths where 42 adults were above chance at 56 of 65 positions; with the prompt the intermediate-depth drop persisted and the two best models reached parity, not superiority. Its authors' framing (superiority on shallow centre-embedding; their own study a test at greater depths) is reported, and "the two need not conflict" is marked as the chapter's inference. The completion-task result (proprietary models above humans at depths 2 to 4, converging from depth 5) is added (charter 4.2). The paragraph's conclusion is scoped to agreement judgements: prompted superiority holds for the long-nested stimuli and was not found at greater depths, where prompting gave parity.
- Sync stage (T06), §8.4: "but not under a short prompt" now "on the long-nested stimuli", adding that at greater depths the preprint finds the intermediate-depth drop persisting under the prompt, with parity in agreement judgements in the best two models, not superiority.
- Sync stage (T07, proposed by the group that retagged Chapter 02), §6: the matched-data failures in the reply to Mahowald et al. are tagged [Marr:C/A] with the linking inference named; the Lan et al. result is tagged [Marr:C], and their tentative support for the APS is given as the authors' conclusion about the learner [Marr:C/A]; the McCoy et al. and Yedetore et al. results are tagged [Marr:C], followed by the linking inference (the rule a learner adopts on ambiguous data reveals its inductive bias) [Marr:C/A]. Table 3's matched-data row now gives C/A. Table 4 row C1 keeps A, the level of the condition, not of the evidence.
- Sync stage, digest: claim 13, the number-units row of the strongest-evidence table and the nested-agreement challenge carry the T06 corrections (two-shot or eight-shot prompts; the preprint, its co-authorship, its depths and prompt, parity not superiority in agreement judgements, the completion-task result, the authors' framing and the inference marked as the chapter's; Status scoped); claim 10, the data-matched strongest-evidence row, the "overturned" challenge and the systematic-generalisation verdict are retagged [Marr:C/A] (T07).

### Adversarial check, round 3 (2026-12-07)

Independent check of the round-3 fix to group A (items T01 to T04; LLM-assisted).

- T03, §2.3 Watumull paragraph: "calling it the parsimonious reading, as note 15 does" misattributed the phrase; note 15 (KQ7) calls the domain-general reading its own inference and never "parsimonious". The sentence now says the code is an inference that note 15 marks as its own, and that to call it the parsimonious reading would be a judgement about that inference; digest 10's Watumull entry aligned ("marked by note 15 as its own").
- T01, §2 thesis and digest thesis: "imaging that shows non-engagement and is contested" stated contested imaging as settled; now "reports non-engagement".
- T02, §2.3 lesion counter-evidence: the arithmetic imaging now includes the one study of algebraic syntax (`monti2012thought`), the closest imaging test of structure-dependent calculation, and the contrast is with bracketed calculation as such.
- Checked without change: the stimulation sample and quotation against the full text of `coetzee2022dissociating`; the deduction paragraph's separation of engagement (imaging), necessity (stimulation, lesion) and sufficiency (frontal lesions); three single cases for belief attribution.

### Editorial pass (2026-12-08)

- E14(a), §6 thesis: "models fail on yes/no questions" contradicted the 0.73 majority hierarchical preference reported in the same sentence; models now fail on ATB and parasitic gaps, yes/no question formation is split between a linear generalisation (yedetore2023poor) and a majority, not consistent, hierarchical preference (mueller2023plant), and filler–gap dependencies and islands are acquired from adult-directed text.
- E14(a), §6 learnability challenge: "fail on structure dependence, parasitic gaps and ATB extraction" now limits the structure-dependence failure to one study.
- E14(a), Table 4 row C1: "Not met for ATB, parasitic gaps or yes/no questions" now "Not met for ATB or parasitic gaps"; yes/no question formation is listed as contested (yedetore2023poor against mueller2023plant, the 0.73 falling short of children's near-categorical structure dependence on note 20's inference, crain1987structure), islands as before.
- E14(a), §10 thesis and Summary (strongest-case and conditions bullets): "tested models fail C1" and "data-matched failure on ATB, parasitic gaps and auxiliary inversion" now name ATB and parasitic gaps as the failures and question formation and islands as contested.
- E14(b), §5.2 (Milway paragraph): the comparator is now given from kallini2024mission (their Section 4.2 and Appendix E, read on arXiv 2401.06416): the deterministic shuffles reached lower perplexity than the random, irreversible shuffle, while English, the local shuffles and the even–odd shuffle had lower perplexity than the deterministic shuffles; Milway's second reading is said to reinterpret a reported result (note 10, B3).
- E14(c), §3: the uncited sentence on modularity converging with the symbolic camp's architectural proposals is marked as the chapter's inference following note 10 and cites Marcus's hybrid-architecture essay (non-peer-reviewed) and The Algebraic Mind (marcus2020next and marcus2001algebraic, both verified in references.bib and already cited elsewhere in the review, among other places in Chapter 11), with the difference in grounds stated; tagged [Marr:A].
- E14(d), Table 3 (interpretable-theory row): checked against references.bib and the records: rawski2019free is Rawski and Heinz (2019, Language; no free lunch) and rawski2023modern is Rawski and Baumont (2023, LingBuzz; "useful tools, but useless as theories"), so §6's attributions are correct; the row now lists rawski2023modern (non-peer-reviewed) beside rawski2019free and kodner2023linguistics (preprint) and attributes each claim to its source.
- E11 carry-over, §4: Musso et al.'s unreal rules now say three per language, "indefinite article" and "second word counting from the right", and name the three count-based rules (the two negation rules and the Japanese past tense).
- Digest: thesis (C1 failures named, question formation and islands contested; the arrow tag [Marr:I → A] replaced by [Marr:I/A] with its link stated), key claim 7 (which three of the six unreal rules count positions), key claim 11 (rawski2023modern added), the data-matched row of the strongest-evidence table and the poverty-of-the-stimulus challenge updated to match.
- Sync (after the adversarial check, its residual on key claim 10): Digest, key claim 10: the status "Failures replicated with caveats" covered the linear yes/no rule, which the chapter now gives as one study and contested; the status now follows the matrix rows: the tree-structure result replicated with caveats, the ATB and parasitic-gap failure from child-sized input a single controlled study, the linear yes/no rule from child-directed speech contested.

### Adversarial check, editorial pass (2026-12-08)

Independent check of the editorial fix to group C (items E11 carry-over and E14; LLM-assisted).

- E14(c), Section 3: "(non-peer-reviewed essay)" sat after a phrase citing both marcus2020next and the monograph marcus2001algebraic; the flag now follows marcus2020next alone. "Both separate components" overstated the convergence, since Mahowald et al. allow architectural or emergent modularity; the sentence now says the convergence is partial, modularity may be emergent rather than built in, and the grounds differ.
- Digest: key claim 10 still said networks "prefer a linear yes/no rule" without qualification; it now says "in one study", as the chapter and the digest's challenge entry do. The systematic-OOD verdict row now says the linear rule was found in one study and is contested (mueller2023plant). Two over-long lines from the editorial pass (thesis, key claim 11) rewrapped.
- Checked without change: E14(b) against arXiv 2401.06416 (Section 4.2: NondeterministicShuffle highest perplexity, then the three DeterministicShuffle models, then LocalShuffle, with LocalShuffle(w = 3) and EvenOddShuffle closest to NoShuffle, which is lowest; footnote 5 and Appendix E: each deterministic model has lower perplexity on its own shuffle); the quotation "is better at learning shuffling patterns when they are deterministic, invertible functions" is verbatim; note 10 B3 calls Milway's point a reinterpretation of that reported result. E14(a) wording in Section 6, Table 4 C1, Section 10 and the Summary; E14(d) attributions (rawski2019free Rawski and Heinz, Language; rawski2023modern Rawski and Baumont, LingBuzz) against references.bib and the records; all cited keys verified.

### Relation stage

- 2026-12-08: added the section "Relation to the semantics and harness (non-evidential)" between Open questions and this log (ADR-0006; LLM-assisted); the evidential part is unchanged.

### Relation check

- 2026-12-08, CFS: opening no longer says CFS "is no theory of linguistic competence" (a claim the baseline does not make); it now says CFS makes no claim about it.
- 2026-12-08, item 1: draws on Sections 8.2–8.3 (`elazar2021amnesic` and `ravfogel2021counterfactual` are cited in 8.2); Part VII locus dropped for length; bearing relabelled "test case".
- 2026-12-08, item 4: "does not classify network training" now says only that Part IV does not say whether network training is selection.
- 2026-12-08, item 5: removed "learns deterministic, invertible shuffles better" (no comparator in Section 5.2); now uses Section 5.2's NoHop-versus-hop result and states that treating perturbations as recodings is this section's reading.
- 2026-12-08, item 6: the baseline sanity echo is implemented (`validate_and_echo_organization`, `kernel/algebra_checks.py`, M1); only the Tool 4 server is M4 pending. Added L5-01 (dead replacements pass the echo); L9-05 located at spec 00 §1.1; L7-01 scoped to multi-factor instances with π as a value map; section numbers added.
- 2026-12-08, items 7–8: `elazar2021amnesic` located in Section 8.2; "supports" rule 1(b) changed to "motivates"; item 8 says trial-count fields (plural) exist and that spec 02 §3.4 motivates the gate by model label-sensitivity, and gives C6 and Jabberwocky their sections.
- 2026-12-08, symmetry: added "Translation into IR" as the strongest constraint on the harness (Section 8.4: `kim2022uncontrolled`, `li2023slog`, `wu2023recogs`, with `bruns2025exploring` as counter-evidence); folded the `ExprDAG` item into it and the follow-ups.
- 2026-12-08, tensions: interpretability item now states the bearing (a model meeting (E) would count without a separately stated theory), drops the speculative Part X placement and "the baseline is silent", and keeps Attack A's requirement; C5 item labels CFS-S10 a candidate awaiting approval; form-and-meaning item cites Part IV's "only through its inputs"; "Models use hierarchy" moved under "Checked, not found" because spec 00 §1.1 does not rely on the rationale it cuts against; the (RC) check dropped for length.
- 2026-12-08, checked without change: all CFS quotations against the baseline (Parts 0, III, IV, V, VIII, XV; Part XVI, Derivations 2, 3, 8, 9); `rawski2023modern` is Rawski and Baumont in `bibliography/references.bib`; every key in the section is cited in the evidential part; L7-01 code paths still present (`f2_a_nc_nv.py` lines 3491 and 3791); nothing outside the section and Review log changed.

### Claim check against notes and sources (2026-12-18)

Check of leads from a bulk reading pass against the notes, the verification records and, where needed, the sources (LLM-assisted; records in `bibliography/verification/review_claim_check_p1.json`).

- 2026-12-18, `tettamanti2009syntax`: lead 66, corrected: 'no work reconciling it with Musso et al. (2003) was found' widened the recorded search; now the search outcome note 10 records (no published response from the Moro group to this point).
- 2026-12-18, `tettamanti2009syntax`: follow-on, digest 10's 'no reconciliation with Musso et al. found' narrowed to the recorded search, as in lead 66.
