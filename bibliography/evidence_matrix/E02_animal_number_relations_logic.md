---
title: "Evidence matrix, E02: Number, abstract relations and logical inference in non-human animals"
status: reviewed
date: 2026-12-07
sources: ["04", "16", "17", "19"]
method: "LLM-assisted, see workflows/evidence.js; LLM-assisted adversarial audit"
---

## E02. Number, abstract relations and logical inference in non-human animals

This domain asks whether non-human animals compute over discrete, variable-like
primitives when they handle number, relations and inference, or only over analog
magnitudes and task-bound associations. Its firmest contributions are implementational
and algorithmic. Primate and corvid forebrains, which evolved independently, contain
abstract number codes and rule codes that abstract over the stimuli and cues they apply
to, and number-tuned neurons are present in animals never trained on number
[Marr:I/A]. Units with similar number tuning also emerge in visual networks never trained
on number, so tuning alone does not show a dedicated number variable; the convergence of
the code across presentation format and modality carries more of the weight [Marr:I/A].
In rhesus monkeys, transitive inference rests on a representation of implied list order
that defeats value-transfer accounts [Marr:A]. The rest of the domain sets limits. The
dominant number format is analog (ratio-dependent), not an integer code, from insects
and fish to primates [Marr:A]. Relational and logical competences are general within a
domain or trained task but rarely transfer across tasks or domains. The strongest claims
of discrete labels, bidirectional signs and exclusive disjunction rest on single trained
subjects or are contested [Marr:C/A]. Geometric-regularity evidence for a human–animal
gap is treated in domain E03 (E03-16, E03-17).

