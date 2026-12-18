---
title: "Digest of Chapter 01"
status: reviewed
date: 2026-12-07
sources: ["01"]
method: LLM-assisted digest of a reviewed chapter, see workflows/chapters.js
---

# Digest of Chapter 01: Classical foundations: the computational theory of mind, the Language of Thought, the algebraic mind and the computational brain

## Thesis

The classical strands converge on one algorithmic picture of explicit, central human
thought (discrete constituents, structure-sensitive processes, operations over
variables, role–filler binding, hierarchical composition), argued from different
premises at different levels [Marr:A]; it is not claimed for every system, since the LoT
revival allows non-recursive LoTs and Carey gives core cognition an iconic format, and
for the core-knowledge strand it is the chapter's inference, since Spelke places
productive composition in language. On Fodor and McLaughlin's nomological-necessity
criterion the systematicity challenge is unmet, because learned systematicity depends on
training regimes [Marr:A]; Aizawa argues that the argument's standard defeats classicism
too. Gallistel and King's premise that cognition needs unbounded access to stored
quantities is largely untouched by the critics reviewed, but their conclusion of
digital, addressable, molecular storage is undemonstrated, and no independent
replication of its Purkinje-cell anchor was located [Marr:C/I; the link imposes on the
hardware the addressable read/write memory the computational premise requires].
Complexity theory formalises the globality
(not the isotropy) half of Fodor's problem, and its limits bind every architecture
[Marr:C]. The strands diverge on seven questions (Table 4 of the chapter), and several
of the tradition's weakest inferences cross levels without a stated link [Marr:C/A/I].

## Key claims

1. CTM and LoT are logically distinct; Chalmers accepts a representational and rejects a
   computational LoT [@rescorla2015computational; @rescorla2019language;
   @chalmers2023computational] [Marr:A]. *Established* as a conceptual distinction.
2. Three level-crossing pitfalls: implementation as refutation [@fodor1988connectionism]
   [Marr:A/I], algorithm from model fit [@griffiths2023hazards] [Marr:C/A], algorithm from
   neural data alone [@jonas2017could] [Marr:I/A]. *Established* as methodology; the
   microprocessor result is a *single study*.
3. Thought has combinatorial syntax and semantics and processes are sensitive to it
   [@fodor1987psychosemantics; @fodor1988connectionism] [Marr:A]; networks either fail to
   explain systematicity or implement a classical architecture [@fodor1988connectionism]
   [Marr:A/I]. *Contested.*
4. Tensor-product constituents are not tokened, and nothing makes systematicity
   nomologically necessary [@fodor1990connectionism; @smolensky1990tensor] [Marr:A].
   *Contested.*
5. Networks show weak but not strong systematicity [@hadley1994systematicity] [Marr:A]; SCAN
   confirmed it [@lake2018generalization] [Marr:A]. *Replicated with caveats.*
6. A meta-learned transformer matched human systematicity [@lake2023human] [Marr:A], but a
   re-test found failures slightly out of distribution [@goodale2026fodor] [Marr:A].
   *Contested*; one peer-reviewed re-test.
7. Tensor products violate variable–value independence while human judgements do not
   [@martin2020tensors] [Marr:A/I]. *Single study* (simulation plus two experiments).
8. Left mid-superior temporal subregions carry role-specific agent and patient codes
   that generalise to a withheld verb, with role-neutral noun decoding at chance
   [@frankland2015architecture] [Marr:A/I]. *Single study* (internal supplementary
   replication only; no independent replication); no cross-role test reported; a preprint
   reanalysis calls the evidence "equivocal" [@lalisse2021distributed].
9. Regular inflection is a default rule over a variable: regular ratings ignore similarity
   [@prasada1993generalisation], and German minority suffixes act as defaults
   [@marcus1995german] [Marr:A]. *Replicated with caveats* (core survives; associative half
   contested).
10. Lexicon and rule dissociate in aphasia and neurodegeneration [@ullman1997neural]
    [Marr:A/I]. *Contested*: partial replies only.
11. The developmental and genetic case for a grammar module fails
    [@varghakhadem1995praxic; @thomas2001past; @brock2007language] [Marr:A];
    *FOXP2* no longer discriminates: the recent-sweep premise is unsupported
    [@krause2007derived; @atkinson2018evidence] (Neanderthal reading questioned by
    [@coop2008timing]), a regulatory change remains a candidate for a later sweep
    [@maricic2013recent], and ancient selection is neither established nor excluded
    [Marr:I]. *Established* (failure); the G-SLI residue [@vanderlely2005domain] [Marr:A]
    is unreplicated.
