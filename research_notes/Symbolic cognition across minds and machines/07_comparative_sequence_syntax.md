---
id: "07"
slug: comparative_sequence_syntax
title: "Comparative evidence on sequence, recursion and syntax: animals versus humans"
cluster: B
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, PubMed, Crossref, OpenAlex, PMC full text]
queries:
  - "Crossref bibliographic queries for all 19 seed landmarks (title plus first authors)"
  - "OpenAlex abstracts by DOI for every landmark; PubMed abstracts where OpenAlex had none"
  - "OpenAlex forward citation chasing (cites:) of Ferrigno 2020, Liao 2022, Rey 2012, Berthet 2025, Suzuki & Matsumoto 2022, Lameira 2024, Rey & Fagot 2023, Schlenker 2023, Watson 2020, filtered for comment/reply/response/recursion/compositional/syntax"
  - "Berthet Surbeck Townsend 2025 bonobo compositionality critique comment"
  - "Leroux 2023 call combinations compositional processing wild chimpanzees"
  - "Hauser misconduct ORI findings Fitch Hauser 2004"
  - "Fitch 2014 dendrophilia Physics of Life Reviews"
  - "Berwick Okanoya Beckers Bolhuis 2011 k-reversible finite-state Bengalese finch (full text, MIT repository)"
  - "Why Only Us Berwick Chomsky review birdsong externalization rewiring"
  - "PMC full-text checks: Gentner 2006, Ferrigno 2020, Liao 2022, Jiang 2018, Suzuki & Matsumoto 2022, Bolhuis 2018"
  - "Pass p90 (2026-12-07): PMC full text of Friederici et al. 2006; Crossref and OpenAlex chapter records of Why Only Us and the book text (chapters 2-4); OpenAlex works citing Becker et al. 2025; Crossref, OpenAlex and open-access full text of Becker 2026 (Biolinguistics)"
  - "Pass p91 (2026-12-07): PMC6606444 main text and STAR Methods of Jiang et al. 2018 re-read for trained lengths, length-4 transfer and training-trial counts (supplementary PDF not retrievable)"
related_topics: ["01", "02", "04", "05", "06", "08", "10", "13"]
---

# Comparative evidence on sequence, recursion and syntax: animals versus humans

## Scope

This note covers what non-human animals can and cannot do with sequences, artificial
grammars, recursive (centre-embedded) sequence generation, geometric and sequence
regularities, and combinations of meaningful calls, and what this evidence implies for the
biolinguistic claim that the recursive, hierarchy-building operation Merge is uniquely
human. Its organising distinctions are: linear concatenation and finite-state (regular)
patterning versus supra-regular, hierarchical and recursive structure; discrimination
(recognition) versus generation (production) paradigms; "phonological" syntax (ordered
meaningless units) versus "lexical" syntax (ordered meaning-bearing units); and trivial
(conjunctive, separate-utterance) versus non-trivial compositionality.

Left to other subtopics: the theory of Merge, structure dependence and the human
neurobiology of hierarchical syntax (02); rule learning over algebraic patterns (ABA/ABB)
in animals and the retracted tamarin rule-learning study (04); infant rule learning and
infant compositional abilities (05); the human-singularity thesis and "languages of
thought" for mental programs in general (06; here only their comparative sequence and
geometry evidence); neural implementation of stacks, pointers and sequence working memory
(08); impossible languages (10); the internal debate over recursion and the faculty of
language (13; here only the comparative evidence that bears on it).

Framing note (charter section 4). Several primary sources analyse behaviour with Bayesian
mixture models (Ferrigno et al. 2020; Dedhe et al. 2023, 2027) or predictive-coding
vocabulary (Fitch 2014). Only their representational and behavioural evidence is reported
here; the inference framing is out of scope. Associative and statistical accounts appear
only as the targets of symbolic-camp replies.

## Key findings

### KQ0. Conceptual tools: what would count as evidence for hierarchy, recursion and compositional syntax?

**Takeaway.** The comparative literature has repeatedly mistaken weaker properties for
stronger ones. Discriminating A^nB^n from (AB)^n does not require hierarchy (counting
suffices). Embedding in outputs is not the same thing as recursion in the generative
procedure. Ordered call combination is not hierarchical syntax. Conjunctive "trivial"
compositionality is not the function-argument composition that Merge feeds. Each claim
of animal syntax has to be read against these distinctions.

1. Formal language theory gives a graded hierarchy of rule systems: finite-state
   (regular) grammars, context-free grammars (recognisable by a push-down stack automaton)
   and context-sensitive grammars. Fitch and Friederici argue that AGL research has been
   hampered by conflating four distinct issues: hierarchy, dependency, complexity and
   recursion. [Marr:C] [Evidence:review] [@fitch2012artificial]
2. Below the regular level lies a subregular hierarchy (strictly local, locally testable,
   piecewise testable and related classes). Jäger and Rogers show that several classic AGL
   patterns (those of Reber, Saffran et al. and Marcus et al.) fall in these weak classes,
   and that A^nB^n can be recognised with a single counter, so success on such patterns
   says little about supra-regular capacity. [corrected by verifier]
   [Marr:C] [Evidence:formal] [@jager2012formal]
3. A^nB^n can be recognised by counting the As and Bs without assigning any constituent
   structure. Evidence for centre-embedding requires showing that the learner pairs the
   correct A with the correct B from the outside in (A1A2B2B1). This had not been shown in
   any non-human species by 2007. [Marr:C/A] [Evidence:theoretical] [@corballis2007recursion]
4. First-generation A^nB^n grammars lacked the explicit pairing (indexing) that real
   centre-embedding involves. Ojima and Okanoya argue that even second-generation, indexed
   A^nB^n grammars cannot test the learning of syntactic hierarchy. [Marr:C/A]
   [Evidence:review] [@ojima2014nonhierarchical]
5. "Recursion" is used in at least four senses, some of which relate to different Marr
   levels: the competence capacity (computational), real-time processing operations
   (algorithmic) and neural implementation. Lobina argues that AGL work blurs these levels
   and cannot inform the computational-level role of recursion in grammar. [corrected by
   verifier] [Marr:C/A/I]
   [Evidence:theoretical] [@lobina2011recursion; @fitch2010three]
6. Watumull, Hauser, Roberts and Hornstein argue that the recursion hypothesis of Hauser,
   Chomsky and Fitch (2002) concerned recursion in the Gödel and Turing sense: a
   recursive function that generates and maps syntactic objects. It was widely and
   wrongly read as a claim about syntactic embedding. On their view the recursiveness of
   a function is defined independently of whether its outputs show embedding. Embedding is
   a sufficient but not necessary diagnostic. [Marr:C] [Evidence:theoretical]
   [@watumull2014recursion; @hauser2002faculty]
7. Birdsong can be hierarchically organised and still be "phonological syntax" in
   Marler's sense: meaningless units arranged by rule, with no words and no compositional
   meaning. Human "lexical syntax" combines meaning-bearing units into phrases of
   arbitrary depth. [Marr:C] [Evidence:review] [@berwick2011songs]
8. Compositionality comes in grades. In trivial compositionality the meaning of a
   combination is the conjunction (or "sum") of its parts, or the parts are simply separate
   utterances interpreted one after the other. In non-trivial compositionality one element
   modifies the meaning of the other. Recent work proposes testing animal "syntax" against
   two deflationary hypotheses: "only one expression" (an unanalysed simplex call) and
   "separate utterances". [Marr:C] [Evidence:theoretical]
   [@schlenker2016formala; @schlenker2023abcd; @berthet2025extensive]
9. Within biolinguistics, Merge is the dyadic operation Merge(X, Y) = {X, Y}. It leaves X
   and Y unchanged and reapplies to its own outputs, which yields unbounded hierarchical
   structure. Linear order is an ancillary property imposed at externalisation. On this
   view, ordering rules over two calls are neither necessary nor sufficient evidence of
   Merge. [Marr:C] [Evidence:theoretical] [@bolhuis2018meaningful; @everaert2015structures]
   (cross-ref 02)

**Inferences.** Three tests separate the stronger properties from the weaker. A test of
hierarchy needs pairing or dependency evidence, not counts. A test of recursion needs
generalisation to depths beyond training, so that a finite memory of seen patterns cannot
succeed. A test of non-trivial compositionality needs a meaning for the whole that is not
the conjunction of separately interpreted parts. These criteria organise the rest of the
note.

**Gaps.** No consensus operational definition of "core-Merge" in animals exists. The
Suzuki and Matsumoto versus Beckers et al. exchange (KQ5) turns largely on this point.

### KQ1. Artificial grammar learning: tamarins, starlings, finches, and what animals actually learn

**Takeaway.** The first comparative AGL study suggested a finite-state ceiling in
tamarins. Later claims of context-free learning in songbirds were undercut by
acoustic-similarity, phonetic and counting explanations. Reviews from both
critical and sympathetic groups conclude that no non-human species has shown
unambiguous learning of supra-regular structure in discrimination paradigms. Some species
do abstract simple algebraic relations (XYX vs XXY) or non-adjacent dependencies. The
human side of the comparison is also weaker than first assumed: adults often solve A^nB^n
tasks without building hierarchy.

10. Fitch and Hauser used a familiarisation-discrimination paradigm with cotton-top
    tamarins. Tamarins mastered a finite-state grammar (AB)^n but not a phrase-structure
    grammar A^nB^n built from the same syllables and sequence lengths. Humans learned
    both. [Marr:A] [Evidence:comparative] [@fitch2004computational]
11. In Fitch and Hauser's stimuli, A syllables were spoken by a female voice and B syllables
    by a male voice. Hochmann, Azadpour and Mehler replicated the human result but found
    that participants familiarised with A^nB^n failed to reject A3B2 and A2B3 strings. Their
    learning is better explained by distributional regularities of the voice categories
    than by an A^nB^n grammar. [Marr:A] [Evidence:behavioural] [@hochmann2008humans]
12. Perruchet and Rey also replicated the human result and showed that humans learned
    without using the centre-embedded structure. When the procedure was changed so that
    processing the structure was mandatory, subjects no longer showed learning.
    [Marr:A] [Evidence:behavioural] [@perruchet2005mastery]
13. De Vries, Monaghan, Knecht and Zwitserlood found no evidence that adults learned
    hierarchical embeddings in test conditions identical to earlier AGL studies.
    Participants used surface cues such as counting and repetition detection. The authors
    conclude that the learnability of hierarchical embeddings in AGL "remains to be
    demonstrated". [Marr:A] [Evidence:behavioural] [@devries2008syntactic]
14. Gentner, Fenn, Margoliash and Nusbaum trained 11 European starlings with go/no-go
    operant conditioning. Nine learned to classify A^nB^n "warble-rattle" motif sequences
    against (AB)^n sequences, and they generalised to new patterns. Acquisition was slow:
    a mean of about 303 blocks of 100 trials, range 94–562 blocks. The authors concluded
    that classifying recursive, centre-embedded grammars is not uniquely human.
    [Marr:A] [Evidence:comparative] [@gentner2006recursive]
15. Corballis showed that the starlings' performance can be explained by counting, without
    any appreciation of centre-embedding. Berwick et al. likewise note that the protocol
    tested whether the numbers of As and Bs matched, not whether they were correctly
    paired. [Marr:A] [Evidence:theoretical] [@corballis2007recursion; @berwick2011songs]
16. Van Heijningen, de Visser, Zuidema and ten Cate trained zebra finches on the same kinds
    of structures. Seven of eight birds failed when the test songs used elements from
    unfamiliar categories, which shows phonetic rather than structural generalisation.
    Probe tests showed that the remaining bird's behaviour could also be explained by rules
    simpler than recursive ones. [Marr:A] [Evidence:comparative] [@vanheijningen2009simple]
17. Abe and Watanabe reported that Bengalese finches spontaneously discriminate
    artificial syllable strings by grammatical rules, including centre-embedded ones, and
    that this depends on a specific brain region and on postnatal song exposure. They
    concluded that songbirds "spontaneously acquire the ability to process hierarchical
    structures". [Marr:A/I] [Evidence:comparative] [@abe2011songbirds]
18. Beckers, Bolhuis, Okanoya and Berwick argued that the Abe and Watanabe design cannot
    support the context-free claim. The results are explained by acoustic similarity
    matching between test and familiarisation strings, with no grammar of any kind.
    [Marr:A] [Evidence:theoretical] [@beckers2012birdsong]
19. A later quantitative audit of stimulus sets from animal AGL studies that claim rule
    learning found biases in every set: grammatical test strings resembled training
    strings acoustically more than ungrammatical test strings did. The audit concluded that
    "acoustic confounds are a blind spot" of animal AGL. [Marr:A] [Evidence:review]
    [@beckers2017animals]
20. Ten Cate and Okanoya's review of natural vocalisations and AGL found that animal
    vocal sequences are no more complex than probabilistic finite-state grammars, and that
    AGL experiments show phonetic generalisation, co-occurrence learning and simple rules
    such as reduplication, but "do not provide strong evidence" for abstract rules or rules
    beyond finite-state. [Marr:A] [Evidence:review] [@tencate2012revisiting]
21. In a visual AGL task with simultaneous presentation, designed to reduce working-memory
    load, kea and pigeons generalised initially. Tests with strings that violated the
    element-count rule showed that neither bird species acquired the intended
    supra-regular rule, "even with simultaneous item presentation and despite intensive
    training"; humans did. [Marr:A] [Evidence:comparative] [@stobbe2012visual]
22. Species do differ in abstraction at the algebraic level. Zebra finches categorised XYX
    and XXY test strings by the ordinal positions of familiar elements. Budgerigars
    categorised strings made of novel element types by their structure, which is evidence
    of abstracting the relation among items. [Marr:A] [Evidence:comparative]
    [@spierings2016budgerigars] (cross-ref 04 for algebraic rule learning in other species)
23. Common marmosets, chimpanzees and humans all generalised artificial grammars with
    non-adjacent dependencies to novel stimuli and detected violations. Marmosets and
    chimpanzees did not differ, which the authors read as an ancestral capacity at least
    about 40 million years old. [Marr:A] [Evidence:comparative] [@watson2020nonadjacent]
24. Rawski, Idsardi and Heinz replied that the results are also consistent with learning
    the kind of non-adjacent dependencies found in human phonology, which form a subset of
    those found in syntax, and cautioned against concluding that the animals learned
    syntactic dependencies. [corrected by verifier] Watson et al. answered that this objection
    assumes language processing is necessarily hierarchical, and that their aim was the
    more basic capacity to recognise predictive relations. [Marr:C/A]
    [Evidence:theoretical] [@rawski2021comment; @watson2021reply]
25. Ten Cate argues for caution in the opposite direction. Neither the analysis of natural
    vocalisations nor AGL has yet given unambiguous evidence of advanced abilities. Given
    the limited stimuli, tasks and species tested, the evidence is also "insufficient to
    arrive at firm conclusions concerning the limitations of animal grammatical
    abilities". [Marr:A] [Evidence:review] [@tencate2017assessing]
26. On the human side, separate groups of adults learned either a finite-state grammar of
    local transitions or a phrase-structure grammar with hierarchical dependencies (fMRI).
    Violations of either grammar activated the left frontal operculum, and only violations
    of the phrase-structure grammar also activated Broca's area (BA 44). The dissociation is
    therefore one-way, not double: the frontal operculum responded to both grammars, and
    only Broca's area separated them. Descriptive tractography (four participants, no
    statistics) showed different structural connectivity for the two regions.
    [corrected by verifier] [Marr:I] [Evidence:neuroimaging] [@friederici2006brain]
    (cross-ref 02; see Addendum, R45)