| Paradigm | Citation(s) | Population or system | Manipulation | Result | What it shows about symbols | Criteria | Marr | Strength | Status |
|---|---|---|---|---|---|---|---|---|---|
| E02-01. Number versus duration psychophysics (shared accumulator) | [@meck1983mode; @platt1971localization; @gallistel2000nonverbal] | Rats | Bisection on the number of auditory cycles versus signal duration; methamphetamine; auditory-to-cutaneous transfer. Earlier: a required number of presses on one lever before switching, with a premature switch resetting the count | Equal ratio sensitivity for number and duration; methamphetamine shifted both functions leftward by about 10%; similar cross-modal transfer; one count corresponds to about 200 ms. In the earlier study run lengths shifted with the required number, but number was not shown to control the runs independently of elapsed time [corrected by verifier] | A single accumulator, running in "counting" or "timing" mode, generates magnitudes for number and time. Gallistel and Gelman build on such data: the vehicles of animal arithmetic are real-valued magnitudes with scalar variability, and integers are derivative. The manipulations (shared drug shift, shared ratio law) identify a shared mechanism, so the claim is algorithmic. The format is analog: these magnitudes meet a functional criterion for symbols because they enter arithmetic, but on Beck's argument they fail the Generality Constraint [@beck2012generality] | D, V | A | B | single study |
| E02-02. Ordinal rule and approximate addition over numerosities | [@brannon1998ordering; @cantlon2006shared; @cantlon2007basic; @flombaum2005rhesus] | Rhesus macaques (2 in the 1998 study); human adults tested nonverbally (college students in the addition study) | Train ascending order on 1 to 4 with size, shape and colour varied; test unrewarded novel pairs from 5 to 9, then values up to 30. Add two sets shown one after the other and choose the array matching the sum. Spontaneous addition of large numbers with continuous extent dissociated (Hauser-lab paper) | Novel numerosities ordered correctly without reward; in monkeys and humans alike, accuracy and latency were governed by the ratio of the two values; monkeys chose the approximate sum, with the same ratio-dependent errors as humans; spontaneous addition tracked number rather than continuous extent and was limited by ratio | An ordinal relation and an addition operation apply to values outside the training set. Linking inference (C to A): the ratio (Weber) signature of the errors identifies an analog-magnitude format for the computed order and sum, not a successor-based integer code | V, S, D | C/A | B | replicated with caveats |
| E02-03. Pigeon subtraction and the scale of the magnitude code | [@brannon2001numerical; @dehaene2001subtracting; @gallistel2001response; @nieder2003coding; @ditz2015neurons] | Pigeons; neural comparison in rhesus macaques and crows | Compare a constant number with the number remaining after a subtraction; the linear and logarithmic scales predict different outcomes | Data fit a linear subjective scale with scalar variability. Dehaene disputes that the subtraction data decide between a linear and a logarithmic scale [corrected by verifier], and the authors reply. Neural tuning in monkeys and crows is log-compressed | Magnitudes behave as arithmetic operands, but the scale of the code is unresolved | D | A | C | contested |
| E02-04. Symbol addition with arbitrary tokens | [@livingstone2014symbol] | Rhesus macaques | 26 arbitrary symbols paired with 0 to 25 drops of juice; choose between symbol pairs by their summed value; test on a novel symbol set | Monkeys combined the values of symbol pairs and transferred to the new symbol set; the scaling of combined values was neither linear nor logarithmic but relative and shifting | Learned arbitrary tokens serve as operands; the monkeys did not memorise each combination. Linking inference: transfer to a new symbol set shows that the computation is over token values (C), and the relative, shifting scaling characterises the value code (A) | V, S, D | C/A | B | single study |
| E02-05. Numeral and number-word training in apes and a parrot | [@matsuzawa1985use; @biro2001use; @boysen1989numerical; @pepperberg2005number; @pepperberg2006grey; @pepperberg2012grey; @pepperberg2012further] | Chimpanzees Ai and Sheba; Grey parrot Alex (n = 1 each) | Ai labels set sizes with Arabic numerals, later with ordinal use and a zero symbol. Sheba is tested on summing numerals placed at locations without training on combination. Alex is asked "What colour [number]?" about subsets of heterogeneous arrays, then taught only the labels for numerals 7 and 8 and their order relative to 6 | Ai labelled set sizes with numerals. Sheba summed numerals without training. Alex was above 80% correct, unaffected by mass or contour, used "none" for an absent quantity, and inferred the labels for sets of seven and eight | Trained animals map discrete arbitrary labels onto cardinal values, and Sheba and Alex extend them without training. Pepperberg and Carey read Alex as constructing cardinal meaning from ordinal position on a count list. This is the only case found in which a label in an ordered list is used to compute a new cardinal value. Exact successor induction is untested. Linking inference: the discrete label format is the algorithmic claim (A); the untrained inference shows what is computed (C) | D, V, S | C/A | B | replicated with caveats |
| E02-06. Spontaneous number bias over surface area | [@ferrigno2017universal] | US adults and children; three rhesus macaques; numerate and innumerate Tsimane' adults | Categorisation of dot sets that could be sorted by number alone, surface area alone or both, with probe trials that dissociate number from area | All groups were biased to sort by number; the bias was stronger in humans than in the monkeys and grew with mathematical experience in the US and Tsimane' groups | Number is a dimension the system spontaneously extracts, in a primate without numerals. It is not a by-product of continuous magnitude. Symbolic numeracy amplifies this bias but does not create it. The primate claim rests on three monkeys | D | C | B | single study |
| E02-07. Small-set (object-tracking) versus ratio signature | [@hauser2000spontaneous; @hauser2003spontaneous; @barner2008evidence; @agrillo2012evidence; @rugani2008discrimination; @rugani2009arithmetic; @cantlon2006shared; @hanus2007discrete; @barnard2013inherently; @cacchione2014phylogenetic; @rugani2014small] | More than 200 semi-free-ranging rhesus macaques; guppies and undergraduates; domestic chicks (3 to 4 days); great apes; experiment-naive olive baboons | Food placed one item at a time into two opaque containers (1 vs 2 up to 4 vs 8); looking-time addition tests; trained discrimination with spatial distribution, contour length and area equated; the same ratios tested within and beyond 1 to 4 | Rhesus chose more for 1 vs 2, 2 vs 3, 3 vs 4 and 3 vs 5 but failed 4 vs 5, 4 vs 6, 4 vs 8 and 3 vs 8. In looking-time tests they succeeded with 1+1 and 2+1 and failed with 2+1+1 and 1+1+1 [corrected by verifier]. Under conditions designed to elicit neither approximate-magnitude nor one-to-one comparison, rhesus chose 1 vs 2 and 1 vs 5 but not 2 vs 3, 2 vs 4 or 2 vs 5, which Barner and colleagues read as a non-linguistic singular–plural distinction. Guppies and humans were ratio-independent for 1 to 4 and ratio-dependent beyond. Chicks discriminated 1 vs 2 and 2 vs 3 but not 3 vs 4, 4 vs 5 or 4 vs 6, and tracked one-by-one transfers between screens. Against this, trained rhesus, great apes and naive baboons are ratio-dependent through the small range, apes show no object-file signature, and chicks under another procedure discriminate 4 vs 6 and 4 vs 8 | If the signature holds, it shows a discrete, capacity-limited (about 3 to 4) format for tracking individuals, distinct from analog magnitude. The format is identified by a failure at a fixed set size rather than at a fixed ratio. The signature depends on the task, and its primate evidence rests largely on one laboratory's paradigm | D | A | C | contested |
| E02-08. The empty set as a numerical value | [@merritt2009empty; @ramirezcardenas2016neuronal; @kirschhock2021behavioral; @nieder2016representing] | Rhesus macaques (behaviour; ventral intraparietal area (VIP) and PFC neurons); crows (behaviour; NCL neurons) | Empty-set probes, not differentially reinforced, in matching and ordering tasks; empty sets versus 1 to 4 items during single-unit recording | Empty sets were ordered below one, with distance effects. VIP neurons treated the empty set as a category distinct from countable numerosities; PFC neurons placed it next to one, with distance and size effects. Crow NCL neurons tuned to zero showed the same distance effects | The empty set is placed on the magnitude continuum; Nieder frames this as a precursor of the zero concept. The value is graded, not a discrete symbol for zero. Linking inference: neurons whose tuning to "none" shows distance effects (I) implement the placement of the empty set on the continuum seen in behaviour (A) | D | A/I | B | replicated with caveats |
| E02-09. Honeybee numerosity: zero, arithmetic and sign–number matching | [@howard2018numerical; @howard2019numerical; @howard2019symbolic; @shaki2020nothing; @howard2020reply; @maboudi2021nonnumerical; @maboudi2020bumblebees; @skorupski2018counting; @zanon2026stimuli] | Honeybees; bumblebees (scanning study); a visual-filter network model | Greater-than or less-than training with 1 to 6 elements, then an empty-set test; blue as a cue for "add one", yellow for "subtract one"; two signs matched to the numerosities two and three, then the reverse mapping; re-analyses for continuous cues; videography of inspection | The empty set was placed below one, and novel arithmetic problems were solved above chance. Sign–number matching was learned and transferred to new element types, but the bees failed to reverse the mapping. The authors conclude that the association was task-specific, yet that an insect brain can meet the basic requirement for symbolic numerical representation [corrected by verifier]. In a typical design bees learned continuous cues instead of number, and a network of visual filters with a simple associative rule learned the task from those cues. Bumblebees enumerate by scanning items one at a time. A later analysis that uses the spatial frequencies bees see reports processing of numerosity. No independent laboratory has replicated the zero result | If number survives cue control, colour cues work as operators. The failed reversal marks a task-bound, one-directional label, not a symbol. Linking inference: the scanning data identify a sequential enumeration algorithm (A), which is itself one-to-one tagging and so would change, not remove, the numerical computation | D, V, RF | C/A | C | contested |
| E02-10. Number–space mapping before culture | [@rugani2015number; @rugani2015response; @rugani2020numerical; @drucker2014rhesus; @harshaw2015comment; @mangalam2015comment; @nunez2017ancestral] | Domestic chicks, 3 days old; rhesus macaques | Familiarisation with 5 elements, then a choice between 2 and 8; familiarisation with 20, then 8. In a later study each chick's lateral bias was measured and controlled | Small numbers were associated with the left and large with the right, relative to the familiarised number (8 went left after familiarisation with 20). In the later study numerical magnitude, not individual bias, explained left choices. Rhesus also map number onto space. Critics argue that the analysis assumed no bias between identical stimuli and that the design had loopholes. Núñez and Fias argue that the data show no numerosity-to-space mapping at all and that lateralised processing explains them [corrected by verifier] | If the controls for bias hold, number is mapped onto space relative to a reference value before any cultural experience | D | C | C | contested |
| E02-11. A planned number of actions in crows | [@liao2024crows; @kirschhock2022number] | Crows | Arbitrary cues associated with the numbers 1 to 4, each calling for that many vocalisations; in a separate task, single-unit recording while a perceived number was translated into a matching number of pecks | Crows flexibly produced one to four calls, and the acoustics of the first call predicted the total. In the peck task, sensorimotor neurons tuned to number signalled the impending number of pecks, and population activity predicted whether the crows planned too few or too many | A number variable is fixed before a discrete sequence of actions is produced. Linking inference, within each study: first-call acoustics that predict the total show that the count is set before vocal production (A); in the peck task, number-tuned neurons whose population activity predicts planning errors (I) implement a planned-number variable (A). The neurons were not recorded during vocal counting, so the two results converge but are not one finding | D, V | A/I | B | single study |
| E02-12. Number neurons in primate parietal and prefrontal cortex | [@nieder2002representation; @nieder2003coding; @nieder2004parietofrontal; @nieder2006temporal; @roitman2007monotonic; @sawamura2002numerical; @nieder2009representation; @nieder2016neuronal; @gallistel2018finding] | Rhesus macaques: lateral PFC, fundus of the intraparietal sulcus, LIP, parietal neurons during self-generated actions | Delayed numerosity match with displays controlled for area, density and shape; sequential and simultaneous presentation; counts of self-generated actions | Neurons were tuned to a preferred numerosity whatever the displays looked like, with overlapping, log-compressed tuning curves that explain the distance and size effects. Number is coded in a parieto-frontal network for sequential and simultaneous items. LIP shows monotonic "summation" coding, and parietal neurons encode the number of self-generated actions | Abstract numerosity categories exist as neural variables in a brain without language. Linking inference: a bank of overlapping, ratio-scaled filters (I) implements a compressed analog magnitude code (A), so the variable is category-like but analog in precision. Units with similar tuning and Weber-law behaviour also emerge in visual networks never trained on number (E02-36), so the tuning shows an abstract number code but not, by itself, a dedicated number variable. Gallistel objects that tuned firing-rate codes do not explain how a number is written to memory and read back for later computation. He sketches a fixed-point code that he finds easier to imagine in cell-intrinsic molecules than in circuits [corrected by verifier] | D, M | I/A | A | established |
| E02-13. Format-independent, partly amodal and untrained number code in mammals and birds | [@nieder2012supramodal; @nieder2006temporal; @ditz2020formatdependent; @viswanathan2013neuronal; @wagener2018neurons; @kobylkov2022number; @ditz2015neurons; @nieder2021evolutionary; @nieder2025neuronal] | Rhesus macaques (PFC, VIP, intraparietal sulcus); carrion crows (NCL); young domestic chicks (caudal nidopallium) | Auditory pulses versus visual items in one session, in monkeys trained on both; sequential versus simultaneous formats; recordings in animals never trained on number (monkeys doing a colour-matching task, numerically naive crows, young chicks) | Groups of neurons encoded the number of auditory pulses, of visual items, or both, so only some were supramodal. In monkey parietal cortex and in crow NCL, distinct neurons encoded sequential and simultaneous numerosity during encoding, and a format-independent code emerged once the number had to be held in memory. A proportion of neurons showed numerosity tuning without numerical training in all three taxa; a 2025 commentary treats monkey ventral intraparietal neurons tuned before numerosity training as "initial evidence that learning is not required", and reports that discrimination training then increased and sharpened prefrontal, not intraparietal, tuning. The crow NCL, which evolved independently of the neocortex, has log-compressed number neurons resembling those of primate PFC | The number variable is abstracted from format at the memory stage and partly from modality, is not created by number training, and is realised in two independently evolved forebrain architectures; Nieder attributes the shared code to convergent evolution. Linking inference: invariant labelled lines (I) implement an amodal category variable with analog precision (A). Caveats behind the B: the format convergence is replicated in two species but by one laboratory; the supramodal result is a single study; and spontaneous tuning, replicated across two laboratories, does not by itself show a dedicated number variable, because units with similar tuning emerge in visual networks trained only for object recognition or not trained at all (E02-36). Those networks are visual only and do not show the cross-modal or cross-format convergence | D, S | I/A | B | replicated with caveats |
| E02-14. Sign–numerosity association neurons | [@diester2007semantic] | Rhesus macaques: PFC and intraparietal sulcus | Long training to associate visual shapes with numerosities | Many PFC neurons, but few parietal neurons, responded to the shapes according to their associated numerical value [corrected by verifier] | An arbitrary sign can come to carry numerical content in a brain without language. Linking inference: neurons that code a shape's associated value (I) implement a learned sign-to-number mapping (A). Reversal of the mapping and reuse across tasks were not tested | D | I/A | B | single study |
| E02-15. Abstract rule neurons | [@wallis2001single; @bongard2010basic; @veit2013abstract] | Rhesus macaques (PFC); crows (NCL) | Rules ("match" or "non-match"; "greater than" or "less than") cued independently of the sample stimuli; new pictures and new set sizes; in crows, rule cues in two modalities | Monkeys generalised to new pictures and set sizes. Rule coding was the most common selectivity: for the numerical rule, 90 of 484 randomly sampled PFC neurons (about 19%), with purely sensory and memory activity almost absent [corrected by verifier]. Crows switched between a "match" rule (peck the test picture identical to the sample) and a "nonmatch" rule (peck the different one), each cued by a visual or an auditory cue; 68 of 336 NCL neurons (20%) encoded the rule in the delay before the choice, regardless of sample images and cue modality, and rule coding was weaker on error trials, so it predicted the crows' decisions. No neuron signalling whether a test picture matched the sample is reported | The currently active operation is held as an explicit state, separate from its operands, in two independently evolved forebrains. This is a minimal form of operations over variables. Linking inference: neurons that track the rule regardless of stimulus and cue (I), and whose weakening on error trials ties them to behaviour, implement a rule variable distinct from the operand representations (A). Reuse of the rule representation outside the trained task family has not been shown. The crow rule neurons code which relation to act on, not whether two stimuli stand in it; no single-neuron sameness code in a bird or an insect was located | V, S | I/A | A | established |
| E02-16. Same/different and dual relational concepts in honeybees | [@giurfa2001concepts; @avarguesweber2012simultaneous; @avarguesweber2013conceptual; @giurfa2021learning; @guiraud2018highspeed; @cope2018abstract] | Honeybees; a network model constrained by mushroom-body anatomy | Delayed matching and non-matching to sample in a Y-maze, transferred to novel stimuli and from odour to colour; a spatial relation (above/below or left/right) learned together with a "difference" relation; high-speed video of inspection flights | Bees transferred the rules to novel stimuli and across modality, and chose novel stimuli that best matched the conjunction of two relations. The video study showed that bees can turn the above/below task into a simple discrimination by scanning only the bottom of the pattern, and many failed. The model learns sameness and difference without top-down control | If low-level strategies are excluded, an insect holds relational concepts. The model shows that a small comparison circuit is sufficient, not that bees use one, and its cross-modal transfer has not been shown | V, S | C | C | contested |
| E02-17. Relational imprinting in ducklings; pattern generalisation in chicks | [@martinho2016ducklings; @hupe2017comment; @langbein2017comment; @martinho2017response; @versace2017spontaneous] | Newly hatched mallard ducklings; young domestic chicks | Brief exposure to a pair of objects that are the same or different in shape or colour; later choice between novel pairs; no reinforcement | Ducklings preferred to follow novel pairs that instantiated the imprinted relation, and chicks spontaneously generalised abstract multimodal patterns to new elements. Critics argue that a more robust statistical analysis calls the conclusions into question, and that at the level of individuals the relational concept holds only for some stimulus sets. The original authors defend their analysis | If the effect is real, same/different relations are acquired without reinforcement. No independent replication was found | V, S | C | C | contested |
| E02-18. Spontaneous relational matching-to-sample in birds | [@smirnova2015crows; @obozova2015analogical; @smirnova2021crows] | Hooded crows; two orange-winged amazons | Training on identity matching-to-sample only; then relational test trials (sample AA, choose BB; sample CD, choose EF) | Both species performed relational matching spontaneously, without relational training; the crow study was the first report of spontaneous relational matching in a non-primate | Non-primates compute relations between relations without being trained on them. Two-item pairs give the smallest entropy difference between same and different displays, so the entropy account (E02-20) is weakest here, though not excluded; this is the result hardest for a strong discontinuity thesis. Both studies come from one research group, and the birds had extensive identity-matching training | V, H, S | C | B | replicated with caveats |
| E02-19. Relational matching and relational similarity in primates | [@premack1983codes; @thompson1997languagenaive; @thompson2000categorical; @fagot2011generalized; @christie2016sensitivity] | Language-trained chimpanzee (Sarah); chimpanzees with token training only; 29 symbol-naive Guinea baboons; chimpanzees and bonobos, and 3-year-old children | Analogy problems; conceptual matching-to-sample without differential reinforcement; two-by-two-item relational matching with novel exemplars; spatial mapping with and without competing object matches | Sarah solved analogy problems. Premack: language training enhanced abstract judgments but not spatial inference, and cannot instil an abstract code [corrected by verifier]. Token-trained chimpanzees matched relations between relations. Six of 29 baboons learned two-item relational matching, and five transferred it to novel exemplars. Without competing object matches, *Pan* and children used relational similarity, children more so; only children were strongly drawn to competing object matches, so apes' attention to objects does not explain the human–ape gap [corrected by verifier] | Relations between relations are not unique to humans, but in primates they usually follow token training or extensive training. Thompson and Oden argue that monkeys are "paleological" and that only apes and humans judge relations between relations | V, H, S | C | B | replicated with caveats |
| E02-20. Entropy and exemplar set size in same/different learning (counter-evidence) | [@young1997entropy; @fagot2001discriminating; @wasserman2010same; @hochmann2017children; @katz2002mechanisms; @katz2006same] | Pigeons; Guinea baboons and humans; rhesus macaques; children | Mixture arrays of 16 icons with graded entropy after same/different training; training sets growing from 8 to 128 items (rhesus) or 8 to 1,024 (pigeons); array versus two-item relational matching in children | Pigeon and baboon responding tracked the entropy of the display. Transfer to novel items rose from chance to complete in rhesus (8 to 128 items) and from 51% to 85% in pigeons (8 to 1,024). Children solved two-item matching later than array tasks and justified their choices with "same" and "different" | In array tasks same/different behaviour tracks a perceptual-variability statistic, not a relational symbol: the entropy manipulation identifies the controlling variable (A). Abstract-concept transfer grows with exemplar breadth, which Katz and Wright read as a quantitative, not qualitative, species difference. Children older than about four have an additional categorical relational route | V, S | A | B | replicated with caveats |
| E02-21. Abstract sequence rule (XYX) in rats | [@murphy2008rule; @corballis2009rats; @mondragon2009rats; @endress2009perceptual; @tencate2012revisiting] | Rats | Discriminate XYX from XXY and YXX sequences; transfer to sequences built from novel stimuli | The discrimination transferred to novel stimuli. Corballis argues that the rats may have matched only the first and last items; the reply holds that this concerns which rule was learned, not whether one was. The parallel cotton-top tamarin study [@hauser2002rule] is retracted and is not counted | A structural rule over sequence positions generalised to novel elements. Whether it is an algebraic rule over variables or a perceptual primitive for repetitions and sequence edges is unresolved | V, S | C | C | contested |
| E02-22. Five-term-series transitive inference | [@mcgonigle1977monkeys; @vonfersen1991transitive; @wynne1995reinforcement; @vasconcelos2008transitive; @tibbetts2019transitive] | Squirrel monkeys; pigeons; many vertebrates; *Polistes* paper wasps | Train the adjacent premise pairs (A>B, B>C, C>D, D>E); test the novel non-adjacent pair B vs D | B was chosen over D in every taxon tested. Von Fersen and colleagues themselves proposed reinforcement-based value transfer [corrected by verifier]. Vasconcelos's review concludes that reinforcement models are in the better empirical and theoretical position [corrected by verifier]. The wasp authors only hypothesise a link to social hierarchy, and their predicted species difference was not found [corrected by verifier] | The behaviour is established across taxa (hence the status). As evidence about the algorithm the bare paradigm is open to the value-transfer reading (hence the C): an ordered-list representation and end-anchored value transfer both predict B > D. The algorithm is settled for rhesus monkeys by E02-23 | I | C | C | established |
| E02-23. Transitive inference against associative value | [@gazes2012cognitive; @jensen2015implicit; @jensen2019reward] | Rhesus macaques (two laboratories); humans for comparison with the models | Measure item values independently and manipulate them; link two separately learned 7-item lists with a single pair; set reward magnitudes so that maximising expected reward conflicts with list order; compare a reward-prediction-error learner (Q-learning) with betasort, a model that represents each item's position on a continuum and updates every item's position on every trial | Choices did not track measured values, and large value manipulations affected only some pairings. A single linking pair joined the two lists into one 14-item order. Under reward–order conflict monkeys still learned the order-based choices, which model-free reinforcement algorithms cannot do. Q-learning failed critical test pairs that monkeys, humans and betasort passed | In rhesus monkeys a representation of implied list order drives transitive choice, not accumulated reward value. List linking is an operation on ordered structures that has no value-transfer analogue. The manipulations identify the algorithm. The order is coded as learned positions on a continuum, so the representation is ordinal-positional, not a discrete linked list. Scope: the rating applies to rhesus monkeys; in pigeons reinforcement accounts remain competitive (E02-22). Residual concession: very large value manipulations can control some pairings | I, V, S | A | A | established |
| E02-24. Social transitive inference and social ecology | [@pazymino2004pinyon; @grosenick2007fish; @bond2003social; @maclean2008social] | Pinyon jays; male cichlids (*Astatotilapia burtoni*); pinyon jays vs western scrub-jays; ring-tailed vs mongoose lemurs | Observation of a stranger interacting with known birds, or of fights between rivals, with no reinforced premises; transitive inference on arbitrary stimuli in more and less social species, with premises presented in random and then serial order | Jays inferred their own dominance relative to the stranger, the first controlled demonstration of social transitive inference [corrected by verifier]. Fish inferred the implied hierarchy and seem to use both spatial and featural representations. The more social species learned arbitrary series faster and more accurately, but in lemurs the difference disappeared after serial-order correction training [corrected by verifier] | Transitive inference occurs without reinforced premises, which rules out value transfer as the only route. Linking inference: observation-only designs exclude an algorithm based on reinforcement history. But Grosenick and colleagues conclude that animals probably use "multiple domain-specific representations", and social ecology predicts a predisposition to order items, not the ability to infer [corrected by verifier] | I | C/A | B | replicated with caveats |
| E02-25. Hippocampal dependence of transitive inference | [@dusek1997hippocampus] | Rats | Disconnection of the hippocampus from its cortical or subcortical pathway; four overlapping odour premise pairs; B vs D test | Premise pairs were learned normally, but the transitive B vs D judgment was impaired | The inference depends on a relational memory system that is dissociable from premise learning. Linking inference: because disconnection spared the separate premise discriminations but abolished the B vs D judgment (I), the inference needs an integrated representation of the order that is stored separately from the pairwise discriminations (A) | I | I/A | B | single study |
| E02-26. Inference by exclusion (two-cup and related tasks) | [@call2004inferences; @premack1994levels; @call2006inferences; @call2022avoid; @schloegl2009see; @pepperberg2013reasoning; @erdohegyi2007doglogic; @aust2008inferential] | 30 great apes of four species; four chimpanzees (Premack procedure); ravens and keas; Grey parrots; pet dogs; pigeons, dogs and humans | Only the empty cup is shown or shaken, with controls for attraction to noise and for learning of the auditory cue; two foods hidden and one seen being eaten; an arbitrary chip stands for the removed item; three-cup one-item tasks; social versus non-social reveals for dogs; computerised exclusion of a known negative | Apes chose the baited cup when only the empty cup was shown or shaken. In the Premack procedure only one of four chimpanzees chose the container still holding food [corrected by verifier]. Apes inferred which food remained hidden, but not when an arbitrary chip stood for it, and performance rose with age. Three-cup data argue against a simple "avoid the empty cup" rule. Ravens (more than keas) and parrots chose by exclusion. Dogs did so only when social and container-movement cues were absent. In the computerised test half the dogs, almost all the humans and none of the pigeons inferred by exclusion | Exclusion is widespread and in apes has causal content (the food causes the noise). It is restricted by cue and domain: it fails with arbitrary markers, social biases override it in dogs, and pigeons do not show it. Success with two cups does not require the disjunctive syllogism (E02-28) | I | C | B | replicated with caveats |
| E02-27. Disjunctive syllogism in a Grey parrot | [@pepperberg2019logical] | Grey parrot Griffin (n = 1); 5-year-olds for comparison | Three-cup and four-cup tasks (four cups, two items, one cup shown empty); controls for a learned "choose the cup next to the empty one" strategy | Griffin passed both tasks, outperforming 5-year-olds, and the controls excluded the adjacency strategy | A bird made choices consistent with the disjunctive syllogism. Linking inference: excluding the adjacency heuristic constrains the algorithm. Because "not A, so B" is valid for inclusive as well as exclusive "or", the result does not bear on exclusive disjunction; the converse ("A, so not B") and the reversed control trials that broke ape performance (E02-28) were not tested. It rests on one subject | I | C/A | B | single study |
| E02-28. Four-cup disjunctive syllogism in primates | [@mody2016emergence; @gautam2021young; @ferrigno2021reasoning; @gautam2021monkeys; @engelmann2023chimpanzees; @jones2025contrasting; @leahy2020acquisition] | Olive baboons; 16 chimpanzees (registered report); 24 zoo-housed apes of four species, then the 9 that passed plus 9 naive chimpanzees; children from 23 months to 5 years as benchmark | Four cups and two items, with one cup of a pair revealed empty (or baited); the converse test "A, so not B"; control trials that reverse the correct response | Children of 3 to 5 years pass the four-cup task, but 2.5-year-olds do not. Ferrigno and colleagues interpret the baboons' performance as reasoning through the full syllogism, but the baboons made "not A, so B" and not the converse, like children of 2.5 to 4 years. Chimpanzees were above chance with two cups but not three, chose the correct cup more often in four-cup test trials than in control trials, and the authors judge the results "most consistent with non-deductive accounts". The 24 apes as a group succeeded on the four-cup task but did better when the revealed cup was empty than when it was baited, and in the second experiment standard-trial performance broke down once reversed control trials were added [corrected by verifier] | The converse test separates exclusive from inclusive "or". Success on "not A, so B" without the converse is what an inclusive "or", or a representation that B is merely possible, predicts. The primate data therefore do not establish an exclusive-disjunction primitive. Linking inference: converse and reversed-control trials identify which representation of the alternatives is used (A) | I | C/A | C | contested |
| E02-29. Representing alternative possibilities in apes | [@redshaw2016children; @suddendorf2017preparatory; @engelmann2021chimpanzees; @engelmann2023chimpanzeesa; @jones2024chimpanzees; @redshaw2024can] | 90 children aged 2 to 4; 8 chimpanzees and orangutans; chimpanzees in later studies | An inverted-Y tube with two possible exits (first-trial covering of both); a socially determined version; protection of food against a competitor who could target either piece (preregistered); post-decision wagering after occluded versus visible baiting | First-trial covering of both exits rose linearly with age (none of the 2-year-olds, most of the 4-year-olds). No ape covered both on the first trial, and later passes looked like trial and error [corrected by verifier]. Chimpanzees protected both pieces more when a competitor could target either. They accepted a smaller certain reward more often after occluded baiting, and updated their choices when shown the unchosen cup's contents. A comment argues that leaner explanations remain | Whether apes represent mutually exclusive possibilities is unresolved. The positive results concern future possibilities and uncertainty, not counterfactual inference | I | C | C | contested |
| E02-30. Intervention versus observation in rats | [@blaisdell2006causal; @leising2008special; @dwyer2009causal] | Rats | A light trained as the common cause of a tone and of food; at test the tone is observed or produced by the rat's own lever press; a cue that directly preceded food served as control | Rats nose-poked less during a self-produced tone than during an observed one, with no such difference for the direct-cause cue [corrected by verifier]. Discounting occurred only for the rat's own actions and appeared on the first test trial. A replication found reciprocal lever pressing and food-well approach, and also reduced approach after lever-produced cues in the control conditions, which its authors attribute to response competition [corrected by verifier] | The rats may represent a produced event as cut from its usual cause, separately from an observed one. This stays unresolved until a design removes response competition | I | C | C | contested |
| E02-31. Trap-tube transfer (counter-evidence) | [@visalberghi1994lack; @limongelli1995comprehension; @seed2006investigating; @tebbich2007nontoolusing; @taylor2009new; @seed2009chimpanzees; @martinordas2008tubes; @povinelli2000folk; @machado2003you; @povinelli2020more] | 4 capuchins and 5 chimpanzees (original trap-tube studies); 8 rooks; 7 rooks that do not use tools; 6 New Caledonian crows; 8 chimpanzees; apes of four species | Trap tube with a distance-rule control; two-trap tube with transfer tests across stimulus changes and new apparatus; a trap problem without a tool; trap-tube versus trap-platform; a programme of chimpanzee tool tests contrasting observable and unobservable causal features | Of four capuchins, three were at chance and one reached 95% in the last six blocks by a distance-based rule [corrected by verifier]; two of five chimpanzees were above chance with a distance rule ruled out. Seven of 8 rooks solved the two-trap tube and all seven transferred across a stimulus change, but six of seven failed two further transfers (one female passed). Three of 7 rooks that do not use tools solved it, and none transferred. Three of 6 crows solved it, kept performing when arbitrary features were removed, failed a combined hole-and-trap version, and solved a trap-table. All 8 chimpanzees solved a tool-free version within 40 to 100 trials, but only one transferred, and adding a tool impaired performance. Apes showed no correlation or transfer between the trap-tube and trap-platform tasks. Povinelli's programme concluded that chimpanzees reason about observable features of tools, not unobservable causal properties; a behaviour-analytic review contested those inferences, and Povinelli and Henley hold that first-order perceptual relational reasoning suffices for chimpanzee successes | Competence with causal problems is acquired within an apparatus and rarely transfers to tasks that are structurally equivalent but look different. This supports restriction to the task over an abstract causal rule, with exceptions in single individuals | S, I | C | B | replicated with caveats |
| E02-32. Sequential and metatool problems in New Caledonian crows | [@taylor2007spontaneous; @taylor2010complex; @wimpenny2009cognitive; @gruber2019new] | New Caledonian crows (7 in the first metatool study and 7 in the random-order study) | Short tool needed to obtain a long tool needed to obtain food; stages experienced separately, then combined into a novel three-stage sequence; up to three tools in random order across six tasks; metatool problems whose stages are out of sight, with distractor apparatus and non-functional tools | In the first metatool study six of seven crows first tried to extract the long tool with the short one, and four obtained the meat on the first trial [corrected by verifier]. Crows with prior experience of each stage linked the stages into a novel sequence on the first trial, which the authors argue was not based on resurgence, chaining or conditional reinforcement [corrected by verifier]. In the random-order study performance suggested that several mechanisms can produce sequential tool use. Crows solved out-of-sight metatool problems and avoided distractors and non-functional tools | Within the tool domain crows have a hierarchical means–ends representation in which a tool can take another tool as its target. Linking inference: first-trial solutions of multi-stage problems whose stages are out of sight constrain the algorithm to one that represents sub-goals before acting. Success alone does not establish analogical reasoning | H | C/A | B | replicated with caveats |
| E02-33. Aesop's fable (water-displacement) tasks in corvids | [@bird2009rooks; @jelbert2014using; @logan2014modifications; @ghirlanda2017aesops; @hennefield2018metaanalytic] | 4 rooks; New Caledonian crows | Raise the water level in a tube by dropping objects; choices between large and small stones, water and sawdust or sand, sinking and floating, solid and hollow objects, tube widths and a U-tube; trial-by-trial re-analysis, and a meta-analysis of five articles (more than 30 experiments) | All four rooks raised the water level with stones, and three rapidly learned to use large over small stones and that sawdust could not be manipulated like water [corrected by verifier]. New Caledonian crows preferred water over sand, sinking over floating and solid over hollow objects, but failed a width discrimination and a U-tube; a modified study found the U-tube and volume discriminations solvable and no support for inference about a hidden mechanism. Initial object preferences plus trial-and-error learning fit the data. Across the meta-analysis improvement was tied to successful trials, with no transfer, and the paradigm as used cannot separate causal understanding from learning | The paradigm does not currently support inference to a causal rule: a learning account fits, and no transfer was found | I | C | C | contested |
| E02-34. Relational reinterpretation hypothesis (discontinuity) | [@penn2008darwinsa; @penn2008darwinsb; @premack2007human; @bermudez2008reinterpretation; @gentner2008relational; @pepperberg2008difficulties; @hallinan2008ontogeny; @merritt2010monkeys] | Comparative synthesis across species (target article with open peer commentary); rhesus macaques and humans (space–time task) | Review of relational, causal, social, spatial and numerical evidence; a nonverbal task in which space and time interfere | Animals represent perceptually grounded first-order relations but not higher-order, role-governed relations that can be systematically recombined across domains. Premack's review of eight capacities finds small similarities and large dissimilarities. Commentators argue that the hypothesis redescribes rather than explains the gap, that relational language makes the human capacity operational, that it neglects contrary parrot data, and that human infants share many of the cited limits. Rhesus show symmetric space–time interference where humans show asymmetric interference | The hypothesis specifies the human–animal gap at the representational level (A) and points to symbolic-connectionist binding as its implementation. Data since 2008 partly confirm it: no cross-domain reuse of role-governed structure has been shown, and transitive inference is specialised by social ecology. They partly erode it: relational matching occurs in crows and baboons, and the geometric-regularity marker of human singularity now looks graded in primates (domain E03, E03-17) | RF, H, S | A | C | contested |
| E02-36. Number-tuned units in deep networks never trained on number (subsymbolic success; bears on E02-12 and E02-13) | [@nasr2019number; @kim2021visual; @zhang2020numerosity; @mistry2023learning; @chapalain2025encoding; @brandes2025cnns; @karami2025investigation; @truong2026reassessing; @cho2026learning; @cai2026perceptual]; number-neuron camp's reviews [@nieder2025numerosity; @nieder2026making] | Deep convolutional networks modelling the ventral visual stream: one trained only for visual object recognition, others randomly initialised and untrained | Probe network units with dot displays that vary in number while low-level visual cues are controlled; test number discrimination by the network; compare unit tuning with monkey number neurons; a methodological re-examination of the test used to identify number units; later re-tests (2023-2026) with larger image samples, ablation of tuned units, decoders with and without them, and photorealistic stimuli | Units tuned to numerosity emerged in a network trained only for object recognition, and they supported number discrimination with the Weber-law signature of human and animal discrimination. Number-selective units also arose in randomly initialised networks with no learning at all, from combinations of monotonically increasing and decreasing activity, showed single-neuron and population properties reported in the brain, and supported number comparison independent of low-level cues. Zhang and Wu argue that the test used to identify number units is invalid because the image sample is tiny relative to the number of units, so that the same procedure finds "number neurons" in random networks; they describe their findings on networks trained explicitly on numerosity as mixed: such networks had difficulty acquiring an abstract concept of number but were more robust to distribution shift for small than for large numbers [corrected by verifier]. Later re-tests with larger samples still found units passing the selection test in trained and untrained networks, but at low rates (at most about 1.7% of a layer's units, and none in some layers); cutting the tuned units' outputs left a trained network's numerosity accuracy at 99.7%; decoders built on them failed to generalise across object and scene changes while the rest of the population succeeded; and on photorealistic stimuli untrained networks tracked low-level image statistics rather than numerosity abstracted from other visual properties. A group including a Kim et al. co-author replies that unit selectivity in untrained networks is real and that natural-image learning refines it at the population level. Three of the seven re-tests, including the reply, are preprints. No reply from the number-neuron camp was found: of Nieder's two reviews citing the reassessment, the 2025 review cites its preprint once, in passing and in agreement that untrained networks "respond to such simple image statistics", and criticises network models, the trained-network result among them, without replying; the 2026 review was read only as abstract and reference list | Target, in one sentence: generic visual architectures yield number-tuned units without number training. If the result stands, tuning in numerically naive animals does not by itself show a dedicated, innate number variable, which weakens one leg of E02-13 and the interpretation, though not the existence, of the code in E02-12. It does not touch the cross-modal and cross-format convergence, which these visual-only networks were not tested on, nor the read/write question. The object-recognition study comes from the laboratory that recorded most of the animal number neurons, and its authors read it as explaining the number sense by mechanisms of the visual system. The re-tests weaken the target: in untrained networks tuned units are rare, in one preprint unstable across initialisations, and on photorealistic stimuli carry low-level rather than abstract numerosity, and trained networks read numerosity from populations that do not need them. Tuning alone diagnoses neither a dedicated number variable nor a symbolic code | D, S | A | C | contested |
| E02-37. Numerosity sensitivity in flies and zebrafish | [@bengochea2023numerical; @messina2022neurons] | *Drosophila melanogaster*; zebrafish | Spontaneous choice between sets of objects differing in number; visual conditioning with sucrose; silencing of lobula columnar LC11 neurons. Zebrafish habituated to dot sets that changed in item size, position and density while number and overall surface were held constant, then shown a change in number, shape or size, with immediate-early-gene mapping | Flies spontaneously preferred larger sets, with the preference set by the ratio of the two numbers; individual flies kept their choice over days; conditioning reversed the preference; silencing LC11 reduced it. Zebrafish showed selective activation of the caudal dorso-central pallium after a change in number but not after a change in shape or size | Ratio-dependent number discrimination, the signature of analog magnitude, extends to an insect and a teleost and has identified neural substrates. Linking inference: silencing LC11 (I) reduces a preference whose ratio dependence marks an analog magnitude code (A); gene-expression mapping (I) localises detection of a number change to a pallial region. The row bears on the breadth of the analog format, not on discreteness. The fly study's control of continuous cues is not stated in its abstract | D | A/I | B | single study |
| E02-38. Hidden-agent inference in New Caledonian crows | [@taylor2012new; @oneill2021new] | 8, then 4, New Caledonian crows | A stick moved after a human had been seen entering a hide (and later leaving) versus with no human seen [corrected by verifier]; a direct replication | Crows inspected the hide and abandoned probing for food more often after the unexplained movement, but a four-crow direct replication did not reproduce this, with low power acknowledged | The claim that crows infer a hidden causal agent stands as unreplicated, not refuted. The representational claim in the tool domain now rests on first-trial metatool evidence (E02-32) | I | C | C | failed replication |

