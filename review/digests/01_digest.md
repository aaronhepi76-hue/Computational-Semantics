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
thought (discrete constituents, structure-sensitive processes, operations over variables,
role–filler binding, hierarchical composition), argued from different premises at different
levels [Marr:A]; it is not claimed for every system, since the LoT revival allows
non-recursive LoTs and Carey gives core cognition an iconic format. On Fodor and
McLaughlin's nomological-necessity criterion the systematicity challenge is unmet, because
learned systematicity depends on training regimes [Marr:A]. Gallistel and King's premise
that cognition needs unbounded access to stored quantities is largely untouched by critics,
but their conclusion of digital, addressable, molecular storage is undemonstrated
[Marr:C→I]. Complexity theory formalises the globality (not the isotropy) half of Fodor's
problem, and its limits bind every architecture [Marr:C]. The strands diverge on seven
questions (Table 4 of the chapter), and several of the tradition's weakest inferences cross
levels without a stated link [Marr:C/A/I].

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
8. Left mid-superior temporal subregions carry agent and patient codes
   [@frankland2015architecture] [Marr:A/I]. *Single study*; filler identity across roles
   untested.
9. Regular inflection is a default rule over a variable: regular ratings ignore similarity
   [@prasada1993generalisation], and German minority suffixes act as defaults
   [@marcus1995german] [Marr:A]. *Replicated with caveats* (core survives; associative half
   contested).
10. Lexicon and rule dissociate in aphasia and neurodegeneration [@ullman1997neural]
    [Marr:A/I]. *Contested*: partial replies only.
11. The developmental and genetic case for a grammar module fails
    [@varghakhadem1995praxic; @thomas2001past; @brock2007language] [Marr:A];
    *FOXP2* no longer discriminates [@krause2007derived; @atkinson2018evidence] [Marr:I].
    *Established* (failure); the G-SLI residue [@vanderlely2005domain] [Marr:A] is
    unreplicated.
12. Networks without operations over variables cannot extend identity outside the training
    space [@marcus1998rethinking; @marcus2001algebraic] [Marr:A]. *Established* as an
    in-principle argument with simulations.
13. Infants learn ABA/ABB rules over novel syllables [@marcus1999rule] [Marr:A].
    *Contested*: meta-analytic g = 0.25 [@rabagliati2019profile], failed four-laboratory
    registered replication [@geambasu2023robustness].
14. Open-ended computation requires addressable read/write memory; weight-only
    architectures function as finite-state machines [@gallistel2009memory] [Marr:C→I].
    *Contested* (conclusion).
15. Quinian bootstrapping builds new primitives [@carey2009origin] [Marr:A]; concept
    learning cannot raise expressive power [@fodor1975language; @fodor1998concepts;
    @fodor2008lot] [Marr:C]. *Contested*;
    stalled on a definition of expressive power.
16. Description length in a recursive language predicts human errors, anticipation and
    decodable codes [@amalric2017language; @planton2021theory] [Marr:A]
    [@alroumi2021mental] [Marr:A/I]. *Replicated with caveats*: large vision networks
    rival it on some shape data [@pajot2026neural] [Marr:A].
17. The six-property LoT cluster [@quiltydunn2023best] [Marr:A]. *Contested* as abduction;
    co-occurrence untested.
18. Abduction, belief revision and coherence are NP-hard or harder
    [@bylander1991computational; @eiter1995complexity; @eiter1992complexity;
    @thagard1998coherence] [Marr:C], for every architecture by the Invariance thesis
    [@frixione2001tractable; @vanrooij2003tractable] [Marr:C]. *Established* (conditional on
    P ≠ NP; Invariance unproven).
19. Arithmetic, deduction and belief attribution do not use the language network
    [@varley2005agrammatic] [Marr:A] [@fedorenko2016language] [Marr:A/I].
    *Replicated with caveats*: small adult series; relational-reasoning counter-evidence.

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
  @johnson2004systematicity] [Marr:A]: McLaughlin re-explicates it
  [@mclaughlin2009systematicity] [Marr:A]; the revival shifts weight to six properties.
  Contested.
