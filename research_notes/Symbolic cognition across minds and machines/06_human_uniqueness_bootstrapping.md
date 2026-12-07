---
id: "06"
slug: human_uniqueness_bootstrapping
title: "Uniquely human cognition: combining core systems via language, recursion, and conceptual bootstrapping"
cluster: A
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, web fetch, PubMed, Crossref, OpenAlex]
queries:
  - "Carey bootstrapping origin of concepts Daedalus"
  - "Wynn give-a-number knower levels cardinal principle"
  - "Le Corre Carey one two three four nothing more"
  - "successor function acquisition Cheung Rubenson Barner"
  - "Piraha Munduruku exact number language Gordon Pica Frank"
  - "Tsimane exact number verbal count range"
  - "homesigners number without a language model"
  - "indigenous Australian children numerical thought without words"
  - "Hermer-Vazquez verbal shadowing reorientation"
  - "Ratliff Newcombe dual task reorientation larger room"
  - "Nicaraguan Sign Language spatial cognition cohort"
  - "Carruthers cognitive functions of language BBS"
  - "Dehaene symbols and mental programs human singularity"
  - "language of geometry minimum description length octagon"
  - "geometric regularity humans baboons"
  - "agrammatic but numerate; algebra severe aphasia"
  - "Monti deductive inference language-independent network"
  - "Fedorenko Piantadosi Gibson language tool for communication rebuttal"
  - "Kean Fedorenko formal logical reasoning language of thought not natural language"
  - "second-order false belief recursive mindreading levels"
  - "complement syntax false belief training deaf children"
  - "recursive mindreading exception Wilson Apperly"
  - "ManyBabies 2 anticipatory looking epistemic state"
  - "great apes false belief anticipatory looking replication"
  - "counterfactual reasoning nearest possible world children"
  - "preparatory responses two mutually exclusive possibilities apes children"
  - "disjunctive syllogism infants toddlers modal concepts"
  - "Hauser possibility of impossible cultures humaniqueness"
  - "Penn Holyoak Povinelli Darwin's mistake"
  - "p90 (2026-12-07): Crossref and OpenAlex (including the OpenAlex TLS source) for Fodor 'Woof, woof' Times Literary Supplement 2010"
  - "p90: web searches for the TLS 8 October 2010 issue, the TLS site, Exact Editions, PhilPapers and archive.org"
  - "p90: Crossref-deposited reference lists of Carey 2015, Rips et al. 2013, Beck 2017 and De Benedetto and Poth 2024"
  - "p90: Carey 2015 Disputatio full text; SEP 'Language of Thought Hypothesis' and 'Concepts' entries"
related_topics: ["01", "02", "04", "05", "07", "08", "10", "13"]
---

# Uniquely human cognition: combining core systems via language, recursion, and conceptual bootstrapping

## Scope

This note covers the claim that humans, unlike other animals, combine the outputs of
separately evolved, domain-specific core systems (object individuation, approximate
number, geometry, agents) into an open-ended, cross-domain symbolic system, and asks
which ingredient does the combining: (i) Quinian conceptual bootstrapping
(Carey); (ii) natural language as the combinatorial medium across core domains
(Spelke, Carruthers); (iii) domain-general recursive "mental programs" or multiple
languages of thought (Dehaene and colleagues); (iv) a language-independent Language of
Thought (Fodor, Gallistel). It reviews the human-specific capacities that the
combination is supposed to explain: exact natural number, flexible spatial conjunction,
recursive theory of mind, counterfactual and modal reasoning, and symbolic deduction.
It also reviews the dissociation evidence that complex thought survives severe loss of
language, which bears on whether the LoT is natural language.

Left to other subtopics (cross-referenced by id only): the core systems themselves in
infants (05) and animals (03, 04); Merge and the neurobiology of hierarchical syntax
(02); animal sequence and recursion experiments in detail (07); neural implementation of
variable binding and symbolic-connectionist models such as LISA/DORA (08); LLM-specific
evidence on formal versus functional competence (10); and the massive modularity versus
domain-general workspace debate in general form (13).

Framing note (charter §4.1). Several sources used here pair a structural claim with a
probabilistic inference model (Piantadosi et al. 2012; Ferrigno et al. 2020) or compare
human data with statistical or deep-network models (Planton et al. 2021; Sablé-Meyer et
al. 2021, 2025). Only the representational and behavioural evidence is reported; the
inference framing is out of scope, and the network models appear only as the targets
that symbolic models outperform.

## Key findings

Findings are grouped under the seven key questions of the brief. Each group ends with a
takeaway, inferences (clearly marked as this note's own reasoning) and gaps.

### KQ1. Quinian bootstrapping of the natural numbers

**Takeaway.** Children learn the count list as an uninterpreted placeholder, assign exact
meanings to "one" to "three" or "four" one at a time over many months, and then induce
the cardinal principle. Carey's Quinian bootstrapping explains this as the construction
of a representational system (the integers) more expressive than its inputs (parallel
individuation, set-based quantification, approximate magnitudes). The cross-cultural and
homesign evidence shows that without a verbal count list, exact representation of sets
above three or four fails. But the successor function is mastered years after the
cardinal-principle transition, and nativist critics argue that bootstrapping presupposes
the very concepts it claims to build.

1. In the Give-a-Number task, children who can recite the count list learn the exact
   meaning of "one", then "two", then "three" (the "subset-knower" levels) before they
   grasp that the last word of a count denotes the cardinality of the set
   ("cardinal-principle" or CP-knowers). [Marr:A] [Evidence:developmental]
   [@wynn1990children; @wynn1992children]
2. Subset-knowers' failures are not performance limits masking innate counting
   principles: the knower-level progression recurs across tasks, which argues against a
   competence-performance account of early counting. [Marr:A] [Evidence:developmental]
   [@lecorre2006revisiting]
3. Before the CP transition, "one" to "four" are mapped onto small-set representations
   ("enriched parallel individuation", that is, parallel individuation plus set-based
   quantification). Numerals above "four" are mapped onto approximate magnitudes only
   about six months after children become CP-knowers, and estimates of 1 to 4 show no
   scalar variability; approximate magnitudes play no role in the acquisition itself.
   [Marr:A] [Evidence:developmental] [@lecorre2007one]
4. Only CP-knowers understand the unit of change: adding exactly one object means moving
   forward exactly one word in the count list. Subset-knowers do not, even when they
   answer "how many" with the last count word. [Marr:A] [Evidence:developmental]
   [@sarnecka2008counting]
5. Three-year-olds who can recite to ten but comprehend only "one" or "two" judge that a
   set labelled "eight" keeps that label if unchanged, but fail to judge that "eight"
   ceases to apply when one item is added, or that eight is more than four. Numerals
   beyond their knower level are not yet representations of exact quantities. [Marr:A]
   [Evidence:developmental] [@condry2008development]
6. Carey's proposal: Quinian bootstrapping uses an explicit symbol system (the ordered
   count list) as a placeholder structure, fills its first positions with meanings from
   parallel individuation and set-based quantification, and then, by analogical and
   inductive mapping, links "next word in the list" to "one more individual". The result
   is a system of representation more powerful than, and partly incommensurable with,
   its inputs; this is a mechanism for genuine conceptual discontinuity.
   [Marr:C/A] [Evidence:theoretical] [@carey2004bootstrapping; @carey2009origin;
   @carey2011precis]
7. Grammar shapes the first steps. Children learning languages with singular/plural
   marking (English, Russian) and those without it (Japanese) differ in their early
   number-word meanings [@sarnecka2007grammatical]. Children learning languages with dual
   morphology (Slovenian, Saudi Arabic) are disproportionately often "two"-knowers, and
   Slovenian children learn "two" faster than English learners even though they count
   less well [@almoammer2013grammatical]. [Marr:A] [Evidence:developmental]
8. Tsimane' children in Bolivia pass through the same knower-level stages as children in
   industrialised countries, but much later: the order of stages, not their timing, looks
   like a fixed property of number-concept acquisition. [Marr:A]
   [Evidence:developmental] [@piantadosi2014children]
9. The successor function is acquired late. Many CP-knowers do not know which of two
   count words denotes the larger quantity, or that successive count words differ by
   one, especially for larger numbers [@davidson2012learning]. Children generalise the
   successor function to all numbers in their list, and judge that every number has a
   successor, only at about 5.5 to 6 years, roughly two years after becoming CP-knowers
   [@cheung2017infinity]. In five languages, mastery of the count list's productive,
   recursive morphology predicts successor-function knowledge within almost every
   language, and children learning opaque count lists (Hindi, Gujarati) show lower
   counting proficiency and successor-task performance [@schneider2020children]
   [corrected by verifier]. [Marr:A]
   [Evidence:developmental]
10. Carey and Barner now describe two phases: small number words are learned by
    association with small sets; larger ones by mastering the logic of exact counting
    algorithms, which implement the successor function and Hume's principle (one-to-one
    correspondence guarantees exact equality). Approximate number representations play
    no foundational role in either phase. [Marr:C/A] [Evidence:review]
    [@carey2019ontogenetic]
11. Without a counting system, exact large number fails. Pirahã speakers ("one-two-many")
    performed poorly on matching tasks above three, with a constant coefficient of
    variation that suggests analog estimation [@gordon2004numerical]. Mundurukú speakers,
    who lack number words above five, compare and add large approximate numerosities
    normally but fail exact arithmetic above four or five [@pica2004exact].
    [Marr:A] [Evidence:behavioural]
12. Retesting found that Pirahã has no word even for exact "one". Pirahã speakers matched
    large sets exactly when the objects remained visible (one-to-one matching), but
    failed when the task required memory. Number words thus work as a "cognitive
    technology" for holding cardinality across time, space and modality
    [@frank2008number]. A later retest found failures above three even without recall or
    transposition, so this point is contested [@everett2012quantity]. [Marr:A]
    [Evidence:behavioural]
13. English speakers placed under verbal (but not matched non-verbal) interference show
    Pirahã-like analog estimation on exact matching tasks; the effect arises mainly at
    encoding. Number words are used online to encode, store and manipulate exact
    quantities. [Marr:A] [Evidence:behavioural] [@frank2012verbal]
14. Within a single population (Tsimane' adults, N = 30) whose knowledge of number words
    varies across individuals, the point at which each person switched from exact to
    approximate matching was bounded by that person's verbal count range. This is the
    cleanest within-culture evidence that large exact number concepts depend on a verbal
    count list. [Marr:A] [Evidence:behavioural] [@pitt2022exact]
15. Deaf Nicaraguan homesigners, who live in a numerate culture but lack a conventional
    language model, gesture about number but do not consistently extend the correct
    number of fingers, or match sets exactly, above three. [Marr:A] [Evidence:behavioural]
    [@spaepen2011number]
16. Alternative origins proposed within the symbolic camp: (a) an innate generative basis
    (the concept of exactly ONE, exact equality and a successor operation)
    [@leslie2008generative]; (b) exact equality and the successor function as distinct
    prerequisites that Mundurukú adults and Western 3- to 4-year-olds may lack
    [@izard2008exact]; (c) natural number discovered when the child learns the
    compositional semantics of language, that is nouns, number words and the rules that
    compose quantified noun phrases, rather than through counting [@spelke2017core]; (d) a
    shared language of thought for geometry and arithmetic whose primitives (repetition,
    concatenation, recursive embedding) generate exact integers by recursive addition and
    multiplication, with minimum description length (MDL) predicting ease of manipulation
    [@dehaene2025origins]. [Marr:C/A] [Evidence:theoretical]
17. A formal model treats the CP transition as acquiring a recursive function stated in a
    LoT whose primitives include set operations, logical operators and a "next word in
    the list" operation; subset-knower stages fall out of the model. (The model's
    inference engine is probabilistic and out of scope here; only the representational
    claim, that CP knowledge is a recursive program over LoT primitives, is reported.)
    [Marr:A] [Evidence:computational] [@piantadosi2012bootstrapping]
18. Methodological caveat: Give-a-Number has high test-retest reliability overall, but
    very low reliability for some knower levels. [Evidence:developmental]
    [@marchand2022assessing]

**Inferences.**
- The developmental data support a two-step story better than a single "CP induction":
  (i) a mapping of a learned symbol list onto pre-linguistic small-set representations,
  then (ii) a later grasp of the list's generative, recursive rule, which carries the
  successor function. Step (ii) is where recursion enters; findings 9 and 14 suggest
  that it is the recursive, productive structure of the count list, not number words as
  such, that does the bootstrapping work.
- If Dehaene, Sablé-Meyer and Ciccione (finding 16d) are right, the recursive generator
  is an internal LoT shared with geometry, and the count list is one externalisation of
  it. That would move the locus of human uniqueness from language to a domain-general
  recursive code. The current evidence does not decide between the two.

**Gaps.** No study has yet tested whether CP-knowers who lack the successor function
(finding 9) can nevertheless represent exact large sets nonverbally. The exact ages in
Wynn's original reports were not checked against full text.

### KQ2. Language as the combinatorial glue across core domains

**Takeaway.** Spelke and Carruthers propose that natural language composes
representations that the core systems cannot combine on their own, the standard case
being "left of the blue wall" in disoriented search. The developmental and emerging-sign
-language evidence (training studies, Nicaraguan Sign Language cohorts, feature binding)
supports a role for language in constructing such conjunctions. The adult online claim
(verbal shadowing) has replicated poorly in larger spaces and was matched by spatial
shadowing, so it is contested.

19. Disoriented young children (about 18 to 24 months old) search by the geometry of a
    rectangular room and ignore a distinctive landmark wall, as rats do; adults conjoin
    geometry and landmark. [Marr:A] [Evidence:developmental] [@hermer1994geometric]
    (cross-ref 03, 05)
20. Adults who verbally shadow continuous speech reorient like children and rats, while
    adults who shadow a rhythm reorient normally. Shadowing adults remember both the
    landmark and the geometry but fail to conjoin them. Hermer-Vazquez et al. conclude
    that flexible spatial memory requires rapidly combining diverse information into
    unitary representations, and that this depends on natural language. [Marr:A]
    [Evidence:behavioural] [@hermervazquez1999sources]
21. In children, flexible combination of geometric and landmark information has been
    linked to production of spatial language (left/right) rather than to other measured
    abilities. [Marr:A] [Evidence:developmental] [@hermervazquez2001language]
22. Spelke's thesis: humans are "smart" because natural language, a combinatorial system,
    composes the outputs of separate core systems into new representations (for example
    "the toy is left of the blue wall"); core knowledge plus compositional language
    yields uniquely human concepts [@spelke2003makes]. Her later book frames core
    knowledge as the input to composition [@spelke2022babies]. [Marr:C]
    [Evidence:theoretical]
23. Carruthers: language is neither conceptually necessary for all thought nor the medium
    of all conceptual thinking. Its distinctive role is as the medium of non-domain-
    specific thinking: sentences of natural language (at the level of logical form)
    integrate the outputs of domain-specific "quasimodules". He cites the reorientation
    evidence (finding 20) as support. [Marr:C/A] [Evidence:theoretical]
    [@carruthers2002cognitive]