### Contested and counter-evidence rows

- **Continuous magnitudes and "protocounting" (bears on E02-01 to E02-11 and E02-37).**
  Leibovich and colleagues argue that number correlates so closely with area, density and
  size that it is nearly impossible to study numerosity in isolation, and that animal and
  human "number" results can be explained at least in part by continuous magnitudes
  [@leibovich2017sense]. Davis and Pérusse required transfer across situations before
  crediting "counting" and proposed "protocounting" for intermediate cases
  [@davis1988numerical]; many modern claims, including the bee and chick results, meet
  only that standard. *Response:* Clarke and Beck rebut the congruency, confound and
  imprecision arguments and defend the claim that the number sense represents (rational)
  numbers [@clarke2021number]. Monkeys spontaneously sort by number rather than area
  (E02-06), and neural tuning that does not vary with area, density or modality
  (E02-12, E02-13) is hard to explain by any single continuous cue [Marr:A/I].
- **E02-03 (C).** Brannon, Gallistel and colleagues read the pigeon subtraction data
  as evidence for a linear scale with scalar variability. Dehaene disputes that these data
  decide between linear and logarithmic scales [@dehaene2001subtracting], and the authors
  reply [@gallistel2001response]. Neural tuning is log-compressed in monkeys and crows
  [@nieder2003coding; @ditz2015neurons], whereas symbol addition suggests relative
  scaling [@livingstone2014symbol]. The dispute is internal to the magnitude camp and
  open [Marr:A].
