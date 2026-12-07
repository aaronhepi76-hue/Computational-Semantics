---
id: "04"
slug: animal_number_logic_relations
title: Core number, abstract relations and logical inference in non-human animals
cluster: B
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, Consensus, PubMed, Crossref, OpenAlex]
queries:
  - "Meck Church 1983 mode control model counting timing"
  - "Brannon Terrace 1998 ordering numerosities monkeys"
  - "Cantlon Brannon basic math monkeys"
  - "number-space mapping newborn chick comment"
  - "Howard honeybees zero addition subtraction symbolic numerosity comment reply"
  - "MaBouDi non-numerical strategies bees; sequential scanning bumblebees"
  - "Nieder Freedman Miller quantity prefrontal; supramodal numerosity; crow endbrain number neurons; numerosity zero"
  - "number neurons numerically naive crows monkeys chicks"
  - "Wallis Anderson Miller abstract rules; Bongard Nieder mathematical rules; Veit Nieder rule neurons crows"
  - "Gallistel Gelman 2000 from reals to integers"
  - "Giurfa sameness difference bees; Avargues-Weber two concepts; Guiraud high-speed videography"
  - "Martinho Kacelnik ducklings comment Hupe Langbein Puppe"
  - "Smirnova crows analogical reasoning relational matching; Fagot Thompson baboons; Thompson Oden Boysen"
  - "Wasserman entropy same-different pigeons; Katz Wright set size"
  - "Murphy Mondragon rule learning rats; Corballis do rats learn rules"
  - "transitive inference pinyon jays; fish social rank; social complexity corvids lemurs; paper wasps"
  - "transitive inference associative value monkeys Gazes; Jensen reward associations betasort"
  - "Call 2004 inferences exclusion great apes; avoid the empty cup"
  - "disjunctive syllogism monkeys Ferrigno commentary Gautam Suddendorf Redshaw"
  - "Mody Carey disjunctive syllogism; Pepperberg Griffin 4-cup; Engelmann chimpanzees reason logically; Jones Call 4-cup"
  - "Penn Holyoak Povinelli Darwin's mistake commentaries"
  - "Dehaene symbols mental programs; Sable-Meyer geometric regularity baboons"
  - "p90 (2026-12-07): OpenAlex W3110194620 and Crossref-deposited references citing Rozin 1976"
  - "p90: Veit and Nieder 2013 full text (nature.com/articles/ncomms3878)"
  - "p90: PubMed, Consensus and web searches for single-neuron same/different, match/nonmatch or sameness coding in birds (NCL, pigeon, crow, chick, songbird) and insects (honeybee, Drosophila, mushroom body)"
related_topics: ["01", "03", "05", "06", "07", "08", "13"]
---

# Core number, abstract relations and logical inference in non-human animals

## Scope

This note reviews comparative evidence that non-human animals compute over symbol-like
primitives in three domains: (i) **number** (numerosity, ordinal structure, arithmetic,
zero, number–space mapping), including the single-neuron codes for number in primates,
corvids, chicks, fish and insects; (ii) **abstract relations and rules** (same/different,
relational matching-to-sample, spatial relational concepts, abstract rule neurons, simple
sequence rules); and (iii) **logical inference** (transitive inference, inference by
exclusion and the disjunctive syllogism). It closes with the question that ties the three
together for the review's research question RQ2 and the human-singularity question RQ3:
whether animal competences are **domain-restricted** adaptive specialisations or
domain-general symbolic operations, with Penn, Holyoak and Povinelli's (2008)
"relational reinterpretation" hypothesis as the anchor [@penn2008darwinsa].

Left to other notes (cross-referenced by id): navigation, dead reckoning, interval timing
and geometric reorientation (03); infant core number, object files and infant logic (05);
how language, Merge and bootstrapping combine core systems in humans (06); sequence,
recursion and artificial-grammar learning across species, including the crow recursion
work (07); how symbols and variables could be stored and bound in neural tissue,
including Gallistel's read/write memory argument (08); internal debates of the symbolic
camp at the level of the whole architecture (13).

Framing (charter §4.1): associative "value transfer", reinforcement-learning and
small-network accounts appear below only as targets of specific refutations, in one or two
sentences each. Honesty clause (charter §4.2): every landmark claim that has drawn a
published methodological challenge, failed replication or retraction is flagged.

## Key findings

### A. Number: behaviour and representational format

1. Rats discriminate the number of auditory cycles and the duration of a signal with
   equal ratio sensitivity; methamphetamine shifts both psychophysical functions leftward
   by about 10%; cross-modal transfer is similar for number and duration; and one count
   maps onto roughly 200 ms. Meck and Church proposed a single accumulator operating in
   "counting" or "timing" mode. [Marr:A] [Evidence:behavioural]
   [@meck1983mode]
2. Rats rewarded for pressing one lever at least a required number of times before
   pressing a second lever (a premature switch reset the count) produced run lengths
   whose distribution shifted with the required number, an early demonstration of
   numerical control of behaviour; whether number rather than elapsed time controlled
   the runs was not established by the sources checked [corrected by verifier]. [Marr:A]
   [Evidence:behavioural] [@platt1971localization]
3. Rhesus monkeys trained to order numerosities 1–4 (with size, shape and colour varied
   to remove non-numerical cues) spontaneously ordered novel pairs drawn from 5–9 without
   reward, showing an ordinal numerical scale that extends beyond the training set.
   [Marr:A] [Evidence:behavioural] [@brannon1998ordering]
4. The same ordering rule extended to 10, 15, 20 and 30, and accuracy and latency in both
   monkeys and humans were governed by the ratio of the two values, which the authors take
   as evidence for a single evolutionarily shared nonverbal system with no upper limit.
   [Marr:A] [Evidence:comparative] [@cantlon2006shared]
5. Monkeys add the numerosities of two sequentially presented sets and choose the array
   approximating the sum, with the same ratio-dependent error pattern as college students
   tested nonverbally on the same task. [Marr:A] [Evidence:comparative]
   [@cantlon2007basic]
6. Monkeys taught to associate 26 arbitrary symbols with 0–25 drops of juice combined
   pairs of symbols and transferred the ability to a novel symbol set, i.e., they
   operated on learned arbitrary tokens as operands rather than memorising each
   combination; the scaling of the combined values was neither linear nor logarithmic
   but relative and shifting. [Marr:A] [Evidence:behavioural] [@livingstone2014symbol]
7. Pigeons compared a constant number with the number remaining after a subtraction;
   the results fit a linear subjective number scale with scalar variability rather than a
   logarithmically compressed scale. Dehaene contested the inference and the authors
   replied. [Marr:A] [Evidence:behavioural]
   [@brannon2001numerical; @dehaene2001subtracting; @gallistel2001response]
8. Gallistel and Gelman's synthesis: the nonverbal counting process represents countable
   quantity by real-valued magnitudes with scalar variability, apparently the same
   magnitudes that represent duration; a discrete increment defines "next" magnitudes for
   countable quantities, whereas continuous accumulation yields a dense ordering; and
   countable and uncountable magnitudes are combined arithmetically (for example to
   compute expected income from a foraging patch). On this view the animal's primitive
   arithmetic machinery operates on real numbers, and integers are a later, derivative
   representation. [Marr:C/A] [Evidence:theoretical] [@gallistel2000nonverbal]
9. Language-trained or numeral-trained animals map arbitrary discrete labels onto
   cardinal values: the chimpanzee Ai labelled set sizes with Arabic numerals and was
   later trained on ordinal use and a zero symbol; the chimpanzee Sheba summed food
   arrays and, without training on combination, summed Arabic numerals placed at
   locations. [Marr:A] [Evidence:behavioural]
   [@matsuzawa1985use; @biro2001use; @boysen1989numerical]
10. The Grey parrot Alex comprehended English number labels for subsets within
    heterogeneous arrays (>80% correct, unaffected by mass or contour) and used "none" for
    absence of a quantity; after being taught only the labels for Arabic numerals 7 and 8
    and their order relative to 6, he inferred the labels for sets of seven and eight items.
    Pepperberg and Carey interpret this as constructing cardinal meanings from ordinal
    position on a count list, a step that in children belongs to the bootstrapping of
    the integers (see 06). [Marr:A] [Evidence:behavioural]
    [@pepperberg2005number; @pepperberg2006grey; @pepperberg2012further; @pepperberg2012grey]
11. Rhesus monkeys spontaneously treat empty sets as the lowest value on the numerical
    continuum, with distance effects, in matching and ordering tasks. [Marr:A]
    [Evidence:behavioural] [@merritt2009empty]
12. Honeybees trained on "greater than" or "less than" with 1–6 elements placed the empty
    set below one; bees also learned to use blue and yellow as cues for "add one" and
    "subtract one" and solved novel problems. [Marr:A] [Evidence:behavioural]
    [@howard2018numerical; @howard2019numerical]
13. Bees learned to match two signs to the numerosities two and three, and vice versa,
    and transferred to new element types, **but failed to reverse the mapping**: a bee
    trained sign-to-number could not perform number-to-sign. The authors conclude that the
    association was task-specific, but also that an insect brain can meet the basic
    requirement for numerical symbolic representation [corrected by verifier]. On this
    note's reading, the failed reversal is a direct behavioural marker of a
    non-bidirectional, non-symbolic "label" (see KQ7). [Marr:A]
    [Evidence:behavioural] [@howard2019symbolic]
14. Three-day-old chicks familiarised with five elements associated two with the left and
    eight with the right, and the same eight with the left when the familiarisation number
    was 20, suggesting a relative number–space mapping before any cultural experience; a
    later study controlling individual lateral biases reached the same conclusion.
    Rhesus monkeys also map number onto space. [Marr:A]
    [Evidence:behavioural]
    [@rugani2015number; @rugani2020numerical; @drucker2014rhesus]
15. Number sensitivity reaches far down the animal kingdom: flies spontaneously prefer
    larger sets in a ratio-dependent way, can learn to reverse that preference, and
    silencing lobula columnar LC11 neurons reduces the preference; zebrafish show
    numerosity-change-specific immediate-early-gene activation in a pallial region.
    [Marr:A/I] [Evidence:behavioural; neurophysiological]
    [@bengochea2023numerical; @messina2022neurons]
16. Humans, monkeys and numerate and innumerate Tsimane' adults are all spontaneously
    biased to categorise sets by number rather than surface area, but the bias is
    stronger in humans and grows with mathematical experience, i.e., the shared system is
    amplified, not created, by symbolic numeracy. [Marr:A] [Evidence:comparative]
    [@ferrigno2017universal]
17. Crows flexibly produced one to four vocalisations to arbitrary cues associated with
    numbers; the acoustics of the first call predicted the total, indicating planning of a
    numerically specified sequence. [Marr:A] [Evidence:behavioural] [@liao2024crows]

### B. Number: neural codes

18. In monkeys judging whether two successive displays had the same number of items,
    many lateral prefrontal neurons were tuned to a preferred numerosity irrespective of
    the displays' physical appearance; their overlapping tuning curves explain the
    numerical distance and size effects. [Marr:A/I] [Evidence:neurophysiological]
    [@nieder2002representation]. The link to the algorithmic level is the inference that
    a bank of overlapping, ratio-scaled filters implements a compressed analog magnitude
    code [@nieder2003coding].
19. Numerosity-selective neurons are found in the fundus of the intraparietal sulcus as
    well as in prefrontal cortex, forming a parieto-frontal network; parietal neurons
    encode both sequentially and simultaneously presented numerosities. [Marr:I]
    [Evidence:neurophysiological]
    [@nieder2004parietofrontal; @nieder2006temporal; @nieder2009representation]
20. Two neural codes coexist: monotonic "summation" coding (for example in area LIP) and
    tuned "labelled-line" number neurons; parietal neurons also encode the number of
    self-generated actions. [Marr:I] [Evidence:neurophysiological; review]
    [@roitman2007monotonic; @sawamura2002numerical; @nieder2016neuronal]
21. Some prefrontal and parietal neurons respond to the number of auditory pulses and
    visual items alike (supramodal), and in crows a format-specific code during encoding
    gives way to a format-independent numerosity code during memory. Both findings
    indicate an abstract number representation that is not tied to modality or format.
    [Marr:A/I] [Evidence:neurophysiological]
    [@nieder2012supramodal; @ditz2020formatdependent]
22. Number neurons are present in animals never trained on number: in monkeys
    performing an unrelated task, in numerically naive crows, and in young domestic chicks
    (caudal nidopallium). This points to an inborn or early-maturing code rather than one
    created by training. [Marr:I] [Evidence:neurophysiological]
    [@viswanathan2013neuronal; @wagener2018neurons; @kobylkov2022number]
23. Crows' nidopallium caudolaterale (NCL), which evolved independently of the
    mammalian neocortex, contains numerosity-tuned neurons with logarithmically
    compressed tuning that closely resemble primate prefrontal number neurons; crow
    sensorimotor neurons also translate a perceived number into a planned number of
    pecks. Nieder argues that the code arose by convergent evolution. [Marr:I]
    [Evidence:neurophysiological; review]
    [@ditz2015neurons; @kirschhock2022number; @nieder2021evolutionary]
24. Empty sets: ventral intraparietal neurons treat the empty set as a category distinct
    from countable numerosities, whereas prefrontal neurons place it next to one on the
    continuum with distance and size effects. In crows, NCL neurons tuned to zero show the
    same distance effects. Nieder frames this as a cognitive precursor of the zero
    concept. [Marr:A/I] [Evidence:neurophysiological; review]
    [@ramirezcardenas2016neuronal; @kirschhock2021behavioral; @nieder2016representing]
25. After long training to associate visual shapes with numerosities, many monkey
    prefrontal neurons (but few parietal neurons) responded to the shapes according to
    their associated numerical value. This is the best single-cell evidence for how an
    arbitrary sign can come to carry numerical content in a non-linguistic brain.
    [Marr:A/I] [Evidence:neurophysiological] [@diester2007semantic]