12. Networks without operations over variables cannot extend identity outside the training
    space [@marcus1998rethinking; @marcus2001algebraic] [Marr:A]. *Established* as an
    in-principle argument with simulations.
13. Infants learn ABA/ABB rules over novel syllables [@marcus1999rule] [Marr:A].
    *Contested*: meta-analytic g = 0.25 [@rabagliati2019profile], failed four-laboratory
    registered replication [@geambasu2023robustness], no effect in ManyBabies 3, a
    30-laboratory registered replication (BF01 = 29.72 for the rule-learning term), whose
    authors concede that "some unidentified property of our stimuli or design" cannot be
    ruled out [@visser2026manybabies], and none in a six-month follow-up of one
    participating laboratory's infants [@wagner2026stability] [corrected by verifier].
14. Open-ended computation requires addressable read/write memory; weight-only
    architectures function as finite-state machines [@gallistel2009memory] [Marr:C/I;
    the link: the computation's need for addressable read/write memory is imposed on the
    hardware, so neuroscience must look for a read/write mechanism].
    *Contested* (conclusion). Conditioning recast as learning intervals and rates
    [@gallistel2000time] [Marr:C/A]; LTP does not explain associative learning
    [@gallistel2013neuroscience] [Marr:I].
15. Purkinje cells learn an adaptively timed response without patterned input
    [@johansson2014memory] [Marr:I]. *Single study* (same-group extensions only; no
    independent replication or dedicated critique located; network-timing contribution
    unresolved [@raymond2018computational; @tenbrinke2015evolving]).