- **E02-07 (C).** The set-size signature depends on the task. Trained rhesus, great
  apes and naive baboons are ratio-dependent through the small range
  [@cantlon2006shared; @hanus2007discrete; @barnard2013inherently;
  @cacchione2014phylogenetic], and chicks under another procedure discriminate pairs
  that straddle the small–large boundary [@rugani2014small]. The rhesus papers in this row
  and E02-02 [@hauser2000spontaneous; @hauser2003spontaneous; @barner2008evidence;
  @flombaum2005rhesus] were co-authored by Hauser. The 2012 misconduct findings
  [@ori2012findings] name none of them, so they are not marked misconduct-affected. They
  are flagged because no other laboratory has replicated the semi-free-ranging paradigm.
  *Response:* on the two-system view, tasks select systems. Items introduced one at a
  time engage object tracking, and attention to the whole collection engages the
  magnitude system [@feigenson2004core; @rugani2014small]. Guppies show both signatures
  under matched ratios [@agrillo2012evidence]. In birds and fish a cross-species
  object-tracking limit is supported; in primates it rests largely on one laboratory's
  paradigm [Marr:A].
- **E02-09 (C; includes a subsymbolic success).** MaBouDi and colleagues' network of
  visual filters with a simple associative rule learns a typical bee numerosity task from
  continuous cues, and bees in that design used such cues [@maboudi2021nonnumerical].
  Bumblebees scan items one at a time [@maboudi2020bumblebees; @skorupski2018counting].
  Shaki and Fischer argue that the evidence for symbolic numerosity in bees is unclear
  [@shaki2020nothing], and the original authors themselves report the failed reversal
  [@howard2019symbolic]. *Response:* the model shows sufficiency for those stimuli,
  not that bees ignore number when continuous cues are controlled, which is what the
  cross-format and arithmetic results require [@howard2019numerical]. Zanon and colleagues
  report numerosity processing in analyses that include the low spatial frequencies bees
  use [@zanon2026stimuli]. Howard and colleagues reply to Shaki and Fischer
  [@howard2020reply]. Sequential tagging with working memory is itself one-to-one
  counting. No independent laboratory has replicated the zero result
  [@howard2018numerical] [Marr:A].
