---
title: "Digest of Chapter 06"
status: reviewed
date: 2026-12-07
sources: ["06"]
method: LLM-assisted digest of a reviewed chapter, see workflows/chapters.js
---

# Digest of Chapter 06: Sequence, recursion and syntax across species

## Thesis

Most disputed claims of animal syntax mistake a weaker structural property for a stronger
one: counting for hierarchy, nested outputs for a recursive procedure, ordered
concatenation for syntax, conjunction for composition [Marr:C]. Discrimination-based
artificial grammar learning (AGL) has shown no supra-regular competence in any non-human
species, yet trained macaques, baboons and crows produce or anticipate mirror and
centre-embedded sequences; humans differ in speed, spontaneity, chunking and compression,
and whether the animal successes are recursive is untested at depths well beyond training
[Marr:A]. Animals combine meaningful calls and bind individuals to relational roles, but
only within structures of fixed arity and depth: no composed unit is shown re-entering a
further combination of the same kind [Marr:A]. The geometric regularity effect is a graded
human advantage, not a categorical signature [Marr:A]. The uniqueness of Merge over
meaning-bearing units is unrefuted, but three auxiliary claims have weakened (a sharp
regular/supra-regular boundary, a uniquely human tract, including the chimpanzee clause of
Berwick and Chomsky's proposed implementation, and a categorical geometric signature), and
the core claim survives partly because it is defined where sequence data cannot reach
[Marr:C].

## Key claims

1. **Ladder of properties.** A^n^B^n^ versus (AB)^n^ can be discriminated with a single
   counter [@jager2012formal]; centre-embedding requires outside-in A–B pairing
   [@corballis2007recursion]; AGL has conflated hierarchy, dependency, complexity and
   recursion [@fitch2012artificial] [Marr:C]. *Established* (formal results).
2. **Recursion as a property of the function.** Embedding is a sufficient but not necessary
   diagnostic of a recursive function [@watumull2014recursion; @hauser2002faculty] [Marr:C],
   and AGL blurs grammar, processing and neural senses of recursion [@lobina2011recursion;
   @fitch2010three] [Marr:C/A/I]. *Contested* in its consequences (claim 16).
3. **Primate AGL.** Tamarins learned (AB)^n^ but not A^n^B^n^, humans both
   [@fitch2004computational] [Marr:A]; the human baseline was met by voice categories,
   counting and repetition detection [@hochmann2008humans; @perruchet2005mastery;
   @devries2008syntactic] [Marr:A]. *Single study*, unreplicated; best read as a
   difference in surface cues.
4. **Songbird AGL.** Starling A^n^B^n^ classification [@gentner2006recursive] is explained by
   counting [@corballis2007recursion; @berwick2011songs]; zebra finches used simpler rules
   [@vanheijningen2009simple]; the Bengalese finch result [@abe2011songbirds] fits acoustic
   similarity [@beckers2012birdsong; @beckers2017animals] [Marr:A]. *Contested*; no strong
   evidence beyond finite-state [@tencate2012revisiting] [Marr:A].
5. **Surviving abstractions.** Budgerigars categorise XYX versus XXY over novel elements
   [@spierings2016budgerigars]; marmosets, chimpanzees and humans generalise non-adjacent
   dependencies [@watson2020nonadjacent] [Marr:A]. *Single studies*; neither reaches the
   supra-regular rung.
6. **Birdsong.** Song is phonological syntax, "at most only as powerful as k-reversible
   regular languages" [@berwick2011songs; @berwick2012bird] [Marr:C], a model of
   externalisation, not of Merge [Marr:C/I]. *Established* as a classification; very
   long-range song structure is unanalysed.
7. **Trained supra-regular production.** Macaques [@jiang2018production], baboons
   [@malassis2020baboons], rhesus [@ferrigno2020recursive] and crows [@liao2022recursive]
   produce or anticipate mirror or centre-embedded sequences after training; pooled data
   show graded hierarchical reasoning [@dedhe2026flexibility] [Marr:A]. *Replicated with
   caveats*: small samples; the macaques were trained on lengths 2 and 3 only, and their
   transfer beyond trained depth, before any length-4 training, is one length in both and
   two in one (length 5 and the two-rule embedding were tested in one monkey only); the
   authors note that both grammars tested "may be accommodated by a simple 'stack'"
   [@jiang2018production].
8. **Human strategy.** Only humans spontaneously extract spatial relations and chunk;
   monkeys fit an item-by-position code [@zhang2022working]; human sequence memory tracks
   minimal description length (MDL) [@planton2021theory; @alroumi2021mental] [Marr:A]; only
   humans code tone number and repetition jointly [@wang2015representation] [Marr:I].
   *Single studies*, convergent.
9. **Natural vocal "recursion".** Orangutan calls nest isochronous sequences
   [@lameira2024recursive; @degregorio2025thirdorder] [Marr:A]; a preprint reports
   supra-regular primate call grammars [@nitschke2026supraregular] [Marr:C]. The chapter
   infers self-similar timing, not Merge [Marr:C]. *Single studies*, unanswered.
10. **Geometric regularity.** Robust in every human group, by touch in congenitally blind
    adults, with additive MDL laws [@sablemeyer2021sensitivity; @adriano2025sensitivity;
    @sablemeyer2022language] [Marr:A]; weak in baboons at slow pace
    [@sablemeyer2026comparing], graded and partly explained by rotation invariance in
    macaques and baboons [@li2026continuity], disputed in crows [@schmidbauer2025crows;
    @sablemeyer2025response] [Marr:A]. Human effect *established*; cross-species
    *contested*.
11. **Reference in single calls.** Listeners represent referents above acoustics
    [@seyfarth1980monkey; @cheney1988assessment; @zuberbuhler1999conceptual;
    @evans1993meaning; @suzuki2018alarm] [Marr:A]; production is constrained and partly
    affective [@price2015vervets; @fischer2017meaning]. *Replicated*; interpretation
    *contested* [Marr:C].
12. **Call combinations.** Monkey call syntax is "simple and finite-state", mostly
    conjunction [@schlenker2016formala] [Marr:C]; Japanese tits respond to ABC-D, not D-ABC,
    and, on the authors' reading, process it as one unit [@suzuki2016experimental;
    @suzuki2022experimental] [Marr:A]; three bonobo combinations [@berthet2025extensive]
    are non-significant on re-analysis [@wartel2026structure] [Marr:A]. *Contested*; none re-enters a larger combination.