27. A later fMRI study argued that A^nB^n is a "nested associating grammar" that does not
    capture syntactic hierarchy. It compared A^nB^n with a novel grammar that builds
    hierarchy from category relations. The hierarchical grammar engaged BA 44 and the
    posterior superior temporal gyrus more strongly. [Marr:I] [Evidence:neuroimaging]
    [@chen2021hierarchical]

**Inferences.** The discrimination-based AGL programme has not shown supra-regular
competence in any non-human species. It has also not shown that the human success that
served as its baseline reflects hierarchy rather than counting or distributional cues
(findings 11–13). The tamarin–human contrast of 2004 is therefore best read as a contrast
in which surface cues each species uses, not a clean competence boundary at the
regular/context-free line. The symbolic camp's response has been to tighten the diagnostics
(pairing, generalisation to novel categories and depths, acoustic controls) rather than
to abandon the hypothesis. The positive findings that survive (findings 22–23) concern
algebraic identity relations and non-adjacent dependencies. These are real abstractions
over variables, but they lie at or below the regular level.

**Gaps.** No independent replication of the tamarin result exists. No primate study with
fully indexed (paired) A^nB^n and acoustic controls was found. Fitch and Hauser (2004) is
not retracted (its Crossref record carries no retraction or update notice), but readers
should know that a different tamarin rule-learning paper from the same laboratory was
retracted for data fabrication [@hauser2002rule] (cross-ref 04). I found no source that
specifically clears or implicates the 2004 data.

### KQ2. Birdsong as a model of syntax

**Takeaway.** The biolinguistic position is that birdsong is a model of externalisation
(vocal learning and sequencing), not of syntax. Formally, song lies above bigram complexity
but at most within restricted (k-reversible) regular languages. It lacks words, semantics
and nested dependencies. Fitch's "dendrophilia" hypothesis recasts the human–animal
difference as a propensity to infer trees from sequences. That would require supra-regular
generative capacity and a neural equivalent of a push-down stack.

28. Birdsong and human language are both hierarchically organised under syntactic
    constraints. But birdsong structure is best characterised as "phonological syntax":
    it lacks semantics and words, and song elements are not combined to yield novel
    meanings. [Marr:C] [Evidence:review] [@berwick2011songs]
29. Berwick et al. describe Bengalese finch song with a probabilistic finite-state
    transition diagram that contains loops, so it is not strictly locally testable. It is
    still k-reversible and therefore easily learnable from examples. They conclude that
    birdsong syntax lies "well beyond the power of bigram descriptions, but is at most only
    as powerful as k-reversible regular languages, lacking the nested dependencies that are
    characteristic of human syntax". [Marr:C] [Evidence:formal] [@berwick2011songs]
30. The same authors argue that auditory-vocal learning is shared with distantly related
    songbirds but not with apes, so comparative work on birdsong mainly illuminates the
    input-output channel for externalising language. [Marr:C/I] [Evidence:review]
    [@berwick2012bird]
31. The "integration hypothesis" proposes that human syntax combined two independently
    evolved systems: an expressive "E" system, as in birdsong, and a lexical "L" system of
    predicates and arguments, suggestively found in primate call combinations and honeybee
    dances. [Marr:C] [Evidence:theoretical] [@miyagawa2013emergence]
32. Fitch argues that experiments to date show an important difference between humans and
    most other species, "best characterized cognitively as a propensity by our species to
    infer tree structures from sequential data". Computationally this requires generative
    capacity above the finite-state level. Implementationally it requires "some neural
    equivalent of a push-down stack". He names this propensity "dendrophilia". [Marr:C/A/I]
    [Evidence:theoretical] [@fitch2014computational]
33. A comparative review proposes a "ventrodorsal gradient" model of frontal cortex: how
    strongly the frontal cortex is engaged along this axis depends on sequencing
    complexity, and this maps onto the sequencing capacities of different primate species.
    [Marr:I] [Evidence:review] [@wilson2017conserved]
34. Bolhuis et al. accept that there are "remarkable behavioral and neural parallels" in
    auditory-vocal imitation learning between songbirds and human infants that are absent
    in great apes. They hold that there is "no convincing evidence of syntax-determined
    meaning in nonhuman animals". [Marr:C] [Evidence:review] [@bolhuis2018meaningful]
35. Terminological proposals continue. One recent avian review proposes "sequential
    syntax" (rules for sound patterns regardless of meaning) and "dialectical syntax" for
    the kinds of syntax found in birdsong. This tacitly concedes that birdsong syntax is
    not semantic syntax. [Marr:C] [Evidence:review] [@wolverton2024syntax]

**Inferences.** Two different research programmes on birdsong are easily conflated. Birdsong
is a strong model of vocal learning and sequencing (Marr:I and algorithmic sequencing of
externalised forms). It is a poor model of Merge, because its sound units carry no
compositional meaning and its formal complexity sits inside the regular languages. The
dendrophilia hypothesis is the comparative camp's closest approach to the symbolic
position. It locates the human difference in a supra-regular, tree-building propensity.
It differs from Berwick and Chomsky in treating the difference as a matter of degree and
propensity rather than the presence or absence of an operation (see Internal debates).

**Gaps.** I found no formal analysis showing that any natural birdsong requires a
supra-regular grammar. Analyses of very long-range structure in songs of canaries or
nightingales were not reviewed in depth here.

### KQ3. Recursive and supra-regular sequence generation in monkeys, baboons, crows and humans

**Takeaway.** Production paradigms changed the debate. With extensive training, macaques
produce mirror-symmetric (supra-regular) spatial sequences and generalise them to novel and
longer sequences. Baboons are sensitive to violations of a context-free mirror grammar but
not of a context-sensitive repeat grammar. Macaques and crows extend centre-embedded
bracket structures to novel bracket pairs. Humans of all ages and cultures differ in speed,
spontaneity and strategy: they chunk and compress, and induce nesting from ambiguous data
without extra exposure. Whether the animal successes reflect recursive procedures or
non-recursive sequence memory is contested.

36. Dehaene and colleagues propose a taxonomy of five cerebral mechanisms for sequence
    coding: transitions and timing knowledge, chunking, ordinal knowledge, algebraic
    patterns, and nested tree structures. Tree structures "require a specific recursive
    neural code, as yet unidentified by electrophysiology, possibly unique to humans".
    [Marr:A/I] [Evidence:review] [@dehaene2015neural]
37. In fMRI with untrained macaques and humans, both species represented the number of
    tones in intraparietal and dorsal premotor areas, and the tone-repetition pattern in
    ventral prefrontal cortex and basal ganglia. Only humans showed joint sensitivity to
    both parameters, in bilateral inferior frontal and superior temporal regions that in
    the left hemisphere coincided with language areas. The authors propose a recently
    evolved human circuit that represents linguistic and non-linguistic sequences "in a
    unified manner". [Marr:I] [Evidence:neuroimaging] [@wang2015representation]
38. Jiang et al. trained two macaques to reproduce spatial sequences on a hexagon in the
    same order ("repeat") or in reverse ("mirror"), using sequences of lengths 2 and 3
    only. Mirror sequences require a supra-regular grammar or push-down stack. The monkeys
    generalised the mirror grammar to novel sequences, to untrained longer sequences
    (length 4 in both; length 5 in the one monkey tested) and to new spatial layouts. They
    also learned to produce the full six-item sequence ABC|CBA from a three-item sample,
    and one monkey learned to generate sequences that combine two abstract rules ("next"
    and "mirror") and generalised them to untrained shapes. Only after these tests were
    the monkeys trained on length 4 (about 10,000 trials each, per the Methods); the
    authors report "thousands (10,000 to 25,000) of training trials before their
    performance ranged around 60% correct on length-4 sequences" (see the addendum,
    Round 2, S13). Most 5–6-year-old children learned the grammars after five
    demonstrations, using a chunking strategy. [corrected by verifier] [Marr:A]
    [Evidence:comparative] [@jiang2018production]
39. Jiang et al. conclude that "supra-regular grammars are accessible to nonhuman primates
    through extensive training", and that human uniqueness "may lie in the speed and
    learning strategy with which they are acquired". An accompanying dispatch presented the
    result as monkeys breaking "the syntax barrier". [Marr:A] [Evidence:comparative]
    [@jiang2018production; @fitch2018biolinguistics]
40. In a touchscreen target-tracking prediction task, 14 Guinea baboons slowed down at
    violations of a context-free mirror grammar (AB|BA, ABC|CBA) but not at violations of a
    context-sensitive repeat grammar (AB|AB). Humans given the same task learned both.
    [Marr:A] [Evidence:comparative] [@malassis2020baboons]
41. Ferrigno, Cheyette, Piantadosi and Cantlon trained subjects on bracket-like stimulus
    pairs and tested whether they generalised to centre-embedded orders for novel pairs.
    US adults, Tsimane' adults (no formal mathematics or reading) and US children aged 3–5
    induced recursive structures spontaneously from ambiguous training data. Three rhesus
    macaques did so only with additional exposure. Two of the three then produced
    significantly more centre-embedded than crossed responses on novel stimuli. The authors
    conclude that recursive hierarchical strategies are robust in human thought, but "the
    capacity itself is not unique to humans". [Marr:A] [Evidence:comparative]
    [@ferrigno2020recursive]
42. Liao, Brecht, Johnston and Nieder ran the same bracket protocol with two carrion crows.
    The crows transferred centre-embedded structure to never-seen bracket pairings and
    performed "on par with" 3- to 4-year-old children, better than macaques on first
    exposure. After training on longer, three-pair lists, centre-embedded sequences were
    the most frequent classified response on novel three-pair combinations (about 43 % of
    completed sequences, 579 of 1343, far above a chance level under 1 %, 6 of 720 orders;
    about 1 % crossed; none tail-embedded); the authors did not test transfer to depths
    beyond those trained, because "even human children struggle with spontaneously
    generalizing to deeper center-embedded structures". [corrected by verifier; corrected
    2026-12-08, see addendum] [Marr:A]
    [Evidence:comparative] [@liao2022recursive]
43. A reanalysis published online in October 2026 pooled previously published data
    (Ferrigno et al. 2020; Liao et al. 2022) with newly collected data; the combined
    dataset covers US and Tsimane' adults, US children aged 3–6, rhesus monkeys and carrion
    crows. It found evidence of hierarchical reasoning across ages and species, with much
    individual and cross-population variation. Adults relied most consistently on
    hierarchical mechanisms. Children and non-humans showed graded performance that
    depended on task complexity and stimulus type. The authors conclude that the deployment
    of hierarchical mechanisms varies across contexts rather than operating as "an
    all-or-none capability", and that hierarchical reasoning may be a flexible ability, not
    necessarily unique to humans. [corrected by verifier] [Marr:A] [Evidence:comparative]
    [@dedhe2026flexibility]
44. Humans encode sequences differently from monkeys even in simple spatial-sequence
    reproduction. In a common task with adults, children and macaques, only humans, at any
    age, spontaneously extracted spatial relations between consecutive items and chunked
    sequences to compress them. Monkeys did not detect these relational structures even
    after extensive training. A conjunctive item-by-position coding model fitted monkey
    behaviour; a chunk-based model explained more variance in humans. [Marr:A]
    [Evidence:comparative] [@zhang2022working]
45. In humans, memory for binary and spatial sequences tracks the minimal description
    length of the sequence in a proposed "language of thought" with primitives for
    repetition, alternation and nesting. This is evidence of recursive compression of
    sequences into mental programs. [Marr:A] [Evidence:behavioural]
    [@planton2021theory; @alroumi2021mental] (cross-ref 06)
46. Dehaene and colleagues generalise the point. In elementary sequence and shape tasks,
    minimum description length in proposed symbolic languages captures human behaviour and
    brain activity, whereas non-human primate data are captured by "simpler nonsymbolic
    models". [Marr:A] [Evidence:review] [@dehaene2022symbols]
47. Wild Bornean flanged male orangutans produce long calls with isochronous call sequences
    nested inside isochronous call sequences, which the authors describe as "recursive
    self-embedded vocal motifs", that is, temporal recursion with two hierarchical strata.
    The authors say this occurs "in the absence of syntax, semantics, phonology, or music".
    A follow-up proposes three nested levels in Sumatran female alarm calls. [Marr:A]
    [Evidence:comparative] [@lameira2024recursive; @degregorio2025thirdorder]
48. Preprint (not peer reviewed): a 2026 study applies a likelihood method for
    probabilistic formal grammars to call sequences of bonobos, olive colobus monkeys and
    common marmosets. It reports parts that are "most likely generated by supra-regular
    recursive grammars". [Marr:C] [Evidence:computational] [@nitschke2026supraregular]

**Inferences.** The production studies show that, given enough training, some non-human
species can at least behave in accordance with a push-down or centre-embedded rule over
spatial or visual tokens. Three facts limit what this shows about Merge. First, the
species difference is large in learning rate and spontaneity (findings 38, 41, 44). That
fits the symbolic-camp view that humans bring a native disposition to impose tree
structure ("dendrophilia", finding 32; a "language of thought" for sequences,
findings 45–46). Second, a positive result is diagnostic of recursion only if a
non-recursive mechanism could not have produced it. That is disputed (see Challenges and
responses). Third, none of these tasks involve meaning composition, so they bear on
recursion as a sequencing procedure, not on Merge as a structure-building operation that
feeds the conceptual-intentional interface.

**Gaps.** No animal study tested generalisation to depths of embedding well beyond
training in a way that would separate stack-like recursion from bounded sequence memory.
The crow study raised the trained depth modestly, from two to three bracket pairs, but did
not test transfer beyond the trained depth (finding 42) [corrected by verifier], and the
authors of the RNN critique predict failure at greater depths (Challenges and responses). Neural recordings of
recursion-like sequence generation in animals were not found for this note (see 08).

### KQ4. Geometric regularity as a putative signature of human singularity

**Takeaway.** Humans in every population tested, including Himba adults without formal
education and French kindergartners, show a geometric regularity effect for quadrilaterals:
right angles, parallelism and symmetry make odd shapes easier to detect. Baboons do not,
even after extensive training. A symbolic model based on exact Euclidean properties fits
the human data. Non-symbolic visual models fit the baboon data.

49. In an intruder-detection task with six quadrilaterals, humans detected the intruder much
    more easily when the base shape or the intruder was regular (right angles,
    parallelism, symmetry), although every intruder was made by the same vertex
    displacement. The effect replicated across tasks and in all human populations tested,
    including uneducated Himba adults and French kindergartners. [Marr:A]
    [Evidence:behavioural] [@sablemeyer2021sensitivity]
50. Baboons showed no geometric regularity effect, even after extensive training.
    Convolutional neural networks captured baboon behaviour. Neither CNNs nor a variational
    autoencoder captured the human effect, but a symbolic model based on exact Euclidean
    geometric properties "closely fitted human behavior". The authors present the effect as
    "a putative signature of human singularity". [Marr:A] [Evidence:comparative]
    [@sablemeyer2021sensitivity]