26. Gallistel objects that tuned firing-rate codes do not by themselves explain how a
    number is stored and carried forward in memory for later computation; he sketches a
    fixed-point (two's-complement) code and argues it is easier to implement in
    cell-intrinsic molecules than in plastic synapses (detail in 08). [Marr:I]
    [Evidence:theoretical] [@gallistel2018finding; @gallistel2009memory]

### C. Abstract rules and relations

27. Monkeys switched between "match" and "non-match" rules cued independently of the
    pictures, generalised to new pictures, and the most common prefrontal activity encoded
    the currently active abstract rule. Monkeys switching between "greater than" and
    "less than" for numerosities generalised to new set sizes, and the numerical rule was
    the most prevalent selectivity among randomly sampled prefrontal neurons (90 of 484,
    about 19%), with purely sensory and memory activity almost absent [corrected by
    verifier]. Crows switching between "match" and "nonmatch" rules in a delayed
    match/nonmatch-to-sample task generalised to trial-unique pictures, and crow NCL
    neurons encode the active rule while abstracting over sample images and the modality
    of the rule cue [rules named by verifier, 2026-12-07]. [Marr:A/I]
    [Evidence:neurophysiological]
    [@wallis2001single; @bongard2010basic; @veit2013abstract]
28. Honeybees learned delayed matching- and non-matching-to-sample in a Y-maze and
    transferred the rule to novel stimuli and to a different sensory modality (odour to
    colour). [Marr:A] [Evidence:behavioural] [@giurfa2001concepts]
29. Bees simultaneously learned a spatial relation (above/below or left/right) and a
    "difference" relation and transferred to novel stimuli that offered the best match to
    the conjunction of both concepts. [Marr:A] [Evidence:behavioural]
    [@avarguesweber2012simultaneous; @avarguesweber2013conceptual; @giurfa2021learning]
30. Newly hatched mallard ducklings briefly exposed to a pair of objects that were the
    same or different in shape or colour later preferred to follow novel pairs that
    instantiated the imprinted relation, without any reinforcement. [Marr:A]
    [Evidence:behavioural] [@martinho2016ducklings]. Young chicks spontaneously
    generalise abstract patterns to new elements [@versace2017spontaneous].
31. Hooded crows trained only on identity matching-to-sample spontaneously performed
    relational matching-to-sample (choose BB for sample AA, EF for sample CD), the first
    spontaneous relational matching in a non-primate; related work extends relational
    matching to parrots. [Marr:A] [Evidence:behavioural]
    [@smirnova2015crows; @obozova2015analogical; @smirnova2021crows]
32. Relational matching in primates: the language-trained chimpanzee Sarah solved
    analogy problems [@premack1983codes]; chimpanzees with only token training (no
    language) matched relations between relations without differential reinforcement
    [@thompson1997languagenaive]; Thompson and Oden argued that monkeys are
    "paleological" (identity by shared features) and that only apes and humans judge
    relations between relations [@thompson2000categorical]; but 6 of 29 symbol-naive
    Guinea baboons learned two-item relational matching and 5 transferred it to novel
    exemplars [@fagot2011generalized]. [Marr:A] [Evidence:comparative]
33. Abstract-concept learning in same/different tasks depends on the number of training
    exemplars: transfer to novel items rose from chance after 8-item training to complete
    after 128 items in rhesus monkeys, and from 51% to 85% as pigeons' training set grew
    from 8 to 1,024 items. The authors argue for quantitative, not qualitative, species
    differences. [Marr:A] [Evidence:comparative]
    [@katz2002mechanisms; @katz2006same]
34. Without competing object matches, chimpanzees and bonobos (*Pan*) and three-year-old
    children spontaneously used relational similarity in a spatial mapping task, the
    children more so; when object matches competed, only children were strongly drawn to
    them, so the authors conclude that the human–ape relational gap is not explained by
    apes' attention to objects [corrected by verifier]. [Marr:A] [Evidence:comparative] [@christie2016sensitivity]
35. Rats learned that XYX sequences differed from XXY and YXX and transferred the
    discrimination to sequences built from novel stimuli. [Marr:A] [Evidence:behavioural]
    [@murphy2008rule]. The parallel claim for cotton-top tamarins
    [@hauser2002rule] has been **retracted** and must not be used (see Challenges).

### D. Logical inference

36. Transitive inference (TI): after training on adjacent premise pairs (A>B, B>C,
    C>D, D>E), squirrel monkeys and pigeons chose B over D on the novel non-adjacent test
    [@mcgonigle1977monkeys; @vonfersen1991transitive]; the result has since been reported
    in many vertebrates [@vasconcelos2008transitive] and in Polistes paper wasps, which the
    authors relate to their social hierarchies [@tibbetts2019transitive]. [Marr:A]
    [Evidence:comparative]
37. TI in social settings: pinyon jays inferred their own dominance relative to a
    stranger they had watched interacting with known birds; male cichlid fish
    (*Astatotilapia burtoni*) that only watched fights between rivals inferred the implied
    hierarchy. Grosenick and colleagues conclude that a universal TI mechanism is unlikely
    and that animals probably use "multiple domain-specific representations"
    [corrected by verifier]. [Marr:C/A]
    [Evidence:behavioural] [@pazymino2004pinyon; @grosenick2007fish]
38. Social complexity predicts TI on arbitrary, non-social stimuli across species pairs:
    highly social pinyon jays learned the TI series faster and more accurately than
    western scrub-jays, and the more gregarious ring-tailed lemur outperformed the
    mongoose lemur when premise pairs were trained in random order. After a correction
    procedure that presented the premise pairs in serial order, the two lemur species
    performed equally, so MacLean and colleagues place the difference in a predisposition
    to organise items along a linear dimension, not in the ability to make transitive
    inferences [corrected by verifier]. [Marr:C] [Evidence:comparative]
    [@bond2003social; @maclean2008social]
39. Rhesus monkeys' TI choices did not correlate with independently measured associative
    values of the items; large manipulations of value affected only some pairings; and
    monkeys linked two separately learned 7-item lists into one 14-item list after a single
    linking pair, which associative value cannot explain. When reward magnitudes were set
    so that maximising expected reward conflicted with list order, monkeys still learned
    the order-based choices, which model-free reinforcement algorithms cannot achieve.
    [Marr:A] [Evidence:behavioural]
    [@gazes2012cognitive; @jensen2019reward; @jensen2015implicit]
40. Hippocampal-system lesions in rats spare learning of the premise pairs but impair
    the transitive (B vs D) judgment, implicating a relational memory system in the
    inference. [Marr:I] [Evidence:lesion] [@dusek1997hippocampus]
41. Inference by exclusion: great apes (four species) chose the baited cup when only the
    empty cup was shown or shaken silently, and controls ruled out attraction to noise and
    learned cue use [@call2004inferences]; in the Premack procedure (two different
    foods hidden, then one seen being eaten) only one of four chimpanzees in the original
    study chose the container still holding food [@premack1994levels] [corrected by
    verifier]; in Call's version apes inferred which food remained hidden, but not when
    an arbitrary chip stood for the removed item, with performance rising with age
    [@call2006inferences]; three-cup tasks argue against a simple
    "avoid the empty cup" rule [@call2022avoid]. Ravens (more than keas) and Grey parrots also
    choose by exclusion [@schloegl2009see; @pepperberg2013reasoning]. [Marr:A]
    [Evidence:comparative]
42. Restricted exclusion: dogs found a hidden toy by exclusion only when social cues
    (gesture, gaze) and simple discriminative cues (container movement) were absent; their
    pre-existing biases for social cues override the inference. In a computerised
    exclusion test, half of the dogs and almost all humans but none of the pigeons
    inferred class membership of a novel stimulus by excluding a known negative.
    [Marr:A] [Evidence:comparative] [@erdohegyi2007doglogic; @aust2008inferential]
43. The four-cup test separates the disjunctive syllogism (A or B; not A; therefore B)
    from "avoid the empty cup": 3- to 5-year-olds pass, 2.5-year-olds do not, which led
    Mody and Carey to suggest that animals' and infants' two-cup successes may be
    non-deductive. [Marr:C/A] [Evidence:developmental] [@mody2016emergence]
44. A Grey parrot (Griffin) passed both the 3-cup and 4-cup tasks, outperforming
    5-year-olds, and controls excluded a learned "choose the cup next to the empty one"
    strategy [@pepperberg2019logical]. Baboons in a modified 4-cup task gave evidence that
    Ferrigno and colleagues interpret as reasoning through the whole disjunctive syllogism
    without language [@ferrigno2021reasoning]. [Marr:C/A] [Evidence:behavioural]
45. In a registered report, 16 chimpanzees were above chance in the 2-cup task but not in
    the 3-cup task, and chose the logically correct option more often in test than control
    trials of the 4-cup task; the authors judge the results "most consistent with
    non-deductive accounts" [@engelmann2023chimpanzees]. In 24 zoo-housed apes of all four
    species, the group adjusted its 4-cup 2-item choices adaptively but did better when the
    revealed cup was empty ("not A, so B") than when it was baited ("A, so not B"); in a
    second experiment (the 9 apes that passed, plus 9 naive chimpanzees), standard-trial
    performance broke down once control trials reversing the correct response were added,
    so if the apes used logic they could not apply it flexibly, and the authors doubt that
    the 4-cup 2-item task is a suitable test of ape reasoning [@jones2025contrasting]
    [corrected by verifier]. Yet
    chimpanzees given a post-decision wager accepted a smaller certain reward more often
    after occluded than visible baiting and updated choices when shown the contents of the
    unchosen cup [@jones2024chimpanzees]; and in a new method they prepared for two
    alternative possibilities [@engelmann2021chimpanzees]. [Marr:A]
    [Evidence:behavioural]

### E. Integration: the discontinuity hypothesis and domain restriction

46. Penn, Holyoak and Povinelli argue that animals approximate only the lower rungs of a
    physical symbol system: they represent perceptually grounded first-order relations
    but not higher-order, role-governed relations that can be systematically recombined
    across domains; the gap pervades nearly every domain and is deeper than language or
    culture alone explains; they propose a representational-level specification and point
    to symbolic-connectionist models (the LISA/DORA family, see 08) as the mechanism.
    [Marr:A] [Evidence:theoretical; review] [@penn2008darwinsa; @penn2008darwinsb;
    @penn2007causal]
47. Premack, reviewing teaching, short-term memory, causal reasoning, planning,
    deception, transitive inference, theory of mind and language, finds that in each case
    animal–human similarities are small and dissimilarities large. [Marr:C]
    [Evidence:review] [@premack2007human]
48. Analog magnitude states violate the Generality Constraint: they do not recombine
    with other concepts in the systematic way that conceptual thoughts do, so they carry
    non-conceptual content even in cognition. [Marr:A] [Evidence:theoretical]
    [@beck2012generality; @beck2015analogue]
49. Baboons, unlike humans of every population tested (including unschooled Himba adults
    and kindergartners), show no geometric-regularity effect when finding an intruder among
    quadrilaterals, even after extensive training; human behaviour was fitted by a symbolic
    model of Euclidean properties. Dehaene and colleagues generalise this to the
    hypothesis that humans, unlike other primates, possess multiple discrete,
    recursively compositional "languages of thought" in mathematics, music and shape.
    [Marr:A] [Evidence:comparative; review]
    [@sablemeyer2021sensitivity; @dehaene2022symbols]
50. In a nonverbal task, humans show asymmetric space-to-time interference (space affects
    time judgments more than the reverse), whereas rhesus monkeys show symmetric
    bidirectional interference; the cross-domain mapping of time onto space therefore
    takes a different form in humans. [Marr:A] [Evidence:comparative]
    [@merritt2010monkeys]

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------|------|--------|
| meck1983mode | Psychophysical bisection for number vs duration | Rats | Number of auditory cycles vs signal duration; methamphetamine; auditory-to-cutaneous transfer | Equal 4:1 ratio sensitivity; same drug shift; 1 count ≈ 200 ms | A single magnitude-generating accumulator serves number and time | A | single study (paradigm widely reused) |
| brannon1998ordering | Ordinal touch-screen task | Rhesus macaques (2) | Train 1–4 ascending with non-numerical cues varied; test 5–9 unrewarded | Correct ordering of novel numerosities | Ordinal scale generalising beyond training | A | replicated (cantlon2006shared extends to 30) |
| cantlon2007basic | Nonverbal addition | Rhesus macaques; college students | Two sets shown sequentially; choose array matching sum | Approximate addition with same ratio signature as humans | Arithmetic operations over magnitudes, shared with humans | A | replicated (conceptually: livingstone2014symbol) |
| livingstone2014symbol | Symbol–reward addition | Rhesus macaques | 26 symbols = 0–25 drops; choose larger symbol pair sum; new symbol set | Combined symbol values; transferred to new symbols | Arbitrary tokens used as operands | A | single study |
| brannon2001numerical | "Number-left" subtraction | Pigeons | Constant vs number remaining after subtraction | Linear scale with scalar variability | Magnitudes behave as arithmetic operands | A | contested (dehaene2001subtracting) |
| pepperberg2012grey | Numeral list to cardinal value | Grey parrot (Alex, n = 1) | Taught labels for numerals 7, 8 and their order relative to 6 | Inferred labels for sets of 7 and 8 | Discrete labels; ordinal-to-cardinal inference | A | single study |
| pepperberg2005number | Vocal number comprehension | Grey parrot (Alex) | "What colour [number]?" with heterogeneous subsets | >80% correct; "none" for absent quantity | Discrete number labels; zero-like category | A | single study |
| merritt2009empty | Matching and ordering with empty sets | Rhesus macaques | Non-differentially reinforced empty-set probes | Empty sets ordered below 1 with distance effects | Zero-like value on the numerical continuum | A | replicated (crows: kirschhock2021behavioral) |
| howard2018numerical | Greater/less-than, Y-maze | Honeybees | Train 1–6 elements; test with empty set | Empty set placed below one | Zero-like value in an insect | A | single study (mechanism contested; see Challenges) |
| howard2019numerical | Colour-cued arithmetic | Honeybees | Blue = add one, yellow = subtract one | Solved novel problems above chance | Colour cues used as operators | A | single study |
| howard2019symbolic | Sign–numerosity matching | Honeybees | N-shape/T-shape matched to 2/3, then reversal | Learned and transferred; **failed to reverse** | Non-bidirectional, task-bound label | A | contested (shaki2020nothing; howard2020reply) |
| rugani2015number | Spatial–numerical association | Domestic chicks, 3 days | Target 5 vs test 2/8; target 20 vs test 8 | Small left, large right, relative to target | Number–space mapping before culture | A | contested (comments; nunez2017ancestral); response rugani2020numerical |
| nieder2002representation | Delayed numerosity match + single units | Rhesus PFC | Displays controlled for area, density, shape | Neurons tuned to preferred numerosity | Abstract numerosity categories in neurons | A/I | replicated (many labs and species) |
| nieder2012supramodal | Auditory/visual numerosity in one session | Rhesus PFC, VIP | Pulses vs items | Neurons selective for number across modality | Amodal number code | I | replicated (crows: ditz2020formatdependent) |
| ditz2015neurons | Delayed numerosity match + single units | Carrion crows, NCL | As in primates | Tuned, log-compressed number neurons | Convergent implementation without neocortex | I | replicated (wagener2018neurons; kirschhock2021behavioral) |
| viswanathan2013neuronal; wagener2018neurons; kobylkov2022number | Recording in numerically naive animals | Rhesus; crows; chicks | No numerical training | Spontaneous numerosity tuning | Code not created by training | I | replicated (three taxa) |
| ramirezcardenas2016neuronal | Empty set + single units | Rhesus VIP and PFC | Empty sets vs 1–4 | VIP: empty set as category; PFC: on continuum | Graded transformation of "nothing" into a quantity | A/I | replicated (crows: kirschhock2021behavioral) |
| diester2007semantic | Sign–numerosity association + single units | Rhesus PFC, IPS | Long training on shapes = numerosities | PFC "association neurons" code shape's numerical value | Arbitrary sign acquires numerical content | A/I | single study |
| wallis2001single | Match/non-match rule switching | Rhesus PFC | Rule cue independent of pictures; new pictures | Rule-selective neurons predominate | Abstract rule held as a variable over stimuli | A/I | replicated (bongard2010basic; veit2013abstract) |
| giurfa2001concepts | DMTS / DNMTS in Y-maze | Honeybees | Transfer to new stimuli and modality | Same and different rules transferred | Relational concept in an insect | A | contested (mechanism: cope2018abstract; defended giurfa2021learning) |
| avarguesweber2012simultaneous | Dual-concept transfer | Honeybees | Spatial relation + difference | Transfer to best conjunctive match | Combination of two relations | A | contested (guiraud2018highspeed) |
| martinho2016ducklings | Filial imprinting on relations | Mallard ducklings | Imprint on same/different pair; test novel pairs | Followed novel pairs with imprinted relation | Spontaneous relational concept without reinforcement | A | contested (hupe2017comment; langbein2017comment) |
| smirnova2015crows | Relational MTS after identity MTS only | Hooded crows | Novel relational test trials | Spontaneous relational matching | Relations between relations without RMTS training | A | replicated in other birds by same lab (obozova2015analogical) |
| thompson1997languagenaive | Conceptual MTS | Chimpanzees with token training | Non-differential reinforcement | Matched relations between relations | Token experience, not language, enables RMTS | A | replicated (fagot2011generalized, baboons with training) |
| katz2006same | Set-size same/different | Pigeons (rhesus: katz2002mechanisms) | Training sets 8 → 1,024 | Transfer 51% → 85% | Abstract concept depends on exemplar breadth | A | replicated |
| young1997entropy | 16-icon same/different arrays | Pigeons | Mixture arrays | Responding tracks array entropy | Perceptual-variability alternative to relational symbols | A | replicated (fagot2001discriminating; hochmann2017children) |
| murphy2008rule | XYX vs XXY/YXX sequences | Rats | Novel-stimulus transfer | Transferred discrimination | Structural rule over sequences | A | contested (corballis2009rats; reply mondragon2009rats) |
| mcgonigle1977monkeys; vonfersen1991transitive | Five-term series TI | Squirrel monkeys; pigeons | Premise pairs; BD test | Prefer B over D | Ordered-list representation on the symbolic reading; von Fersen et al. themselves proposed reinforcement-based value transfer [corrected by verifier] | A | replicated (many species) |
| pazymino2004pinyon | Observed dominance encounters | Pinyon jays | Watch stranger vs known birds | Inferred own rank vs stranger | Social TI from indirect evidence | C/A | single study |
| grosenick2007fish | Bystander fights | *A. burtoni* males | Watch pairwise fights only | Inferred implied hierarchy | Domain-specific TI representations | A | single study |
| bond2003social; maclean2008social | Comparative TI on non-social stimuli | Corvids; lemurs | More vs less social species | Social species better (lemurs: only after random-order training; equal after ordered correction training) [corrected by verifier] | TI predisposition, not ability, tracks social ecology in lemurs [corrected by verifier] | C | replicated (two taxa) |
| gazes2012cognitive; jensen2019reward | TI vs associative value | Rhesus macaques | Measure and manipulate value; list linking; reward–order conflict | Implied order explains choices | Order representation, not value | A | replicated |
| dusek1997hippocampus | Odour TI with lesion | Rats | Hippocampal disruption | Premises learned, BD inference impaired | Relational memory substrate | I | single study |
| call2004inferences | Two-cup exclusion, visual and auditory | Bonobos, chimpanzees, gorillas, orangutans | Show or shake empty cup only | Chose baited cup; noise and learning controls | Inference by exclusion with causal content | A | replicated (call2006inferences; many species) |
| erdohegyi2007doglogic | Two-way choice | Pet dogs | Social vs non-social reveal | Exclusion only without social/movement cues | Inference overridden by domain-specific biases | A | single study |
| mody2016emergence | 4-cup disjunctive syllogism | Children 2.5–5 years | 4 cups, 2 items, one cup shown empty | 3–5 y pass; 2.5 y fail | Separates DS from "avoid empty" | C/A | replicated (gautam2021young refines) |
| pepperberg2019logical | 3-cup and 4-cup tasks | Grey parrot (Griffin, n = 1) | Controls for adjacency strategy | Passed both; outperformed 5-year-olds | DS-consistent choices in a bird | C/A | single study |
| ferrigno2021reasoning | Modified 4-cup task | Olive baboons | Food choice | Evidence interpreted as full DS | DS without language? | C/A | contested (gautam2021monkeys) |
| engelmann2023chimpanzees | 2-, 3-, 4-cup registered report | Chimpanzees (n = 16) | Same tasks as children | 2-cup pass; 3-cup fail; 4-cup test > control | Results fit non-deductive accounts | A | single study (registered) |
| jones2025contrasting | Two 4-cup versions + reversed controls | 24 apes, four species | Control trials reversing correct choice | Breakdown with controls | Logic, if present, not applied flexibly | A | single study |
| penn2008darwinsa | BBS target article | — | — | Relational reinterpretation hypothesis | Discontinuity in approximating a physical symbol system | A | contested (open peer commentary; reply penn2008darwinsb) |

## Answers to the key questions

### KQ1. Numerical competence and its format (analog magnitude vs discrete)

#### Takeaway
Across rats, pigeons, monkeys, chicks, parrots and bees, number controls behaviour
abstractly (across size, shape, colour, modality and format), supports ordering beyond the
training range and approximate addition and subtraction, and extends to an empty-set
value. The dominant format is an **analog magnitude** with ratio-dependent (Weber)
precision, not a discrete integer code. Gallistel and Gelman argue that these magnitudes
are nonetheless symbols in the computational sense because they enter arithmetic
operations. Discrete, integer-like labels appear only after training with arbitrary tokens
(Ai, Sheba, Alex), and even then evidence of an exact successor function is limited to a
single parrot.

#### Cited findings
- Ordinal and ratio-dependent structure: Key findings 3–4 [@brannon1998ordering;
  @cantlon2006shared].
- Arithmetic over magnitudes: Key findings 5–7 [@cantlon2007basic;
  @livingstone2014symbol; @brannon2001numerical].
- Shared accumulator for number and time: Key finding 1 [@meck1983mode].
- Reals-to-integers thesis: Key finding 8 [@gallistel2000nonverbal].
- Discrete labels and zero in trained animals: Key findings 9–11
  [@matsuzawa1985use; @biro2001use; @boysen1989numerical; @pepperberg2005number;
  @pepperberg2012grey; @merritt2009empty].
- Insects: Key findings 12–13, 15 [@howard2018numerical; @howard2019numerical;
  @howard2019symbolic; @bengochea2023numerical].
- Number–space mapping: Key finding 14 [@rugani2015number; @rugani2020numerical;
  @drucker2014rhesus], contested [@nunez2017ancestral; @harshaw2015comment;
  @mangalam2015comment].

#### Inferences
- At Marr's computational level the animal number system computes cardinality of sets
  and sequences, together with order and approximate sums and differences. At the
  algorithmic level it uses noisy magnitudes, not a successor-based integer code. Whether
  those magnitudes count as "symbols" depends on the criterion: they satisfy Gallistel's
  functional criterion (a vehicle that enters computations that respect the arithmetic of
  what it represents), but on Beck's argument they fail the systematic-recombination
  (Generality Constraint) criterion that the charter lists under compositionality
  [@gallistel2000nonverbal; @beck2012generality].
- The bee reversal failure [@howard2019symbolic] and the parrot cardinal inference
  [@pepperberg2012grey] mark two ends of a spectrum. At one end a sign is tied to a single
  task. At the other a label in an ordered list is used to compute a new cardinal value.
  Only the second has the role–filler independence the charter requires.

#### Gaps
- No independent laboratory replication of the bee zero result [@howard2018numerical] was
  found; the debate has proceeded through re-analyses of stimulus properties
  [@maboudi2021nonnumerical; @zanon2026stimuli].
- Whether any non-human animal represents exact successor relations for values beyond the
  object-tracking range (about 3–4) remains untested except in single-subject parrot work.

### KQ2. Neural number codes and abstract rule neurons

#### Takeaway
Single-neuron studies show abstract numerosity tuning in primate prefrontal and parietal
cortex and in the independently evolved corvid NCL, chick nidopallium and (by
immediate-early-gene mapping) the zebrafish pallium. The tuning is invariant to low-level
features, modality and presentation format, is present without training, and extends to
empty sets. Abstract rule neurons (match/non-match, greater/less) dominate prefrontal and
NCL activity in rule-switching tasks. These are among the strongest implementational
findings for variable-like representations in non-human brains. Their format is graded
tuning (analog), however, and Gallistel argues that they leave open how numbers are
written to and read from memory.

#### Cited findings
- Key findings 18–25 [@nieder2002representation; @nieder2003coding;
  @nieder2004parietofrontal; @nieder2006temporal; @roitman2007monotonic;
  @sawamura2002numerical; @nieder2012supramodal; @ditz2020formatdependent;
  @viswanathan2013neuronal; @wagener2018neurons; @kobylkov2022number; @ditz2015neurons;
  @kirschhock2022number; @ramirezcardenas2016neuronal; @kirschhock2021behavioral;
  @diester2007semantic].
- Reviews: [@nieder2009representation; @nieder2016neuronal; @nieder2016representing;
  @nieder2021evolutionary].
- Rule neurons: Key finding 27 [@wallis2001single; @bongard2010basic; @veit2013abstract].
- Memory objection: Key finding 26 [@gallistel2018finding; @gallistel2009memory].

#### Inferences
- The cross-modal and cross-format invariance [@nieder2012supramodal;
  @ditz2020formatdependent] is the neural counterpart of substrate independence at the
  level of content. A single neuronal category represents "three" whether the items are
  tones or dots, and the same coding scheme appears in a six-layered cortex and a nuclear
  pallium [@ditz2015neurons]. The step from Marr:I to Marr:A is the inference that a
  population of invariant labelled lines implements a discrete category variable whose
  values have analog (overlapping) precision.
- Rule neurons [@wallis2001single; @bongard2010basic] show that the currently active
  operation is held as an explicit state separate from its operands. This is a minimal
  form of operations over variables. These studies do not show that the same rule
  representation is reused outside the trained task family.

#### Gaps
- No study found shows a single neuron or population that binds a numerosity to an
  arbitrary role (for example "the number of X that belong to Y") and carries the binding
  into a new task. This is the role–filler test the charter requires (see 08).

### KQ3. Gallistel and Gelman (2000): real-valued magnitudes as symbols

#### Takeaway
The seed is verified (Trends in Cognitive Sciences 4(2):59–65). Its thesis is that the
same scalar-variable magnitudes represent countable and uncountable quantities. A discrete
increment defines a successor-like ordering for counts but not for continuous quantities.
Animals combine the two arithmetically, for example in rate = number/time computations in
foraging, so the evolutionarily primitive arithmetic is over reals [@gallistel2000nonverbal].

#### Cited findings
- Thesis and arithmetic: [@gallistel2000nonverbal]; empirical anchors in the shared
  number/time accumulator [@meck1983mode] and the linear-scale subtraction study
  [@brannon2001numerical].
- Rival format claims: log compression in neural tuning [@nieder2003coding;
  @ditz2015neurons], Dehaene's critique of the linear inference
  [@dehaene2001subtracting], relative scaling in symbol addition
  [@livingstone2014symbol]; the "number sense represents rational numbers" refinement
  [@clarke2021number].

#### Inferences
- Gallistel and Gelman reverse the usual developmental order: magnitudes are basic and
  integers derived. Carey's account [@carey2009origin] instead treats integers as a
  bootstrapped human construction: the count list is first learned as a placeholder
  structure and gets its initial meanings from parallel individuation (object files)
  enriched by natural-language set quantifiers, while analog magnitudes play no role in
  those initial meanings and are integrated with the numeral list only later [corrected
  by verifier] (see 06). The animal data cannot decide between them directly, because no animal has
  been shown to induce the successor principle.

#### Gaps
- Whether the subjective scale is linear-with-scalar-variability or logarithmic is still
  unresolved. Brannon and colleagues argue that the two predict different results for
  arithmetic tasks [@brannon2001numerical]; Dehaene disputes that the pigeon subtraction
  data decide the question [@dehaene2001subtracting] [corrected by verifier]; and neural
  tuning in both primates and crows looks compressed [@nieder2003coding; @ditz2015neurons].

### KQ4. Abstract relations and rule learning

#### Takeaway
Same/different and other relational concepts are learned, and sometimes acquired
spontaneously, in species from bees and ducklings to crows, baboons and apes. Most
successes are first-order: they involve the sameness or difference of items within a
display. Relations between relations, as in relational matching-to-sample, are robust only
in apes (especially after token training), corvids and parrots, and in baboons after
extensive training. Several alternatives continue to compete with relational-symbol
accounts: perceptual variability (entropy), training-set size, sequential-inspection
strategies in insects, and simple edge or repetition cues in sequence tasks.

#### Cited findings
- Insects: Key findings 28–29 [@giurfa2001concepts; @avarguesweber2012simultaneous;
  @avarguesweber2013conceptual; @giurfa2021learning]; challenges
  [@guiraud2018highspeed; @cope2018abstract].
- Spontaneous relational learning in birds: Key findings 30–31
  [@martinho2016ducklings; @versace2017spontaneous; @smirnova2015crows;
  @obozova2015analogical; @smirnova2021crows]; challenges [@hupe2017comment;
  @langbein2017comment]; response [@martinho2017response].
- Primates: Key findings 32–34 [@premack1983codes; @thompson1997languagenaive;
  @thompson2000categorical; @fagot2011generalized; @katz2002mechanisms;
  @christie2016sensitivity].
- Entropy and set size: [@young1997entropy; @fagot2001discriminating;
  @wasserman2010same; @katz2006same; @hochmann2017children].
- Parrot same/different labels: [@pepperberg1987acquisition].
- Rule learning in rats: Key finding 35 [@murphy2008rule; @corballis2009rats;
  @mondragon2009rats]; retracted tamarin study [@hauser2002rule].

#### Inferences
- Penn et al.'s prediction holds in outline. Where an alternative based on a perceptual
  statistic of the display (entropy) is available, many species' same/different
  behaviour tracks that statistic [@young1997entropy; @fagot2001discriminating]. Humans
  older than about four show additional, categorical relational responses that children
  justify with the words "same" and "different" [@hochmann2017children]. The crow and
  parrot results [@smirnova2015crows; @obozova2015analogical] are the hardest for a
  strong discontinuity thesis, because the birds matched two-item pairs spontaneously,
  where entropy cues are weakest.
- Kroupin and Carey show that four-year-olds' failure on relational matching can be
  reversed by eight trials of non-relational training that changes inductive biases
  [@kroupin2022find]. This suggests that some animal failures on relational matching may
  also reflect inductive bias rather than representational incapacity, a possibility the
  discontinuity literature has not tested in animals.

#### Gaps
- No independent replication of the duckling result by another laboratory was found
  (web search, December 2026). The published challenges are re-analyses of the original
  data, not new experiments.
- No single-cell recording in birds or insects of neurons signalling whether two stimuli
  are the same or different was located (PubMed, Consensus and web searches, December
  2026; see the addendum, R39). The crow rule neurons code which rule is in force, not
  the relation between stimuli [@veit2013abstract] [corrected by verifier, 2026-12-07].
  The mushroom-body model [@cope2018abstract] is untested physiologically.

### KQ5. Logical inference: transitive inference, exclusion and the disjunctive syllogism

#### Takeaway
Transitive inference is taxonomically widespread, from wasps and fish to corvids and
primates. In monkeys it is better explained by a representation of implied list order
than by associative value. It is also tied to social ecology and depends on the
hippocampus in rats. Inference by exclusion is also widespread, but the evidence for a
genuine **disjunctive syllogism** (representing two exclusive possibilities, then
eliminating one) is contested. A parrot and baboons pass four-cup variants, but
chimpanzee results in registered and controlled designs fit non-deductive strategies, and
the baboon data are consistent with an inclusive rather than an exclusive "or".

#### Cited findings
- TI: Key findings 36–40 [@mcgonigle1977monkeys; @vonfersen1991transitive;
  @vasconcelos2008transitive; @tibbetts2019transitive; @pazymino2004pinyon;
  @grosenick2007fish; @bond2003social; @maclean2008social; @gazes2012cognitive;
  @jensen2015implicit; @jensen2019reward; @dusek1997hippocampus].
- Associative target: [@vonfersen1991transitive; @wynne1995reinforcement]; refutations
  [@gazes2012cognitive; @jensen2019reward].
- Exclusion: Key findings 41–42 [@premack1994levels; @call2004inferences;
  @call2006inferences; @call2022avoid; @schloegl2009see; @pepperberg2013reasoning;
  @erdohegyi2007doglogic; @aust2008inferential].
- Disjunctive syllogism: Key findings 43–45 [@mody2016emergence; @gautam2021young;
  @pepperberg2019logical; @ferrigno2021reasoning; @gautam2021monkeys;
  @engelmann2023chimpanzees; @jones2025contrasting; @jones2024chimpanzees;
  @engelmann2021chimpanzees; @leahy2020acquisition]; infant precursor claim
  [@cesanaarlotti2018precursors] (see 05).

#### Inferences
- TI is the clearest case where the symbolic reading wins against a specified associative
  target. In list linking, a single pair joins two 7-item lists into one 14-item order
  [@gazes2012cognitive]. This is an operation on an ordered structure that has no
  associative-value analogue. Under reward–order conflict, monkeys still follow list
  order [@jensen2019reward].
- For the disjunctive syllogism the decisive manipulation is the converse inference, "A
  is true, so B is false". Baboons failed it [@gautam2021monkeys]; great apes did worse on
  it than on "not A, so B" (one orangutan passed both), and their standard-trial
  performance broke down once control trials reversing the correct response were added
  [@jones2025contrasting] [corrected by verifier]. Success on "not A, so B" without
  the converse is what an inclusive-or, or merely "possible-B", representation predicts.
  The bird result [@pepperberg2019logical] is the main exception, and it rests on one
  individual.

#### Gaps
- No neural recordings of exclusion or disjunctive-syllogism reasoning in animals were
  found.
- Cross-species four-cup tests with identical procedures and reversed control trials
  exist only for apes and children. Corvids, parrots other than Griffin, and monkeys
  have not been tested this way.

### KQ6. Penn, Holyoak and Povinelli (2008): relational reinterpretation and discontinuity

#### Takeaway
The seed is verified (BBS 31:109–130; reply 31:153–178). The target article argues that
animals share perceptually grounded relational learning with humans but lack the ability
to reinterpret relations as higher-order, role-governed, systematically recombinable
structures. This is the capacity a physical symbol system provides. The gap spans
relational, causal, social, spatial and numerical cognition and is not reducible to
language. Commentators objected that the hypothesis redescribes rather than explains the
gap [@bermudez2008reinterpretation], that relational language is what makes the human
capacity operational [@gentner2008relational], that it neglects contrary findings such as
the parrot data [@pepperberg2008difficulties], and that human infants share many of the
cited limits [@hallinan2008ontogeny].

#### Cited findings
- [@penn2008darwinsa; @penn2008darwinsb; @penn2007causal; @premack2007human;
  @premack1983codes; @gentner2010bootstrapping].
- Post-2008 tests: spontaneous relational matching in crows [@smirnova2015crows];
  relational matching in symbol-naive baboons [@fagot2011generalized]; chimpanzees' and
  bonobos' use of relational similarity [@christie2016sensitivity] [corrected by
  verifier]; failures of baboons on geometric
  regularity [@sablemeyer2021sensitivity]; the disjunctive-syllogism dispute (KQ5).