13. **Ape production.** Nim's utterances were mostly prompted [@terrace1979ape;
    @seidenberg1979signing] [Marr:A] and fell below a rule's predicted diversity
    [@yang2013ontogeny] [Marr:C/A]. *Established* failure.
14. **Trained comprehension.** Kanzi understood novel and reversed-order requests
    [@savagerumbaugh1993language]; dolphins distinguished reversible relational instructions
    [@herman1984comprehension], with sentences of up to five words
    [@herman2010laboratory]; the sea lion Rocky [@herman1989procrustean; @cook2021mind]
    showed hierarchical conditional relations within fixed-length instructions
    [@gisiner1992sequence] [Marr:A]; in the sea lions' language sign order assigned the
    transported object and the goal (no accuracy reported for reversed pairs)
    [@schusterman1988artificial], and Rocky was above chance but below 50% on four- to
    five-sign relational instructions [@schusterman2002cognitive] [Marr:C]. *Single
    subjects or laboratories*; Kanzi failed coordinated noun phrases
    [@truswell2017dendrophobia] [Marr:A] (*contested* on trial exclusion); the sea lion's
    investigators later offered an associative reading of the mechanism
    [@schusterman1997pinnipeds] (1997 text unread; reported by two edited-volume
    chapters [@cook2021mind; @schusterman2002cognitive]) while still calling her
    position-based sign classes "evidence of syntactic comprehension"
    [@schusterman2002cognitive], and Herman's 1989 reply, which defends the dolphin,
    called her representational evidence "lacking or weak" [@herman1989procrustean]
    [Marr:A] (sea-lion case *contested*).