- **E02-10 (C).** Comments argue that the analysis assumed chicks were unbiased between
  identical left and right stimuli and that the design had loopholes
  [@harshaw2015comment; @mangalam2015comment]. Núñez and Fias argue that the data show no
  numerosity-to-space mapping at all, let alone a number line, and that lateralised
  processing in the chick brain explains them [@nunez2017ancestral]. *Response:*
  [@rugani2015response]; a new experiment that controlled each chick's lateral bias found
  that numerical magnitude, not individual bias, explained left choices
  [@rugani2020numerical] [Marr:C].
- **E02-13 (B after audit; see E02-36).** Only some neurons are supramodal
  [@nieder2012supramodal]; sequential and simultaneous formats converge only at the
  memory stage, in monkeys and crows, and in one laboratory [@nieder2006temporal;
  @ditz2020formatdependent]. Spontaneous tuning in numerically naive animals
  [@viswanathan2013neuronal; @wagener2018neurons; @kobylkov2022number] is replicated
  across two laboratories, but similar tuning arises in visual networks never trained on
  number (E02-36). *Response:* those networks are visual only, so the cross-modal and
  cross-format convergence, which is what makes the code abstract, is untouched, and the
  network results face a methodological critique [@zhang2020numerosity]; later re-tests
  find the tuned units rare, dispensable for population readout and, in untrained
  networks on photorealistic stimuli, carrying low-level rather than abstract numerosity
  [@mistry2023learning; @chapalain2025encoding] [Marr:I/A]. The number-neuron camp has
  not replied to these re-tests in the sources read: Nieder's 2025 review agrees in
  passing that untrained networks respond to simple image statistics
  [@nieder2025numerosity], and his 2025 commentary rests spontaneous tuning on untrained
  monkeys [@nieder2025neuronal] (E02-36).