#### Inferences
- The post-2008 data leave the hypothesis partly confirmed and partly eroded. First-order
  and some second-order relational matching is not unique to humans
  [@smirnova2015crows; @fagot2011generalized]. Evidence that animals bind fillers to
  roles in a structure that is then reused across domains (for example, a social
  hierarchy schema applied to arbitrary stimuli by the same inferential route) is still
  missing. The social-ecology results for TI [@bond2003social; @maclean2008social] fit
  a domain-of-origin specialisation better than a domain-general relational engine.
- Penn et al.'s mechanistic proposal, symbolic-connectionist binding of the LISA/DORA
  type, is implementational, and the review's charter treats it as in scope (see 08).

#### Gaps
- No study found tests the same individuals on relational matching, transitive inference
  and disjunctive syllogism together, so there is no correlational evidence on whether
  these competences share a mechanism within a species.

### KQ7. Evidence for domain restriction rather than domain generality

#### Takeaway
Seven lines of evidence indicate that animal competences in this subtopic are
domain-restricted, in one of three senses: tied to a particular input domain, to a
particular task, or to a particular representational format. The evidence is strongest
for task-bound symbol use and for social-ecological specialisation of inference. It is
weaker for format restriction, which rests partly on a philosophical argument. Two
counter-lines show within-domain abstraction that is genuinely general: amodal number
neurons, and rule neurons that abstract over stimuli.