15. **Wild role binding.** Baboons, chimpanzees and ravens bind individuals to rank roles;
    baboons classify by rank and kin at once [@cheney1995responses;
    @bergman2003hierarchical; @slocombe2010chimpanzees; @massen2014ravens] [Marr:A].
    *Replicated with caveats*; format and cross-domain reuse unsettled.
16. **Merge.** No positive evidence in any non-human species for composing meaningful units
    into recursively reusable hierarchical objects [Marr:C]; nested-sequence results do not
    bear directly on a generative function [@watumull2014recursion] [Marr:C]. Berwick and
    Chomsky tentatively link their proposed rewiring to the completion of a dorsal–ventral
    fibre-tract "ring" from a middle-temporal lexicon to BA 44, which they say is
    incomplete in macaques and chimpanzees (pp. 157–164, "necessarily speculative")
    [@berwick2016why] [Marr:C/I]; a weaker, direct chimpanzee arcuate connection to the
    middle temporal gyrus [@becker2025long] weakens an argument for saltation and
    challenges that chimpanzee clause [@becker2026arcuate] [Marr:I], though whether it
    completes the ring is open. Core *unrefuted*; auxiliaries weakened.

## Strongest evidence

- **Mirror sequences** (two macaques): trained on repeat and mirror sequences of lengths 2
  and 3 only, both produced mirror sequences above chance on untrained length 4 and new
  layouts (length 5 and the two-rule embedding in one monkey only), with every test trial
  rewarded. Length 4 was trained only after these tests (about 10,000 trials each), so
  the about 60% correct on length 4 that the paper reports after "10,000 to 25,000"
  training trials came after that later training; the paper does not say which trials the
  range counts. Most children aged 5–6 learned after five demonstrations, by chunking
  [@jiang2018production] [Marr:A].
- **Bracket transfer** (adults, children, rhesus, crows): US and Tsimane' adults and children
  aged 3–5 induced centre-embedding spontaneously; three rhesus did so only after extra
  exposure [@ferrigno2020recursive]; two carrion crows transferred to never-seen pairings,
  and to novel three-pair combinations after training on three-pair lists; depth beyond
  training untested [@liao2022recursive] [Marr:A].
- **One versus two speakers** (wild Japanese tits): an alert–recruitment sequence elicited
  mobbing from one loudspeaker but not from two with the same timing
  [@suzuki2022experimental] [Marr:A], the "important exception" [@schlenker2023abcd].
- **Reversible instructions** (two dolphins): "take the ball to the hoop" versus "take the
  hoop to the ball", novel sentences [@herman1984comprehension], up to five words long
  [@herman2010laboratory]; Akeakamai extracted non-adjacent grammatical subsets from
  anomalous strings [@herman1993responses] [Marr:A].
- **Two-level playbacks** (wild baboons): stronger responses to rank reversals between
  families than within them [@bergman2003hierarchical; @cheney1995responses] [Marr:A].
- **Geometric regularity** (humans): intruders among regular quadrilaterals easier to detect
  in every group, including Himba adults and French kindergartners
  [@sablemeyer2021sensitivity], and by touch in the blind [@adriano2025sensitivity]
  [Marr:A].

## Challenges and responses

- **AGL as dead end** [@perruchet2005mastery]: the camp tightened criteria to pairing
  [@corballis2007recursion; @ojima2014nonhierarchical] and denied that AGL reaches
  computational-level recursion [@lobina2011recursion; @watumull2014recursion]; ten Cate
  warns the evidence is equally insufficient to fix animal limits [@tencate2017assessing]
  [Marr:A]. A different tamarin paper was retracted [@hauser2002rule]; no source clears
  or implicates the 2004 data.
- **Non-adjacent dependencies**: also consistent with phonological dependencies
  [@rawski2021comment]; reply that the aim was the more basic capacity and that the
  objection assumes language processing is necessarily hierarchical [@watson2021reply]
  [Marr:C/A]. Open.