16. Quinian bootstrapping builds new primitives [@carey2009origin; @carey2015theories]
    [Marr:A]; concept learning cannot raise expressive power [@fodor1975language;
    @fodor1981present; @fodor1998concepts; @fodor2008lot] [Marr:C]. *Contested*; stalled
    on a definition of expressive power and, on number, on what the initial state can
    express (Carey's conditional concession).
17. Description length in a recursive language predicts human errors, anticipation and
    decodable codes [@amalric2017language; @planton2021theory] [Marr:A]
    [@alroumi2021mental] [Marr:A/I]. *Replicated with caveats*: large vision networks
    rival it on some shape data [@pajot2026neural] [Marr:A]; on Reviewer #3's reading the
    brain-level shape-regularity result [@sablemeyer2026geometric] shows discrete features
    without evidence of their rule-governed combination [@anonymous2026reviewer], a format
    the authors concede was not probed [@sablemeyer2026author] [Marr:A/I].
18. The six-property LoT cluster [@quiltydunn2023best] [Marr:A]. *Contested* as abduction;
    no co-occurrence analysis located.
19. Abduction, belief revision and coherence are NP-hard or harder
    [@bylander1991computational; @eiter1995complexity; @eiter1992complexity;
    @thagard1998coherence] [Marr:C], for every architecture by the Invariance thesis
    [@frixione2001tractable; @vanrooij2003tractable] [Marr:C]. *Established* (conditional on
    P ≠ NP; Invariance unproven).
20. Landmark-geometry reorientation and structure-dependent arithmetic do not use the
    language network: three men with severe agrammatic aphasia solve bracket equations
    [@varley2005agrammatic] [Marr:A], and in another laboratory's imaging the
    mathematical content of advanced mathematical statements engages regions outside the
    language areas [@amalric2016origins; @amalric2019distinct] [Marr:I]; a small aphasia
    series reorients under verbal load [@bek2010language]; the verbal-shadowing effect
    fails under several conditions in more than one laboratory [@ratliff2008language;
    @hupbach2007spatial; @bek2013dual] [Marr:A] [@fedorenko2016language] [Marr:A/I].
    *Convergent but thin; not independently replicated*: one lesion study of three
    patients; imaging of arithmetic in general, of algebraic syntax in one study
    [@monti2012thought] and of advanced mathematics, not of bracketed arithmetic as such;
    one small aphasia series and mixed dual-task evidence for reorientation; not
    reasoning in general (relational
    Raven's items and card sorting [@baldo2010relational; @baldo2005problem]) nor
    exact-fact retrieval [@dehaene1999sources; @spelke2001language]. Formal deduction:
    no language-network engagement in imaging [@monti2009boundaries; @kean2026evidence],
    contested by other imaging [@goel2000dissociation; @prado2011brain], and imaging
    shows engagement, not necessity; left BA 44
    inhibition spares deduction in 15 adults, "preliminary" on its authors' word
    [@coetzee2022dissociating]; two men with severe
    agrammatic aphasia match controls on rule induction and exceed age norms on matrix
    reasoning, with no purely deductive task given [@kean2026evidence] [Marr:I].
    *Contested* on the imaging side; *single study* on the stimulation side (15 adults)
    and on the lesion side (two patients).
    Belief attribution (three single cases [@varley2000evidence; @varley2001severe;
    @apperly2006intact]; second-order in one) and
    algebra (one case [@klessinger2007algebra]) [Marr:A]: *single-case extensions*.

## Strongest evidence

- **Strong systematicity** (trained networks; SCAN): a primitive seen only in
  isolation must be used in new compositional contexts; networks fail
  [@hadley1994systematicity; @lake2018generalization] [Marr:A]; the meta-learned
  transformer fails slightly out of distribution [@goodale2026fodor] [Marr:A].
- **Training-space generalisation** (humans versus back-propagation networks): identity
  must extend to items with never-trained features; humans do, the networks failed
  [@marcus1998rethinking; @marcus2001algebraic] [Marr:A].
- **Default inflection** (adults; English and German): novel-verb ratings show similarity
  effects for irregulars only, and minority suffixes behave as defaults
  [@prasada1993generalisation; @marcus1995german] [Marr:A]; frontal versus temporal lesions
  dissociate regular and irregular forms with items matched [@ullman2005neural] [Marr:A/I].
- **Mental programs** (adults, preschoolers, Munduruku adults): octagon-sequence
  prediction; errors track the shortest expression [@amalric2017language] [Marr:A];
  primitives decodable in MEG [@alroumi2021mental] [Marr:A/I]; congenitally blind adults
  show the geometric regularity effect in touch [@adriano2025sensitivity] [Marr:A].
- **Object files and roles** (human vision): independent feature loss, feature swaps,
  picture-to-word preview benefit [@kahneman1992reviewing; @green2021object] [Marr:A];
  task-irrelevant event-role switches slow search [@hafri2018encoding] [Marr:A].
- **Complexity of central problems** (formal): abduction, belief revision, coherence
  (Table 3) [@bylander1991computational; @eiter1992complexity; @vanrooij2003tractable]
  [Marr:C].

## Challenges and responses

- **Systematicity not unique to LoT, nor true of language** [@cummins1996systematicity;
  @cummins2012precis; @johnson2004systematicity] [Marr:A] (Cummins checked via verbatim
  quotations and his précis): McLaughlin re-explicates it [@mclaughlin2009systematicity]
  [Marr:A]; the revival shifts weight to six properties. Contested.
- **The standard defeats classicism too** [@aizawa1997explaining] [Marr:A]: Hadley
  replies that the standard is one many accepted scientific explanations could not meet
  [@hadley1997explaining]; classical reply is Fodor and McLaughlin's nomological
  criterion [@fodor1990connectionism]; no classicist reply to Aizawa located. Contested.
- **Meta-learning meets the challenge** [@lake2023human] [Marr:A] [@russin2024frege]
  [Marr:C/A] [@griffiths2026whither; @pavlick2023symbols] [Marr:A]: induced systematicity
  is not architectural; mechanistic evidence of tokened, causally used constituents would
  count as implementation, with neurocompositional computing the test case
  [@smolensky2022neurocompositional] [Marr:A/I]. Open (Chapter 12).
- **Separate role registers**: a preprint reanalysis argues the bindings are
  distributed and non-orthogonal and the role-selectivity evidence "equivocal"
  [@lalisse2021distributed]. Unresolved.
- **Single mechanism for inflection** [@mcclelland2002rules; @joanisse1999impairments]
  [Marr:A]; regular deficit vanished with phonology controlled [@bird2003deficits]
  [Marr:A]: matched-item replies [@ullman2005neural] [Marr:A/I] [@tyler2002phonology]
  [Marr:A]; partial persistence [@meteyard2013lesions] [Marr:I]. Partial replies.
- **From inside the rule camp**: no striatal mapping [@longworth2005basal] [Marr:I];
  stochastic rules fit regulars [@albright2003rules] [Marr:A]; grammar plus memorised,
  similarity-organised stem lists, rejecting whole-form storage [@embick2005cognitive]
  [Marr:A] (checked against the 2000 draft; reply [@ullman2005moving] not read); the
  target's no-*kep* result challenges affixation of irregulars [@ullman2005neural]
  [Marr:A/I], which the draft reads as predicted. These hit the associative half and
  neural mapping.
- **Rule-learning replication failure** [@geambasu2023robustness; @visser2026manybabies;
  @wagner2026stability]: a four-lab close replication, the 30-lab ManyBabies 3 and a
  six-month follow-up all found no effect; the ManyBabies 3 authors concede an
  unidentified stimulus or design property cannot be excluded, and the follow-up's authors
  that the task may not be a sensitive or reliable assay; no Marcus response located;
  weakens only the developmental claim [corrected by verifier].
- **Read/write memory**: Dayan's review (only its opening paragraph verified; a doubt
  about clean processor–memory separation known only via [@rescorla2015computational])
  [@dayan2009neurocomputational] [Marr:A/I]; *sui generis* neural computation
  [@piccinini2013neural] [Marr:I]; engram connectivity stores memory [@ryan2015engram]
  [Marr:I]. Response: the argument concerns what is stored, a readable quantity
  [@queenan2017research; @gallistel2017coding]; on the chapter's own reading the amnesia
  result supports the negative premise (no Gallistel or direct synaptic-camp reply
  located); candidate neural-LoT primitives exist [@kazanina2023neural] [Marr:A/I].
  Unresolved.
- **Purkinje intrinsic timing** [@johansson2014memory]: network-timing target
  [@medina2000timing] [Marr:A/I]; granule-cell contribution unresolved, decerebrate
  preparations, awake-mouse data that "may seem at odds" but are "not mutually exclusive"
  [@raymond2018computational; @tenbrinke2015evolving] [Marr:I]; mGluR7 on Purkinje cells
  "highly controversial" [@mandwal2021biochemical]; in vitro timing not observed
  (recording duration suggested) [@gornov2026classical]. Lund side: an earlier
  mossy-fibre finding and a passage-of-time model [@jirenhed2011time;
  @ricci2023computational] [Marr:I]. Unresolved.
- **Bootstrapping's induction is underdetermined; bootstrapping is circular**
  [@rips2006giving; @rey2014innate] [Marr:C] (Fodor's 2010 review unverifiable, not
  relied on): replies [@margolis2008learn; @carey2014learning], Carey's three-part reply
  and conditional concession [@carey2015theories] and [@beck2017bootstrapping] [Marr:A].
  Stalled.
- **Geometric uniqueness**: weak baboon LoT contribution [@sablemeyer2026comparing]
  [Marr:A]; graded monkey continuity [@li2026continuity] [Marr:A]; crows
  [@schmidbauer2025crows] versus a preprint re-analysis [@sablemeyer2025response].
  Response: blind touch and failed baboon training (preprint) [@dighierobrecht2026testing]
  [Marr:A]. Categorical version retired.
- **"Language of thought" label for brain shape coding**: Reviewer #3 finds it
  unsupported, no evidence of rule-governed combination [@anonymous2026reviewer]; the
  assessment finds overlap with mathematics not directly shown [@groen2026elife]
  [Marr:A/I]. Response: authors concede the experiments do not probe the format and call
  the LoT account a hypothesis [@sablemeyer2026author]; no reply to the revised objection
  located. Composition rests on other studies.
- **LoT revival commentaries** (Table 2): rival formats or unfalsifiable
  [@attah2023evidence; @pereplyotchik2023evidence; @madva2023stop], recast as working
  hypothesis [@quiltydunn2023language]; perception iconic [@block2023perception],
  answered [@green2021object; @hafri2023compositionality]; diagnostic or constitutive
  [@mcgrath2023properties], open; no co-occurrence analysis of the six properties
  located (nearest, a philosophical icon cluster argument [@quiltydunn2026visual]).
  Infant logic: 2.5-year-olds fail a four-cup task [@mody2016emergence] [Marr:A];
  minimal possibility representations suffice [@leahy2020acquisition] [Marr:A].
- **Level autonomy** [@churchland1988perspectives] [Marr:A/I]: many levels of
  organisation and implementation; formal independence conceded, but neural data narrow
  the search for algorithms (an epistemic claim); digital-computer symbol models judged
  "unpromising" as a bridge to neuroscience. Response: strong equivalence keeps
  algorithmic claims testable [@pylyshyn1984computation]; neural plausibility bears on
  implementation [@fodor1988connectionism].
- **Global workspace** [@cogitate2025adversarial]: proponents dispute the design
  [@naccache2025gnw] [Marr:I]. Contested.
- **Language as glue**: verbal shadowing [@hermervazquez1999sources] failed with
  instructions or a larger room [@ratliff2008language; @hupbach2007spatial]. Against
  LoT-first, relational reasoning, card sorting and categorisation lesions
  [@baldo2010relational; @baldo2005problem; @lupyan2013linking]: fluid-intelligence loss
  tracks multiple-demand damage [@woolgar2018fluid]; the inner-speech account is the
  Baldo group's untested suggestion [@baldo2015impaired; @jackendoff1996language];
  temporal-lesion overlap unexplained.
- **The aphasia evidence for logic without language is two cases** [@kean2026evidence]
  [Marr:I]: two men given rule induction and matrix reasoning, no purely deductive task
  (the authors acknowledge "only two participants"); in a group of 107 left-hemisphere
  stroke patients, those with aphasia were impaired on relational matrix items
  [@baldo2010relational], so two selected cases and a group disagree on one task family.
  Response (Kean et al.): profound aphasia is rare, such cases are "precious and
  important, even if it comes from a handful of participants", and dissociations
  outweigh lesion associations. Deduction's necessity claim otherwise rests on imaging
  contested by other imaging [@goel2000dissociation; @prado2011brain], with Monti and
  Osherson's reply that language only encodes verbal premises [@monti2012logic], and on
  one stimulation study of 15 adults [@coetzee2022dissociating]. Unresolved.
- **Massive modularity and rival frameworks**: adaptive-toolbox, massively modular and
  resource-rational proposals only relocate intractability to evolution [@rich2020how];
  probabilistic rivals' central computations are intractable and not rescued by
  approximation [@kwisthout2011bayesian] [Marr:C] (limits on rivals only).

## Debates touched

- **One LoT or many**: Mentalese [@fodor1975language] versus domain LoTs
  [@dehaene2022symbols; @mandelbaum2022problems] and maps [@camp2007thinking]; "many" is
  ambiguous (Chapter 13).
- **Classical computation and central cognition**: [@fodor2000mind] versus
  [@pinker2005mind; @ludwig2008fodor; @samuels2010classical]; intractability binds every
  architecture, and massive modularity relocates it to evolution [@rich2020how] [Marr:C].
- **What stores a symbol**: molecular memory [@gallistel2017coding] versus connectivity
  or circuit codes [@ryan2015engram; @kazanina2023neural] (Chapter 08).
- **How much association**: none as explanatory framework [@gallistel2000time;
  @gallistel2013neuroscience], more rules [@albright2003rules] or grammar plus stem lists
  [@embick2005cognitive] versus an associative lexicon [@pinker1999words] or rules plus
  statistics [@marcus2001algebraic].
- **Analog or discrete**: magnitudes as symbols [@gallistel2000nonverbal] versus analog,
  iconic or rational-number content [@carey2009origin; @clarke2021number] and wholly iconic
  perception [@block2023border]; border disputed
  [@quiltydunn2020perceptual; @fodor2007revenge].
- **Language and thought**: LoT prior to language [@gallistel2011prelinguistic] versus
  instrument or glue [@berwick2016why; @watumull2024language; @spelke2003makes]; network
  non-overlap [Marr:I] does not license a format conclusion [Marr:A]. Spelke's strand
  converges with the others only by the chapter's inference [@spelke2007core;
  @spelke2022babies] [Marr:C/A].