- **Meta-learning meets the challenge** [@lake2023human] [Marr:A] [@russin2024frege]
  [Marr:C/A] [@griffiths2026whither; @pavlick2023symbols] [Marr:A]: induced systematicity
  is not architectural; mechanistic evidence of tokened, causally used constituents would
  count as implementation, with neurocompositional computing the test case
  [@smolensky2022neurocompositional] [Marr:A/I]. Open (Chapter 12).
- **Separate role registers**: a preprint reanalysis found role encodings
  "non-orthogonal" [@lalisse2021distributed]. Unresolved.
- **Single mechanism for inflection** [@mcclelland2002rules; @joanisse1999impairments]
  [Marr:A]; regular deficit vanished with phonology controlled [@bird2003deficits]
  [Marr:A]: matched-item replies [@ullman2005neural] [Marr:A/I] [@tyler2002phonology]
  [Marr:A]; partial persistence [@meteyard2013lesions] [Marr:I]. Partial replies.
- **From inside the rule camp**: no striatal mapping [@longworth2005basal] [Marr:I];
  stochastic rules fit regulars [@albright2003rules] [Marr:A]; grammar plus stem lists
  [@embick2005cognitive] [Marr:A]. These hit the associative half and neural mapping.
- **Rule-learning replication failure** [@geambasu2023robustness]: no Marcus response
  located; weakens only the developmental claim.
- **Read/write memory**: *sui generis* neural computation [@piccinini2013neural]
  [Marr:I]; engram connectivity stores memory [@ryan2015engram] [Marr:I]. Response: the
  amnesia result supports the negative premise; candidate neural-LoT primitives exist
  [@kazanina2023neural] [Marr:A/I]. Unresolved.
- **Bootstrapping's induction is underdetermined** [@rips2006giving] [Marr:C]: replies
  [@margolis2008learn; @carey2014learning] and [@beck2017bootstrapping] [Marr:A]. Stalled.
- **Geometric uniqueness**: weak baboon LoT contribution [@sablemeyer2026comparing]
  [Marr:A]; graded monkey continuity [@li2026continuity] [Marr:A]; crows
  [@schmidbauer2025crows] versus a preprint re-analysis [@sablemeyer2025response].
  Response: blind touch and failed baboon training (preprint) [@dighierobrecht2026testing]
  [Marr:A]. Categorical version retired.
- **LoT revival commentaries** (Table 2): rival formats or unfalsifiable
  [@attah2023evidence; @pereplyotchik2023evidence; @madva2023stop], recast as working
  hypothesis [@quiltydunn2023language]; perception iconic [@block2023perception], answered
  [@green2021object; @hafri2023compositionality]; diagnostic or constitutive [@mcgrath2023properties], open.
  Infant logic: 2.5-year-olds fail a four-cup task [@mody2016emergence] [Marr:A];
  minimal possibility representations suffice [@leahy2020acquisition] [Marr:A].
- **Level autonomy** [@churchland1988perspectives] [Marr:A/I]: strong equivalence keeps
  algorithmic claims testable [@pylyshyn1984computation].
- **Global workspace** [@cogitate2025adversarial]: proponents dispute the design
  [@naccache2025gnw] [Marr:I]. Contested.
- **Language as glue**: verbal shadowing [@hermervazquez1999sources] failed with
  instructions or a larger room [@ratliff2008language; @hupbach2007spatial]. Against
  LoT-first, relational reasoning and categorisation lesions [@baldo2010relational;
  @lupyan2013linking]: inner-speech reply [@jackendoff1996language]; temporal-lesion overlap
  unexplained.

## Debates touched

- **One LoT or many**: Mentalese [@fodor1975language] versus domain LoTs
  [@dehaene2022symbols; @mandelbaum2022problems] and maps [@camp2007thinking]; "many" is
  ambiguous (Chapter 13).
- **Classical computation and central cognition**: [@fodor2000mind] versus
  [@pinker2005mind; @ludwig2008fodor; @samuels2010classical]; intractability binds every
  architecture, and massive modularity relocates it to evolution [@rich2020how] [Marr:C].
- **What stores a symbol**: molecular memory [@gallistel2017coding] versus connectivity
  or circuit codes [@ryan2015engram; @kazanina2023neural] (Chapter 08).