24. Four-year-olds' use of a landmark wall in disoriented search is "dramatically
    enhanced" by task-relevant language, whether spatial ("I'm hiding the sticker at the
    red wall") or non-spatial ("The red wall can help you"), but not by an attention-only
    phrase ("Look at this pretty red wall"). Language helps children treat the landmark
    as relevant for encoding location. [Marr:A] [Evidence:developmental]
    [@shusterman2011cognitive]
25. Two cohorts of deaf Nicaraguan signers learned an emerging sign language at the same
    age but ten years apart. The second cohort, who learned a richer form, used spatial
    language more consistently and outperformed the first cohort in disoriented search
    and in search of rotated arrays. Consistent left-right marking correlated with search
    under disorientation; consistent marking of ground information correlated with search
    in rotated arrays. [Marr:A] [Evidence:behavioural] [@pyers2010evidence]
26. Four-year-olds fail to keep colour-location conjunctions (they choose the mirror
    image). Directional sentences ("the red is on the left") fix this; non-linguistic
    cues (flashing, pointing) and non-directional sentences ("the red is touching the
    green") do not. Language can bind a filler (colour) to a role (left/right)
    across a delay. [Marr:A] [Evidence:developmental] [@dessalegn2008more]
27. Gentner's structure-mapping programme: possessing a symbol system is crucial to the
    full expression of analogical ability [@gentner2010bootstrapping]. Relational
    language (for example "top, middle, bottom") improves preschoolers' relational
    mapping [@loewenstein2005relational], and relational labels help children succeed on a
    classic analogy task [@christie2014language]. [Marr:A]
    [Evidence:developmental]
28. Challenge (replication). Children use the landmark in a larger room but not in a small
    one [@learmonth2002children]. The original verbal-shadowing effect is obtained with
    incidental learning but not with explicit instructions; a spatial secondary task
    impedes feature use at least as much as verbal shadowing; and neither impedes it in a
    room larger than Hermer-Vazquez et al.'s [@ratliff2008language] [corrected by
    verifier]. In a large square room, verbal shadowing
    did not disrupt landmark use but spatial shadowing did [@hupbach2007spatial]. Four
    brief practice trials suffice for 4- and 5-year-olds to use landmarks
    [@twyman2007penetrating]. A cross-species review finds that the evidence supports some
    aspects of the geometric-module proposal but casts doubt on others, and proposes a
    modified concept of modularity [@cheng2005geometric] [corrected by verifier]. [Marr:A]
    [Evidence:behavioural]

**Inferences.**
- The evidence separates two claims. The *online* claim, that adults need language
  in real time to conjoin geometry and features, is weakly supported (finding 28). The
  *developmental* claim, that acquiring certain linguistic structures (left/right terms,
  directional predicates, relational labels) creates or stabilises cross-domain
  conjunctions, is supported by cohort, training and individual-difference data (findings
  24 to 27).
- Findings 24 to 26 are, in charter terms, about role-filler binding: language supplies a
  structured format (predicate plus arguments) into which core-system outputs can be
  slotted. This is consistent with Spelke's composition thesis, but also with a weaker
  view on which language trains attention to dimensions that a pre-existing LoT can
  already bind.

**Gaps.** I found no recent preregistered, large-sample replication of the adult verbal
shadowing effect (finding 20). The 2001 Hermer-Vazquez et al. paper was checked against
its title only.

### KQ3. Domain-general recursive mental programs

**Takeaway.** Dehaene and colleagues argue that human singularity lies in multiple
internal languages of thought, not in natural language. Each discretises a domain with a
small set of symbols and composes them recursively into "mental programs"; the
psychological complexity of a stimulus tracks its minimum description length (MDL) in
such a language. Behavioural, MEG and fMRI data in geometry and sequences support the
proposal, and the comparative data (baboons, macaques) point to a human-specific
symbolic mode. Monkeys and crows can, however, produce centre-embedded sequences after
training, so recursion itself is not uniquely human (cross-ref 07).

29. Dehaene et al. propose five levels of sequence coding: transitions and timing,
    chunking, ordinal knowledge, algebraic patterns, and nested tree structures. Tree
    structures require a recursive neural code, not yet identified by electrophysiology
    and possibly unique to humans, which may explain the singularity of human language
    and cognition. [Marr:C/A] [Evidence:review] [@dehaene2015neural]
30. In the "language of geometry" paradigm, people predict the next location in sequences
    on an octagon. French adults, French preschoolers and Mundurukú adults (with a
    restricted geometric lexicon and little schooling) spontaneously detect primitives of
    rotation and symmetry, combine them into hierarchical expressions, and find sequences
    harder in proportion to the complexity of their shortest expression. [Marr:A]
    [Evidence:behavioural] [@amalric2017language]
31. Memory for binary auditory and visual sequences (subjective complexity and
    violation detection, five experiments) is predicted by the length of the shortest
    formula in a recursive language of repetitions and alternations. Adding this measure
    to a transition-probability model sharply reduces the variance that the
    transition-probability model explains, and it fits better than six alternative models
    of sequence encoding. [Marr:A] [Evidence:behavioural]
    [@planton2021theory]
32. MEG decoding of spatial sequences shows that each location is represented and
    upcoming locations are anticipated. Lower-MDL sequences produce fewer errors and
    more anticipation, and neural codes specific to the numerical and geometric
    primitives of the proposed language are detectable alone and within sequences.
    [Marr:A/I; link: decoding of primitive-specific codes] [Evidence:neurophysiological]
    [@alroumi2021mental]
33. In an intruder task with quadrilaterals, every human group tested (French adults,
    French kindergartners, uneducated Himba adults) shows a geometric regularity effect:
    the intruder is easier to detect when the base shape is regular (right angles,
    parallelism, symmetry). Baboons show no such effect even after extensive training. A
    symbolic model based on exact Euclidean properties fits human behaviour; convolutional
    networks fit baboon behaviour but fail to capture the human effect. [Marr:A]
    [Evidence:comparative] [@sablemeyer2021sensitivity]
34. A Logo-like language of thought for line drawings (discrete numbers plus continuous
    integration, combined by repetition, concatenation and embedding) generates the
    simplest shapes found across cultures as its shortest programs. Shape memory and
    processing are predicted by MDL, and complexity is additive for repeated,
    concatenated and embedded shapes, as predicted. [Marr:A] [Evidence:behavioural]
    [@sablemeyer2022language]
35. (*eLife*, 2026; version of record of a 2025 reviewed preprint.) In fMRI of adults and 6-year-olds and MEG of adults,
    geometric shapes, relative to other visual categories, under-activate ventral visual
    cortex and over-activate intraparietal and inferior temporal regions that are also
    involved in mathematics; activation there is modulated by geometric regularity.
    Convolutional networks capture early visual responses but not later dorsal parietal
    and prefrontal signals, which are captured by discrete geometric features "or by
    bigger deep-learning models of vision". [Marr:A/I] [Evidence:neuroimaging]
    [@sablemeyer2025geometric]
36. Synthesis, offered as a hypothesis: Dehaene et al. propose that humans possess
    multiple internal languages of thought, akin to computer
    languages, for mathematics, music, shape and so on, implemented in cortical circuits
    distinct from the classical language areas. Each is characterised by (i)
    discretisation of a domain with a small set of symbols and (ii) recursive composition
    into mental programs encoding nested repetitions with variations. In the tasks they
    review, non-human primate data are captured by simpler non-symbolic models.
    [Marr:C/A/I] [Evidence:review] [@dehaene2022symbols] [corrected by verifier]
37. In untrained macaques and humans (fMRI), both species represent the number of tones
    in intraparietal and dorsal premotor cortex and tone-repetition patterns in ventral
    prefrontal cortex and basal ganglia. Only humans show joint sensitivity to number and
    pattern, in bilateral inferior frontal and superior temporal regions that overlap
    left-hemisphere language areas. [Marr:I] [Evidence:neuroimaging]
    [@wang2015representation]
38. Abstract, amodal codes for sequence patterns (AABB, ABAB) appear in inferior frontal,
    intraparietal and temporal cortex across four presentation formats. Within language
    areas only the inferior frontal gyrus responds to pattern violations, while all
    math-responsive regions do. Most of these regions also respond whenever modality or
    cue changes, suggesting a general sensitivity to violations; the authors conclude
    that the representation is distributed, with a core set of abstract amodal regions,
    particularly the IFG [corrected by verifier]. [Marr:I] [Evidence:neuroimaging]
    [@planton2021cerebral]
39. Comparative limits (detail in 07). Macaques can be trained to produce
    centre-embedded ("supra-regular") spatial sequences and generalise them, but children
    learn the grammars much faster using a chunking strategy [@jiang2018production].
    Children, U.S. adults and Tsimane' adults spontaneously induce centre-embedded
    structure from ambiguous training, whereas monkeys do so only with additional
    exposure; the authors conclude that the capacity is robust in humans but not unique
    to them [@ferrigno2020recursive]. Crows transfer centre-embedding to novel bracket
    pairs at a level comparable to children [@liao2022recursive]. [Marr:A]
    [Evidence:comparative]

**Inferences.**
- The mental-program evidence moves the "glue" from natural language to an internal
  recursive code that natural language shares but does not own: the cortical substrates
  for geometric and mathematical programs (findings 35, 36, 38) overlap the math network
  more than the language network.
- The comparative results (findings 33, 37, 39) suggest a difference in the *ease and
  spontaneity* with which humans adopt symbolic, compressive encodings, not an absolute
  absence of recursion in other species. This fits Penn et al.'s "degree of
  approximation" to a physical symbol system (finding 67) better than an all-or-none
  recursion criterion.

**Gaps.** No study compared baboons or macaques on the octagon or binary-sequence MDL
paradigms with matched training; the 2025 eLife study is not yet a final version of
record.

### KQ4. Thought without language: does complex thought survive loss of language?

