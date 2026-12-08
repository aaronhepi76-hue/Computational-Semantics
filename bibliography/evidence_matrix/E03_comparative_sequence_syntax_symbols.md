---
title: "Evidence matrix, E03: Sequence, recursion, syntax and symbol use across species"
status: reviewed
date: 2026-12-07
sources: ["07", "17"]
method: "LLM-assisted, see workflows/evidence.js; LLM-assisted adversarial audit"
---

## E03. Sequence, recursion, syntax and symbol use across species

This domain asks which properties of symbolic representation non-human animals show when
they process sequences and artificial grammars, combine calls, comprehend trained signs
and represent their social world, and where the human difference lies. The firm positive
findings are discrete reference in listeners to untrained alarm calls, and role–filler
binding over flat, fixed-arity structures, untrained in the social domain and trained in
marine mammals and an ape [Marr:A]. With long training, monkeys and crows also produce or
anticipate mirror and centre-embedded patterns over meaningless tokens and transfer them
to novel items, but only at the trained or modestly extended lengths and depths [Marr:A].
No study shows recursion beyond the trained depth, a hierarchy that determines meaning, or
a meaningful combination that is itself combined, so the hypothesis that recursive,
meaning-composing structure building is the uniquely human core of language
[@hauser2002faculty; @berwick2016why] is unrefuted [Marr:C]. Its auxiliary claim of a
sharp boundary between regular and supra-regular processing has weakened [Marr:C/A], and
two proposed uniqueness markers now look graded: the geometric regularity effect
[Marr:A] and the arcuate projection to temporal cortex [Marr:I].

Criteria: D discreteness; V operations over variables or algebraic rules; RF role-filler
independence or binding; H hierarchical compositionality or recursion; S systematicity or
out-of-distribution generalisation; I truth-preserving inference; M addressable read/write
memory. Strength: A, B, C as defined in the matrix rubric. Strength rates how well each
row's own result is supported, whichever way the row cuts; rows that record
counter-evidence say so in the "What it shows" cell, and rows whose interpretation is
contested say which claim the Strength rates.