- **Networks: rival or implementation**: [@fodor1990connectionism] versus
  [@smolensky1988proper]; turns on causal tokening.
- **Level discipline**: Merge's single step [@berwick2016why] versus
  [@martins2019language] [Marr:C/I]; modularity as level confusion
  [@pietraszewski2022why] [Marr:C/A].

## Verdicts on the criteria

- **Discreteness**: humans, discrete constituents in explicit thought [Marr:A] and object
  files in perception [Marr:A] (disputed by Block); core cognition possibly iconic
  [Marr:A]; tensor products contain no explicit token of their parts [Marr:A]; digital
  storage undemonstrated [Marr:C/I; inferred from the computational premise, not
  observed in hardware].
- **Operations over variables**: humans, default inflection and identity extension met
  [Marr:A]; infants contested [Marr:A]; networks without variables fail [Marr:A].
- **Role–filler binding**: humans keep variable–value independence [Marr:A/I] and extract
  event roles in vision [Marr:A]; cortical role codes reported, filler identity untested
  [Marr:A/I] (single study, internal replication only, no cross-role test); tensor
  products fail [Marr:A]; rodent cell types proposed as primitives [Marr:A/I].
- **Hierarchical recursion**: humans, recursive mental programs with additive
  composition [@sablemeyer2022language] [Marr:A]; agrammatic patients solve recursive
  bracket equations [Marr:A]; two macaques trained on repeat and mirror grammars at
  lengths 2 and 3 only transfer mirror-symmetric sequences above chance to untrained
  length 4 (length 5 and two-rule program in one monkey only); length-4 training (about
  10,000 trials each) came after the tests, and the reported 10,000 to 25,000 trials
  before about 60% correct on length 4 are of unspecified scope; ordinal memory
  persists, children chunk [@jiang2018production] [Marr:A]; monkeys generalise
  centre-embedded sequences only with extra exposure [@ferrigno2020recursive];
  brain-level shape coding shows features without evidence of combination, on a
  reviewer's reading [Marr:A/I]; baboons and macaques graded [Marr:A]; crows contested.