51. The finding is one of the empirical pillars of the hypothesis that humans have multiple
    internal languages of thought. On that hypothesis each language discretises a domain
    with a small set of symbols and composes them recursively into mental programs, and
    these languages rely on cortical circuits distinct from classical language areas.
    [Marr:C/A/I] [Evidence:review] [@dehaene2022symbols] (cross-ref 06)

**Inferences.** The geometry result moves the human–animal contrast from syntax proper to a
general disposition for discrete, rule-based, compositional encoding, which shows up even
in elementary perception. That supports the LoT-plural position of Dehaene and colleagues
over a narrowly linguistic Merge account (see Internal debates). Its weakness for this note
is comparative breadth: one non-human species (baboons) and one task family.

**Gaps.** No tests of the geometric regularity effect in corvids or great apes were found.
Whether intensive training with feedback on regularity could induce the effect in baboons,
as it did for mirror grammars in macaques, is untested.

### KQ5. Call combinations and compositionality: birds, monkeys, apes

**Takeaway.** Field playback experiments have produced the strongest evidence that animals
combine meaningful calls under ordering constraints and process the combination as a unit.
Examples are the Japanese tit ABC-D sequence, pied babbler mobbing sequences, chimpanzee
alarm-huu plus waa-bark, and bonobo call combinations. Formal semantic analysis shows that
most of these cases fit trivial (conjunctive or separate-utterance) compositionality. The
Japanese tit ABC-D sequence is the most defensible exception. The best-supported positive
interpretation, "minimal compositionality", is still a single binary combination with no
evidence of recursion, embedding or productivity beyond two units. Claims of non-trivial
compositionality in bonobos are statistically disputed. Experimental chimpanzee evidence is
so far a small-sample preprint.

#### Primates: monkeys

52. Free-ranging male putty-nosed monkeys combine "pyow" and "hack" calls into sequences
    linked to particular external events, including predator presence and imminent group
    movement. The authors say this shows that non-human primates combine calls into
    higher-order sequences with particular meanings. [Marr:A] [Evidence:comparative]
    [@arnold2006semantic; @arnold2008meaningful]
53. Adult male Campbell's monkeys produced six loud call types and combined them into
    context-specific sequences. The sequences were associated with cohesion and travel,
    falling trees, neighbouring groups, non-predatory animals and specific predators.
    Callers concatenated by non-random transitions, by adding calls to an existing
    sequence, and by recombining two sequences into a third. [Marr:A]
    [Evidence:comparative] [@ouattara2009campbellsa]
54. Campbell's monkey alarm calls have an acoustically variable stem and an invariable
    suffix (-oo). The suffix broadens meaning: it turns a specific eagle alarm into a
    general arboreal-disturbance call, and a specific leopard alarm into a general alert.
    The authors call this functionally equivalent to suffixation. [Marr:A]
    [Evidence:comparative] [@ouattara2009campbellsb]