| Paradigm | Citation(s) | Population or system | Manipulation | Result | What it shows about symbols | Criteria | Marr | Strength | Status |
|---|---|---|---|---|---|---|---|---|---|
| E03-01. Formal diagnostics for hierarchy in artificial-grammar learning (AGL) | [@jager2012formal; @corballis2007recursion; @fitch2012artificial; @ojima2014nonhierarchical; @lobina2011recursion; @watumull2014recursion] | Formal analysis of the grammars used in AGL experiments (no subjects) | Place AGL patterns in the subregular and Chomsky hierarchies; ask which automaton suffices to recognise each; ask what evidence separates centre-embedding from matched counts | A^nB^n can be recognised with a single counter, with no constituent structure. Several classic AGL patterns (Reber; Saffran et al.; Marcus et al.) fall in strictly local or piecewise testable classes [corrected by verifier]. Centre-embedding is shown only if the learner pairs each A with the right B from the outside in (A1A2B2B1); first-generation A^nB^n stimuli had no such pairing, and Ojima and Okanoya argue that even indexed versions cannot test hierarchy. Fitch and Friederici identify four issues the field conflated: hierarchy, dependency, complexity and recursion. Lobina argues that AGL cannot inform the computational-level role of recursion, and Watumull et al. that embedding in outputs is a sufficient but not a necessary sign of a recursive function | Success on A^nB^n or on subregular patterns is not evidence of hierarchical or recursive representation. Strength rates the formal results (a counter suffices for A^nB^n; the classic patterns are subregular), which several authors reach independently. The diagnostics built on them are methodological proposals: a test of hierarchy needs pairing (dependency) evidence, which Ojima and Okanoya hold is still not sufficient, and a test of recursion needs generalisation beyond the trained depth, which a finite memory of trained patterns cannot reach. Lobina and Watumull et al. deny that any behavioural task reaches recursion at the computational level. These standards are applied to every row below | H | C | A | established (the formal results; the diagnostics are proposals) |
| E03-02. Finite-state versus phrase-structure grammar in tamarins, and the human baseline | [@fitch2004computational; @hochmann2008humans; @perruchet2005mastery; @devries2008syntactic] | Cotton-top tamarins; human adults (in three follow-up laboratories) | Familiarisation–discrimination with (AB)^n versus A^nB^n built from the same syllables and sequence lengths (A syllables in a female voice, B in a male voice). Human follow-ups: A3B2 and A2B3 foils; procedures that made processing the centre-embedded structure mandatory; test conditions identical to earlier studies | Tamarins mastered (AB)^n but not A^nB^n; humans learned both. Humans familiarised with A^nB^n failed to reject A3B2 and A2B3, and their learning is better explained by distributional regularities of the voice categories. When processing the structure was made mandatory, humans no longer showed learning. Adults used counting and repetition detection, not embedding | The tamarin–human contrast is best read as a difference in which surface cues each species uses, not as a competence boundary between regular and context-free grammars. The human baseline that anchored the claim of a human phrase-structure capacity did not itself show hierarchy. Strength rates the original competence-boundary claim | H | A | C | contested (the tamarin result has no independent replication and comes from the Hauser laboratory's tamarin paradigm; this paper is not retracted and is not named in the 2012 misconduct findings) |
| E03-03. A^nB^n classification in songbirds: starlings and zebra finches | [@gentner2006recursive; @corballis2007recursion; @berwick2011songs; @vanheijningen2009simple] | European starlings (11 trained, 9 learned); zebra finches (n = 8) | Go/no-go operant classification of A^nB^n versus (AB)^n sequences of "warble" and "rattle" motifs, with new patterns at test; for zebra finches, probe strings built from element categories not used in training | Nine starlings learned the classification and generalised to new patterns, after a mean of about 303 blocks of 100 trials (range 94 to 562 blocks). The protocol tested whether the numbers of As and Bs matched, not whether they were correctly paired, and counting suffices to explain the result. Seven of eight zebra finches failed when test strings used unfamiliar element categories; the eighth used abstract structural cues, but probe tests showed that its behaviour, like the others', could be explained by rules simpler than recursive ones | Counting suffices for the starlings' classification because pairing was never tested, and the zebra finches generalised mainly by phonetic category. Neither study shows centre-embedded pairing, so neither shows hierarchical representation; the zebra finch study does show abstract learning of string structure in one bird. Strength rates the claim of context-free (recursive) learning | H, S | A | C | contested |
| E03-04. Spontaneous rule discrimination in Bengalese finches, and the acoustic-confound audit | [@abe2011songbirds; @beckers2012birdsong; @beckers2017animals] | Bengalese finches; stimulus sets of animal AGL studies that claim rule learning | Habituation–discrimination of artificial syllable strings generated by grammatical rules, including centre-embedding; a brain lesion; dependence on postnatal song exposure. Audit: compare how closely grammatical and ungrammatical test strings resemble the training strings acoustically | Finches discriminated strings by rule; discrimination was abolished by the lesion and depended on song exposure; the authors concluded that songbirds spontaneously acquire hierarchical processing. Beckers et al. showed that acoustic similarity between test and familiarisation strings explains the results with no grammar of any kind. A later audit found that grammatical test strings resembled training strings more than ungrammatical ones did in every stimulus set examined | The lesion localises a discrimination, but the discrimination can be made by acoustic similarity matching, so it does not show a context-free rule. Linking inference: the implementational dependence (I) bears on symbols only if the algorithmic claim of rule use (A) survives, and it does not | H | A/I | C | contested |
| E03-05. Visual artificial grammars with simultaneous presentation in kea and pigeons (counter-evidence) | [@stobbe2012visual] | Kea; pigeons; human adults | Visual patterns generated by rules of differing complexity, presented simultaneously to reduce working-memory load; test strings that violate the element-count rule | Most birds generalised at first to novel stimuli but failed the count-violation tests: neither species acquired the intended rule above the finite-state level "even with simultaneous item presentation and despite intensive training". Humans did | Removing the sequential memory load does not reveal a supra-regular rule in two bird species; their generalisation was superficial | H | A | B | single study |
| E03-06. Abstract identity patterns (XYX versus XXY) in budgerigars and zebra finches | [@spierings2016budgerigars] | Zebra finches; budgerigars | Go/no-go training on XYX versus XXY strings; tests with novel combinations of familiar elements and with novel element types | Zebra finches categorised test strings by the ordinal positions of familiar elements. Budgerigars categorised both novel combinations and strings made of novel element types by their structure | Budgerigars abstract an identity relation over variables that transfers to new elements, an algebraic rule that lies below the regular level. Species differ in whether they use such a relation or item positions | V, S | A | B | single study |
| E03-07. Non-adjacent dependencies in marmosets, chimpanzees and humans | [@watson2020nonadjacent; @rawski2021comment; @watson2021reply] | Common marmosets; chimpanzees; human adults | Artificial grammars with adjacent (non-humans) and non-adjacent (all species) dependencies; generalisation to novel stimuli; violation strings | All three species generalised to novel stimuli and detected violations. Marmosets and chimpanzees did not differ, which the authors read as an ancestral capacity at least about 40 million years old. Rawski et al. caution that the results are also consistent with learning the non-adjacent dependencies of human phonology, a subset of those found in syntax [corrected by verifier]; Watson et al. reply that their aim was the more basic capacity to recognise predictive relations | Primates track a dependency between non-adjacent elements and extend it to new tokens, an abstraction over positions. Whether the dependency is of the syntactic kind is contested; Strength rates only the weaker claim of dependency tracking | V, S | A | B | single study (the syntactic reading is contested) |
| E03-08. Formal complexity of natural birdsong and animal vocal sequences | [@berwick2011songs; @berwick2012bird; @tencate2012revisiting; @tencate2017assessing] | Bengalese finch song; reviews of natural vocal sequences and of animal AGL experiments | Formal-language analysis of song transition structure; comparison of natural sequences and AGL results with grammar classes | Bengalese finch song fits a probabilistic finite-state transition diagram with loops: beyond bigram description but at most k-reversible regular, so learnable from examples, and without nested dependencies. Song units carry no word meaning and are not combined into new meanings ("phonological syntax"). The reviewed animal vocal sequences are no more complex than probabilistic finite-state grammars, and AGL shows phonetic generalisation, co-occurrence learning and simple rules such as reduplication. Ten Cate adds that the evidence is also insufficient to set firm limits on animal abilities | Natural birdsong is a model of vocal learning and externalised sequencing, not of hierarchical, meaning-composing syntax. No formal analysis has shown that a natural birdsong requires a supra-regular grammar, though very long-range structure in some species (canaries, nightingales) was not reviewed | H | C | B | replicated with caveats |
| E03-09. Mirror (context-free) sequence grammars in macaques and baboons | [@jiang2018production; @fitch2018biolinguistics; @malassis2020baboons] | Rhesus macaques (n = 2) and 5- to 6-year-old children; Guinea baboons (n = 14) and human adults | Macaques, trained on repeat and mirror sequences of lengths 2 and 3 only, reproduce spatial sequences on a hexagonal touchscreen in the same order ("repeat") or reversed ("mirror"), then are tested on novel sequences, longer sequences and new spatial layouts, with length-4 training only after these tests. Baboons: a target-tracking prediction task, with reaction times measured at violations of mirror sequences (AB then BA; ABC then CBA) or of repeat sequences (AB then AB) | Both macaques produced mirror sequences above chance on novel sequences, on untrained length-4 sequences (length 5 in the one monkey tested) and on new layouts, before any length-4 training. Length 4 was trained only after the transfer tests (about 10,000 trials per monkey, Methods), and learning was slow: the paper reports "thousands (10,000 to 25,000)" of training trials before performance ranged around 60% correct on length 4, without saying which trials that range counts. The full six-item sequence was learned, not generalised, and a sequence combining two rules ("next" and "mirror") was trained and tested in one monkey [corrected by verifier]. Most children learned after five demonstrations, by chunking. Baboons slowed at violations of the context-free mirror grammar but not of the context-sensitive repeat grammar; humans learned both | With extensive training, monkeys produce or anticipate mirror-symmetric sequences, whose unbounded set needs a supra-regular grammar or push-down stack, and transfer the rule to novel items, longer lengths and new layouts, which excludes memorised sequences. At the lengths tested (at most five or six items) a finite-state device or bounded sequence memory also suffices, so the results do not establish a stack (the formal point of E03-01; compare the sequence-memory account in E03-11). The human difference lies in speed and strategy. The tokens carry no meaning, so the result bears on recursion as a sequencing procedure, not on composition of meaning | H, S | A | B | replicated with caveats (two laboratories sharing a co-author, with different species and paradigms) |
| E03-10. Centre-embedded bracket sequences with transfer to novel items | [@ferrigno2020recursive; @liao2022recursive; @dedhe2026flexibility; @dedhe2023cognitive] | US adults, Tsimane' adults (no formal mathematics or reading) and US children aged 3 to 5; rhesus macaques (n = 3); carrion crows (n = 2); a pooled re-analysis adding new data (US and Tsimane' adults, US children aged 3 to 6, rhesus monkeys, crows) | Train on bracket-like pairs with lists that are ambiguous between centre-embedded and other orders; test with novel bracket pairs never seen in training. Crows were also trained on three-pair lists and tested on novel three-pair combinations. In a separate study, human adults generated recursive sequences at novel depths of centre-embedding | All human groups induced centre-embedded orders spontaneously from ambiguous data. Monkeys did so only after additional exposure; two of three then produced significantly more centre-embedded than crossed responses on novel stimuli. Crows transferred to never-seen pairings, "on par with" 3- to 4-year-old children and better than macaques on first exposure, and, after training on three-pair lists, produced centre-embedded sequences as the most frequent classified response on novel three-pair combinations (about 43% of completed sequences, far above a chance level under 1% (6 of 720 orders); about 1% crossed; none tail-embedded); the authors "shied away" from testing deeper nesting, so transfer beyond the trained depth was not tested [corrected by verifier]. The pooled re-analysis finds hierarchical reasoning across ages and species, most consistent in adults and graded in children and non-humans [corrected by verifier]. In human adults, relational information drives generation at novel depths | Transfer of the abstract centre-embedded order to items never paired in training excludes item-specific paired-associate chaining. It does not separate a recursive (stack-like) procedure from bounded sequence memory: humans generalise to novel depths, but no non-human was tested beyond the trained depth | H, S | A | B | replicated with caveats (two laboratories using one protocol; the pooled re-analysis shares authors with both) |
| E03-11. Non-recursive accounts of centre-embedded responding (includes a subsymbolic success) | [@rey2012centreembedded; @poletiek2016baboons; @rey2023associative; @lakretz2021recursive] | Guinea baboons; a commentary on the crow data; recurrent networks and a sequence-memory model (preprint) | Baboons: intensive paired-associate training on visual shapes, then free ordering of the items. Networks: trained on the bracket task and tested on deeper centre-embedding than in training | Baboons spontaneously produced centre-embedded response orders, which Rey et al. attribute to paired associations plus working-memory limits and Poletiek et al. to a trained stimulus–response association followed by responding to the most recent stimulus first. Rey and Fagot hold that the crow data are "certainly compatible with" recursion but "can also be explained by" much simpler associative mechanisms. In the preprint, recurrent networks pass the bracket task with non-recursive internal mechanisms but fail at deeper embedding, and a simple sequence-memory model gives a second non-recursive account of the monkey data | Centre-embedded output at the trained depth can arise without a recursive procedure, so the bracket task at that depth does not diagnose recursion. The associative account is refuted by transfer to novel items (E03-10); the network and sequence-memory accounts are not. The decisive test, generalisation far beyond the trained depth, has not been run | H | A | C | contested |
| E03-12. Spontaneous chunking and compression of sequences: humans versus monkeys | [@zhang2022working; @planton2021theory; @alroumi2021mental; @dehaene2022symbols] | Rhesus macaques, children and adults in a common spatial-sequence task; human adults (binary auditory and spatial sequences) | Reproduce spatial sequences whose consecutive items stand in geometric relations; compare a conjunctive item-by-position model with a chunk-based model. In humans, vary the minimal description length of sequences in a proposed language with primitives for repetition, alternation and nesting | Only humans, at every age, spontaneously extracted spatial relations between consecutive items and chunked sequences to compress them; monkeys did not, even after extensive training. The item-by-position model fitted monkey behaviour; the chunk model explained more variance in humans. Human memory for binary and spatial sequences tracks minimal description length in the proposed language | Humans spontaneously recode sequences into nested, rule-based programs (recursive compression); monkeys keep conjunctive item-by-position codes. Dehaene et al. generalise this to "simpler nonsymbolic models" for non-human primates, which is too strong for geometry (E03-17). The evidence for the human format is model fit, not a manipulation that excludes other compression schemes | H, D | A | B | replicated with caveats (the species contrast is a single study; the compression results come from one laboratory) |
| E03-13. Joint coding of numerical and sequential pattern in human but not macaque cortex | [@wang2015representation; @dehaene2015neural] | Untrained rhesus macaques; human adults (fMRI) | Auditory tone sequences that vary in the number of tones and in the repetition pattern | Both species represented the number of tones in intraparietal and dorsal premotor cortex and the repetition pattern in ventral prefrontal cortex and basal ganglia. Only humans showed joint sensitivity to both, in bilateral inferior frontal and superior temporal regions that in the left hemisphere coincided with language areas | The components (count and abstract pattern) are coded in both species, but a circuit that integrates them, proposed to represent linguistic and non-linguistic sequences "in a unified manner", appears only in humans; the species difference rests on a null result in monkeys. In Dehaene et al.'s taxonomy of five sequence-coding mechanisms, nested tree structures need a recursive neural code not yet identified by electrophysiology and possibly unique to humans | D, V | I | B | single study |
| E03-14. Nested rhythm and inferred supra-regular structure in natural primate vocal sequences | [@lameira2024recursive; @degregorio2025thirdorder; @nitschke2026supraregular] | Wild Bornean flanged male orangutans (long calls); wild Sumatran female orangutans (alarm calls); bonobos, olive colobus monkeys and common marmosets (call sequences; preprint) | Rhythm analysis of isochrony at several temporal strata; likelihood comparison of probabilistic formal grammars fitted to call sequences | Long calls contain isochronous sequences nested inside isochronous sequences (two strata), described as "recursive self-embedded vocal motifs" occurring "in the absence of syntax, semantics, phonology, or music". The authors take three lower-stratum rhythms, unrelated to the higher-stratum rhythm by low multiples, as evidence against parallel non-hierarchical procedures and bodily resonance artefacts. A follow-up proposes three nested levels in alarm calls. The preprint reports parts of the call sequences "most likely generated by supra-regular recursive grammars" [corrected by verifier] | Strength rates the claim of recursion. Natural vocal sequences can have nested, self-similar temporal structure, but two or three strata are a bounded depth that a non-recursive procedure can generate, and nested rhythm without composition of meaning is not Merge. Linking inference: the rhythm analysis describes timing structure (A); the grammar-class claim (C) would bear on hierarchy only if it excluded regular grammars with bounded memory (an inferred objection; no published reply was found) | H | C/A | C | single study (one research group, with a follow-up from the same group; the grammar inference is a preprint) |
| E03-15. Arcuate fasciculus projection to temporal cortex in chimpanzees (counter-evidence) | [@rilling2008evolution; @becker2025long; @berwick2016why; @becker2026arcuate] | Humans, chimpanzees and macaques (comparative DTI); wild and captive chimpanzees (post-mortem high-resolution diffusion MRI) | Trace arcuate fasciculus terminations in temporal cortex | The 2008 study found a prominent human temporal-lobe projection that was "much smaller or absent" in chimpanzees and macaques. The 2025 study found a direct arcuate connection into the middle temporal gyrus in chimpanzees, weaker than in humans | The tract difference is quantitative, not presence versus absence. Berwick and Chomsky identify the "rewiring" behind Merge with completing a dorsal-ventral fibre-tract "ring" from a middle-temporal lexicon to BA 44, whose dorsal limb is unmyelinated at birth, and state that the ring is incomplete in macaques and that "The same holds for chimpanzees" (pp. 159-164, a passage they call speculative), so the finding bears directly on the chimpanzee clause of that implementation proposal. An opinion article by the study's first author names the book and argues for a more continuous evolution of Merge (no new data; it frames the book's claim as an arcuate-to-middle-temporal gap, where the book's figure shows an arcuate-to-superior-temporal-sulcus gap). This removes an implementational argument for a saltational origin of syntax; whether the weak connection completes the ring is open. It is compatible with a computational innovation that needs no new tract, and with the book's own mechanism of a small change to one fibre (the notes' inference). No reply from Berwick or Chomsky was found (24 citing works checked, 7 December 2026); the "no half-Merge" exchange (E12) concerns the inference from a graded substrate to a graded operation, not the anatomy | H | I | B | single study |
| E03-16. Geometric regularity as a human signature of discrete, compositional shape encoding (includes a subsymbolic success) | [@sablemeyer2021sensitivity; @sablemeyer2022language; @adriano2025sensitivity; @pajot2026neural; @dehaene2022symbols] | French adults and kindergartners; Himba adults without formal education; congenitally blind and blindfolded sighted adults; convolutional networks and vision transformers trained on very large image sets | Find the intruder among six quadrilaterals when every intruder is made by the same vertex displacement; regular (right angles, parallelism, symmetry) versus irregular shapes; a tactile version; description-length predictions of a geometric language that combines discrete numbers and continuous movement by repetition, concatenation and embedding; compare a symbolic model of exact Euclidean properties with network models | Intruders were much easier to detect among regular shapes in every human group, and in touch for blind adults, where the symbolic model predicted performance better than a visual network. Description length predicted the difficulty of encoding shapes, and composed shapes obeyed additive complexity laws. Earlier networks and a variational autoencoder did not capture the human effect, but recent large-data networks predict human quadrilateral data better than the symbolic model on two tasks, while falling short on geometric drawings | The regularity effect is robust across cultures, ages and modalities. Because large networks now fit the human quadrilateral data, a network-versus-symbolic comparison no longer settles the format. On the evidence that does not rest on that comparison (the tactile effect, additive description-length laws for composed shapes), human shape perception is best described as encoding discrete geometric regularities and composing them, independently of vision and schooling | D, H | A | B | replicated with caveats (across human populations and modalities, from one research group) |
| E03-17. Geometric regularity across species | [@sablemeyer2021sensitivity; @schmidbauer2025crows; @sablemeyer2025response; @sablemeyer2026comparing; @li2026continuity; @dighierobrecht2026testing] | Guinea baboons; carrion crows (n = 2); rhesus macaques (n = 4) and olive baboons (n = 4), with US preschoolers and Tsimane' adults | Quadrilateral intruder tasks. Crows: five reference shapes with four deviants each, displaced by 75% of the average vertex distance (33% for baboons), with reward for every correct response; a re-analysis (preprint) fits a symbolic and a network predictor to 20 data points per crow. Delayed match-to-sample at slow versus fast pace. Match-to-sample with rotated choice shapes. Explicit training of baboons on parallelism and perpendicularity (preprint) | Baboons showed no regularity effect even after extensive training, and a network captured their behaviour. Both crows were above chance (16.7%) on the first quadrilateral trials (50% and 60% in the first 10) and detection rose with regularity (Friedman χ²(4) = 51.6 and 63.9); no model was fitted. In the re-analysis the network predictor was always significant and the geometric predictor never was (partial r² = .01 and .03). At slow pace baboons showed "a small contribution" of the symbolic model, weaker than humans. Monkeys' symbolic weights were comparable to preschoolers', roughly tripled with rotated shapes (preschoolers' own weights also rose with rotation) and correlated 0.71 with a rotation-invariant high-level visual model [corrected by verifier]. Training baboons on the separate geometric properties did not produce the effect | In non-human primates the effect is absent or weak and partly explained by rotation invariance; in crows it is contested and, on the only model fit, perceptual. The "putative signature of human singularity" is better stated as a graded human advantage in spontaneous compositional geometry. Baboons that learn the separate properties still do not compose them, which favours a structural over a featural account of the human effect (a preprint) | D, H | A | C | contested |
| E03-18. Referential content of single alarm calls in listeners | [@seyfarth1980monkey; @cheney1988assessment; @zuberbuhler1999conceptual; @evans1993meaning; @suzuki2018alarm; @suzuki2020other] | Vervet monkeys; Diana monkeys; domestic chickens; Japanese tits; coal tits | Alarm-call playback with no predator present. Habituation to an unreliable signaller's call, then a test call that differs acoustically and shares or does not share its referent, from the same or a different signaller. Prime–probe pairs of predator vocalisations and alarm calls. Aerial versus ground alarm playback. Snake-alarm playback while a stick moves in a snake-like or other way | Vervets ran into trees, looked up or looked down to leopard, eagle and snake alarms; infants overgeneralised and classification improved with age. Habituation transferred between acoustically different calls with the same referent from the same signaller, not across referents or signallers; Diana monkeys transferred habituation by referent rather than acoustics. Hens responded to each call in the predator-appropriate way. Japanese tits approached the stick only during snake-alarm playback and only when it moved like a snake; coal tits did the same for the Japanese tit's snake call | Listeners represent what a call designates at a semantic, not acoustic, level, and a call can retrieve a referent-specific search image. The manipulations exclude generalisation by acoustic similarity and by general arousal. This is discrete reference in perception, not evidence that calls are word-like in production (E03-19) | D | A | A | established (habituation transfer in two primate species from one research group; search-image priming in two bird species from a second group) |
| E03-19. Production of alarm calls and the functional-reference debate (counter-evidence) | [@price2015vervets; @manser2001acoustic; @wheeler2012functionally; @fischer2017meaning; @townsend2013functionally; @scarantino2015contextually; @wheeler2015blurred; @rendall2009animal; @seyfarth2010central] | Vervet monkeys; meerkats; reviews of primate and mammalian call systems | Acoustic cluster and discriminant analysis of alarm and aggression calls; acoustic analysis by predator type and urgency | Vervet leopard, eagle and snake alarms are well distinguished, but calls given in aggressive contexts overlap with some alarm calls; the authors, who include Cheney and Seyfarth, conclude that the calls "bear little resemblance to human words". Meerkat calls encode urgency by a general rule, but predator category "is not encoded in an obvious way". Reviews argue that the word-like reading has largely been abandoned and that the concept "has outlived its usefulness and become a red herring" [corrected by verifier], and that production is tied to affective or motivational state, with a "probabilistic and underdetermined" relation to events. Rendall et al. argue that importing information and meaning from linguistics is circular and that signals influence rather than inform; Seyfarth et al. reply that information, as reduction of the recipient's uncertainty, is central (both summarised from abstracts and secondary statements). Defenders hold that the framework is still informative and that contextually variable signals can be functionally referential | Call production is not word-like. The referential content in E03-18 lives in listeners' representations, not in signallers' intentions, so any compositionality claim must first establish, for each part, a content that is not a response tendency | D | A | B | replicated with caveats |
| E03-20. Monkey call sequences, affixation and their formal-semantic analysis | [@arnold2006semantic; @arnold2008meaningful; @ouattara2009campbellsa; @ouattara2009campbellsb; @schlenker2016formala; @schlenker2014monkey; @zuberbuhler2020syntax] | Free-ranging male putty-nosed monkeys; wild adult male Campbell's monkeys; formal analysis of five case studies (putty-nosed, blue, Campbell's, guereza and king colobus, titi monkeys) | Field observation and predator simulations relating call sequences to events; formal semantic and pragmatic analysis of the sequences | Putty-nosed males combine "pyow" and "hack" calls into sequences linked to predator presence and imminent group movement. Campbell's males combine six loud call types into context-specific sequences by non-random transitions, by adding calls and by recombining two sequences into a third; an invariant suffix (-oo) broadens specific eagle and leopard alarms into general alerts. The formal analysis finds that "the syntax is in all clear cases simple and finite-state", that nearly all concatenation can be analysed as conjunction, that the -oo suffix may be compositional, and that pyow–hack can be analysed with a pragmatic urgency principle | Discrete meaningful calls are combined by finite-state ordering rules, with at most one root–suffix case of compositional meaning and "no evidence for generativity or hierarchical structure". Linking inference: the field data establish the combinatorial behaviour (A); the formal analysis identifies what is computed (C), conjunction rather than function–argument composition | D | C/A | B | replicated with caveats (two species from one field research group; the formal analysis shares authors with the field studies) |
| E03-21. Japanese tit alert–recruitment (ABC-D) sequences | [@suzuki2016experimental; @suzuki2017wild; @suzuki2022experimental; @schlenker2023abcd; @schlenker2024minimal; @beckers2024evidence; @suzuki2024commentary; @huybregts2024response] | Wild Japanese tits | Playback of ABC (alert: scan for danger), D (recruitment: approach the caller), ABC-D and the reversed D-ABC; novel hybrids of the tits' own alert calls followed by heterospecific recruitment calls, in both orders; the same alert and recruitment calls from one loudspeaker or from two loudspeakers with the same timing, beside a shrike specimen | Receivers both scanned and approached to ABC-D but rarely to D-ABC. They responded to novel hybrids in the canonical order as to their own sequences, and rarely to the reversed order. They mobbed the shrike when the sequence came from one loudspeaker but not from two | An ordering rule decodes even novel two-call combinations, and the one-versus-two-source manipulation excludes the reading on which the calls are separate utterances; a formal semantic review sceptical of most animal-syntax claims treats this case as "one important exception". Strength rates order-sensitive processing of the two-call sequence as one unit. It remains one binary combination with no embedding. Whether its meaning is composed ("Minimal Compositionality") or arises from competition between more and less informative calls ("Bird Implicatures") is open, and biolinguists reject the label "core-Merge". Referential content has been tested by search-image priming in this species (E03-18), but with the snake-specific call, not the ABC or D calls | D, S | A | B | replicated with caveats (one laboratory and one species; the source manipulation is a single study) |
| E03-22. Alarm–recruitment and other call combinations in babblers and chimpanzees | [@engesser2016meaningful; @leroux2023call; @girardbuttoz2025versatile; @lefur2026nontrivial; @leroux2020call; @schlenker2023abcd; @schlenker2024minimal] | Wild southern pied babblers; wild chimpanzees (4,323 utterances by 53 individuals in the corpus study); captive chimpanzees (n = 6; preprint) | Predator presentation and playback of alert calls, recruitment calls, mobbing sequences and controls; snake presentations and playback of alarm-huus, waa-barks and artificially assembled combinations; corpus analysis of 16 two-call combinations; one-versus-two-source playback adapted from the tit design (preprint) | Babblers reacted most strongly to the mobbing sequence. Chimpanzees combined alarm-huus and waa-barks at snakes, more individuals joined the caller after the combination, and listeners looked longer at artificial combinations than at either call alone. The corpus study reports four combinatorial mechanisms, compositional and non-compositional, each used in several bigrams. Captive chimpanzees responded faster to single-source sequences (preprint) | Meaningful calls are combined and the combination draws a distinct response. In each case a reasonable alternative remains on which each call is a separate utterance interpreted on its own, or the combination's meaning arises by pragmatic competition. None shows embedding or productivity beyond two calls | D | A | C | contested |
| E03-23. Non-trivial compositionality in bonobo calls, and its statistical re-analysis | [@berthet2025extensive; @wartel2026structure] | Wild bonobos (observational corpus) | Distributional-semantics analysis of the contexts of single calls and combinations (multiple correspondence analysis, then linear modelling of distances). Re-analysis: run the same pipeline on randomised data with no call–context association, and apply a permutation test that respects the repeated-measures structure of the data | The original study reported every call type in at least one compositional combination, and three combinations with non-trivial compositionality, in which one element modifies the meaning of the other. On randomised data the pipeline found "significant" relationships in 34.5% to 84.3% of simulations, and the dependence-respecting permutation test on the original data was not significant (Monte Carlo p = 0.2597) | On present evidence the bonobo data give no statistically significant evidence of compositionality. No reply from the original authors was found | D | A | C | contested |
| E03-24. Composition of a trained operator with novel operands in monkeys | [@antoun2026processing; @reboul2025testing] | Rhesus macaques; Guinea baboons | Macaques: an abstract visual stimulus associated with negation, combined trial by trial with novel images (for example, choosing a stimulus that was "not a dog"). Baboons: match visual stimuli by shape or by colour depending on a symbolic cue, then generalise cue-plus-sample rules beyond memorised combinations (three experiments), then relearn | Macaques combined the negation cue with novel images, which the authors read as compositional processing in a non-linguistic task. Baboons failed in all three experiments to generalise the cue-plus-sample rules beyond memorised combinations; only the relearning paradigm showed any benefit of rule consistency | Results are mixed across species and tasks. Neither study combines an operator with an already composed expression ("not (red and square)"), the minimal test of recursive semantic composition | V, S | A | C | single study (two single studies, in different species, with opposite outcomes) |
| E03-25. Ape sign and token production, and a productivity test (counter-evidence) | [@gardner1969teaching; @premack1971language; @terrace1979ape; @seidenberg1979signing; @yang2013ontogeny; @greenfield1990grammatical] | Chimpanzees Washoe (signs), Sarah (plastic tokens) and Nim (signs; more than 19,000 multisign utterances); children's early two-word corpora | Distributional analysis of Nim's multisign utterances and discourse analysis of videotapes. Yang's test compares observed combinatorial diversity (the proportion of words that combine with more than one partner) with what independent, rule-based combination predicts given Zipfian frequencies, and with a model that retrieves memorised adult combinations | Washoe and Sarah were reported to use signs and tokens in combination under training. Nim's two-sign combinations showed positional regularities, but videotapes showed that most utterances were prompted by the teacher's prior utterance, with frequent interruptions; films of other signing apes showed similar patterns. Children's determiner–noun combinations matched the rule-based prediction (concordance ρc = 0.977) and the memory model significantly underpredicted them; Nim's combinations fell "considerably below the expected diversity of a rule-based system" (P < 0.004). Kanzi's lexigram-plus-gesture production showed learned and invented ordering rules (E03-26), but no productivity test has been applied to it | In the one ape corpus tested quantitatively (Nim), sign production shows discrete units but no productive combinatorial rule; children's earliest combinations are rule-governed. Linking inference: the diversity statistic tests what is computed (a productive rule, C) by comparing the observed combinations with the outputs of a rule-based and a retrieval procedure (A) | S, D | C/A | B | replicated with caveats (Yang re-analyses the Nim corpus; other signing apes are known from films only) |
| E03-26. Comprehension of novel spoken requests by a bonobo and a child | [@savagerumbaugh1993language; @seidenberg1987communication; @savagerumbaugh1987communication; @greenfield1990grammatical] | Bonobo Kanzi (8 years) and child Alia (2 years), both reared with spoken English and lexigrams and neither trained to comprehend speech | 660 novel spoken English requests, including requests whose interpretation requires reversing word order, and conjunctions | Both comprehended novel requests and simple syntactic devices, and both did as well on sentences that required reversing word order as on others. The bonobo decoded what the authors call "word recursion" more accurately than the child, and the child did better on "the conjunctive" [corrected by verifier]. Earlier, Kanzi's lexigram-plus-gesture combinations followed learned and invented ordering rules. Seidenberg and Petitto had read the bonobos' lexigram use as instrumental "manding"; Savage-Rumbaugh replied that the bonobos comprehend spoken words, use lexigrams with absent referents and learned by observation | Discrete reference plus assignment of roles from linear word order in an ape, on untrained combinations. An instrumental account predicts no transfer to untrained reversible requests, so it is excluded for these data. The authors' term "word recursion" is not read here as hierarchical embedding; the role structure is a flat template (E03-27) | RF, D, S | A | B | single study (one bonobo and one child) |
| E03-27. Coordinated noun phrases in the bonobo corpus ("dendrophobia") | [@truswell2017dendrophobia; @fitch2014computational] | The same corpus (Kanzi and Alia) | Re-analysis by construction type, isolating requests with a coordinated noun phrase ("the X and the Y"), whose two conjuncts must be grouped as one constituent | On Truswell's coding Kanzi was correct on 4 of 18 usable coordinated-NP requests (22.2%), ignoring the first conjunct on 9 and the second on 5, against 71.5% overall (binomial p = 1.1 × 10⁻⁵); Alia was correct on 13 of 19 (68.4%; Kanzi versus Alia, Fisher p = 0.008). Truswell excluded 8 of 26 trials, most of which the original authors had scored as correct; on the original figures (7 of 21 versus 12 of 21) the difference is not significant (p = 0.21) [corrected by verifier] | In the best-trained ape, role assignment runs over a flat, non-hierarchical template and constituency is not acquired after years of exposure, whereas children acquire it gradually. The result depends on the trial coding and rests on one ape, and Truswell reads the species difference as one of degree, as Fitch's "dendrophilia" hypothesis predicts | H | A | C | single study |
| E03-28. Reversible relational instructions in dolphins and a sea lion | [@herman1984comprehension; @herman1993responses; @herman2010laboratory; @gisiner1992sequence; @schusterman1988artificial; @herman1988language]; the 1988-1989 exchange and later readings [@schusterman1989please; @herman1989procrustean; @schusterman1997pinnipeds; @schusterman2002cognitive; @bauer2020relevance; @cook2021mind] | Bottlenose dolphins Akeakamai (gestural language, inverse grammar) and Phoenix (acoustic language, linear grammar); a California sea lion (Rocky, a name confirmed from Herman's 1989 reply, a 2002 chapter by Schusterman and colleagues and a 2021 review chapter, not the 1992 text) | Instructions of up to five words (a figure from Herman's 2010 review, not from the unread 1984 text) relating two objects, in which the same object names serve as the transported object in one instruction and the destination in another ("take the ball to the hoop" versus "take the hoop to the ball"); novel sentences; anomalous strings made by reordering, deleting or adding signs, including strings that contain non-adjacent grammatical subsets (PERSON BALL HOOP FETCH) | Both dolphins assigned roles by word order under their own grammar and responded correctly to novel sentences. Akeakamai rejected some anomalous strings but never normal ones, and rarely rejected anomalies that contained a grammatical subset, even a non-adjacent one; without training she interpreted a sequence of two human points by her language's inverse rule. The sea lion learned sequential conditional relations between sign classes and hierarchical conditional relations between subsets of signs. Schusterman and Gisiner hold that both species relied mainly on two phrase-structure rules resting on three learned skills, including conditional sequential discrimination [corrected by verifier]; in 1989 they called signs connected with referents, sign classes and conditional discriminations the "most parsimonious explanation". Herman replied that associative chains are "limited in their ability to handle" serial order involving "remote associations among links in the chain" and that symmetry is "an inadequate if not an inappropriate test of reference", but granted that evidence for this level of representation "is lacking or weak for the sea lion Rocky". Schusterman and Gisiner's 1997 book chapter (verified as a work; its text was not read) is reported by a 2021 review chapter and by the team's 2002 chapter (both chapters in edited volumes whose peer review is not established) to argue that complex associative learning (conditional if-then rules, learning by exclusion), not language adaptations, could explain the sea lions' performance; the 2002 chapter credits only "part of the performance" to such rules, still calls Rocky's position-based sign classes "evidence of syntactic comprehension", and reports her accuracy on four- to five-sign relational instructions as above chance but below 50%. No reply by Herman to the 1997 chapter was found (his 1999 paper answers a different critic). The 2021 review reports a "general consensus" that no non-human animal has shown systematic use of grammar, yet concludes that sea lions' appropriate responses to novel word orders suggest that "syntax-relevant abilities are spread very widely"; a 2020 review reads them as "something akin to receptive syntax" | Role–filler independence over arbitrary trained symbols: the role is fixed by structure, not by the filler. The anomaly data show parsing into grammatical units rather than matching of memorised strings. Schusterman and Gisiner's account itself posits phrase-structure rules over learned sign classes, so it disputes the linguistic description, not structure-based role assignment. Strength is B, not A: the same-object reversal is documented with results for two dolphins in one laboratory; the sea-lion work, from a second laboratory, assigned transported object and goal by sign order and ran reversals of the two items on successive trials (Schusterman and Gisiner's 1988 abstract, which lists the reversals among the variables affecting memory for the goal), but no accuracy on reversed trials is reported in the sources checked, and Rocky was above chance but below 50% on four- to five-sign relational instructions; the parsing evidence comes from one dolphin. The structures are fixed-arity templates: no study tested embedding, and no replication after 2010 was found (the original subjects have died). The sea-lion researchers' later associative reading targets the mechanism (learned conditional rules rather than linguistic processes), not the sign classes, which it grants; the 1997 text is known only from the 2021 review chapter and the team's 2002 chapter, and no test that separates it from structure-based role assignment was located. Herman's replies defend the dolphins, not the sea lion (his concession is read from the abstract of the 1989 reply only), so the sea-lion leg stands as reported order-dependent behaviour whose syntactic and representational interpretation is contested: its own investigators questioned the mechanism, and Herman judged the representational evidence "lacking or weak"; the B rests on the dolphin data | RF, S, D | A | B | replicated with caveats (two dolphins in one laboratory; the sea-lion case, from a second laboratory, is contested) |
| E03-29. Object-word learning in dogs | [@kaminski2004word; @markman2004word; @bloom2004dog; @fischer2004pluralistic; @griebel2012vocabulary; @pilley2011border; @fugazza2021rapid; @dror2026dogs; @fugazza2025dogs; @vanderzee2012word; @boros2024neural] | Border collies Rico (more than 200 labels) and Chaser (1,022 names learned over 3 years); a Yorkshire terrier (117 toys); "Gifted Word Learner" dogs; 20 typical family dogs; one five-year-old border collie; dogs in an ERP study | Novel name among familiar toys (exclusion), with retention after four weeks; a true mapping test pitting two exclusion-learned items against each other; social versus exclusion-based exposure; label learning by overhearing; extension of new names by shape, size, texture or function; ERPs to objects preceded by matching or mismatching words | Rico selected novel items by exclusion and retained them; commentators raised novelty preference, reward and association with fetching as alternatives [corrected by verifier]. The terrier passed exclusion but repeatedly failed the true mapping test. Chaser learned three common nouns. Two gifted dogs learned names after four social exposures but not by exclusion, and typical dogs learned none; gifted dogs learned labels by overhearing and extended them to new objects of the same function. One border collie extended names by size and, after longer exposure, by texture, not by shape. A frontal mismatch effect (206 to 606 ms), comparable in latency to the human N400, was larger for better-known words | Arbitrary reference exists in some dogs, which are individually rare and socially scaffolded. Fast mapping by exclusion is not established, and shape-based extension was absent in the one dog tested. Linking inference: the ERP result supports activation of the referent (A) from a neural signature (I) only by analogy with human N400 work | D, S | A/I | B | replicated with caveats (reference replicated across laboratories; fast mapping by exclusion failed a true-mapping test) |
| E03-30. Combining action and object terms in dogs | [@pilley2011border; @ramos2012twoitem; @pilley2013border] | Border collie Chaser; a mongrel dog (Sofia) | Random pairings of three commands with three object names; two-item requests ("ball fetch") with reversed order, new objects of trained categories, a newly labelled object and two combinations never used in training; three-element sentences with a prepositional object, a verb and a direct object, with the two objects' positions reversed ("to ball take Frisbee" versus "to Frisbee take ball") | Chaser was correct on all 14 scheduled name–command trials. In the sentence study Chaser's responses were reported significant with the objects' roles reversed, for familiar, novel and out-of-sight objects (abstract as recorded by the verifier; full text not checked). Sofia was above chance with new objects of trained categories (85% and 80% in two 20-trial sessions), with reversed order (42 of 60) and with a newly labelled object (27 of 40), but correct on only 3 of 10 requests for each never-trained combination; the authors suggest a stimulus-bound strategy after invariant training [corrected by verifier] | Discrete object-by-action combinatorics in two dogs. Same-object role reversal (goal versus theme) is reported in one dog, in a single study by her trainer whose text was not checked; the other dog failed untrained combinations of trained terms. Role binding in dogs therefore rests on one animal | RF, S, D | A | C | contested (mixed across two dogs; each result is a single-subject study) |
| E03-31. Attribute–value queries to a Grey parrot | [@pepperberg1987acquisition; @pepperberg1992proficient; @pepperberg1999alex] | Grey parrot Alex (n = 1) | "What's same?" and "What's different?" about pairs of objects; "What colour is the [object defined by shape and material]?" about seven items drawn from 100 objects | Alex answered with the category label (colour, shape or material): 69.7% to 76.6% correct on familiar untrained objects and 82.3% to 85% on unfamiliar combinations. He answered the conjunctive query with 76.5% accuracy | Dimension–value binding (dimension as role, value as filler), and use of every element of a conjoined query to guide search, in one trained animal | RF, D | A | B | single study (one subject) |
| E03-32. Role-swap and rank-reversal playbacks of social interactions | [@cheney1995responses; @bergman2003hierarchical; @kitchen2005male; @slocombe2010chimpanzees; @massen2014ravens; @seyfarth2005primate; @camp2009language] | Female chacma baboons; chacma baboons (rank-and-kin study); male chacma baboons (n = 10); chimpanzees; ravens (own and neighbouring group) | Playback of causally inconsistent sequences, in which a lower-ranking female apparently grunts and a higher-ranking female answers with fear barks, against controls made causally consistent by adding grunts from a third, dominant female; rank reversals between versus within matrilines; "wahoo" contests between disparately versus adjacently ranked males; scream sequences that violate or match dominance relations, the violating ones acoustically less salient; raven dominance interactions that confirm or violate the rank order | Baboons responded more strongly to inconsistent sequences, and more to rank reversals between families than within families. Males ranking above both signallers responded more to contests between disparately ranked rivals; lower-ranking males responded equally to both [corrected by verifier]. Chimpanzees looked longer at violating sequences despite their lower salience. Ravens responded differently to violations, in their own group and in a neighbouring group | Untrained listeners bind known individuals to ordered roles (dominant and subordinate; aggressor and victim) relative to a stored rank order. In the baboon design the anomalous call pair is present in both test and control, which differ only in whether a third female's grunts make it consistent, so call familiarity and the novelty of the pair are excluded; in chimpanzees the violating sequences were the less salient ones. The rank-distance and between-family effects favour an ordered representation over memory of familiar dyads. The two-level (rank within kinship) classification is a single study and a category hierarchy, not compositional hierarchy, so the row is not coded H. Limits: Camp questions whether these properties establish a language of baboon thought and points to neglected formats that are neither imagistic nor linguistic [corrected by verifier], and no study shows the structure reused outside the social domain | RF | A | A | established (three laboratories and three taxa; the two-level classification is a single study) |
| E03-33. Agent–patient event roles in great apes | [@wilson2022evolutionary; @wilson2024humans; @brocard2024universal] | Human adults, children and 6-month-old infants; chimpanzees, gorillas and orangutans | Eye-tracking of videos of agent–patient interactions; choice between animate agents and patients | Humans and great apes tracked agent–patient relations with similar gaze patterns, mostly alternating between agents and patients; 6-month-old infants did not. Chimpanzees, gorillas, orangutans, children and adults all preferred animate agents to patients, and the preference weakened when the patients were also animate | Attention to agent–patient relations, with agents privileged, is shared with great apes, which supports the proposal that event decomposition into agent, action and patient predates language. Linking inference: gaze and choice establish what apes track (C); they do not identify the representational format, and the abstracts do not report the same individuals swapped between roles. This is thematic role structure in perception, not a combinatorial code | RF | C | B | single study (two related tasks from one research group) |