- **E02-16 (C; includes a subsymbolic sufficiency result).** Honeybees can turn an
  above/below task into a simple discrimination by sequential inspection
  [@guiraud2018highspeed]. A network constrained by mushroom-body anatomy learns
  sameness and difference without top-down control [@cope2018abstract]. *Response:*
  Giurfa holds that the same/different results cannot be explained by low-level
  strategies [@giurfa2021learning]. Sufficiency is not evidence that bees use the
  mechanism. The model places a dedicated comparison in identified circuitry, which is
  compatible with a relational primitive implemented in a small brain [Marr:I]. It has not
  been shown to support the cross-modal transfer that bees show [@giurfa2001concepts].
- **E02-17 (C).** Hupé argues that a more robust statistical analysis calls the
  duckling conclusions into question [@hupe2017comment]. Langbein and Puppe find
  individual-level support only for some stimulus sets, and argue that the concept holds
  only for the stimulus category most relevant to survival [@langbein2017comment].
  *Response:* Martinho and Kacelnik defend their analysis [@martinho2017response]. The
  challenges re-analyse the original data and are not new experiments, and no
  independent replication was found.
- **E02-20 (counter-evidence, B).** Same/different responding in pigeons and baboons
  tracks display entropy [@young1997entropy; @fagot2001discriminating], and Wasserman and
  Young conclude that same/different discrimination rests on the variability of the
  collection and does not require language [@wasserman2010same]. *Response:* crows and
  parrots solve two-item relational matching spontaneously, where the entropy difference
  between same and different pairs is smallest, though not absent (E02-18). Children solve
  two-item matching later than array tasks and justify their choices with relational
  words, so the two routes can be separated empirically [@hochmann2017children]
  [Marr:A].
- **E02-21 (C).** Corballis argues that the rats may have matched only the first and
  last items [@corballis2009rats]. Endress, Nespor and Mehler hold that repetitions and
  sequence edges are processed by perceptual and memory primitives distinct from
  algebraic rules [@endress2009perceptual], and ten Cate and Okanoya make a similar
  argument for animal artificial-grammar results [@tencate2012revisiting]. *Response:*
  Mondragón and colleagues reply that the objection concerns which rule was learned, not
  whether one was learned [@mondragon2009rats]. The tamarin rule-learning study
  [@hauser2002rule] is retracted and must not be cited as evidence.
- **E02-22 (C; target of refutation).** Value-transfer and reinforcement accounts
  hold that end-anchored training gives B more accumulated value than D, so that
  "transitive" choice follows from item values with no ordered representation
  [@vonfersen1991transitive; @wynne1995reinforcement]. Vasconcelos's review sides with
  them [@vasconcelos2008transitive]. *Refutation:* in rhesus monkeys, measured values do
  not predict choices, list linking cannot be produced by values, and choices follow
  implied order even when reward is set against it [@gazes2012cognitive;
  @jensen2019reward]. Error-driven learners fail critical pairs that monkeys pass
  [@jensen2015implicit]. Jays and fish infer rank from observation alone (E02-24).
  *Residual concession:* very large value manipulations can control choices on some
  pairings [@gazes2012cognitive], and the refutation is shown in rhesus monkeys, not in
  pigeons [Marr:A].
- **E02-24 (counter-evidence to domain generality, B).** Transitive inference in jays
  and fish avoids reinforced premises. But Grosenick and colleagues infer that animals
  probably use "multiple domain-specific representations" [@grosenick2007fish]. In
  lemurs the advantage of the more social species disappeared after serial-order
  training, so it reflects a predisposition, not an ability [@maclean2008social]. No
  study tests the same individuals on a social and a formally identical arbitrary
  version [Marr:C/A].
- **E02-26 (counter-evidence within a B row).** Dogs' exclusion is masked by biases
  toward social cues [@erdohegyi2007doglogic], pigeons fail computerised exclusion
  [@aust2008inferential], and apes fail when an arbitrary marker replaces the causal cue
  [@call2006inferences]. Mody and Carey, and Leahy and Carey, argue that two-cup successes
  need neither the disjunctive syllogism nor explicit representation of possibilities
  [@mody2016emergence; @leahy2020acquisition]. *Response:* Call's three-cup data argue
  against a pure "avoid the empty cup" rule [@call2022avoid] [Marr:C].