55. Schlenker and colleagues applied formal semantics to five case studies (putty-nosed,
    blue, Campbell's, guereza and king colobus, and titi monkeys). They find that "the
    syntax is in all clear cases simple and finite-state". Nearly all call concatenation
    can be analysed as conjunction. The one root-suffix case (Campbell's -oo) may have
    compositional semantics. An apparent non-compositional case (pyow-hack) can be analysed
    away with a pragmatic "urgency" principle. [Marr:C] [Evidence:theoretical]
    [@schlenker2016formala; @schlenker2014monkey]
56. In the open-peer-commentary format of *Theoretical Linguistics*, Rizzi set the monkey
    data against Merge-based systems. Schlenker et al. replied to the commentaries in a
    separate debate article. [Marr:C] [Evidence:theoretical]
    [@rizzi2016monkey; @schlenker2016formalb]
57. In a 2026 study, rhesus macaques learned to associate an abstract visual stimulus with
    negation ("not") and to combine it, trial by trial, with novel images (for example,
    choosing a stimulus that was "not a dog"). The authors read this as compositional
    processing in a non-linguistic task. [Marr:A] [Evidence:comparative]
    [@antoun2026processing]
58. In contrast, baboons trained to match visual stimuli by shape or colour, depending on
    symbolic cues, failed in three experiments to generalise the cue-plus-sample rules
    beyond memorised combinations. Only a relearning paradigm showed any benefit of rule
    consistency. [Marr:A] [Evidence:comparative] [@reboul2025testing]

#### Birds

59. Japanese tits combine "ABC" notes (alert, scan for danger) and "D" notes (recruitment,
    approach the caller) into ABC-D sequences. Playbacks show that receivers extract a
    compound meaning (scan and approach) from ABC-D but rarely respond so to the reversed
    D-ABC. [Marr:A] [Evidence:comparative] [@suzuki2016experimental]
60. Japanese tits responded to novel hybrid sequences made of their own alert calls followed
    by heterospecific recruitment calls just as they responded to their
    own alert-recruitment sequences. They rarely responded when the order was reversed.
    The authors argue that this is an ordering rule used to decode novel sequences.
    [Marr:A] [Evidence:comparative] [@suzuki2017wild]
61. Japanese tits mobbed a shrike specimen when an alert-recruitment sequence was played
    from a single loudspeaker, but not when the same two calls were played from two
    loudspeakers with the same timing. The authors take this as evidence that receivers
    treat the sequence from one individual as a single unit: "core-Merge". [Marr:A]
    [Evidence:comparative] [@suzuki2022experimental]
62. "Core-Merge" comes from Fujita's proposal that Merge is an elementary combinatorial
    device and that its precursor may lie in a uniquely human capacity for hierarchical
    object manipulation. [Marr:C] [Evidence:theoretical] [@fujita2009prospect]
63. Southern pied babblers combine alert calls (close, low-urgency threats) and recruitment
    calls into "mobbing sequences" when they meet terrestrial predators. In playbacks,
    babblers reacted most strongly to the sequence, compared with single calls or control
    sequences. The authors infer a compositional structure that encodes both context and
    requested action. [Marr:A] [Evidence:comparative] [@engesser2016meaningful]
64. Reviews from the pro-continuity side propose a fine-grained classification of animal
    combinatoriality that separates phonology-like recombination of meaningless units from
    syntax-like combination of meaningful units. They redefine syntax functionally, as
    principles for combining meaning-bearing units into well-formed complexes, because
    definitions that presuppose language "are of little use" for evolutionary research.
    [Marr:C] [Evidence:review]
    [@engesser2019combinatoriality; @suzuki2019animal; @suzuki2020syntax]

#### Apes

65. Wild chimpanzees produce "alarm-huus" when surprised and "waa-barks" when they may be
    recruiting others. They combine the two when they encounter snakes, and more
    individuals joined the caller after hearing the combination. In playbacks, chimpanzees
    looked longer in response to artificially built combinations than to either call alone.
    The authors propose a compositional, syntactic-like structure. [Marr:A]
    [Evidence:comparative] [@leroux2023call]
66. A review of great-ape call combinations judged the pre-2020 evidence promising but
    largely observational, with experimental validation still needed. [Marr:A]
    [Evidence:review] [@leroux2020call]
67. From 4,323 utterances by 53 wild chimpanzees, a 2025 study examined 16 two-call
    combinations (bigrams). It reports four combinatorial mechanisms, compositional and
    non-compositional, each used in several bigrams. The authors suggest this system may be
    "transitional" between rudimentary systems and open-ended language. [Marr:A]
    [Evidence:comparative] [@girardbuttoz2025versatile]
68. Using distributional-semantics methods on wild bonobo vocalisations, Berthet, Surbeck
    and Townsend report that every call type occurs in at least one compositional
    combination, and that three compositional combinations show non-trivial
    compositionality, in which one element modifies the meaning of the other. [Marr:A]
    [Evidence:comparative] [@berthet2025extensive]
69. Preprint (not peer reviewed): a 2026 source-manipulation playback with six captive
    chimpanzees adapts the Japanese tit one-versus-two-speaker design. Chimpanzees responded
    faster when alarm-recruitment sequences came from a single source, which the authors
    interpret as non-trivial compositionality. [Marr:A] [Evidence:comparative]
    [@lefur2026nontrivial]

#### The critiques

70. Bolhuis, Beckers, Huybregts, Berwick and Everaert argue that in human language
    meaning depends on a mind-internal hierarchical structure, and that linear order is
    ancillary. The tit findings are therefore "quite unlike what we find in human
    language". There is "no convincing evidence of syntax-determined meaning in nonhuman
    animals". [Marr:C] [Evidence:theoretical] [@bolhuis2018meaningful]
71. Suzuki, Wheatcroft and Griesser replied that the critique misunderstands the
    experimental design, misrepresents the importance of word order in human syntax, and
    demands linguistic capabilities beyond the standard definition of compositionality.
    Townsend, Engesser, Stoll, Zuberbühler and Bickel argued that beneath human syntax lies
    "an extensive layer of nonproductive, nonhierarchical syntax" that can be compared with
    animal call combinations. They proposed this as an alternative to reducing syntax to
    Merge. Bolhuis et al. answered both in a formal comment. [Marr:C]
    [Evidence:theoretical]
    [@suzuki2018call; @townsend2018compositionality; @bolhuis2018slings]
72. Schlenker, Coye, Leroux and Chemla re-examined alarm-recruitment sequences across
    species. With "one important exception (Japanese tit ABC-D sequences)", the arguments
    for syntax and compositionality "remain ambiguous". In each case there is a reasonable
    alternative on which each call is a separate utterance interpreted on its own ("trivial
    compositionality"). [Marr:C] [Evidence:theoretical] [@schlenker2023abcd]
73. A follow-up compares two analyses of the tit ABC-D call. "Minimal Compositionality"
    holds that ABC-D means "there is something that licenses both an alert and
    recruitment", with a binding across the two parts that separate utterances lack. "Bird
    Implicatures" needs no compositionality: ABC-D only has to be more informative than ABC
    or D, and a less informative call competes with a more informative one. The authors
    note that no explicit rule deriving ABC-D's meaning from its parts had been proposed,
    and extend the problem to chimpanzee and meerkat sequences. [Marr:C]
    [Evidence:theoretical] [@schlenker2024minimal]
74. Beckers, Huybregts, Everaert and Bolhuis argue that Suzuki and Matsumoto (2022) do not
    show core-Merge. Their results can be explained by differential responsiveness to
    distinctive vocalisations built by concatenating utterances. Merge, they say, is the
    operation for generating unbounded hierarchical structure, not a device for combining
    two calls. [Marr:C] [Evidence:theoretical] [@beckers2024evidence]
75. Suzuki and Matsumoto replied that the critique rests on a misunderstanding of
    core-Merge, which they define as combining two words into a single unit. The same reply,
    with the same abstract, had been posted in May 2024 as an unrefereed preprint titled
    "Evidence for avian core-Merge is indisputable"; it answers Beckers et al., not the later
    response. Huybregts et al. answered that the notion is "incoherent" and that invoking it
    is "arbitrary and stipulatory". No published reply by Suzuki and Matsumoto to Huybregts
    et al. was found. [corrected by verifier] [Marr:C] [Evidence:theoretical]
    [@suzuki2024commentary; @huybregts2024response; @suzuki2024evidence]
76. Wartel et al. ran Berthet et al.'s published pipeline (multiple correspondence analysis
    followed by linear modelling of distances) on randomised data with no real
    call–context association. It found "significant" relationships in 34.5–84.3% of
    simulations. A full permutation test that respects the repeated-measures dependence of
    the data gave a non-significant result on the original dataset (Monte Carlo
    p = 0.2597). They conclude that Berthet et al. "do not provide any statistically
    significant evidence for bonobo compositionality". [Marr:A] [Evidence:computational]
    [@wartel2026structure]
77. A 2025 analysis of what makes compositionality demonstrable in human language
    (systematic form–meaning correspondences, and understanding of novel expressions, which
    learning, open-endedness and recursion guarantee) argues that the claims for birds and
    primates leave open questions and alternative hypotheses. A call combination may be
    stored as an unanalysed unit or be two separate utterances; no general rule mapping the
    meanings of parts to wholes has been identified across combinations; and the small
    number of complex calls known limits arguments from systematicity. [corrected by
    verifier] [Marr:C] [Evidence:theoretical] [@klinedinst2025compositionality]
78. Zuberbühler, a leading field researcher on primate calls, summarises that animals show
    meaning-bearing combinatorial and permutational sequences, "with sometimes
    compositional features, but no evidence for generativity or hierarchical structure".
    AGL experiments "consistently" show that only humans learn linear sequences with an
    underlying hierarchical structure. [Marr:C/A] [Evidence:review]
    [@zuberbuhler2020syntax]

**Inferences.** In this literature "compositional syntax" usually means: two meaningful
calls, combined in a fixed order, with a receiver response that differs from the response
to either call alone. That is real combinatorial semantics. In the best case (Japanese tit
ABC-D under the one-versus-two-speaker manipulation) it is a binding of two predicates
over one situation, a minimal intersective combination. None of the reported cases shows
(i) a combination that is itself an input to further combination, (ii) a hierarchy that
determines meaning independently of linear order, or (iii) productivity beyond two units.
So "trivial versus non-trivial" is not the main point for Merge. Even non-trivial
modification, if established, is a single application of a combining operation. It is not
recursive Merge. Field researchers themselves concede this in their own reviews
(findings 71, 78).

**Gaps.** No study has tested whether an animal call combination can be embedded in a
larger combination with a predictable change of meaning, which is the decisive test for
hierarchy. The bonobo result awaits a response from its authors to the 2026 statistical
critique. The chimpanzee source-manipulation result is a preprint with n = 6.

### KQ6. Where does this leave the claim that Merge is uniquely human?

**Takeaway.** The strong biolinguistic claim says that the capacity to generate unbounded
hierarchical structure by recursive Merge is unique to modern humans and that no
non-human communication system shows it. No study reviewed here refutes this. What has
weakened is the auxiliary claim that the human difference is a sharp boundary between
regular and supra-regular sequence processing. Trained animals can produce or detect some
supra-regular sequence patterns, and the neural "uniqueness" evidence has softened.

79. Hauser, Chomsky and Fitch proposed that the faculty of language in the narrow sense
    (FLN) may consist only of the computational mechanisms of recursion and the mappings
    to the interfaces, and that comparative data should test which components are shared.
    Fitch, Hauser and Chomsky later clarified that this is a hypothesis open to comparative
    test. Pinker and Jackendoff argued that much more of language is special to humans
    than recursion alone. [Marr:C] [Evidence:theoretical]
    [@hauser2002faculty; @fitch2005evolution; @pinker2005faculty] (cross-ref 02, 13)
80. Berwick and Chomsky's *Why Only Us* reduces the core of language to Merge plus
    interface mappings. It treats language as primarily an instrument of thought and
    ascribes the syntactic computational system to a recent, slight rewiring of the brain
    (reviewers report a date of about 80,000 years ago). It treats birdsong as relevant
    to externalisation, not to Merge. [Marr:C] [Evidence:theoretical]
    [@berwick2016why; @studdertkennedy2017beginning] (see Addendum, R49, for the book's
    own dating window and the fibre-tract "ring" it proposes as the rewiring)
81. Under the "Strong Minimalist Thesis", the key distinguishing feature of language, and
    what evolutionary theory must explain, is hierarchical syntactic structure; at the
    thesis's core is a single repeatable operation that assembles two syntactic elements
    into a set. The authors add that the faculty likely emerged quite recently (some
    70,000–100,000 years ago) and does not seem to have changed since, and that this
    recency and stability are consistent with the thesis. [corrected by verifier] [Marr:C]
    [Evidence:theoretical] [@bolhuis2014language]
82. A neural pillar of the uniqueness argument is that the human arcuate fasciculus has a
    prominent temporal-lobe projection that is "much smaller or absent" in chimpanzees and
    macaques. [Marr:I] [Evidence:neuroimaging] [@rilling2008evolution]
83. High-resolution post-mortem diffusion MRI of wild and captive chimpanzees shows a
    direct arcuate connection into the middle temporal gyrus, weaker than in humans. The
    authors argue that language-related connectivity evolved by gradual strengthening of a
    pre-existing pathway rather than arising de novo. [Marr:I] [Evidence:neuroimaging]
    [@becker2025long]
84. A philosophy-of-biology analysis reconstructs the "unbounded hierarchy" framework
    (Bolhuis et al.) and the "compositional semantics" framework (Townsend et al.). It
    argues that both face problems, and proposes a "bounded hierarchy" framework that looks
    for simpler, bounded forms of hierarchy in extant animals as evolutionary precursors.
    [Marr:C] [Evidence:theoretical] [@palazzolo2025bounded]

**Inferences.** The evidence supports three graded conclusions. (a) For Merge as an
operation that composes meaningful units into hierarchically structured, recursively
reusable objects, there is no positive evidence in any non-human species. All call-combination
data are at most single binary combinations, and all hierarchy-like data (orangutan rhythms,
bracket sequences, mirror sequences) involve no compositional meaning. (b) For recursion as
a sequencing procedure over non-meaningful tokens, the claim of human exclusivity is in
trouble at the level of capacity under training (macaques, crows, baboons). It survives at
the level of spontaneous disposition and learning efficiency, which is Fitch's
"dendrophilia" and Jiang et al.'s "speed and strategy". (c) Because of Watumull et al.'s
point (finding 6), (b) does not bear directly on the biolinguistic claim, which concerns
the generative procedure of the language faculty, not a capacity to produce nested
sequences in a sequencing task. The symbolic camp's position is therefore intact. But
it is protected partly by a definition that animal sequence studies cannot reach. That
makes the claim hard to falsify by comparative data, which critics on both sides note
(Internal debates).

**Gaps.** No comparative paradigm yet tests Merge at the computational level: unbounded,
structure-dependent composition of meaning-bearing units, with generalisation to unseen
depths and role–filler independence. The closest candidates combine meaning with structure
(non-linguistic negation, finding 57). They have not been extended to embedding.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------|------|--------|
| fitch2004computational | Familiarisation–discrimination AGL | Cotton-top tamarins; human adults | (AB)^n vs A^nB^n, female-voice A and male-voice B syllables | Tamarins learn (AB)^n only; humans learn both | Proposed finite-state ceiling in a monkey | A | contested (human baseline reinterpreted by perruchet2005mastery, hochmann2008humans; tamarin result not independently replicated) |
| gentner2006recursive | Go/no-go operant AGL | 11 European starlings (9 learned) | A^nB^n vs (AB)^n warble/rattle motifs; novel patterns | Accurate classification after ~30,000 trials on average | Claimed context-free pattern learning in a bird | A | contested (corballis2007recursion; vanheijningen2009simple; berwick2011songs) |
| vanheijningen2009simple | Go/no-go AGL with novel-category probes | Zebra finches (n = 8) | Same structures; test strings with unfamiliar element categories | 7/8 fail on novel categories; remaining bird explained by simpler rules | Generalisation was phonetic, not structural | A | single study |
| abe2011songbirds | Spontaneous discrimination (habituation) plus lesion | Bengalese finches | Artificial grammars incl. centre-embedding; brain lesion | Discrimination by rule; abolished by lesion; depends on song exposure | Claimed hierarchical processing in songbirds | A/I | contested (beckers2012birdsong; beckers2017animals) |
| stobbe2012visual | Visual AGL, simultaneous presentation | Kea, pigeons, humans | Patterns from rules of differing complexity; element-count violations | Birds generalise superficially but fail count-violation tests; humans succeed | No supra-regular rule in two bird species | A | single study |
| spierings2016budgerigars | Go/no-go AGL, XYX vs XXY | Zebra finches, budgerigars | Novel combinations and novel element categories | Finches use element position; budgerigars generalise structure | Abstraction of identity relations varies across species | A | single study |
| watson2020nonadjacent | AGL with non-adjacent dependencies | Common marmosets, chimpanzees, humans | Adjacent and non-adjacent dependency grammars; violations | All species generalise and detect violations | Ancestral non-adjacent dependency tracking | A | contested (rawski2021comment: consistent with phonological rather than syntactic dependencies) [corrected by verifier] |
| jiang2018production | Sequence production on a hexagon touchscreen | 2 rhesus macaques; preschool children | Repeat vs mirror grammars; novel and longer sequences; two-level embedding (one monkey) | Monkeys trained on lengths 2 and 3 generalise to novel and untrained longer sequences (length 4; length 5 in one monkey); only later length-4 training brought them to ~60% correct on length 4 (authors: 10,000–25,000 training trials, scope unspecified; addendum S13); children learn after ~5 demonstrations [corrected by verifier] | Supra-regular production possible with training; human advantage in speed and strategy | A | single study (convergent with malassis2020baboons) |
| malassis2020baboons | Target-tracking prediction (RT to violations) | 14 Guinea baboons; humans | Mirror (context-free) vs repeat (context-sensitive) location sequences | Baboons sensitive to mirror violations only; humans to both | Context-free but not context-sensitive sensitivity in baboons | A | single study |
| ferrigno2020recursive | Bracket-sequence generation with transfer | 3 rhesus macaques; US adults; Tsimane' adults; US children 3–5 | Training lists ambiguous between recursive and other orders; novel bracket pairs | Humans induce centre-embedding spontaneously; 2/3 monkeys after extra exposure | Recursive sequencing robust in humans; claimed not unique | A | contested (lakretz2021recursive, preprint); partly replicated in crows (liao2022recursive) |
| liao2022recursive | Same bracket protocol | 2 carrion crows | Novel pairings; three-pair depth, trained before testing | Crows on par with children, above macaques | Claimed recursive capacity outside primates | A | contested (rey2023associative) |
| rey2012centreembedded | Paired-associate training then free ordering | Guinea baboons | Intensive pair training on visual shapes | Spontaneous centre-embedded response order | Associative target account of centre-embedding | A | contested (ferrigno2020recursive: transfer to novel items; poletiek2016baboons) |
| wang2015representation | fMRI with tone sequences | Untrained macaques; humans | Number of tones x repetition pattern | Shared parietal and prefrontal coding; joint coding only in human IFG/STG | Human-specific circuit integrating sequence properties | I | single study |
| zhang2022working | Spatial sequence reproduction | Macaques; children; adults | Sequences with geometric relations between items | Only humans extract relations and chunk | Human compression of sequences into structured codes | A | single study |
| sablemeyer2021sensitivity | Intruder detection among quadrilaterals | French adults and children; Himba adults; baboons | Regular vs irregular shapes, matched vertex displacement | Regularity effect in all human groups; absent in baboons | Symbolic (Euclidean) encoding of shape in humans only | A | replicated across human groups within study; baboon result single study |
| suzuki2016experimental | Field playback | Wild Japanese tits | ABC, D, ABC-D, D-ABC | Compound response to ABC-D only | Order-sensitive meaningful combination | A | replicated within lab (suzuki2017wild, suzuki2022experimental); interpretation contested |
| suzuki2017wild | Field playback with hybrid sequences | Wild Japanese tits | Own alert plus heterospecific recruitment, both orders | Response to novel hybrid in canonical order only | Ordering rule applied to novel combinations | A | single study; contested (schlenker2023abcd) |
| suzuki2022experimental | Field playback, one vs two loudspeakers | Wild Japanese tits | Same calls from one source vs two sources, same timing | Mobbing only to single-source sequences | Combination treated as one unit (claimed core-Merge) | A | contested (beckers2024evidence; schlenker2024minimal); design adapted to chimpanzees (lefur2026nontrivial, preprint) |
| engesser2016meaningful | Predator presentation plus playback | Wild southern pied babblers | Alert, recruitment, mobbing sequence, controls | Strongest response to sequence | Rudimentary compositional combination | A | single study; contested (schlenker2023abcd) |
| ouattara2009campbellsa | Long-term observation plus predator simulations | Wild Campbell's monkeys | Six call types in context | Context-specific concatenations and recombinations | Finite-state "proto-syntax" | A | single study; reanalysed (schlenker2016formala) |
| leroux2023call | Snake presentations plus playback | Wild chimpanzees | Alarm-huu, waa-bark, artificial combination | Combination produced to snakes; longer looking to combination | Claimed compositional combination in apes | A | single study; contested (schlenker2024minimal) |
| berthet2025extensive | Observational corpus plus distributional semantics | Wild bonobos | Context features of single calls vs combinations | Every call type in a compositional combination; 3 non-trivial | Claimed non-trivial compositionality | A | contested (wartel2026structure: permutation test non-significant) |
| lameira2024recursive | Acoustic-rhythm analysis | Wild Bornean orangutans | Long-call isochrony at two strata | Isochronous sequences nested in isochronous sequences | Temporal self-embedding without semantics | A | single study (extended by degregorio2025thirdorder) |
| becker2025long | Post-mortem diffusion MRI | Wild and captive chimpanzees | Arcuate fasciculus terminations | Direct but weaker AF–MTG connection | Weakens the "uniquely human tract" argument | I | single study (contrasts with rilling2008evolution) |

## Challenges and responses

**C1. The human baseline in A^nB^n studies (honesty clause).** Fitch and Hauser's
tamarin–human contrast was taken as evidence of a human phrase-structure capacity
[@fitch2004computational]. Three human studies found that adults solve A^nB^n tasks by
voice-category distributions, counting or repetition detection, not by centre-embedding
[@perruchet2005mastery; @hochmann2008humans; @devries2008syntactic]. Perruchet and Rey
also called the Chomsky-hierarchy framework "a conceptual dead end" for comparative work.
*Response.* The symbolic and biolinguistic camp accepts the methodological point and
tightens the criterion. Real centre-embedding requires pairwise dependencies, not matched
counts [@corballis2007recursion; @berwick2011songs; @ojima2014nonhierarchical]. AGL
cannot address recursion at the computational level in any case
[@lobina2011recursion; @watumull2014recursion]. Neuroimaging work moved to grammars that
build hierarchy from category relations rather than nested associations
[@chen2021hierarchical].

**C2. Songbird "context-free" learning.** Starlings and Bengalese finches were reported to
learn context-free grammars [@gentner2006recursive; @abe2011songbirds]. *Response.* The
results are explained by counting [@corballis2007recursion], phonetic generalisation
[@vanheijningen2009simple] or acoustic similarity
[@beckers2012birdsong; @beckers2017animals]. Reviews conclude that no animal AGL study
gives strong evidence for rules beyond finite-state [@tencate2012revisiting]. The
symbolic camp should note the counterpoint: the same reviewers warn that the evidence is
also insufficient to establish firm limits on animal abilities [@tencate2017assessing].

**C3. Associative accounts of centre-embedding (targets only).** Rey, Perruchet and Fagot
proposed that centre-embedded orders arise as a by-product of paired-associate learning
plus working-memory limits, after baboons spontaneously ordered responses that way
[@rey2012centreembedded]. Rey and Fagot made the same argument against the crow data
[@rey2023associative]. *Refutation.* Ferrigno et al. argue that "the transfer of the abstract
center-embedded structure without prior exposure to the stimuli used" shows the transfer
is not due to an associative mechanism. Humans, two of three monkeys and the crows showed
such transfer [@ferrigno2020recursive; @liao2022recursive]. Poletiek, Fitz and Bocanegra
argue that the baboons' pattern reflects two low-level mechanisms (a trained
stimulus–response association, then responding to the most recent stimulus first), and
that it is unclear how this bears on centre-embedding in human syntax
[@poletiek2016baboons]. On the human side, relational information drives the generation of
recursive sequences across novel depths of centre-embedding, which an associative-chaining
account does not predict [@dedhe2023cognitive], and adults rely most consistently on
hierarchical mechanisms [@dedhe2026flexibility]. Note that this refutation comes
from the authors claiming animal recursion. The symbolic camp's own objection to those
claims is C4.

**C4. Do animal "recursion" successes diagnose recursion? (symbolic camp against
continuity claims).** Lakretz and Dehaene (preprint) argue that recurrent networks can
pass the bracket task with non-recursive internal mechanisms. Those networks fail when
tested on deeper centre-embedding than in training, and a simple sequence-memory model
offers a second non-recursive account of the monkey data [@lakretz2021recursive]. Jiang
et al. stress that their macaques received intensive training (10,000 to 25,000 trials
before about 60% correct on length 4), while children learned in a few demonstrations by
chunking [@jiang2018production] [corrected by verifier, round 2]. *Response from the
continuity side.* Crows trained on longer, three-pair lists continued to produce
centre-embedded sequences on novel combinations at that depth, although transfer beyond the
trained depth was not tested [@liao2022recursive] [corrected by verifier]. A pooled reanalysis finds evidence of
hierarchical reasoning across ages and species, most consistent in adults and graded in
children and non-humans [@dedhe2026flexibility] [corrected by verifier]. *Status.* Unresolved. The decisive test, generalisation far
beyond the trained depth, has not been run.

**C5. Call compositionality versus Merge.** Field studies claim compositional syntax and
core-Merge in birds and apes
[@suzuki2016experimental; @suzuki2022experimental; @leroux2023call; @berthet2025extensive].
*Responses.* (i) Biolinguists: ordered concatenation is not hierarchical,
meaning-determining syntax, and core-Merge is not Merge
[@bolhuis2018meaningful; @bolhuis2018slings; @beckers2024evidence; @huybregts2024response].
(ii) Formal semanticists: most cases fit trivial, separate-utterance compositionality,
with the tit ABC-D as the main exception, and even that case is matched by a
non-compositional pragmatic theory [@schlenker2023abcd; @schlenker2024minimal].
(iii) Statistics: the bonobo pipeline inflates false positives and is non-significant
under a dependence-respecting permutation test [@wartel2026structure].
*Counter-responses.* Suzuki and colleagues and Townsend and colleagues answer that the
critics require more than the standard definition of compositionality, and that
non-hierarchical, non-productive syntax is a legitimate comparandum
[@suzuki2018call; @townsend2018compositionality; @suzuki2024commentary]. *Honesty note.*
The single-versus-two-source result for Japanese tits is a well-designed experiment. A
formal semanticist sceptical of most animal-syntax claims concedes it is the "important
exception" [@schlenker2023abcd]. The symbolic camp's defensible position is therefore not
"no animal combines meanings" but "no animal combination is shown to be hierarchical,
recursive or productive beyond two units".

**C6. Neural uniqueness.** Human-specific arcuate projections to temporal cortex are part of
the biolinguistic story [@rilling2008evolution] (cross-ref 02). Chimpanzees have a direct,
weaker arcuate connection to the middle temporal gyrus [@becker2025long], so the
difference is quantitative. *Response.* This is consistent with the symbolic claim if the
relevant innovation is computational (Merge) rather than tract presence, but it removes
a supporting argument for a saltational origin. I found no published symbolic-camp
reply to Becker et al. (2025). (See Addendum, R49: Berwick and Chomsky's book states that
the fibre-tract "ring" is incomplete in chimpanzees, and Becker (2026) now names the book
as a target.)

**C7. New claims of supra-regular structure in natural call sequences.** A 2026 preprint
claims that parts of bonobo, olive colobus and marmoset call sequences are "most likely
generated by supra-regular recursive grammars" [@nitschke2026supraregular] [corrected by
verifier]. Orangutan long calls (Bornean flanged males) and
alarm calls (Sumatran females) show nested isochrony
[@lameira2024recursive; @degregorio2025thirdorder] [corrected by verifier]. *Response
(inferred; no published reply found).* By the criteria in KQ0, nested rhythm without
meaning composition is self-similar timing, not Merge. The authors of the long-call study
note that it occurs without syntax or semantics. A model-comparison result on unsegmented call strings would need to exclude
regular grammars with bounded memory before it bears on hierarchy.