### Contested and counter-evidence rows

- **E03-02 (C).** Three human studies found that adults solve A^nB^n tasks by
  voice-category distributions, counting or repetition detection
  [@hochmann2008humans; @perruchet2005mastery; @devries2008syntactic], and the tamarin
  result has no independent replication. Fitch and Hauser (2004) carries no retraction or
  update notice and is not named in the 2012 misconduct findings [@ori2012findings]; a
  different tamarin rule-learning paper from the same laboratory was retracted for
  fabricated data [@hauser2002rule]. The row is C on the failed human baseline and the
  missing replication; the Status column records the laboratory, as other matrix sections
  do for Hauser co-authored papers not named in the findings. *Response:* the symbolic
  camp accepts the point and tightens the criterion to pairing, novel categories and
  novel depths [@corballis2007recursion; @ojima2014nonhierarchical], and neuroimaging
  moved to grammars that build hierarchy from category relations
  [@chen2021hierarchical]. Lobina and Watumull et al. add that AGL cannot test recursion
  at the computational level at all [@lobina2011recursion; @watumull2014recursion], a
  position that shields the uniqueness claim from comparative refutation but also from
  comparative confirmation [Marr:C/A].
- **E03-03 and E03-04 (C).** Counting explains the starlings' classification
  [@corballis2007recursion], seven of eight zebra finches generalised phonetically and the
  eighth used structural cues simpler than recursion [@vanheijningen2009simple], and
  acoustic similarity explains the Bengalese finch results [@beckers2012birdsong], a
  confound found in every audited stimulus set [@beckers2017animals]. Reviews conclude
  that animal AGL gives no strong evidence for rules beyond finite-state
  [@tencate2012revisiting]. No reply that restores the context-free readings is
  recorded; from the continuity side, ten Cate warns that the limited stimuli, tasks and
  species cannot establish firm limits either [@tencate2017assessing] [Marr:A].