**Takeaway.** Severe agrammatic and global aphasia can leave intact recursive arithmetic,
algebra, first- and second-order false-belief reasoning, causal reasoning, non-verbal
communicative intention, and formal logical reasoning. Neuroimaging finds that deduction,
algebra and advanced mathematics engage networks disjoint from the language network.
This favours a language-independent LoT (Fodor, Gallistel, Dehaene) over the thesis that
mature thought is formatted in natural-language syntax. It does not settle Chomsky's
thesis, which concerns an internal generative procedure rather than the
perisylvian network that processes linguistic input and output. Lesion data on
relational reasoning (Raven's matrices) remain a partial counterexample.

40. A man (SA) with agrammatic aphasia so severe that he showed no explicit access to
    language propositions in any modality nonetheless performed simple causal reasoning
    and theory-of-mind (ToM) tasks [@varley2000evidence]; a second patient (MR)
    replicated this with a picture ToM task despite impaired executive function
    [@varley2001severe]. Patient PH, whose impairment extended to embedded complement
    clauses, performed almost perfectly on first-order false-belief tasks and on a novel
    non-verbal second-order false-belief task [@apperly2006intact]. [Marr:A/I; link:
    lesion-behaviour dissociation] [Evidence:lesion]
41. Three men with large left perisylvian lesions and severe grammatical impairment kept
    all basic computational procedures and solved problems that require recursion and
    structure-dependent operations, such as bracketed expressions
    [@varley2005agrammatic]. A man (SO) with severe aphasia judged the equivalence of,
    transformed and simplified algebraic expressions, with similar success for numeric
    and abstract symbols (for example 8-(3-5)+3 versus b-(a-c)+a)
    [@klessinger2007algebra]. [Marr:A/I] [Evidence:lesion]
42. Four patients with severe global or agrammatic aphasia engaged in recipient design
    and intention recognition in a non-verbal communication game
    [@willems2011communicating]. A review of the aphasia evidence concludes that ToM
    reasoning is independent of grammar [@siegal2006aphasia]. A broader review notes
    that reduced language resources can disrupt some non-verbal performance, but finds a
    substantial and growing body of evidence for autonomy between language and
    reasoning, including residual reasoning in severe aphasia [@varley2014reason]
    [corrected by verifier].
    [Marr:A] [Evidence:lesion]
43. Deductive inference (arguments varying in deductive but not linguistic complexity)
    recruits a network disjoint from language regions: "core" deduction regions in left
    rostral (BA 10p) and medial (BA 8) prefrontal cortex and "support" regions in
    frontoparietal cortex [@monti2007functional]. Inferences from sentential connectives
    recruit the core deduction regions, whereas linguistic inferences from syntactic
    transformations recruit perisylvian language regions [@monti2009boundaries]. The
    syntax-like operations of algebra recruit bilateral parietal regions, not language
    regions, in a double dissociation [@monti2012thought]. The core regions track
    deductive but not non-deductive load [@coetzee2018core]. Continuous theta-burst
    inhibition of left BA44 impaired a linguistic-reasoning task but not deduction; an
    inhibitory effect of left medial BA8 on deduction was not significant
    [@coetzee2022dissociating]. [Marr:I] [Evidence:neuroimaging]
44. In professional mathematicians, statements in algebra, analysis, topology and
    geometry activate a bilateral frontal, intraparietal and ventrolateral temporal
    network that spares language areas and general-knowledge semantics, and overlaps
    sites responsive to numbers and formulas in non-mathematicians
    [@amalric2016origins]. Language areas are engaged only by parsing, in proportion to
    syntactic complexity, not mathematical content [@amalric2019distinct]. The same
    network develops in mathematicians blind from birth or childhood
    [@amalric2018role]. [Marr:I] [Evidence:neuroimaging]
45. Language-responsive regions are highly selective for language over arithmetic,
    working memory, cognitive control and music [@fedorenko2011functional]. A review
    combining this with aphasia shows that people with near-total loss of language can
    add and subtract, solve logic problems, reason about others' thoughts, appreciate
    music and navigate [@fedorenko2016language]. Object categorisation [@benn2023language]
    and comprehension of computer code [@ivanova2020comprehension] engage the
    domain-general multiple-demand network rather than the language network.
    [Marr:I] [Evidence:review]
46. Fedorenko, Piantadosi and Gibson argue that language is primarily a tool for
    communication: there is a double dissociation between language and thought, and
    language "does not appear to be a prerequisite for complex thought, including
    symbolic thought"; it reflects rather than gives rise to human cognitive
    sophistication. [Marr:C] [Evidence:review] [@fedorenko2024language]
47. In fMRI, the language network is not engaged during inductive or deductive logical
    reasoning, and patients with severe aphasia perform logic tasks normally. Inductive
    reasoning recruits the multiple-demand network; deductive reasoning draws on regions
    distinct from both the language and multiple-demand networks. The authors conclude
    that linguistic representations are neither used nor required for logical
    reasoning, so the LoT is not natural language. [Marr:I] [Evidence:neuroimaging]
    [@kean2026evidence]
48. Contrasting symbolic-camp thesis: the language capacity is a generative procedure
    yielding a discrete infinity of hierarchically structured expressions with semantic
    interpretations, "hence a kind of 'language of thought'", plus an ancillary
    externalisation to a sensory-motor system [@chomsky2017language;
    @berwick2016why]. A rejoinder to Fedorenko et al. argues that their paper never
    defines "language", "thought" or "communication", and that language creates thoughts,
    "primarily" for communicating with oneself [@watumull2024language]. The "un-Cartesian"
    programme holds that grammar, not a prior LoT, is the format of specifically human
    propositional thought [@hinzen2014uncartesian]. [Marr:C] [Evidence:theoretical]
49. Counter-evidence. In 107 left-hemisphere stroke patients, those with aphasia were
    disproportionately impaired on the relational-reasoning items of Raven's Coloured
    Progressive Matrices, and these deficits mapped to left middle and superior temporal
    gyri and inferior parietal lobule [@baldo2010relational]; an earlier study reported
    problem-solving deficits in aphasia [@baldo2005problem]. [Marr:I]
    [Evidence:lesion]
50. Language-independent LoT positions: Fodor's LoT is explicitly not a natural language
    [@fodor1975language]; the construction of abstract, predicate-argument data
    structures is evolutionarily ancient, and what is unique to humans is translating
    these private representations into a communicable symbol system of comparable power
    [@gallistel2011prelinguistic]; LoT-like formats with six core properties (discrete
    constituents, role-filler independence, predicate-argument structure, logical
    operators, inferential promiscuity, abstract content) appear across perception,
    infancy, animals and adult intuitive cognition [@quiltydunn2023best]. [Marr:C]
    [Evidence:review]

**Inferences.**
- Findings 40 to 47 make it very unlikely that the mature *format* of arithmetic,
  algebraic, logical and ToM reasoning is the representation computed by the perisylvian
  language network. They are compatible with Fodor and Gallistel, with Dehaene's
  multiple LoTs, and (given finding 48) with Chomsky's thesis, *if* "language" there
  refers to a generative procedure whose output need not engage the network that
  Fedorenko localises. The debate thus partly turns on what "language" refers to.
- Combined with KQ1 and KQ2, the dissociations suggest a developmental-scaffold reading:
  language may be needed to *build* certain representations (exact large number:
  findings 14, 15; flexible spatial conjunction: finding 25; mature false belief: finding
  55), but not to *use* them once built (findings 40, 41). All the aphasia cases are
  adults with pre-morbid language.
- Finding 49 is the main counterweight: relational reasoning on Raven-type items may
  depend on temporal cortex that is also needed for language. That does not show that
  the reasoning is *in* natural language.

**Gaps.** No study has tested people with congenital language deprivation (for example
late first-language learners of sign) on the logic, algebra and second-order ToM tasks
used with aphasic adults; that would separate "built by language" from "run in
language". The full Fedorenko et al. (2024) text and replies other than Watumull's were
not reviewed.

### KQ5. Recursive mentalising

**Takeaway.** Second-order belief attribution ("John thinks that Mary thinks...")
emerges around 5 to 6 years. Adults are commonly said to manage about five levels of
embedded intentionality, but this limit is task-dependent and contested (seven levels in
implicit narratives; about 15 to 17 % accuracy at level 5 on stricter tasks). Complement
syntax predicts and, in training studies, causally improves false-belief understanding,
and deprivation of rich language in Nicaraguan signers delays it. But adult aphasics
keep first- and second-order ToM. Claims that apes represent false beliefs rest on
anticipatory-looking paradigms that replicate poorly in humans.

51. Given second-order belief stories ("John thinks that Mary thinks..."), 5- to
    10-year-olds showed second-order belief attribution emerging at about 6 to 7 years,
    later than first-order false belief [@perner1985john] [corrected by verifier],
    following the first-order false-belief paradigm [@wimmer1983beliefs]. A review finds
    that preschoolers typically fail second-order tasks, that success emerges at about 5
    or 6 years (varying with method), and that language and executive function correlate
    with performance [@miller2009children]; simplified tasks show earlier success
    [@sullivan1994preschoolers]. [Marr:A]
    [Evidence:developmental]
52. Adult limits are contested. A higher-order intentionality task found error rates
    rising steeply at around fifth-order intentionality (as reported in secondary
    sources) [@kinderman1998theory], and intentionality level together with memory
    capacity predicted social network size [@stiller2007perspective]. Adults tracked at
    least seven levels of embedding, better when mental states were conveyed implicitly
    by observed interactions than by explicit description [@ogrady2015ease]. With
    revised, stricter tasks, level-5 accuracy fell to 17 % and 15 % (against 80 % on the
    original tasks), rising to 45 % only with large bonuses, unlimited time and a taught
    strategy; recursive mindreading is "effortful and limited" like recursion in other
    domains [@wilson2023recursive]. [Marr:A] [Evidence:behavioural]
53. Complement syntax. Complement clauses ("she thinks [that the toy is in the box]")
    allow a false proposition to be embedded under a true one, giving a representational
    format for false belief [@devilliers2007interface]. In a longitudinal study, mastery
    of complements predicted later false-belief performance [@devilliers2002complements]
    (abstract not consulted; reported from secondary sources). Among 176 deaf children
    (ASL or oral English), those of hearing parents are delayed on ToM, those of deaf
    parents perform like hearing controls [corrected by verifier], and vocabulary and
    syntactic-complement comprehension independently predict both verbal and low-verbal
    ToM performance [@schick2007language]. A
    meta-analysis (104 studies, N = 8,891) finds a moderate to large language-false
    belief relation, stronger from earlier language to later false belief than the
    reverse [@milligan2007language]. [Marr:A] [Evidence:developmental]
54. Training studies: training on sentential complements improves ToM, whereas
    false-belief training improves ToM but not complements, and relative-clause training
    improves neither [@hale2003influence]. Perspective-shifting discourse (without
    mental-state terms) and sentential-complement syntax each independently improve
    3-year-olds' false-belief understanding, and they do so most when combined
    [@lohmann2003role]. [Marr:A] [Evidence:developmental]
55. Adult deaf Nicaraguan signers who acquired the nascent first-cohort language produce
    few mental-state signs and fail a low-verbal false-belief task. Over two years, those
    whose language developed improved correspondingly in false-belief understanding:
    language learning, over and above social experience, drives mature ToM.
    [Marr:A] [Evidence:behavioural] [@pyers2009language]
56. Recursion links: de Villiers, Hobbs and Hollebrandse ask whether complement syntax
    helps with propositional attitudes because both are recursive or because a
    complement's truth value can differ from that of its matrix clause; from data on
    second-order complements and attitude reasoning in children, they propose that truth
    contrasts between clauses may be the crucial trigger for recursive complements
    [@devilliers2014recursive] [corrected by verifier]; children's first- and
    second-order false-belief performance has been compared across verbal and low-verbal tasks
    [@hollebrandse2014children]. In 89 Turkish children, second-order syntactic recursion
    correlated with second-order false belief, but complex working-memory span was the
    main predictor [@arslan2017syntactic]. In 414 adults, higher-order intentionality
    predicted performance on a recursive-syntax task [@oesch2017emergence].
    [Marr:A] [Evidence:developmental]
57. Corballis argues that recursion, not language, is the key to the human mind: ToM and
    mental time travel are recursive (embedding one's own or another's mental perspective
    within one's own), and language evolved to share such recursively structured
    thoughts [@corballis2011recursive]. Mental time travel shows "as yet no convincing
    evidence" in non-human animals [@suddendorf2007evolution]. [Marr:C]
    [Evidence:theoretical]
58. Animals. Penn and Povinelli argue that the experimental protocols then in vogue had
    failed to produce compelling evidence that non-human animals represent unobservable
    mental states, and specify what kinds of experiment could in principle do so
    [@penn2007lack] [corrected by verifier]. Great apes looked in anticipation of an agent
    searching where he falsely believed an object to be [@krupenye2016great]; apes who had
    experienced a barrier as opaque, but not those who had experienced it as translucent,
    showed this anticipation, which tells against a pure behaviour-rule account
    [@kano2019great]. [Marr:A] [Evidence:comparative]
59. Replication problems with the paradigm. A preregistered replication of four
    anticipatory-looking implicit-ToM tasks in humans reliably replicated only one, which
    failed once confounds were removed [@kulke2018implicit]. In the multi-lab ManyBabies 2
    study (preprint, 2025; listed by Aarhus University as accepted in *Child Development*,
    2026), adults (n = 703) differentiated knowledge from ignorance in
    anticipatory looking, but toddlers (n = 521) did not [@schuwerk2025action]. The
    original infant false-belief finding [@onishi2005infants] is contested as evidence of
    pre-linguistic belief representation, but it used a different measure
    (violation-of-expectation looking time in 15-month-olds), so these anticipatory-looking
    failures bear on it only indirectly [corrected by verifier]. [Evidence:developmental]

**Inferences.**
- Developmentally, complement syntax provides a recursive, role-preserving format
  (attitude holder + attitude verb + embedded proposition) that predicts and can induce
  explicit false-belief reasoning (findings 53 to 55). In adult aphasia that format is no
  longer needed (finding 40). This is again a "language builds, LoT runs" pattern.
- The adult recursion depth of ToM is not obviously exceptional (finding 52, Wilson et
  al.), so recursive mentalising may share a general working-memory bottleneck on
  recursive embedding rather than reflect a special ToM capacity.

**Gaps.** No large preregistered replication of de Villiers and Pyers (2002) or of the
training studies was found. Kinderman et al. (1998) was checked only at abstract level;
its "fifth-order" figure comes from secondary sources. No multi-site replication of the
ape anticipatory-looking findings was located.

### KQ6. Counterfactual inference and symbolic accounts of deduction

**Takeaway.** Counterfactual thought is modelled within the symbolic tradition as
mutating a structured mental representation of reality and comparing alternatives
(Byrne's mental models). Genuine "nearest possible world" counterfactual reasoning has
been reported as late as 12 years when it must be separated from basic conditional
reasoning, but preschoolers succeed with clear, novel causal structures. Representing two
mutually exclusive possibilities emerges at about 4 years in children and was not found
in great apes. Whether infants represent possibility and negation symbolically, or only
in a "minimal" non-modal way, is contested. Rule-based (mental logic) and model-based
accounts of deduction both posit structured symbolic representations; none fits
syllogistic data fully.

60. People create counterfactual alternatives by mutating aspects of the mental
    representation of reality and comparing the alternatives; the ability develops
    throughout childhood, contributes to reasoning about false beliefs, and is lost
    after prefrontal injury [@byrne2016counterfactual]. The underlying account
    represents counterfactuals as dual possibilities (what happened and what might have
    happened) [@byrne2005rational]. [Marr:C/A] [Evidence:review]
61. Children find it harder to mark both possible outcomes of an event, or to answer an
    open counterfactual ("Could he have gone anywhere else?"), than to answer a single
    hypothetical or counterfactual question [@beck2006children]. When counterfactual and
    basic conditional reasoning give different answers, 3- to 6-year-olds find the tasks
    unusually difficult, even the oldest of them [@rafetseder2010counterfactual]
    [corrected by verifier], 9- to 11-year-olds perform like 6-year-olds, and only
    12- to 14-year-olds approach adults [@rafetseder2013counterfactual]. [Marr:A]
    [Evidence:developmental]
62. Earlier claims: 3- and 4-year-olds use counterfactual thinking in causal judgements
    [@harris1996children], and false-belief errors may reflect a broader difficulty with
    counterfactuality [@riggs1998errors]. In an overdetermined physical-causation task,
    4-year-olds were above chance and 5-year-olds at ceiling, so given a clear, novel
    causal structure preschoolers display adult-like counterfactual reasoning
    [@nyhout2019mature]. [Marr:A] [Evidence:developmental] (contested timeline)
63. Asked to catch an item dropped into a forked tube with two exits, most 4-year-olds
    but no 2-year-olds spontaneously covered both openings on the first trial. Chimpanzees
    and orangutans (n = 8) performed like 2-year-olds, and those who eventually succeeded
    did so by trial and error. Preparing for two mutually exclusive possibilities may not
    be shared with other hominids. [Marr:A] [Evidence:comparative]
    [@redshaw2016children]
64. Modal representations, which mark a proposition as merely possible using a
    symbol, should be distinguished from minimal representations of possibility, which
    encode no modal status and need no logical structure. Infants may have only the
    latter, and explicit modal concepts may depend on later development, possibly
    language acquisition [@leahy2020acquisition]. Reasoning by the disjunctive syllogism
    (P or Q; not P; therefore Q) is shown by 3- to 5-year-olds but not 2.5-year-olds when
    non-deductive strategies are controlled [@mody2016emergence]. Exclusion inference
    fails at 15 months, is fragile at 17 and robust at 20 months [@feiman2022development].
    In contrast, 12- and 19-month-olds look longer at outcomes inconsistent with a
    disjunctive inference and show adult-like pupil and gaze markers at the moment of
    deduction [@cesanaarlotti2018precursors]. [Marr:A] [Evidence:developmental]
    (cross-ref 05)
65. Symbolic accounts of deduction. A natural-deduction system with variables (PSYCOP)
    models human proof [@rips1994psychology]; mental-logic theory posits a repertoire of
    inference schemas [@braine1998mental]; mental-model theory posits structured,
    iconic representations of possibilities [@johnsonlaird2010mental;
    @khemlani2018facts]. A meta-analysis of twelve theories of syllogistic reasoning (six
    datasets) found that none provides an adequate account [@khemlani2012theories].
    [Marr:A] [Evidence:review]

**Inferences.**
- The developmental pattern (possibility, negation, disjunctive syllogism and
  counterfactuals emerging piecemeal between about 17 months and the school years) is
  what a bootstrapping account predicts for logical vocabulary: Carey's group explicitly
  extends bootstrapping from number to modal and logical concepts (finding 64).
- The neural evidence of KQ4 (findings 43, 47) shows that adult deduction does not run on
  the language network. Together with the developmental data, this again fits "language
  helps construct, LoT executes".

**Gaps.** I found no counterfactual or modal reasoning data in severe aphasia that would
test whether counterfactual reasoning, like false belief, survives loss of grammar. No
comparative test of genuine counterfactual (as opposed to future-possibility) reasoning
in animals was located.

### KQ7. "Humaniqueness" and the human-animal discontinuity

**Takeaway.** Hauser and Penn, Holyoak and Povinelli each locate the discontinuity in
symbolic, generative and relational computation rather than in language alone. Dehaene's
group gives this an MDL-based empirical programme. Comparative findings of trained
recursion in monkeys and crows, and anticipatory-looking evidence in apes, challenge
strong discontinuity claims about recursion and mentalising. They do not yet show
spontaneous, cross-domain symbolic composition in any non-human species.

66. Hauser proposes that humans alone evolved four computational capacities: generative
    computation (recursive and combinatorial operations), mental symbols (readily
    converting experiences and abstract thoughts into externalised symbols),
    promiscuous interfaces (combining representations from different domains, for
    example number, belief, causality and harm in a moral judgement) and abstract thought
    (concepts with no necessary sensory connection, such as infinity). The brain was
    transformed from a highly modular system with few interfaces into one with
    "numerous promiscuous and combinatorially creative interfaces". [Marr:C]
    [Evidence:theoretical] [@hauser2009possibility]
67. Penn, Holyoak and Povinelli argue that Darwin was mistaken to see the human-animal
    difference as one of degree: there is a discontinuity in how far species can
    approximate the higher-order, systematic, relational capabilities of a physical
    symbol system. It pervades nearly every cognitive domain, "runs much deeper than even
    the spectacular scaffolding provided by language or culture alone can explain", and
    symbolic-connectionist models (cross-ref 08) suggest the mechanism
    [@penn2008darwinsa]. Their reply to the commentaries defends the account
    [@penn2008darwinsb]. [Marr:C/A] [Evidence:review]
68. Dehaene et al. turn the singularity claim into testable predictions: across domains,
    MDL in a recursive symbolic language should predict human but not non-human primate
    behaviour (findings 33, 36). [Marr:C/A] [Evidence:review] [@dehaene2022symbols]
69. Within the camp, whether recursion is the uniquely human core of language is
    disputed. Pinker and Jackendoff argue that the "recursion-only" hypothesis ignores
    non-recursive aspects of grammar, and that language is a complex adaptation for
    communication [@pinker2005faculty] (cross-ref 02). [Marr:C] [Evidence:theoretical]
70. Challenges to strong discontinuity: trained recursion in monkeys and crows (finding
    39); ape false-belief anticipation (finding 58); Gallistel's argument that symbolic,
    predicate-argument data structures are widespread in animals (finding 50); and the
    argument that only quantity discrimination is evolved, while number proper requires
    cultural mediation [@nunez2017really]. [Evidence:comparative]
    [Evidence:theoretical]

**Inferences.**
- The positions differ in *what* is unique: generative recursion (HCF, Corballis,
  Dehaene 2015), relational reinterpretation (Penn et al.), promiscuous interfaces
  (Hauser), or externalisation of an ancient LoT (Gallistel). The comparative data
  (finding 70) hurt the first more than the others: recursion can be trained, but no
  non-human species has been shown to combine core-system outputs *across domains* in
  the way findings 20, 25 and 26 document for humans.

**Gaps.** No comparative study directly tests promiscuous cross-domain combination (for
example geometry and colour conjunction under matched conditions) in apes. Hauser's
2009 essay is a perspective, not a data paper.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------|------|--------|
| wynn1992children | Give-a-Number; "how many" | 2- to 3.5-year-old US children | Request N items; longitudinal | Number words learned one at a time, then cardinal principle | Count list learned as a placeholder before it has cardinal meaning | A | replicated |
| lecorre2007one | Estimation without counting | 3- to 4-year-olds | Knower level x set size | "one"-"four" mapped to small-set representations; ANS mapping only about 6 months after CP | Bootstrapping draws on parallel individuation, not ANS | A | replicated |
| sarnecka2008counting | Unit-of-change task | 2- to 4-year-olds | Add 1 object; ask next word | Only CP-knowers move exactly one word | CP knowledge includes a successor-like rule | A | replicated |
| cheung2017infinity | Successor and infinity tasks | 100 children aged 4-7 | Age, counting ability | Successor function about 2 years after CP | CP induction does not deliver the successor function | A | replicated (see davidson2012learning; schneider2020children) |
| gordon2004numerical; pica2004exact | Matching; exact and approximate arithmetic | Pirahã; Mundurukú adults | Set size beyond lexicon | Exact fails above 3-5; approximate intact | Exact large number depends on a symbolic count list | A | contested (frank2008number; everett2012quantity; butterworth2008numerical) |
| pitt2022exact | Exact matching | Tsimane' adults (N = 30) | Individual count range | Exact-to-approximate switch bounded by count range | Within-culture link from verbal count range to exact concepts | A | single study |
| spaepen2011number | Gesture and matching | Nicaraguan homesigners | No conventional language, numerate culture | Fail exact above 3 | Culture without a language model does not yield exact large number | A | single study |
| hermervazquez1999sources | Disoriented search with dual task | US adults | Verbal vs rhythm shadowing | Verbal shadowing blocks geometry-landmark conjunction | Language as online combinatorial medium | A | contested (obtained only with incidental learning in a small room, matched by spatial shadowing: ratliff2008language; absent in larger rooms: ratliff2008language, hupbach2007spatial) [corrected by verifier] |
| pyers2010evidence | Disoriented search; rotated arrays | Two NSL cohorts | Richness of spatial language | Second cohort better; left-right marking correlates | Acquired spatial language supports spatial conjunction | A | single study |
| dessalegn2008more | Delayed colour-location matching | 4-year-olds | Directional sentence vs non-linguistic cue | Only directional sentences help | Language binds fillers to roles | A | single study |
| amalric2017language | Octagon sequence prediction | French adults, preschoolers, Mundurukú | Sequence complexity in a geometric language | Errors track shortest-expression complexity | Recursive geometric LoT across cultures | A | replicated (alroumi2021mental) |
| planton2021theory | Binary sequence violation detection | Human adults | MDL in recursive language vs alternative models | MDL best predictor | Memory compresses via recursive programs | A | replicated (5 experiments) |
| sablemeyer2021sensitivity | Intruder detection, quadrilaterals | French adults and children, Himba adults, baboons | Shape regularity | Regularity effect in all humans, absent in baboons | Symbolic geometric encoding as a candidate human signature | A | replicated within study; brain-level follow-up published in *eLife* 2026 (sablemeyer2025geometric) |
| varley2005agrammatic | Calculation with bracket expressions | 3 men with severe agrammatic aphasia | Recursive, structure-dependent arithmetic | Intact | Recursive arithmetic survives loss of grammar | A/I | replicated (klessinger2007algebra) |
| apperly2006intact | First- and non-verbal second-order false belief | Patient PH, severe agrammatism | Complement-clause impairment | Near-perfect ToM | Mature ToM not run in complement syntax | A/I | replicated (varley2000evidence; varley2001severe) |
| monti2009boundaries | fMRI, logic vs linguistic inference | Healthy adults | Connective-based vs syntactic inferences | Logic recruits core deduction regions, linguistic inference perisylvian regions; frontoparietal support areas shared [corrected by verifier] | Deduction not embedded in natural language | I | replicated (monti2007functional; kean2026evidence) |
| amalric2016origins | fMRI, truth of advanced math statements | Professional mathematicians | Math vs non-math statements | Math network spares language areas | Advanced math LoT outside language network | I | replicated (amalric2019distinct; amalric2018role) |
| kean2026evidence | fMRI and aphasia, inductive and deductive logic | Healthy adults; patients with severe aphasia | Logic tasks | No language-network engagement; intact logic in aphasia | Logical LoT is not natural language | I | single study (recent) |
| perner1985john | Second-order false belief | 5- to 10-year-olds | Embedded belief stories | Second-order success later than first-order | Recursive embedding of attitudes develops late | A | replicated (miller2009children) |
| wilson2023recursive | Recursive mindreading levels 1-5 | UK adults (N = 76; 74) | Original vs revised tasks; incentives | Level-5 accuracy 17 % / 15 % revised vs 80 % original | Recursive ToM is effortful and limited | A | contested (ogrady2015ease) |
| pyers2009language | Low-verbal false belief; mental-state signs | NSL first- vs second-cohort signers, longitudinal | Language development over 2 years | False-belief understanding follows language growth | Language drives mature ToM | A | single study |
| hale2003influence | Training study | 60 preschoolers | Complement vs false-belief vs relative-clause training | Complement training improves ToM | Causal role for complement syntax | A | replicated (lohmann2003role) |
| krupenye2016great | Anticipatory looking, false belief | Chimpanzees, bonobos, orangutans | Agent's false belief | Apes anticipate false-belief search | Possible implicit belief tracking | A | contested (paradigm failed replication in humans: kulke2018implicit; in schuwerk2025action toddlers but not adults failed to distinguish knowledge from ignorance) [corrected by verifier] |
| rafetseder2013counterfactual | Counterfactual vs basic conditional reasoning | Children 6-14, adults | Conflict between reasoning modes | Adult-like only by 12-14 | Nearest-possible-world reasoning develops late | A | contested (nyhout2019mature) |
| redshaw2016children | Forked tube | 90 children 2-4 years; 8 great apes | Two possible exits | 4-year-olds cover both; apes do not | Representing mutually exclusive possibilities | A | single study |
| cesanaarlotti2018precursors | Looking time and pupillometry | 12- and 19-month-olds | Scenes requiring disjunctive inference | Longer looking at inconsistent outcomes | Possible pre-verbal logical representations | A | contested (mody2016emergence; feiman2022development; leahy2020acquisition) |

## Challenges and responses

1. **Bootstrapping presupposes what it explains.** Inductive extrapolation from the count
   list underdetermines the successor structure; proposals that natural number arises
   by induction presuppose the mathematical concepts they seek to explain, and true
   number concepts appear only with generalisations over all numbers
   [@rips2006giving; @rips2008numerical]. Margolis and Laurence dispute this critique:
   provided children have a suitable initial system of representation, the inductive
   inference can support the acquisition of larger integer concepts without any further
   principles [@margolis2008learn] [corrected by verifier]. In the Fodorian form,
   analogy and bootstrapping presuppose the expressive powers they are meant to explain,
   because bootstrapping can only confirm hypotheses already expressible; Rey grants that
   learning can increase the child's functional psychological expressive power, but not
   semantic expressive power [@rey2014innate; @fodor1975language] [corrected by
   verifier].
   *Response:* Carey holds that bootstrapping builds new primitives by using an
   uninterpreted symbol list as a placeholder whose meaning is fixed by its role, so the
   final system is more expressive than its inputs [@carey2009origin; @carey2011precis].
   Carey and Barner now locate the successor function in mastering the logic of counting
   algorithms rather than a single induction [@carey2019ontogenetic], which partly
   concedes Rips et al.'s empirical point (see also @cheung2017infinity).
2. **Number without words.** Monolingual Warlpiri and Anindilyakwa-speaking children,
   whose languages have very restricted number vocabularies, possessed the same
   numerical concepts as English-speaking indigenous Australian children
   [@butterworth2008numerical]. A retest of the Pirahã found exact one-to-one matching
   intact when no memory was required [@frank2008number]. *Response:* the Tsimane'
   individual-differences data tie exact matching to each person's own verbal count
   range within one culture, which avoids cross-cultural confounds
   [@pitt2022exact]. Verbal interference makes English speakers Pirahã-like
   [@frank2012verbal]. Homesigners in a numerate culture still fail above three
   [@spaepen2011number]. The two positions could be tested against each other by asking whether
   non-verbal strategies (for example spatial layouts of tokens) support exact matching
   of moderate set sizes in groups without count lists.
3. **Is there an evolved number system at all?** Núñez argues that only "quantical"
   cognition is evolved and that number and arithmetic require cultural mediation
   [@nunez2017really]. This challenges the core-knowledge input to bootstrapping (cross-ref
   04, 05) rather than bootstrapping itself, and is broadly compatible with Carey's claim
   that integers are a cultural construction.
4. **Language as online glue fails to replicate.** The verbal-shadowing effect depends on
   incidental learning and small rooms, and is matched by spatial shadowing
   [@ratliff2008language; @hupbach2007spatial; @learmonth2002children;
   @twyman2007penetrating; @cheng2005geometric]. *Response:* Spelke's group moved the
   evidential weight to developmental and emerging-language studies
   [@shusterman2011cognitive; @pyers2010evidence] and to language as compositional
   semantics [@spelke2017core; @spelke2022babies]. That reply defends the
   developmental claim but concedes that adults do not need language in real time.
5. **Thought survives aphasia, against language-as-format-of-thought.** See KQ4 findings
   40 to 47. *Response (Chomskyan):* dissociation studies test performance, that is
   the use of linguistic competence, not the internal competence (knowledge of
   language) itself, so none of the cases Fedorenko et al. adduce refutes the
   identification of thought with language; inferring the function of language from
   "language network" activity is also questioned [@watumull2024language] [corrected
   by verifier]. A related Chomskyan line distinguishes an internal generative
   procedure from an ancillary externalisation [@chomsky2017language], but that paper
   does not apply the distinction to imaging or aphasia data. It cites normal
   language-area activation for UG-conforming, structure-dependent artificial rules
   (but not for linear-order rules) as support for its architecture, which sits
   uneasily with any attempt to assign the language network to externalisation alone
   [corrected by verifier]. This response
   makes the thesis hard to test unless the internal procedure is given an independent
   neural or behavioural signature.
6. **Relational reasoning may need language areas.** Lesion-symptom mapping links
   relational Raven items to left temporal cortex [@baldo2010relational]. *Response:*
   Fedorenko and Varley read the global-aphasia evidence as showing intact logic
   and ToM [@fedorenko2016language]. Some Raven items may be solved by verbal
   strategies that patients cannot use; this is not yet tested.
7. **Implicit ToM and ape ToM.** Anticipatory-looking measures replicate poorly
   [@kulke2018implicit], and in ManyBabies 2 toddlers' anticipatory looks did not
   distinguish knowledge from ignorance, although adults' did [@schuwerk2025action]
   [corrected by verifier]. This directly weakens ape claims that use
   the same measure [@krupenye2016great] and, more indirectly, pre-linguistic infant
   false-belief claims based on violation-of-expectation looking [@onishi2005infants]
   [corrected by verifier]. For the symbolic camp's language-and-ToM thesis this is
   double-edged: it removes the main evidence for ToM *before* language, but the aphasia
   evidence still shows first-order and non-verbal second-order false-belief reasoning in
   an adult with severely impaired grammar, though the authors leave open a role for
   lexical "ToM semantics" [@apperly2006intact] [corrected by verifier].
8. **Recursive mentalising is not exceptional.** Level-5 performance collapses on
   stricter tasks [@wilson2023recursive], contrary to seven-level claims
   [@ogrady2015ease]. Corballis's thesis that ToM recursion is a hallmark of
   human thought [@corballis2011recursive] is thereby weakened at high depths, though
   not at levels 2 and 3.
9. **Recursion is not uniquely human.** Macaques and crows produce or transfer
   centre-embedded structures [@jiang2018production; @ferrigno2020recursive;
   @liao2022recursive]. *Response:* human uniqueness may lie in speed, spontaneity and
   the cross-domain reuse of recursive codes [@jiang2018production;
   @dehaene2022symbols], or in relational reinterpretation [@penn2008darwinsa] (cross-ref
   07).
10. **Counterfactual timeline.** Late-competence findings [@rafetseder2013counterfactual]
    conflict with preschool success in clear causal systems [@nyhout2019mature], so the
    age at which children represent counterfactual worlds depends on task demands
    (executive load, causal clarity).
11. **Statistical sequence models (target of refutation).** Transition-probability and
    chunking models of sequence memory are the standard statistical alternative. Adding
    MDL in a recursive language largely absorbs the variance they explain and fits better
    than six alternatives [@planton2021theory]. Convolutional networks fit baboons but not
    the human geometric-regularity effect [@sablemeyer2021sensitivity]. Honesty note:
    the 2026 *eLife* brain study reports that later parietal and prefrontal shape signals were
    captured by discrete geometric features "or by bigger deep-learning models of
    vision" [@sablemeyer2025geometric], so the network-failure result is limited to the
    model classes tested.

## Internal debates

- **Is the LoT natural language?**
  (a) *Natural language syntax (I-language) is the format of human thought*: Chomsky
  [@chomsky2017language], Berwick and Chomsky [@berwick2016why], Watumull
  [@watumull2024language], Hinzen [@hinzen2014uncartesian].
  (b) *LoT is prior to and distinct from natural language*: Fodor [@fodor1975language],
  Gallistel [@gallistel2011prelinguistic], Quilty-Dunn, Porot and Mandelbaum
  [@quiltydunn2023best]; supported empirically by Varley, Monti, Amalric and Dehaene,
  and by Kean et al. [@varley2005agrammatic; @monti2009boundaries; @amalric2016origins;
  @kean2026evidence], and from outside the camp by Fedorenko et al.
  [@fedorenko2024language].
  (c) *Natural language as the integrating medium or developmental glue for core
  systems*: Spelke [@spelke2003makes; @spelke2017core], Carruthers
  [@carruthers2002cognitive], Gentner [@gentner2010bootstrapping].
  (d) *Multiple internal LoTs, none of them natural language*: Dehaene et al.
  [@dehaene2022symbols; @dehaene2025origins].
  Positions (c) and (b) can be reconciled if language is a developmental constructor
  and not an adult medium; (a) and (b) partly diverge on what "language" refers to.
- **Origins of natural number.** Quinian bootstrapping from the count list
  [@carey2009origin; @carey2019ontogenetic] vs an innate generative basis
  [@leslie2008generative] vs top-down construction of mathematical schemas from
  principles that hold for all numbers [@rips2008numerical] [corrected by verifier] vs
  compositional semantics of quantified noun phrases [@spelke2017core] vs a shared
  geometry-arithmetic LoT [@dehaene2025origins]. This maps onto charter RQ6 "concept
  nativism vs bootstrapping" (cross-ref 13).
- **What is uniquely human?** Recursion in the faculty of language (cross-ref 02) and in
  thought [@corballis2011recursive; @dehaene2015neural] vs relational reinterpretation
  approximating a physical symbol system [@penn2008darwinsa] vs four interacting
  capacities [@hauser2009possibility] vs externalisation of an evolutionarily ancient
  symbolic capacity [@gallistel2011prelinguistic] vs language as a communicative
  adaptation [@pinker2005faculty].
- **One integrating workspace or many domain LoTs?** Carruthers's language-based
  integration and Hauser's "promiscuous interfaces" posit a cross-domain medium; Dehaene
  et al. posit several domain-specific languages with shared recursive primitives. The
  general form of this debate (massive modularity vs a domain-general algebraic
  workspace) is subtopic 13.
- **Rules vs models in deduction.** Mental logic [@rips1994psychology;
  @braine1998mental] vs mental models [@johnsonlaird2010mental; @khemlani2018facts].
  Both are structured-representation accounts; a meta-analysis finds neither adequate
  for syllogisms [@khemlani2012theories].

## Open questions

- Do adults deprived of a first language in childhood (late first-language signers),
  tested after language acquisition, show deficits in exact large number, second-order
  false belief, or recursive bracket arithmetic relative to native signers matched for
  current proficiency? A positive result would support "language builds, LoT runs".
- Does knowledge of the count list's productive recursive morphology, manipulated by
  training on an artificial transparent count list, causally accelerate successor-function
  knowledge in children already at the CP-knower stage?
- Can patients with severe agrammatic aphasia solve genuine counterfactual tasks that
  separate nearest-possible-world reasoning from basic conditional reasoning (the
  Rafetseder paradigm, non-verbal version)?
- Do great apes or baboons, trained to criterion on the octagon or binary-sequence
  paradigms, show MDL-graded performance across sequences of equal length? A null MDL
  gradient with intact learning would support Dehaene's singularity hypothesis.
- In adults, does verbal shadowing disrupt geometry-landmark conjunction in a large,
  preregistered, multi-site replication with matched spatial-shadowing controls and
  several room sizes?
- Is there a neural or behavioural signature of Chomsky's internal generative procedure
  that is separable from the perisylvian language network? Would it be engaged by
  logical and algebraic tasks that leave the language network silent?
- When anticipatory-looking confounds are removed, do apes show belief-based anticipation
  in a multi-site, preregistered design comparable to ManyBabies 2?
- Does recursive-mindreading depth correlate with recursion depth in non-social tasks
  (for example centre-embedded spatial sequences) within individuals, as a shared
  bottleneck predicts?

## Addendum: honesty and verification pass (2026-12-07)

Item R08 of `workflows/residuals_triage_2026-12-07.json`. Records are in
`bibliography/verification/06_human_uniqueness_bootstrapping_p90.json`: fodor2010woof
(still unverifiable) and six works this note now cites (carey2015theories,
carey2014learning, beck2017bootstrapping, fodor1981present, fodor2008lot,
rescorla2019language), all already verified for other notes and re-checked here. No
existing record, finding or challenge was changed; Challenge 1 above stands, and this
entry adds Fodor's later statements of the objection and Carey's reply.

- **R08 (source): Fodor's review of *The Origin of Concepts* and the circularity
  objection to Quinian bootstrapping.** Outcome: the review still cannot be verified, so
  the objection rests on Fodor's verified works and on Rey, and Carey's published reply
  is added.
  - *Verification.* Fodor, J. A. (2010). Woof, woof [Review of *The Origin of Concepts*,
    by S. Carey]. *Times Literary Supplement*, 8 October 2010, pp. 7–8
    [@fodor2010woof] [UNVERIFIED]. No authoritative record could be reached on
    7 December 2026. Crossref and OpenAlex have no record of it; OpenAlex's
    small TLS collection has no Fodor item for October 2010. The TLS website returned a
    device-verification page. The Exact Editions digital TLS archive lists an issue
    dated 8 October 2010 but refused access to its pages. PhilPapers needs an API key,
    the Wayback Machine was unreachable, archive.org has no copy, and no reprint was
    found. Every secondary record consulted agrees on author, title, year and pages, and
    all but one give the date: the reference lists that four peer-reviewed papers
    deposit in Crossref, among them those of Carey herself [@carey2015theories] and Beck
    [@beck2017bootstrapping], and the SEP bibliography [@rescorla2019language]. The review is plausibly real but unread, so
    what it says is known only from others' summaries, and it stays out of synthesis.
  - *The objection, stated on verified sources.* Fodor's general argument is that
    concept learning is hypothesis testing and that the correct hypothesis must already
    employ the concept to be learned [@fodor1975language]. Lexical concepts lack
    semantic structure, so virtually all of them must be innate [@fodor1981present]. In
    *LOT 2* no concepts, not even complex ones, can be learned; they are acquired by
    "merely biological" processes [@fodor2008lot]. Applied to Carey's proposal, analogy
    and bootstrapping presuppose the expressive powers they are meant to explain. An
    analogy must be understood, and bootstrapping confirms hypotheses that are already
    expressible; otherwise neither could select among the infinitely many hypotheses
    that fit the child's finite data (Goodman's "grue", poverty of the stimulus). Rey
    grants that learning can raise the child's "functioning psychological expressive
    power", but not its semantic expressive power [@rey2014innate]. [Marr:C]
    [Evidence:theoretical]
  - *What the review is reported to say.* The SEP entry reports that Fodor's review
    and Rey object that bootstrapping "surreptitiously presupposes that children already
    possess the very concepts whose acquisition it purports to explain"
    [@rescorla2019language]. Carey lists the review, with Rey (2014) and Rips et al.
    (2013), among critics who deny that bootstrapping can raise expressive power by
    creating new primitives: "It may create new concepts, but they are not primitives;
    they must be constructible by logical combination from others". She gives three
    "specific versions" of their challenge. (1) Analogy cannot create new
    representational resources, because the structures to be aligned must already
    exist. (2) The child's induction requires prior grasp of the successor function.
    (3) The proposal does not face Goodman's grue problem [@carey2015theories, p. 154].
    She does not say which critic raised which version. Attributing the analogy and
    placeholder form of the objection to Fodor's review therefore rests on these
    summaries, not on its text. [Marr:C] [Evidence:theoretical]
  - *Carey's response.* On (1), Carey agrees that analogy needs structures that
    already exist, but holds that bootstrapping is extended in time. By the time of the
    induction the child has built both structures: the memorised count list, at first a
    "meaningless placeholder structure", and enriched parallel-individuation
    representations of "one" to "four". What is new arises from aligning them. On (2),
    the induction needs only the ability to subtract one or two individuals from small
    sets, which parallel individuation and analog magnitudes support. The induction
    itself "is not yet the successor function, and certainly doesn't presuppose" it. On
    (3), constraints on induction are "everybody's problem", and here they come from
    the structures being aligned [@carey2015theories, pp. 155–157]. In her direct reply
    to Rey she argues that new primitives in a language of thought can be learned, by
    easy and by hard routes [@carey2014learning]. Beck reconstructs bootstrapping so
    that computational constraints inside and outside the mind give empty symbols new
    conceptual roles, and so new contents, which he argues answers the circularity
    challenge [@beck2017bootstrapping]. [Marr:A] [Evidence:theoretical]. Linking
    inference: the replies move the dispute from the computational-level question of
    which contents the system can express to the algorithmic question of which
    representations and processes exist at each step of learning.
  - *Honesty note (concession).* Carey concedes that Fodor (2010), Rey and others
    "could turn out to be right (not that they provide a shred of evidence) that a full
    characterization of the manifest initial state will reveal expressive power
    sufficient to express arithmetic". If so, she "would certainly back away" from the
    claim that this bootstrapping episode increases expressive power, and would say
    only that her studies concern how arithmetic capacities "actually become manifest
    in ontogenesis". She also states: "We do not yet have answers concerning the form
    innate support for logic takes" [@carey2015theories, p. 134]. On number, then, the circularity
    dispute partly depends on an open empirical question: which logical and numerical
    resources are present before the count list is learned. [Marr:C/A]
    [Evidence:theoretical]
  - *For Chapters 01, 07 and 13.* Keep citing the objection to fodor1975language,
    fodor1981present, fodor2008lot and rey2014innate. The chapters may say in prose
    that Fodor also reviewed *The Origin of Concepts* in the TLS in 2010 and that the
    review could not be verified, but they must not cite fodor2010woof. Give Carey's
    reply from carey2015theories and carey2014learning, with beck2017bootstrapping as
    a further defence, and report Carey's conditional concession.

## Sources

- [@almoammer2013grammatical] Almoammer, A., Sullivan, J., Donlan, C., Marušič, F., Žaucer, R., O'Donnell, T., & Barner, D. (2013). Grammatical morphology as a source of early number word meanings. *PNAS*, 110(46), 18448–18453. https://doi.org/10.1073/pnas.1313652110 — verified
- [@alroumi2021mental] Al Roumi, F., Marti, S., Wang, L., Amalric, M., & Dehaene, S. (2021). Mental compression of spatial sequences in human working memory using numerical and geometrical primitives. *Neuron*, 109(16), 2627–2639.e4. https://doi.org/10.1016/j.neuron.2021.06.009 — verified
- [@amalric2016origins] Amalric, M., & Dehaene, S. (2016). Origins of the brain networks for advanced mathematics in expert mathematicians. *PNAS*, 113(18), 4909–4917. https://doi.org/10.1073/pnas.1603205113 — verified
- [@amalric2017language] Amalric, M., Wang, L., Pica, P., Figueira, S., Sigman, M., & Dehaene, S. (2017). The language of geometry: Fast comprehension of geometrical primitives and rules in human adults and preschoolers. *PLOS Computational Biology*, 13(1), e1005273. https://doi.org/10.1371/journal.pcbi.1005273 — verified
- [@amalric2018role] Amalric, M., Denghien, I., & Dehaene, S. (2018). On the role of visual experience in mathematical development: Evidence from blind mathematicians. *Developmental Cognitive Neuroscience*, 30, 314–323. https://doi.org/10.1016/j.dcn.2017.09.007 — verified
- [@amalric2019distinct] Amalric, M., & Dehaene, S. (2019). A distinct cortical network for mathematical knowledge in the human brain. *NeuroImage*, 189, 19–31. https://doi.org/10.1016/j.neuroimage.2019.01.001 — verified
- [@apperly2006intact] Apperly, I. A., Samson, D., Carroll, N., Hussain, S., & Humphreys, G. (2006). Intact first- and second-order false belief reasoning in a patient with severely impaired grammar. *Social Neuroscience*, 1(3–4), 334–348. https://doi.org/10.1080/17470910601038693 — verified
- [@arslan2017syntactic] Arslan, B., Hohenberger, A., & Verbrugge, R. (2017). Syntactic recursion facilitates and working memory predicts recursive theory of mind. *PLOS ONE*, 12(1), e0169510. https://doi.org/10.1371/journal.pone.0169510 — verified
- [@baldo2005problem] Baldo, J. V., Dronkers, N. F., Wilkins, D., Ludy, C., Raskin, P., & Kim, J. (2005). Is problem solving dependent on language? *Brain and Language*, 92(3), 240–250. https://doi.org/10.1016/j.bandl.2004.06.103 — verified
- [@baldo2010relational] Baldo, J. V., Bunge, S. A., Wilson, S. M., & Dronkers, N. F. (2010). Is relational reasoning dependent on language? A voxel-based lesion symptom mapping study. *Brain and Language*, 113(2), 59–64. https://doi.org/10.1016/j.bandl.2010.01.004 — verified
- [@beck2006children] Beck, S. R., Robinson, E. J., Carroll, D. J., & Apperly, I. A. (2006). Children's thinking about counterfactuals and future hypotheticals as possibilities. *Child Development*, 77(2), 413–426. https://doi.org/10.1111/j.1467-8624.2006.00879.x — verified
- [@beck2017bootstrapping] Beck, J. (2017). Can bootstrapping explain concept learning? *Cognition*, 158, 110–121. https://doi.org/10.1016/j.cognition.2016.10.017 — verified (Crossref, PubMed PMID 27816843; online 2016; abstract checked; added in pass p90)
- [@benn2023language] Benn, Y., Ivanova, A. A., Clark, O., Mineroff, Z., Seikus, C., Silva, J. S., Varley, R., & Fedorenko, E. (2023). The language network is not engaged in object categorization. *Cerebral Cortex*, 33(19), 10380–10400. https://doi.org/10.1093/cercor/bhad289 — verified
- [@berwick2016why] Berwick, R. C., & Chomsky, N. (2016). *Why Only Us: Language and Evolution*. MIT Press. https://doi.org/10.7551/mitpress/9780262034241.001.0001 — verified
- [@braine1998mental] Braine, M. D. S., & O'Brien, D. P. (Eds.). (1998). *Mental Logic*. Lawrence Erlbaum. https://doi.org/10.4324/9781410603005 — verified (edited volume; the DOI resolves to the Psychology Press digital edition of the 1998 Erlbaum book)
- [@butterworth2008numerical] Butterworth, B., Reeve, R., Reynolds, F., & Lloyd, D. (2008). Numerical thought with and without words: Evidence from indigenous Australian children. *PNAS*, 105(35), 13179–13184. https://doi.org/10.1073/pnas.0806045105 — verified
- [@byrne2005rational] Byrne, R. M. J. (2005). *The Rational Imagination: How People Create Alternatives to Reality*. MIT Press. https://doi.org/10.7551/mitpress/5756.001.0001 — verified
- [@byrne2016counterfactual] Byrne, R. M. J. (2016). Counterfactual thought. *Annual Review of Psychology*, 67, 135–157. https://doi.org/10.1146/annurev-psych-122414-033249 — verified
- [@carey2004bootstrapping] Carey, S. (2004). Bootstrapping & the origin of concepts. *Daedalus*, 133(1), 59–68. https://doi.org/10.1162/001152604772746701 — verified
- [@carey2009origin] Carey, S. (2009). *The Origin of Concepts*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780195367638.001.0001 — verified
- [@carey2011precis] Carey, S. (2011). Précis of *The Origin of Concepts*. *Behavioral and Brain Sciences*, 34(3), 113–124. https://doi.org/10.1017/S0140525X10000919 — verified
- [@carey2014learning] Carey, S. (2014). On learning new primitives in the language of thought: Reply to Rey. *Mind & Language*, 29(2), 133–166. https://doi.org/10.1111/mila.12045 — verified (Crossref, OpenAlex; abstract checked; added in pass p90)
- [@carey2015theories] Carey, S. (2015). Why theories of concepts should not ignore the problem of acquisition. *Disputatio*, 7(41), 113–163. https://doi.org/10.2478/disp-2015-0008 — verified (Crossref; open-access full text read, pp. 134 and 154–157; added in pass p90)
- [@carey2019ontogenetic] Carey, S., & Barner, D. (2019). Ontogenetic origins of human integer representations. *Trends in Cognitive Sciences*, 23(10), 823–835. https://doi.org/10.1016/j.tics.2019.07.004 — verified
- [@carruthers2002cognitive] Carruthers, P. (2002). The cognitive functions of language. *Behavioral and Brain Sciences*, 25(6), 657–674. https://doi.org/10.1017/S0140525X02000122 — verified
- [@cesanaarlotti2018precursors] Cesana-Arlotti, N., Martín, A., Téglás, E., Vorobyova, L., Cetnarski, R., & Bonatti, L. L. (2018). Precursors of logical reasoning in preverbal human infants. *Science*, 359(6381), 1263–1266. https://doi.org/10.1126/science.aao3539 — verified (erratum: *Science*, 361(6408), 2018, https://doi.org/10.1126/science.aav4136)
- [@cheng2005geometric] Cheng, K., & Newcombe, N. S. (2005). Is there a geometric module for spatial orientation? Squaring theory and evidence. *Psychonomic Bulletin & Review*, 12(1), 1–23. https://doi.org/10.3758/BF03196346 — verified
- [@cheung2017infinity] Cheung, P., Rubenson, M., & Barner, D. (2017). To infinity and beyond: Children generalize the successor function to all possible numbers years after learning to count. *Cognitive Psychology*, 92, 22–36. https://doi.org/10.1016/j.cogpsych.2016.11.002 — verified
- [@chomsky2017language] Chomsky, N. (2017). The language capacity: Architecture and evolution. *Psychonomic Bulletin & Review*, 24(1), 200–203. https://doi.org/10.3758/s13423-016-1078-6 — verified (Crossref, PubMed; online 2016; open-access full text checked)
- [@christie2014language] Christie, S., & Gentner, D. (2014). Language helps children succeed on a classic analogy task. *Cognitive Science*, 38(2), 383–397. https://doi.org/10.1111/cogs.12099 — verified (Crossref, PubMed; online 2013)
- [@coetzee2018core] Coetzee, J. P., & Monti, M. M. (2018). At the core of reasoning: Dissociating deductive and non-deductive load. *Human Brain Mapping*, 39(4), 1850–1861. https://doi.org/10.1002/hbm.23979 — verified
- [@coetzee2022dissociating] Coetzee, J. P., Johnson, M. A., Lee, Y., Wu, A. D., Iacoboni, M., & Monti, M. M. (2022). Dissociating language and thought in human reasoning. *Brain Sciences*, 13(1), 67. https://doi.org/10.3390/brainsci13010067 — verified (Crossref and PubMed date it 29 December 2022; MDPI cites the volume as 2023)
- [@condry2008development] Condry, K. F., & Spelke, E. S. (2008). The development of language and abstract concepts: The case of natural number. *Journal of Experimental Psychology: General*, 137(1), 22–38. https://doi.org/10.1037/0096-3445.137.1.22 — verified (correction: 137(2), 243, https://doi.org/10.1037/0096-3445.137.2.243)
- [@corballis2011recursive] Corballis, M. C. (2011). *The Recursive Mind: The Origins of Human Language, Thought, and Civilization*. Princeton University Press. (Crossref lists the 2014 revised edition: https://doi.org/10.1515/9781400851492) — verified (2011 hardcover, ISBN 9780691145471, in Open Library; thesis checked against the publisher's description)
- [@davidson2012learning] Davidson, K., Eng, K., & Barner, D. (2012). Does learning to count involve a semantic induction? *Cognition*, 123(1), 162–173. https://doi.org/10.1016/j.cognition.2011.12.013 — verified
- [@dehaene2015neural] Dehaene, S., Meyniel, F., Wacongne, C., Wang, L., & Pallier, C. (2015). The neural representation of sequences: From transition probabilities to algebraic patterns and linguistic trees. *Neuron*, 88(1), 2–19. https://doi.org/10.1016/j.neuron.2015.09.019 — verified
- [@dehaene2022symbols] Dehaene, S., Al Roumi, F., Lakretz, Y., Planton, S., & Sablé-Meyer, M. (2022). Symbols and mental programs: A hypothesis about human singularity. *Trends in Cognitive Sciences*, 26(9), 751–766. https://doi.org/10.1016/j.tics.2022.06.010 — verified
- [@dehaene2025origins] Dehaene, S., Sablé-Meyer, M., & Ciccione, L. (2025). Origins of numbers: A shared language-of-thought for arithmetic and geometry? *Trends in Cognitive Sciences*, 29(6), 526–540. https://doi.org/10.1016/j.tics.2025.03.001 — verified
- [@dessalegn2008more] Dessalegn, B., & Landau, B. (2008). More than meets the eye: The role of language in binding and maintaining feature conjunctions. *Psychological Science*, 19(2), 189–195. https://doi.org/10.1111/j.1467-9280.2008.02066.x — verified
- [@devilliers2002complements] de Villiers, J. G., & Pyers, J. E. (2002). Complements to cognition: A longitudinal study of the relationship between complex syntax and false-belief-understanding. *Cognitive Development*, 17(1), 1037–1060. https://doi.org/10.1016/S0885-2014(02)00073-4 — verified (Crossref; abstract unavailable; finding checked against de Villiers 2007 and a later review)
- [@devilliers2007interface] de Villiers, J. (2007). The interface of language and Theory of Mind. *Lingua*, 117(11), 1858–1878. https://doi.org/10.1016/j.lingua.2006.11.006 — verified (PMC full text checked)
- [@devilliers2014recursive] de Villiers, J., Hobbs, K., & Hollebrandse, B. (2014). Recursive complements and propositional attitudes. In T. Roeper & M. Speas (Eds.), *Recursion: Complexity in Cognition* (Studies in Theoretical Psycholinguistics, pp. 221–242). Springer. https://doi.org/10.1007/978-3-319-05086-7_10 — verified (Crossref confirms editors Roeper and Speas; series vol. 43)
- [@everett2012quantity] Everett, C., & Madora, K. (2012). Quantity recognition among speakers of an anumeric language. *Cognitive Science*, 36(1), 130–141. https://doi.org/10.1111/j.1551-6709.2011.01209.x — verified (online 2011)
- [@fedorenko2011functional] Fedorenko, E., Behr, M. K., & Kanwisher, N. (2011). Functional specificity for high-level linguistic processing in the human brain. *PNAS*, 108(39), 16428–16433. https://doi.org/10.1073/pnas.1112937108 — verified
- [@fedorenko2016language] Fedorenko, E., & Varley, R. (2016). Language and thought are not the same thing: Evidence from neuroimaging and neurological patients. *Annals of the New York Academy of Sciences*, 1369(1), 132–153. https://doi.org/10.1111/nyas.13046 — verified
- [@fedorenko2024language] Fedorenko, E., Piantadosi, S. T., & Gibson, E. A. F. (2024). Language is primarily a tool for communication rather than thought. *Nature*, 630(8017), 575–586. https://doi.org/10.1038/s41586-024-07522-w — verified
- [@feiman2022development] Feiman, R., Mody, S., & Carey, S. (2022). The development of reasoning by exclusion in infancy. *Cognitive Psychology*, 135, 101473. https://doi.org/10.1016/j.cogpsych.2022.101473 — verified
- [@ferrigno2020recursive] Ferrigno, S., Cheyette, S. J., Piantadosi, S. T., & Cantlon, J. F. (2020). Recursive sequence generation in monkeys, children, U.S. adults, and native Amazonians. *Science Advances*, 6(26), eaaz1002. https://doi.org/10.1126/sciadv.aaz1002 — verified
- [@fodor1975language] Fodor, J. A. (1975). *The Language of Thought*. Thomas Y. Crowell (Harvard University Press edition 1979). — verified (Open Library: New York, Crowell, 1975, ISBN 0690008023)
- [@fodor1981present] Fodor, J. A. (1981). The present status of the innateness controversy. In *RePresentations: Philosophical Essays on the Foundations of Cognitive Science* (pp. 257–316). MIT Press / Harvester Press. — verified (Library of Congress LCCN 81081008; chapter pages from a Crossref-deposited reference list; content checked against the SEP 'Concepts' entry; added in pass p90)
- [@fodor2008lot] Fodor, J. A. (2008). *LOT 2: The Language of Thought Revisited*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780199548774.001.0001 — verified (Crossref; content checked against the SEP 'Concepts' entry; added in pass p90)
- [@fodor2010woof] Fodor, J. A. (2010). Woof, woof [Review of *The Origin of Concepts*, by S. Carey]. *Times Literary Supplement*, 8 October 2010, pp. 7–8. — unverifiable (no TLS, catalogue or index record reachable; details agree across four Crossref-deposited reference lists and the SEP bibliography; text not read; added in pass p90) [UNVERIFIED]
- [@frank2008number] Frank, M. C., Everett, D. L., Fedorenko, E., & Gibson, E. (2008). Number as a cognitive technology: Evidence from Pirahã language and cognition. *Cognition*, 108(3), 819–824. https://doi.org/10.1016/j.cognition.2008.04.007 — verified
- [@frank2012verbal] Frank, M. C., Fedorenko, E., Lai, P., Saxe, R., & Gibson, E. (2012). Verbal interference suppresses exact numerical representation. *Cognitive Psychology*, 64(1–2), 74–92. https://doi.org/10.1016/j.cogpsych.2011.10.004 — verified
- [@gallistel2011prelinguistic] Gallistel, C. R. (2011). Prelinguistic thought. *Language Learning and Development*, 7(4), 253–262. https://doi.org/10.1080/15475441.2011.578548 — verified
- [@gentner2010bootstrapping] Gentner, D. (2010). Bootstrapping the mind: Analogical processes and symbol systems. *Cognitive Science*, 34(5), 752–775. https://doi.org/10.1111/j.1551-6709.2010.01114.x — verified
- [@gordon2004numerical] Gordon, P. (2004). Numerical cognition without words: Evidence from Amazonia. *Science*, 306(5695), 496–499. https://doi.org/10.1126/science.1094492 — verified (Crossref, PubMed; abstract checked)
- [@hale2003influence] Hale, C. M., & Tager-Flusberg, H. (2003). The influence of language on theory of mind: A training study. *Developmental Science*, 6(3), 346–359. https://doi.org/10.1111/1467-7687.00289 — verified (Crossref, PubMed; online 2003; PMC full text checked for the relative-clause group)
- [@harris1996children] Harris, P. L., German, T., & Mills, P. (1996). Children's use of counterfactual thinking in causal reasoning. *Cognition*, 61(3), 233–259. https://doi.org/10.1016/S0010-0277(96)00715-9 — verified (Crossref, PubMed; abstract checked)
- [@hauser2009possibility] Hauser, M. D. (2009). The possibility of impossible cultures. *Nature*, 460(7252), 190–196. https://doi.org/10.1038/460190a — verified (Crossref, PubMed; full text checked; non-data perspective essay)
- [@hermer1994geometric] Hermer, L., & Spelke, E. S. (1994). A geometric process for spatial reorientation in young children. *Nature*, 370(6484), 57–59. https://doi.org/10.1038/370057a0 — verified (Crossref, PubMed; 18 to 24-month age range confirmed by Nardini et al. 2008, Cognition)
- [@hermervazquez1999sources] Hermer-Vazquez, L., Spelke, E. S., & Katsnelson, A. S. (1999). Sources of flexibility in human cognition: Dual-task studies of space and language. *Cognitive Psychology*, 39(1), 3–36. https://doi.org/10.1006/cogp.1998.0713 — verified (Crossref, PubMed; abstract checked)
- [@hermervazquez2001language] Hermer-Vazquez, L., Moffet, A., & Munkholm, P. (2001). Language, space, and the development of cognitive flexibility in humans: The case of two spatial memory tasks. *Cognition*, 79(3), 263–299. https://doi.org/10.1016/S0010-0277(00)00120-7 — verified (PubMed lists all three authors; abstract checked)
- [@hinzen2014uncartesian] Hinzen, W. (2014). What is un-Cartesian linguistics? *Biolinguistics*, 8, 226–257. https://doi.org/10.5964/bioling.8999 — verified (Crossref, OpenAlex; abstract checked)
- [@hollebrandse2014children] Hollebrandse, B., van Hout, A., & Hendriks, P. (2014). Children's first and second-order false-belief reasoning in a verbal and a low-verbal task. *Synthese*, 191(3), 321–333. https://doi.org/10.1007/s11229-012-0169-9 — verified (Crossref, OpenAlex; online 2012; abstract checked via the University of Groningen repository)
- [@hupbach2007spatial] Hupbach, A., Hardt, O., Nadel, L., & Bohbot, V. D. (2007). Spatial reorientation: Effects of verbal and spatial shadowing. *Spatial Cognition & Computation*, 7(2), 213–226. https://doi.org/10.1080/13875860701418206 — verified (Crossref, OpenAlex; abstract checked)
- [@ivanova2020comprehension] Ivanova, A. A., Srikant, S., Sueoka, Y., Kean, H. H., Dhamala, R., O'Reilly, U.-M., Bers, M. U., & Fedorenko, E. (2020). Comprehension of computer code relies primarily on domain-general executive brain regions. *eLife*, 9, e58906. https://doi.org/10.7554/eLife.58906 — verified (Crossref, PubMed; abstract checked)
- [@izard2008exact] Izard, V., Pica, P., Spelke, E. S., & Dehaene, S. (2008). Exact equality and successor function: Two key concepts on the path towards understanding exact numbers. *Philosophical Psychology*, 21(4), 491–505. https://doi.org/10.1080/09515080802285354 — verified (Crossref, OpenAlex; abstract checked)
- [@jiang2018production] Jiang, X., Long, T., Cao, W., Li, J., Dehaene, S., & Wang, L. (2018). Production of supra-regular spatial sequences by macaque monkeys. *Current Biology*, 28(12), 1851–1859.e4. https://doi.org/10.1016/j.cub.2018.04.047 — verified (Crossref, PubMed; abstract checked)
- [@johnsonlaird2010mental] Johnson-Laird, P. N. (2010). Mental models and human reasoning. *PNAS*, 107(43), 18243–18250. https://doi.org/10.1073/pnas.1012933107 — verified (Crossref, PubMed; PMC full text checked for 'iconic')
- [@kano2019great] Kano, F., Krupenye, C., Hirata, S., Tomonaga, M., & Call, J. (2019). Great apes use self-experience to anticipate an agent's action in a false-belief test. *PNAS*, 116(42), 20904–20909. https://doi.org/10.1073/pnas.1910095116 — verified (Crossref, PubMed; abstract checked)
- [@kean2026evidence] Kean, H., Fung, A., Jaggers, P., Chen, J., Rule, J. S., Benn, Y., Tenenbaum, J. B., Piantadosi, S. T., Varley, R. A., & Fedorenko, E. (2026). Evidence from formal logical reasoning reveals that the language of thought is not natural language. *PNAS*, 123(28), e2520095123. https://doi.org/10.1073/pnas.2520095123 — verified (Crossref, PubMed; online 6 July 2026; bioRxiv preprint 10.1101/2025.07.26.666979)
- [@khemlani2012theories] Khemlani, S., & Johnson-Laird, P. N. (2012). Theories of the syllogism: A meta-analysis. *Psychological Bulletin*, 138(3), 427–457. https://doi.org/10.1037/a0026841 — verified (Crossref, PubMed; abstract checked)
- [@khemlani2018facts] Khemlani, S. S., Byrne, R. M. J., & Johnson-Laird, P. N. (2018). Facts and possibilities: A model-based theory of sentential reasoning. *Cognitive Science*, 42(6), 1887–1924. https://doi.org/10.1111/cogs.12634 — verified (Crossref, PubMed; abstract checked)
- [@kinderman1998theory] Kinderman, P., Dunbar, R., & Bentall, R. P. (1998). Theory-of-mind deficits and causal attributions. *British Journal of Psychology*, 89(2), 191–204. https://doi.org/10.1111/j.2044-8295.1998.tb02680.x — verified (Crossref; the steep rise at fifth order, in the paper's own level counting, is confirmed by the original figure as reproduced in van Duijn 2016, Leiden PhD thesis)
- [@klessinger2007algebra] Klessinger, N., Szczerbinski, M., & Varley, R. (2007). Algebra in a man with severe aphasia. *Neuropsychologia*, 45(8), 1642–1648. https://doi.org/10.1016/j.neuropsychologia.2007.01.005 — verified (Crossref, PubMed; abstract checked)
- [@krupenye2016great] Krupenye, C., Kano, F., Hirata, S., Call, J., & Tomasello, M. (2016). Great apes anticipate that other individuals will act according to false beliefs. *Science*, 354(6308), 110–114. https://doi.org/10.1126/science.aaf8110 — verified (Crossref, PubMed; abstract checked)
- [@kulke2018implicit] Kulke, L., von Duhn, B., Schneider, D., & Rakoczy, H. (2018). Is implicit theory of mind a real and robust phenomenon? Results from a systematic replication study. *Psychological Science*, 29(6), 888–900. https://doi.org/10.1177/0956797617747090 — verified (Crossref, PubMed; abstract checked)
- [@leahy2020acquisition] Leahy, B. P., & Carey, S. E. (2020). The acquisition of modal concepts. *Trends in Cognitive Sciences*, 24(1), 65–78. https://doi.org/10.1016/j.tics.2019.11.004 — verified (Crossref, PubMed; online 2019; abstract checked)
- [@learmonth2002children] Learmonth, A. E., Nadel, L., & Newcombe, N. S. (2002). Children's use of landmarks: Implications for modularity theory. *Psychological Science*, 13(4), 337–341. https://doi.org/10.1111/j.0956-7976.2002.00461.x — verified (Crossref, PubMed; abstract checked)
- [@lecorre2006revisiting] Le Corre, M., Van de Walle, G., Brannon, E. M., & Carey, S. (2006). Re-visiting the competence/performance debate in the acquisition of the counting principles. *Cognitive Psychology*, 52(2), 130–169. https://doi.org/10.1016/j.cogpsych.2005.07.002 — verified (Crossref, PubMed; online 2005; abstract checked)
- [@lecorre2007one] Le Corre, M., & Carey, S. (2007). One, two, three, four, nothing more: An investigation of the conceptual sources of the verbal counting principles. *Cognition*, 105(2), 395–438. https://doi.org/10.1016/j.cognition.2006.10.005 — verified (Crossref, PubMed; online 2007; abstract checked)
- [@leslie2008generative] Leslie, A. M., Gelman, R., & Gallistel, C. R. (2008). The generative basis of natural number concepts. *Trends in Cognitive Sciences*, 12(6), 213–218. https://doi.org/10.1016/j.tics.2008.03.004 — verified (Crossref, PubMed; abstract checked)
- [@liao2022recursive] Liao, D. A., Brecht, K. F., Johnston, M., & Nieder, A. (2022). Recursive sequence generation in crows. *Science Advances*, 8(44), eabq3356. https://doi.org/10.1126/sciadv.abq3356 — verified (Crossref; abstract checked)
- [@loewenstein2005relational] Loewenstein, J., & Gentner, D. (2005). Relational language and the development of relational mapping. *Cognitive Psychology*, 50(4), 315–353. https://doi.org/10.1016/j.cogpsych.2004.09.004 — verified (Crossref, PubMed; online 2005; abstract checked)
- [@lohmann2003role] Lohmann, H., & Tomasello, M. (2003). The role of language in the development of false belief understanding: A training study. *Child Development*, 74(4), 1130–1144. https://doi.org/10.1111/1467-8624.00597 — verified (Crossref; abstract checked)
- [@marchand2022assessing] Marchand, E., Lovelett, J. T., Kendro, K., & Barner, D. (2022). Assessing the knower-level framework: How reliable is the Give-a-Number task? *Cognition*, 222, 104998. https://doi.org/10.1016/j.cognition.2021.104998 — verified (Crossref; abstract checked)
- [@margolis2008learn] Margolis, E., & Laurence, S. (2008). How to learn the natural numbers: Inductive inference and the acquisition of number concepts. *Cognition*, 106(2), 924–939. https://doi.org/10.1016/j.cognition.2007.03.003 — verified (Crossref, PubMed; online 2007; abstract checked; claim corrected: the paper rebuts Rips et al.'s critique of inductive accounts)
- [@milligan2007language] Milligan, K., Astington, J. W., & Dack, L. A. (2007). Language and theory of mind: Meta-analysis of the relation between language ability and false-belief understanding. *Child Development*, 78(2), 622–646. https://doi.org/10.1111/j.1467-8624.2007.01018.x — verified (Crossref; abstract checked)
- [@miller2009children] Miller, S. A. (2009). Children's understanding of second-order mental states. *Psychological Bulletin*, 135(5), 749–773. https://doi.org/10.1037/a0016854 — verified (Crossref; abstract checked)
- [@mody2016emergence] Mody, S., & Carey, S. (2016). The emergence of reasoning by the disjunctive syllogism in early childhood. *Cognition*, 154, 40–48. https://doi.org/10.1016/j.cognition.2016.05.012 — verified (Crossref, PubMed; abstract checked)
- [@monti2007functional] Monti, M. M., Osherson, D. N., Martinez, M. J., & Parsons, L. M. (2007). Functional neuroanatomy of deductive inference: A language-independent distributed network. *NeuroImage*, 37(3), 1005–1016. https://doi.org/10.1016/j.neuroimage.2007.04.069 — verified (Crossref, PubMed; abstract checked)
- [@monti2009boundaries] Monti, M. M., Parsons, L. M., & Osherson, D. N. (2009). The boundaries of language and thought in deductive inference. *PNAS*, 106(30), 12554–12559. https://doi.org/10.1073/pnas.0902422106 — verified (Crossref; abstract checked; venue is PNAS, as corrected from seed; landmark-table result corrected, support regions are shared)
- [@monti2012thought] Monti, M. M., Parsons, L. M., & Osherson, D. N. (2012). Thought beyond language: Neural dissociation of algebra and natural language. *Psychological Science*, 23(8), 914–922. https://doi.org/10.1177/0956797612437427 — verified (Crossref; online 2012; abstract checked)
- [@nunez2017really] Núñez, R. E. (2017). Is there really an evolved capacity for number? *Trends in Cognitive Sciences*, 21(6), 409–424. https://doi.org/10.1016/j.tics.2017.03.005 — verified (Crossref, PubMed; abstract checked)
- [@nyhout2019mature] Nyhout, A., & Ganea, P. A. (2019). Mature counterfactual reasoning in 4- and 5-year-olds. *Cognition*, 183, 57–66. https://doi.org/10.1016/j.cognition.2018.10.027 — verified (Crossref, PubMed; online 2018; abstract checked)
- [@oesch2017emergence] Oesch, N., & Dunbar, R. I. M. (2017). The emergence of recursion in human language: Mentalising predicts recursive syntax task performance. *Journal of Neurolinguistics*, 43, 95–106. https://doi.org/10.1016/j.jneuroling.2016.09.008 — verified (Crossref; online 2016; abstract content, N = 414 with the Imposing Memory Task, seen only via search summaries of the Oxford listing)
- [@ogrady2015ease] O'Grady, C., Kliesch, C., Smith, K., & Scott-Phillips, T. C. (2015). The ease and extent of recursive mindreading, across implicit and explicit tasks. *Evolution and Human Behavior*, 36(4), 313–322. https://doi.org/10.1016/j.evolhumbehav.2015.01.004 — verified (Crossref; abstract summary from Edinburgh Research Explorer)
- [@onishi2005infants] Onishi, K. H., & Baillargeon, R. (2005). Do 15-month-old infants understand false beliefs? *Science*, 308(5719), 255–258. https://doi.org/10.1126/science.1107621 — verified (Crossref; abstract checked; claim corrected: violation-of-expectation paradigm, not anticipatory looking)
- [@penn2007lack] Penn, D. C., & Povinelli, D. J. (2007). On the lack of evidence that non-human animals possess anything remotely resembling a 'theory of mind'. *Philosophical Transactions of the Royal Society B*, 362(1480), 731–744. https://doi.org/10.1098/rstb.2006.2023 — verified (Crossref, PubMed; online 2007; abstract checked; claim corrected)
- [@penn2008darwinsa] Penn, D. C., Holyoak, K. J., & Povinelli, D. J. (2008). Darwin's mistake: Explaining the discontinuity between human and nonhuman minds. *Behavioral and Brain Sciences*, 31(2), 109–130. https://doi.org/10.1017/S0140525X08003543 — verified (Crossref; abstract checked)
- [@penn2008darwinsb] Penn, D. C., Holyoak, K. J., & Povinelli, D. J. (2008). Darwin's triumph: Explaining the uniqueness of the human mind without a deus ex machina. *Behavioral and Brain Sciences*, 31(2), 153–178. https://doi.org/10.1017/S0140525X08003798 — verified (Crossref; abstract checked)
- [@perner1985john] Perner, J., & Wimmer, H. (1985). "John thinks that Mary thinks that..." Attribution of second-order beliefs by 5- to 10-year-old children. *Journal of Experimental Child Psychology*, 39(3), 437–471. https://doi.org/10.1016/0022-0965(85)90051-7 — verified (Crossref; no abstract online; age of success from secondary sources; claim corrected)
- [@piantadosi2012bootstrapping] Piantadosi, S. T., Tenenbaum, J. B., & Goodman, N. D. (2012). Bootstrapping in a language of thought: A formal model of numerical concept learning. *Cognition*, 123(2), 199–217. https://doi.org/10.1016/j.cognition.2011.11.005 — verified (Crossref, PubMed; abstract checked; mixed source: only representational claim used, inference framing out of scope)
- [@piantadosi2014children] Piantadosi, S. T., Jara-Ettinger, J., & Gibson, E. (2014). Children's learning of number words in an indigenous farming-foraging group. *Developmental Science*, 17(4), 553–563. https://doi.org/10.1111/desc.12078 — verified (Crossref; online 2014; abstract checked)
- [@pica2004exact] Pica, P., Lemer, C., Izard, V., & Dehaene, S. (2004). Exact and approximate arithmetic in an Amazonian indigene group. *Science*, 306(5695), 499–503. https://doi.org/10.1126/science.1102085 — verified (Crossref; abstract checked)
- [@pinker2005faculty] Pinker, S., & Jackendoff, R. (2005). The faculty of language: What's special about it? *Cognition*, 95(2), 201–236. https://doi.org/10.1016/j.cognition.2004.08.004 — verified (Crossref, PubMed; abstract checked)
- [@pitt2022exact] Pitt, B., Gibson, E., & Piantadosi, S. T. (2022). Exact number concepts are limited to the verbal count range. *Psychological Science*, 33(3), 371–381. https://doi.org/10.1177/09567976211034502 — verified (Crossref, OpenAlex; abstract checked)
- [@planton2021cerebral] Planton, S., & Dehaene, S. (2021). Cerebral representation of sequence patterns across multiple presentation formats. *Cortex*, 145, 13–36. https://doi.org/10.1016/j.cortex.2021.09.003 — verified (Crossref, PubMed; abstract checked; claim corrected)
- [@planton2021theory] Planton, S., van Kerkoerle, T., Abbih, L., Maheu, M., Meyniel, F., Sigman, M., Wang, L., Figueira, S., Romano, S., & Dehaene, S. (2021). A theory of memory for binary sequences: Evidence for a mental compression algorithm in humans. *PLOS Computational Biology*, 17(1), e1008598. https://doi.org/10.1371/journal.pcbi.1008598 — verified (Crossref, OpenAlex; abstract checked)
- [@pyers2009language] Pyers, J. E., & Senghas, A. (2009). Language promotes false-belief understanding: Evidence from learners of a new sign language. *Psychological Science*, 20(7), 805–812. https://doi.org/10.1111/j.1467-9280.2009.02377.x — verified (Crossref, PubMed; abstract checked)
- [@pyers2010evidence] Pyers, J. E., Shusterman, A., Senghas, A., Spelke, E. S., & Emmorey, K. (2010). Evidence from an emerging sign language reveals that language supports spatial cognition. *PNAS*, 107(27), 12116–12120. https://doi.org/10.1073/pnas.0914044107 — verified (Crossref, OpenAlex; abstract checked)
- [@quiltydunn2023best] Quilty-Dunn, J., Porot, N., & Mandelbaum, E. (2023). The best game in town: The reemergence of the language-of-thought hypothesis across the cognitive sciences. *Behavioral and Brain Sciences*, 46, e261. https://doi.org/10.1017/S0140525X22002849 — verified (Crossref; online 6 Dec 2022; abstract checked)
- [@rafetseder2010counterfactual] Rafetseder, E., Cristi-Vargas, R., & Perner, J. (2010). Counterfactual reasoning: Developing a sense of "nearest possible world". *Child Development*, 81(1), 376–389. https://doi.org/10.1111/j.1467-8624.2009.01401.x — verified (Crossref, OpenAlex; abstract checked; claim corrected)
- [@rafetseder2013counterfactual] Rafetseder, E., Schwitalla, M., & Perner, J. (2013). Counterfactual reasoning: From childhood to adulthood. *Journal of Experimental Child Psychology*, 114(3), 389–404. https://doi.org/10.1016/j.jecp.2012.10.010 — verified (Crossref, OpenAlex; abstract checked)
- [@ratliff2008language] Ratliff, K. R., & Newcombe, N. S. (2008). Is language necessary for human spatial reorientation? Reconsidering evidence from dual task paradigms. *Cognitive Psychology*, 56(2), 142–163. https://doi.org/10.1016/j.cogpsych.2007.06.002 — verified (Crossref, PubMed; online July 2007; abstract checked; claim corrected)
- [@redshaw2016children] Redshaw, J., & Suddendorf, T. (2016). Children's and apes' preparatory responses to two mutually exclusive possibilities. *Current Biology*, 26(13), 1758–1762. https://doi.org/10.1016/j.cub.2016.04.062 — verified (Crossref, PubMed; abstract checked)
- [@rescorla2019language] Rescorla, M. (2019). The language of thought hypothesis. *Stanford Encyclopedia of Philosophy*. Metaphysics Research Lab, Stanford University (first published 28 May 2019; substantive revision 16 October 2023). https://plato.stanford.edu/entries/language-thought/ — verified (SEP page; section 6.1 and bibliography read; added in pass p90)
- [@rey2014innate] Rey, G. (2014). Innate and learned: Carey, mad dog nativism, and the poverty of stimuli and analogies (yet again). *Mind & Language*, 29(2), 109–132. https://doi.org/10.1111/mila.12044 — verified (Crossref, OpenAlex; abstract checked; claim corrected)
- [@riggs1998errors] Riggs, K. J., Peterson, D. M., Robinson, E. J., & Mitchell, P. (1998). Are errors in false belief tasks symptomatic of a broader difficulty with counterfactuality? *Cognitive Development*, 13(1), 73–90. https://doi.org/10.1016/S0885-2014(98)90021-1 — verified (Crossref, Semantic Scholar; abstract not available; hedged claim matches title)
- [@rips1994psychology] Rips, L. J. (1994). *The Psychology of Proof: Deductive Reasoning in Human Thinking*. MIT Press. https://doi.org/10.7551/mitpress/5680.001.0001 — verified (Crossref monograph record and chapter list; Open Library)
- [@rips2006giving] Rips, L. J., Asmuth, J., & Bloomfield, A. (2006). Giving the boot to the bootstrap: How not to learn the natural numbers. *Cognition*, 101(3), B51–B60. https://doi.org/10.1016/j.cognition.2005.12.001 — verified (Crossref, PubMed; abstract checked)
- [@rips2008numerical] Rips, L. J., Bloomfield, A., & Asmuth, J. (2008). From numerical concepts to concepts of number. *Behavioral and Brain Sciences*, 31(6), 623–642. https://doi.org/10.1017/S0140525X08005566 — verified (Crossref, PubMed; abstract checked; debate entry corrected)
- [@sablemeyer2021sensitivity] Sablé-Meyer, M., Fagot, J., Caparos, S., van Kerkoerle, T., Amalric, M., & Dehaene, S. (2021). Sensitivity to geometric shape regularity in humans and baboons: A putative signature of human singularity. *PNAS*, 118(16), e2023123118. https://doi.org/10.1073/pnas.2023123118 — verified (Crossref, PubMed; abstract checked)
- [@sablemeyer2022language] Sablé-Meyer, M., Ellis, K., Tenenbaum, J., & Dehaene, S. (2022). A language of thought for the mental representation of geometric shapes. *Cognitive Psychology*, 139, 101527. https://doi.org/10.1016/j.cogpsych.2022.101527 — verified (Crossref, PubMed; abstract checked)
- [@sablemeyer2025geometric] Sablé-Meyer, M., Benjamin, L., Potier Watkins, C., He, C., Pajot, M., Morfoisse, T., Al Roumi, F., & Dehaene, S. (2026). A geometric shape regularity effect in the human brain. *eLife*, 14, RP106464. https://doi.org/10.7554/eLife.106464.3 — corrected (Crossref: version of record published 12 Jan 2026; notes cited reviewed preprint v2, 10.7554/eLife.106464.2, 2025; key kept; abstract checked)
- [@sarnecka2007grammatical] Sarnecka, B. W., Kamenskaya, V. G., Yamana, Y., Ogura, T., & Yudovina, Y. B. (2007). From grammatical number to exact numbers: Early meanings of 'one', 'two', and 'three' in English, Russian, and Japanese. *Cognitive Psychology*, 55(2), 136–168. https://doi.org/10.1016/j.cogpsych.2006.09.001 — verified (Crossref, PubMed; abstract checked)
- [@sarnecka2008counting] Sarnecka, B. W., & Carey, S. (2008). How counting represents number: What children must learn and when they learn it. *Cognition*, 108(3), 662–674. https://doi.org/10.1016/j.cognition.2008.05.007 — verified (Crossref, PubMed; abstract checked)
- [@schick2007language] Schick, B., de Villiers, P., de Villiers, J., & Hoffmeister, R. (2007). Language and theory of mind: A study of deaf children. *Child Development*, 78(2), 376–396. https://doi.org/10.1111/j.1467-8624.2007.01004.x — verified (Crossref, PubMed; abstract checked; claim corrected)
- [@schneider2020children] Schneider, R. M., Sullivan, J., Marušič, F., Žaucer, R., Biswas, P., Mišmaš, P., Plesničar, V., & Barner, D. (2020). Do children use language structure to discover the recursive rules of counting? *Cognitive Psychology*, 117, 101263. https://doi.org/10.1016/j.cogpsych.2019.101263 — verified (Crossref, PubMed; abstract checked; claim corrected)
- [@schuwerk2025action] Schuwerk, T., Kampis, D., Alessandroni, N., et al. (ManyBabies 2 consortium) (2025). Action anticipation based on an agent's epistemic state in toddlers and adults. PsyArXiv preprint, version 2 (9 Sep 2025). https://doi.org/10.31234/osf.io/x4jbm_v2 — corrected (Crossref: the unversioned DOI 10.31234/osf.io/x4jbm resolves to the 2021 Stage 1 protocol without results; results with n = 703 adults and n = 521 toddlers are in v2; Aarhus University repository lists the article as accepted in *Child Development*, 2026, no DOI yet; abstract checked; claim corrected)
- [@shusterman2011cognitive] Shusterman, A., Lee, S. A., & Spelke, E. S. (2011). Cognitive effects of language on human navigation. *Cognition*, 120(2), 186–201. https://doi.org/10.1016/j.cognition.2011.04.004 — verified (Crossref, PubMed; abstract checked)
- [@siegal2006aphasia] Siegal, M., & Varley, R. (2006). Aphasia, language, and theory of mind. *Social Neuroscience*, 1(3–4), 167–174. https://doi.org/10.1080/17470910600985597 — verified (Crossref, PubMed PMID 18633785; abstract checked via OpenAlex; claim corrected: the review concerns ToM and grammar specifically)
- [@spaepen2011number] Spaepen, E., Coppola, M., Spelke, E. S., Carey, S. E., & Goldin-Meadow, S. (2011). Number without a language model. *PNAS*, 108(8), 3163–3168. https://doi.org/10.1073/pnas.1015975108 — verified (Crossref, PubMed PMID 21300893; abstract checked)
- [@spelke2003makes] Spelke, E. S. (2003). What makes us smart? Core knowledge and natural language. In D. Gentner & S. Goldin-Meadow (Eds.), *Language in Mind: Advances in the Study of Language and Thought* (pp. 277–312). MIT Press. https://doi.org/10.7551/mitpress/4117.003.0017 — corrected (pages: the MIT Press Crossref chapter record gives 277–312, not 277–311; editors, book title and year confirmed; no abstract online; thesis checked against Spelke 2017 and the summary in Bek, Blades & Siegal 2013, *Spatial Cognition & Computation*)
- [@spelke2017core] Spelke, E. S. (2017). Core knowledge, language, and number. *Language Learning and Development*, 13(2), 147–170. https://doi.org/10.1080/15475441.2016.1263572 — verified (Crossref, OpenAlex; abstract checked)
- [@spelke2022babies] Spelke, E. S. (2022). *What Babies Know: Core Knowledge and Composition, Volume 1*. Oxford University Press. https://doi.org/10.1093/oso/9780190618247.001.0001 — verified (Crossref book and chapter records; book abstract and the 'Language' and 'Beyond Core Knowledge' chapter abstracts checked; Crossref mislabels it an edited book)
- [@stiller2007perspective] Stiller, J., & Dunbar, R. I. M. (2007). Perspective-taking and memory capacity predict social network size. *Social Networks*, 29(1), 93–104. https://doi.org/10.1016/j.socnet.2006.04.001 — verified (Crossref; abstract elided by the publisher in all indexes consulted; claim matches the title and citing papers)
- [@suddendorf2007evolution] Suddendorf, T., & Corballis, M. C. (2007). The evolution of foresight: What is mental time travel, and is it unique to humans? *Behavioral and Brain Sciences*, 30(3), 299–313. https://doi.org/10.1017/S0140525X07001975 — verified (Crossref, PubMed PMID 17963565; abstract checked)
- [@sullivan1994preschoolers] Sullivan, K., Zaitchik, D., & Tager-Flusberg, H. (1994). Preschoolers can attribute second-order beliefs. *Developmental Psychology*, 30(3), 395–402. https://doi.org/10.1037/0012-1649.30.3.395 — verified (Crossref, OpenAlex; abstract checked)
- [@twyman2007penetrating] Twyman, A., Friedman, A., & Spetch, M. L. (2007). Penetrating the geometric module: Catalyzing children's use of landmarks. *Developmental Psychology*, 43(6), 1523–1530. https://doi.org/10.1037/0012-1649.43.6.1523 — verified (Crossref, OpenAlex; abstract checked)
- [@varley2000evidence] Varley, R., & Siegal, M. (2000). Evidence for cognition without grammar from causal reasoning and 'theory of mind' in an agrammatic aphasic patient. *Current Biology*, 10(12), 723–726. https://doi.org/10.1016/S0960-9822(00)00538-8 — verified (Crossref, PubMed PMID 10873809; abstract checked)
- [@varley2001severe] Varley, R., Siegal, M., & Want, S. C. (2001). Severe impairment in grammar does not preclude theory of mind. *Neurocase*, 7(6), 489–493. https://doi.org/10.1093/neucas/7.6.489 — verified (Crossref, PubMed PMID 11788740; abstract checked)
- [@varley2005agrammatic] Varley, R. A., Klessinger, N. J. C., Romanowski, C. A. J., & Siegal, M. (2005). Agrammatic but numerate. *PNAS*, 102(9), 3519–3524. https://doi.org/10.1073/pnas.0407470102 — verified (Crossref, PubMed PMID 15713804; abstract checked)
- [@varley2014reason] Varley, R. (2014). Reason without much language. *Language Sciences*, 46, 232–244. https://doi.org/10.1016/j.langsci.2014.06.012 — verified (Crossref; abstract checked via Semantic Scholar; claim corrected to add the review's counter-evidence)
- [@wang2015representation] Wang, L., Uhrig, L., Jarraya, B., & Dehaene, S. (2015). Representation of numerical and sequential patterns in macaque and human brains. *Current Biology*, 25(15), 1966–1974. https://doi.org/10.1016/j.cub.2015.06.035 — verified (Crossref, PubMed PMID 26212883; abstract checked)
- [@watumull2024language] Watumull, J. (2024). Language is a "quite useless" tool: A rejoinder to Fedorenko, Piantadosi, and Gibson's "Language is primarily a tool for communication rather than thought". *Biolinguistics*, 18, e15229. https://doi.org/10.5964/bioling.15229 — verified (Crossref; full text checked; Challenge 5 claim corrected: the rejoinder argues from the competence/performance distinction, not that the language network reflects externalisation)
- [@willems2011communicating] Willems, R. M., Benn, Y., Hagoort, P., Toni, I., & Varley, R. (2011). Communicating without a functioning language system: Implications for the role of language in mentalizing. *Neuropsychologia*, 49(11), 3130–3135. https://doi.org/10.1016/j.neuropsychologia.2011.07.023 — verified (Crossref, PubMed PMID 21810434; abstract checked)
- [@wilson2023recursive] Wilson, R., Hruby, A., Perez-Zapata, D., van der Kleij, S. W., & Apperly, I. A. (2023). Is recursive "mindreading" really an exception to limitations on recursive thinking? *Journal of Experimental Psychology: General*, 152(5), 1454–1468. https://doi.org/10.1037/xge0001322 — verified (Crossref, PubMed PMID 36892903; abstract checked; UK samples confirmed in the PsyArXiv version)
- [@wimmer1983beliefs] Wimmer, H., & Perner, J. (1983). Beliefs about beliefs: Representation and constraining function of wrong beliefs in young children's understanding of deception. *Cognition*, 13(1), 103–128. https://doi.org/10.1016/0010-0277(83)90004-5 — verified (PubMed PMID 6681741 lists both authors; Crossref lists only Wimmer; no abstract online)
- [@wynn1990children] Wynn, K. (1990). Children's understanding of counting. *Cognition*, 36(2), 155–193. https://doi.org/10.1016/0010-0277(90)90003-3 — verified (Crossref, PubMed PMID 2225756; abstract checked)
- [@wynn1992children] Wynn, K. (1992). Children's acquisition of the number words and the counting system. *Cognitive Psychology*, 24(2), 220–251. https://doi.org/10.1016/0010-0285(92)90008-P — verified (Crossref; no abstract online; longitudinal Give-a-Number design and one-at-a-time learning confirmed via citing papers)

### Seed-list corrections

- Monti, Parsons & Osherson 2009 appeared in *PNAS* 106:12554–12559, not *Psychological
  Science*; the *Psychological Science* paper by the same authors is 2012 ("Thought beyond
  language", 23:914–922). Both are cited.
- Hauser 2009 is *Nature* 460:190–196. His four capacities are "generative computation",
  "mental symbols", "promiscuous interfaces" and "abstract thought"; the brief's
  "promiscuous combination" paraphrases the third.
- Kean et al. on logical reasoning appeared in *PNAS* in 2026 (not only the 2025 bioRxiv
  preprint).
- Corballis, *The Recursive Mind*, is Princeton University Press 2011; Crossref indexes the
  2014 revised edition.
- Seeds Fedorenko & Varley 2016 and Fedorenko, Piantadosi & Gibson 2024 confirmed as
  stated; Amalric & Dehaene 2019 confirmed as *NeuroImage* 189:19–31.
- Sablé-Meyer et al. 2022 confirmed as *Cognitive Psychology* 139:101527; Planton et al.
  2021 and Al Roumi et al. 2021 confirmed. No seed was dropped.