## Internal debates

**D1. Is the human difference an operation (Merge) or a propensity (dendrophilia)?**
Berwick and Chomsky, Bolhuis and colleagues: a single, recent, discrete computational
innovation; birdsong parallels bear on vocal learning and externalisation, and there is
no convincing evidence of syntax-determined meaning in non-human animals
[@berwick2016why; @bolhuis2014language; @bolhuis2018meaningful] [corrected by verifier]. Fitch: a graded
propensity to infer trees from sequences, requiring supra-regular capacity and a neural
push-down stack, testable by comparative AGL [@fitch2014computational; @fitch2012artificial].
The training results (KQ3) favour Fitch's framing, because the animal–human difference is
quantitative in learning and spontaneous use [@jiang2018production; @ferrigno2020recursive].

**D2. One language faculty or many languages of thought?** Dehaene and colleagues place
human singularity in multiple recursive, symbol-based internal languages (geometry,
number, music, sequences) that rely on circuits outside the classical language areas
[@dehaene2022symbols; @sablemeyer2021sensitivity; @wang2015representation]. Berwick and
Chomsky place it in a single Merge operation whose primary interface is thought
[@berwick2016why]. Both predict non-human failure on spontaneous symbolic compression.
They differ on whether the geometric regularity effect needs language-specific Merge
(cross-ref 06, 13).

**D3. What counts as recursion?** Watumull et al. and Lobina: recursion is a property of
the generative function (computational level), so behavioural nesting tasks cannot test
it [@watumull2014recursion; @lobina2011recursion]. Fitch, Dehaene and colleagues: recursion
can be operationalised as generalisation of self-embedding beyond trained depth, and
compared across species [@fitch2010three; @dehaene2015neural; @lakretz2021recursive]. The
first view protects the uniqueness claim from comparative refutation but also from
comparative confirmation.

**D4. Origins of Merge.** Fujita: Merge's precursor is a uniquely human hierarchical
object-combination capacity, and "core-Merge" names its simplest binary case
[@fujita2009prospect]. Suzuki and Matsumoto apply core-Merge to bird calls
[@suzuki2022experimental]. Beckers, Huybregts, Everaert and Bolhuis reject that
application [@beckers2024evidence; @huybregts2024response]. The integration hypothesis
derives syntax from the fusion of a birdsong-like expressive system and a primate-like
lexical system [@miyagawa2013emergence]. Palazzolo's "bounded hierarchy" framework
looks for limited hierarchy in animals as a precursor [@palazzolo2025bounded].

**D5. Linear order and meaning.** Bolhuis et al. treat order as ancillary externalisation
[@bolhuis2018meaningful]. Suzuki et al. and Townsend et al. treat ordering rules as a
legitimate layer of syntax shared with animals
[@suzuki2018call; @townsend2018compositionality]. Schlenker and colleagues treat the issue
as an empirical question of formal semantics and pragmatics, decided case by case
[@schlenker2016formala; @schlenker2024minimal].

## Open questions

- Can any non-human animal, trained on centre-embedded sequences of depth 2, produce
  correctly paired sequences of depth 4 or more with novel tokens, at above-chance rates that
  bounded-memory models cannot match?
- Does a Japanese tit ABC-D sequence embedded in a larger sequence (for example, ABC-D
  followed by a third meaningful call) produce a response predicted by a hierarchical
  rather than a flat combination rule?
- Do ABC-D responses meet the "Minimal Compositionality" or the "Bird Implicatures"
  prediction when ABC and D are each informative on their own and ABC-D is played after
  conflicting context cues?
- Does Berthet et al.'s bonobo non-trivial compositionality survive a pre-registered,
  dependence-respecting permutation analysis on a new dataset, plus playback tests of the
  three candidate combinations?
- Can baboons or macaques acquire the geometric regularity effect after training with
  feedback on regular shapes, and does such training transfer to new regular shapes?
- Do corvids, which pass the bracket task, show a geometric regularity effect or spontaneous
  sequence chunking by geometric relations?
- In macaques that produce mirror sequences, do prefrontal population codes show a
  stack-like (last-in, first-out) organisation, or a conjunctive item-by-position code
  that succeeds only within the trained lengths? (cross-ref 08)
- In a non-linguistic negation or modification task, can monkeys compose an operator with
  an already composed expression ("not (red and square)"), which is the minimal test of
  recursive semantic composition?

## Addendum: honesty and verification pass (2026-12-07)

Pass p90 (LLM-assisted), covering residual items R45 and R49 of
`workflows/residuals_triage_2026-12-07.json`. The one new work is recorded in
`bibliography/verification/07_comparative_sequence_syntax_p90.json`. Checks of existing
works are recorded in place in `_p2` (Friederici et al. 2006) and `_p1` (Berwick & Chomsky
2016). Where these entries qualify findings 26, 80 and 83 and challenge C6, the addendum
governs.

**R45 (notes fix). Friederici et al. (2006) show a one-way dissociation, not a double one.**
Finding 26 and its verification record (`_p2`, fidelity "supported" from the abstract)
stated a clean double dissociation: local transitions in the frontal operculum,
hierarchical dependencies in Broca's area. The note 02 verifier read the full text
(PMC1413709; record in `02_biolinguistics_merge_hierarchy_p3.json`) and corrected the
claim there. The full text was re-read here and agrees with that correction. Note 07's
landmark table has no row for this study, so finding 26 (now rewritten) is its only use
in the note.

- Separate groups of German adults (40 recruited, 3 excluded for poor performance)
  learned either a finite-state grammar, (AB)^n, or a phrase-structure grammar, A^nB^n,
  built from the same syllables, with categories A and B defined by vowel. Violations of
  either grammar activated the left frontal operculum. Only violations of the
  phrase-structure grammar also activated Broca's area (left inferior frontal gyrus,
  BA 44). In the region-of-interest analysis, the frontal operculum showed no grammar type
  by violation interaction, and BA 44/45 did. The authors read the frontal operculum as
  phylogenetically older cortex that serves both grammars, and Broca's area as younger
  cortex that the phrase-structure grammar "additionally recruits". The tractography was
  descriptive, in four participants (two per group), with no statistical test. It traced
  the frontal operculum to the anterior temporal lobe via the uncinate fasciculus, and
  BA 44 to posterior and middle superior temporal cortex via the superior longitudinal
  fasciculus. [corrected by verifier] [Marr:I] [Evidence:neuroimaging]
  [@friederici2006brain]
- *Qualification (cross-ref C1).* The hierarchical grammar here is A^nB^n with
  vowel-defined categories. That is the stimulus type whose human baseline was
  reinterpreted: adults can solve A^nB^n by counting or by detecting repetition rather than
  by centre-embedding [@perruchet2005mastery; @devries2008syntactic]. So the BA 44 effect
  shows that BA 44 separates the two grammars. It does not by itself show that BA 44
  builds hierarchy. *Response.* The same group later called A^nB^n a "nested associating
  grammar". With a grammar that builds hierarchy from category relations, they again
  found stronger BA 44 and posterior superior temporal gyrus activity (finding 27)
  [@chen2021hierarchical]. [Marr:I, read as evidence for a Marr:A distinction only if the
  contrasting grammar requires structure building] [Evidence:behavioural]
  [Evidence:neuroimaging]

**R49 (check). Does *Why Only Us* identify its "rewiring" with the dorsal pathway?**
Outcome: yes, with qualifications. The book text (MIT Press, 2016) was read, and page
numbers are taken from its running heads. The book is the work cited in this note as
`berwick2016why` [key updated in round 3, T10].

- The book says that unbounded Merge "may have arisen from something as straightforward
  as a slight rewiring of the brain, perhaps only a slight extension of existing cortical
  'wiring,' as pictured further in chapter 4" (p. 79; see also pp. 107–108, 110). It calls
  the "How" question "necessarily speculative" (p. 157). In the "How?" section of chapter 4
  ("Triangles in the Brain", pp. 157–164) it follows Friederici and colleagues and Perani et al. (2011). It
  posits that word-like elements are stored in middle temporal cortex as a "lexicon"
  (p. 159), and that dorsal and ventral fibre tracts "together form a complete 'ring' that
  moves information from the lexicon to the areas on the dorsal side where it is used by
  Merge" (p. 161). Figure 4.4 (p. 160) shows two dorsal pathways. One links posterior
  superior temporal cortex to premotor cortex, and the other links it to BA 44.
  - Developmental evidence: at birth the dorsal connections to Broca's area (arcuate and
    superior longitudinal fasciculus, figure 4.5, p. 162) are "not yet myelinated"
    (p. 161).
  - Comparative evidence: in the macaque, the "complete ring" between the fibre labelled
    AF and the fibre labelled STS is missing (figure 4.6, after Frey, Mackey and Petrides
    2014). The text then adds: "The same holds for chimpanzees" (pp. 163–164).
  - Conclusion: "if it is indeed the case that human syntax requires a fully wired 'ring,'
    then the notion that some 'small rewiring of the brain' resulted in a fully working
    syntactic system with Merge might not be so far off the mark. A small genomic change
    in a growth factor for one of the fibers, along with proper fiber tract guidance,
    might suffice" (p. 164).

  [Marr:I, offered as the implementation of a Marr:C claim; the link is the authors'
  speculative mapping of Merge's components (operation, word-like elements, workspace)
  onto regions and tracts] [Evidence:theoretical] [@berwick2016why; @perani2011neural]
- *Qualifications.* (i) The book's unit is a dorsal–ventral "ring", not the dorsal pathway
  alone. Its developmental evidence picks out the dorsal limb from temporal cortex to
  BA 44. Its macaque figure places the gap between the arcuate fasciculus and a ventral
  STS fibre, not specifically at the middle temporal gyrus. (ii) In the passage, the
  chimpanzee clause comes with no data or citation of its own. (iii) The book dates the
  change to a window "between the appearance of the first anatomically modern humans in
  southern Africa, about 200,000 years ago, up until sometime before the last exodus from
  Africa, about 60,000 years ago ... but likely before 80,000 years ago". It counts this as
  "approximately 5,000–6,000 generations" and says it is not "overnight in one generation"
  (pp. 156–157). Finding 80's "(reviewers report a date of about 80,000 years ago)"
  reports the reviewers correctly, but the book's own dating is this window.
  [Marr:C] [Evidence:theoretical] [@berwick2016why; @studdertkennedy2017beginning]
- *Challenge (honesty clause).* Becker et al. (2025) found a direct but weaker arcuate
  connection into the middle temporal gyrus in wild and captive chimpanzees (finding 83).
  This bears directly on the book's chimpanzee clause. In a 2026 Forum opinion article,
  Becker, the study's first author, makes the link explicit. He writes that "Numerous
  authors have cited the lack of AF-MTG connectivity in nonhuman primates as evidence that
  such a connection is linked to the human-specific FLN/core language faculty", citing
  Berwick and Chomsky (2016) among them. He argues that the chimpanzee finding casts "into
  doubt the idea of a saltatory, human-specific emergence" and "may also suggest a more
  continuous evolution of MERGE". The article reports no new data, and it puts the
  book's claim in AF–MTG terms where the book's own figure shows an AF–STS gap.
  [Marr:I] [Evidence:neuroimaging] [Evidence:theoretical]
  [@becker2025long; @becker2026arcuate]
- *Response.* No published reply by Berwick or Chomsky to either paper was found. Of the
  24 works OpenAlex lists as citing Becker et al. (2025), checked 2026-12-07, none is by
  Berwick, Chomsky or Bolhuis. Two existing points bear on the challenge.
  - The book's own mechanism is a small quantitative change, "a small genomic change in a
    growth factor for one of the fibers" over 5,000–6,000 generations. Strengthening a
    pre-existing weak fibre fits that mechanism, though not the book's statement that the
    ring is incomplete in chimpanzees. This is an inference drawn here, not the authors'
    reply.
  - Becker (2026) himself adds "but see Berwick & Chomsky, 2019". There, Berwick and
    Chomsky reject Martins and Boeckx's (2019) decomposition of Merge into steps ("no
    half-Merge"). Martins and Boeckx had argued that Merge's atomicity at the computational
    level does not carry over to its implementation. That exchange concerns the operation,
    not tract anatomy. It therefore addresses the inference from a graded substrate to a
    graded Merge, not the anatomical finding itself.

  This sharpens C6: the challenge is now stated against the book by name, and it still
  has no published reply. [Marr:C/I; the link is whether a graded substrate implies a
  graded computation] [Evidence:theoretical] [@berwick2019all; @martins2019language]

### Round 2

Pass p91 (LLM-assisted), covering consistency item S13 of
`workflows/residuals2_triage_2026-12-07.json`. No new works. The check of the existing
record is written in place in `bibliography/verification/07_comparative_sequence_syntax_p2.json`
(`jiang2018production`). Finding 38, its landmark row and challenge C4 were reworded to
match. Where this entry and those passages differ, this entry governs.

**S13 (consistency). Jiang et al. (2018): what was trained, what transferred, and what the
10,000–25,000 trials count.** Outcome: the notes and chapters stated the trial count in two
ways. The PubMed Central author manuscript (PMC6606444) was re-read, main text and STAR
Methods. The supplementary PDF, which holds Figure S3, the figure the trial-count sentence
cites, could not be retrieved.

- *Statement for every chapter.* Two adult male rhesus macaques were trained on repeat
  and mirror grammars with spatial sequences of lengths 2 and 3 only, on a subset of the
  sequence patterns. Both then produced mirror sequences above chance on novel sequences,
  on untrained length-4 sequences and on new spatial layouts. Only monkey G was tested on
  length 5, and only monkey G was trained on a two-rule ("next" plus "mirror") program,
  which it then generalised to untrained shapes. Length-4 training came only after these
  tests. Per the Methods, each monkey then received about 10,000 length-4 training trials.
  The Results add that the monkeys "received thousands (10,000 to 25,000) of training
  trials before their performance ranged around 60% correct on length-4 sequences". The
  paper does not say which trials that range counts. Most 5–6-year-old children learned
  the grammars after only five demonstrations and chunked length-4 sequences into two
  groups of two. The trained monkeys instead showed a linear decline in accuracy with
  ordinal position, with primacy and recency effects. [Marr:A] [Evidence:comparative]
  [@jiang2018production]