- **E03-05 and E03-08 (counter-evidence, B).** Kea and pigeons fail supra-regular rules
  even without sequential memory load [@stobbe2012visual], and natural birdsong stays
  within k-reversible regular languages [@berwick2011songs]. *Response from the continuity
  side:* the same caution about limits applies [@tencate2017assessing], and very
  long-range song structure in some species has not been formally analysed [Marr:C/A].
- **E03-07 (B; syntactic reading contested).** Rawski et al. caution that the data fit
  phonological as well as syntactic non-adjacent dependencies [@rawski2021comment];
  Watson et al. reply that the objection assumes language processing is necessarily
  hierarchical [@watson2021reply]. The row is rated only for dependency tracking
  [Marr:C/A].
- **E03-09 and E03-10 (B; bounded lengths and depths).** Both rows show transfer of a
  mirror or centre-embedded rule to novel items, but only at the trained or modestly
  extended lengths and depths, where a finite-state device or bounded sequence memory
  suffices [@jager2012formal]; a sequence-memory model accounts for the monkey bracket
  data without recursion (preprint) [@lakretz2021recursive], and the crows were not
  tested beyond the trained depth [@liao2022recursive]. *Response:* transfer to novel
  items excludes associative chaining [@ferrigno2020recursive], and the human advantage
  in speed and strategy is robust [@jiang2018production]; the macaques' above-chance
  transfer from trained lengths 2 and 3 to untrained length 4 (5 in one monkey) came
  before any length-4 training [@jiang2018production]. *Status:* one or two items
  beyond training does not separate a stack from bounded sequence memory, and the
  decisive test at greater depths has not been run [Marr:A].
