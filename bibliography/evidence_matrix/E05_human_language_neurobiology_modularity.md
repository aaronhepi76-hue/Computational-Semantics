---
title: "Evidence matrix, E05: Human language, its neurobiology, and dissociation tests of modularity"
status: reviewed
date: 2026-12-07
sources: ["02", "18", "10"]
method: "LLM-assisted, see workflows/evidence.js; LLM-assisted adversarial audit"
---

## E05. Human language, its neurobiology, and dissociation tests of modularity

Human language is the one system in which a discrete, hierarchically compositional symbol
system is uncontroversially present at Marr's computational level, so this domain asks what
behavioural, developmental, neuroimaging, intracranial, lesion and genetic evidence shows
about how that structure is acquired, computed and implemented, and whether it is carried
by dissociable, specialised components. Its strongest contributions are converging
evidence that the left-lateralised language system is modality-independent, that
arithmetic and formal-language comprehension do not engage the language network, a
non-engagement replicated across laboratories, and that deductive inference does not
engage it in two laboratories' designs, which group-level imaging contests (necessity is
thinner: for calculation one lesion study of three patients, and for the inferential core
of deduction one stimulation study of 15 adults with indirect support from two aphasic
patients given no purely deductive task; relational reasoning does not dissociate),
and (less decisively, from two research groups) that
comprehension builds hierarchical constituents beyond what n-gram and Markov predictors
capture; its weakest are the developmental and genetic dissociations once offered for a
grammar module, several of which failed to replicate or proved not to be grammar-specific.

Reading note: rows whose "What it shows" cell begins "Counter-evidence" record challenges
to a symbolic claim; for those rows the Strength column rates the evidence for the
challenge itself. The formal complexity results on central processes in note 18 belong
to the formal-results domain (E12) and are not repeated here.