#### Cited findings
1. **Task-bound symbols.** Bees learn sign–number associations but cannot reverse them
   [@howard2019symbolic]; ape relational matching depended on token training
   [@premack1983codes; @thompson1997languagenaive]; Thompson and Oden conclude that apes
   make analogical knowledge explicit only after being given a symbol system
   [@thompson2000categorical].
2. **Social-ecological specialisation of inference.** TI is better in more social species
   even with arbitrary stimuli [@bond2003social; @maclean2008social], although in lemurs
   the difference disappeared after training that presented the premises in serial order
   [@maclean2008social] [corrected by verifier]; social TI was first
   demonstrated under controlled conditions in pinyon jays, which inferred their own
   dominance relative to strangers they had watched interacting with known birds
   [@pazymino2004pinyon] [corrected by verifier]; fish bystanders seem
   to use both spatial and featural representations of rivals, from which Grosenick and
   colleagues infer that animals probably use "multiple domain-specific representations"
   [@grosenick2007fish] [corrected by verifier]; the wasp authors only hypothesise that
   species with social hierarchies may be predisposed to order information along one
   dimension: no non-hierarchical species was tested, and their prediction that the more
   social *P. dominula* would outperform *P. metricus* was not supported
   [@tibbetts2019transitive] [corrected by verifier].
3. **Inference overridden by domain biases.** Dogs' exclusion is masked by social-cue
   biases [@erdohegyi2007doglogic]; apes infer with causal cues (sound of food) but not
   with arbitrary markers [@call2004inferences; @call2006inferences]; ape four-cup logic
   is not applied flexibly [@jones2025contrasting].
4. **Stimulus-category restriction of relational learning.** Langbein and Puppe's
   re-analysis argues that ducklings' relational concept holds only for the stimulus
   category most relevant to survival [@langbein2017comment].
5. **Format restriction.** Analog magnitudes do not recombine systematically
   [@beck2012generality]; humans' numerical bias is amplified by symbolic numeracy
   [@ferrigno2017universal].
6. **Absent cross-domain compression.** Baboons lack the geometric-regularity signature
   [@sablemeyer2021sensitivity; @dehaene2022symbols]; monkeys show symmetric space–time
   interference instead of the human asymmetric, metaphor-like mapping
   [@merritt2010monkeys].
7. **General frameworks.** Shettleworth's "mosaic" of modular and domain-general
   processes [@shettleworth2012modularity]; Rozin's account of intelligence as increasing
   accessibility of originally dedicated modules [@rozin1976evolution];
   Penn et al.'s cross-domain discontinuity [@penn2008darwinsa].
- **Counter-evidence (within-domain generality):** amodal and format-independent number
  neurons [@nieder2012supramodal; @ditz2020formatdependent]; rule neurons abstracting
  over images and cue modality [@wallis2001single; @veit2013abstract]; bees transferring
  rules across modality [@giurfa2001concepts]; Katz and Wright argue for quantitative
  rather than qualitative differences [@katz2002mechanisms; @katz2006same].

#### Inferences
- A consistent picture is that animal symbol-like computation is **general within a core
  domain** (number neurons ignore modality, rule neurons ignore stimuli) and
  **restricted across domains and tasks**: labels do not become bidirectional symbols,
  inferences are not exported from the domain in which they evolved, and outputs of
  different core systems are not composed into a single structured representation. This
  is the pattern 06 attributes to the absence of a combinatorial medium (language or a
  domain-general LoT) in non-humans.

#### Gaps
- Within-subject tests are lacking. No study found gives the same animals an inference
  in a social format and the formally identical inference in an arbitrary format, which
  would directly measure domain transfer.

## Challenges and responses

1. **Continuous-magnitude confounds (number).** Leibovich and colleagues argue that the
   natural correlation of numerosity with continuous magnitudes (area, density, size)
   makes it nearly impossible to study numerosity in isolation, so infant, adult and
   animal "number" results can be explained at least in part by continuous magnitudes;
   they conclude that the evidence no longer supports an innate number sense
   [@leibovich2017sense] [corrected by verifier]. Bees in a typical numerosity design learned continuous cues
   rather than number [@maboudi2021nonnumerical]. *Response:* Clarke and Beck rebut the
   congruency, confound and imprecision arguments and defend the claim that the number
   sense represents (rational) numbers [@clarke2021number]; neural tuning invariant to
   area, density and modality is hard to explain by a single continuous cue
   [@nieder2002representation; @nieder2012supramodal]; for bees, Zanon and colleagues
   argue that analyses including the low spatial frequencies bees actually use show
   numerosity processing [@zanon2026stimuli]. *Target model, in one sentence:* MaBouDi
   and colleagues' network of visual filters with a simple associative rule learns the
   task from continuous cues [@maboudi2021nonnumerical]. That shows such a model is
   sufficient for those particular stimuli. It does not show that bees ignore number when
   continuous cues are controlled, which is what the cross-format and arithmetic results
   require [@howard2019numerical].
2. **Sequential inspection in insects.** Bumblebees enumerate items by scanning them one
   at a time, even for small sets, with near-perfect memory for which items they have
   already scanned [@maboudi2020bumblebees]. Honeybees can turn an "above/below" concept
   task into a simple discrimination by scanning only the bottom of the pattern, and
   many failed the task [@guiraud2018highspeed]; see also the review in
   [@skorupski2018counting]. *Response:* Giurfa holds that the same/different
   experiments cannot be explained by low-level strategies [@giurfa2021learning].
   Sequential tagging with working memory is itself a counting algorithm (one-to-one
   tagging), so the finding changes the algorithmic description rather than removing
   number from the computation.
3. **Small-circuit sufficiency for same/different.** A model constrained by mushroom-body
   anatomy learns sameness and difference without top-down control [@cope2018abstract].
   *Response:* sufficiency is not evidence that bees use this mechanism. The model also
   locates a dedicated comparison mechanism in identified circuitry, which is compatible
   with a relational primitive implemented in a small brain (Marr:I). Whether it supports
   transfer across modalities as bees do [@giurfa2001concepts] has not been shown.
4. **Bee symbols.** Shaki and Fischer argue that the evidence for symbolic number
   representation in bees is unclear [@shaki2020nothing]; Howard and colleagues reply
   [@howard2020reply]. The authors themselves report that the bees could not reverse the
   mapping [@howard2019symbolic].
5. **Chick mental number line.** Comments argue that the analysis assumed chicks were
   unbiased between identical left and right stimuli and that the design had loopholes
   [@harshaw2015comment; @mangalam2015comment]. Núñez and Fias argue that the data rest on loose
   operational definitions and show neither numerosity-to-space mappings nor a number
   line, that the chicks' baseline lateralised behaviour was overlooked, and that even
   mere numerosity–space biases are not needed because lateralised processing in the
   chick brain can explain the results [@nunez2017ancestral] [corrected by verifier]. *Response:* [@rugani2015response]; a new experiment controlling
   each chick's lateral bias found that numerical magnitude, not individual bias,
   explained left choices [@rugani2020numerical].
6. **Duckling relational imprinting.** Hupé argues that a more robust statistical
   analysis calls the conclusions into question [@hupe2017comment]. Langbein and Puppe
   argue that individual-level re-analysis supports the relational concept only for some
   stimulus sets [@langbein2017comment]. *Response:* Martinho and Kacelnik defend their
   analysis [@martinho2017response]. No independent replication was found.
7. **Entropy rather than relations.** Pigeon and baboon same/different responding tracks
   the entropy of the display [@young1997entropy; @fagot2001discriminating]. Wasserman and
   Young conclude that same/different discrimination does not require language and is
   based on the variability of the collection [@wasserman2010same]. *Response:*
   two-item relational matching, where entropy is minimally informative, is solved
   spontaneously by crows [@smirnova2015crows]. Children solve two-item matching later
   than array tasks and justify their choices with relational words, which shows that the
   two routes can be separated empirically [@hochmann2017children].
8. **Rats' XYX rule.** Corballis argues that the rats may have matched only the first and
   last items and ignored the middle element [@corballis2009rats]. *Response:* Mondragón
   and colleagues reply that the objection concerns which rule was learned, not whether a
   rule was learned [@mondragon2009rats]. Endress, Nespor and Mehler's position is
   relevant here: repetitions and sequence edges are processed by perceptual and memory
   primitives distinct from general algebraic rules [@endress2009perceptual]. Ten Cate and
   Okanoya make a similar argument for animal artificial-grammar results
   [@tencate2012revisiting] (see 07).
9. **Retraction.** The tamarin rule-learning study [@hauser2002rule] is flagged as
   retracted in its Crossref record. It must not be cited as evidence. Algebraic rule
   learning in non-human primates should be supported only by independent studies (see 07).
10. **Transitive inference without logic.** *Target, in two sentences:* value-transfer
    and reinforcement accounts hold that end-anchored training gives B more accumulated
    reinforcement value than D, so "transitive" choice falls out of item values with no
    ordered representation [@vonfersen1991transitive; @wynne1995reinforcement]; Vasconcelos's
    review sides with them, concluding that reinforcement-based models are in a much better
    empirical and theoretical position and that animal TI is a property of reinforcement
    history rather than of inference [@vasconcelos2008transitive] [corrected by verifier].
    *Refutation:* in
    monkeys measured values do not predict choices, list linking cannot be produced by
    values, and choices follow implied order even when reward value is set against it
    [@gazes2012cognitive; @jensen2019reward]; reward-prediction-error learners fail
    critical test pairs that monkeys and a list-position model pass [@jensen2015implicit];
    birds and fish infer rank from observation alone, with no reinforcement of the
    premises [@pazymino2004pinyon; @grosenick2007fish]. *Residual concession:* Gazes et
    al. found that very large value manipulations can control choices on some pairings, so
    associative value is a factor in extreme cases [@gazes2012cognitive].
11. **Exclusion without disjunction.** Mody and Carey and Leahy and Carey argue that
    two-cup successes need neither the disjunctive syllogism nor explicit representation
    of possibilities [@mody2016emergence; @leahy2020acquisition]. Gautam, Suddendorf and
    Redshaw show that the baboons of Ferrigno et al. made the "not A, so B" inference but
    not the converse "A, so not B", the same pattern as 2.5- to 4-year-olds, consistent
    with an inclusive "or" [@gautam2021monkeys; @gautam2021young]. Chimpanzee results in a
    registered report fit non-deductive accounts [@engelmann2023chimpanzees].
    *Response:* Call's three-cup data argue against a pure "avoid the empty cup" rule
    [@call2022avoid]; post-decision wagering suggests chimpanzees register the uncertainty
    of a guess [@jones2024chimpanzees]; Griffin passed controls ruling out an adjacency
    heuristic [@pepperberg2019logical].