- **E03-11 (C; includes a subsymbolic success).** *Associative account (target):*
  centre-embedded order is a by-product of paired associations and memory limits
  [@rey2012centreembedded; @rey2023associative]. *Refutation:* humans, two of three
  monkeys and the crows transferred the order "without prior exposure to the stimuli
  used" [@ferrigno2020recursive; @liao2022recursive], and Poletiek et al. doubt that the
  baboon pattern bears on syntax at all [@poletiek2016baboons]. *Subsymbolic success:*
  recurrent networks pass the bracket task at the trained depth without a recursive
  mechanism (preprint) [@lakretz2021recursive]. The symbolic camp's authors use this to
  argue that the task does not diagnose recursion, and the networks fail at deeper
  embedding. *Continuity response:* crows held the order at a trained depth of three
  pairs, and a pooled re-analysis finds graded hierarchical reasoning across species
  [@liao2022recursive; @dedhe2026flexibility]. *Status:* unresolved until animals are
  tested far beyond the trained depth [Marr:A].
- **E03-14 (C).** Nested isochrony in orangutans [@lameira2024recursive;
  @degregorio2025thirdorder] and a preprint grammar inference [@nitschke2026supraregular]
  are read as recursion. The long-call authors argue that rhythms unrelated by low
  multiples exclude parallel non-hierarchical procedures [@lameira2024recursive].
  *Response (inferred; no published reply found):* two or three strata are a bounded
  depth, nested timing without composition of meaning is self-similar rhythm, not
  Merge, and a grammar-class inference must first exclude bounded-memory regular
  grammars [Marr:C/A].