| Paradigm | Citation(s) | Population or system | Manipulation | Result | What it shows about symbols | Criteria | Marr | Strength | Status |
|---|---|---|---|---|---|---|---|---|---|
| Elicited production of complex yes/no questions | [@crain1987structure]; challenge [@ambridge2008structure] | 30 English-speaking children aged 3–5 | Declaratives with relative-clause subjects, where fronting the linearly first auxiliary and fronting the main-clause auxiliary give different questions | Children "unerringly hypothesize structure-dependent rules": no structure-independent errors, and rules insensitive to the semantic properties of noun phrases. Ambridge et al. found occasional structure-dependence errors (auxiliary doubling) that track surface co-occurrence, but not the canonical structure-independent error produced systematically | The question rule is stated over constituents, not linear position. What is contested is the source of the constraint (innate or learned from input), not the absence of linear-rule errors | H, S | C | B | replicated with caveats (no large multi-site replication; source of the constraint contested) |
| Poverty of the stimulus: input counts and string-statistics learners | [@pullum2002empirical]; [@legate2002empirical]; [@reali2005uncovering]; [@kam2008bigrams]; [@berwick2011poverty] | Child-directed speech corpora; bigram, trigram and simple recurrent network models (Reali & Christiansen), with the bigram model re-tested by Kam et al. | Count the decisive sentences against benchmarks for parameters children set on known amounts of evidence; train string-statistics models and test them on the target question and on related constructions in English and Dutch | Decisive sentences occur in corpora (Pullum & Scholz) but are far too rare to suffice (Legate & Yang). The bigram model's preference for the correct complex question replicated for that construction but was "highly circumscribed": it failed on related English and Dutch constructions, and its success came from accidental bigram cues such as the frequent *who is* | Mixed. On the data premise, two corpus analyses disagree, and Legate & Yang's insufficiency verdict holds under their parameter-setting benchmark. On the learner premise, the string-statistics challenge (a subsymbolic success on the canonical test) did not generalise to related constructions, so it does not show that structure-dependent question formation is recoverable from local string statistics. Linking inference: a learner's failure to generalise (A) is read as showing that the target function (C) needs a hypothesis space restricted to structure-dependent rules; Berwick et al. add that none of the models addresses which form–meaning pairings a grammar generates. Strength rates the poverty-of-the-stimulus claim itself | H, S | C/A | C | contested (data premise disputed; the failure to generalise is a single study) |
| Hierarchical generalisation in sequence networks (computational poverty of the stimulus) | [@mccoy2020syntax]; [@yedetore2023poor]; qualified by [@mueller2023plant] | Sequence-to-sequence recurrent networks (nine recurrent-unit/attention combinations) and tree-structured networks; LSTMs and Transformers trained on about a child's quantity of child-directed speech; encoder–decoder Transformers pretrained on different corpora | Training data ambiguous between a linear and a hierarchical rule; test sentences on which the two rules diverge (question formation, tense reinflection, passivisation); architecture, pretraining corpus and model depth varied | Most sequential networks generalised question formation by the linear rule; two (a GRU with location-based attention and an SRN with content-based attention) preferred the hierarchical rule on question formation only; only tree-structured models chose the hierarchical generalisation on both tasks. The child-input-trained LSTMs and Transformers generalised "more consistent with an incorrect linear rule" [corrected by verifier]. Pretraining T5-style encoder–decoder Transformers on 5 million words of English child-directed speech ("a developmentally plausible amount of data", below the 8.5 million words the child-input study places near the low end of a three-year-old's input), then fine-tuning on ambiguous examples, gave a majority, not consistent, hierarchical preference on question formation (0.73 main-auxiliary accuracy for the best, 8-layer model; 0.49 for a 2-layer one), where web text and Simple Wikipedia needed 100 million words, and Wikipedia 1 billion, to reach "well over 50%"; passivisation reached 0.99, but every pretraining corpus was near ceiling from 10 million words; model depth mattered more than width (English, two tasks, T5-like models only) | Bears on the learner premise: in McCoy et al.'s architecture comparison, a hierarchical bias consistent across both tasks appeared only where hierarchy was built into the representation. Partial counter-evidence (subsymbolic success): two sequential architectures succeeded on question formation, and pretraining data and depth can induce a majority hierarchical preference in Transformers without explicit trees, from a child-sized amount of child-directed speech plus task fine-tuning children do not receive (linking inference: the rule a pretrained model adopts on ambiguous fine-tuning data (C) is taken as the bias pretraining induced (A); no representation was examined) | H, S | C/A | B | replicated with caveats (overlapping author teams; non-tree exceptions) |
| Anaphoric *one* in infancy | [@lidz2003infants]; challenge [@regier2004learning]; reply [@pearl2009domaingeneral] | 16- to 18-month-olds, English (22 analysed, 11 per condition); corpus analysis of their input | Preferential looking in which *one* can substitute for an N-bar constituent or for a bare noun (the study's own item: "Look! A yellow bottle.", then a yellow and a blue bottle with "Do you see another one?" or a neutral question) | Infants chose the N-bar (constituent) reading; in the corpus, about 95% of anaphoric uses of *one* were uninformative and 0.2% unambiguously indicated N-bar, too little information for unaided learning. Regier & Gahl proposed the reading is learnable from missing evidence; Pearl & Lidz replied that success requires domain-specific restrictions on which data the learner uses | Early constituent-based anaphora, if the looking measure indexes the N-bar reading; its learnability is disputed | H | C | C | contested |
| Artificial-language learning under ambiguous input | [@culbertson2014language] | English-speaking adults | Noun-phrase patterns equally consistent with a grammar preserving English linear order and one preserving English abstract structure (isomorphic meaning-to-form mapping) | Learners "overwhelmingly favor[ed] structural similarity over preservation of superficial order" | A learning bias for hierarchical, meaning-isomorphic structure over surface order. Linking inference: a learning preference (A) is read as a constraint on the hypothesis space (C) | H, S | C/A | B | single study |
| Controlled-input learning of an invented language (Epun) | [@smith1993learning]; [@smith1995mind] | Polyglot savant Christopher, with impaired general ("central") cognition (n = 1), and 4 controls | Possible rules vs structure-dependent but linguistically impossible rules vs structure-independent rules (e.g. an emphatic suffix on "the third orthographic word" of the clause) | Structure-independent operations "proved impossible for everyone"; the controls "all admitted to being baffled" by the word-counting rule. That holds clearly only for the word-counting emphatic rule: Christopher, and one of the four controls, handled an impossible agreement rule that the abstract also classes as structure-independent, which the authors attribute to his sensitivity to morphology. Structure-dependent impossible operations were within the controls' abilities and beyond Christopher in the initial stages, though he progressed with prolonged exposure. Possible operations were learned by all. The authors call their predictions "partially confirmed" and say the controls were too few for statistical comparison | Claimed: the language faculty restricts hypotheses to structure-dependent rules; general problem solving can learn structure-dependent impossible rules but not word-counting ones. Linking inference: a dissociation between preserved language learning and impaired central cognition in one learner (A) bears on the boundary of the faculty's hypothesis space (C). Alternative reading: adults in later fMRI learning studies acquired rules stated over fixed word positions to measurable proficiency [@tettamanti2002neural], so the unlearnability of the word-counting rule may reflect the Epun materials or teaching regime rather than a limit of general problem solving | H, S | C/A | C | single study (n = 1 savant and 4 controls; no replication; quotations checked verbatim against a retyped 2001 transcription, not the publisher's version, so no page numbers) |
| Impossible-language rule learning in fMRI | [@tettamanti2002neural]; [@musso2003broca] | 14 Italian adults (Tettamanti); German adults in two studies (Musso; 12 and 11 tested, 8 analysed in each) | Learning hierarchical (grammatical) rules vs rigid-position rules never found in natural languages; "real" Italian or Japanese rules vs "unreal" rules built from the same lexicon: negation after the third word (both languages), questions by reversing the word string (both), an indefinite article agreeing with the last noun of the phrase (Italian) and past tense on the second word counting from the right (Japanese), so three of the six unreal rules count word positions (the two negation rules and the Japanese past tense) | Grammatical rules selectively activated a left network including Broca's area. Proficiency was assessed for both rule types, and only proficiency with grammatical rules predicted Broca's activation. Musso's participants learned the unreal rules to "equally high" accuracy (91.6% and 94%, against 97% for real rules), with slower reaction times; "Increase of activation over time in Broca's area was specific for 'real' language acquisition only, independent of the kind of language" | A neural correlate of the boundary between possible (structure-dependent) and impossible (linear-order) rules, which appears in neural recruitment rather than in learnability: the unreal rules were learned to high accuracy. It shows a correlate, not that Broca's area implements the constraint. Comparisons with count-based impossible languages for language models hold for half of Musso's unreal rules; the reversals and last-noun agreement are different kinds of linear rule | H | I | B | replicated with caveats (conceptual replication within one research circle; small samples; no direct replication) |
| Rigid vs non-rigid rules outside language | [@tettamanti2009syntax] | 16 Italian adults | Learning rigid vs non-rigid (structure-based) rules in a language and a visuo-spatial domain | Acquiring non-rigid rules activated left BA44 in both domains; rigid rules did not | Counter-evidence to a language-specific boundary: the structure-sensitive computation in BA44 is cross-domain ("one single 'grammar without words'"), compatible with a human-specific but not a language-specific capacity | H | I | B | single study |
| Constituent size and sentence build-up, with jabberwocky controls | [@pallier2011cortical]; [@fedorenko2016neural]; alternative reading [@matchin2017role] | French adults (fMRI); epilepsy patients, English (ECoG) | 12-word visual streams built of constituents of 1 to 12 words, in real-word and pseudoword (jabberwocky) versions; sentences vs word lists vs jabberwocky vs nonword lists | Activation rose parametrically with constituent size in a left-hemisphere network; in IFG and posterior temporal regions the effect survived jabberwocky, while temporal pole, aSTS and TPJ showed it only with real words. Gamma power rose monotonically across sentences; the rise was reduced for jabberwocky and word lists and absent for nonword lists despite their higher memory demand [corrected by verifier] | Cortical activity scales with nested constituents built from function words and morphology, and the build-up is not a generic working-memory or load effect. Matchin et al. read the IFG/pSTS effects as top-down syntactic anticipation, "not necessary for building syntactic structure" | H | I | B | replicated with caveats (conceptual convergence across two laboratories and methods; interpretation contested between structure building and anticipation) |
| Frequency tagging of phrases and sentences, with lexical controls | [@ding2016cortical]; [@ding2017characterizing]; [@sheng2019cortical]; [@lu2026intracranial]; [@lo2022hierarchy]; [@lu2023deltaband]; [@martorell2026lowfrequency] (preprint) | Chinese and English listeners (MEG, ECoG); EEG listeners; MEG source imaging; 20 patients (sEEG); 31 Mandarin speakers (EEG); MEG listeners | Isochronous monosyllabic words, so that syllable, phrase and sentence rates differ (about 4, 2 and 1 Hz); known vs unknown language; reversing words within phrases, which keeps lexical regularities; semantically related word pairs predicted by a word2vec model to match sentences | Cortical activity tracked phrases and sentences only in a comprehended language, dissociated from acoustic cues and word predictability; reproduced with EEG, with MEG (left ATL and IFG) and with sEEG (superior temporal and inferior frontal sites for phrasal and sentential levels, Heschl's gyrus for syllables). Within-phrase reversal abolished delta synchronisation; word2vec-matched pairs gave a weaker 1 Hz response than sentences in a word-level task. A 2026 MEG preprint crossing structure (Spanish versus Basque word orders) with lexical content (words versus pseudowords) reports synchronisation "largely" to structural rather than lexical features, with lexical modulations (abstract only) | Endogenous tracking of multi-word units not explained by acoustics or transition probability; the within-phrase reversal and word2vec controls, and (as a preprint, not sole support) the structure-by-lexicon MEG design, argue against a purely lexical account, which remains contested (next row). Whether the units are syntactic constituents is open: Lu et al. read them as multi-word chunks built by syntactic or task-related rules, with semantic relatedness contributing in a minor way [corrected by verifier] | H | I | C | contested (effect replicated; interpretation disputed) |
| Frequency tagging: lexical, prosodic and chunking alternatives | [@frank2018lexical]; [@kalenkovich2022frequency]; [@glushko2022overt]; [@burroughs2021grammatical]; [@jin2020lowfrequency]; [@kazanina2023neurala]; [@slaats2026linguistic] (preprint) | A word-level vector model that does not combine words; Russian listeners (registered-report MEG); listeners with overt or imagined prosody; phrases with and without grammatical-category repetition; listeners given arbitrary task-defined chunks | Reproduce Ding et al.'s spectra without word combination; same words with structure changed by one affix; prosody aligned or misaligned with phrasing; category repetition varied; chunks defined by arbitrary rules | The word-level model reproduced the spectra. No MEG difference between structures differing by one affix ("peaks ... may stem from non-syntactic factors"). Aligned prosody boosted and misaligned prosody reduced constituent-rate peaks. Category repetition alone did not yield phrase-rate entrainment, but entrainment was reduced for phrases without it. Low-frequency responses tracked arbitrary rule-defined chunks. Kazanina & Tavano argue oscillations cannot build structure by chunking, since phrase durations are irregular [corrected by verifier]. An ECoG re-analysis (2026 preprint, abstract only) found high-gamma activity sensitive to constituency and to lexical probability "both in isolation and jointly", partly in shared neural populations | Counter-evidence, including a subsymbolic model that reproduces the signature: frequency tagging alone cannot tell syntactic constituency from lexical, prosodic or generic rule-based chunking (Jin et al. still exclude a purely lexical account). Joint coding of structure and lexical probability in high gamma constrains claims that the structure-building signal is purely structural; that a parser may use lexical probability as a cue while computing a non-probabilistic grammar is the notes' reply, not the authors' | H | I | B | contested |
| Hierarchical vs sequential predictors fitted to the same neural data | [@nelson2017neurophysiological]; [@brennan2016abstract]; [@zacharopoulos2026disentangling]; [@zhao2025decoding] | 12 epilepsy patients reading in their native English or French (intracranial) [corrected by verifier]; listeners to a naturalistic story (fMRI); MEG/EEG participants; 30 participants reading sentences (EEG) | Word-by-word sentences vs word lists, with node counts from phrase-structure parsers vs transition-probability models; hierarchical-grammar vs Markov-chain complexity metrics; hierarchical vs sequential computations in the same sentences; decoding a phrasal head's category at a verb-phrase boundary vs a sequentially and lexically matched position without one | High gamma in superior temporal and inferior frontal sites rose with each word and "decreased suddenly whenever words could be merged into a phrase", each word or phrase adding a similar amount; phrase-structure models beat transition-probability models at most sites except pMTG. Hierarchical metrics predicted left temporal time courses beyond Markov metrics, although Markov effects were widespread, including in the IFG [corrected by verifier]. MEG/EEG showed "a large dominance of hierarchical processing". The verb's syntactic category was reactivated about 600 ms after a verb-phrase boundary, not explained by conceptual association or predictability | Comprehension builds hierarchical constituents incrementally, beyond what n-gram and Markov predictors capture, while linear effects coexist. Linking inference: comparing parser predictors with site-wise activity (I) selects a structure-building algorithm (A); the "merge" signature is a parser's reduce step, not competence-level Merge, and the link is correlational or integrated, not explanatory. The four studies come from two groups (NeuroSpin: Nelson et al., Zacharopoulos et al.; Brennan's laboratory: Brennan et al., Zhao et al.), with a co-author shared by Nelson et al. and Brennan et al.; the sequential baselines are transition-probability and Markov models, so the comparison excludes those, not every sequential alternative | H | A/I | B | replicated with caveats (two groups with a shared co-author; correlational model fits; no direct replication of Nelson et al.) |
| Choosing among parsing algorithms that build the same structure | [@nelson2017neurophysiological]; [@coopmans2025language]; [@giglio2024diverging] | English and French readers (intracranial); Dutch story listeners (MEG); speakers and listeners in naturalistic fMRI | Node counts from bottom-up, top-down and left-corner parsers fitted to neural time courses | Bottom-up or left-corner fitted best in reading (Nelson et al.); top-down node counts fitted left frontal and temporal delta-band activity best (Coopmans et al.); comprehension was better fitted by a bottom-up and production by a top-down parser (Giglio et al.) | Neural data can choose among algorithms for one grammar (an integrated link), but the winning strategy differs by language, modality or task; this does not adjudicate between theories of Merge. Linking inference: fits of parser node counts to neural time courses (I) are read as the parser's control strategy (A) | H | A/I | C | contested (inconsistent across studies) |
| Minimal phrases vs word lists, and meta-analysis | [@zaccarella2015merge]; [@zaccarella2017building]; [@zaccarella2017reviewing] | German adults (fMRI); ALE meta-analysis of syntax-versus-word-list studies | Two-word phrases vs word lists; prepositional phrases and sentences vs lists; removal of confounding activity across studies | Phrases selectively activated the ventral-anterior left pars opercularis (BA44), consistently across individuals, while frontal operculum/anterior insula responded equally to both; prepositional phrases and sentences activated BA44 and a smaller pSTS region; meta-analytic convergence held only in left BA44 and inferior pSTS/STG, linked by tractography | Proposed implementational locus of minimal phrase building (Merge). Rival loci (pMTG; posterior temporal cortex first) and the anticipation reading remain live | H | I | C | contested |
| Hierarchy dissociated from working memory and from semantics | [@friederici2006brain]; [@makuuchi2009segregating]; [@goucha2015language] | German adults (fMRI) | Violations of a phrase-structure vs a finite-state artificial grammar; factorial crossing of centre-embedding with dependency distance; progressive removal of semantic information | Frontal operculum responded to violations of both grammars, and BA44 additionally to phrase-structure violations [corrected by verifier]; left pars opercularis activity rose with hierarchical embedding independently of dependency-distance memory load, which engaged a separate region; BA44 tracked structure as semantic information was removed, while BA45 tracked semantics | Hierarchical structure building is dissociable from working-memory load and from semantic content in BA44; the factorial design excludes a pure memory-load account of the embedding effect. The semantic dissociation conflicts with individual-subject fMRI that finds no syntax-selective region (next row) | H | I | B | single study (convergent studies from one group) |
| Selectivity for syntax across the language network | [@fedorenko2020lack]; [@matchin2017role]; [@pattamadilok2016role]; [@wu2019universal] | Healthy adults, individual-subject fMRI across three paradigms; parametric fMRI; a probe-verification design; Chinese speakers | Syntactic vs lexico-semantic manipulations in individually defined regions; parametric constituent size with anticipation; online tree extraction vs probe verification; Chinese phrases vs lists | "No regions were more strongly engaged by syntactic than lexico-semantic processing"; IFG/pSTS effects may reflect top-down anticipation; tree-extraction effects in IFG/pSTS appeared only at probe verification; Chinese phrases vs lists engaged BA45 and pSTG/pMTG, not BA44, although phrasal construction modulated the BA44-to-pMTG connection, which Wu et al. read as BA44's primary role in phrase-structure building [corrected by verifier] | Counter-evidence: no region is selective for syntax over word meaning at fMRI resolution, so structure building is not localised apart from lexical-semantic processing | H | I | B | contested |
| Intracranial separation of phrase structure from lexical and semantic content | [@murphy2022minimal]; [@murphy2024multiple]; [@zhu2022distinct] | 19 patients, English (sEEG/ECoG); intracranial patients; Chinese-speaking patients (high-density ECoG) | Adjective-noun phrases vs pseudoword pairs; phrase composition and agreement violations; syntactic vs semantic manipulations | In pSTS, closely neighbouring sites responded either to lexicality or to phrase structure, not both; composition effects arose at 210–300 ms, and pars triangularis and temporal pole encoded anticipation of composition. Composition and agreement violations raised high gamma first in pMTG/pSTS (about 300 ms), then in IFC (about 500 ms). Distinct spatiotemporal IFG patterns for syntax and semantics, syntax possibly earlier | Phrase-structure-selective sites exist and are separable from lexical and semantic processing, with posterior temporal cortex preceding frontal cortex. That such a mosaic would escape group fMRI is an inference, not the authors' claim [corrected by verifier] | H | I | B | single study (convergent; two from one group) |
| Lesion and atrophy mapping of syntax | [@wilson2011syntactic]; [@matchin2023grammatical] | Patients with primary progressive aphasia (DTI and fMRI); stroke patients (lesion-symptom mapping) | Damage to dorsal (SLF/arcuate) vs ventral tracts; agrammatic vs paragrammatic production deficits related to receptive syntax | Dorsal but not ventral tract damage predicted deficits in syntactic comprehension and production; paragrammatic, not agrammatic, production deficits were associated with receptive syntactic deficits | Causal (lesion) evidence that syntax depends on dorsal frontotemporal tracts (Wilson et al.); the stroke data weaken the classic link between agrammatism, Broca's area and core syntax (Matchin et al.) | H | I | B | single study (each) |
| Modality independence: sign-language lesions and imaging | [@hickok1996neurobiology]; [@petitto2000speechlike]; [@trettenbrein2021functional]; [@matchin2022cortical] | 23 deaf signers with unilateral lesions; profoundly deaf signers (PET); ALE meta-analysis of 23 studies (316 deaf signers); ASL signers (fMRI) | Left vs right lesions, sign vs non-linguistic gesture; producing and viewing signs; sign comprehension pooled across studies; syntactic complexity in ASL | Left-hemisphere dominance for sign as for speech, although sign relies on visuospatial rather than rapidly changing temporal information; correlation analyses suggest that sign production and non-linguistic gesture are "largely independent"; left inferior frontal activation in sign production and bilateral planum temporale activation when viewing signs or meaningless sign parts; sign comprehension strongly left-lateralised in Broca's area, whose sign-specific voxels are also engaged by spoken and written language ("a supramodal hub"); syntactic complexity in ASL engaged left aSTS and pSTS | The left-lateralised language system is not tied to speech, audition or rapid temporal processing. Linking inference: the same cortical substrate (I) across modalities supports a modality-independent characterisation of the computation (C). The modality contrast itself excludes a speech- or auditory-specific account; the sign–gesture correlation argues against, without excluding, a general motor account (dominance "not reducible solely to" sensory or motor processes); that the combinatorial (syntactic) computation in particular is shared rests on one ASL syntax study and the meta-analytic overlap in Broca's area | H | C/I | A | established |
| Emergent sign languages | [@senghas2004children]; [@sandler2005emergence] | First cohorts of deaf Nicaraguan signers vs Spanish-speaking gesturers; signers of Al-Sayyid Bedouin Sign Language | Segmentation and combination of motion events, compared with co-speech gesture; word order across one generation | Child signers analysed events into elements and sequenced them "into hierarchically structured expressions according to principles not observed in gestures accompanying speech", and successive cohorts extended this procedure; ABSL developed systematic word order within one generation | Learners impose discrete, combinatorial and hierarchically organised units that their gestural input lacks. Linking inference: structure present in learners' output but absent from their input (A) is attributed to the learners' computational capacity (C). Successive cohorts contributed, so transmission across learners is part of the process; the ABSL result concerns systematic word order, not hierarchy | D, H | C/A | B | single study (one per language) |
| Dissociation of the language network from reasoning and formal symbol manipulation | [@varley2005agrammatic]; [@varley2000evidence]; [@monti2009boundaries]; [@fedorenko2011functional]; [@ivanova2020comprehension]; [@liu2020computer]; [@kean2026evidence]; [@coetzee2022dissociating]; non-sufficiency [@reverberi2009cortical; @monti2012logic]; review [@fedorenko2016language] | 3 men with large left perisylvian lesions and severe agrammatism; an agrammatic aphasic patient; healthy adults (fMRI, individually localised language regions; 29 in Kean et al.); programmers reading code (two laboratories); two men with severe agrammatic aphasia and 40 age-matched controls; 15 healthy adults under theta-burst stimulation; frontal-lesion patients with preserved language | Calculation including bracket equations; causal reasoning and theory of mind; logic vs linguistic inference; arithmetic, working memory, cognitive control and music in language-localised regions; code (Python, ScratchJr) vs content-matched sentence problems, and code vs formal-logic and language localisers; syllogism, matrix-reasoning and rule-induction difficulty in fMRI; rule induction and matrix reasoning in aphasia (no purely deductive task given); continuous theta-burst inhibition of left BA 44; elementary deductions after frontal lesions | Basic calculation intact, including "problems involving recursiveness and structure-dependent operations"; causal reasoning and theory-of-mind performance retained; logic inference alone recruited core regions outside perisylvian cortex and linguistic inference perisylvian regions, with shared frontoparietal support areas [corrected by verifier]; "little or no response" of language regions to the non-linguistic tasks; the language network responded "weakly or not at all" to code, which recruited a left fronto-parietal network overlapping extensively with formal logic and little with language; the individually localised language network did not respond to deductive or matrix-reasoning difficulty and responded weakly but reliably to rule induction; two men with severe agrammatic aphasia performed like controls on rule induction and above age norms on matrix reasoning; BA 44 inhibition impaired linguistic but not deductive reasoning, which the authors call "preliminary causal evidence"; left lateral (with impaired working memory) and medial, not right, frontal lesions impaired elementary deduction in patients with preserved language | Recursive, structure-dependent calculation neither engages nor, on the lesion evidence, requires the perisylvian language network; the evaluation of deductive inferences and the comprehension of an artificial formal language do not engage it (for deduction the non-engagement is contested and necessity is weaker, and for code necessity is untested; see Scope). Linking inference: a lesion and imaging dissociation (I) implies separate representations and procedures (A); the further step to a non-linguistic medium of thought needs premises about representational format. Counter-evidence to the thesis that I-language is the medium of thought if that thesis is tied to this network. Scope: imaging of deduction is contested (Monti's core regions outside the language network against a 28-study meta-analysis that finds left IFG recruited). The frontal-lesion study shows only that language is not sufficient for deduction (patients with preserved language impaired), not that deduction proceeds without language; for deduction the necessity claim rests on one stimulation study of 15 adults, which inhibited one region of the network and which its authors call preliminary, and indirectly on two aphasic patients whose only task with a deductive component, matrix reasoning, also taxes induction; imaging, including individual-localiser non-response, bears on engagement, not necessity; so the claim is weaker than for calculation, not independently replicated, and an inference across literatures rather than one study's result; language regions may still serve verbal encoding, content-laden reasoning and conclusion generation. The necessity claim holds on convergent but thin evidence, not independently replicated, for structure-dependent calculation (one lesion study of three patients, plus one algebra case [@klessinger2007algebra]) and for reorientation (E06-11; a small aphasia series [@bek2010language], with dual-task studies whose results are mixed), more weakly for formal deduction, and only as single-case or single-study extensions for belief attribution, algebra, event semantics and visual recursion (E06); it covers neither reasoning in general nor exact-fact retrieval; for code the evidence is non-engagement in imaging only (E09.2): aphasic patients are disproportionately impaired on relational reasoning and card sorting (see Contested) | H, I, V | A/I | B | replicated with caveats (non-engagement by arithmetic, mathematics and code replicated across laboratories; non-engagement by logic evaluation reported by two laboratories and contested by group-level imaging; necessity for structure-dependent calculation from one lesion study of three patients plus one algebra case, not independently replicated; for the inferential core of deduction from one stimulation study of 15 adults, with indirect support from two aphasic patients given no purely deductive task; non-engagement only for code; whether the "language network" is a natural kind is disputed) |
| Regular vs irregular past tense in acquired disorders | [@ullman1997neural]; [@ullman2005neural]; [@tyler2002phonology]; [@marslenwilson1997dissociating]; [@tyler2002dissociations]; [@meteyard2013lesions] | Aphasic, Alzheimer's, Parkinson's and Huntington's patients; 20 aphasic patients; 4 patients with left inferior frontal damage; 5 nonfluent left inferior frontal patients and 4 patients after herpes encephalitis; 12 stroke patients | Regular, irregular and novel verbs in production, reading and judgement, with frequency, phonological complexity and articulation held constant; speeded same-different on *hugged/hug* vs *taught/teach*, *trade/tray* and *nugged/nug*; regular and irregular past-to-stem priming; matched vs unmatched items with lesion mapping | Posterior aphasia and Alzheimer's impaired irregulars more, anterior aphasia and Parkinson's regulars and novel verbs. In 20 aphasics, nonfluent frontal patients were worse on regulars and fluent temporal patients on irregulars, "even when ... phonological complexity ... [was] held constant". Frontal patients were slowest on regular pairs, uncorrelated with their phonological impairment. Frontal damage abolished regular but not irregular priming; temporal damage impaired irregular elicitation. Of 12 stroke patients, 6 showed a regular deficit on unmatched items and only 3 on closely matched items | A rule-like affixation over a variable (stem + *-ed*) is dissociable from stored irregular forms, in a subset of patients. Linking inference: a double dissociation between behavioural classes (A) is read as two separable computations, and lesion site (I) as their location, under subtraction and transparency assumptions | V, D | A/I | C | contested |
| Phonological-confound challenge to the past-tense dissociation | [@bird2003deficits]; [@braber2005relationship]; [@lambonralph2005what]; target model [@joanisse1999impairments]; [@mcclelland2002rules] | 10 nonfluent aphasic patients; 8 nonfluent aphasic patients; a single-mechanism network model of inflection | Regulars vs irregulars matched for phonological complexity; same-different judgements on *man/manned* vs the non-morphological *men/mend*; error analysis; sensitivity to consonant clusters and stress; damage to phonological vs semantic representations in the model | The regular disadvantage in production disappeared with matched items; patients were equally poor on morphological and non-morphological pairs; errors were mostly phonological simplifications; patients with the largest regular–irregular gap were most sensitive to consonant clusters and stress position [corrected by verifier]. In the model, phonological damage impaired nonce forms most, regulars and irregulars not differing reliably, and semantic damage impaired irregulars most [corrected by verifier] | Counter-evidence, including a subsymbolic model that produces a dissociation without a rule: the regular deficit can be phonological rather than a loss of the rule | V | A | B | contested |
| Neural locus and timing of the inflectional computation | [@longworth2005basal]; [@sahin2009sequential]; [@ullman2004contributions] | Patients with subcortical stroke, Parkinson's or Huntington's disease; epilepsy patients with intracranial probes in Broca's area (with fMRI) | Striatal dysfunction vs a selective regular-past deficit (elicitation, priming); reading words verbatim vs inflecting them | No consistent association between striatal dysfunction and a selective regular deficit, with comprehension of morphological structure spared. Neighbouring probes in Broca's area showed lexical (about 200 ms), grammatical (about 320 ms) and phonological (about 450 ms) processing, identically for nouns and verbs | The algorithmic dual-route claim is separable from its basal-ganglia "procedural" mapping, which is weakened. Linking inference: a temporally distinct inflection stage in circuit activity (I) is what a separate grammatical computation (A) predicts, but it does not show that the stage applies a rule rather than retrieving a stored form | V | A/I | B | single study (each) |
| KE family: claimed grammar-specific inherited deficit | [@gopnik1990feature]; [@gopnik1991familial]; [@ullman1999inflectional] | Three-generation family (KE) with a disorder associated with a single dominant gene | Tests of tense, number and derivational morphology; production of overregularisations and novel past forms | Abstract morphology reported impaired, with inflected forms learned as unanalysed lexical items ("feature-blind" grammar); affected members produced no overregularisations (*digged*) or novel regular pasts (*plammed*) but did produce novel irregularisations (*crive–crove*), and showed frequency effects on regulars | Claimed: an inherited deficit in rules or paradigms over variables, compensated by memorisation. The grammar-specific reading did not survive fuller testing (next row) | V | A | C | contested (grammar-specific reading not supported) |
| KE family: broad phenotype and FOXP2 | [@varghakhadem1995praxic]; [@watkins2002behavioural]; [@varghakhadem2005foxp2]; [@lai2001forkhead] | Affected and unaffected KE members; adult stroke aphasics; an unrelated individual (CS) with a similar disorder | Linguistic, nonverbal and orofacial-praxis batteries; comparison with aphasics; structural and functional imaging; positional cloning and a translocation | The phenotype "transcends impaired generation of syntactical rules", with articulatory, intellectual, linguistic and orofacial praxic deficits; "remarkably similar profiles" to stroke aphasics, though the aphasics performed significantly better on several tests; repetition of nonwords with complex articulation discriminated affected from unaffected members [corrected by verifier]; abnormalities in motor and speech regions including the caudate nucleus; a point mutation in the FOXP2 forkhead domain, also disrupted by a translocation in CS | Counter-evidence to a grammar module: the family "provides no support for the existence of 'grammar genes'"; the disorder is broad, centred on orofacial sequencing. Linking inference: a gene and brain abnormalities (I) are tied to a behavioural profile (A) that is not grammar-specific | V | A/I | B | replicated with caveats (authors offer two accounts: a common sequencing or procedural-learning deficit, or an articulation deficit plus general delay) |
| FOXP2 as a gene selected for language | [@enard2002molecular]; [@krause2007derived]; [@coop2008timing]; [@maricic2013recent]; [@atkinson2018evidence]; [@enard2009humanized]; used in [@pinker2005faculty] | Human, chimpanzee and Neanderthal FOXP2 sequences; hundreds of globally distributed human genomes; mice carrying the two human substitutions | Tests for a recent selective sweep; ancient-DNA sequencing; reanalysis across diverse populations; phenotyping humanised mice | The original pattern "strongly suggest[ed]" recent selection. Neanderthals carry both derived changes on the haplotype linked to the sweep, placing them before a common ancestor of about 300,000–400,000 years ago (Coop et al. raise low gene flow and contamination). A derived intron-8 regulatory change was proposed as a candidate. Reanalysis found no recent positive or balancing selection; the signal "appears to have been due to sample composition". Humanised mice show altered vocalisations and striatal plasticity | Failed replication of the premise that a gene affecting grammar was the target of a recent selective sweep in modern humans: both derived changes are shared with Neanderthals (questioned on gene-flow and contamination grounds) and the re-analysis found no recent selection. A human-derived regulatory change remains a candidate for a later sweep, and ancient selection on the human lineage is neither established nor excluded. The genetic argument therefore no longer discriminates between piecemeal adaptation and the recursion-only view; it is neutral for single-step Merge, whose proponents place FOXP2 on the side of externalisation [@berwick2016why] | H (indirect) | I | C | failed replication (of the recent-sweep premise only) |
| Grammatical SLI and the heritability of tense marking | [@vanderlely1998evidence]; [@vanderlely2001past]; [@vanderlely2005domain]; [@fonteneau2008electrical]; [@marinis2007online]; [@bishop2006distinct]; challenges [@ullman2005specific]; [@bishop2006what]; [@bishop2017phase] | Child AZ; G-SLI children aged 9 to 12 and language-matched controls; G-SLI children (ERP; cross-modal priming); 173 twin pairs | Grammar vs auditory and nonverbal tests; regular vs irregular past; syntactic vs semantic violations; priming at the verb vs at the gap in *wh*-questions; tense marking vs phonological short-term memory | AZ: normal auditory and nonverbal performance with severe grammatical impairment. G-SLI children lacked the controls' regular-over-irregular advantage and showed frequency effects on regulars; grammar-specific ERP responses to syntactic violations were selectively abnormal, with normal semantic and auditory responses; priming occurred at the verb rather than at the gap. In twins, tense marking and phonological memory were each heritable with "minimal phenotypic and etiological overlap" | Claimed: a grammar-specific developmental impairment of rules over variables and of filler–gap dependencies in a subgroup. The twin result shows separable heritable components, not a grammar module. Linking inference: ERP and priming signatures (I) are read as failed dependency building (A) | V, RF | A/I | C | contested |
| Williams syndrome as the mirror image of SLI | [@bellugi2000neurocognitive]; [@clahsen1998syntax]; [@thomas2001past]; [@karmiloffsmith1997language]; [@brock2007language]; [@paterson1999cognitive]; [@thomas2002developmental] | 4 English-speaking children with WS; 21 WS participants and four typically developing groups (aged 6, 8 and 10, and adults); WS individuals with high verbal mental age; WS and Down syndrome infants and adults | Regular vs irregular inflection and syntax; control for verbal mental age; French grammatical gender agreement and embedded sentences; numerosity vs vocabulary across age | Clahsen & Almazan reported unimpaired syntax and regulars with error-prone irregulars. With verbal mental age controlled, Thomas et al. found no selective irregular deficit, though the WS group generalised less to novel strings [corrected by verifier]. Gender agreement and embedding remained impaired; syntax, morphology, phonology and pragmatics are no better than nonverbal ability predicts. WS infants did relatively well on numerosity and poorly on vocabulary, the reverse of the adult profile | The claimed dissociation does not hold: neither the "intact grammar, impaired cognition" dissociation nor the WS regular–irregular split survives, and adult end states do not reveal infant starting states (the residual-normality assumption is often violated). Strength rates the original claim | V | A | C | failed replication |
| Structure-dependent and logical principles in Williams syndrome | [@musolino2010uncovering]; [@perovic2007complex] | Individuals with WS, mental-age-matched children and adults | Truth-value judgements on scope and c-command, entailments and De Morgan's laws with negation and disjunction; binding of reflexives and pronouns; raising | Knowledge of scope and c-command, of entailments and De Morgan's laws, and of their relation was present in all groups, with WS performance slightly below mental-age controls only on that relation, attributed to limited processing resources [corrected by verifier]; reflexive binding by a c-commanding antecedent was intact in all WS participants, pronoun constraints were delayed and raising severely delayed | Structure-dependent principles and entailment patterns over logical operators develop despite low general cognitive ability, though not as a clean double dissociation. Linking inference: preserved judgement patterns (A) are read as preserved structure-dependent and logical knowledge (C) | H, I | C/A | B | single study (two convergent studies) |
| Exhaustive lexical access in context | [@swinney1979lexical]; [@tabossi1988accessing]; [@duffy1988lexical] | Adults (cross-modal priming; reading) | Strongly biasing context; probe immediately after vs a few syllables after an ambiguous word; context priming a salient feature of the dominant meaning | Both meanings were facilitated immediately after the word, even in a strongly biasing context, and only the appropriate one a few syllables later. When the context primed a salient feature of the dominant meaning, only that meaning was facilitated (selective access); in reading, context changed the relative availability of meanings without preventing access to the dominant one (reordered access) | Retrieval of discrete lexical entries is largely context-independent, with selection after access: a modular signature for balanced and dominant meanings, qualified by context effects on availability | D | A | B | replicated with caveats |
| Syntax-first autonomy: garden paths and an early ERP component | [@frazier1978sausage]; [@ferreira1986independence]; [@trueswell1994semantic]; [@clifton2003use]; [@friederici2002towards]; [@steinhauer2012early] | Adult readers (eye tracking); listeners (ERP) | Animate vs inanimate (implausible-agent) head nouns in reduced relatives; biasing discourse context; phrase-structure violations | Garden-path difficulty regardless of animacy and despite context (Ferreira & Clifton); immediate animacy effects with stronger constraints (Trueswell et al.); initial difficulty at the *by*-phrase regardless of animacy in a further re-run (Clifton et al.). An early left-anterior negativity for phrase-structure violations, whose reliability and validity a review questioned, judging its functional significance largely unclear while not claiming to have falsified it [corrected by verifier] | Whether structure building is initially encapsulated from semantics is unresolved; the ERP evidence for an encapsulated first stage is uncertain rather than refuted. Linking inference (ERP): component latency (I) is read as stage order (A) | H | A/I | C | contested |
| Referential and visual context in attachment decisions | [@altmann1988interaction]; [@clifton1989ambiguity]; [@britt1994interaction]; [@tanenhaus1995integration]; [@spivey2002eye]; [@snedeker2004developing]; [@ferreira2013language] | Adult readers; adult listeners with head-mounted eye tracking; five-year-olds and adults | One vs two possible referents for a definite noun phrase; one- vs two-referent visual displays ("Put the apple on the towel in the box"); prerecorded speech; preview and display size | A two-referent context shifted prepositional-phrase attachment towards the noun-modifier reading, for verbs with optional but not obligatory arguments; a two-apple display eliminated garden-path looks to the empty towel, and a report of two experiments replicated this with prerecorded speech excluding prosody and experimenter demand [corrected by verifier]; five-year-olds' final interpretations relied on verb bias alone, though their eye movements showed an emerging sensitivity to the scene [corrected by verifier]; garden-path looks appeared only with preview and few-object displays | Counter-evidence to encapsulation of selection: context chooses among analyses within a few hundred milliseconds. Autonomous structure generation survives in a symbolic, "weakly interactive" parser in which context selects among parser-proposed analyses | H | A | B | replicated with caveats |
| Social-contract content effects in the selection task | [@cosmides1989logic]; [@cosmides1992cognitive]; [@gigerenzer1992domain]; [@sugiyama2002cross]; [@cosmides2010adaptive]; challenges [@cheng1985pragmatic]; [@sperber1995relevance]; [@sperber2002use]; [@fodor2000why]; [@carlisle2005questioning]; reply [@fiddick2000interpretation] | Adults (including Harvard undergraduates); Shiwiar hunter-horticulturalists | Social contracts vs descriptive conditionals; "switched" contracts; perspective (e.g. employer vs employee); intentional vs accidental violations; abstract permission rules; relevance-manipulated rule-context pairs | Facilitation for unfamiliar social contracts; cheater-detecting rather than logically falsifying choices on switched contracts; perspective-dependent selections; Shiwiar as accurate at cheater detection as Harvard undergraduates and as poor on descriptive conditionals; violation search rose only when violations would reveal intentional cheating. Challenges: an abstract permission rule improves performance; correct performance can be elicited "in any conceptual domain" by relevance; deontic and indicative rules differ in logical form; the cheater pattern appears without a cheater-detection context | Content-specific inference is robust; the inference to an innate, dedicated cheater-detection module is contested by schema, relevance-theoretic and logical-form accounts. Linking inference: a content effect in behaviour (A) is read as a specialised function selected for social exchange (C) | I | C/A | C | contested (effect replicated; module contested) |
| Neural dissociation of social-contract from precaution reasoning | [@stone2002selective]; [@fiddick2005social]; [@ermer2006theory]; [@fiddick2004domains] | Patient R.M. with bilateral limbic damage (orbitofrontal cortex, temporal pole, amygdala), with normal and brain-damaged controls; healthy adults (imaging); behavioural samples | Social-contract vs precaution rules matched for form and difficulty | R.M. performed significantly worse on social-contract than on precaution rules relative to controls; imaging found different activations, with theory-of-mind regions engaged only by social exchange; behavioural studies found a systematic distinction between the two kinds of deontic rule | Separable reasoning about social exchange: domain-specific inference, which a general processor over innate domain-specific information can also accommodate; it does not show that all central cognition is modular. Linking inference: lesion and activation differences (I) are read as separable procedures (A); activation differences between rule contents do not by themselves show separate inference procedures, so the lesion case carries the procedural claim | I | A/I | B | single study (one lesion case, unreplicated; two imaging studies) |

### Contested and counter-evidence rows

- **Yes/no questions (B, counter-evidence noted).** Ambridge et al. argue that the
  occasional errors track input co-occurrences, so the constraint need not be innate
  [@ambridge2008structure; @ambridge2014child]. Response: the canonical
  structure-independent error is not produced systematically even in their data, so their
  argument concerns the source of the constraint, not its existence [@ambridge2008structure].
- **Input counts and string-statistics learners (C; contains a subsymbolic success).**
  The decisive evidence exists in corpora [@pullum2002empirical] and string-statistics
  models prefer the correct question [@reali2005uncovering]. Response: the evidence is too
  rare [@legate2002empirical]; the bigram success is circumscribed and rests on accidental
  cues [@kam2008bigrams]; and none of the models addresses constrained form–meaning
  pairings [@berwick2011poverty]. An ideal-learner grammar-comparison model can select a
  hierarchical grammar from child-directed speech [@perfors2011learnability]; its
  inference framing is out of scope, and Berwick et al. reply that inferring hierarchical
  constituency is orthogonal to whether rules are structure-dependent. Beyond question
  formation, autoregressive language models acquire filler–gap dependencies and island
  constraints, which their authors take as evidence against the argument from the
  poverty of the stimulus "for this particular structure" [@wilcox2024using]; their
  smallest model was trained on about 90 million tokens of adult-directed text, about
  eight years of a child's input on the authors' estimate, so the input is not
  child-directed. Response: networks trained on child-sized corpora do not acquire
  parasitic gaps or across-the-board movement [@lan2024large]. The machine-side rows are
  in E09.
- **Sequence networks (B; partial subsymbolic success).** Two sequential architectures
  preferred the hierarchical rule on question formation [@mccoy2020syntax], and
  pretraining T5-style Transformers on 5 million words of child-directed speech, a
  child-sized amount on the estimate of the child-input study, with depth mattering more
  than width, induces a majority hierarchical preference on question formation (0.73)
  without explicit trees, where web text needed 100 million words to reach "well over
  50%"; on passivisation every corpus was near ceiling [@mueller2023plant] [Marr:C].
  Response: only tree-structured models did so on both of McCoy et al.'s tasks, and
  child-scale training of LSTMs and Transformers yields the linear rule
  [@yedetore2023poor]; children "unerringly hypothesize structure-dependent rules" between
  ages 3 and 5 [@crain1987structure], so a 0.73 majority falls short of the child profile
  (the notes' inference), and the models were fine-tuned on examples children do not
  receive; no reply specific to the child-directed-speech result was located. The subsymbolic results qualify the conclusion
  that the bias requires built-in trees: on the common statement, hierarchical
  generalisation emerges in vanilla architectures mostly only with pretraining beyond
  child input, very long training or particular objectives, with the
  child-directed-speech result as the exception [Marr:C/A].
- **Anaphoric *one* (C).** Regier & Gahl's learnability model [@regier2004learning];
  response: success requires domain-specific restrictions on the learner's data
  [@pearl2009domaingeneral].
- **Epun (C, single case).** One savant and four controls, unreplicated; the quotations
  were checked only against a retyped transcription, and the authors call their
  predictions "partially confirmed", with an impossible agreement rule handled by
  Christopher and one control [@smith1993learning]. Adults in later fMRI learning studies
  acquired rules stated over fixed word positions to measurable proficiency
  [@tettamanti2002neural], so "impossible for everyone" may not generalise beyond the
  Epun materials. Response: Smith et al. predicted that structure-independent rules would
  be handled, if at all, by non-linguistic systems, and the source notes found no failed
  replication; the fMRI studies place the possible/impossible boundary in neural
  recruitment rather than in learnability [@tettamanti2002neural; @musso2003broca], where
  Musso's unreal rules were learned to 91.6% to 94% accuracy.
- **Visuo-spatial BA44 (counter-evidence).** Non-rigid rules engage BA44 outside language
  [@tettamanti2009syntax]. Response: the original FLN hypothesis allowed the core
  computation to be human-specific without being language-specific [@hauser2002faculty];
  no response from the authors of the impossible-language studies to this specific point
  was found in the notes.
- **Frequency tagging (C) and its alternatives (counter-evidence; subsymbolic success).**
  A word-level vector model reproduces the spectra [@frank2018lexical]; a registered MEG
  study found no structural effect [@kalenkovich2022frequency]; prosody and category
  information contribute [@glushko2022overt; @burroughs2021grammatical]; arbitrary
  task-rule chunks also produce tracking [@jin2020lowfrequency]. Response: within-phrase
  reversal abolishes the response although lexical regularities are kept
  [@lo2022hierarchy]; lexical association does not produce sentence-like responses
  [@lu2023deltaband]; n-gram statistics do not explain the tracking [@ding2017rulebased];
  Ding defends a hierarchical-structure-building account [@ding2023lowfrequency]. In the
  correspondence, Lo et al. defended multi-word chunking by questioning that syntax is
  hierarchical phrase structure [@lo2023linguistic], and Kazanina & Tavano replied that
  the alternatives cited also use hierarchical representations [@kazanina2023replya]. A
  symbolic-connectionist binding model (DORA) also produces oscillatory patterns
  resembling the cortical signals [@martin2017mechanism], so the signature is compatible
  with structured representations as well as with the word-level model. Two 2026
  preprints (abstracts only; never sole support) bear on both sides: an MEG study reports
  synchronisation largely to structure rather than lexical content
  [@martorell2026lowfrequency], against a purely lexical account, and an ECoG re-analysis
  finds constituency and lexical probability coded in isolation and jointly
  [@slaats2026linguistic], against a purely structural one. No reply to either was found;
  that structure-building parsers may weight lexical cues is the notes' inference.
- **Hierarchical vs sequential predictors (B after audit).** Challenge: sequential
  structure has "considerable explanatory power" and hierarchical processing "is often
  not involved" [@frank2012hierarchical]; recursion "emerges gradually by piggybacking on
  domain-general sequence learning abilities" [@christiansen2015language]. Response: when
  both are modelled on the same data, hierarchical predictors explain activity that
  transition-probability and Markov predictors do not [@nelson2017neurophysiological;
  @zacharopoulos2026disentangling], although Markov effects are widespread, including in
  the IFG [@brennan2016abstract]. Audit caveats: the four studies come from two groups
  with a shared co-author, the fits are correlational, and the sequential baselines are
  n-gram and Markov models.
- **Parsing strategy (C, contested).** Different parsers win in different studies
  [@nelson2017neurophysiological; @coopmans2025language; @giglio2024diverging]. The
  generative reading is that these are language-, modality- or task-specific algorithms
  for one competence grammar; this has not been tested directly.
- **BA44 as the Merge locus (C) and the selectivity challenge (counter-evidence).** No
  syntax-selective region at fMRI resolution [@fedorenko2020lack]; anticipation reading
  [@matchin2017role]; probe-only effects [@pattamadilok2016role]; BA45 in Chinese
  [@wu2019universal]; a competing posterior-temporal architecture
  [@matchin2020cortical]; and, inside the generative camp, the view that Broca's region's
  role in comprehension is "best explained by the syntactic movement account" rather than
  structure building in general [@grodzinsky2008battle]. Response: meta-analytic convergence on BA44 and pSTS once
  word-list confounds are removed [@zaccarella2017reviewing]; intracranial
  phrase-structure sites interleaved with lexical sites [@murphy2022minimal]; syntax
  separable from semantics in IFG [@zhu2022distinct]; and Wu et al.'s own causal modelling
  assigns BA44 the primary role in phrase-structure building [@wu2019universal].
- **Language and reasoning dissociate (A, counter-evidence to language as the medium of
  thought).** Structure-dependent calculation is spared in three men with severe
  agrammatism [@varley2005agrammatic], two men with severe agrammatic aphasia performed like
  controls on rule induction and above age norms on matrix reasoning, though no purely
  deductive task was given to them [@kean2026evidence], and reasoning engages the language
  network little or not at all [@kean2026evidence; @fedorenko2016language]; the
  further claim that language is primarily a tool for communication is made in
  [@fedorenko2024language]. Counter-evidence that limits the scope of the B rating:
  content-based syllogistic reasoning recruits a left temporal system
  [@goel2000dissociation]; generating conclusions from propositional premises engages
  left BA44/6 and BA40 [@reverberi2007neural]; a meta-analysis of 28 deduction studies
  finds a left frontoparietal network including left IFG, "more consistent with Goel's
  account", while conceding it cannot give "definitive evidence" [@prado2011brain]; and
  in 107 left-hemisphere stroke patients, relational items of Raven's matrices were
  disproportionately impaired in aphasia, linked to left temporal and inferior parietal
  lesions [@baldo2010relational] (rated C, contested, as E09.7), and aphasic patients are
  impaired on card sorting [@baldo2005problem]; on matrix reasoning the two aphasic
  patients' above-norm scores and the 107-patient relational deficit disagree about one
  task family in different samples, two selected cases against a group. Reply:
  individually localised language regions do not respond to deductive or matrix-reasoning
  difficulty and respond only weakly to rule induction [@kean2026evidence], which bears on
  engagement, not necessity; in 15 healthy adults, continuous theta-burst inhibition of
  left BA44 impaired linguistic but not deductive reasoning, a result its authors call
  "preliminary causal evidence" [@coetzee2022dissociating]; profound aphasia is rare, so even "a handful of
  participants" is informative, and associations in stroke can reflect the proximity of
  language and other cognitive areas [@kean2026evidence]; and the fluid-intelligence loss
  tracks multiple-demand rather than language damage [@woolgar2018fluid]. The
  frontal-lesion study shows that left lateral (only with impaired working memory) and
  medial, not right, frontal lesions impair elementary deduction in patients described as
  having preserved language, so language is not sufficient for deduction
  [@reverberi2009cortical; @monti2012logic]; it does not test deduction without language
  [Marr:A/I; linking inference: impaired deduction with spared language (I) shows
  non-sufficiency (A); only spared deduction with impaired or blocked language bears on
  necessity]. Resolution: imaging of deduction is contested [@monti2009boundaries;
  @prado2011brain]; the necessity claim that the inferential core of deduction does not
  require the language network rests on one stimulation study of 15 adults and,
  indirectly, on two aphasic patients given no purely deductive task
  [@coetzee2022dissociating; @kean2026evidence]; neither line has been independently
  replicated, so "replicated" does not apply to deduction.
  Common statement on scope: the necessity claim holds on convergent but thin evidence,
  not independently replicated, for landmark-geometry reorientation (a small aphasia
  series [@bek2010language], with dual-task studies from several laboratories whose
  results are mixed) and structure-dependent calculation (one lesion study of three
  patients [@varley2005agrammatic] and one algebra case), more weakly for formal
  deduction, and only as single-case or single-study extensions for belief attribution
  (three single cases [@varley2000evidence; @varley2001severe; @apperly2006intact]), event semantics [@ivanova2021language], algebra
  [@klessinger2007algebra] and visual recursion (dual-task only
  [@martins2015representing]); it covers neither reasoning in general nor the retrieval
  of exact arithmetic facts [@dehaene1999sources]; that the relational deficit lies in
  verbal working memory or inner speech is the authors' suggestion [@baldo2015impaired],
  not a tested account [Marr:A/I]. Responses from the generative camp: dissociation studies test performance rather than
  competence, and function should not be inferred from "language network" activity
  [@watumull2024language]; recursive structure preserved in agrammatic calculation fits a
  domain-general generative capacity, the Universal Generative Faculty proposed for
  language, mathematics, morality and music (only the title-level claim was checked)
  [@hauser2017universal], which concedes that the
  capacity is not exclusively linguistic (the reading that Chomsky's claim concerns the
  Merge-based procedure rather than the perisylvian network is an inference in note 02,
  not stated in any one paper). Whether the language network is a natural kind is
  disputed in non-peer-reviewed correspondence [@drijvers2025language], with a reply
  [@fedorenko2025reply].
- **Aphasic past-tense dissociation (C) and the phonological challenge
  (counter-evidence; subsymbolic success).** Regular deficits vanish with matched items
  and match non-morphological deficits [@bird2003deficits; @braber2005relationship;
  @lambonralph2005what]; a single-mechanism network produces dissociations
  [@joanisse1999impairments]; McClelland & Patterson argue the evidence supports one
  integrated mechanism [@mcclelland2002rules]. Response: dissociations survive matching in
  production, reading and judgement [@ullman2005neural] and in perception
  [@tyler2002phonology], and partly in lesion mapping [@meteyard2013lesions]; Pinker &
  Ullman defend the dual route [@pinker2002past]. The inference from double dissociations
  to modules rests on subtraction and transparency assumptions
  [@shallice1988neuropsychology], network damage can produce double dissociations
  without modules [@plaut1995double], and partly overlapping deficits fit modules formed
  by descent with modification [@marcus2006cognitive]. Inside the rule camp, multiple
  stochastic rules with no analogical route [@albright2003rules] and derivation of every
  past tense by the grammar, with irregular stems listed and organised by phonological
  similarity [@embick2005cognitive] (checked against the authors' 2000 draft, not the
  published comment, which was closed; Ullman and Walenski replied [@ullman2005moving],
  text not read), contest whole-form storage of irregulars, the associative half of the
  dual route; the aphasic data bear on whether regular and irregular forms dissociate,
  not on which of these accounts is right.
- **Basal-ganglia mapping (B, challenge from inside the rule camp).** No consistent
  striatal association [@longworth2005basal]. Response: the declarative/procedural model
  counts frontal cortex, including Broca's area, as procedural
  [@ullman2004contributions]; the algorithmic claim survives better than the mapping.
- **KE family (C claim; B counter-evidence).** The grammar-specific reading
  [@gopnik1991familial] is not supported by the broad phenotype
  [@varghakhadem1995praxic; @watkins2002behavioural]. Response: a rule or paradigm deficit
  with compensatory memorisation [@ullman1999inflectional]; Pinker & Jackendoff accept the
  broad phenotype and use it against the recursion-only hypothesis [@pinker2005faculty].
- **FOXP2 selection (C, failed replication of the recent-sweep premise).** Both derived
  changes are shared with Neanderthals [@krause2007derived], and a re-analysis found no
  recent selection, the signal "appears to have been due to sample composition"
  [@atkinson2018evidence]. Response: gene flow or contamination could explain the
  Neanderthal data [@coop2008timing]; a human-derived regulatory change remains a
  candidate for a later sweep [@maricic2013recent]; ancient selection on the human
  lineage is neither established nor excluded; Jackendoff & Pinker argue that selection
  for language is likelier than selection for orofacial praxis [@jackendoff2005nature];
  FOXP2 is assigned to the broad faculty or to externalisation [@fitch2005evolution;
  @berwick2016why]. Only the recent-sweep premise has failed, so the genetic argument no
  longer discriminates between piecemeal adaptation and single-step Merge.
- **G-SLI (C).** SLI is heterogeneous and multifactorial [@bishop2006what], discrepancy
  criteria have been dropped [@bishop2017phase], and SLI is attributed to a non-linguistic
  procedural deficit [@ullman2005specific]. Response: a grammatical subgroup with normal
  auditory and nonverbal performance exists [@vanderlely2005domain;
  @fonteneau2008electrical]; no independent large replication of the subgroup criteria
  was found.
- **Williams syndrome (C, failed replication).** The irregular deficit
  [@clahsen1998syntax] failed to replicate [@thomas2001past]; language is no better than
  nonverbal ability [@brock2007language]; adult profiles reverse infant ones
  [@paterson1999cognitive]. Response: core structural and logical principles are present
  though delayed [@musolino2010uncovering; @perovic2007complex].
- **Encapsulation of parsing (C for autonomy; B counter-evidence for selection).**
  Animacy, referential and visual context affect early attachment
  [@trueswell1994semantic; @altmann1988interaction; @tanenhaus1995integration;
  @spivey2002eye], and Snedeker & Trueswell read the children's data as support for a
  constraint-based lexicalist account [@snedeker2004developing]. Response: data
  consistent with the garden-path theory [@clifton1989ambiguity; @clifton2003use];
  argument structure limits context effects [@britt1994interaction]; visual-world effects
  depend on preview [@ferreira2013language]; the ELAN critique does not claim
  falsification [@steinhauer2012early]. Status: strong encapsulation of selection is
  rejected; autonomy of structure generation is open.
- **Social-contract module (C).** Challenges from pragmatic schemas
  [@cheng1985pragmatic; @cheng1989natural], relevance [@sperber1995relevance;
  @sperber2002use], logical form [@fodor2000why] and a cheater pattern without a cheater
  context [@carlisle2005questioning]. Responses: domain-specific systems override relevance
  factors when the theories diverge [@fiddick2000interpretation]; violation search
  depends on intentional cheating [@cosmides2010adaptive]; a reply to Fodor
  [@beaman2002why]; the R.M. dissociation [@stone2002selective], which is itself a single,
  unreplicated lesion case.

### Strongest in this domain

- **Modality independence of the language system** (A; Marr C/I, the linking inference
  running from a shared substrate to a modality-independent computation)
  [@hickok1996neurobiology; @petitto2000speechlike; @trettenbrein2021functional;
  @matchin2022cortical]: replicated across laboratories in lesion, PET, fMRI and
  meta-analytic data (23 studies, 316 signers); the visuospatial modality of sign itself
  excludes a speech-, auditory- or rapid-temporal account of left dominance, and a
  sign–gesture correlation argues against a general motor account. That the syntactic
  computation in particular is shared rests on fewer studies.
- **Dissociation of the language network from reasoning and formal symbol manipulation**
  (B; Marr A/I) [@varley2005agrammatic; @monti2009boundaries; @fedorenko2011functional;
  @ivanova2020comprehension; @liu2020computer; @kean2026evidence]: imaging from several
  laboratories shows arithmetic and code comprehension sparing the individually localised
  language network, two laboratories report the same for deductive inference, which
  group-level imaging contests, and one lesion study shows structure-dependent calculation
  surviving severe agrammatism in three men. The rating is B because the
  decisive manipulation is not replicated: non-engagement by arithmetic and code is
  replicated across laboratories, but necessity for calculation rests on one lesion study plus one algebra
  case, and for deduction necessity is weaker still, resting on one stimulation study of
  15 adults and indirectly on two aphasic patients given no purely deductive task
  [@coetzee2022dissociating; @kean2026evidence], while group imaging of deduction is
  contested [@prado2011brain] and bears on engagement, not necessity, and the frontal-lesion
  study shows only that language is not sufficient [@reverberi2009cortical]; content-laden deduction, conclusion generation and relational
  reasoning engage language-related regions [@goel2000dissociation; @baldo2010relational].
- **Hierarchical vs sequential predictors on the same neural data** (B; Marr A/I)
  [@nelson2017neurophysiological; @brennan2016abstract; @zacharopoulos2026disentangling;
  @zhao2025decoding]: intracranial, fMRI, MEG/EEG and EEG-decoding data show
  phrase-structure predictors explaining activity that transition-probability and Markov
  predictors do not, but from two groups with a shared co-author, by correlational model
  fit, and with widespread Markov effects.
- **Constituent build-up with jabberwocky and nonword-list controls** (B; Marr I)
  [@pallier2011cortical; @fedorenko2016neural]: two laboratories and two methods (fMRI,
  ECoG) find activity scaling with constituent structure, surviving pseudowords in IFG
  and posterior temporal cortex and absent for nonword lists despite their higher memory
  demand, which excludes a generic working-memory or load account; whether IFG and pSTS
  build structure or anticipate it is contested [@matchin2017role].
- **Hierarchy dissociated from working memory** (B; Marr I) [@makuuchi2009segregating;
  @friederici2006brain]: a factorial design separates hierarchical embedding (left pars
  opercularis) from dependency-distance memory load (left inferior frontal sulcus),
  excluding a pure memory-load account, though all from one group.

### Audit log

- Front matter: status changed from draft to reviewed after an adversarial audit of all
  35 rows; all 164 drafted citation keys, and every key added, are `verified` or
  `corrected` in `bibliography/references.bib`.
- Hierarchical vs sequential predictors: Strength A to B. The four studies come from two
  groups (NeuroSpin; Brennan's laboratory), and Nelson et al. and Brennan et al. share a
  co-author, so the "three labs" claim was wrong; the evidence is correlational model fit
  against n-gram and Markov baselines, not a decisive manipulation, and Brennan et al.
  found widespread Markov effects. Zhao et al. corrected from "EEG listeners" to 30
  participants reading sentences, and its matched-position control added (OpenAlex
  abstract).
- Epun: Strength B to C. A single case (one savant, four controls) without replication
  or statistics, whose text the verifier could not reach; its "impossible for everyone"
  result is open to a task-specific reading, since adults in the fMRI studies acquired
  fixed-position rules to measurable proficiency. Removed from the strongest list.
- Poverty of the stimulus (input counts and string-statistics learners): Strength B to
  C, matching its contested status; the What-it-shows cell no longer begins
  "Counter-evidence" (which, under the reading note, would have rated the challenge) and
  states that Strength rates the poverty-of-the-stimulus claim. Population corrected:
  Reali & Christiansen used bigram, trigram and SRN models (verification record).
- Choosing among parsing algorithms: Strength B to C (inconsistent winners across
  studies is a mixed result); Marr A to A/I, with the linking inference stated.
- Modality independence: kept at A; Marr I to C/I because the row makes a
  computational-level claim by a stated linking inference. "Sign production dissociating
  from gesture" and "excludes a general sensory-motor account" softened to the abstract's
  correlation analysis ("largely independent"; "not reducible solely to"); planum
  temporale activation marked bilateral and present for meaningless sign parts
  (verification record); the syntax-specific part flagged as resting on fewer studies.
- Language–reasoning dissociation: kept at A (independent laboratories; lesion evidence
  as a causal manipulation) but narrowed to a necessity claim, status changed to
  established with caveats; code comprehension [@ivanova2020comprehension;
  @liu2020computer] folded in from note 10; the inference to a non-linguistic medium
  marked as needing further premises; counter-evidence on content-laden deduction,
  conclusion generation and relational reasoning added to the contested rows.
- Hierarchical generalisation in sequence networks: added the subsymbolic qualification
  that pretraining data and depth induce a hierarchical bias in Transformers without
  explicit trees [@mueller2023plant] (honesty clause); "only where hierarchy was built
  in" restricted to McCoy et al.'s comparison.
- Impossible-language fMRI: added from the Tettamanti et al. abstract that proficiency was
  assessed for both rule types and only grammatical-rule proficiency predicted Broca's
  activation; the boundary is placed in neural recruitment, not learnability.
- Frequency tagging: "not explained by lexical association" qualified as argued by the
  reversal and word2vec controls but contested (Frank & Yang); DORA's reproduction of
  tracking signatures [@martin2017mechanism] added to the contested rows.
- Emergent sign languages: added that successive cohorts extended the procedure (Senghas
  et al. abstract) and that the ABSL result concerns word order, not hierarchy.
- Constituent size and sentence build-up: kept at B; status changed from contested
  (interpretation) to replicated with caveats, because two laboratories converge with
  different methods and the remaining dispute (building vs anticipation) is between
  structure-sensitive readings, not over the data.
- Hierarchy vs working memory and semantics: noted the conflict between the BA44
  semantic dissociation and the individual-subject selectivity null.
- Lesion and atrophy mapping: attributed the dorsal-tract claim to Wilson et al. and the
  weakening of the agrammatism link to Matchin et al.
- Williams syndrome as the mirror image: What-it-shows reworded so it no longer begins
  "Counter-evidence"; Strength C rates the original claim (failed replication).
- Social-contract neural dissociation: kept at B; added that activation differences
  between rule contents do not by themselves show separate procedures, so the single
  lesion case carries the procedural claim.
- Contested rows: added Wilcox et al. and Lan et al. on language models and the poverty
  of the stimulus [@wilcox2024using; @lan2024large]; Frank et al. and Christiansen &
  Chater as the sequential challenge [@frank2012hierarchical; @christiansen2015language];
  Grodzinsky & Santi's movement account of Broca's region [@grodzinsky2008battle]; an
  Epun bullet; and the rule-camp challenges to the associative half of the dual route
  [@albright2003rules; @embick2005cognitive].
- Spot-checked against PubMed or OpenAlex abstracts: Tettamanti et al. 2002, Musso et al.
  2003, Zacharopoulos et al. 2026, Zhao et al. 2025, Hickok et al. 1996, Trettenbrein et
  al. 2021, Varley et al. 2005, Makuuchi et al. 2009, Senghas et al. 2004, Culbertson &
  Adger 2014, Stone et al. 2002, Kean et al. 2026, Fedorenko et al. 2011 and Atkinson et
  al. 2018. Apart from the corrections above, the cells matched.
- No rows were removed: all 35 fall within the domain. No row from notes 02, 18 or 10
  was missing; the human-side items of note 10 that were absent (code comprehension) were
  folded into the language–reasoning row rather than duplicated from E09.
- 2026-12-07 honesty and verification pass, R24, R41 and R25 (consistency; check): the
  reasoning-dissociation row (E05-21), its contested entry, its "Strongest" entry and the
  introduction now give the common statement: imaging of deduction is contested
  (monti2009boundaries against prado2011brain); lesion (reverberi2009cortical, cited for
  lesion data instead of the monti2012logic review), stimulation (coetzee2022dissociating)
  and aphasia (kean2026evidence) data support only the claim that the inferential core of
  deduction does not require the language network, an inference across two literatures;
  the necessity claim holds for reorientation, formal deduction and arithmetic, not for
  reasoning in general (baldo2010relational, baldo2005problem), with the verbal-working-
  memory account marked as the authors' suggestion (baldo2015impaired) and the
  multiple-demand reply (woolgar2018fluid). Strength A kept for the narrowed claim; Status
  scoped.
- 2026-12-07 pass, R17 (consistency): FOXP2 row (E05-27) and contested entry now say only
  the recent-sweep premise failed (krause2007derived, questioned by coop2008timing;
  atkinson2018evidence), that the regulatory candidate (maricic2013recent) remains, that
  ancient selection is neither established nor excluded, and that the genetic argument no
  longer discriminates between piecemeal adaptation and single-step Merge; "collapse"
  removed; Status scoped to the recent-sweep premise.
- 2026-12-07 pass, R18 (sources added): frequency-tagging rows (E05-10, E05-11) and their
  contested entry add the two 2026 preprints, marked as preprints and never sole support:
  martorell2026lowfrequency against a purely lexical account, slaats2026linguistic (joint
  coding of constituency and lexical probability) against a purely structural one, with
  the notes' level-separation reply marked as an inference (ratings kept).
- 2026-12-07 pass, R67 and R29 (check corrected; consistency): the impossible-language fMRI
  row (E05-07) now cites the canonical key musso2003broca, lists Musso et al.'s unreal
  rules as the paper gives them (three of six count word positions), gives 8 analysed per
  study and the high accuracy on unreal rules, and states that the contrast is neural, not
  one of learnability; the Epun contested entry aligned.
- 2026-12-07 pass, R22 (check corrected): the Epun row (E05-06) qualifies "proved
  impossible for everyone" to the word-counting rule (Christopher and one control handled
  the impossible agreement rule), adds Christopher's progress with exposure and the
  authors' "partially confirmed" and too-few-controls statements, and records that the
  quotations were checked against a retyped non-publisher transcription (Strength C kept).
- 2026-12-07 pass, R30 (check confirmed): the anaphoric-one row (E05-04) gives the study's
  own "yellow bottle" item, 22 infants analysed and the corpus figures (about 95%
  uninformative, 0.2% unambiguous).
- 2026-12-07 pass, R21 (consistency): the input-counts and sequence-network contested
  entries give the common child-scale statement, including Wilcox et al.'s adult-directed
  training input (smallest model about 90 million tokens, about eight years of child input
  on the authors' estimate) and the child-directed-speech exception (mueller2023plant).
- 2026-12-07 pass, R62 (check, unverifiable at source): the past-tense contested entry
  now says Embick and Marantz contest whole-form storage of irregulars (irregular stems
  listed and organised by phonological similarity), checked against their 2000 draft, and
  adds that Ullman and Walenski replied (ullman2005moving, text not read).
- 2026-12-07 pass, R23 (check): the hauser2017universal citation is limited to the
  title-level claim (a Universal Generative Faculty for language, mathematics, morality
  and music).
- 2026-12-07 checker: E05-21 no longer extends the necessity claim to code. Following
  the triage statement (reorientation, formal deduction and arithmetic), necessity is
  stated for the inferential core of deduction and for calculation; for code the evidence
  is non-engagement in imaging only (E09.2). Status scoped to match.
- 2026-12-07 round 2, S09 (check corrected): E05-21 replaces "people with severe aphasia
  ... logic intact in severe aphasia" and "language network not engaged during logical
  reasoning" with the full-text result of kean2026evidence (fMRI in 29 adults: no
  language-network response to deductive or matrix-reasoning difficulty, a weak but
  reliable response to rule induction; two men with severe agrammatic aphasia like 40
  controls on rule induction and above age norms on matrix reasoning, no purely deductive
  task given); the contested entry adds the two-cases-versus-group disagreement on matrix
  reasoning with Kean et al.'s reply.
- 2026-12-07 round 2, S16 (consistency resolved): E05-21, its contested entry and the
  strongest-list entry cite reverberi2009cortical (with monti2012logic) for the
  non-sufficiency of language for deduction, not as lesion support for necessity; the
  necessity claim for deduction now rests on coetzee2022dissociating and the two-patient
  kean2026evidence data, with the linking inference stated; introduction aligned.
- 2026-12-07 round 2, S17 and S29 (consistency resolved; matrix): E05-21's scope sentence
  and the contested entry give the common statement (necessity replicated for
  reorientation, citing bek2010language with the small-series caveat and the E06
  dual-task rows, and for structure-dependent calculation; weaker for deduction;
  single-case or single-study extensions for belief attribution, event semantics, algebra
  and visual recursion; neither reasoning in general nor exact-fact retrieval); code stays
  non-engagement only. Status narrowed accordingly (Strength A kept for the non-engagement
  and calculation claims).
- 2026-12-07 round 2, S14 (consistency resolved): the sequence-network row (E05-03) and its
  contested entry replace "an order of magnitude less data" with Mueller and Linzen's
  checked figures (5 million words of CHILDES, a child-sized amount; a majority preference,
  0.73, on question formation; web text needing 100 million words to reach "well over
  50%"; passivisation near ceiling for every corpus; English, two tasks, T5 only), add the
  linking inference and the child comparison (crain1987structure) as the symbolic camp's
  response (Strength B kept).
- 2026-12-07 round 2, checker: E05-21's "What it shows" now separates the lesion-tested
  necessity claim (recursive, structure-dependent calculation) from non-engagement only
  (deduction, where necessity is weaker, and an artificial formal language, where it is
  untested), and the reorientation support is described as a small aphasia series plus
  dual-task studies, matching the round 2 note and Scope (Strength A kept on the narrowed
  claim).
- 2026-12-07 round 3, T02 (consistency; Strength settled): E05-21 Strength A → B and Status "established (...)" → "replicated with caveats (...)". "Replicated" is now used only for an independent replication of the same finding: non-engagement of the language network by arithmetic, mathematics, logic evaluation and code is replicated across laboratories, but the decisive manipulation is not; necessity for structure-dependent calculation rests on one lesion study of three patients plus one algebra case from the same laboratory, and for the inferential core of deduction on one stimulation study of 15 adults with indirect two-patient support, while imaging of deduction is contested. The scale's A ("replicated across labs ... with a decisive manipulation") is therefore not met (note 15, Round 3, T02).
- 2026-12-07 round 3, T02: E05-21's scope sentence and the contested entry's common statement "holds on replicated evidence" replaced by "convergent but thin evidence, not independently replicated", with each line's sample (reorientation: one small aphasia series, dual-task results mixed; calculation: one lesion study of three patients and one algebra case); the domain introduction and the "Strongest" entry (now B) say the same; "the A rating" in the contested entry now "the B rating".
- 2026-12-07 round 3, T01 (consistency): E05-21's population, result and "What it shows" cells and the contested entry give the stimulation sample (15 healthy adults), the authors' "preliminary causal evidence" and the one region inhibited; imaging, including the individual-localiser null, is said to bear on engagement, not necessity; the contested entry's "'replicated' applies only to that core" replaced by "neither line has been independently replicated" (note 15, Round 3, T01).
- 2026-12-07 round 3, T04 (check): the contested entry's common statement gives belief attribution as three single cases (varley2001severe added), not two (note 15, Round 3, T04).
- 2026-12-07 round 3, adversarial check (T01/T02): E05-21 Status said non-engagement by "logic evaluation" is "replicated across laboratories" while row E06-18 and note 15 (Round 3, T01) treat deductive non-engagement as contested; Status now separates non-engagement by arithmetic, mathematics and code (replicated across laboratories) from non-engagement by logic evaluation (reported by two laboratories, contested by group-level imaging), and the redundant "imaging of deduction contested" clause is folded into it. Strength B unchanged.
- 2026-12-07 round 3, adversarial check (T01/T02): E05-21's "What it shows" now marks deductive non-engagement as contested; the domain introduction no longer lists "recursive calculation" and deductive inference with code under one replicated non-engagement (the imaging concerns arithmetic in general, and for deduction it is contested); the Strongest entry no longer says several laboratories' imaging shows deductive inference sparing the individually localised network (one individual-localiser study does), and its "because group imaging is contested" now says that group imaging is contested and bears on engagement, not necessity. Matrix-sync: copy the E05-21 Status and "What it shows" cells.
- 2026-12-07 round 3, sync stage: the Strongest entry for E05-21 now says that non-engagement "by arithmetic and code" is replicated across laboratories, since the entry itself reports deductive non-engagement as contested (wording only; B unchanged). The assembled `bibliography/evidence_matrix.md` now carries the E05 introduction, the E05-21 row (Strength B; Status, Population, Result and "What it shows"), the Strongest list and a rewritten shortened E05-21 contested entry; its summary counts (E05: A 1, B 21; totals A 22, B 257), overlapping-A paragraph, implementational-level entry and criteria coverage were updated to match.
- 2026-12-08 round 3, coordinator alignment (T07 follow-through, LLM-assisted): E05-03 Marr cell changed from A to C/A, matching E08-14 and E12-08 for the same literature; the row's "What it shows" cell already states the linking inference (C to A). Strength and Status unchanged.
- 2026-12-08, editorial sync (E11, LLM-assisted): E05-07's Manipulation cell now says "an indefinite article agreeing with the last noun of the phrase" and "the second word counting from the right", and names the three count-based unreal rules (the two negation rules and the Japanese past tense), as in the musso2003broca record (pp. 775-776) and Chapter 02. Strength and Status unchanged; copied to the assembled matrix.