- **Associative centre-embedding** (target) [@rey2012centreembedded; @rey2023associative;
  @poletiek2016baboons]: does not explain transfer to novel stimuli
  [@ferrigno2020recursive]; human recursive generation crosses novel depths
  [@dedhe2023cognitive] [Marr:A]. May fit baboon pair training; refuted for transfer.
- **Within-depth success is not recursion** (preprint) [@lakretz2021recursive] [Marr:A]:
  the continuity side cites crows at a raised but trained depth of three pairs
  [@liao2022recursive], pooled data [@dedhe2026flexibility] and the macaques' transfer one
  length beyond training (two in one monkey) [@jiang2018production]; Jiang and
  colleagues themselves note that a simple stack may accommodate both grammars they
  tested and that more complex supra-regular grammars are
  untested [@jiang2018production]. Unresolved; the decisive depth test is unrun.
- **Crow geometry** [@schmidbauer2025crows]: a re-analysis preprint by the original
  contrast's authors finds the perceptual model always, the symbolic model never, a
  significant predictor; geometry beyond perception explains r^2^ = .01 and .03, on 20
  data points per bird [@sablemeyer2025response] [Marr:A]. No reply; not settled.
- **Model-fit diagnostic**: large vision networks out-predict the symbolic model in two
  human tasks [@pajot2026neural]; primate symbolic weights partly reflect rotation
  invariance [@li2026continuity] [Marr:A]. Response: model-independent diagnostics
  [@adriano2025sensitivity; @sablemeyer2022language; @dighierobrecht2026testing], the last a
  single preprint.
- **Functional reference** [@wheeler2012functionally; @fischer2017meaning;
  @rendall2009animal]: a revised framework [@townsend2013functionally;
  @scarantino2015contextually], answered by [@wheeler2015blurred]; information as
  uncertainty reduction defended [@seyfarth2010central] [Marr:C]. Listener-level reference
  survives.
- **Core-Merge in tits**: biolinguists require hierarchy [@bolhuis2018meaningful]; replies
  [@suzuki2018call; @townsend2018compositionality] and rejoinder [@bolhuis2018slings];
  concatenation suffices [@beckers2024evidence], countered [@suzuki2024commentary] and
  rejected [@huybregts2024response], with no reply to that rejection found [corrected by
  verifier] [Marr:C]. Minimal Compositionality versus Bird
  Implicatures [@schlenker2024minimal]; no systematicity [@klinedinst2025compositionality]
  [Marr:C]. Contested.
- **Bonobo pipeline**: 34.5–84.3% false positives on randomised data; p = 0.26 with a
  dependence-respecting test [@wartel2026structure] [Marr:A]. No reply.
- **Ape manding** [@seidenberg1987communication]: comprehension transfer refutes it
  [@savagerumbaugh1987communication; @savagerumbaugh1993language] [Marr:A].
- **Kanzi's coordination failure**: on the original figures (7 of 21 versus 12 of 21) the
  difference is not significant [@truswell2017dendrophobia] [Marr:A]. Open.