- **E03-15 (counter-evidence, B).** A direct, weaker arcuate connection in chimpanzees
  [@becker2025long] makes the tract difference reported earlier [@rilling2008evolution]
  quantitative. It bears on Berwick and Chomsky's own implementation proposal, which
  locates the "rewiring" in completing a dorsal-ventral tract "ring" to BA 44 and says the
  ring is incomplete in chimpanzees [@berwick2016why], and the study's first author argues
  against saltatory emergence and for a more continuous evolution of Merge
  [@becker2026arcuate]. *Response:* no reply by Berwick or Chomsky was found; the finding
  is consistent with a computational innovation rather than a new tract, and with the
  book's small-change mechanism (an inference of the notes), but it removes a supporting
  argument for a saltational origin; the "no half-Merge" exchange addresses the step from
  graded substrate to graded operation, not the anatomy [@berwick2019all;
  @martins2019language] [Marr:I].
- **E03-16 (B; includes a subsymbolic success).** Convolutional networks and vision
  transformers trained on very large image sets predict human quadrilateral data better
  than the symbolic model on two tasks [@pajot2026neural], so a network fit no longer
  marks a non-symbolic code in either direction. *What survives:* the networks fall short
  on geometric drawings, and the diagnostics that do not rest on model comparison, the
  tactile effect in congenitally blind adults [@adriano2025sensitivity] and additive
  description-length laws for composed shapes [@sablemeyer2022language], still favour a
  compositional format [Marr:A].
- **E03-17 (C).** The crow effect [@schmidbauer2025crows] is, on the only model fit, a
  perceptual one (preprint) [@sablemeyer2025response]; no reply from the crow authors was
  located. Against the categorical uniqueness claim, baboons show a weak, time-dependent
  symbolic contribution [@sablemeyer2026comparing], and monkeys' "symbolic" weights are
  graded and partly reflect rotation invariance [@li2026continuity]. *Response:*
  explicit training on the separate properties does not produce the effect in baboons
  (preprint) [@dighierobrecht2026testing]. *Status:* categorical uniqueness is contested;
  a graded human advantage in spontaneous compositional geometry stands [Marr:A].
- **E03-19 (counter-evidence, B).** Production overlap with aggression calls
  [@price2015vervets], affective production [@fischer2017meaning], the critique of the
  paradigm [@wheeler2012functionally] and the argument that "information" and "meaning"
  are circular imports from linguistics [@rendall2009animal]. *Response:* the semantic
  level is in listeners, as habituation transfer and search-image priming show (E03-18)
  [@cheney1988assessment; @suzuki2018alarm]; Cheney and Seyfarth themselves locate rich
  structure in listeners rather than signallers [@cheney2005constraints]; information as
  reduction of uncertainty is defended [@seyfarth2010central]; and the framework is
  defended [@townsend2013functionally; @scarantino2015contextually], with a reply to
  those defences [@wheeler2015blurred] [Marr:A].
- **E03-20 and E03-21 (B; interpretation contested).** Biolinguists hold that ordered
  concatenation is not hierarchical, meaning-determining syntax, that there is "no
  convincing evidence of syntax-determined meaning in nonhuman animals", and that
  core-Merge is not Merge [@bolhuis2018meaningful; @beckers2024evidence;
  @huybregts2024response]. Formal semanticists find most cases finite-state and
  conjunctive, and match even the tit case with a non-compositional pragmatic theory
  [@schlenker2016formala; @schlenker2023abcd; @schlenker2024minimal]. A further analysis
  notes that a combination may be a stored unit or two separate utterances, that no
  general part-to-whole rule has been identified across combinations, and that the few
  complex calls known limit arguments from systematicity
  [@klinedinst2025compositionality]. *Counter-response:* Suzuki and colleagues and
  Townsend and colleagues answer that the critics demand more than the standard
  definition of compositionality and that non-hierarchical, non-productive syntax is a
  legitimate comparandum [@suzuki2018call; @townsend2018compositionality;
  @suzuki2024commentary]; Bolhuis et al. replied [@bolhuis2018slings]. The symbolic
  camp's defensible position is not "no animal combines meanings" but "no animal
  combination is shown to be hierarchical, recursive or productive beyond two units"
  [Marr:C].
- **E03-22 (C).** Each case has a separate-utterance or implicature alternative
  [@schlenker2023abcd; @schlenker2024minimal]; the pre-2020 ape evidence was largely
  observational [@leroux2020call], and the one experimental source manipulation in
  chimpanzees is a preprint with six subjects [@lefur2026nontrivial]. *Response:* as for
  E03-20 and E03-21 [@townsend2018compositionality] [Marr:C/A].
- **E03-23 (C).** The bonobo pipeline inflates false positives, and a
  dependence-respecting permutation test is non-significant [@wartel2026structure]. No
  reply from Berthet et al. has been found [Marr:A].
- **E03-24 (C).** Negation combines with novel operands in macaques
  [@antoun2026processing], but baboons do not generalise cue-plus-sample rules beyond
  memorised combinations [@reboul2025testing]; neither tests embedding [Marr:A].
- **E03-25 and E03-26 (counter-evidence, B; target refuted).** Nim's production was
  prompted and unproductive [@terrace1979ape; @yang2013ontogeny]. *Response:*
  Savage-Rumbaugh's group shifted the evidential weight to comprehension and
  observational learning in another species, and reported ordering rules in Kanzi's
  production [@savagerumbaugh1987communication; @greenfield1990grammatical;
  @savagerumbaugh1993language]; no productivity test has been applied to that production,
  so the production critique stands for the one corpus tested. The instrumental
  "manding" reading of lexigram use [@seidenberg1987communication] is refuted for
  comprehension by correct responses to novel reversible requests
  [@savagerumbaugh1993language] [Marr:C/A].