12. **Discontinuity as redescription.** Bermúdez argues that the relational
    reinterpretation hypothesis redescribes the explanandum [@bermudez2008reinterpretation];
    Pepperberg argues that it ignores contrary data [@pepperberg2008difficulties].
    *Response:* Penn et al. reply that the hypothesis is a representational-level
    specification and lies closer to Darwin than their critics suppose
    [@penn2008darwinsb].
13. **Historical caution on "counting".** Davis and Pérusse showed that "counting" had
    been applied to behaviour explainable by relative numerousness, subitising or
    estimation. They required transfer across situations before crediting true counting
    and proposed "protocounting" for intermediate cases [@davis1988numerical]. Many
    modern claims, including the bee and chick results, still meet only this intermediate
    standard.

## Internal debates

- **Are analog magnitudes symbols?** *Yes, functionally:* they are the vehicles of
  arithmetic computation, and real-valued magnitudes are primitive
  [@gallistel2000nonverbal; @gallistel2018finding]. *They represent number, though
  imprecisely:* the approximate number system represents natural and rational numbers
  but not irrationals [@clarke2021number]. *They are not conceptual:* analog magnitudes
  violate the Generality Constraint [@beck2012generality; @beck2015analogue]. *They are
  core cognition but not the source of integers:* integers are a human construction in
  which a count list gets its first meanings from parallel individuation enriched by
  natural-language quantifiers, and analog magnitudes are mapped onto the numerals only
  afterwards [@carey2009origin; @feigenson2004core] [corrected by verifier] (see 05, 06). This debate bears directly on RQ6's "analog vs
  discrete formats".
- **Linear-with-scalar-variability vs logarithmic scale.** Gallistel, Brannon and
  colleagues [@brannon2001numerical; @gallistel2001response] vs Dehaene
  [@dehaene2001subtracting]. Neural tuning is described as log-compressed in monkeys
  and crows [@nieder2003coding; @ditz2015neurons], while symbol addition suggests
  relative scaling [@livingstone2014symbol].
- **Where does a remembered number live?** Nieder's labelled-line tuned neurons in
  prefrontal cortex and NCL [@nieder2016neuronal] versus Gallistel's argument that
  computation needs an addressable read/write store, possibly molecular, for numbers
  carried across time [@gallistel2018finding; @gallistel2009memory] (debate continued
  in 08 and 13).
- **What makes humans different: language, tokens, or many LoTs?** Premack: language training
  enhanced chimpanzees' abstract judgments (analogies, proportions) but not spatial
  inference; it cannot instil an abstract code, only improve the use of one the species
  already has [@premack1983codes] [corrected by verifier], refined to "token training,
  not language" [@thompson1997languagenaive]. Gentner: relational language is needed to
  make relational capacity operational [@gentner2008relational; @gentner2010bootstrapping].
  Penn et al.: the discontinuity is deeper than language [@penn2008darwinsa]. Dehaene et
  al.: humans have multiple domain-specific but recursively compositional languages of
  thought that do not depend on the language network [@dehaene2022symbols]. Quilty-Dunn,
  Porot and Mandelbaum: LoT-like structures, including logical operators and
  role–filler independence, appear in complex animal reasoning too
  [@quiltydunn2023best]. Animal data on the disjunctive syllogism are therefore pivotal
  for the "one LoT vs many" and "language–thought" debates (06, 13).
- **Logical primitives without language.** Pro-continuity: monkeys, apes and a parrot
  reason through the disjunctive syllogism [@ferrigno2021reasoning;
  @pepperberg2019logical; @jones2024chimpanzees]. Late-emergence view: explicit modal
  concepts and exclusive "or" appear in children only around 4–5 years, probably
  scaffolded by language, and animal successes are minimal or non-deductive
  [@mody2016emergence; @leahy2020acquisition; @gautam2021young]. This is an internal
  dispute because both sides are representationalist. They disagree on whether logical
  connectives are core primitives (compare the infant claim [@cesanaarlotti2018precursors],
  see 05) or bootstrapped.
- **Algebraic rules vs perceptual primitives.** Rule learning over variables
  [@murphy2008rule] vs specialised repetition and edge detectors
  [@endress2009perceptual]. Both camps reject a purely associative account but differ
  on whether animals have a general rule-over-variables mechanism (see 07).
- **Qualitative discontinuity vs quantitative difference.** Penn et al. and Premack
  [@penn2008darwinsa; @premack2007human] vs Katz and Wright's set-size data
  [@katz2002mechanisms; @katz2006same] and Christie et al. [@christie2016sensitivity].
  Shettleworth's mosaic view [@shettleworth2012modularity] attempts a reconciliation.

## Open questions

- Does any non-human animal induce an exact successor function? Test: teach a parrot or
  ape count labels 1–n, then probe untrained n+1 and n+2 labels on sets that are
  controlled for area and density, against an analog-magnitude model that predicts
  ratio-dependent errors.
- Do bees' numerical choices survive full control of continuous and spatial-frequency
  cues measured with the bees' own visual filters, in an independent laboratory?
  [@maboudi2021nonnumerical; @zanon2026stimuli]
- Will bees, or any animal that fails sign–numerosity reversal [@howard2019symbolic],
  pass the reversal after training on several sign systems? This would test whether
  bidirectional reference can be acquired or is absent.
- Is there a neural population in monkeys or crows that binds a numerosity to an
  arbitrary role and carries the binding into a new task? This is a role–filler test
  of number representation (see 08).
- Given the identical inference in a social format and in an arbitrary-stimulus format,
  do the same individual jays, lemurs or wasps transfer transitive order between formats?
  The answer would decide between domain-specific and domain-general transitive
  inference [@grosenick2007fish; @bond2003social].
- Do corvids and parrots other than Griffin pass four-cup tasks that include converse
  ("A, so not B") and reversed control trials [@gautam2021monkeys; @jones2025contrasting]?
- Does brief non-relational training of the Kroupin–Carey type [@kroupin2022find] produce
  spontaneous relational matching in monkeys that otherwise fail it? A positive result
  would recast some apparent discontinuities as differences in inductive bias.
- Can a duckling or chick relational-imprinting effect be replicated, pre-registered,
  by an independent laboratory [@martinho2016ducklings; @versace2017spontaneous]?
- Do NCL or prefrontal neurons code "same" and "different" in a format that abstracts
  over number, colour and shape at once? That would be neural evidence for a
  cross-domain relational primitive.

## Addendum: honesty and verification pass (2026-12-07)

Items R34 and R39 of `workflows/residuals_triage_2026-12-07.json`. New works are recorded
in `bibliography/verification/04_animal_number_logic_relations_p90.json`; changed records
are edited in place in `04_animal_number_logic_relations_p5.json` (rozin1976evolution)
and `04_animal_number_logic_relations_p6.json` (veit2013abstract). Key finding 27, the
KQ4 gaps paragraph, the KQ7 cited-findings list and the Sources entries were corrected in
place.

- **R34 (notes fix): Rozin (1976).** Outcome: the two records are aligned. Note 04's
  record said "unverifiable" because no chapter-level record had been found in Crossref
  or OpenAlex; note 03's record found the OpenAlex chapter record W3110194620 (exact
  title, author, 1976) and Crossref-deposited references giving the series, volume 6,
  editors Sprague and Epstein and pp. 245–280. Re-checked on 7 December 2026: the OpenAlex
  record exists; references deposited by citing works (for example *Cognition* 1994,
  *Cognitive Development* 1996, *Psychological Review* 2003) give volume 6 and first page
  245, and a 1997 SAGE article deposits the full reference with pp. 245–280 (one
  deposit, in *Cognition* 1996, gives first page 376, probably a pinpoint page). Note
  04's record now reads status verified (bibliographic), claim fidelity not checked, and
  "[UNVERIFIED]" is removed from the KQ7 cited-findings list. The chapter was not read, so
  the citation stays title-level background in both notes: Rozin's account of
  intelligence as increasing accessibility of originally dedicated modules
  [@rozin1976evolution]. [Marr:C] [Evidence:theoretical]
- **R39 (check): Veit and Nieder (2013) and single-neuron sameness coding.** Outcome:
  the rule-neuron finding is confirmed with the rules now named; the gap is reworded as a
  search result.
  - *Task rules (full text read on the publisher page).* Two carrion crows switched
    between a "match" rule (peck the test picture identical to the sample) and a
    "nonmatch" rule (peck the test picture different from the sample) in a delayed
    match/nonmatch-to-sample task. Each rule was cued in the delay after the sample by
    one visual and one auditory cue (blue circle or upward sweep for "match"; red circle
    or white noise for "nonmatch"). The crows were 90.8% and 91.1% correct, and a
    420-trial transfer session with trial-unique pictures was indistinguishable from
    baseline. Of 336 NCL neurons, 50 (15%) encoded only the rule and 18 (5%) the rule
    together with other factors (68 "rule neurons", 20%), measured in the delay before
    the choice; rule coding was weaker on error trials. [Marr:A/I]
    [Evidence:neurophysiological] [@veit2013abstract] Linking inference: a delay-period
    state that separates the two rules whatever the cue modality and the sample picture
    is an abstract rule variable. It codes which relation the bird is to act on, not
    whether two stimuli stand in that relation. The authors say the rule activity "alone
    does not contain sufficient information to solve the task because it needs to be
    combined with working memory for the sample picture" [@veit2013abstract]. In the
    choice period the match and nonmatch pictures appeared side by side; the
    response-period analysis used sample picture, cue modality, rule and target location
    as factors, and the paper reports no neuron signalling whether a picture matched the
    sample.
  - *Search for single-neuron sameness coding in birds and insects* (PubMed, Consensus
    and web searches, 7 December 2026; terms in the front matter). No recording was
    located of single neurons in a bird or an insect that signal whether two stimuli are
    the same or different, and none testing such a code across stimulus dimensions. The
    nearest results do not fill the gap. Crows in a change-localisation task (find the
    square whose colour changed) yielded NCL neurons whose colour information in the
    sample and delay periods depended on item load; no change-versus-no-change signal
    at test is reported [@hahn2021working]. In the zebra finch auditory forebrain
    (caudomedial nidopallium), single units responded differently to ABAB and AABB
    syllable sequences after habituation, but the authors conclude that "detection was
    based on local differences rather than encoding of the global song structure as a
    whole", through stimulus-specific adaptation [@cazala2019neuronal]. That is
    sensitivity to repetition, not a tested abstract sameness code. [Marr:I]
    [Evidence:neurophysiological] For insects, the mushroom-body account of sameness and
    difference learning remains a model [@cope2018abstract]; no electrophysiological or
    imaging study of bee or fly neurons during a same/different task was found. The open
    problem should therefore read "no such recording was located", not "none exists",
    and the gaps paragraph of KQ4 now says so.
  - *Scope of the outcome (charter 4.2).* Not locating a recording is a fact about the
    literature, not evidence that birds or insects lack a neural code for sameness. The
    behavioural evidence for transferable same/different rules in crows and bees
    [@veit2013abstract; @giurfa2001concepts] does not depend on this check, and neither
    do the challenges to a relational reading: the mushroom-body model in which sameness
    and difference learning needs no top-down control [@cope2018abstract] and the
    entropy account of pigeon same/different responding [@young1997entropy] (Challenges
    3 and 7, with their responses).

- **Cross-reference (residual R04, recorded in note 14): the nutcracker halfway rule.**
  Clark's nutcrackers trained to search halfway between two landmarks transferred to new
  inter-landmark distances [@kamil1997seedstoring]. Biegler and colleagues published a
  critique [@biegler1999how]; as the authors' reply summarises it, a model that stores a
  vector for each training distance and averages the two nearest at a novel distance
  would give halfway search without a general halfway rule. The reply states that the
  novel distances lay "within the range of distances used during training", so the
  transfer is interpolation, not extrapolation, and that at least two features of the
  original data argue against the averaging model [@kamil1999how]. Whether the rule
  extends beyond the trained range was not shown in the sources checked. Details and the
  verification records are in note 14's addendum (R04, R05) and its challenge C8.
  [Marr:C/A] [Evidence:behavioural]

## Sources

Each entry ends with the verifier's status (`verified`, `corrected` or `unverifiable`) and,
where useful, the record it was checked against. The note author located each record in
Crossref, PubMed or OpenAlex unless stated otherwise.