- **Systematic OOD generalisation**: humans met [Marr:A]; sequence-to-sequence networks
  fail strong systematicity [Marr:A]; the meta-learned transformer fails slightly out of
  distribution [Marr:A]; no trained network meets the nomological criterion.
- **Truth-preserving inference**: humans, no language-network engagement by logic
  inference or deductive difficulty (imaging contested) [@monti2009boundaries;
  @kean2026evidence] and deduction spared by left BA 44 inhibition in one study of 15
  adults [@coetzee2022dissociating] [Marr:I]; in severe aphasia
  only rule induction and matrix reasoning tested, in two patients [@kean2026evidence]
  [Marr:I]; logically sensitive implicit attitudes [@mandelbaum2016attitude] [Marr:A];
  infants contested [Marr:A]; baboons reported, weakly [@ferrigno2021reasoning], and
  they fail the converse test, the inclusive-"or" pattern [@gautam2021monkeys]
  [corrected by verifier] [Marr:A]; logical operators least secure in non-linguistic minds; consistency checking
  intractable [Marr:C].
- **Addressable memory**: required by the computational argument, which imposes it on the
  hardware [Marr:C/I]; scrub-jay
  bound records [@clayton1998episodic] [Marr:A]; Purkinje cells learn timing without
  patterned input [@johansson2014memory] [Marr:I] (one group; no independent
  replication located); no molecular code shown.