- **E03-27 (C).** The hierarchy failure depends on Truswell's exclusion of 8 trials
  that the original authors scored, mostly as correct; on their figures the difference is
  not significant [@truswell2017dendrophobia]. Truswell himself reads the difference as
  one of degree. An item-level re-analysis of the full corpus has not been done [Marr:A].
- **E03-28 (B; contested description as target).** Schusterman and Gisiner reduce the
  comprehension to learned skills, including conditional sequential discrimination,
  while granting two phrase-structure rules [@schusterman1988artificial]; their account
  therefore disputes the linguistic description, not structure-based role assignment.
  *Refutation of the stronger reduction:* the dolphin Akeakamai extracted non-adjacent
  grammatical units from anomalous strings [@herman1993responses], the sea lion's own
  data show hierarchical conditional relations [@gisiner1992sequence], and Herman
  defended the syntactic reading [@herman1988language; @herman1989procrustean]: associative
  chains are limited in handling remote serial-order associations, and symmetry is "an
  inadequate if not an inappropriate test of reference"; his 1999 paper answers a
  different critic, Kako, not Schusterman and
  Gisiner [@herman1999dolphin]. His 1989 reply, read from its abstract only, grants that
  representational evidence "is lacking or weak for the sea lion Rocky"
  [@herman1989procrustean]; no record read shows the sea-lion researchers ranking the sea
  lion below the dolphin, and their 1988 abstract puts the two species on a par
  [@schusterman1988artificial]. *Later challenge:* Schusterman and Gisiner's 1997 chapter
  (verified as a work, text not read) is reported, by two chapters in edited volumes, to
  argue that complex associative learning (conditional rules, exclusion), not language
  adaptations, could explain the sea lions' performance [@schusterman1997pinnipeds;
  @cook2021mind; @schusterman2002cognitive]; the team's 2002 chapter credits "part of the
  performance" to such rules while still calling Rocky's position-based sign classes
  syntactic comprehension [@schusterman2002cognitive]. No reply by Herman to the 1997
  chapter was found. A 2021 review chapter concludes, against the associative reading,
  that responses to novel word orders suggest syntax-relevant abilities are widespread
  [@cook2021mind], and a 2020 review reads them as "akin to receptive syntax"
  [@bauer2020relevance]. Status: the sea-lion case is contested; the dolphin evidence
  carries the B [Marr:A]. Symmetric, unordered equivalence classes
  [@schusterman1998functional] cannot represent which object is theme and which goal (an
  inference of the notes, not a published exchange) [Marr:C]. The dolphins' role
  assignment by word order exceeds them [@herman1984comprehension] [Marr:A]. So does the
  sea lions' assignment of transported object and goal by sign order
  [@schusterman1988artificial], however explained, since an ordered conditional rule is
  not a symmetric class; but Herman ("lacking or weak") and the sea-lion researchers
  (conditional discrimination) both doubt that it rests on represented roles
  [@herman1989procrustean; @schusterman1989please] [Marr:A].
- **E03-29 (counter-evidence within a B row) and E03-30 (C).** Novelty preference and
  reward may explain exclusion-based selection [@markman2004word], a terrier passed
  exclusion but failed true mapping [@griebel2012vocabulary], and one dog failed untrained
  combinations of trained terms [@ramos2012twoitem]. Same-object role reversal is reported
  only for Chaser, by her trainer, from a text not checked [@pilley2013border].
  *Response:* Fischer et al. replied [@fischer2004pluralistic], and later work shows
  social and overheard label learning, functional extension and an N400-like effect
  [@fugazza2021rapid; @dror2026dogs; @fugazza2025dogs; @boros2024neural]. Reference in
  gifted dogs is supported; fast mapping by exclusion is not, and role binding rests on
  one dog [Marr:A].
- **E03-32 (A; target and format challenge).** An equivalence-class account
  [@schusterman1998functional] cannot produce the between- versus within-family asymmetry
  [@bergman2003hierarchical], because the reversed individuals belong to the same classes
  and differ only in ordered position (the notes' inference; no published exchange was
  found). Camp's challenge concerns format, not existence: the data establish
  role-sensitive structure, not that it is language-like [@camp2009language]. The rating
  covers role binding (RF); the two-level classification is a single study and is not
  counted as hierarchical composition [Marr:A].

### Strongest in this domain

- **E03-32, role-swap and rank-reversal playbacks** [@cheney1995responses;
  @slocombe2010chimpanzees; @massen2014ravens; @bergman2003hierarchical] [Marr:A]. Three
  laboratories and three taxa show, without training, that the response depends on which
  known individual fills which ordered role. The baboon control keeps the anomalous call
  pair and changes only its context, and the chimpanzee violations were the less salient
  sequences, so call familiarity, pair novelty and acoustic salience are excluded.
- **E03-18, referential content of single calls in listeners** [@cheney1988assessment;
  @zuberbuhler1999conceptual; @suzuki2018alarm; @suzuki2020other] [Marr:A]. Habituation
  transfer by referent rather than acoustics in two primate species, and a call-evoked
  search image in two bird species, from two independent research groups, exclude
  acoustic generalisation and general arousal.
- **E03-01, formal diagnostics for hierarchy** [@jager2012formal;
  @corballis2007recursion] [Marr:C]. Independent formal results show that counting and
  subregular mechanisms suffice for the classic AGL patterns. This is a methodological
  constraint rather than evidence for symbols: it decides how every AGL result in the
  domain must be read.
- **E03-28, reversible relational instructions in marine mammals**
  [@herman1984comprehension; @herman1993responses; @gisiner1992sequence] [Marr:A]. It is
  rated B, but it is the most direct test of role–filler independence over arbitrary
  symbols: the same object names fill different roles under two grammars in two
  dolphins, a sea lion in a second laboratory learns relational instructions (a case its
  own investigators later read associatively and for which Herman granted that
  representational evidence is "lacking or weak" [@schusterman2002cognitive;
  @herman1989procrustean]), and anomaly probes exclude memorised strings. It falls short
  of A because the same-object reversal is documented with results in one laboratory
  only (the sea-lion laboratory ran reversals but reported no accuracy for them in the
  sources read [@schusterman1988artificial]), the parsing evidence comes from one dolphin,
  and no embedding was tested.
- **E03-10, centre-embedded bracket sequences with transfer**
  [@ferrigno2020recursive; @liao2022recursive; @dedhe2026flexibility] [Marr:A]. It is
  rated B, but two laboratories and three kinds of subject show transfer of the abstract
  order to novel items, which excludes associative chaining; recursion beyond the trained
  depth remains untested.

### Audit log

- Front matter: status draft to reviewed; method records the audit. All 33 rows checked;
  no rows added or removed; letter ratings unchanged (A 3, B 19, C 11) after each was
  argued against the rubric. A reading note on what Strength rates was added after the
  introduction, and the introduction's Marr tags were split by claim (arcuate anatomy is
  [Marr:I]; "supra-regular" softened to the trained lengths and depths).
- Spot-checks against source abstracts (OpenAlex, Crossref, PubMed): cheney1995responses,
  bergman2003hierarchical, slocombe2010chimpanzees, massen2014ravens, seyfarth1980monkey,
  cheney1988assessment, zuberbuhler1999conceptual, suzuki2018alarm, herman1993responses,
  gisiner1992sequence, herman2010laboratory, ferrigno2020recursive, liao2022recursive,
  jiang2018production, malassis2020baboons, gentner2006recursive, vanheijningen2009simple,
  hochmann2008humans, abe2011songbirds, beckers2017animals, stobbe2012visual,
  spierings2016budgerigars, watson2020nonadjacent, zhang2022working, lameira2024recursive,
  becker2025long, adriano2025sensitivity, pajot2026neural, sablemeyer2026comparing,
  sablemeyer2025response, li2026continuity, dighierobrecht2026testing, wartel2026structure,
  suzuki2022experimental, reboul2025testing, pepperberg1992proficient, kaminski2004word,
  ramos2012twoitem, truswell2017dendrophobia, savagerumbaugh1993language,
  wilson2024humans, brocard2024universal, wilson2022evolutionary. Author lists checked
  for replication independence (zuberbuhler1999conceptual shares Cheney and Seyfarth;
  wilson2024humans and brocard2024universal share four authors; slocombe2010chimpanzees
  and massen2014ravens are from separate laboratories).
- E03-01 (A kept): Strength now stated to rate the formal results; the diagnostics are
  marked as proposals, with Ojima and Okanoya's and Lobina's and Watumull et al.'s
  objections; lobina2011recursion and watumull2014recursion added to the row.
- E03-02 (C kept): Status records the unreplicated tamarin result and the Hauser
  laboratory's tamarin paradigm, while stating that the paper is not retracted or named in
  the 2012 findings (consistent with E02 and E04); the contested bullet says why the row is
  C.
- E03-03 (C kept): Result and What-it-shows corrected against the van Heijningen abstract:
  the eighth zebra finch used abstract structural cues (simpler than recursion); "learn to
  classify by matched counts" softened to "counting suffices", since counting was shown
  sufficient, not shown to be used.
- E03-05 (B kept): "most" birds generalised at first and the rule is "above the
  finite-state level" (Stobbe abstract).
- E03-07 (B kept): adjacent dependencies were tested in non-humans only (Watson abstract);
  Status notes the contested syntactic reading.
- E03-09 (B kept): "produce sequences that require a supra-regular grammar" was inflated;
  at the lengths tested (at most five or six items) a finite-state device or bounded
  memory suffices, so the row now says the unbounded set needs a stack and the data do
  not establish one. Status notes the shared co-author (Dehaene) across the two
  laboratories.
- E03-10 (B kept): Status notes one protocol in two laboratories and the pooled
  re-analysis's shared authors.
- E03-11 (C kept): Rey and Fagot quotation completed from the verified abstract
  ("certainly compatible with" recursion).