- **How much association**: none [@gallistel2013neuroscience] versus an associative
  lexicon [@pinker1999words] or rules plus statistics [@marcus2001algebraic].
- **Analog or discrete**: magnitudes as symbols [@gallistel2000nonverbal] versus analog,
  iconic or rational-number content [@carey2009origin; @clarke2021number] and wholly iconic
  perception [@block2023border]; border disputed
  [@quiltydunn2020perceptual; @fodor2007revenge].
- **Language and thought**: LoT prior to language [@gallistel2011prelinguistic] versus
  instrument or glue [@berwick2016why; @watumull2024language; @spelke2003makes]; network
  non-overlap [Marr:I] does not license a format conclusion [Marr:A].
- **Networks: rival or implementation**: [@fodor1990connectionism] versus
  [@smolensky1988proper]; turns on causal tokening.
- **Level discipline**: Merge's single step [@berwick2016why] versus
  [@martins2019language] [Marr:C/I]; modularity as level confusion
  [@pietraszewski2022why] [Marr:C/A].

## Verdicts on the criteria

- **Discreteness**: humans, discrete constituents in explicit thought [Marr:A] and object
  files in perception [Marr:A] (disputed by Block); core cognition possibly iconic
  [Marr:A]; tensor products contain no explicit token of their parts [Marr:A]; digital
  storage undemonstrated [Marr:C→I].
- **Operations over variables**: humans, default inflection and identity extension met
  [Marr:A]; infants contested [Marr:A]; networks without variables fail [Marr:A].
- **Role–filler binding**: humans keep variable–value independence [Marr:A/I] and extract
  event roles in vision [Marr:A]; cortical role codes reported, filler identity untested
  [Marr:A/I]; tensor products fail [Marr:A]; rodent cell types proposed as primitives
  [Marr:A/I].
- **Hierarchical recursion**: humans, recursive mental programs with additive composition
  [@sablemeyer2022language] [Marr:A]; agrammatic patients solve recursive bracket
  equations [Marr:A]; macaques learn mirror-symmetric sequences only after 10,000 to 25,000 trials
  [@jiang2018production] [Marr:A] and centre-embedding only with extra exposure
  [@ferrigno2020recursive];
  baboons and macaques graded [Marr:A]; crows contested.
- **Systematic OOD generalisation**: humans met [Marr:A]; sequence-to-sequence networks
  fail strong systematicity [Marr:A]; the meta-learned transformer fails slightly out of
  distribution [Marr:A]; no trained network meets the nomological criterion.
- **Truth-preserving inference**: humans, logical inference without the language network
  [@monti2009boundaries; @kean2026evidence] [Marr:I] and logically sensitive implicit
  attitudes [@mandelbaum2016attitude] [Marr:A]; infants contested [Marr:A]; baboons
  reported, weakly [@ferrigno2021reasoning] [Marr:A]; logical operators least secure in
  non-linguistic minds; consistency checking intractable [Marr:C].
- **Addressable memory**: required by the computational argument [Marr:C→I]; scrub-jay
  bound records [@clayton1998episodic] [Marr:A]; Purkinje cells learn timing without
  patterned input [@johansson2014memory] [Marr:I]; no molecular code shown.

## Open questions

- Can a trained network generalise strongly across arbitrary training-distribution changes?
- Does intervening on a role or filler subspace abolish novel-combination generalisation?
- Does cross-role decoding show filler identity preserved across agent and patient?
- In unselected aphasics, does a regular deficit survive phonological matching and extend
  to *-s*?
- Does infant rule learning replicate with meaningful stimuli, preregistered and
  multi-laboratory?
- Can a learned interval be read from a cell-intrinsic store in a write–read experiment?
- Do the six LoT properties co-occur above a null of independence?
- Is the human advantage in spontaneous transfer categorical or one of acquisition rate?
- How many incoherence constraints does naturalistic belief revision involve; is
  relevance-sensitive revision intractable or fixed-parameter tractable?
- Can bootstrapping provably increase expressive power under a shared definition?
- Does the left-temporal relational-reasoning association survive non-verbal goal cueing?