- [@aust2008inferential] Aust, U., Range, F., Steurer, M., & Huber, L. (2008). Inferential reasoning by exclusion in pigeons, dogs, and humans. *Animal Cognition*, 11(4), 587–597. https://doi.org/10.1007/s10071-008-0149-0 — verified
- [@avarguesweber2012simultaneous] Avarguès-Weber, A., Dyer, A. G., Combe, M., & Giurfa, M. (2012). Simultaneous mastering of two abstract concepts by the miniature brain of bees. *PNAS*, 109(19), 7481–7486. https://doi.org/10.1073/pnas.1202576109 — verified
- [@avarguesweber2013conceptual] Avarguès-Weber, A., & Giurfa, M. (2013). Conceptual learning by miniature brains. *Proceedings of the Royal Society B*, 280, 20131907. https://doi.org/10.1098/rspb.2013.1907 — verified
- [@beck2012generality] Beck, J. (2012). The generality constraint and the structure of thought. *Mind*, 121(483), 563–600. https://doi.org/10.1093/mind/fzs077 — verified
- [@beck2015analogue] Beck, J. (2015). Analogue magnitude representations: A philosophical introduction. *British Journal for the Philosophy of Science*, 66(4), 829–855. https://doi.org/10.1093/bjps/axu014 — verified
- [@bengochea2023numerical] Bengochea, M., Sitt, J. D., Izard, V., Preat, T., Cohen, L., & Hassan, B. A. (2023). Numerical discrimination in *Drosophila melanogaster*. *Cell Reports*, 42(7), 112772. https://doi.org/10.1016/j.celrep.2023.112772 — verified
- [@bermudez2008reinterpretation] Bermúdez, J. L. (2008). The reinterpretation hypothesis: Explanation or redescription? *Behavioral and Brain Sciences*, 31(2), 131–132. https://doi.org/10.1017/S0140525X08003567 — verified
- [@biegler1999how] Biegler, R., McGregor, A., & Healy, S. D. (1999). How do animals 'do' geometry? *Animal Behaviour*, 57(3), F4–F8. https://doi.org/10.1006/anbe.1998.1003 — verified (in note 14, pass p90, residual R04; bibliographic only, text not read; content reported through kamil1999how)
- [@biro2001use] Biro, D., & Matsuzawa, T. (2001). Use of numerical symbols by the chimpanzee (*Pan troglodytes*): Cardinals, ordinals, and the introduction of zero. *Animal Cognition*, 4, 193–199. https://doi.org/10.1007/s100710100086 — verified
- [@bond2003social] Bond, A. B., Kamil, A. C., & Balda, R. P. (2003). Social complexity and transitive inference in corvids. *Animal Behaviour*, 65(3), 479–487. https://doi.org/10.1006/anbe.2003.2101 — verified
- [@bongard2010basic] Bongard, S., & Nieder, A. (2010). Basic mathematical rules are encoded by primate prefrontal cortex neurons. *PNAS*, 107(5), 2277–2282. https://doi.org/10.1073/pnas.0909180107 — verified
- [@boysen1989numerical] Boysen, S. T., & Berntson, G. G. (1989). Numerical competence in a chimpanzee (*Pan troglodytes*). *Journal of Comparative Psychology*, 103(1), 23–31. https://doi.org/10.1037/0735-7036.103.1.23 — verified
- [@brannon1998ordering] Brannon, E. M., & Terrace, H. S. (1998). Ordering of the numerosities 1 to 9 by monkeys. *Science*, 282(5389), 746–749. https://doi.org/10.1126/science.282.5389.746 — verified
- [@brannon2001numerical] Brannon, E. M., Wusthoff, C. J., Gallistel, C. R., & Gibbon, J. (2001). Numerical subtraction in the pigeon: Evidence for a linear subjective number scale. *Psychological Science*, 12(3), 238–243. https://doi.org/10.1111/1467-9280.00342 — verified
- [@call2004inferences] Call, J. (2004). Inferences about the location of food in the great apes (*Pan paniscus*, *Pan troglodytes*, *Gorilla gorilla*, and *Pongo pygmaeus*). *Journal of Comparative Psychology*, 118(2), 232–241. https://doi.org/10.1037/0735-7036.118.2.232 — verified
- [@call2006inferences] Call, J. (2006). Inferences by exclusion in the great apes: The effect of age and species. *Animal Cognition*, 9(4), 393–403. https://doi.org/10.1007/s10071-006-0037-4 — verified
- [@call2022avoid] Call, J. (2022). The "avoid the empty cup" hypothesis does not explain great apes' (*Gorilla gorilla*, *Pan paniscus*, *Pan troglodytes*, *Pongo abelii*) responses in two three-cup one-item inference by exclusion tasks. *Journal of Comparative Psychology*, 136(3), 172–188. https://doi.org/10.1037/com0000321 — verified
- [@cantlon2006shared] Cantlon, J. F., & Brannon, E. M. (2006). Shared system for ordering small and large numbers in monkeys and humans. *Psychological Science*, 17(5), 401–406. https://doi.org/10.1111/j.1467-9280.2006.01719.x — verified
- [@cantlon2007basic] Cantlon, J. F., & Brannon, E. M. (2007). Basic math in monkeys and college students. *PLoS Biology*, 5(12), e328. https://doi.org/10.1371/journal.pbio.0050328 — verified
- [@carey2009origin] Carey, S. (2009). *The Origin of Concepts*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780195367638.001.0001 — verified
- [@cazala2019neuronal] Cazala, A., Giret, N., Edeline, J.-M., & Del Negro, C. (2019). Neuronal encoding in a high-level auditory area: From sequential order of elements to grammatical structure. *Journal of Neuroscience*, 39(31), 6150–6161. https://doi.org/10.1523/JNEUROSCI.2767-18.2019 — verified (Crossref, PubMed abstract, PMC6668201; added in pass p90)
- [@cesanaarlotti2018precursors] Cesana-Arlotti, N., Martín, A., Téglás, E., Vorobyova, L., Cetnarski, R., & Bonatti, L. L. (2018). Precursors of logical reasoning in preverbal human infants. *Science*, 359(6381), 1263–1266. https://doi.org/10.1126/science.aao3539 — verified (an erratum exists: https://doi.org/10.1126/science.aav4136)
- [@christie2016sensitivity] Christie, S., Gentner, D., Call, J., & Haun, D. B. M. (2016). Sensitivity to relational similarity and object similarity in apes and children. *Current Biology*, 26(4), 531–535. https://doi.org/10.1016/j.cub.2015.12.054 — verified
- [@clarke2021number] Clarke, S., & Beck, J. (2021). The number sense represents (rational) numbers. *Behavioral and Brain Sciences*, 44, e178. https://doi.org/10.1017/S0140525X21000571 — verified
- [@cope2018abstract] Cope, A. J., Vasilaki, E., Minors, D., Sabo, C., Marshall, J. A. R., & Barron, A. B. (2018). Abstract concept learning in a simple neural network inspired by the insect brain. *PLOS Computational Biology*, 14(9), e1006435. https://doi.org/10.1371/journal.pcbi.1006435 — verified
- [@corballis2009rats] Corballis, M. C. (2009). Do rats learn rules? *Animal Behaviour*, 78(4), e1–e2. https://doi.org/10.1016/j.anbehav.2009.05.001 — verified (Crossref; argument checked against the Mondragón et al. 2009 reply)
- [@davis1988numerical] Davis, H., & Pérusse, R. (1988). Numerical competence in animals: Definitional issues, current evidence, and a new research agenda. *Behavioral and Brain Sciences*, 11(4), 561–579. https://doi.org/10.1017/S0140525X00053437 — verified
- [@dehaene2001subtracting] Dehaene, S. (2001). Subtracting pigeons: Logarithmic or linear? *Psychological Science*, 12(3), 244–246. https://doi.org/10.1111/1467-9280.00343 — verified (Crossref, PubMed: comment on Brannon et al. 2001)
- [@dehaene2022symbols] Dehaene, S., Al Roumi, F., Lakretz, Y., Planton, S., & Sablé-Meyer, M. (2022). Symbols and mental programs: A hypothesis about human singularity. *Trends in Cognitive Sciences*, 26(9), 751–766. https://doi.org/10.1016/j.tics.2022.06.010 — verified
- [@diester2007semantic] Diester, I., & Nieder, A. (2007). Semantic associations between signs and numerical categories in the prefrontal cortex. *PLoS Biology*, 5(11), e294. https://doi.org/10.1371/journal.pbio.0050294 — verified
- [@ditz2015neurons] Ditz, H. M., & Nieder, A. (2015). Neurons selective to the number of visual items in the corvid songbird endbrain. *PNAS*, 112(25), 7827–7832. https://doi.org/10.1073/pnas.1504245112 — verified
- [@ditz2020formatdependent] Ditz, H. M., & Nieder, A. (2020). Format-dependent and format-independent representation of sequential and simultaneous numerosity in the crow endbrain. *Nature Communications*, 11, 686. https://doi.org/10.1038/s41467-020-14519-2 — verified
- [@drucker2014rhesus] Drucker, C. B., & Brannon, E. M. (2014). Rhesus monkeys (*Macaca mulatta*) map number onto space. *Cognition*, 132(1), 57–67. https://doi.org/10.1016/j.cognition.2014.03.011 — verified
- [@dusek1997hippocampus] Dusek, J. A., & Eichenbaum, H. (1997). The hippocampus and memory for orderly stimulus relations. *PNAS*, 94(13), 7109–7114. https://doi.org/10.1073/pnas.94.13.7109 — verified
- [@endress2009perceptual] Endress, A. D., Nespor, M., & Mehler, J. (2009). Perceptual and memory constraints on language acquisition. *Trends in Cognitive Sciences*, 13(8), 348–353. https://doi.org/10.1016/j.tics.2009.05.005 — verified
- [@engelmann2021chimpanzees] Engelmann, J. M., Völter, C. J., O'Madagain, C., Proft, M., Haun, D. B. M., Rakoczy, H., & Herrmann, E. (2021). Chimpanzees consider alternative possibilities. *Current Biology*, 31(20), R1377–R1378. https://doi.org/10.1016/j.cub.2021.09.012 — verified (Correspondence)
- [@engelmann2023chimpanzees] Engelmann, J. M., Haux, L. M., Völter, C., Schleihauf, H., Call, J., Rakoczy, H., & Herrmann, E. (2023). Do chimpanzees reason logically? *Child Development*, 94(5), 1102–1116. https://doi.org/10.1111/cdev.13861 — verified
- [@erdohegyi2007doglogic] Erdőhegyi, Á., Topál, J., Virányi, Z., & Miklósi, Á. (2007). Dog-logic: Inferential reasoning in a two-way choice task and its restricted use. *Animal Behaviour*, 74(4), 725–737. https://doi.org/10.1016/j.anbehav.2007.03.004 — verified
- [@fagot2001discriminating] Fagot, J., Wasserman, E. A., & Young, M. E. (2001). Discriminating the relation between relations: The role of entropy in abstract conceptualization by baboons (*Papio papio*) and humans (*Homo sapiens*). *Journal of Experimental Psychology: Animal Behavior Processes*, 27(4), 316–328. https://doi.org/10.1037/0097-7403.27.4.316 — verified
- [@fagot2011generalized] Fagot, J., & Thompson, R. K. R. (2011). Generalized relational matching by Guinea baboons (*Papio papio*) in two-by-two-item analogy problems. *Psychological Science*, 22(10), 1304–1309. https://doi.org/10.1177/0956797611422916 — verified
- [@feigenson2004core] Feigenson, L., Dehaene, S., & Spelke, E. (2004). Core systems of number. *Trends in Cognitive Sciences*, 8(7), 307–314. https://doi.org/10.1016/j.tics.2004.05.002 — verified
- [@ferrigno2017universal] Ferrigno, S., Jara-Ettinger, J., Piantadosi, S. T., & Cantlon, J. F. (2017). Universal and uniquely human factors in spontaneous number perception. *Nature Communications*, 8, 13968. https://doi.org/10.1038/ncomms13968 — verified
- [@ferrigno2021reasoning] Ferrigno, S., Huang, Y., & Cantlon, J. F. (2021). Reasoning through the disjunctive syllogism in monkeys. *Psychological Science*, 32(2), 292–300. https://doi.org/10.1177/0956797620971653 — verified
- [@gallistel2000nonverbal] Gallistel, C. R., & Gelman, R. (2000). Non-verbal numerical cognition: From reals to integers. *Trends in Cognitive Sciences*, 4(2), 59–65. https://doi.org/10.1016/S1364-6613(99)01424-2 — verified (Crossref, PubMed abstract)
- [@gallistel2001response] Gallistel, C. R., Brannon, E. M., Gibbon, J., & Wusthoff, C. J. (2001). Response to Dehaene. *Psychological Science*, 12(3), 247. https://doi.org/10.1111/1467-9280.00344 — verified (Crossref)
- [@gallistel2009memory] Gallistel, C. R., & King, A. P. (2009). *Memory and the Computational Brain: Why Cognitive Science Will Transform Neuroscience*. Wiley-Blackwell. https://doi.org/10.1002/9781444310498 — verified
- [@gallistel2018finding] Gallistel, C. R. (2018). Finding numbers in the brain. *Philosophical Transactions of the Royal Society B*, 373(1740), 20170119. https://doi.org/10.1098/rstb.2017.0119 — verified
- [@gautam2021monkeys] Gautam, S., Suddendorf, T., & Redshaw, J. (2021). Do monkeys and young children understand exclusive "or" relations? A commentary on Ferrigno et al. (2021). *Psychological Science*, 32(11), 1865–1867. https://doi.org/10.1177/09567976211024641 — verified
- [@gautam2021young] Gautam, S., Suddendorf, T., & Redshaw, J. (2021). When can young children reason about an exclusive disjunction? A follow up to Mody and Carey (2016). *Cognition*, 207, 104507. https://doi.org/10.1016/j.cognition.2020.104507 — verified (Crossref, PubMed abstract; published online 2020)
- [@gazes2012cognitive] Gazes, R. P., Chee, N. W., & Hampton, R. R. (2012). Cognitive mechanisms for transitive inference performance in rhesus monkeys: Measuring the influence of associative strength and inferred order. *Journal of Experimental Psychology: Animal Behavior Processes*, 38(4), 331–345. https://doi.org/10.1037/a0030306 — verified
- [@gentner2008relational] Gentner, D., & Christie, S. (2008). Relational language supports relational cognition in humans and apes. *Behavioral and Brain Sciences*, 31(2), 136–137. https://doi.org/10.1017/S0140525X08003622 — verified
- [@gentner2010bootstrapping] Gentner, D. (2010). Bootstrapping the mind: Analogical processes and symbol systems. *Cognitive Science*, 34(5), 752–775. https://doi.org/10.1111/j.1551-6709.2010.01114.x — verified
- [@giurfa2001concepts] Giurfa, M., Zhang, S., Jenett, A., Menzel, R., & Srinivasan, M. V. (2001). The concepts of 'sameness' and 'difference' in an insect. *Nature*, 410(6831), 930–933. https://doi.org/10.1038/35073582 — verified
- [@giurfa2021learning] Giurfa, M. (2021). Learning of sameness/difference relationships by honey bees: Performance, strategies and ecological context. *Current Opinion in Behavioral Sciences*, 37, 1–6. https://doi.org/10.1016/j.cobeha.2020.05.008 — verified
- [@grosenick2007fish] Grosenick, L., Clement, T. S., & Fernald, R. D. (2007). Fish can infer social rank by observation alone. *Nature*, 445(7126), 429–432. https://doi.org/10.1038/nature05511 — verified (an erratum exists: https://doi.org/10.1038/nature05646)
- [@guiraud2018highspeed] Guiraud, M., Roper, M., & Chittka, L. (2018). High-speed videography reveals how honeybees can turn a spatial concept learning task into a simple discrimination task by stereotyped flight movements and sequential inspection of pattern elements. *Frontiers in Psychology*, 9, 1347. https://doi.org/10.3389/fpsyg.2018.01347 — verified
- [@hahn2021working] Hahn, L. A., Balakhonov, D., Fongaro, E., Nieder, A., & Rose, J. (2021). Working memory capacity of crows and monkeys arises from similar neuronal computations. *eLife*, 10, e72783. https://doi.org/10.7554/eLife.72783 — verified (Crossref, PubMed abstract, full text PMC8660017; added in pass p90)
- [@hallinan2008ontogeny] Hallinan, E. V., & Kuhlmeier, V. A. (2008). Ontogeny, phylogeny, and the relational reinterpretation hypothesis. *Behavioral and Brain Sciences*, 31(2), 138–139. https://doi.org/10.1017/S0140525X08003646 — verified
- [@harshaw2015comment] Harshaw, C. (2015). Comment on "Number-space mapping in the newborn chick resembles humans' mental number line". *Science*, 348(6242), 1438. https://doi.org/10.1126/science.aaa9565 — verified
- [@hauser2002rule] Hauser, M. D., Weiss, D., & Marcus, G. (2002). Rule learning by cotton-top tamarins. *Cognition*, 86(1), B15–B22. https://doi.org/10.1016/S0010-0277(02)00139-7 — verified; **RETRACTED** (Crossref title carries "RETRACTED"; retraction notice: *Cognition*, 117(1), 106, 2010, https://doi.org/10.1016/j.cognition.2010.08.013); cited only to flag the retraction
- [@hochmann2017children] Hochmann, J.-R., Tuerk, A. S., Sanborn, S., Zhu, R., Long, R., Dempster, M., & Carey, S. (2017). Children's representation of abstract relations in relational/array match-to-sample tasks. *Cognitive Psychology*, 99, 17–43. https://doi.org/10.1016/j.cogpsych.2017.11.001 — verified
- [@howard2018numerical] Howard, S. R., Avarguès-Weber, A., Garcia, J. E., Greentree, A. D., & Dyer, A. G. (2018). Numerical ordering of zero in honey bees. *Science*, 360(6393), 1124–1126. https://doi.org/10.1126/science.aar4975 — verified
- [@howard2019numerical] Howard, S. R., Avarguès-Weber, A., Garcia, J. E., Greentree, A. D., & Dyer, A. G. (2019). Numerical cognition in honeybees enables addition and subtraction. *Science Advances*, 5(2), eaav0961. https://doi.org/10.1126/sciadv.aav0961 — verified
- [@howard2019symbolic] Howard, S. R., Avarguès-Weber, A., Garcia, J. E., Greentree, A. D., & Dyer, A. G. (2019). Symbolic representation of numerosity by honeybees (*Apis mellifera*): Matching characters to small quantities. *Proceedings of the Royal Society B*, 286(1904), 20190238. https://doi.org/10.1098/rspb.2019.0238 — verified
- [@howard2020reply] Howard, S. R., Avarguès-Weber, A., Garcia, J. E., Greentree, A. D., & Dyer, A. G. (2020). Reply to comment on Howard et al. (2019): 'Nothing to dance about: unclear evidence for symbolic representations and numerical competence in honeybees'. *Proceedings of the Royal Society B*, 287(1925), 20200095. https://doi.org/10.1098/rspb.2020.0095 — verified
- [@hupe2017comment] Hupé, J.-M. (2017). Comment on "Ducklings imprint on the relational concept of 'same or different'". *Science*, 355(6327), 806. https://doi.org/10.1126/science.aah6047 — verified
- [@jensen2015implicit] Jensen, G., Muñoz, F., Alkan, Y., Ferrera, V. P., & Terrace, H. S. (2015). Implicit value updating explains transitive inference performance: The betasort model. *PLOS Computational Biology*, 11(9), e1004523. https://doi.org/10.1371/journal.pcbi.1004523 — verified
- [@jensen2019reward] Jensen, G., Alkan, Y., Ferrera, V. P., & Terrace, H. S. (2019). Reward associations do not explain transitive inference performance in monkeys. *Science Advances*, 5(7), eaaw2089. https://doi.org/10.1126/sciadv.aaw2089 — verified
- [@jones2024chimpanzees] Jones, B., & Call, J. (2024). Chimpanzees (*Pan troglodytes*) recognize that their guesses could be wrong and can pass a two-cup disjunctive syllogism task. *Biology Letters*, 20(6), 20240051. https://doi.org/10.1098/rsbl.2024.0051 — verified
- [@jones2025contrasting] Jones, B., & Call, J. (2025). Contrasting two versions of the 4-cup 2-item disjunctive syllogism task in great apes. *Animal Cognition*, 28, 3. https://doi.org/10.1007/s10071-024-01927-w — verified (correction: *Animal Cognition*, 28, 72, 2025, https://doi.org/10.1007/s10071-025-01996-5; it only adds a missing conflict-of-interest statement)
- [@kamil1997seedstoring] Kamil, A. C., & Jones, J. E. (1997). The seed-storing corvid Clark's nutcracker learns geometric relationships among landmarks. *Nature*, 390(6657), 276–279. https://doi.org/10.1038/36840 — verified (in note 14; cited here only in the addendum cross-reference, residual R04)
- [@kamil1999how] Kamil, A. C., & Jones, J. E. (1999). How do they, indeed? A reply to Biegler et al. *Animal Behaviour*, 57(3), F9–F10. https://doi.org/10.1006/anbe.1998.1004 — verified (in note 14, pass p90, residual R04; opening paragraphs read)
- [@katz2002mechanisms] Katz, J. S., Wright, A. A., & Bachevalier, J. (2002). Mechanisms of same–different abstract-concept learning by rhesus monkeys (*Macaca mulatta*). *Journal of Experimental Psychology: Animal Behavior Processes*, 28(4), 358–368. https://doi.org/10.1037/0097-7403.28.4.358 — verified
- [@katz2006same] Katz, J. S., & Wright, A. A. (2006). Same/different abstract-concept learning by pigeons. *Journal of Experimental Psychology: Animal Behavior Processes*, 32(1), 80–86. https://doi.org/10.1037/0097-7403.32.1.80 — verified
- [@kirschhock2021behavioral] Kirschhock, M. E., Ditz, H. M., & Nieder, A. (2021). Behavioral and neuronal representation of numerosity zero in the crow. *Journal of Neuroscience*, 41(22), 4889–4896. https://doi.org/10.1523/JNEUROSCI.0090-21.2021 — verified
- [@kirschhock2022number] Kirschhock, M. E., & Nieder, A. (2022). Number selective sensorimotor neurons in the crow translate perceived numerosity into number of actions. *Nature Communications*, 13, 6913. https://doi.org/10.1038/s41467-022-34457-5 — verified
- [@kobylkov2022number] Kobylkov, D., Mayer, U., Zanon, M., & Vallortigara, G. (2022). Number neurons in the nidopallium of young domestic chicks. *PNAS*, 119(32), e2201039119. https://doi.org/10.1073/pnas.2201039119 — verified (bioRxiv preprint 10.1101/2022.01.21.475044 superseded)
- [@kroupin2022find] Kroupin, I. G., & Carey, S. E. (2022). You cannot find what you are not looking for: Population differences in relational reasoning are sometimes differences in inductive biases alone. *Cognition*, 222, 105007. https://doi.org/10.1016/j.cognition.2021.105007 — verified
- [@langbein2017comment] Langbein, J., & Puppe, B. (2017). Comment on "Ducklings imprint on the relational concept of 'same or different'". *Science*, 355(6327), 806. https://doi.org/10.1126/science.aai7431 — verified
- [@leahy2020acquisition] Leahy, B. P., & Carey, S. E. (2020). The acquisition of modal concepts. *Trends in Cognitive Sciences*, 24(1), 65–78. https://doi.org/10.1016/j.tics.2019.11.004 — verified (claim checked against the abstract and citing-paper summaries)
- [@leibovich2017sense] Leibovich, T., Katzin, N., Harel, M., & Henik, A. (2017). From "sense of number" to "sense of magnitude": The role of continuous magnitudes in numerical cognition. *Behavioral and Brain Sciences*, 40, e164. https://doi.org/10.1017/S0140525X16000960 — verified (online 2016; claim wording corrected by verifier against the abstract)
- [@liao2024crows] Liao, D. A., Brecht, K. F., Veit, L., & Nieder, A. (2024). Crows "count" the number of self-generated vocalizations. *Science*, 384(6698), 874–877. https://doi.org/10.1126/science.adl0984 — verified
- [@livingstone2014symbol] Livingstone, M. S., Pettine, W. W., Srihasam, K., Moore, B., Morocz, I. A., & Lee, D. (2014). Symbol addition by monkeys provides evidence for normalized quantity coding. *PNAS*, 111(18), 6822–6827. https://doi.org/10.1073/pnas.1404208111 — verified
- [@maboudi2020bumblebees] MaBouDi, H., Galpayage Dona, H. S., Gatto, E., Loukola, O. J., Buckley, E., Onoufriou, P. D., Skorupski, P., & Chittka, L. (2020). Bumblebees use sequential scanning of countable items in visual patterns to solve numerosity tasks. *Integrative and Comparative Biology*, 60(4), 929–942. https://doi.org/10.1093/icb/icaa025 — verified
- [@maboudi2021nonnumerical] MaBouDi, H., Barron, A. B., Li, S., Honkanen, M., Loukola, O. J., Peng, F., Li, W., Marshall, J. A. R., Cope, A., Vasilaki, E., & Solvi, C. (2021). Non-numerical strategies used by bees to solve numerical cognition tasks. *Proceedings of the Royal Society B*, 288(1945), 20202711. https://doi.org/10.1098/rspb.2020.2711 — verified
- [@maclean2008social] MacLean, E. L., Merritt, D. J., & Brannon, E. M. (2008). Social complexity predicts transitive reasoning in prosimian primates. *Animal Behaviour*, 76(2), 479–486. https://doi.org/10.1016/j.anbehav.2008.01.025 — verified (claim qualified by verifier: the lemur difference disappeared after ordered correction training in Experiment 2)
- [@mangalam2015comment] Mangalam, M., & Karve, S. (2015). Comment on "Number-space mapping in the newborn chick resembles humans' mental number line". *Science*, 348(6242), 1438. https://doi.org/10.1126/science.aaa8577 — verified
- [@martinho2016ducklings] Martinho, A., & Kacelnik, A. (2016). Ducklings imprint on the relational concept of "same or different". *Science*, 353(6296), 286–288. https://doi.org/10.1126/science.aaf4247 — verified
- [@martinho2017response] Martinho, A., & Kacelnik, A. (2017). Response to Comments on "Ducklings imprint on the relational concept of 'same or different'". *Science*, 355(6327), 806. https://doi.org/10.1126/science.aai8397 — verified
- [@matsuzawa1985use] Matsuzawa, T. (1985). Use of numbers by a chimpanzee. *Nature*, 315(6014), 57–59. https://doi.org/10.1038/315057a0 — verified
- [@mcgonigle1977monkeys] McGonigle, B. O., & Chalmers, M. (1977). Are monkeys logical? *Nature*, 267(5613), 694–696. https://doi.org/10.1038/267694a0 — verified (no abstract; design and result checked against a secondary summary, PMC7433877)
- [@meck1983mode] Meck, W. H., & Church, R. M. (1983). A mode control model of counting and timing processes. *Journal of Experimental Psychology: Animal Behavior Processes*, 9(3), 320–334. https://doi.org/10.1037/0097-7403.9.3.320 — verified
- [@merritt2009empty] Merritt, D. J., Rugani, R., & Brannon, E. M. (2009). Empty sets as part of the numerical continuum: Conceptual precursors to the zero concept in rhesus monkeys. *Journal of Experimental Psychology: General*, 138(2), 258–269. https://doi.org/10.1037/a0015231 — verified
- [@merritt2010monkeys] Merritt, D. J., Casasanto, D., & Brannon, E. M. (2010). Do monkeys think in metaphors? Representations of space and time in monkeys and humans. *Cognition*, 117(2), 191–202. https://doi.org/10.1016/j.cognition.2010.08.011 — verified
- [@messina2022neurons] Messina, A., Potrich, D., Schiona, I., Sovrano, V. A., Fraser, S. E., Brennan, C. H., & Vallortigara, G. (2022). Neurons in the dorso-central division of zebrafish pallium respond to change in visual numerosity. *Cerebral Cortex*, 32(2), 418–428. https://doi.org/10.1093/cercor/bhab218 — verified
- [@mody2016emergence] Mody, S., & Carey, S. (2016). The emergence of reasoning by the disjunctive syllogism in early childhood. *Cognition*, 154, 40–48. https://doi.org/10.1016/j.cognition.2016.05.012 — verified
- [@mondragon2009rats] Mondragón, E., Murphy, R. A., & Murphy, V. A. (2009). Rats do learn XYX rules. *Animal Behaviour*, 78(4), e3–e4. https://doi.org/10.1016/j.anbehav.2009.07.013 — verified (claim checked against the authors' accepted manuscript, City Research Online)
- [@murphy2008rule] Murphy, R. A., Mondragón, E., & Murphy, V. A. (2008). Rule learning by rats. *Science*, 319(5871), 1849–1851. https://doi.org/10.1126/science.1151564 — verified
- [@nieder2002representation] Nieder, A., Freedman, D. J., & Miller, E. K. (2002). Representation of the quantity of visual items in the primate prefrontal cortex. *Science*, 297(5587), 1708–1711. https://doi.org/10.1126/science.1072493 — verified
- [@nieder2003coding] Nieder, A., & Miller, E. K. (2003). Coding of cognitive magnitude: Compressed scaling of numerical information in the primate prefrontal cortex. *Neuron*, 37(1), 149–157. https://doi.org/10.1016/S0896-6273(02)01144-3 — verified
- [@nieder2004parietofrontal] Nieder, A., & Miller, E. K. (2004). A parieto-frontal network for visual numerical information in the monkey. *PNAS*, 101(19), 7457–7462. https://doi.org/10.1073/pnas.0402239101 — verified
- [@nieder2006temporal] Nieder, A., Diester, I., & Tudusciuc, O. (2006). Temporal and spatial enumeration processes in the primate parietal cortex. *Science*, 313(5792), 1431–1435. https://doi.org/10.1126/science.1130308 — verified
- [@nieder2009representation] Nieder, A., & Dehaene, S. (2009). Representation of number in the brain. *Annual Review of Neuroscience*, 32, 185–208. https://doi.org/10.1146/annurev.neuro.051508.135550 — verified
- [@nieder2012supramodal] Nieder, A. (2012). Supramodal numerosity selectivity of neurons in primate prefrontal and posterior parietal cortices. *PNAS*, 109(29), 11860–11865. https://doi.org/10.1073/pnas.1204580109 — verified
- [@nieder2016neuronal] Nieder, A. (2016). The neuronal code for number. *Nature Reviews Neuroscience*, 17(6), 366–382. https://doi.org/10.1038/nrn.2016.40 — verified
- [@nieder2016representing] Nieder, A. (2016). Representing something out of nothing: The dawning of zero. *Trends in Cognitive Sciences*, 20(11), 830–842. https://doi.org/10.1016/j.tics.2016.08.008 — verified (Crossref, PubMed abstract)
- [@nieder2021evolutionary] Nieder, A. (2021). The evolutionary history of brains for numbers. *Trends in Cognitive Sciences*, 25(7), 608–621. https://doi.org/10.1016/j.tics.2021.03.012 — verified (Crossref, PubMed abstract)
- [@nunez2017ancestral] Núñez, R., & Fias, W. (2017). Ancestral mental number lines: What is the evidence? *Cognitive Science*, 41(8), 2262–2266. https://doi.org/10.1111/cogs.12296 — verified (online 2015, issue 2017; claim wording corrected by verifier against the abstract)
- [@obozova2015analogical] Obozova, T., Smirnova, A., Zorina, Z., & Wasserman, E. (2015). Analogical reasoning in amazons. *Animal Cognition*, 18(6), 1363–1371. https://doi.org/10.1007/s10071-015-0882-0 — verified (Crossref, PubMed abstract: two orange-winged amazons, spontaneous RMTS after identity MTS)
- [@pazymino2004pinyon] Paz-y-Miño C., G., Bond, A. B., Kamil, A. C., & Balda, R. P. (2004). Pinyon jays use transitive inference to predict social dominance. *Nature*, 430(7001), 778–781. https://doi.org/10.1038/nature02723 — verified (claim corrected by verifier: first controlled demonstration of social TI, not of TI as such)
- [@penn2007causal] Penn, D. C., & Povinelli, D. J. (2007). Causal cognition in human and nonhuman animals: A comparative, critical review. *Annual Review of Psychology*, 58, 97–118. https://doi.org/10.1146/annurev.psych.58.110405.085555 — verified (Crossref; online 2006)
- [@penn2008darwinsa] Penn, D. C., Holyoak, K. J., & Povinelli, D. J. (2008). Darwin's mistake: Explaining the discontinuity between human and nonhuman minds. *Behavioral and Brain Sciences*, 31(2), 109–130. https://doi.org/10.1017/S0140525X08003543 — verified (Crossref abstract)
- [@penn2008darwinsb] Penn, D. C., Holyoak, K. J., & Povinelli, D. J. (2008). Darwin's triumph: Explaining the uniqueness of the human mind without a deus ex machina. *Behavioral and Brain Sciences*, 31(2), 153–178. https://doi.org/10.1017/S0140525X08003798 — verified (Crossref abstract; authors' response to commentaries)
- [@pepperberg1987acquisition] Pepperberg, I. M. (1987). Acquisition of the same/different concept by an African Grey parrot (*Psittacus erithacus*): Learning with respect to categories of color, shape, and material. *Animal Learning & Behavior*, 15(4), 423–432. https://doi.org/10.3758/BF03205051 — verified (Crossref)
- [@pepperberg2005number] Pepperberg, I. M., & Gordon, J. D. (2005). Number comprehension by a Grey parrot (*Psittacus erithacus*), including a zero-like concept. *Journal of Comparative Psychology*, 119(2), 197–209. https://doi.org/10.1037/0735-7036.119.2.197 — verified (Crossref, abstract checked)
- [@pepperberg2006grey] Pepperberg, I. M. (2006). Grey parrot numerical competence: A review. *Animal Cognition*, 9(4), 377–391. https://doi.org/10.1007/s10071-006-0034-7 — verified (Crossref, PubMed)
- [@pepperberg2008difficulties] Pepperberg, I. M. (2008). Difficulties with "humaniqueness". *Behavioral and Brain Sciences*, 31(2), 143–144. https://doi.org/10.1017/S0140525X08003695 — verified (Crossref abstract; reference list includes the parrot studies)
- [@pepperberg2012further] Pepperberg, I. M. (2012). Further evidence for addition and numerical competence by a Grey parrot (*Psittacus erithacus*). *Animal Cognition*, 15(4), 711–717. https://doi.org/10.1007/s10071-012-0470-5 — verified (erratum: *Animal Cognition*, 15(4), 719, https://doi.org/10.1007/s10071-012-0476-z)
- [@pepperberg2012grey] Pepperberg, I. M., & Carey, S. (2012). Grey parrot number acquisition: The inference of cardinal value from ordinal position on the numeral list. *Cognition*, 125(2), 219–232. https://doi.org/10.1016/j.cognition.2012.07.003 — verified (Crossref, PubMed abstract)
- [@pepperberg2013reasoning] Pepperberg, I. M., Koepke, A., Livingston, P., Girard, M., & Hartsfield, L. A. (2013). Reasoning by inference: Further studies on exclusion in grey parrots (*Psittacus erithacus*). *Journal of Comparative Psychology*, 127(3), 272–281. https://doi.org/10.1037/a0031641 — verified (Crossref, abstract checked)
- [@pepperberg2019logical] Pepperberg, I. M., Gray, S. L., Mody, S., Cornero, F. M., & Carey, S. (2019). Logical reasoning by a Grey parrot? A case study of the disjunctive syllogism. *Behaviour*, 156(5–8), 409–445. https://doi.org/10.1163/1568539X-00003528 — verified (Crossref abstract; online 2018, issue 2019)
- [@platt1971localization] Platt, J. R., & Johnson, D. M. (1971). Localization of position within a homogeneous behavior chain: Effects of error contingencies. *Learning and Motivation*, 2(4), 386–414. https://doi.org/10.1016/0023-9690(71)90020-8 — verified (Crossref; no abstract available; procedure checked against a secondary summary, PMC7870758; claim qualified by verifier)
- [@premack1983codes] Premack, D. (1983). The codes of man and beasts. *Behavioral and Brain Sciences*, 6(1), 125–136. https://doi.org/10.1017/S0140525X00015077 — verified (Crossref abstract; claim qualified by verifier)
- [@premack1994levels] Premack, D., & Premack, A. J. (1994). Levels of causal understanding in chimpanzees and children. *Cognition*, 50(1–3), 347–362. https://doi.org/10.1016/0010-0277(94)90035-3 — verified (Crossref; no abstract; result checked against secondary summaries, PMC3625412 and PMC3973590: one of four chimpanzees succeeded; claim corrected by verifier)
- [@premack2007human] Premack, D. (2007). Human and animal cognition: Continuity and discontinuity. *PNAS*, 104(35), 13861–13867. https://doi.org/10.1073/pnas.0706147104 — verified (Crossref abstract)
- [@quiltydunn2023best] Quilty-Dunn, J., Porot, N., & Mandelbaum, E. (2023). The best game in town: The reemergence of the language-of-thought hypothesis across the cognitive sciences. *Behavioral and Brain Sciences*, 46, e261. https://doi.org/10.1017/S0140525X22002849 — verified (online 2022; Crossref abstract)
- [@ramirezcardenas2016neuronal] Ramirez-Cardenas, A., Moskaleva, M., & Nieder, A. (2016). Neuronal representation of numerosity zero in the primate parieto-frontal number network. *Current Biology*, 26(10), 1285–1294. https://doi.org/10.1016/j.cub.2016.03.052 — verified (Crossref, PubMed abstract)
- [@roitman2007monotonic] Roitman, J. D., Brannon, E. M., & Platt, M. L. (2007). Monotonic coding of numerosity in macaque lateral intraparietal area. *PLoS Biology*, 5(8), e208. https://doi.org/10.1371/journal.pbio.0050208 — verified (Crossref, abstract checked)
- [@rozin1976evolution] Rozin, P. (1976). The evolution of intelligence and access to the cognitive unconscious. In J. M. Sprague & A. N. Epstein (Eds.), *Progress in Psychobiology and Physiological Psychology* (Vol. 6, pp. 245–280). Academic Press. No DOI (OpenAlex record W3110194620, without venue). — verified (bibliographic, aligned with note 03 in pass p90: OpenAlex chapter record with exact title, author and year; series volume 6, Academic Press, 1976, confirmed in the Open Library catalogue; volume 6, first page 245, editors and pages 245–280 confirmed by citing references deposited in Crossref; chapter not read, cited as title-level background)
- [@rugani2015number] Rugani, R., Vallortigara, G., Priftis, K., & Regolin, L. (2015). Number-space mapping in the newborn chick resembles humans' mental number line. *Science*, 347(6221), 534–536. https://doi.org/10.1126/science.aaa1379 — verified (Crossref abstract)
- [@rugani2015response] Rugani, R., Vallortigara, G., Priftis, K., & Regolin, L. (2015). Response to Comments on "Number-space mapping in the newborn chick resembles humans' mental number line". *Science*, 348(6242), 1438. https://doi.org/10.1126/science.aab0002 — verified (Crossref, OpenAlex abstract)
- [@rugani2020numerical] Rugani, R., Vallortigara, G., Priftis, K., & Regolin, L. (2020). Numerical magnitude, rather than individual bias, explains spatial numerical association in newborn chicks. *eLife*, 9, e54662. https://doi.org/10.7554/eLife.54662 — verified (Crossref, OpenAlex abstract)
- [@sablemeyer2021sensitivity] Sablé-Meyer, M., Fagot, J., Caparos, S., van Kerkoerle, T., Amalric, M., & Dehaene, S. (2021). Sensitivity to geometric shape regularity in humans and baboons: A putative signature of human singularity. *PNAS*, 118(16), e2023123118. https://doi.org/10.1073/pnas.2023123118 — verified (Crossref, OpenAlex abstract)
- [@sawamura2002numerical] Sawamura, H., Shima, K., & Tanji, J. (2002). Numerical representation for action in the parietal cortex of the monkey. *Nature*, 415(6874), 918–922. https://doi.org/10.1038/415918a — verified (Crossref, PubMed abstract)
- [@schloegl2009see] Schloegl, C., Dierks, A., Gajdon, G. K., Huber, L., Kotrschal, K., & Bugnyar, T. (2009). What you see is what you get? Exclusion performances in ravens and keas. *PLoS ONE*, 4(8), e6368. https://doi.org/10.1371/journal.pone.0006368 — verified (Crossref, OpenAlex abstract)
- [@shaki2020nothing] Shaki, S., & Fischer, M. H. (2020). Nothing to dance about: Unclear evidence for symbolic representations and numerical competence in honeybees. A comment on: Symbolic representation of numerosity by honeybees (*Apis mellifera*): Matching characters to small quantities. *Proceedings of the Royal Society B*, 287(1925), 20192840. https://doi.org/10.1098/rspb.2019.2840 — corrected (full title per Crossref/PubMed; arguments checked against PMC summary)
- [@shettleworth2012modularity] Shettleworth, S. J. (2012). Modularity, comparative cognition and human uniqueness. *Philosophical Transactions of the Royal Society B*, 367(1603), 2794–2802. https://doi.org/10.1098/rstb.2012.0211 — verified (Crossref, OpenAlex abstract)
- [@skorupski2018counting] Skorupski, P., MaBouDi, H., Galpayage Dona, H. S., & Chittka, L. (2018). Counting insects. *Philosophical Transactions of the Royal Society B*, 373(1740), 20160513. https://doi.org/10.1098/rstb.2016.0513 — verified (Crossref, OpenAlex abstract)
- [@smirnova2015crows] Smirnova, A., Zorina, Z., Obozova, T., & Wasserman, E. (2015). Crows spontaneously exhibit analogical reasoning. *Current Biology*, 25(2), 256–260. https://doi.org/10.1016/j.cub.2014.11.063 — verified (Crossref, PubMed abstract; online 2014)
- [@smirnova2021crows] Smirnova, A. A., Obozova, T. A., Zorina, Z. A., & Wasserman, E. A. (2021). How do crows and parrots come to spontaneously perceive relations-between-relations? *Current Opinion in Behavioral Sciences*, 37, 109–117. https://doi.org/10.1016/j.cobeha.2020.11.009 — verified (Crossref; no abstract available)
- [@tencate2012revisiting] ten Cate, C., & Okanoya, K. (2012). Revisiting the syntactic abilities of non-human animals: Natural vocalizations and artificial grammar learning. *Philosophical Transactions of the Royal Society B*, 367(1598), 1984–1994. https://doi.org/10.1098/rstb.2012.0055 — verified (Crossref, OpenAlex abstract)
- [@thompson1997languagenaive] Thompson, R. K. R., Oden, D. L., & Boysen, S. T. (1997). Language-naive chimpanzees (*Pan troglodytes*) judge relations between relations in a conceptual matching-to-sample task. *Journal of Experimental Psychology: Animal Behavior Processes*, 23(1), 31–43. https://doi.org/10.1037/0097-7403.23.1.31 — verified (Crossref, OpenAlex abstract)
- [@thompson2000categorical] Thompson, R. K. R., & Oden, D. L. (2000). Categorical perception and conceptual judgments by nonhuman primates: The paleological monkey and the analogical ape. *Cognitive Science*, 24(3), 363–396. https://doi.org/10.1207/s15516709cog2403_2 — verified (Crossref, OpenAlex abstract)
- [@tibbetts2019transitive] Tibbetts, E. A., Agudelo, J., Pandit, S., & Riojas, J. (2019). Transitive inference in *Polistes* paper wasps. *Biology Letters*, 15(5), 20190015. https://doi.org/10.1098/rsbl.2019.0015 — verified (Crossref, PMC6548734; KQ7 claim corrected by verifier)
- [@vasconcelos2008transitive] Vasconcelos, M. (2008). Transitive inference in non-human animals: An empirical and theoretical analysis. *Behavioural Processes*, 78(3), 313–334. https://doi.org/10.1016/j.beproc.2008.02.017 — verified (Crossref, PubMed abstract; Challenge 10 claim corrected by verifier)
- [@veit2013abstract] Veit, L., & Nieder, A. (2013). Abstract rule neurons in the endbrain support intelligent behaviour in corvid songbirds. *Nature Communications*, 4, 2878. https://doi.org/10.1038/ncomms3878 — verified (Crossref, PubMed abstract; full text read on the publisher page in pass p90: 'match' versus 'nonmatch' rules)
- [@versace2017spontaneous] Versace, E., Spierings, M. J., Caffini, M., ten Cate, C., & Vallortigara, G. (2017). Spontaneous generalization of abstract multimodal patterns in young domestic chicks. *Animal Cognition*, 20(3), 521–529. https://doi.org/10.1007/s10071-017-1079-5 — verified (Crossref, PubMed abstract)
- [@viswanathan2013neuronal] Viswanathan, P., & Nieder, A. (2013). Neuronal correlates of a visual "sense of number" in primate parietal and prefrontal cortices. *PNAS*, 110(27), 11187–11192. https://doi.org/10.1073/pnas.1308141110 — verified (Crossref abstract, PMC3704030: monkeys performed a colour-matching task)
- [@vonfersen1991transitive] von Fersen, L., Wynne, C. D. L., Delius, J. D., & Staddon, J. E. R. (1991). Transitive inference formation in pigeons. *Journal of Experimental Psychology: Animal Behavior Processes*, 17(3), 334–341. https://doi.org/10.1037/0097-7403.17.3.334 — verified (Crossref, OpenAlex abstract; evidence-table entry corrected by verifier)
- [@wagener2018neurons] Wagener, L., Loconsole, M., Ditz, H. M., & Nieder, A. (2018). Neurons in the endbrain of numerically naive crows spontaneously encode visual numerosity. *Current Biology*, 28(7), 1090–1094.e4. https://doi.org/10.1016/j.cub.2018.02.023 — verified (Crossref, PubMed abstract)
- [@wallis2001single] Wallis, J. D., Anderson, K. C., & Miller, E. K. (2001). Single neurons in prefrontal cortex encode abstract rules. *Nature*, 411(6840), 953–956. https://doi.org/10.1038/35082081 — verified (Crossref, PubMed abstract)
- [@wasserman2010same] Wasserman, E. A., & Young, M. E. (2010). Same–different discrimination: The keel and backbone of thought and reasoning. *Journal of Experimental Psychology: Animal Behavior Processes*, 36(1), 3–22. https://doi.org/10.1037/a0016327 — verified (Crossref, OpenAlex abstract)
- [@wynne1995reinforcement] Wynne, C. D. L. (1995). Reinforcement accounts for transitive inference performance. *Animal Learning & Behavior*, 23(2), 207–217. https://doi.org/10.3758/BF03199936 — verified (Crossref; abstract read from publisher PDF)
- [@young1997entropy] Young, M. E., & Wasserman, E. A. (1997). Entropy detection by pigeons: Response to mixed visual displays after same–different discrimination training. *Journal of Experimental Psychology: Animal Behavior Processes*, 23(2), 157–170. https://doi.org/10.1037/0097-7403.23.2.157 — verified (Crossref, OpenAlex abstract)
- [@zanon2026stimuli] Zanon, M., Vallortigara, G., Garcia, J. E., Dyer, A. G., Avarguès-Weber, A., Giurfa, M., Greentree, A. D., & Howard, S. R. (2026). Stimuli that fit: A biology-aligned approach to numerical cognition research. *Proceedings of the Royal Society B*, 293(2069), 20253057. https://doi.org/10.1098/rspb.2025.3057 — verified (Crossref, PubMed abstract)