- **Marine-mammal syntax**: learned skills and two rules, the "most parsimonious
  explanation" [@schusterman1988artificial; @schusterman1989please], versus Herman's
  replies [@herman1988language; @herman1989procrustean]: associative chains are limited
  with remote serial associations and may not exceed the sequences taught, and symmetry is
  "an inadequate if not an inappropriate test of reference"; but the 1989 reply defends the
  dolphin and grants that representational evidence is "lacking or weak for the sea lion
  Rocky" (before the 1992 report) [Marr:A]. The investigators later (1997) proposed
  complex associative learning [@schusterman1997pinnipeds] (text unread; reported by two
  edited-volume chapters [@cook2021mind; @schusterman2002cognitive]), crediting "part of
  the performance" to simple *if ... then* and exclusion rules while still calling Rocky's
  position-based sign classes "evidence of syntactic comprehension"; her
  relational-instruction accuracy was above chance but below 50%
  [@schusterman2002cognitive] [Marr:A]. Reviews still read the results as "akin to
  receptive syntax" [@bauer2020relevance] or conclude
  "syntax-relevant abilities are spread very widely" [@cook2021mind] [Marr:A]. No Herman
  reply to the 1997 chapter found; no test of the associative account against novel
  combinations. Kako's critique [@kako1999elements] drew replies, Herman's among them, and
  a response [@pepperberg1999rethinking; @herman1999dolphin; @shanker1999kanzi;
  @kako1999response]. Equivalence classes [@schusterman1998functional]
  cannot encode theme versus goal (the notes' inference) [Marr:C], nor, by an unpublished
  inference, the baboon two-level asymmetry. The dolphins' role assignment by word order
  exceeds them [Marr:A]; so does the sea lion's order-dependent assignment
  [@schusterman1988artificial], however explained, but Herman ("lacking or weak") and the
  sea-lion researchers (conditional discrimination) both doubt that it uses represented
  roles [@herman1989procrustean; @schusterman1989please], so represented roles are
  *contested* for the sea lion [Marr:A].
- **Domain restriction** [@penn2008darwinsa] [Marr:C]: survives for spontaneous use, not
  availability of binding. **Format** [@camp2009language; @camp2007thinking] [Marr:A]:
  stands.
- **Arcuate fasciculus** [@rilling2008evolution; @becker2025long] [Marr:I]: bears directly
  on the book's claim that the ring is incomplete in chimpanzees; Becker names Berwick and
  Chomsky and argues against saltatory emergence and for a more continuous Merge
  [@becker2026arcuate] [Marr:C/I] (no new data; states the claim in arcuate–middle-temporal
  terms where the book draws an arcuate–superior-temporal-sulcus gap). No reply by Berwick
  or Chomsky found; their "no half-Merge" rejoinder [@berwick2019all; @martins2019language]
  addresses graded substrate to graded operation, not the anatomy [Marr:C/I]. The book's
  own mechanism (a small genomic change to one fibre) fits strengthening, by the chapter's
  inference.

## Debates touched

- **Merge and the narrow faculty**: recursion plus interfaces [@hauser2002faculty;
  @fitch2005evolution] versus much more special to humans [@pinker2005faculty] [Marr:C];
  Merge plus interfaces from a slight rewiring, dated 200,000–60,000 years ago and
  "likely before 80,000" [@berwick2016why] [Marr:C/I], unmodified since emergence
  [@bolhuis2014language] [Marr:C]. Sequence data cannot reach the core.
- **Single operation versus dendrophilia**: tree-inferring propensity with a neural stack
  [@fitch2014computational] [Marr:C/A/I], modified as an acquisition limit
  [@truswell2017dendrophobia] [Marr:A]; training results favour graded framing.
- **Several languages of thought** [@dehaene2022symbols] [Marr:C/A/I]: Dehaene and
  colleagues and Berwick and Chomsky [@berwick2016why] both predict non-human failure at
  spontaneous symbolic compression, but differ on whether geometry needs language-specific
  Merge.
- **What compositionality and syntax require**: functional definitions
  [@engesser2019combinatoriality; @suzuki2019animal; @suzuki2020syntax;
  @zuberbuhler2020syntax] [Marr:C/A] versus hierarchy-dependent meaning
  [@bolhuis2018meaningful] [Marr:C]; bounded hierarchy as precursor
  [@palazzolo2025bounded] [Marr:C].
- **Format of thought** (Chapter 13): role-sensitive hierarchy, not sentence-like rather than
  tree or table [@camp2009language] [Marr:A].
- **Locus of singularity**: humans uniquely externalise abstract representations in a
  communicable system [@gallistel2011prelinguistic] [Marr:C]; language mechanisms
  evolved from social knowledge [@seyfarth2005primate] [Marr:C/A].

## Verdicts on the criteria

- **Discreteness**: in humans, a disposition for discrete, compositional encoding in
  elementary perception, carried by model-independent diagnostics [Marr:C/A]; baboons
  weak, macaques and baboons graded and partly rotation-invariant, crows contested
  [Marr:A]; primate listeners' representations claimed "discretely coded"
  [@cheney2005constraints] [Marr:C], format contested [Marr:A].
- **Operations over variables**: met at or below the regular level in budgerigars,
  marmosets and chimpanzees [Marr:A]; zebra finches used familiar positions [Marr:A];
  macaque negation over novel images "may demonstrate" composition
  [@antoun2026processing], while baboons failed beyond memorised combinations
  [@reboul2025testing] [Marr:A].
- **Role–filler binding**: met over fixed-arity templates in dolphins and Kanzi, possibly
  Chaser [@pilley2013border], and in wild baboons, chimpanzees and ravens [Marr:A]; in
  Rocky only as order-dependent behaviour (above chance but below 50% on four- to
  five-sign relational instructions, no accuracy reported for reversed pairs), whose
  representational reading is *contested* [@schusterman1988artificial;
  @schusterman2002cognitive; @herman1989procrustean] [Marr:A]; humans and great apes
  track agent–patient relations [@wilson2022evolutionary] [Marr:A]; dimension–value
  binding in Alex [@pepperberg1992proficient] [Marr:A]; never within embeddable structure
  in any animal [Marr:A].
- **Hierarchical recursion**: in trained macaques, baboons and crows, nested outputs with
  recursion unresolved [Marr:A]; birdsong regular [Marr:C]; call combinations single and
  binary [Marr:A]; baboon two-level classification and Rocky's sign grouping stay within
  fixed structures, and Kanzi failed coordinated constituents [Marr:A]; no Merge over
  meaning-bearing units in any non-human [Marr:C]; humans induce centre-embedding
  spontaneously [Marr:A].
- **Systematic OOD generalisation**: macaques one length beyond training (two in one
  monkey); crows and pooled data not beyond trained depth [Marr:A]; dolphins and Kanzi on
  novel instructions [Marr:A]; Sofia 3 of 10 on untrained combinations
  [@ramos2012twoitem] [Marr:A]; Nim not productive [Marr:C/A]; human adults generalise
  across novel depths [@dedhe2023cognitive] [Marr:A].
- **Truth-preserving inference**: not assessed; the chapter reports only word learning by
  exclusion in dogs, which supports reference, not syntax [@kaminski2004word;
  @griebel2012vocabulary] [Marr:A].
- **Addressable memory**: a recursive tree code is unidentified, "possibly unique to humans"
  [@dehaene2015neural] [Marr:A/I]; dendrophilia requires a neural push-down stack
  [@fitch2014computational] [Marr:C/A/I]; monkeys use an item-by-position code
  [@zhang2022working] [Marr:A]; no neural recording of recursion-like sequence generation
  in an animal exists.

## Open questions

- Depth 4+ centre-embedding with novel tokens, beyond bounded-memory fits?
- Last-in, first-out prefrontal codes in mirror-producing macaques?
- ABC-D plus a third call: hierarchical or flat; Minimal Compositionality or Bird
  Implicatures?
- Does bonobo compositionality survive pre-registered, dependence-respecting analysis and
  playbacks?
- Embedded relational arguments with novel fillers in dolphins, sea lions, bonobos or dogs?
- Macaque negation over composed expressions ("not (red and square)")?
- Crows on the full eleven-shape set with the 33% deviant; any non-human by touch?
- Baboons faster on non-social two-level orderings mirroring rank and kin?
- Does canary song require a supra-regular grammar against bounded-memory fits?
- Can a call's referent change role with its combination partner?
- Does an associative account fitted to a trained sea lion's or dolphin's history predict
  its responses to novel sign combinations, and to non-adjacent units in anomalous
  strings, as well as a two-rule grammar?
- Does the weak chimpanzee arcuate–middle-temporal connection complete the ring Berwick
  and Chomsky's implementation requires?