- **E02-28 (C).** Gautam, Suddendorf and Redshaw show that the baboons made "not A, so
  B" but not "A, so not B", the pattern of 2.5- to 4-year-olds, which fits an inclusive
  "or" [@gautam2021monkeys; @gautam2021young]. The chimpanzee registered report fits
  non-deductive accounts [@engelmann2023chimpanzees]. Ape performance broke down once
  reversed control trials were added, and the authors doubt that the four-cup two-item
  task is a suitable test for apes [@jones2025contrasting]. *Response:* post-decision
  wagering suggests that chimpanzees register the uncertainty of a guess
  [@jones2024chimpanzees], and Griffin passed controls that ruled out an adjacency
  heuristic (E02-27), though Griffin was not given the converse or reversed-control
  trials, and "not A, so B" is valid under an inclusive "or" as well. Both sides are
  representationalist; they disagree on whether logical connectives are core primitives
  or bootstrapped later [Marr:C/A].
- **E02-29 (C).** Engelmann and colleagues report that chimpanzees prepare for
  alternative possible outcomes [@engelmann2023chimpanzeesa; @engelmann2021chimpanzees],
  against the earlier negative findings [@redshaw2016children; @suddendorf2017preparatory].
  *Response from the sceptical side:* leaner explanations remain available
  [@redshaw2024can]. On either reading the results concern future possibilities, not
  counterfactual inference [Marr:C].
- **E02-30 (C).** The replication by Dwyer and colleagues attributes the effect to
  response competition [@dwyer2009causal]. *Response:* discounting is specific to the
  rat's own actions and appears on the first test trial [@leising2008special], and rats
  also distinguish the absence of an event from a lack of evidence
  [@waldmann2012rats]. No design that removes response competition has been run, so the
  result stays contested [Marr:C].
- **E02-31 (counter-evidence, B).** In the original trap-tube studies one of four
  capuchins succeeded, by a distance rule, and two of five chimpanzees were above chance
  [@visalberghi1994lack; @limongelli1995comprehension]. Most rooks, crows and chimpanzees
  that learn a trap problem fail structurally equivalent transfers
  [@seed2006investigating; @tebbich2007nontoolusing; @seed2009chimpanzees;
  @martinordas2008tubes]. Povinelli's programme concluded that chimpanzees reason about
  observable features of tools, not unobservable causal properties [@povinelli2000folk;
  @povinelli2020more]. *Response:* task demands such as tool use can mask competence
  [@seed2009chimpanzees], single individuals do transfer, a behaviour-analytic review
  argues that Povinelli's design made his outcomes nearly certain in advance
  [@machado2003you], and the representational claim moves to first-trial metatool
  solutions (E02-32) [Marr:C].
- **E02-33 (C; includes a learning-model fit).** A trial-by-trial model of object
  preference plus trial-and-error learning fits the Aesop's fable data
  [@ghirlanda2017aesops], and a meta-analysis finds no transfer
  [@hennefield2018metaanalytic]. A modified study found no support for inference about a
  hidden mechanism [@logan2014modifications]. *Response:* no direct reply to the
  re-analyses was located [Marr:C].
- **E02-34 (C).** Bermúdez argues that the hypothesis redescribes the explanandum
  [@bermudez2008reinterpretation]. Gentner and Christie argue that relational language
  makes the capacity operational [@gentner2008relational], and Pepperberg that the
  hypothesis ignores contrary parrot data [@pepperberg2008difficulties]. Hallinan and
  Kuhlmeier note that infants share many of the cited limits [@hallinan2008ontogeny].
  Katz and Wright's set-size data argue for a quantitative difference
  [@katz2002mechanisms; @katz2006same], and four-year-olds' relational failures can be
  reversed by brief training that changes inductive biases [@kroupin2022find], a
  possibility not yet tested in animals. *Response:* Penn, Holyoak and Povinelli reply
  that the hypothesis is a representational-level specification and closer to Darwin
  than their critics suppose [@penn2008darwinsb] [Marr:A].
- **E02-36 (C; subsymbolic success bearing on E02-12 and E02-13).** *Target:* units
  tuned to numerosity, with Weber-law discrimination, emerge in a deep network trained
  only for visual object recognition [@nasr2019number] and in randomly initialised,
  untrained networks [@kim2021visual]. If this holds, number tuning in numerically naive
  animals [@viswanathan2013neuronal; @wagener2018neurons; @kobylkov2022number] does not by
  itself show a dedicated, innate number variable. *Response:* Zhang and Wu argue that
  the statistical test used to identify number units is invalid, because the image sample
  is tiny relative to the number of units, so that the same procedure finds "number
  neurons" in random networks; they report that networks trained explicitly on numerosity
  had difficulty acquiring an abstract concept of number, though they were more robust to
  distribution shift for small than for large numbers [@zhang2020numerosity]. Re-tests
  from 2023 to 2026 find units passing the selection test at low rates with larger
  samples [@chapalain2025encoding; @brandes2025cnns; @truong2026reassessing] (the last a
  preprint);
  removing them leaves a trained network's numerosity readout intact
  [@mistry2023learning], decoders built on them fail to generalise across objects and
  scenes while the rest of the population succeeds, and on photorealistic stimuli
  untrained networks carry low-level rather than abstract numerosity
  [@chapalain2025encoding]. Unit selection in untrained networks was unstable across
  initialisations [@cai2026perceptual] (preprint). A population-level numerosity signal
  appeared in an untrained network's IT layer, but no layer, trained or untrained, showed
  the curved geometry of human intraparietal responses [@karami2025investigation]. A group including a Kim et al. co-author replies that
  untrained unit selectivity is real and that learning refines it at the population level
  [@cho2026learning] (preprint). No reply from the number-neuron camp, whose recordings
  the challenge targets, was found. Of Nieder's two reviews that cite the reassessment,
  the 2025 review cites its preprint once, in passing and in agreement that untrained
  networks "respond to such simple image statistics", places abstract numerosity tuning
  in intraparietal and prefrontal cortex and criticises network models, the
  trained-network result among them, for lacking the spatiotopic organisation of that
  tuning, without discussing untrained-network units or the selection test
  [@nieder2025numerosity]; the 2026 review was read only as abstract and reference list,
  so whether it replies is not established [@nieder2026making]; and Nieder's 2025
  commentary rests the case for spontaneous tuning on untrained monkeys, citing no
  network work [@nieder2025neuronal] [Marr:A/I]. The networks are visual only and were
  not tested for the cross-modal and cross-format convergence that makes the animal code
  abstract [@nieder2012supramodal; @ditz2020formatdependent] [Marr:A]. Tuning alone
  diagnoses neither a dedicated number variable nor a symbolic code.
- **E02-38 (C; failed replication).** The hidden-agent effect [@taylor2012new] did not
  replicate in four crows [@oneill2021new]. *Response:* the replication was small and its
  authors acknowledge low power, so the claim stands as unreplicated, not refuted
  [Marr:C].
- **Geometric regularity (formerly E02-35).** The quadrilateral-intruder evidence,
  including the contested crow result and the networks that fit human data, is outside
  this domain's number, relations and logic scope and is rated in domain E03 (E03-16,
  E03-17).

### Strongest in this domain

- **E02-23, transitive inference against associative value** [@gazes2012cognitive;
  @jensen2015implicit; @jensen2019reward] [Marr:A]. Two laboratories used manipulations
  that identify the algorithm in rhesus monkeys: measured value, linking two lists into
  one and reward–order conflict. These exclude the specified value-transfer alternative
  and leave an ordinal-positional representation of list order that supports a novel
  operation, list linking. The rating is confined to rhesus monkeys.
- **E02-15, abstract rule neurons** [@wallis2001single; @bongard2010basic;
  @veit2013abstract] [Marr:I/A]. In monkeys and crows, and in two laboratories, the
  active rule is coded separately from the stimuli and cues it applies to, generalises to
  new operands, and in crows weakens on error trials. This is a minimal operation over
  variables, although no study has yet shown the rule reused outside the trained task
  family.
- **E02-12, number neurons in primate parietal and prefrontal cortex**
  [@nieder2002representation; @nieder2003coding; @roitman2007monotonic;
  @sawamura2002numerical; @nieder2016neuronal] [Marr:I/A]. Several laboratories
  replicate abstract numerosity coding with continuous cues controlled. It establishes
  number as a neural variable, but the format is analog, similar tuning arises in visual
  networks not trained on number (E02-36; re-tests find such units rare and, in untrained
  networks, not abstract), and it leaves open how numbers are written to and read from
  memory [@gallistel2018finding].
- **E02-13, format-independent, partly amodal and untrained number code (B after
  audit)** [@nieder2012supramodal; @nieder2006temporal; @ditz2020formatdependent;
  @viswanathan2013neuronal; @wagener2018neurons; @kobylkov2022number] [Marr:I/A]. The
  memory-stage convergence of sequential and simultaneous formats appears in monkeys and
  crows, and untrained tuning in three taxa studied by two laboratories, realised in
  independently evolved mammalian and avian forebrains. It falls short of A because the
  convergence comes from one laboratory, supramodality from one study with only some
  neurons supramodal, and untrained tuning is also produced by visual networks.