- E03-12 (B kept): noted that the human-format evidence is model fit; Status qualified.
- E03-13 (B kept): noted that the species difference rests on a null result in monkeys.
- E03-14 (C kept): added the long-call authors' own argument against non-hierarchical
  procedures (low-multiple ratios; Lameira abstract), stated that Strength rates the
  recursion claim and that two or three strata are a bounded depth; Status "single study"
  qualified (one group, follow-up and preprint).
- E03-16 (B kept): "discretises and composes" restated as the best description on the
  evidence that does not rest on network comparison.
- E03-17 (C kept): added that preschoolers' symbolic weights also rose with rotation
  (verification record for li2026continuity); the training result marked as a preprint.
- E03-18 (A kept): replication is across species within the habituation paradigm (the
  Diana monkey study shares Cheney and Seyfarth) and across species and groups for the
  search image; Status says so.
- E03-19 (B kept): added the information-versus-influence exchange
  [@rendall2009animal; @seyfarth2010central], which note 17 treats as part of the
  debate, with the caveat that both are summarised from secondary statements; the
  contested bullet adds cheney2005constraints.
- E03-20 and E03-21 (B kept): Status qualified to one field group and one laboratory;
  E03-21 states which claim Strength rates and that the species' search-image test used
  the snake call, not the ABC or D calls; klinedinst2025compositionality added to the
  contested bullet.
- E03-25 (B kept): generalisation from Nim to "ape sign production" restricted to the one
  corpus tested quantitatively; Kanzi's reported production ordering rules added as an
  untested counterpoint (greenfield1990grammatical).
- E03-26 (B kept): the authors' "word recursion" flagged as not read as embedding; Status
  names the sample (one bonobo, one child).
- E03-28 (B kept): the drafter's reason for B (the conditional-discrimination reading)
  was replaced. Schusterman and Gisiner grant two phrase-structure rules, so they dispute
  the linguistic description, not role assignment (verification record). B now rests on
  three points: same-object reversals are documented in one laboratory only, the
  parsing evidence comes from one dolphin, and no study tested embedding or replicated
  the paradigm after 2010.
- E03-29: Marr A to A/I, because the row uses ERP data with a stated linking inference.
- E03-30 (C kept): the claim that Chaser's role reversals were "not checked" was outdated.
  The verification record for pilley2013border confirms, from the abstract, reversals of
  the two objects' positions with familiar, novel and out-of-sight objects. Row rewritten:
  role binding is reported in one dog by her trainer, and the full text was not checked.
- E03-31 (B kept): figures confirmed by the verification record for
  pepperberg1987acquisition; Status names the single subject.
- E03-32 (A kept): Criteria RF, H to RF. The two-level rank-by-kinship classification is
  a single study and a category hierarchy, not hierarchical composition, and coding H at
  A would overstate animal evidence for H. What-it-shows now names the controls (the same
  anomalous pair in test and control; lower salience of the chimpanzee violations).
  Status qualified.
- E03-33 (B kept): Marr A to C, because gaze and choice data establish what is tracked,
  not the format; added that no same-individual role swap is reported; Status qualified
  (two tasks, one group).
- Contested list: added a bullet for E03-09 and E03-10 (bounded lengths and depths);
  updated the E03-02, E03-03/04, E03-14, E03-19, E03-20/21, E03-25/26, E03-28,
  E03-29/30 and E03-32 bullets to match the rows. Strongest list: same five rows, with
  justifications rewritten (E03-01 marked as a methodological constraint; E03-28's reasons
  for B updated).
- Keys: every key in the file was checked against bibliography/references.bib; all are
  `verified` or `corrected` (becker2025long, dedhe2026flexibility and wilson2024humans are
  `corrected`).
- 2026-12-07 honesty and verification pass, R49 (check confirmed; source added): E03-15
  now states, with page references to Why Only Us (pp. 159-164), that Berwick and
  Chomsky's proposed "rewiring" completes a dorsal-ventral tract "ring" they say is
  incomplete in chimpanzees, so the tract finding bears on that clause; adds Becker's 2026
  opinion article naming the book (becker2026arcuate) with its limits, that no Berwick or
  Chomsky reply was found, and that the "no half-Merge" exchange concerns the operation,
  not the anatomy (Strength B and status kept); contested entry aligned.
- 2026-12-07 pass, R29 (consistency): the duplicate key berwick2016only replaced by the
  canonical berwick2016why in the introduction.
- 2026-12-07 pass, R46 (check corrected and confirmed): E03-28 attributes the five-word
  figure to Herman's 2010 review rather than the unread 1984 text, cites the sea lion's
  name to cook2021mind, and adds the sea-lion researchers' later (1997) associative-
  learning reading and the reported consensus, both second-hand via cook2021mind, with
  Herman's replies and that review's own conclusion as the response (Strength B kept);
  contested entry aligned.
- 2026-12-07 round 2, S07 (source added): E03-28 cites Schusterman and Gisiner's 1997
  chapter directly (schusterman1997pinnipeds, verified as a work, text not read; content
  reported by cook2021mind and schusterman2002cognitive), the 1989 parsimony argument
  (schusterman1989please), the team's 2002 chapter (part of the performance credited to
  conditional and exclusion rules; position-based sign classes still called syntactic
  comprehension; four- to five-sign accuracy below 50%), Herman's 1989 reply with its
  concession that the sea-lion evidence is "lacking or weak" (herman1989procrustean) and
  bauer2020relevance's "akin to receptive syntax"; states that no Herman reply to the 1997
  chapter was found; Status now marks the sea-lion case contested (Strength B kept, carried
  by the dolphin data); contested entry and strongest-list entry aligned.
- 2026-12-07 round 2, S07: the E03-28 contested entry no longer cites herman1999dolphin as
  an answer to Schusterman and Gisiner (it answers Kako); Herman's response is cited to
  herman1988language and herman1989procrustean.
- 2026-12-07 round 2, S13 (consistency resolved): E03-09 states that the macaques were
  trained on mirror lengths 2 and 3 only, transferred above chance to untrained length 4
  (5 in one monkey) before any length-4 training, and that the 10,000 to 25,000 trials
  before about 60% correct on length 4 are of unspecified scope (length-4 training, about
  10,000 trials per monkey, came after the tests); contested entry adds the
  one-item-beyond-training point (Strength B and status kept).
- 2026-12-07 round 2, checker: E03-28, its contested entry and the Strongest entry now
  quote Herman's reply as the note records it (associative chains are "limited in their
  ability to handle" serial order involving "remote associations among links in the
  chain"; representational evidence for the earlier case is "lacking or weak") rather than
  a stronger paraphrase (Strength and status kept).
- 2026-12-07 round 3, T12 (check corrected): the E03-28 rationale said the sea-lion work
  reports "not same-object reversals in the sources checked". Schusterman and Gisiner's
  1988 abstract (re-read; record extended) states that sign order assigned the
  transported object and the goal and lists reversals of the two items on successive
  trials among the variables affecting memory for the goal, with no accuracy reported.
  The rationale now says so, adds Rocky's above-chance but below-50% accuracy on four- to
  five-sign relational instructions, and states the sea-lion leg as order-dependent
  behaviour whose representational reading is contested. The Strongest entry now says
  that same-object reversals are documented with results in one laboratory only. Strength
  B and status kept.
- 2026-12-07 round 3, T12: the E03-28 contested entry now tags the equivalence-class
  point (symmetric classes cannot represent theme versus goal; the notes' inference)
  [Marr:C] and adds that the dolphins' role assignment and, however explained, the sea
  lions' order-based assignment exceed such classes, while Herman and the sea-lion
  researchers both doubt represented roles for the sea lion [Marr:A].
- 2026-12-07 round 3, T12 and T09: the E03-28 row and contested entry mark the 2021 and
  2002 sources as chapters in edited volumes whose peer review is not established, and
  Herman's 1989 concession as read from the abstract only. The contested entry adds that
  no record shows the sea-lion researchers ranking the sea lion below the dolphin, since
  their 1988 abstract puts the two species on a par. Strength B and status kept.
- 2026-12-07 round 3, adversarial check: the E03-28 contested entry paraphrased Herman's
  1989 abstract as "symmetry is not a test of reference"; the abstract says "an
  inadequate if not an inappropriate test of reference" (herman1989procrustean record),
  and the entry now quotes it. "since their 1988 abstract puts the two species on a par"
  no longer presents the 1988 abstract as the reason no ranking was found; the sentence
  now reads "no record read shows ... and their 1988 abstract puts the two species on a
  par". Checked, no change: the E03-28 row and Strongest entry match the
  schusterman1988artificial, schusterman2002cognitive, herman1989procrustean,
  cook2021mind and gisiner1992sequence records; Strength B and status kept. The
  assembled matrix carries the paraphrase too and needs the same change at sync.
- 2026-12-07 round 3, sync stage: the assembled `bibliography/evidence_matrix.md` now carries E03-28's Result and "What it shows" cells and the Strongest list as they stand here; its shortened E03-28 to E03-32 contested entry quotes "an inadequate if not an inappropriate test of reference", marks Herman's concession as read from the abstract only, adds that no record read shows the sea-lion researchers ranking the sea lion below the dolphin, marks the 2002 and 2021 sources as edited-volume chapters, and gives the theme-versus-goal point as the notes' inference [Marr:C] with the order-based assignment and the doubts of both parties.
- 2026-12-08, editorial sync (E13, LLM-assisted): E03-10's Result cell no longer says the crows "produced mostly centre-embedded sequences" at three pairs; it now says that, after training on three-pair lists, centre-embedded sequences were the most frequent classified response on novel three-pair combinations (about 43% of completed sequences, far above a chance level under 1%, 6 of 720 orders; about 1% crossed; none tail-embedded), and that the authors "shied away" from testing deeper nesting (liao2022recursive, PMC9629703, Results, experiment 3, as checked in Chapter 06's editorial pass). Strength B and Status unchanged; copied to the assembled matrix.