- *Text support.*
  - Training lengths: "Grammar training always began with length-2 sequences. Once these
    had been learned, the length-3 sequences were introduced." The training set used 11
    patterns for monkey G and 12 for monkey L. "The remaining patterns were used for the
    generalization tests and were never shown to animals during training."
  - Length-4 transfer: "To evaluate whether the monkeys generalized the 'mirror' concept
    from AB|BA (length 2) and ABC|CBA (length 3) to longer sequences, we tested them with
    sequences generated by the grammar ABCD|DCBA (length 4) and ABCDE|EDCBA (length 5).
    The animals showed fast transfer to the longer sequences". The test was above chance
    in all blocks for length 4 in both monkeys, and for length 5 in monkey G only.
  - Length-4 training: "After all the generalization tests, both monkey G and L were
    intensively trained around ~10,000 trials on the length-4 sequences. The behavioral
    data were used for the comparison between the well-trained monkeys and untrained
    preschool children."
  - Result after training: "Even after intensive training on length-4 sequences,
    behavioral analysis suggested that monkeys still relied on a simple ordinal memory
    encoding, whereas preschoolers spontaneously used chunking and global geometric
    structure to compress the information."
- *Qualifications.*
  - (i) Test conditions for the length-4 transfer. All test trials were rewarded,
    "allowing behavioral improvement over successive blocks during generalization". The
    length-4 test ran over six consecutive days, and Figure 2B shows the first day only.
    Above chance was judged against 1/n! (1/24 for length 4), which assumes perfect
    spatial memory; the authors call this conservative. The main text gives no accuracy
    figure for first-day length-4 transfer.
  - (ii) Depth. The transfer reached one item beyond the trained length in both monkeys,
    and two items in one monkey. That is not the far-beyond-training depth test C4 asks
    for.
  - (iii) The authors' own scope limit. "we only tested two supra-regular grammars
    (repeat and mirror). Both may be accommodated by a simple 'stack', i.e. a memory that
    stores information in sequential order and can operate in two distinct retrieval
    modes". Their "main contribution is to show that they can also flexibly produce it
    in backward order", and whether monkeys can learn "more complex supra-regular
    grammars remains to be tested".

  [Marr:A; the authors' push-down stack reading is a Marr:A description of the task's
  formal demands, not an implementational claim] [Evidence:comparative]
  [@jiang2018production]
- *Challenge and response (honesty clause).* The study counts against the claim that
  supra-regular sequence production is uniquely human, and an accompanying dispatch
  presented it as monkeys breaking "the syntax barrier" [@fitch2018biolinguistics]. The
  authors, Dehaene among them, reply from inside the same paper. Supra-regular grammars
  are "accessible to nonhuman primates through extensive training", and human uniqueness
  "may lie in the speed and learning strategy with which they are acquired". The
  trained-monkey ordinal pattern supports that reply. [Marr:A] [@jiang2018production]
- *Which current wording is wrong.*
  - Chapters 00 §3.5, 01 §8 and 07 §6.3 put the 10,000–25,000 trials before the length-4
    transfer: "after 10,000 to 25,000 training trials ... transferred", "trained ... over
    10,000 to 25,000 trials transferred", "trained over 10,000 to 25,000 trials ...
    transferred". So do digests 00 (item 16), 01, 06 and 07, with "after" or "trained
    over". That ordering is wrong. Transfer to untrained length 4 followed training on
    lengths 2 and 3 only. The paper ties the 10,000–25,000 count to reaching about 60%
    correct on length 4, which came after the later length-4 training. If the count is
    cumulative, only an unknown part of it preceded the transfer test.
  - Chapters 01, 06 and 07 mention only mirror training. Repeat sequences of lengths 2
    and 3 were trained too. This omission does not change the mirror claim.
  - Chapter 06 §4 is correct on the trained lengths and the untrained length 4, and its
    sentence on the trials follows the paper. It should add that the about-60% length-4
    performance came after length-4 training given once the transfer tests were over
    (about 10,000 trials per monkey, per the Methods). It should also say that the paper
    does not specify what the 10,000–25,000 range counts.
  - Before this pass, note 07's finding 38, landmark row and `_p2` record were ambiguous.
    They omitted the trained lengths and the order of events. The `_p5` record for note 01
    and the `_p3` record for note 06 make no trial-count claim and need no change. C4's "tens of thousands of
    trials" overstated the paper's "thousands (10,000 to 25,000)". All four are corrected
    in place.

### Round 3

Pass p92 (LLM-assisted), item T10 of `workflows/residuals3_items_2026-12-07.json`. No new
works and no record changed.

- **T10 (notes fix): the key for *Why Only Us*.** Round 2 merged duplicate keys (item
  S21; `bibliography/README.md`, "Duplicate keys merged"), and `references.bib` now holds
  one entry for Berwick and Chomsky (2016), `berwick2016why`. The opening of R49 above
  still named a second key and described it as a duplicate. It now names only
  `berwick2016why`, the key the note's findings, R49 and Sources already use. Nothing
  else in R49 changed. [@berwick2016why]

## Addendum: editorial sync (2026-12-08)