## Open questions

- Can a trained network generalise strongly across arbitrary training-distribution changes?
- Does intervening on a role or filler subspace abolish novel-combination generalisation?
- Does cross-role decoding show filler identity preserved across agent and patient?
- In unselected aphasics, does a regular deficit survive phonological matching and extend
  to *-s*?
- Does infant rule learning replicate with meaningful stimuli, preregistered and
  multi-laboratory?
- Can a learned interval be read from a cell-intrinsic store in a write–read experiment?
- Does Purkinje intrinsic timing replicate independently, in awake animals, with
  granule-cell timing controlled?
- Do the six LoT properties co-occur above a null of independence (no analysis located)?
- Is the human advantage in spontaneous transfer categorical or one of acquisition rate?
- How many incoherence constraints does naturalistic belief revision involve; is
  relevance-sensitive revision intractable or fixed-parameter tractable?
- Can bootstrapping provably increase expressive power under a shared definition?
- Which logical and numerical resources precede the count list, and do they express the
  integers?
- Does shape-regularity coding show primitives combined by rule, not features alone?
- Does the left-temporal relational-reasoning association survive non-verbal goal cueing?
- Do people with severe aphasia match controls on non-verbal, purely deductive tasks, and
  do more than two such patients match them on matrix reasoning? Do the stimulation and
  agrammatic-arithmetic results hold in independent, larger samples?