- **E02-20, entropy and exemplar set size (strongest counter-evidence)**
  [@young1997entropy; @fagot2001discriminating; @katz2002mechanisms; @katz2006same]
  [Marr:A]. Graded-entropy displays identify a perceptual-variability statistic as the
  variable that controls array same/different responding in pigeons and baboons, and
  transfer grows with exemplar breadth in pigeons and monkeys. Relational symbols are not
  needed for array tasks, so two-item tasks (E02-18, E02-19) are where relational claims
  must be tested.

### Audit log

- Front matter: status changed from draft to reviewed after an adversarial audit of all
  35 drafted rows; all 177 drafted citation keys, and every key added, are `verified` or
  `corrected` in `bibliography/references.bib`, and the partial-fidelity corrections in
  `bibliography/verification/` for these keys were checked against each cell.
- Spot-checks against source abstracts (OpenAlex, PubMed, Europe PMC full text): E02-01
  (Meck and Church), E02-04 (Livingstone et al.), E02-06 (Ferrigno et al.), E02-08
  (Merritt et al.; Ramirez-Cardenas et al.), E02-09 (Howard et al. 2018, 2019), E02-11
  (Liao et al.; Kirschhock and Nieder), E02-13 (Nieder 2012; Nieder et al. 2006; Ditz and
  Nieder 2020; Wagener et al.), E02-15 (Wallis et al.; Veit and Nieder), E02-18 (Smirnova
  et al.), E02-19 (Fagot and Thompson), E02-20 (Katz and Wright), E02-21 (Murphy et al.),
  E02-23 (Gazes et al.; Jensen et al. 2015, 2019), E02-25 (Dusek and Eichenbaum), E02-27
  (Pepperberg et al.), E02-28 (Ferrigno et al. 2021; Engelmann et al. 2023), and the
  added rows E02-36 and E02-37.
- E02-13: Strength A to B, status established to replicated with caveats. Nieder (2012)
  reports groups of neurons coding auditory number, visual number or both, so only some
  were supramodal (the cell had said number neurons responded across modality); format
  convergence occurs only at the memory stage and comes from one laboratory in two
  species (Nieder et al. 2006 added for the monkey case); untrained tuning is replicated
  across two laboratories but is also produced by visual networks never trained on number
  (E02-36). Title changed from "amodal" to "format-independent, partly amodal".
- E02-12: A kept (several laboratories and two codes, continuous cues controlled).
  Added that similar tuning emerges in networks not trained on number, so the tuning
  does not by itself show a dedicated variable.
- E02-15: A kept (two laboratories, two species, abstraction over cue modality and new
  operands). Added Veit and Nieder's error-trial result, which strengthens the linking
  inference to behaviour.
- E02-23: A kept (two laboratories, three convergent manipulations that exclude value
  transfer). Scope restricted to rhesus monkeys; betasort described accurately as a
  model of positions on a continuum, so "ordered-list representation" became
  "representation of implied list order", ordinal-positional rather than a discrete list;
  Q-learning named as the failing learner and humans added as tested. The bibliography
  holds no verified network-model test of transitive inference or list linking, so no
  subsymbolic counter-row could be added; this is a coverage gap, not evidence of absence.
- E02-11: the linking inference wrongly joined two tasks (vocal counting and the peck
  task in which the neurons were recorded); rewritten to state each inference within its
  own study; the population-level error prediction added.
- E02-06: population corrected to US adults and children, three rhesus macaques and
  Tsimane' adults (Europe PMC full text); "unsupervised" removed because probe trials were
  embedded in a trained task; B kept, with the small monkey sample stated.
- E02-07: Barner et al.'s singular–plural result, cited but not described, added to the
  Result cell.
- E02-18: wrong cross-reference fixed (the entropy row is E02-20, not E02-19); "minimise
  the entropy cue" softened, because two-item pairs still differ in entropy; one research
  group and extensive identity-matching training noted. B kept.
- E02-21: the retracted tamarin study moved from the Citation(s) cell into the Result
  text, so it is not listed as supporting evidence.
- E02-22: What-it-shows now separates the established behaviour (status) from the
  alternative reading that sets the C.
- E02-25: Marr I to I/A, with the lesion-to-representation linking inference stated;
  manipulation specified as hippocampal disconnection per the abstract.
- E02-27: B kept for a single subject with strong controls; added that "not A, so B" is
  valid under an inclusive "or", so the result does not bear on exclusive disjunction.
- E02-28: added the verification record's point that the 24 apes succeeded as a group in
  the first experiment before the reveal-empty versus reveal-baited asymmetry.
- E02-31: added the original trap-tube studies in capuchins and chimpanzees, and
  Povinelli's folk-physics programme with its critique and restatement (note 19), which
  the row omitted.
- E02-32: added the first metatool study (Taylor et al. 2007), which the row omitted.
- E02-33: split. The row carried two statuses; it now covers the Aesop's fable paradigm
  only (C, contested) and cites the original positive studies it evaluates (Bird and
  Emery; Jelbert et al.; Logan et al.). The hidden-agent claim moved to new row E02-38
  (C, failed replication).
- E02-34: added a pointer to the geometric-regularity row in domain E03.
- E02-35 removed: geometric regularity is outside this domain's number, relations and
  logic scope and duplicated E03-16 and E03-17, which rate the same evidence (including
  its subsymbolic successes); keeping both would double-count it. Its number is retired.
- E02-36 added (C, contested): number-tuned units in deep networks never trained on
  number (notes 16 finding 59 and challenge 5), a subsymbolic success on the
  "spontaneous number neurons" test that the table omitted, with Zhang and Wu's
  methodological critique and its [corrected by verifier] qualification.
- E02-37 added (B, single study): ratio-dependent numerosity preference in flies with
  LC11 silencing, and number-change-specific pallial activation in zebrafish (note 04,
  finding 15), which the table omitted.
- Opening paragraph: qualified the claim that number codes "do not depend on modality or
  on training", restricted the transitive-inference claim to rhesus monkeys, and pointed
  geometric regularity to domain E03.
- Contested section: added E02-13, E02-36 and E02-38 entries; removed the E02-35 entry;
  updated E02-20, E02-22, E02-28, E02-31 and E02-33. Strongest section: E02-13 kept with
  its B, and E02-20 added as the strongest counter-evidence row.
- 2026-12-07 honesty and verification pass, R12 (source added): E02-36 now reports the
  2023-2026 re-tests of number-tuned units (chapalain2025encoding, mistry2023learning,
  brandes2025cnns, karami2025investigation; preprints truong2026reassessing,
  cai2026perceptual) and the reply (cho2026learning, preprint): the units persist at low
  rates with larger samples, are not needed for population readout, and in untrained
  networks carry low-level rather than abstract numerosity; "What it shows" states that
  this weakens the target's analogy and that tuning alone diagnoses neither a dedicated
  variable nor a symbolic code (Strength C and status contested kept). The E02-12/E02-13
  and E02-36 contested entries and the E02-12 "Strongest" entry were aligned.
- 2026-12-07 pass, R39 (check corrected): E02-15 now names the crow task rules as the
  full text gives them ("match" and "nonmatch", visual or auditory cue), gives 68 of 336
  NCL rule neurons (20%), and states that the rule neurons code which relation to act on,
  not sameness itself, and that no single-neuron sameness code in a bird or insect was
  located (rating unchanged).
- 2026-12-07 checker: E02-36 gives the re-test rates as at most about 1.7% of a layer's
  units, with none in some layers (truong2026reassessing reports 0 to 0.39%), marks
  instability across initialisations as one preprint's result (cai2026perceptual), limits
  the low-level finding to photorealistic stimuli (chapalain2025encoding), and states
  karami2025investigation's result separately (a population signal in an untrained IT
  layer, but no layer with the human intraparietal geometry), as in note 16.
- 2026-12-07 round 2, S04 (source added): E02-36 cites Nieder's two reviews that cite the
  untrained-network reassessment (nieder2025numerosity, Cerebral Cortex bhaf180, not the
  triage's bhaf019; nieder2026making, read as abstract and reference list only) and
  replaces "no reply from the symbolic camp itself was found" with a scoped search result:
  no reply from the number-neuron camp; the 2025 review agrees in passing that untrained
  networks respond to simple image statistics and criticises network models without
  replying; Strength C and status contested kept; contested entry aligned.
- 2026-12-07 round 2, S04 (source added): E02-13 adds Nieder's 2025 commentary
  (nieder2025neuronal, bhaf019; cites no network work): intraparietal tuning before
  numerosity training read as "initial evidence that learning is not required", and
  training-driven sharpening in prefrontal, not intraparietal, cortex (Strength B kept);
  contested entry adds that the number-neuron camp has not replied to the network re-tests.