LLM-assisted factual corrections carried over from the 2026-12-08 editorial pass (item E13)
and its adversarial check, both against the full text of Liao et al. (2022; PMC9629703,
Results, experiment 3, and Discussion). Finding 42 said that after three-pair training the
crows "produced mostly centre-embedded sequences" on novel three-pair combinations. The
proportion was about 43 % of completed sequences (579 of 1343): the most frequent
classified response and far above a chance level under 1 % (6 of 720 orders), against
about 1 % crossed and no tail-embedded sequences, but not a majority. The finding now
gives these figures and the authors' reason for not testing deeper nesting. In the
landmark table, the manipulation "deeper embedding" now reads "three-pair depth, trained
before testing", since the crows were trained on three-pair lists before the three-pair
test. The *Challenges and responses* wording ("continued to produce centre-embedded
sequences on novel combinations at that depth") is consistent with the corrected figures
and was not changed. [Marr:A] [Evidence:comparative] [@liao2022recursive]

## Sources

Status for each entry is the citation verifier's (verified or corrected), with its evidence in
parentheses. "Metadata matched" means I matched authors, year, title, venue and DOI against
Crossref, OpenAlex or PubMed.
"Abstract checked" means I checked the claim against the abstract. "Full text checked"
means I checked specific numbers against PMC or repository full text.

- [@abe2011songbirds] Abe, K., & Watanabe, D. (2011). Songbirds possess the spontaneous ability to discriminate syntactic rules. *Nature Neuroscience* 14(8), 1067–1074. doi:10.1038/nn.2869. verified (verifier: Crossref, PubMed abstract)
- [@alroumi2021mental] Al Roumi, F., Marti, S., Wang, L., Amalric, M., & Dehaene, S. (2021). Mental compression of spatial sequences in human working memory using numerical and geometrical primitives. *Neuron* 109(16), 2627–2639.e4. doi:10.1016/j.neuron.2021.06.009. verified (verifier: Crossref, PubMed abstract)
- [@antoun2026processing] Antoun, A., Murugan, R., Bostick, K. J., & Wilson, B. (2026). Processing negation may demonstrate compositionality in rhesus macaques. *Cognition* 276, 106638. doi:10.1016/j.cognition.2026.106638. verified (verifier: Crossref, PubMed abstract; online 18 July 2026, November 2026 issue)
- [@arnold2006semantic] Arnold, K., & Zuberbühler, K. (2006). Semantic combinations in primate calls. *Nature* 441(7091), 303. doi:10.1038/441303a. verified (verifier: Crossref, PubMed abstract; Nature brief communication)
- [@arnold2008meaningful] Arnold, K., & Zuberbühler, K. (2008). Meaningful call combinations in a non-human primate. *Current Biology* 18(5), R202–R203. doi:10.1016/j.cub.2008.01.040. verified (verifier: Crossref, PubMed; correspondence, no abstract; content judged from Semantic Scholar summary)
- [@becker2025long] Becker, Y., Eichner, C., Paquette, M., Bock, C., Girard-Buttoz, C., Jäger, C., Gräßle, T., Deschner, T., EBC Consortium, Gunz, P., Wittig, R. M., Crockford, C., Friederici, A. D., & Anwander, A. (2025). Long arcuate fascicle in wild and captive chimpanzees as a potential structural precursor of the language network. *Nature Communications* 16, 4485. doi:10.1038/s41467-025-59254-8. corrected (verifier: PubMed, Crossref; byline completed, the collective author EBC Consortium had been omitted; Crossref also lists the consortium members individually)
- [@becker2026arcuate] Becker, Y. (2026). The arcuate fascicle middle temporal gyrus connection in chimpanzees: a missing link in language evolution? *Biolinguistics* 20, e22479. doi:10.5964/bioling.22479. verified (verifier, pass p90: Crossref, OpenAlex, open-access full text; Forum opinion article by the first author of becker2025long, no new data)
- [@beckers2012birdsong] Beckers, G. J. L., Bolhuis, J. J., Okanoya, K., & Berwick, R. C. (2012). Birdsong neurolinguistics: songbird context-free grammar claim is premature. *NeuroReport* 23(3), 139–145. doi:10.1097/WNR.0b013e32834f1765. verified (verifier: Crossref, PubMed abstract)
- [@beckers2017animals] Beckers, G. J. L., Berwick, R. C., Okanoya, K., & Bolhuis, J. J. (2017). What do animals learn in artificial grammar studies? *Neuroscience & Biobehavioral Reviews* 81(Pt B), 238–246. doi:10.1016/j.neubiorev.2016.12.021. verified (verifier: Crossref, PubMed abstract; online December 2016)
- [@beckers2024evidence] Beckers, G. J. L., Huybregts, M. A. C., Everaert, M. B. H., & Bolhuis, J. J. (2024). No evidence for language syntax in songbird vocalizations. *Frontiers in Psychology* 15, 1393895. doi:10.3389/fpsyg.2024.1393895. verified (verifier: Crossref, PubMed; PMC full text checked)
- [@berthet2025extensive] Berthet, M., Surbeck, M., & Townsend, S. W. (2025). Extensive compositionality in the vocal system of bonobos. *Science* 388(6742), 104–108. doi:10.1126/science.adv1170. verified (verifier: Crossref, PubMed abstract)
- [@berwick2011songs] Berwick, R. C., Okanoya, K., Beckers, G. J. L., & Bolhuis, J. J. (2011). Songs to syntax: the linguistics of birdsong. *Trends in Cognitive Sciences* 15(3), 113–121. doi:10.1016/j.tics.2011.01.002. verified (verifier: Crossref, PubMed abstract; the quoted k-reversible passage could not be re-checked behind the paywall, its substance matches berwick2012bird)
- [@berwick2012bird] Berwick, R. C., Beckers, G. J. L., Okanoya, K., & Bolhuis, J. J. (2012). A bird's eye view of human language evolution. *Frontiers in Evolutionary Neuroscience* 4, 5. doi:10.3389/fnevo.2012.00005. verified (verifier: Crossref, PubMed; PMC full text checked)
- [@berwick2016why] Berwick, R. C., & Chomsky, N. (2016). *Why Only Us: Language and Evolution*. Cambridge, MA: MIT Press. doi:10.7551/mitpress/9780262034241.001.0001. verified (verifier: Crossref monograph record; content checked against the PMC text of studdertkennedy2017beginning; D1 summary corrected; book text read in pass p90 for the "rewiring" passages, pp. 79, 107–108, 110, 156–164)
- [@berwick2019all] Berwick, R. C., & Chomsky, N. (2019). All or nothing: no half-Merge and the evolution of syntax. *PLOS Biology* 17(11), e3000539. doi:10.1371/journal.pbio.3000539. verified (record in note 13, `13_internal_debates_p1.json`; cited here in the p90 addendum)
- [@bolhuis2014language] Bolhuis, J. J., Tattersall, I., Chomsky, N., & Berwick, R. C. (2014). How could language have evolved? *PLoS Biology* 12(8), e1001934. doi:10.1371/journal.pbio.1001934. verified (verifier: Crossref, PubMed abstract; finding 81 and D1 qualified)
- [@bolhuis2018meaningful] Bolhuis, J. J., Beckers, G. J. L., Huybregts, M. A. C., Berwick, R. C., & Everaert, M. B. H. (2018). Meaningful syntactic structure in songbird vocalizations? *PLoS Biology* 16(6), e2005157. doi:10.1371/journal.pbio.2005157. verified (verifier: Crossref, PubMed; PMC full text checked; D1 summary corrected)
- [@bolhuis2018slings] Bolhuis, J. J., Beckers, G. J. L., Huybregts, M. A. C., Berwick, R. C., & Everaert, M. B. H. (2018). The slings and arrows of comparative linguistics. *PLoS Biology* 16(9), e3000019. doi:10.1371/journal.pbio.3000019. verified (verifier: Crossref, PubMed; PMC full text checked, answers both Suzuki et al. and Townsend et al.)
- [@chen2021hierarchical] Chen, L., Goucha, T., Männel, C., Friederici, A. D., & Zaccarella, E. (2021). Hierarchical syntactic processing is beyond mere associating: functional magnetic resonance imaging evidence from a novel artificial grammar. *Human Brain Mapping* 42(10), 3253–3268. doi:10.1002/hbm.25432. verified (verifier: Crossref, PubMed abstract; online April 2021)
- [@corballis2007recursion] Corballis, M. C. (2007). Recursion, language, and starlings. *Cognitive Science* 31(4), 697–704. doi:10.1080/15326900701399947. verified (verifier: Crossref, PubMed abstract)
- [@dedhe2026flexibility] Dedhe, A. M., Ferrigno, S., Liao, D. A., Nieder, A., Piantadosi, S. T., & Cantlon, J. F. (2027). Flexibility of hierarchical reasoning across age and species. *Cognition* 278, 106732 (online 6 October 2026). doi:10.1016/j.cognition.2026.106732. corrected (verifier: Crossref, PubMed; year is the issue year 2027, online 6 October 2026; key kept; finding 43 and C4 qualified)
- [@degregorio2025thirdorder] De Gregorio, C., Gamba, M., & Lameira, A. R. (2025). Third-order self-embedded vocal motifs in wild orangutans, and the selective evolution of recursion. *Annals of the New York Academy of Sciences* 1549(1), 219–229. doi:10.1111/nyas.15373. verified (verifier: Crossref, PubMed abstract; alarm calls, not long calls: C7 corrected)
- [@dehaene2015neural] Dehaene, S., Meyniel, F., Wacongne, C., Wang, L., & Pallier, C. (2015). The neural representation of sequences: from transition probabilities to algebraic patterns and linguistic trees. *Neuron* 88(1), 2–19. doi:10.1016/j.neuron.2015.09.019. verified (verifier: Crossref, PubMed abstract)
- [@dedhe2023cognitive] Dedhe, A. M., Piantadosi, S. T., & Cantlon, J. F. (2023). Cognitive mechanisms underlying recursive pattern processing in human adults. *Cognitive Science* 47(4), e13273. doi:10.1111/cogs.13273. verified (verifier: Crossref, PubMed; PMC full text checked; its Bayesian mixture-model framing is out of scope and not used)
- [@dehaene2022symbols] Dehaene, S., Al Roumi, F., Lakretz, Y., Planton, S., & Sablé-Meyer, M. (2022). Symbols and mental programs: a hypothesis about human singularity. *Trends in Cognitive Sciences* 26(9), 751–766. doi:10.1016/j.tics.2022.06.010. verified (verifier: Crossref, PubMed abstract)
- [@devries2008syntactic] de Vries, M. H., Monaghan, P., Knecht, S., & Zwitserlood, P. (2008). Syntactic structure and artificial grammar learning: the learnability of embedded hierarchical structures. *Cognition* 107(2), 763–774. doi:10.1016/j.cognition.2007.09.002. verified (verifier: Crossref, PubMed abstract)
- [@engesser2016meaningful] Engesser, S., Ridley, A. R., & Townsend, S. W. (2016). Meaningful call combinations and compositional processing in the southern pied babbler. *PNAS* 113(21), 5976–5981. doi:10.1073/pnas.1600970113. verified (verifier: Crossref, PubMed abstract)
- [@engesser2019combinatoriality] Engesser, S., & Townsend, S. W. (2019). Combinatoriality in the vocal systems of nonhuman animals. *WIREs Cognitive Science* 10(4), e1493. doi:10.1002/wcs.1493. verified (verifier: Crossref, OpenAlex abstract; online February 2019, issue July 2019)
- [@everaert2015structures] Everaert, M. B. H., Huybregts, M. A. C., Chomsky, N., Berwick, R. C., & Bolhuis, J. J. (2015). Structures, not strings: linguistics as part of the cognitive sciences. *Trends in Cognitive Sciences* 19(12), 729–743. doi:10.1016/j.tics.2015.09.008. verified (verifier: Crossref, PubMed; full text Box 1 checked for the Merge definition and the role of linear order)
- [@ferrigno2020recursive] Ferrigno, S., Cheyette, S. J., Piantadosi, S. T., & Cantlon, J. F. (2020). Recursive sequence generation in monkeys, children, U.S. adults, and native Amazonians. *Science Advances* 6(26), eaaz1002. doi:10.1126/sciadv.aaz1002. verified (verifier: Crossref, PubMed; PMC7319756 full text checked, including the C3 quotation and the 2/3 monkeys result)
- [@fitch2004computational] Fitch, W. T., & Hauser, M. D. (2004). Computational constraints on syntactic processing in a nonhuman primate. *Science* 303(5656), 377–380. doi:10.1126/science.1089401. verified (verifier: Crossref, PubMed abstract; no retraction or update notice in Crossref or OpenAlex, and not named in the 2012 ORI findings)
- [@fitch2005evolution] Fitch, W. T., Hauser, M. D., & Chomsky, N. (2005). The evolution of the language faculty: clarifications and implications. *Cognition* 97(2), 179–210. doi:10.1016/j.cognition.2005.02.005. verified (verifier: Crossref, PubMed abstract)
- [@fitch2010three] Fitch, W. T. (2010). Three meanings of "recursion": key distinctions for biolinguistics. In R. K. Larson, V. Déprez & H. Yamakido (eds), *The Evolution of Human Language: Biolinguistic Perspectives*, 73–90. Cambridge University Press. doi:10.1017/CBO9780511817755.005. verified (verifier: Crossref chapter and book records, editors confirmed; chapter opening checked; full text is closed, so the D3 attribution was not checked)
- [@fitch2012artificial] Fitch, W. T., & Friederici, A. D. (2012). Artificial grammar learning meets formal language theory: an overview. *Philosophical Transactions of the Royal Society B* 367(1598), 1933–1955. doi:10.1098/rstb.2012.0103. verified (verifier: Crossref, PubMed, OpenAlex abstract)
- [@fitch2014computational] Fitch, W. T. (2014). Toward a computational framework for cognitive biology: unifying approaches from cognitive neuroscience and comparative cognition. *Physics of Life Reviews* 11(3), 329–364. doi:10.1016/j.plrev.2014.04.005. verified (verifier: Crossref, OpenAlex abstract; quotations in finding 32 match; predictive-coding portions out of scope and not used)
- [@fitch2018biolinguistics] Fitch, W. T. (2018). Bio-linguistics: monkeys break through the syntax barrier. *Current Biology* 28(12), R695–R697. doi:10.1016/j.cub.2018.04.087. verified (verifier: Crossref, PubMed; dispatch, cited for its framing only)
- [@friederici2006brain] Friederici, A. D., Bahlmann, J., Heim, S., Schubotz, R. I., & Anwander, A. (2006). The brain differentiates human and non-human grammars: functional localization and structural connectivity. *PNAS* 103(7), 2458–2463. doi:10.1073/pnas.0509389103. verified (verifier: Crossref, PubMed, OpenAlex abstract; full text (PMC1413709) read in pass p90 following the note 02 verifier's check: the frontal operculum responded to violations of both grammars, so finding 26 was corrected and its fidelity set to partially)
- [@fujita2009prospect] Fujita, K. (2009). A prospect for evolutionary adequacy: Merge and the evolution and development of human language. *Biolinguistics* 3(2–3), 128–153. doi:10.5964/bioling.8721. verified (verifier: Crossref; full text checked: "core Merge" is introduced there as Merge in the narrow sense, set formation without labeling)
- [@girardbuttoz2025versatile] Girard-Buttoz, C., Neumann, C., Bortolato, T., Zaccarella, E., Friederici, A. D., Wittig, R. M., & Crockford, C. (2025). Versatile use of chimpanzee call combinations promotes meaning expansion. *Science Advances* 11(19), eadq2879. doi:10.1126/sciadv.adq2879. verified (verifier: Crossref, PubMed, OpenAlex abstract)
- [@gentner2006recursive] Gentner, T. Q., Fenn, K. M., Margoliash, D., & Nusbaum, H. C. (2006). Recursive syntactic pattern learning by songbirds. *Nature* 440(7088), 1204–1207. doi:10.1038/nature04675. verified (verifier: Crossref, PubMed; PMC2653278 full text checked: 9 of 11 birds, 303.44 ± 57.11 blocks to criterion, range 94–562, 100 trials per block)
- [@hauser2002faculty] Hauser, M. D., Chomsky, N., & Fitch, W. T. (2002). The faculty of language: what is it, who has it, and how did it evolve? *Science* 298(5598), 1569–1579. doi:10.1126/science.298.5598.1569. verified (verifier: Crossref, PubMed, OpenAlex abstract)
- [@hauser2002rule] Hauser, M. D., Weiss, D., & Marcus, G. (2002). Rule learning by cotton-top tamarins. *Cognition* 86(1), B15–B22. doi:10.1016/S0010-0277(02)00139-7. **RETRACTED** 2010 (retraction notice doi:10.1016/j.cognition.2010.08.013; confirmed in Crossref); cited only to flag the retraction (cross-ref 04). verified (verifier: Crossref, PubMed "Retracted Publication"; retraction notice Cognition 117(1), 106; the 2012 ORI findings, Federal Register 2012-21992, report fabricated data in its Figure 2)
- [@hochmann2008humans] Hochmann, J.-R., Azadpour, M., & Mehler, J. (2008). Do humans really learn A^nB^n artificial grammars from exemplars? *Cognitive Science* 32(6), 1021–1036. doi:10.1080/03640210801897849. verified (verifier: Crossref, PubMed, OpenAlex abstract)
- [@huybregts2024response] Huybregts, M. A. C., Beckers, G. J. L., Bolhuis, J. J., & Everaert, M. B. H. (2024). Response: Commentary: No evidence for language syntax in songbird vocalizations. *Frontiers in Ecology and Evolution* 12, 1474971. doi:10.3389/fevo.2024.1474971. verified (verifier: Crossref, OpenAlex; opening text checked, quotations match)
- [@jager2012formal] Jäger, G., & Rogers, J. (2012). Formal language theory: refining the Chomsky hierarchy. *Philosophical Transactions of the Royal Society B* 367(1598), 1956–1970. doi:10.1098/rstb.2012.0077. verified (verifier: Crossref, PubMed; PMC full text checked; finding 2 qualified)
- [@jiang2018production] Jiang, X., Long, T., Cao, W., Li, J., Dehaene, S., & Wang, L. (2018). Production of supra-regular spatial sequences by macaque monkeys. *Current Biology* 28(12), 1851–1859.e4. doi:10.1016/j.cub.2018.04.047. verified (verifier: Crossref, PubMed; PMC6606444 full text checked; finding 38 and the landmark row qualified; round 2, pass p91: trained lengths 2 and 3, untrained first length-4 test and later length-4 training added, see addendum S13). Seed author list corrected: the authors are Jiang, Long, Cao, Li, Dehaene and Wang, not "Jiang, Long, Zhou, Zhang, Wang, Dehaene & Wang"
- [@klinedinst2025compositionality] Klinedinst, N. (2025). Compositionality in human and animal communication. *Animal Cognition* 28, 90. doi:10.1007/s10071-025-02010-8. verified (verifier: Crossref, PubMed; PMC12589309 full text checked; finding 77 rewritten)
- [@lakretz2021recursive] Lakretz, Y., & Dehaene, S. (2021). Recursive processing of nested structures in monkeys? Two alternative accounts. PsyArXiv. doi:10.31234/osf.io/k8vws. **preprint**; verified (verifier: Crossref posted-content record, 14 October 2021; abstract checked; no peer-reviewed version found in Crossref or OpenAlex)
- [@lameira2024recursive] Lameira, A. R., Hardus, M. E., Ravignani, A., Raimondi, T., & Gamba, M. (2024). Recursive self-embedded vocal motifs in wild orangutans. *eLife* 12, RP88348. doi:10.7554/eLife.88348.3. verified (verifier: Crossref, OpenAlex abstract; full text checked: Tuanan, Central Kalimantan, Indonesian Borneo; version of record 22 January 2024)
- [@lefur2026nontrivial] Le Fur, A., Lemasson, A., Townsend, S. W., & Leroux, M. (2026). Non-trivial compositionality in chimpanzees: an experimental demonstration. bioRxiv. doi:10.64898/2026.10.05.756726. **preprint**; verified (verifier: Crossref posted-content record, bioRxiv API; posted 11 October 2026, version 1, not peer reviewed; abstract checked)
- [@leroux2020call] Leroux, M., & Townsend, S. W. (2020). Call combinations in great apes and the evolution of syntax. *Animal Behavior and Cognition* 7(2), 131–139. doi:10.26451/abc.07.02.07.2020. verified (verifier: Crossref; full text checked)
- [@leroux2023call] Leroux, M., Schel, A. M., Wilke, C., Chandia, B., Zuberbühler, K., Slocombe, K. E., & Townsend, S. W. (2023). Call combinations and compositional processing in wild chimpanzees. *Nature Communications* 14, 2225. doi:10.1038/s41467-023-37816-y. verified (verifier: Crossref, PubMed, OpenAlex abstract)
- [@liao2022recursive] Liao, D. A., Brecht, K. F., Johnston, M., & Nieder, A. (2022). Recursive sequence generation in crows. *Science Advances* 8(44), eabq3356. doi:10.1126/sciadv.abq3356. verified (verifier: Crossref, PubMed; PMC9629703 full text checked: two male carrion crows, 'on par with' 3- to 4-year-old children; three-pair lists were trained before testing, and transfer beyond the trained depth was not tested; finding 42, C4 and KQ3 Gaps qualified)
- [@lobina2011recursion] Lobina, D. J. (2011). Recursion and the competence/performance distinction in AGL tasks. *Language and Cognitive Processes* 26(10), 1563–1586. doi:10.1080/01690965.2011.560006. verified (verifier: Crossref, OpenAlex abstract; abstract says only 'some' of the four senses relate to Marr levels: finding 5 qualified)
- [@malassis2020baboons] Malassis, R., Dehaene, S., & Fagot, J. (2020). Baboons (*Papio papio*) process a context-free but not a context-sensitive grammar. *Scientific Reports* 10, 7381. doi:10.1038/s41598-020-64244-5. verified (verifier: Crossref, PubMed, OpenAlex abstract)
- [@martins2019language] Martins, P. T., & Boeckx, C. (2019). Language evolution and complexity considerations: the no half-Merge fallacy. *PLOS Biology* 17(11), e3000389. doi:10.1371/journal.pbio.3000389. verified (record in note 13, `13_internal_debates_p4.json`; cited here in the p90 addendum)
- [@miyagawa2013emergence] Miyagawa, S., Berwick, R. C., & Okanoya, K. (2013). The emergence of hierarchical structure in human language. *Frontiers in Psychology* 4, 71. doi:10.3389/fpsyg.2013.00071. verified (verifier: Crossref, OpenAlex abstract; PMC3577014 full text checked for the 'Integration Hypothesis' label)
- [@nitschke2026supraregular] Nitschke, R., Krapp, L. S., Cathcart, C., Gallot, Q., Bosshard, A. B., Burkart, J. M., Berthet, M., Townsend, S. W., Surbeck, M., Zuberbühler, K., & Bickel, B. (2026). Supra-regular recursion in primate vocal sequences. bioRxiv. doi:10.64898/2026.09.19.752870. **preprint**; verified (verifier: Crossref posted-content record, bioRxiv API: posted 21 September 2026, version 1, no published version; abstract checked; C7 qualified)
- [@ojima2014nonhierarchical] Ojima, S., & Okanoya, K. (2014). The non-hierarchical nature of the Chomsky hierarchy-driven artificial-grammar learning. *Biolinguistics* 8, 163–180. doi:10.5964/bioling.8997. verified (verifier: Crossref, OpenAlex abstract)
- [@ouattara2009campbellsa] Ouattara, K., Lemasson, A., & Zuberbühler, K. (2009). Campbell's monkeys concatenate vocalizations into context-specific call sequences. *PNAS* 106(51), 22026–22031. doi:10.1073/pnas.0908118106. verified (verifier: Crossref, OpenAlex abstract)
- [@ouattara2009campbellsb] Ouattara, K., Lemasson, A., & Zuberbühler, K. (2009). Campbell's monkeys use affixation to alter call meaning. *PLoS ONE* 4(11), e7808. doi:10.1371/journal.pone.0007808. verified (verifier: Crossref, OpenAlex abstract)
- [@palazzolo2025bounded] Palazzolo, G. (2025). A bounded hierarchy framework for the evolution of syntax. *Biology & Philosophy* 40(5), 26. doi:10.1007/s10539-025-09998-w. verified (verifier: Crossref, OpenAlex abstract)
- [@perani2011neural] Perani, D., Saccuman, M. C., Scifo, P., Anwander, A., Spada, D., Baldoli, C., Poloniato, A., Lohmann, G., & Friederici, A. D. (2011). Neural language networks at birth. *PNAS* 108(38), 16056–16061. doi:10.1073/pnas.1102991108. verified (record in note 02, `02_biolinguistics_merge_hierarchy_p4.json`; cited here in the p90 addendum)
- [@perruchet2005mastery] Perruchet, P., & Rey, A. (2005). Does the mastery of center-embedded linguistic structures distinguish humans from nonhuman primates? *Psychonomic Bulletin & Review* 12(2), 307–313. doi:10.3758/BF03196377. verified (verifier: Crossref, PubMed abstract)
- [@pinker2005faculty] Pinker, S., & Jackendoff, R. (2005). The faculty of language: what's special about it? *Cognition* 95(2), 201–236. doi:10.1016/j.cognition.2004.08.004. verified (verifier: Crossref, PubMed abstract)
- [@planton2021theory] Planton, S., van Kerkoerle, T., Abbih, L., Maheu, M., Meyniel, F., Sigman, M., Wang, L., Figueira, S., Romano, S., & Dehaene, S. (2021). A theory of memory for binary sequences: evidence for a mental compression algorithm in humans. *PLoS Computational Biology* 17(1), e1008598. doi:10.1371/journal.pcbi.1008598. verified (verifier: Crossref, OpenAlex abstract)
- [@poletiek2016baboons] Poletiek, F. H., Fitz, H., & Bocanegra, B. R. (2016). What baboons can (not) tell us about natural language grammars. *Cognition* 151, 108–112 (online 2015). doi:10.1016/j.cognition.2015.04.016. verified (verifier: Crossref, PubMed abstract; online 27 May 2015)
- [@rawski2021comment] Rawski, J., Idsardi, W. J., & Heinz, J. (2021). Comment on "Nonadjacent dependency processing in monkeys, apes, and humans". *Science Advances* 7(30), eabg0455. doi:10.1126/sciadv.abg0455. verified (verifier: Crossref, PubMed; PMC8294766 full text checked: the comment says phonological non-adjacent dependencies are a subset of syntactic ones and does not use the term 'subregular'; finding 24 and landmark row corrected)
- [@reboul2025testing] Reboul, A., Claidière, N., Dautriche, I., & Fagot, J. (2025). Testing semantic compositionality in baboons (*Papio papio*) through relearning and generalization. *PLoS ONE* 20(11), e0334726. doi:10.1371/journal.pone.0334726. verified (verifier: Crossref, OpenAlex abstract)
- [@rey2012centreembedded] Rey, A., Perruchet, P., & Fagot, J. (2012). Centre-embedded structures are a by-product of associative learning and working memory constraints: evidence from baboons (*Papio papio*). *Cognition* 123(1), 180–184. doi:10.1016/j.cognition.2011.12.005. verified (verifier: Crossref, PubMed abstract)
- [@rey2023associative] Rey, A., & Fagot, J. (2023). Associative learning accounts for recursive-structure generation in crows. *Learning & Behavior* 51(4), 347–348. doi:10.3758/s13420-022-00564-y. verified (verifier: Crossref, PubMed abstract; online 3 January 2023, December 2023 issue)
- [@rilling2008evolution] Rilling, J. K., Glasser, M. F., Preuss, T. M., Ma, X., Zhao, T., Hu, X., & Behrens, T. E. J. (2008). The evolution of the arcuate fasciculus revealed with comparative DTI. *Nature Neuroscience* 11(4), 426–428. doi:10.1038/nn2072. verified (verifier: Crossref, PubMed abstract)
- [@rizzi2016monkey] Rizzi, L. (2016). Monkey morpho-syntax and merge-based systems. *Theoretical Linguistics* 42(1–2), 139–145. doi:10.1515/tl-2016-0006. verified (verifier: Crossref; full text not accessible, content judged from title and Semantic Scholar summary; cited only as a commentary in the debate)
- [@sablemeyer2021sensitivity] Sablé-Meyer, M., Fagot, J., Caparos, S., van Kerkoerle, T., Amalric, M., & Dehaene, S. (2021). Sensitivity to geometric shape regularity in humans and baboons: a putative signature of human singularity. *PNAS* 118(16), e2023123118. doi:10.1073/pnas.2023123118. verified (verifier: Crossref, PubMed, OpenAlex abstract)
- [@schlenker2014monkey] Schlenker, P., Chemla, E., Arnold, K., Lemasson, A., Ouattara, K., Keenan, S., Stephan, C., Ryder, R., & Zuberbühler, K. (2014). Monkey semantics: two 'dialects' of Campbell's monkey alarm calls. *Linguistics and Philosophy* 37(6), 439–501. doi:10.1007/s10988-014-9155-7. verified (verifier: Crossref; abstract closed, content judged from Semantic Scholar summary)
- [@schlenker2016formala] Schlenker, P., Chemla, E., Schel, A. M., Fuller, J., Gautier, J.-P., Kuhn, J., Veselinović, D., Arnold, K., Cäsar, C., Keenan, S., Lemasson, A., Ouattara, K., Ryder, R., & Zuberbühler, K. (2016). Formal monkey linguistics. *Theoretical Linguistics* 42(1–2), 1–90. doi:10.1515/tl-2016-0001. verified (verifier: Crossref, all 14 authors; OpenAlex abstract)
- [@schlenker2016formalb] Schlenker, P., Chemla, E., Schel, A. M., Fuller, J., Gautier, J.-P., Kuhn, J., Veselinović, D., Arnold, K., Cäsar, C., Keenan, S., Lemasson, A., Ouattara, K., Ryder, R., & Zuberbühler, K. (2016). Formal monkey linguistics: the debate. *Theoretical Linguistics* 42(1–2), 173–201. doi:10.1515/tl-2016-0010. verified (verifier: Crossref, all 14 authors; OpenAlex abstract)
- [@schlenker2023abcd] Schlenker, P., Coye, C., Leroux, M., & Chemla, E. (2023). The ABC-D of animal linguistics: are syntax and compositionality for real? *Biological Reviews* 98(4), 1142–1159. doi:10.1111/brv.12944. verified (verifier: Crossref, OpenAlex abstract)
- [@schlenker2024minimal] Schlenker, P., Salis, A., Leroux, M., Coye, C., Rizzi, L., Steinert-Threlkeld, S., & Chemla, E. (2024). Minimal Compositionality versus Bird Implicatures: two theories of ABC-D sequences in Japanese tits. *Biological Reviews* 99(4), 1278–1297. doi:10.1111/brv.13068. verified (verifier: Crossref, OpenAlex abstract)
- [@spierings2016budgerigars] Spierings, M. J., & ten Cate, C. (2016). Budgerigars and zebra finches differ in how they generalize in an artificial grammar learning experiment. *PNAS* 113(27), E3977–E3984. doi:10.1073/pnas.1600483113. verified (verifier: Crossref, PubMed abstract)
- [@stobbe2012visual] Stobbe, N., Westphal-Fitch, G., Aust, U., & Fitch, W. T. (2012). Visual artificial grammar learning: comparative research on humans, kea (*Nestor notabilis*) and pigeons (*Columba livia*). *Philosophical Transactions of the Royal Society B* 367(1598), 1995–2006. doi:10.1098/rstb.2012.0096. verified (verifier: Crossref, OpenAlex abstract)
- [@studdertkennedy2017beginning] Studdert-Kennedy, M., & Terrace, H. (2017). In the beginning: a review of Robert C. Berwick and Noam Chomsky's *Why Only Us*. *Journal of Language Evolution* 2(2), 114–125. doi:10.1093/jole/lzx005. verified (verifier: PubMed, Crossref; PMC6715309 full text checked; Crossref carries only the main title, PubMed and PMC give the subtitle)
- [@suzuki2016experimental] Suzuki, T. N., Wheatcroft, D., & Griesser, M. (2016). Experimental evidence for compositional syntax in bird calls. *Nature Communications* 7, 10986. doi:10.1038/ncomms10986. verified (verifier: Crossref, OpenAlex abstract)
- [@suzuki2017wild] Suzuki, T. N., Wheatcroft, D., & Griesser, M. (2017). Wild birds use an ordering rule to decode novel call sequences. *Current Biology* 27(15), 2331–2336.e3. doi:10.1016/j.cub.2017.06.031. verified (verifier: Crossref, PubMed abstract)
- [@suzuki2018call] Suzuki, T. N., Wheatcroft, D., & Griesser, M. (2018). Call combinations in birds and the evolution of compositional syntax. *PLoS Biology* 16(8), e2006532. doi:10.1371/journal.pbio.2006532. verified (verifier: Crossref, OpenAlex abstract)
- [@suzuki2019animal] Suzuki, T. N., & Zuberbühler, K. (2019). Animal syntax. *Current Biology* 29(14), R669–R671. doi:10.1016/j.cub.2019.05.045. verified (verifier: Crossref, OpenAlex text; quotation in finding 64 matches)
- [@suzuki2020syntax] Suzuki, T. N., Wheatcroft, D., & Griesser, M. (2020). The syntax–semantics interface in animal vocal communication. *Philosophical Transactions of the Royal Society B* 375(1789), 20180405 (online 2019). doi:10.1098/rstb.2018.0405. verified (verifier: Crossref, PubMed abstract; PMC6895555 text checked for its phonological versus compositional syntax distinction)
- [@suzuki2022experimental] Suzuki, T. N., & Matsumoto, Y. K. (2022). Experimental evidence for core-Merge in the vocal communication system of a wild passerine. *Nature Communications* 13, 5605. doi:10.1038/s41467-022-33360-3. verified (verifier: Crossref, PubMed, OpenAlex abstract)
- [@suzuki2024commentary] Suzuki, T. N., & Matsumoto, Y. K. (2024). Commentary: No evidence for language syntax in songbird vocalizations. *Frontiers in Ecology and Evolution* 12, 1430848. doi:10.3389/fevo.2024.1430848. verified (verifier: Crossref; Frontiers full text checked: received 10 May 2024, published 23 July 2024; 'misunderstanding of the definition of core-Merge' confirmed)
- [@suzuki2024evidence] Suzuki, T. N., & Matsumoto, Y. K. (2024). Evidence for avian core-Merge is indisputable: a reply to Beckers et al. (2024). EcoEvoRxiv. doi:10.32942/X24C8P. **preprint**; verified (verifier: Crossref posted-content record, EcoEvoRxiv landing page: posted 13 May 2024, version 1, not peer reviewed; its abstract is identical to suzuki2024commentary, so it is the preprint of that reply, not a further reply to huybregts2024response; finding 75 corrected)
- [@tencate2012revisiting] ten Cate, C., & Okanoya, K. (2012). Revisiting the syntactic abilities of non-human animals: natural vocalizations and artificial grammar learning. *Philosophical Transactions of the Royal Society B* 367(1598), 1984–1994. doi:10.1098/rstb.2012.0055. verified (verifier: Crossref, OpenAlex abstract)
- [@tencate2017assessing] ten Cate, C. (2017). Assessing the uniqueness of language: animal grammatical abilities take center stage. *Psychonomic Bulletin & Review* 24(1), 91–96 (online 2016). doi:10.3758/s13423-016-1091-9. verified (verifier: Crossref, OpenAlex abstract; online 1 July 2016)
- [@townsend2018compositionality] Townsend, S. W., Engesser, S., Stoll, S., Zuberbühler, K., & Bickel, B. (2018). Compositionality in animals and humans. *PLoS Biology* 16(8), e2006425. doi:10.1371/journal.pbio.2006425. verified (verifier: Crossref, OpenAlex abstract)
- [@vanheijningen2009simple] van Heijningen, C. A. A., de Visser, J., Zuidema, W., & ten Cate, C. (2009). Simple rules can explain discrimination of putative recursive syntactic structures by a songbird species. *PNAS* 106(48), 20538–20543. doi:10.1073/pnas.0908113106. verified (verifier: Crossref, OpenAlex abstract)
- [@wang2015representation] Wang, L., Uhrig, L., Jarraya, B., & Dehaene, S. (2015). Representation of numerical and sequential patterns in macaque and human brains. *Current Biology* 25(15), 1966–1974. doi:10.1016/j.cub.2015.06.035. verified (verifier: Crossref, PubMed abstract)
- [@wartel2026structure] Wartel, A., Lind, J., Lundin Kleberg, J., Tennie, C., Jonsson, M., Jon-And, A., & Ekström, A. G. (2026). Structure without semantics: no evidence for bonobo compositionality in Berthet et al. (2025). *PeerJ* 14, e21651. doi:10.7717/peerj.21651. verified (verifier: Crossref, PubMed abstract; online 21 August 2026; Crossref and PubMed index the third author as Kleberg, Johan Lundin)
- [@watson2020nonadjacent] Watson, S. K., Burkart, J. M., Schapiro, S. J., Lambeth, S. P., Mueller, J. L., & Townsend, S. W. (2020). Nonadjacent dependency processing in monkeys, apes, and humans. *Science Advances* 6(43), eabb0725. doi:10.1126/sciadv.abb0725. verified (verifier: Crossref, OpenAlex abstract)
- [@watson2021reply] Watson, S. K., Burkart, J. M., Schapiro, S. J., Lambeth, S. P., Mueller, J. L., & Townsend, S. W. (2021). Reply to comment on "Nonadjacent dependency processing in monkeys, apes, and humans". *Science Advances* 7(30), eabj1517. doi:10.1126/sciadv.abj1517. verified (verifier: Crossref, OpenAlex abstract)
- [@watumull2014recursion] Watumull, J., Hauser, M. D., Roberts, I. G., & Hornstein, N. (2014). On recursion. *Frontiers in Psychology* 4, 1017. doi:10.3389/fpsyg.2013.01017. verified (verifier: Crossref, OpenAlex abstract; Frontiers full text checked; published 8 January 2014 in volume 4 (2013))
- [@wilson2017conserved] Wilson, B., Marslen-Wilson, W. D., & Petkov, C. I. (2017). Conserved sequence processing in primate frontal cortex. *Trends in Neurosciences* 40(2), 72–82. doi:10.1016/j.tins.2016.11.004. verified (verifier: Crossref, OpenAlex abstract)
- [@wolverton2024syntax] Wolverton, H., & Anderson, R. C. (2024). Syntax in animal communication: its study in songbirds and other taxa. *Journal of Avian Biology* 2024(11–12), e03258. doi:10.1111/jav.03258. verified (verifier: Crossref, OpenAlex abstract)
- [@zhang2022working] Zhang, H., Zhen, Y., Yu, S., Long, T., Zhang, B., Jiang, X., Li, J., Fang, W., Sigman, M., Dehaene, S., & Wang, L. (2022). Working memory for spatial sequences: developmental and evolutionary factors in encoding ordinal and relational structures. *Journal of Neuroscience* 42(5), 850–864 (online 2021). doi:10.1523/JNEUROSCI.0603-21.2021. verified (verifier: Crossref, OpenAlex abstract)
- [@zuberbuhler2020syntax] Zuberbühler, K. (2020). Syntax and compositionality in animal communication. *Philosophical Transactions of the Royal Society B* 375(1789), 20190062 (online 2019). doi:10.1098/rstb.2019.0062. verified (verifier: Crossref, OpenAlex abstract)

### Seed-list corrections

- Jiang et al. 2018: the seed gives the authors as "Jiang, Long, Zhou, Zhang, Wang, Dehaene
  & Wang". Crossref and PubMed give Jiang, X., Long, T., Cao, W., Li, J., Dehaene, S., &
  Wang, L.
- Suzuki, Wheatcroft & Griesser "2018/2020": two distinct papers. The 2018 paper is the
  *PLoS Biology* reply "Call combinations in birds and the evolution of compositional
  syntax". The 2020 paper is the *Phil. Trans. R. Soc. B* article "The syntax–semantics
  interface in animal vocal communication" (volume 375, online 2019).
- Beckers, Berwick, Okanoya & Bolhuis 2017: *Neuroscience & Biobehavioral Reviews* 81(Pt
  B), 238–246, online December 2016.
- Schlenker et al. 2016 "Formal monkey linguistics": the seed's full author list of 14
  (including Cäsar, Keenan, Lemasson, Ouattara, Ryder and Zuberbühler) matches the OpenAlex
  record and, as of the verifier's check, the Crossref record, which now lists all 14
  authors.
- All other seeds were confirmed as stated.