### Seed-landmark audit

All 18 seed entries in the brief were found. Corrections and notes:
- Cantlon and Brannon: the brief's "2006/2007" refers to two distinct papers, both verified (Psychological Science 2006; PLoS Biology 2007).
- Howard et al. 2018: the full author list is Howard, Avarguès-Weber, Garcia, Greentree and Dyer, as in the seed; *Science* 360:1124–1126.
- Ditz and Nieder 2015 (*PNAS* 112:7827–7832) and Kirschhock, Ditz and Nieder 2021 (*Journal of Neuroscience* 41:4889–4896, "Behavioral and neuronal representation of numerosity zero in the crow") verified; the seed omitted the 2021 title.
- Giurfa et al. 2001: the title uses quoted 'sameness' and 'difference'.
- Ferrigno, Huang and Cantlon 2021: *Psychological Science* 32(2):292–300; the subjects were baboons ("monkeys" in the title).
- Paz-y-Miño et al. 2004: the first author is indexed as "Paz-y-Miño C., G.".
- Penn, Holyoak and Povinelli 2008: target article 31:109–130; the authors' reply is a separate item (31:153–178).
- Grosenick et al. 2007: an erratum exists (*Nature* 446:102).
- Not in the seed list but needed for honesty: the tamarin rule-learning paper (Hauser, Weiss and Marcus 2002) is retracted.
