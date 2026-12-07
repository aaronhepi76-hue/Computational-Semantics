---
id: "13"
slug: internal_debates
title: "Unresolved debates within the symbolic camp"
cluster: A
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, web fetch, PubMed, Crossref, OpenAlex, arXiv API]
queries:
  - "Fodor modularity of mind; the mind doesn't work that way"
  - "Pinker so how does the mind work; Fodor reply to Pinker"
  - "Barrett Kurzban modularity in cognition framing the debate"
  - "Samuels evolutionary psychology massive modularity hypothesis library model"
  - "Carruthers architecture of the mind; on Fodor's problem; Machery flexibility"
  - "Sperber modularity and relevance; Barrett enzymatic computation"
  - "Ludwig Schneider Fodor's challenge classical computational theory of mind"
  - "Pietraszewski Wertz why evolutionary psychology should abandon modularity"
  - "Marcus cognitive architecture descent with modification"
  - "Dehaene Naccache workspace framework; Shanahan Baars global workspace frame problem"
  - "Cogitate adversarial testing global neuronal workspace; Naccache GNW reply"
  - "multiple-demand system domain generality Fedorenko Duncan Kanwisher; Woolgar fluid intelligence lesion"
  - "Pylyshyn cognitive impenetrability; Firestone Scholl top-down effects; Mandelbaum seeing and conceptualizing"
  - "Hauser Chomsky Fitch faculty of language; Pinker Jackendoff; Fitch Hauser Chomsky clarifications; Jackendoff Pinker reply"
  - "Jackendoff what is the human language faculty two views; Watumull on recursion"
  - "Everett Piraha cultural constraints; Nevins Pesetsky Rodrigues reassessment; Futrell corpus Piraha embedding"
  - "Pinker Bloom natural language natural selection; Bolhuis how could language have evolved"
  - "Martins Boeckx no half-Merge fallacy; Berwick Chomsky all or nothing"
  - "Rips Asmuth Bloomfield giving the boot to the bootstrap; can statistical learning bootstrap the integers"
  - "Rey innate and learned mad dog nativism; Carey reply to Rey learning new primitives"
  - "Margolis Laurence learning matters; radical concept nativism; building blocks of thought"
  - "Beck can bootstrapping explain concept learning; Buijsman hypothesis testing"
  - "Fodor Woof woof TLS 2010 Carey"
  - "Gallistel Gelman reals to integers; Leslie Gelman Gallistel generative basis"
  - "Clarke Beck number sense represents rational numbers; Beck generality constraint analogue magnitudes"
  - "Quilty-Dunn perceptual pluralism; Green Quilty-Dunn object file; Block border perception iconic"
  - "Fodor revenge of the given; Pylyshyn mental imagery; Pearson Kosslyn ending the imagery debate"
  - "Mandelbaum problems and mysteries many languages of thought; Dehaene symbols and mental programs"
  - "Fedorenko Varley language and thought not same; Fedorenko Piantadosi Gibson tool for communication; Watumull rejoinder"
  - "Hermer-Vazquez verbal shadowing; Ratliff Newcombe; Hupbach spatial shadowing"
  - "Gallistel coding question; physical basis of memory; Langille Gallistel locating the engram"
  - "Albright Hayes rules vs analogy past tense; Embick Marantz past tense comment; Ullman neural dissociation"
  - "Fodor McLaughlin systematicity Smolensky; Smolensky neurocompositional computing; Lake Baroni meta-learning systematicity"
  - "p90 (2026-12-07): PubMed abstracts 10789198, 22804775, 15781308; OpenAlex and Semantic Scholar open-access status for gallistel2000time, gallistel2013neuroscience, embick2005cognitive"
  - "p90: Embick Marantz Cognitive neuroscience and the English past tense published text; Ullman Walenski Moving past the past tense (Crossref)"
  - "p90: Ullman et al. 2005 Brain and Language target article PDF (Distributed Morphology passage, p. 227)"
  - "p90: Pavlick 2023 full text (Europe PMC PMC10239679); arXiv API abstracts 2106.02997, 2301.04709, 2006.07968; OpenAlex abstract 10.1037/rev0000371"
related_topics: ["01", "02", "05", "06", "07", "08", "09", "10", "11", "12"]
---

# Unresolved debates within the symbolic camp

## Scope

This note maps the live disagreements among theorists who share the symbolic commitment of
the charter (discrete, substrate-independent symbols; algebraic rules over variables;
role-filler independence; hierarchical compositionality). For ten debates it records the
positions and main proponents, the landmark exchanges, the empirical or formal stakes, the
evidence that would decide the issue, and the current status:

- D1 massive modularity versus a domain-general central system or workspace;
- D2 recursion and the faculty of language (FLN, Minimalism versus the Parallel
  Architecture, Pirahã);
- D3 the evolution of language (gradual adaptation versus single-step Merge);
- D4 concept nativism versus Quinian bootstrapping;
- D5 analog magnitudes versus discrete symbols, and iconic versus discursive formats;
- D6 one Language of Thought (LoT) versus many;
- D7 the relation between natural language and thought;
- D8 the memory substrate (summary only; detail in 08);
- D9 the role of association inside symbolic architectures;
- D10 neurosymbolic integration and implementation (detail of mechanistic evidence in 12).

The debates are mostly theoretical, but each is tied where possible to the experiments or
formal results that bear on it. Cross-references by id: Merge and the neurobiology of
syntax (02); infant core knowledge (05); bootstrapping and language-as-glue evidence in
detail (06); comparative recursion experiments (07); neural implementation of symbols and
memory (08); the reasoning boundary for LLMs (09, 10); neurosymbolic architectures (11);
causal abstraction and compiled circuits (12).

Framing note (charter §4.1). Connectionist pattern associators appear only as the targets
of the Pinker-Prince and Fodor-Pylyshyn refutations (D9, D10). Piantadosi, Tenenbaum and
Goodman (2012) pair a LoT with a probabilistic inference model; only its structural claim
(learning by recombining LoT primitives) and the Rips et al. critique of it are reported;
the inference framing is out of scope. The global neuronal workspace (GNW) enters only as a
candidate domain-general broadcast medium (charter §4.3), not as a theory of consciousness.

## Key findings

Findings are numbered continuously and grouped by debate. Each group closes with the
stakes, the decisive evidence, the current status, inferences (this note's own reasoning,
marked as such) and gaps.

### D1. Massive modularity versus a domain-general algebraic workspace or central system

**Takeaway.** Fodor held that input systems are modular but belief fixation is global
("Quinean and isotropic") and therefore not modular, which he took to be a deep problem for
classical computation. Evolutionary psychologists and Carruthers hold that the mind is
modular through and through, with flexibility arising from interactions among modules or
from language. The empirical neuroscience now shows both highly selective regions and a
domain-general multiple-demand network side by side, which neither extreme predicted in
pure form. The live question is how cross-domain integration is achieved: by a classical
central processor, by workspace broadcast among modules, or by natural language.

1. Fodor's *Modularity of Mind* divides the architecture into transducers, modular input
   systems (perception and language parsing: domain-specific, mandatory, fast,
   informationally encapsulated, with shallow outputs and characteristic breakdowns), and
   non-modular central systems for belief fixation, which are "Quinean" (confirmation
   depends on the whole belief system) and "isotropic" (anything may be relevant to
   anything). [Marr:A] [Evidence:theoretical] [@fodor1983modularity]
2. In *The Mind Doesn't Work That Way*, Fodor argues that classical computation is
   sensitive only to local, syntactic properties of representations, whereas abductive
   belief fixation depends on global properties (simplicity, conservatism relative to a
   whole theory); massive modularity cannot rescue the computational theory because
   something domain-general must route inputs to the right modules (the "input problem").
   [Marr:C/A] [Evidence:theoretical] [@fodor2000mind]
3. Pinker, defending the view of *How the Mind Works* that the mind is "a naturally selected
   system of organs of computation", replies that his computational claim is not the claim
   that the mind has the architecture of a Turing machine, that Fodor equates abduction with
   the cumulative achievements of science rather than common sense, and that evolution does
   constrain theories of mind; Fodor replied in the same issue, maintaining his objections.
   [Marr:C/A] [Evidence:theoretical] [@pinker1997mind; @pinker2005mind; @fodor2005reply]
4. The evolutionary-psychology case for content-specific reasoning mechanisms rests on
   arguments from adaptive specialisation and on experiments such as Cosmides's
   demonstration that performance on the Wason selection task improves when the rule is a
   social contract and violations amount to cheating. [Marr:A] [Evidence:behavioural]
   [@tooby1992psychological; @cosmides1989logic]
5. Sperber proposes that even central thought is modular, with a metarepresentational
   module, and later argues that a massively modular system can be flexible because modules
   compete, context-sensitively, for cognitive resources, so that flexibility is a
   property of the system as a whole. [Marr:A] [Evidence:theoretical]
   [@sperber1994modularity; @sperber2005modularity]
6. Barrett proposes an "enzymatic" architecture in which specialised devices use
   lock-and-key template matching to pick relevant items from a common pool and return
   their products to it; Barrett and Kurzban argue that many anti-modularity arguments
   attack features (rigid encapsulation, local inputs) that modularists never required, and
   that modularity defined as functional specialisation is a productive research
   framework. [Marr:A] [Evidence:theoretical] [@barrett2005enzymatic; @barrett2006modularity]
7. Carruthers proposes that natural-language sentences integrate the outputs of conceptual
   modules, together with a creative "supposer" and principles of inference to the best
   explanation drawn from discourse interpretation, and develops this into a full
   massively modular architecture; Machery argues that the proposal does not explain
   content flexibility; Carruthers replies to Machery on content flexibility (and to Cowie
   on human uniqueness), and charges two other critics, Cowie and Wilson, with being
   "fixated" on Fodorian modularity. [corrected by verifier] [Marr:A] [Evidence:theoretical]
   [@carruthers2003fodor; @carruthers2006architecture; @machery2008massive; @carruthers2008fodor]
8. Samuels argues that the two main evolutionary-psychology arguments for massive
   modularity give no reason to prefer it over a "Library Model" in which a domain-general
   processor operates over innate, domain-specific bodies of information, and that the
   Library Model is compatible with evolutionary psychology's core commitments. [Marr:A]
   [Evidence:theoretical] [@samuels1998evolutionary]
9. Fodor's globality argument has been attacked from inside the classical camp: Ludwig and
   Schneider argue that the official argument is self-defeating and that a reconstructed
   version is unsound and empirically implausible; Samuels argues that the "many problems
   of cognitive relevance" are not special difficulties for classical computationalism;
   Schneider develops a LoT that includes a computational central system, which she
   models on the global workspace approach [corrected by verifier].
   [Marr:C/A] [Evidence:theoretical]
   [@ludwig2008fodor; @samuels2010classical; @schneider2011language]
10. Marcus contrasts "sui generis" modules, which owe nothing to one another, with
    "descent-with-modification" modules derived from ancestral modules, and argues that
    co-occurring deficits and overlapping neuroimaging activations refute the first but fit
    the second, so domain-specific modules can share domain-general machinery. [Marr:A/I]
    [Evidence:review] [@marcus2006cognitive]
11. The global neuronal workspace hypothesis posits many modular networks working in
    parallel and unconsciously, plus long-distance "workspace" neurons that, when
    mobilised into a brain-scale coherent state, make one representation available to many
    processes; durable maintenance and "novel combinations of operations" are said to
    require it. It is thus a candidate domain-general medium layered on modular
    processors. [Marr:A/I] [Evidence:theoretical]
    [@dehaene1998neuronal; @dehaene2001towards; @mashour2020conscious]
12. Shanahan and Baars propose that a workspace architecture (parallel specialists,
    competition for access, global broadcast) answers Fodor's frame and relevance problem,
    because relevance is assessed in parallel by the specialists rather than by a serial
    central search. [Marr:A] [Evidence:theoretical] [@shanahan2005applying]
13. A preregistered adversarial collaboration (256 participants; fMRI, MEG and intracranial
    EEG) confirmed some GNW predictions but found a general absence of "ignition" at
    stimulus offset and limited prefrontal representation of some conscious content,
    which it presents as substantial challenges to the theory; GNW proponents reply that
    several analyses (onset ignition in the 200-800 ms window, independent of task
    relevance; frontal-sensory synchronisation) validate key predictions and that the
    design could not test the theory's central claim. [Marr:I]
    [Evidence:neurophysiological] [@cogitate2025adversarial; @naccache2025gnw]
14. Functional MRI identifies a few cortical regions highly specialised for one process
    (faces, places, bodies, visually presented words, and thinking about other people's
    thoughts; Kanwisher treats the specificity of language regions as still unresolved)
    [corrected by verifier], as modularists predict, and also a set of
    frontoparietal "multiple-demand" regions in which the same voxels respond across
    arithmetic, working memory and inhibition, often lying directly beside
    domain-specific regions. [Marr:I] [Evidence:neuroimaging]
    [@kanwisher2010functional; @fedorenko2013broad; @duncan2010multiple]
15. In 80 patients with focal lesions, damage weighted by multiple-demand maps, but not by
    language maps, predicted loss of fluid intelligence (with the reverse pattern for
    verbal fluency). [Marr:I] [Evidence:lesion] [@woolgar2018fluid]
16. On the input side, Pylyshyn argued that "early vision" is cognitively impenetrable,
    and Firestone and Scholl, reviewing hundreds of claimed top-down effects of belief,
    desire or language on perception, judge none compelling once a handful of pitfalls are
    controlled; Mandelbaum adds that the perception-cognition border is the modularity
    border and that perception outputs basic-level categories. [Marr:A]
    [Evidence:review] [@pylyshyn1999vision; @firestone2016cognition; @mandelbaum2018seeing]
17. Pietraszewski and Wertz argue that the whole massive-modularity debate rests on a
    confusion about levels of analysis (a "module" as a functional unit at the level of
    mechanism versus an intentional-level faculty) and that evolutionary psychology should
    drop the term. [Marr:C/A] [Evidence:theoretical] [@pietraszewski2022why]
18. Spelke's position is a hybrid: a small number of encapsulated core systems (05) whose
    outputs are combined in humans through natural language (D7; detail in 06).
    [Marr:A] [Evidence:review] [@spelke2003makes; @spelke2017core]

**Stakes.** Whether the classical theory of mind can explain flexible, cross-domain thought
at all (Fodor's pessimism), and whether symbolic central cognition is one general-purpose
algebraic system or a federation of specialised ones.

**What would decide it.** (i) A tractable classical algorithm for relevance-sensitive belief
revision over a realistic belief base, or a proof that none exists; (ii) causal evidence
that a domain-general medium (workspace or multiple-demand network) is necessary for
cross-domain conjunction of contents that are each computed by specialised systems (for
example a lesion or interference that leaves single-domain inference intact but abolishes
cross-domain inference); (iii) evidence on whether multiple-demand regions carry
structured, role-bound content or only control signals.

**Status.** Unresolved. The empirical neuroscience has moved the debate away from "all or
none": specialised and general components coexist [@fedorenko2013broad]. The theoretical
core (Fodor's globality and input problems) is contested inside the camp
[@ludwig2008fodor; @samuels2010classical], and GNW, the best-developed domain-general
medium, is under empirical challenge [@cogitate2025adversarial].

*Inferences (this note).* Barrett's enzymatic pool, Sperber's competition for resources and
the GNW broadcast all posit a shared representational medium accessed by specialised
processors; the disagreement is therefore less "modular versus general" than about whether
the shared medium itself has a domain-general syntax (a LoT) or is merely a bulletin board.
Pietraszewski and Wertz's level-of-analysis point suggests that part of the debate is
verbal.

*Gaps.* No study located tests whether the multiple-demand network encodes role-filler
structure rather than control. No formal result on the tractability of Fodorian abduction
was located beyond philosophical argument.

### D2. Recursion and the faculty of language

**Takeaway.** Hauser, Chomsky and Fitch proposed that the faculty of language in the narrow
sense (FLN) may consist only of recursion. Pinker and Jackendoff, who share the commitment
to a generative, innately specified language faculty, replied that much of what is
uniquely human and uniquely linguistic is not recursive, and tied the recursion-only claim
to the Minimalist Program. Jackendoff's Parallel Architecture and Simpler Syntax offer a
constraint-based, multi-component alternative to Minimalism. The Pirahã controversy tested
whether recursion is universal; the evidence remains disputed, and the Chomskyan reply is
that FLN is a claim about a capacity, not about surface embedding in every language.

19. HCF distinguish the faculty of language in the broad sense (FLB: sensory-motor,
    conceptual-intentional and computational mechanisms) from FLN, hypothesise that FLN
    "only includes recursion" and is the only uniquely human component, and suggest that
    FLN may have evolved for reasons other than language (number, navigation, social
    relations). [Marr:C] [Evidence:theoretical] [@hauser2002faculty]
20. Pinker and Jackendoff reply that the hypothesis ignores the non-recursive aspects of
    grammar (phonology, morphology, case, agreement, properties of words), conflicts with
    the anatomy and neural control of the vocal tract, is weakened by evidence on speech
    perception, word learning and a gene selected in the human lineage, and is motivated by
    the Minimalist Program; they defend language as "a complex adaptation for communication
    which evolved piecemeal". [Marr:C] [Evidence:theoretical] [@pinker2005faculty]
21. Fitch, Hauser and Chomsky answer that Pinker and Jackendoff blur FLN and FLB, so many of
    their examples are irrelevant to a hypothesis about FLN; that few of the original
    arguments depended on Minimalism; and that adaptive hypotheses about the past are
    "storytelling" that cannot substitute for hypotheses about mechanism. Jackendoff and
    Pinker reply in the same issue. [Marr:C] [Evidence:theoretical]
    [@fitch2005evolution; @jackendoff2005nature]
22. Jackendoff's Parallel Architecture treats phonology, syntax and semantics as separate
    generative components linked by interface rules, and Culicover and Jackendoff's Simpler
    Syntax posits as little syntactic structure as is needed to mediate sound and meaning,
    in contrast to Minimalism's single syntactic engine (Merge) feeding the interfaces.
    [Marr:C/A] [Evidence:theoretical]
    [@jackendoff2002foundations; @culicover2005simpler; @chomsky1995minimalist]
23. Jackendoff argues that a constraint-based parallel architecture integrates better with
    the rest of cognition than biolinguistic Minimalism, citing the redundancy of lexicon
    and rules, the ubiquity of recursion outside language, and the combinatorial character
    of thought in humans and non-humans. [Marr:C/A] [Evidence:theoretical]
    [@jackendoff2011human]
24. Watumull, Hauser, Roberts and Hornstein argue that "recursion" in HCF means recursion in
    the Gödel-Turing sense (a recursively specified generative function), not the presence
    of embedded outputs; on that reading the absence of embedding in a language would not
    falsify FLN. Fitch distinguishes three senses of "recursion" relevant to
    biolinguistics. [Marr:C] [Evidence:formal]
    [@watumull2014recursion; @fitch2010three]
25. Everett reports that Pirahã lacks embedding, numbers and quantifiers, colour terms and
    relative tenses, and attributes these gaps to a cultural constraint restricting
    communication to immediate experience; he later argues that Pirahã falsifies HCF's
    prediction that recursion is essential to human language. [Marr:C]
    [Evidence:comparative] [@everett2005cultural; @everett2009piraha]
26. Nevins, Pesetsky and Rodrigues, re-analysing Everett's own earlier descriptions, find
    "strong syntactic and semantic evidence" for embedded clauses and no evidence that
    Pirahã lacks quantifiers, and argue that most of the other properties of the
    constructions Everett discusses (such as the ban on prenominal possessor recursion) are
    familiar from languages whose speakers have no such cultural restriction [corrected by
    verifier]; the exchange continued in a further reply. [Marr:C]
    [Evidence:theoretical] [@nevins2009piraha; @nevins2009evidence]
27. A corpus study of natural Pirahã speech (collected by Everett and Sheldon) found "no
    unambiguous evidence for recursive embedding of sentences or noun phrases" and judged
    the corpus "plausibly consistent" with a regular (finite-state) language, while noting
    that this is not the only plausible analysis. [Marr:C] [Evidence:computational]
    [@futrell2016corpus]

**Stakes.** What the uniquely human symbolic ingredient is (a single recursive operation
versus a suite of language-specific representational systems), which in turn shapes the
evolutionary question (D3) and the language-thought question (D7).

**What would decide it.** For the FLN claim: whether any language-specific, human-specific
component other than recursive combination can be demonstrated (for example a phonological
or morphological computation absent from non-human vocal learners and from human
non-linguistic cognition). For Pirahã: elicitation experiments targeting embedded clauses
with semantic diagnostics (for example scope of embedded quantifiers or negation) by
independent field teams.

**Status.** Unresolved and partly definitional. The disagreement between Minimalism and
the Parallel Architecture is a live dispute about grammatical architecture; the Pirahã
dispute is empirically unsettled [@futrell2016corpus; @nevins2009piraha], and on the
capacity reading of FLN it is not decisive in any case [@watumull2014recursion].

*Inferences (this note).* Both sides of the 2005 exchange accept discrete, hierarchical,
rule-governed representation; they disagree about how many generative components there
are and which are species-specific. The Parallel Architecture is the more "pluralist"
symbolic architecture and aligns with D6's many-LoTs view; Minimalism aligns with a single
recursive engine shared by language and thought (D7).

*Gaps.* No independent, preregistered field elicitation study of Pirahã embedding was
located. The Jackendoff and Pinker 2005 reply and the 2009 Nevins et al. rejoinder were not
read in full here.

### D3. The evolution of language: gradual adaptation versus single-step Merge

**Takeaway.** Pinker and Bloom argued that grammar shows complex design for communicating
propositional structure and so evolved by natural selection, gradually. Berwick and
Chomsky argue that Merge is atomic ("no half-Merge"), so the core of syntax arose in a
single step, recently. Martins and Boeckx call the inference from computational atomicity
to a single evolutionary step a fallacy; Berwick and Chomsky reply that the proposed
intermediate stages collapse formally.

28. Pinker and Bloom argue that grammar is "a complex mechanism tailored to the
    transmission of propositional structures through a serial interface", meeting the
    criteria of complex design and absence of alternative explanations for attribution to
    natural selection; Jackendoff proposes a sequence of possible intermediate stages, and
    Progovac develops a gradualist "evolutionary syntax" with intermediate grammars.
    [Marr:C] [Evidence:theoretical]
    [@pinker1990natural; @jackendoff1999possible; @progovac2015evolutionary]
29. Bolhuis, Tattersall, Chomsky and Berwick hold, following the Strong Minimalist Thesis,
    that the key property to be explained is hierarchical syntactic structure, built by a
    single operation forming the set {a, b}; they argue that the faculty is likely to have
    emerged some 70,000-100,000 years ago and does not seem to have changed since, which
    they take to be consistent with that thesis [corrected by verifier]; Berwick and
    Chomsky develop this in *Why Only Us*.
    [Marr:C] [Evidence:theoretical] [@bolhuis2014language; @berwick2016why]
30. Hauser and colleagues argue that four decades of work have produced "a poverty of
    evidence": animal studies give virtually no parallels to the underlying capacity, and
    fossils and archaeology do not inform the computations of early ancestors. [Marr:C]
    [Evidence:review] [@hauser2014mystery]
31. Martins and Boeckx argue that inferring a single mutation from the atomicity of Merge
    treats simplicity at Marr's computational level as simplicity at the implementational
    (genetic, neural) level; they sketch a two-step alternative (external Merge yielding
    nested, context-free dependencies; internal Merge yielding crossing, mildly
    context-sensitive dependencies) and cite archaeological and population-genetic evidence
    against a single macromutation. [Marr:C/I] [Evidence:theoretical]
    [@martins2019language]
32. Berwick and Chomsky reply that the argument rests on "a serious misunderstanding of
    binary set formation as well as formal language theory", that the two-step scenario
    does not work, and that there is no justification for decomposing binary set formation
    into steps, while agreeing that language evolution as a whole involved many steps.
    [Marr:C] [Evidence:formal] [@berwick2019all]

**Stakes.** Whether the core symbolic operation of human cognition is an evolutionary
saltation (implying sharp discontinuity with other animals; 07) or the end of a graded
series (implying partial homologues).

**What would decide it.** Formally: whether there is a well-defined operation weaker than
binary set formation that yields unbounded hierarchy for some but not all structures (the
crux of the 2019 exchange). Empirically: comparative evidence of a non-human system that
computes nested but not crossing dependencies, or genetic evidence linking a small number
of human-specific changes to hierarchical-structure building.

**Status.** Unresolved; the two camps agree that the broader faculty evolved in many steps
and disagree only about whether Merge itself could be split [@berwick2019all;
@martins2019language]. Fitch, Hauser and Chomsky and Hauser et al. regard adaptive
reconstruction as largely untestable [@fitch2005evolution; @hauser2014mystery].

*Inferences (this note).* The Martins-Boeckx point is a Marr-level argument: an operation
that is atomic in a computational-level description can still have a multi-step
implementational history. The Berwick-Chomsky reply is a computational-level argument
about what any intermediate operation could generate. The two are not strictly
incompatible.

*Gaps.* The 2025 formalisation of Merge by Marcolli, Chomsky and Berwick was not reviewed
here. No direct empirical test of "half-Merge" was located.

### D4. Concept nativism versus Quinian bootstrapping

**Takeaway.** Fodor argued that learning is hypothesis testing, which presupposes the
concepts in the hypotheses, so primitive concepts cannot be learned and conceptual
expressive power cannot grow ("radical" or "mad dog" nativism). Carey's *Origin of
Concepts* claims that Quinian bootstrapping creates genuinely new primitives (natural
number is the flagship case). Rips and colleagues, Rey and Fodor argue that bootstrapping
is circular or underdetermined; Carey, Beck, Margolis and Laurence defend learning. The
dispute has sharpened but not closed.

33. Fodor's argument: if concept learning is hypothesis formation and confirmation, the
    learner must already be able to represent the hypothesis, so no learning process can
    increase expressive power; most lexical concepts are therefore innate, or acquired by a
    non-inferential process. In *LOT 2* he extends this to complex concepts and proposes
    that acquisition depends on non-cognitive biological processes. [Marr:C]
    [Evidence:theoretical]
    [@fodor1975language; @fodor1981present; @fodor1998concepts; @fodor2008lot]
34. Carey defends three theses: the initial state includes innate conceptual (not only
    perceptual) representations; development includes discontinuities yielding systems more
    powerful than their sources; and Quinian bootstrapping, which uses placeholder symbols
    (for example the memorised count list) whose meanings are fixed by their
    interrelations and then by analogy and induction, is a mechanism for that
    discontinuity. [Marr:A] [Evidence:review]
    [@carey2009origin; @carey2011precis; @carey2011concept]
35. Rips, Asmuth and Bloomfield argue that the inductive step of numerical bootstrapping
    ("the next word denotes one more") cannot pick out the natural-number sequence from
    non-equivalent sequences (for example cyclic ones), and that the restrictions needed to
    make it work render it unnecessary; true number concepts appear only with
    generalisations over all numbers. [Marr:C] [Evidence:formal]
    [@rips2006giving; @rips2008numerical]
36. Margolis and Laurence reply that, given a suitable initial representational system,
    the inductive inference can support larger integer concepts without further
    principles. [Marr:C] [Evidence:theoretical] [@margolis2008learn]
37. Leslie, Gelman and Gallistel argue that number concepts must support exact equality
    (perfect substitutability) and that an innate generative basis (the exact concept ONE
    plus a successor-like operation) is needed, compatible with real- or rational-valued
    magnitudes; this is a nativist alternative to bootstrapping from the count list.
    [Marr:C] [Evidence:theoretical] [@leslie2008generative]
38. In a review of Carey's book in the *Times Literary Supplement* (non-peer-reviewed),
    Fodor pressed the circularity objection. Rey develops it: analogy and bootstrapping can
    select among hypotheses only if the hypotheses are already expressible, and the
    selection problem is made vivid by Goodman's "grue" and the poverty of the stimulus.
    Rey nonetheless ends ecumenically: concepts can be both innate and learned, and
    learning can increase the child's psychological, though not semantic, expressive power
    [corrected by verifier].
    [Marr:C] [Evidence:theoretical] [@fodor2010woof] [UNVERIFIED] [@rey2014innate]
39. Carey replies that a theory of conceptual development must specify the innate
    repertoire, the differences between initial and mature states, and the transforming
    processes, and maintains that her account meets Fodor's challenges to show how learning
    can increase expressive power and to defeat mad dog nativism. [Marr:A]
    [Evidence:theoretical] [@carey2014learning]
40. Beck interprets bootstrapping so as to answer the circularity challenge: computational
    constraints, internal and external to the mind, can endow initially empty symbols with
    new conceptual roles and hence new contents. [Marr:A] [Evidence:theoretical]
    [@beck2017bootstrapping]
41. Margolis and Laurence argue that Fodor fails to show concept learning impossible, that
    his biological account of acquisition is unworkable, and that there are many workable
    models of concept learning; their 2024 monograph develops a rationalist (strongly
    nativist but pro-learning) account and traces the evolution of Fodor's case against
    concept learning. [Marr:C/A] [Evidence:theoretical]
    [@laurence2002radical; @margolis2011learning; @laurence2024building]
42. Buijsman argues that for number concepts specific, empirically motivated hypotheses can
    be tested without already possessing the target concepts, so Fodor's argument fails
    for mathematical concepts, given a neo-logicist view of abstraction principles.
    [Marr:C] [Evidence:theoretical] [@buijsman2021acquiring]
43. Piantadosi, Tenenbaum and Goodman present a LoT model that learns number-word meanings
    by composing a preselected set of primitive operations (15, on Rips and colleagues'
    count; inference framing out of scope) and claim that it makes bootstrapping
    computationally and philosophically well-founded and answers Rips and colleagues'
    earlier critique, since modular (Mod-N) alternatives are representable but less
    probable hypotheses [corrected by verifier]. Rips and colleagues reply that the learned
    concept is not discontinuous with the primitives, so the model "accords better with"
    Fodor's claim that learning does not increase expressive power, and its partial
    knowledge is consistent with infinitely many non-standard meanings (for example
    integers that stop after ten or loop back to one). [Marr:C/A] [Evidence:computational]
    [@piantadosi2012bootstrapping; @rips2013statistical]
44. Spelke offers a third route: natural number is constructed when the compositional
    semantics of natural language combines the outputs of core systems for small exact
    sets and approximate magnitude (detail in 06). [Marr:A] [Evidence:review]
    [@spelke2017core]

**Stakes.** Whether a symbolic mind can increase its expressive power through learning, and
therefore whether human conceptual repertoires require an innate base as rich as the adult
repertoire. This is the central learnability question for any LoT.

**What would decide it.** A formal specification of bootstrapping that provably yields a
system with greater expressive power than its inputs without presupposing it (or a proof
that no such specification exists, given a fixed definition of expressive power); and
developmental evidence on whether children's first successor-function generalisations
(06) depend on exposure to a recursive count-list syntax.

**Status.** Unresolved; the debate has converged on the definition of "expressive power"
and on whether placeholder symbols plus constraints count as new primitives
[@beck2017bootstrapping; @rey2014innate]. Developmental facts are largely agreed (06);
their interpretation is not.

*Inferences (this note).* Rey's and Rips's objections concern the computational level (what
the learner's hypothesis space can contain), whereas Carey's evidence is at the
algorithmic level (which representations children use, in what order). Unless both sides
fix a shared formal notion of expressive power, developmental data cannot settle the
issue, which is Rey's point.

*Gaps.* Fodor's TLS review was confirmed bibliographically (8 October 2010, pp. 7-8) but not
read. No formal proof either way was located.

### D5. Analog magnitudes versus discrete symbols; iconic versus discursive formats

**Takeaway.** Gallistel and Gelman treat magnitudes as symbols for real numbers in an
arithmetic system shared across species; Carey treats the approximate number system (ANS)
as analog and iconic, unable to represent exact integers; Clarke and Beck argue that it
represents rational numbers. A parallel debate concerns perception: Block argues that
perception is entirely iconic and non-propositional, whereas Quilty-Dunn and Green argue
for "perceptual pluralism", with discursive object files. Fodor himself argued that iconic
representations exist and lack canonical decomposition. The question is how many formats
a symbolic architecture contains and where the border between them lies.

45. Gallistel and Gelman propose that a non-verbal counting process represents countable
    quantities by magnitudes with scalar variability, identical to those representing
    continuous quantities such as duration; because the discrete incrementing process
    defines next magnitudes, these mental magnitudes are combined arithmetically, so that
    "the primitive machinery for arithmetic processing works with real numbers".
    [Marr:A] [Evidence:review] [@gallistel2000nonverbal]
46. Carey holds that core cognition, including the ANS, has iconic or analog format; the ANS
    is approximate and does not represent exact cardinal values, and exact representation
    of small sets (parallel individuation) is limited to about three or four items, which is
    why integers must be constructed by bootstrapping (D4). [Marr:A] [Evidence:review] [@carey2009origin]
47. Beck argues that analog magnitude states violate the Generality Constraint (they do not
    recombine systematically) and therefore have nonconceptual content, so nonconceptual
    content extends into cognition, not only perception; whether a state is conceptual is
    therefore largely an empirical question about its neural format; he also offers an
    introduction to the format, content and computations of these representations.
    [Marr:A] [Evidence:theoretical]
    [@beck2012generality; @beck2015analogue]
48. Clarke and Beck argue in a BBS target article that critiques of the number sense (from
    congruency, confounds and imprecision) fail and that the ANS represents numbers, both
    natural and rational, rather than "numerosities" or other substitutes; in their reply
    to 26 commentaries they defend rational but not irrational numbers as its content,
    which places them between Gallistel and Gelman (reals) and Carey (no exact number).
    [Marr:C/A] [Evidence:review] [@clarke2021number; @clarke2021numbers]
49. Maley argues that the analog/digital distinction is not the continuous/discrete
    distinction, so analog representation need not be continuous. [Marr:A]
    [Evidence:theoretical] [@maley2011analog]
50. Fodor argues that iconic representations differ from discursive ones in lacking a
    canonical decomposition into constituents (every part of an icon represents part of
    what the whole represents) and that some perceptual representation is iconic and
    nonconceptual. [Marr:A] [Evidence:theoretical] [@fodor2007revenge]
51. Quilty-Dunn argues for perceptual pluralism: perception delivers several formats,
    including iconic (image-like, analog) representations and discursive (language-like,
    digital) object representations; Green and Quilty-Dunn argue that object files have a
    non-iconic, propositional format with discrete symbols for separate features stored in
    separate slots. [Marr:A] [Evidence:theoretical]
    [@quiltydunn2020perceptual; @green2021object]
52. Block argues that perception is constitutively iconic, nonconceptual and
    nonpropositional, whereas cognition does not have these properties constitutively
    [corrected by verifier], and replies to Quilty-Dunn, Porot and
    Mandelbaum that their evidence for LoT structure in perceptual object representations
    concerns perceptual working memory, which contains remnants of iconic percepts "in a
    discursive envelope". [Marr:A] [Evidence:theoretical]
    [@block2023border; @block2023perception]
53. The older imagery debate is the same format question for imagination: Pylyshyn argues
    that apparent depictive properties of images reflect tacit knowledge, not the
    architecture; Pearson and Kosslyn argue that recent evidence shows humans use at least
    one non-propositional, depictive format and that the debate should move on to
    cataloguing formats. [Marr:A/I] [Evidence:review]
    [@pylyshyn2002mental; @pearson2015heterogeneity]

**Stakes.** Whether discrete symbols are the only representational currency of cognition,
and therefore whether symbolic computation is the whole of cognition or one format among
several that must be interfaced.

**What would decide it.** Behavioural signatures that distinguish formats (for example
whether ANS representations support exact substitution, or whether object-file features
are lost independently rather than holistically); demonstrations of arithmetic operations
that the ANS supports or fails to support (for example division yielding ratios versus
irrational quantities); and neural evidence on whether representations of a single
property are coded by monotonic magnitude (analog) or by combinatorial codes.

**Status.** Active. The existence of more than one format is now widely accepted inside the
camp [@quiltydunn2020perceptual; @fodor2007revenge], and from the depictive side of the
imagery debate Pearson and Kosslyn argue that at least one non-propositional format exists
[@pearson2015heterogeneity] [corrected by verifier]; the disputes concern which systems
use which format (perception versus working memory; ANS content)
[@block2023perception; @clarke2021numbers].

*Inferences (this note).* Gallistel's treatment of magnitudes as symbols in a read/write
memory (D8) is the most radical "discrete-symbol" position: on it, an analog magnitude is
simply a number-like symbol with noise. Carey and Beck treat analog format as a different
kind of representation with different combinatorial properties. The two positions make
different predictions about systematic recombination of magnitudes with arbitrary
predicates.

*Gaps.* Commentaries in the Philosophy and Phenomenological Research symposium on Block's
book were located but not read; Block's replies were not located.

### D6. One Language of Thought versus many

**Takeaway.** Fodor's LoT is a single, amodal Mentalese. Dehaene and colleagues propose
multiple internal languages of thought, each discretising a domain (geometry, number,
music, sequences) with a small symbol set and recursive composition, realised outside the
classical language network. Mandelbaum and colleagues and Quilty-Dunn, Porot and
Mandelbaum find LoT-like structure across systems but also diversity across systems,
developmental stages and species, which they present as open problems.

54. Dehaene and colleagues propose that humans possess "multiple internal languages of
    thought", akin to computer languages, each characterised by discretisation of a domain
    with a small set of symbols and recursive composition into "mental programs"; minimum
    description length in these languages predicts human behaviour and brain activity,
    whereas non-human primate data fit simpler non-symbolic models; the languages rely on
    cortical circuits distinct from classical language areas. [Marr:A/I]
    [Evidence:review] [@dehaene2022symbols]
55. Dehaene, Sablé-Meyer and Ciccione extend the proposal to argue that exact number may
    originate from a LoT shared by geometry and arithmetic, with primitives of repetition,
    concatenation and recursive embedding, an alternative to both bootstrapping from the
    count list and refinement of the ANS (D4, D5). [Marr:C/A] [Evidence:review]
    [@dehaene2025origins]
56. Quilty-Dunn, Porot and Mandelbaum identify six core properties of LoTs (discrete
    constituents, role-filler independence, predicate-argument structure, logical
    operators, inferential promiscuity, abstract content), argue that they cluster in
    perception, development, comparative and social cognition, and grant that the mind may
    contain many formats; their reply treats the LoT hypothesis as a working hypothesis with
    specific empirical questions. [Marr:A] [Evidence:review]
    [@quiltydunn2023best; @quiltydunn2023language]
57. Mandelbaum and twelve co-authors argue that emerging research supports the LoT
    hypothesis but "uncovers diversity in LoTs across cognitive systems, stages of
    development, and species", and formulate open questions about which rules and
    representations distinguish one LoT from another. [Marr:A] [Evidence:theoretical]
    [@mandelbaum2022problems]
58. Camp argues that maps are a representational format with combinatorial structure
    different from sentences, so systematic, compositional thought need not be sentential.
    [Marr:A] [Evidence:theoretical] [@camp2007thinking]
59. Frankland and Greene's review of the neural evidence finds distinct but complementary
    map-like representations in subregions of the default mode network and sentence-like
    representations of conceptual relations, framing both as candidate components of the
    brain's LoT. [Marr:I] [Evidence:review] [@frankland2020concepts]

**Stakes.** Whether the symbolic architecture has one syntax and vocabulary across domains
(which would make cross-domain inference trivial) or several (which would need translation
or a common workspace; link to D1).

**What would decide it.** Evidence on cross-domain transfer: if domain-specific LoTs are
distinct, learning a primitive in one (for example "repeat with variation" in geometry)
should not automatically transfer to another (tone sequences) unless a shared primitive is
posited; and neural evidence on whether domain-specific LoTs share a common representational
code (for example cross-decoding of abstract structure across domains).

**Status.** Open and recently formulated as a research programme [@mandelbaum2022problems;
@dehaene2022symbols]. The Dehaene proposal is close to the Parallel Architecture's
pluralism (D2) and in tension with Fodor's single Mentalese.

*Inferences (this note).* "Many LoTs" is ambiguous between many vocabularies over one shared
combinatorial syntax (Dehaene's shared primitives of repetition and embedding suggest this)
and genuinely different syntaxes (Camp's maps). These need different tests.

*Gaps.* No direct cross-domain transfer test of Dehaene's shared primitives was located.

### D7. The relation between natural language and thought

**Takeaway.** Four positions coexist inside the camp: (a) Chomsky: the internal language
(I-language, Merge) is primarily an instrument of thought, with externalisation for
communication secondary; (b) Fodor and Gallistel: a LoT is prior to and independent of
natural language; (c) Spelke and Carruthers: natural language is the medium that combines
the outputs of encapsulated core systems or modules; (d) Fedorenko, Varley and colleagues
(outside the camp's theoretical frame but supplying key evidence): complex thought survives
loss of language. The dissociation evidence strongly favours (b) over (c) for adult thought;
how it bears on (a) depends on whether I-language is identified with the perisylvian
language network.

60. Berwick and Chomsky argue that language is primarily an internal system for
    constructing hierarchically structured thought, with externalisation for communication
    an ancillary process; Everaert et al. argue that linguistic computation operates on
    hierarchical structures, not linear strings. [Marr:C] [Evidence:theoretical]
    [@berwick2016why; @everaert2015structures]
61. Gallistel reviews animal evidence that abstract, predicate-argument-like symbolic
    representations supporting complex inference are evolutionarily ancient, and concludes
    that what is unique to humans is the ability to translate them into a communicable
    symbol system of comparable power; this is Fodor's LoT-first view applied across
    species. [Marr:A] [Evidence:comparative]
    [@gallistel2011prelinguistic; @fodor1975language]
62. Carruthers distinguishes strong and weak versions of the cognitive-function-of-language
    thesis and proposes that natural language is the medium of non-domain-specific thinking,
    integrating the outputs of conceptual modules. [Marr:A] [Evidence:theoretical]
    [@carruthers2002cognitive]
63. Hermer-Vazquez, Spelke and Katsnelson found that adults performing verbal (but not
    rhythmic) shadowing failed to conjoin geometric and featural cues to reorient,
    interpreted as language serving online to combine core-system outputs. [Marr:A]
    [Evidence:behavioural] [@hermervazquez1999sources; @spelke2003makes]
64. The shadowing result was obtained in incidental learning but not with explicit
    instructions; spatial shadowing also disrupted feature use; and in a larger room
    neither secondary task impeded it, which Ratliff and Newcombe take to show that
    language is not necessary; Hupbach and colleagues likewise found no verbal-shadowing
    effect in a large square room but an effect of spatial shadowing. [Marr:A]
    [Evidence:behavioural] [@ratliff2008language; @hupbach2007spatial]
65. Three men with large left perisylvian lesions and severe agrammatism solved
    calculations requiring recursiveness and structure-dependent operations (bracket
    equations). [Marr:A/I] [Evidence:lesion] [@varley2005agrammatic]
66. Logical inferences with sentential connectives recruited frontal "core" deduction
    regions, whereas matched linguistic inferences recruited perisylvian language regions,
    which the authors interpret as logical inference not being embedded in natural
    language. [Marr:I] [Evidence:neuroimaging] [@monti2009boundaries]
67. Reviews of global aphasia and fMRI report preserved arithmetic, logic, theory of mind,
    music and navigation despite near-total language loss, and little or no engagement of
    the language network during non-linguistic tasks [corrected by verifier]; Fedorenko,
    Piantadosi and Gibson conclude that language is not a prerequisite for complex thought,
    "including symbolic thought". [Marr:I]
    [Evidence:review] [@fedorenko2016language; @fedorenko2024language]
68. Kean and colleagues report that the language network is not engaged during inductive
    and deductive logical reasoning and that patients with severe aphasia show intact
    logical reasoning, and conclude that "the language of thought is not natural
    language". [Marr:I] [Evidence:neuroimaging] [Evidence:lesion] [@kean2026evidence]
69. Watumull's Chomskyan rejoinder to Fedorenko et al. argues that language is not "for"
    communication: it creates thoughts, "primarily for communicating with oneself".
    [Marr:C] [Evidence:theoretical] [@watumull2024language]

**Predictions and evidence.** Position (b) predicts double dissociation of structured
thought and language; this is observed [@varley2005agrammatic; @monti2009boundaries;
@kean2026evidence; @woolgar2018fluid]. Position (c) predicts that blocking language online
should block cross-domain conjunction; the landmark shadowing result did not survive
manipulations of room size and instructions [@ratliff2008language; @hupbach2007spatial].
Position (a) predicts that loss of the generative procedure should impair structured
thought; whether perisylvian damage destroys that procedure or only its externalisation is
not settled by the lesion data.

**Status.** The adult dissociation evidence is robust and has moved most of the camp toward
(b); (c) survives mainly as a developmental hypothesis (language as a constructor of new
representations; 06); (a) is not refuted but is underspecified at the implementational level.

*Inferences (this note).* The (a)-(b) dispute partly turns on terminology: if "language" in
Chomsky's sense is the internal generative procedure, and if that procedure is shared by
logic and arithmetic outside the perisylvian network (Dehaene's view; D6), then (a) and (b)
converge on a language-independent recursive LoT. A neural signature of Merge outside the
language network would test this (02).

*Gaps.* No published response from Spelke's group to the larger-room failures was located.

### D8. Memory substrate (summary; detail in 08)

**Takeaway.** Gallistel argues that a symbolic architecture needs an addressable read/write
memory that stores numbers (durations, distances, rates) in a form available to
computation, and that synaptic weights are not such a memory, so the engram is probably
intracellular and molecular. Circuit and engram researchers locate memory in ensembles and
their connectivity. Both sides now cite the same optogenetic and cerebellar data.

70. Gallistel and King argue that computation requires symbols written to and read from an
    addressable memory, which associative synaptic plasticity cannot supply. [Marr:A/I]
    [Evidence:theoretical] [@gallistel2009memory]
71. In ferret cerebellar Purkinje cells trained by direct parallel-fibre stimulation, with
    interneurons blocked, cells learned an adaptively timed response over hundreds of
    milliseconds without temporally patterned input, so the timing mechanism is intrinsic
    to the cell. [Marr:I] [Evidence:neurophysiological] [@johansson2014memory]
72. Gallistel argues from this result that it is much easier to formulate a hypothesis about
    how quantitative information is coded if the engram is a cell-intrinsic molecular
    mechanism than if it consists of altered synaptic conductances, and that the
    information-carrying symbols of the engram, being rapidly generated in computation,
    are molecules; he sketches a two's-complement fixed-point number code whose
    implementation he finds easier to imagine in polynucleotides than in plastic synapses
    [corrected by verifier]. [Marr:I] [Evidence:theoretical]
    [@gallistel2017coding; @gallistel2021physical; @gallistel2018finding]
73. Engram cells in mice retained memory under protein-synthesis-inhibitor amnesia
    (optogenetic activation restored retrieval) even though synaptic strengthening was
    absent; retrieval correlated with retained engram-cell-specific connectivity, and Ryan
    et al. propose that this connectivity pattern stores the memory while strengthened
    synapses serve its natural retrieval [corrected by verifier];
    Josselyn and Tonegawa's review concludes that the findings "are beginning to define an
    engram as the basic unit of memory" [corrected by verifier].
    [Marr:I] [Evidence:neurophysiological] [@ryan2015engram; @josselyn2020memory]
74. Langille and Gallistel lay out the contest between an associative/connectionist
    conception (memory as reinstated activity patterns routed through engram circuits) and
    a computational/representational conception (memory in information-conveying
    intracellular structures), and list unresolved questions for each; Trettenbrein asks
    whether a "paradigm shift" away from the synapse is under way. [Marr:I]
    [Evidence:review] [@langille2020locating; @trettenbrein2016demise]

**Status.** Unresolved; the Ryan et al. result is read by circuit theorists as evidence for
connectivity-based storage and by Gallistel as evidence that synaptic strength is not the
store. No molecular read/write code for a specific learned quantity has been demonstrated
(08).

### D9. The role of association inside symbolic architectures

**Takeaway.** Gallistel rejects the associative conceptual framework, and doubts that the
Hebbian synapse is the mechanism of learning, in favour of computation over remembered
quantities (intervals, rates) held in read/write memory; the cited sources treat
associative-learning phenomena as data to be explained in that framework, not as non-existent
[corrected by verifier]. Pinker's Words and Rules model keeps an associative memory for
irregular forms alongside a symbolic default rule. Marcus endorses hybrid systems in which
algebraic rules over variables coexist with learned statistics. Inside the rule camp, Yang
and Albright and Hayes reject the associative half of the dual route in favour of more
rules, and Embick and Marantz derive irregulars by grammatical rules that consult stored
stem lists rather than by retrieving whole stored forms [corrected by verifier].

75. Gallistel and Gibbon recast conditioning as the learning of temporal intervals and
    their reciprocals, rates, which drive behaviour through decision processes, and
    contrast this framework with the associative one [Marr:C/A]; Gallistel and Matzel
    conclude that the properties of long-term potentiation do not explain the fundamental
    properties of associative learning and, from an information-processing perspective in
    which learning is mediated by computations committed to the principles of the domains
    where domain-specific mechanisms operate, argue for a change in the conceptual
    framework within which neuroscientists study learning mechanisms [Marr:I]
    [corrected by verifier]. Linking inference (this note's): if conditioning consists in
    storing intervals and rates for later decisions, the learning mechanism must store
    those quantities, which is the property Gallistel and Matzel find LTP lacks.
    [Evidence:review] [@gallistel2000time; @gallistel2013neuroscience]
76. Pinker and Prince's analysis of a pattern-associator model of the English past tense
    (the target) identified failures that a symbolic rule plus a memorised lexicon avoids;
    Pinker's Words and Rules theory keeps both a rule ("add -ed to a Verb") and an
    associative memory for irregulars. [Marr:A] [Evidence:computational]
    [@pinker1988language; @pinker1999words; @pinker2002past]
77. Marcus and colleagues identify 21 circumstances in which the English regular past-tense
    suffix applies as the default "whenever memory access fails" (for example novel,
    unusual-sounding, and rootless and headless derived words), and show that the German
    participle -t and plural -s, though they apply to a small minority of verbs and nouns,
    behave in the same way as defaults, corroborated by two rating experiments on novel
    German words; default status therefore does not depend on type frequency
    [corrected by verifier]. [Marr:A] [Evidence:behavioural]
    [@marcus1995german]
78. Patients with posterior aphasia and Alzheimer's disease made more errors on irregular
    than on regular and novel verbs, whereas patients with anterior aphasia and Parkinson's
    disease showed the opposite, which Ullman and colleagues map onto a declarative lexicon
    and a procedural grammar. [Marr:A/I] [Evidence:lesion] [@ullman1997neural]
79. Albright and Hayes found that wug-test ratings of novel regular pasts, not only
    irregulars, depend on the phonological shape of the stem, which a single regular rule
    cannot explain; a purely analogical model also failed, and a model with multiple
    stochastic rules and no analogy fit best. [Marr:A] [Evidence:behavioural]
    [Evidence:computational] [@albright2003rules]
80. Embick and Marantz, commenting on a later aphasia study by Ullman and colleagues, argue
    from Distributed Morphology that irregular pasts are not stored as unanalysed wholes:
    every past tense is built by the grammar as Verb plus [past], irregulars additionally
    consulting stored lists of the stems that take a given affix or stem change, so the
    aphasic dissociations do not decide against a single grammar [corrected by verifier]
    (checked against the authors' March 2000 draft only; the published comment could not
    be accessed, and the draft calls the stem lists, which it takes to be organised by
    phonological similarity, part of "a dual system view"; see the addendum, R62);
    and Yang's Tolerance Principle treats productivity of all rules, including minor ones,
    as determined by the number of exceptions they tolerate, rather than by a rule versus
    associative memory division. [Marr:A] [Evidence:theoretical]
    [@embick2005cognitive; @yang2016price]
81. Marcus argues that cognition requires algebraic rules over variables and
    representations of individuals, and that these can be combined with learned
    statistical knowledge in hybrid systems; infant rule-learning experiments (05) are a
    key piece of evidence; he later advocates hybrid neurosymbolic AI (preprint,
    non-peer-reviewed). [Marr:A] [Evidence:theoretical]
    [@marcus2001algebraic; @marcus1999rule; @marcus2020next]

**Stakes.** Whether symbolic architectures need any associative component at all, and if so
where it sits (lexical storage only, or also in learning).

**What would decide it.** For morphology: whether stem-similarity effects on regulars
[@albright2003rules] are produced by multiple stochastic rules or by an associative
component; for learning: whether timing and rate data in conditioning can be fitted by a
computational model without associative strengths across the full range of paradigms.

**Status.** Unresolved; the dual route remains the best-known symbolic model, but the
strongest current challenges to it come from inside the rule camp, not from associationism
[@albright2003rules; @embick2005cognitive].

### D10. Neurosymbolic integration and implementation

**Takeaway.** Fodor and Pylyshyn argued that connectionism either implements a classical
architecture or fails to explain systematicity. Smolensky's integrated connectionist/
symbolic architecture (tensor-product representations; *The Harmonic Mind*) claims that
symbolic structure exists at a higher level of description of continuous computation.
Fodor and McLaughlin replied that tensor-product constituents are not causally
efficacious tokens, so systematicity is not explained. The debate has returned with
networks trained to be systematic and with mechanistic analyses of symbol-like circuits
(12).

82. Fodor and Pylyshyn argue that systematicity and productivity require constituent
    structure with structure-sensitive processes; a connectionist network either implements
    such a classical architecture (and is then only an implementation theory) or cannot
    explain these properties. [Marr:A/I] [Evidence:theoretical]
    [@fodor1988connectionism]
83. Smolensky's subsymbolic paradigm treats rule-governed symbolic competence as an
    approximate higher-level description of massively parallel soft-constraint satisfaction
    in networks, and his tensor-product binding of fillers to roles shows how symbolic
    structures can be represented as vectors in which constituents are superimposed
    [corrected by verifier]. [Marr:A/I] [Evidence:formal]
    [@smolensky1988proper; @smolensky1990tensor]
84. Fodor and McLaughlin argue that in tensor-product representations the constituents of a
    complex representation are not tokened when it is tokened, so they cannot be causally
    efficacious in processing, and systematicity is not explained as a nomological
    consequence of the architecture; McLaughlin later restates and defends the systematicity
    challenge, arguing that thought is systematic and that connectionism must meet the
    challenge if it is to offer an adequate alternative to the LoT hypothesis
    [corrected by verifier]. [Marr:A] [Evidence:theoretical]
    [@fodor1990connectionism; @mclaughlin2009systematicity]
85. Smolensky and Legendre's Integrated Connectionist/Symbolic architecture treats symbolic
    (optimality-theoretic) grammar as a higher-level description of harmony maximisation
    in networks; Smolensky and colleagues later argue that "neurocompositional computing"
    respects both compositionality and continuity. [Marr:A/I] [Evidence:theoretical]
    [@smolensky2006harmonic; @smolensky2022neurocompositional]
86. Kazanina and Poeppel argue that the neural ingredients for a LoT (discrete,
    role-bound, compositional codes) are available, citing cell types in the rodent
    hippocampal navigation system (border, object and head-direction cells). [Marr:I]
    [Evidence:review] [@kazanina2023neural]
87. Lake and Baroni report that a standard network trained by meta-learning on a stream of
    compositional tasks matched human systematic generalisation in an instruction-learning
    paradigm, presented as answering Fodor and Pylyshyn; Pavlick argues that whether LLMs
    can serve as models of human language depends on their underlying competence, so the
    debate should turn on empirical characterisation of their representations and
    processing algorithms, and that recent empirical trends undermine the common assumption
    that LLMs lack symbolic structure (or grounding), so negative conclusions are premature
    [corrected by verifier]. Mechanistic evidence is reviewed in 12. [Marr:A]
    [Evidence:computational] [@lake2023human; @pavlick2023symbols]

**Stakes.** Whether symbolic theories are theories of a level (compatible with any
implementation that realises them) or rival architectures; and whether evidence of
symbol-like structure inside trained networks vindicates or undermines classical claims.

**What would decide it.** By the Fodor-McLaughlin criterion, evidence that systematic
behaviour in a network is a nomological consequence of its architecture rather than of its
training distribution; mechanistic evidence (12) that discrete constituents are tokened and
causally used (for example by interventions on role and filler subspaces) would meet the
criterion and would count as implementation of a classical architecture.

**Status.** Unresolved; both sides can claim emergent symbolic circuits (12): as vindication
(the network implements the classical algorithm) or as undermining (symbols are emergent
approximations). No peer-reviewed reply from the classical camp to Lake and Baroni was
located.

*Inferences (this note).* Lake and Baroni's systematicity is induced by a training curriculum
generated from symbolic grammars; on Fodor and McLaughlin's criterion this shows that
systematicity can be trained, not that it follows from the architecture. Fodor and
Pylyshyn already granted that a network implementing a classical architecture would be
acceptable as implementation, which is the position of the charter (§4.1).

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------|------|--------|
| cosmides1989logic | Wason selection task | Adults | Rule framed as social contract vs descriptive | Better performance when violations are cheating | Content-specific reasoning procedures (massive-modularity evidence) | A | contested (interpretation; see fodor2000mind) |
| hermervazquez1999sources | Disoriented search with dual task | Adults | Verbal vs rhythmic shadowing | Verbal shadowing blocks geometry-feature conjunction | Language as online combinatorial medium (D7) | A | contested (effect found with incidental but not explicit instructions, and absent in larger rooms: ratliff2008language; hupbach2007spatial) [corrected by verifier] |
| ratliff2008language | Disoriented search with dual task | Adults | Instructions; verbal vs spatial shadowing; room size | Effect only with incidental learning; spatial shadowing also disrupts; no effect in larger room | Language not necessary for cue conjunction | A | replicated (hupbach2007spatial) |
| varley2005agrammatic | Calculation incl. bracket equations | 3 men, severe agrammatic aphasia | Recursive, structure-dependent arithmetic | Intact | Recursive computation survives loss of grammar (D7) | A/I | replicated (see 06) |
| monti2009boundaries | fMRI, logical vs linguistic inference | Healthy adults | Connective-based vs syntactic inferences | Disjoint networks | Deduction not embedded in natural language | I | replicated (kean2026evidence) |
| kean2026evidence | fMRI and aphasia, inductive and deductive logic | Healthy adults; patients with severe aphasia | Logic tasks | No language-network engagement; intact logic in aphasia | LoT is not natural language | I | single study (recent) |
| woolgar2018fluid | Lesion-symptom mapping | 80 patients | MD-weighted vs language-weighted lesion volume | MD damage predicts fluid-intelligence loss; language damage does not | Domain-general reasoning not language-based (D1, D7) | I | single study |
| fedorenko2013broad | Single-subject fMRI | Healthy adults | Arithmetic, working memory, inhibition | Same voxels engaged across tasks, beside specialised regions | Domain-general medium coexists with specialised regions | I | single study; consistent with earlier group-level evidence reviewed in duncan2010multiple [corrected by verifier] |
| cogitate2025adversarial | Preregistered adversarial fMRI/MEG/iEEG | 256 participants (healthy volunteers; epilepsy patients for iEEG) [corrected by verifier] | Stimulus duration, task relevance | Onset ignition but no offset ignition; limited prefrontal content | Challenges to GNW as broadcast medium | I | contested (naccache2025gnw) |
| everett2005cultural | Field description | Pirahã speakers | None (descriptive) | Claimed absence of embedding, number, quantifiers | Challenge to universality of recursion | C | contested (nevins2009piraha) |
| futrell2016corpus | Corpus analysis | Pirahã natural speech | Search for embedding diagnostics | No unambiguous embedding; consistent with regular language | Surface recursion not attested in this corpus | C | single study |
| rips2006giving | Formal analysis of bootstrapping | n/a | Inductive "next number" step | Underdetermines natural-number structure | Limits of bootstrapping (D4) | C | contested (margolis2008learn) |
| rips2013statistical | Formal critique of a LoT learning model | n/a | Model's learned concepts vs primitives | No increase in expressive power; non-standard meanings consistent | Fodorian limit on learning | C/A | single study |
| marcus1995german | Inflection judgements and corpus | German speakers | Default contexts, frequency | English regular suffix applies as default in 21 circumstances; German -t and -s behave as defaults despite low type frequency [corrected by verifier] | Rule over variable "Verb" (D9) | A | single study (multiple analyses) |
| ullman1997neural | Past-tense production | Aphasia, Alzheimer's, Parkinson's, Huntington's patients | Regular, irregular, novel verbs | Double dissociation | Rule vs lexical memory at neural level | A/I | contested (embick2005cognitive, commenting on a later Ullman et al. aphasia study) [corrected by verifier] |
| albright2003rules | Wug-test ratings and model comparison | English speakers | Phonological shape of novel stems | Similarity effects for regulars; multiple stochastic rules fit best | Rules without associative route (D9) | A | single study |
| johansson2014memory | In vivo Purkinje recording with direct stimulation | Ferrets | Parallel-fibre stimulation; interneurons blocked | Cell-intrinsic learned timing | Memory of a quantity inside a cell (D8) | I | single study (follow-ups in 08) |
| ryan2015engram | Optogenetic engram reactivation | Mice | Protein-synthesis-inhibitor amnesia | Retrieval restored without synaptic strengthening | Storage not in synaptic strength (disputed reading) | I | contested |
| lake2023human | Instruction-learning; meta-learning model | Adults and networks | Novel compositions of known primitives | Meta-trained network matches human systematicity | Systematicity can be trained (D10) | A | single study |

## Challenges and responses

1. **Fodor's globality argument against classical central cognition.** Challenge (from
   inside): the argument is self-defeating or unsound [@ludwig2008fodor;
   @samuels2010classical]. *Fodor's position:* classical computation is local; abduction is
   global [@fodor2000mind; @fodor2005reply]. Unresolved.
2. **GNW as a domain-general medium.** Challenge: the COGITATE collaboration reports no
   offset ignition and limited prefrontal content [@cogitate2025adversarial]. *Response:*
   onset ignition and frontal-sensory synchronisation confirmed; the central GNW claim was
   not testable with clearly visible stimuli [@naccache2025gnw].
3. **Language as combinatorial glue (Spelke, Carruthers).** Challenge: the verbal-shadowing
   effect fails with explicit instructions and in larger rooms, and spatial shadowing also
   disrupts [@ratliff2008language; @hupbach2007spatial]; adult structured thought survives
   aphasia [@varley2005agrammatic; @kean2026evidence]. *Response:* the position is
   reformulated as developmental (language builds new representations, 06)
   [@spelke2017core]; no direct published reply to the room-size failures was located.
4. **Recursion as universal (HCF).** Challenge: Pirahã [@everett2005cultural;
   @everett2009piraha]; corpus finds no unambiguous embedding [@futrell2016corpus].
   *Response:* re-analysis finds embedding [@nevins2009piraha]; FLN concerns a recursive
   generative capacity, not embedding in every language [@watumull2014recursion].
5. **Single-step Merge.** Challenge: computational atomicity does not imply a single
   evolutionary step [@martins2019language]. *Response:* proposed intermediate operations
   fail formally [@berwick2019all].
6. **Bootstrapping.** Challenge: circularity and underdetermination [@rips2006giving;
   @rey2014innate] [@fodor2010woof] [UNVERIFIED]. *Response:* Carey [@carey2014learning]; Beck's
   constraint-based interpretation [@beck2017bootstrapping]; Margolis and Laurence
   [@margolis2008learn; @margolis2011learning].
7. **Encapsulated perception.** Challenge: many reported top-down effects. *Response:* none
   survives scrutiny of a few pitfalls [@firestone2016cognition; @pylyshyn1999vision].
8. **Dual-route morphology.** Challenge (inside the camp): similarity effects for regulars
   [@albright2003rules]; single-grammar alternatives [@embick2005cognitive;
   @yang2016price]. *Response:* no specific published reply to Albright and Hayes was
   located in this search; the dual-route model allows some regular forms to be stored in
   lexical memory [@pinker2002past], which is one way stem-similarity effects on regulars
   could arise (this note's inference, not a checked claim of the source).
9. **Systematicity in networks.** Target (one sentence): meta-learned networks reproduce
   human systematic generalisation [@lake2023human]. *Classical response:* systematicity
   must follow from architecture, not training; tensor-product constituents are not causally
   efficacious tokens [@fodor1990connectionism; @mclaughlin2009systematicity].
10. **Molecular memory.** Challenge: engram connectivity stores memory under amnesia
    [@ryan2015engram; @josselyn2020memory]. *Response:* synaptic strength is not the
    store; a coding hypothesis for quantities is much easier to formulate if the engram is
    intracellular and molecular [corrected by verifier] [@gallistel2017coding;
    @gallistel2021physical].

## Internal debates

| Debate | Position A (proponents) | Position B (proponents) | Landmark exchange | Decisive evidence | Status |
|--------|-------------------------|-------------------------|-------------------|-------------------|--------|
| D1 Architecture | Modular input, non-modular central (Fodor; Samuels's library model; Schneider) | Massive modularity (Tooby, Cosmides, Sperber, Pinker, Carruthers, Barrett) | Fodor 2000 / Pinker 2005 / Fodor 2005; Carruthers 2006 / Machery 2008 | Tractable relevance-sensitive algorithm; causal role of a domain-general medium | Unresolved; specialised and general systems coexist |
| D1' Domain-general medium | Classical central processor (Fodor; Schneider, who models it on a global workspace [corrected by verifier]) | Workspace broadcast (Dehaene, Baars) or language (Carruthers, Spelke) | Shanahan and Baars 2005; COGITATE 2025 / Naccache 2025 | Cross-domain conjunction abolished by disrupting the medium | Unresolved |
| D2 FLN | Recursion only; Minimalism (Hauser, Chomsky, Fitch; Berwick) | Many language-specific components; Parallel Architecture, Simpler Syntax (Pinker, Jackendoff, Culicover) | Cognition 2005 exchange | Human- and language-specific non-recursive computation | Unresolved |
| D2' Pirahã | Lacks embedding (Everett; Futrell et al.) | Has embedding (Nevins, Pesetsky, Rodrigues) | Language 2009 exchange | Independent field elicitation | Unresolved |
| D3 Evolution | Gradual adaptation (Pinker, Bloom, Jackendoff, Progovac; Martins, Boeckx) | Single-step Merge (Berwick, Chomsky, Bolhuis, Tattersall) | PLoS Biology 2019 exchange | Formally coherent weaker-than-Merge operation; comparative and genetic data | Unresolved |
| D4 Concepts | Radical nativism (Fodor, Rey); principle-based (Rips); innate generative base (Leslie, Gelman, Gallistel) | Bootstrapping (Carey, Beck); learning with rich innate base (Margolis, Laurence) | Rey 2014 / Carey 2014; Rips 2006 / Margolis and Laurence 2008 | Formal account of expressive-power increase | Unresolved |
| D5 Formats | Magnitudes as symbols for reals (Gallistel, Gelman); perception partly discursive (Quilty-Dunn, Green, Mandelbaum) | Analog, nonconceptual ANS (Carey, Beck); rational content (Clarke, Beck); perception wholly iconic (Block) | BBS 2021 (Clarke and Beck); BBS 2023 (Block on Quilty-Dunn et al.) | Format signatures; arithmetic over ANS | Active; pluralism widely accepted |
| D6 LoTs | One Mentalese (Fodor) | Many LoTs (Dehaene; Mandelbaum et al.; Camp) | TiCS 2022; Cognitive Science 2022 | Cross-domain transfer; shared neural code | Open research programme |
| D7 Language and thought | Language as instrument of thought (Chomsky, Berwick, Watumull) | LoT prior to language (Fodor, Gallistel); language as glue (Spelke, Carruthers) | Nature 2024 (Fedorenko et al.) / Watumull 2024 | Neural signature of Merge outside the language network | Dissociation evidence favours LoT-first for adults |
| D8 Memory | Molecular read/write (Gallistel, King, Langille) | Engram circuits (Tonegawa, Josselyn, Ryan) | Langille and Gallistel 2020 | Molecular code for a learned quantity | Unresolved (see 08) |
| D9 Association | None (Gallistel) | Dual route (Pinker, Ullman); hybrid (Marcus); all rules (Albright, Hayes, Yang, Embick, Marantz) | Pinker and Prince 1988; Albright and Hayes 2003 | Source of regular-verb similarity effects | Unresolved |
| D10 Implementation | Classical: networks are mere implementation (Fodor, Pylyshyn, McLaughlin) | Integrated levels (Smolensky, Legendre) | Fodor and McLaughlin 1990 | Causal tokening of constituents in networks (12) | Unresolved |

## Open questions

- Does selective disruption of the multiple-demand network (lesion or stimulation) abolish
  cross-domain conjunction (for example geometry plus colour in reorientation) while
  leaving each single-domain inference intact? (D1)
- Do multiple-demand regions carry role-bound structured content, as shown by
  cross-condition decoding of agent and patient roles across content domains? (D1, D10)
- Can a non-recursive, human-specific and language-specific computation (for example in
  morphophonology) be demonstrated, falsifying "FLN = recursion"? (D2)
- Do independent field teams, using semantic diagnostics of embedding (scope of negation or
  quantifiers into complement clauses), find embedded clauses in Pirahã? (D2)
- Is there a formally coherent operation weaker than binary set formation that generates
  nested but not crossing dependencies, and is it attested in any non-human system? (D3)
- Can bootstrapping be stated as an algorithm whose output language has provably greater
  expressive power than its input, under a definition both Carey and Rey accept? (D4)
- Does the ANS support exact substitution or division into ratios in tasks where
  approximate and exact answers diverge? (D5)
- Are features in object files forgotten independently (slot-like, discursive) or
  holistically (iconic) when memory load is manipulated? (D5)
- Does learning a recursive primitive in one domain (geometry) transfer to another (tone
  sequences) at the level of minimum description length? (D6)
- Is there a neural signature of hierarchical structure building outside the perisylvian
  network that is engaged by logic and arithmetic and spared in agrammatic aphasia? (D7)
- Can a specific learned interval be read out from a molecular store in a single cell
  (for example Purkinje-cell timing) independently of synaptic connectivity? (D8)
- Do stem-similarity effects on regular past tenses survive control of lexical frequency,
  as multiple-rule models predict and dual-route models do not? (D9)
- In networks that generalise systematically, does ablating a putative role or filler
  subspace selectively abolish generalisation to novel role-filler combinations? (D10; 12)

## Addendum: honesty and verification pass (2026-12-07)

Items R16, R62 and R65 of `workflows/residuals_triage_2026-12-07.json`. Works new to this
note are recorded in `bibliography/verification/13_internal_debates_p90.json`; changed
fidelity and details for existing works are recorded in place in
`13_internal_debates_p2.json` (embick2005cognitive), `13_internal_debates_p3.json`
(gallistel2000time, gallistel2013neuroscience) and `13_internal_debates_p5.json`
(pavlick2023symbols). The D9 takeaway and findings 75 and 80 were corrected in place.

- **R16 (check): what Gallistel and Gibbon (2000) and Gallistel and Matzel (2013)
  support.** Outcome: confirmed for gallistel2000time, which is the source for
  "learning recast as computation"; corrected for the uses that rest on
  gallistel2013neuroscience alone or that say Gallistel rejects association
  "altogether" (fidelity of gallistel2013neuroscience in this note's record set to
  partially). Both full texts are closed (OpenAlex and Semantic Scholar list no open
  copy); the check used the PubMed abstracts. Gallistel and Gibbon draw earlier timing
  models of conditioning together on common foundations: conditioning "depends on the
  learning of the temporal intervals between events and the reciprocals of these
  intervals, the rates of event occurrence"; "remembered intervals and rates translate
  into observed behavior through decision processes whose structure is adapted to noise
  in the decision variables"; the models are timescale invariant; and the authors liken
  the framework to the psychophysical one and "contrast it with the associative
  conceptual framework". [Marr:C/A] [Evidence:review] [@gallistel2000time] Gallistel and
  Matzel write that the hypothesis linking synaptic modification to learning is
  plausible from the perspective of associative learning theory but "less so from an
  information-processing perspective", conclude that the properties of long-term
  potentiation "do not explain the fundamental properties" of associative learning, and
  "argue for a change in the conceptual framework within which neuroscientists approach
  the study of learning mechanisms in the brain". [Marr:I] [Evidence:review]
  [@gallistel2013neuroscience] Linking inference (this note's): the computational claim
  about what is learned (intervals and rates) [Marr:C/A] constrains the mechanism
  [Marr:I], because a store of quantities is then required, and LTP is argued not to have
  the properties of such a store. Neither abstract says that Gallistel rejects
  association altogether: Gallistel and Matzel compare "the properties of associative
  learning and memory" with those of LTP, so they treat associative-learning phenomena as
  data, reject the associative framework as their explanation, and find the Hebbian
  synapse hypothesis less plausible than an information-processing account. For Chapter 01 Table 4: cite the "learning recast as computation" cell to
  gallistel2000time ("conditioning recast as the learning of intervals and rates that
  drive decisions, set against the associative framework"), use gallistel2013neuroscience
  only for "LTP does not explain the fundamental properties of associative learning; a
  change of conceptual framework is needed", and read "None" as "none as explanatory
  framework". For Chapter 13 §10: replace "Gallistel rejects association altogether,
  recasting conditioning as computation of rates and intervals" with these two separately
  cited claims. Challenges to the timing account (timescale invariance is not exact in
  rats) and the reply are recorded in note 03 (Challenges and responses, item 6); they do
  not bear on the citation question here.
- **R62 (check): Embick and Marantz (2005) against the published comment.** Outcome:
  unverifiable against the published text; the characterisation is retained as checked
  against the authors' March 2000 draft, with one correction for Chapter 01. The
  published comment (*Brain and Language* 93(2), 243–247; PubMed 15781308, no abstract)
  is closed: the publisher's site refused access, OpenAlex and Semantic Scholar list no
  repository copy other than the 2000 draft, and no secondary source quoting the
  published wording was found. The draft engages the target's argument as published: the
  passage it quotes from the target manuscript (if affixation were impaired in agrammatic
  non-fluent aphasia it should affect irregulars as well as regulars, so that *keep*
  should come out as *kep*) appears almost verbatim in the published target article, p.
  227 [@ullman2005neural]. In the draft, every past tense has the structure Verb-[past],
  built by syntactic computation; *-ed* is the default exponent of [past]; the *-Ø* and
  *-t* affixes "are each specified for a list of the verbs on which they will appear",
  and Readjustment Rules change the stem; deriving an irregular therefore requires "both
  computation (generation of V-[past]) and memory (consultation of a list)", which the
  authors call "a dual system view"; the lists are "organized at least according to
  similarity in phonological structure", and activating a stem activates its lists to a
  degree related to stem–affix frequency, so that generalisation of irregulars in wug
  tests and frequency effects for irregulars "should be accounted for in much the way
  that Ullman and Pinker suggest"; storing irregular pasts as unanalysable wholes is
  "simply an unworkable option"; and the aphasia data do "not contradict" Distributed
  Morphology, which reads the non-fluent aphasics' deficit as a problem with the affixes
  that need no list (*-ed*, *-ing*, *-s*, present *-Ø*). [Marr:A] [Evidence:theoretical]
  [@embick2005cognitive] (draft text). Chapter 13 Table 13.3 ("grammar plus stored stem
  lists") matches the draft. Chapter 01 Table 4 places Embick and Marantz under "None"
  for association, "in place of an associative lexicon", which overstates: the draft
  keeps a memorised, similarity-organised, frequency-sensitive list memory and rejects
  only whole-form storage of irregulars. The cell should read "grammar plus memorised stem
  lists in place of whole-form storage of irregulars", flagged as checked against the
  2000 draft. The exchange inside the rule camp: the target reports that no non-fluent
  aphasic produced *kep*-type forms, and that two produced *lend*–*len*-type errors on a
  stem-reading task where affix omission could not be the cause, and takes these results
  to "pose a challenge for the view that irregulars undergo morpho-phonological
  affixation" [Marr:A/I] [Evidence:lesion] [@ullman2005neural]; the draft reads the
  absence of *kep* as a prediction of Distributed Morphology, since readjustment
  accompanies an overt affix and does not apply without it [@embick2005cognitive].
  Ullman and Walenski's reply, "Moving past the past tense", follows the comment in the
  same issue (pp. 248–252) [@ullman2005moving]; its text could not be accessed, so its
  content is not reported.
- **R65 (check): "emergence (Pavlick, Geiger)" in Chapter 13 Table 13.3.** Outcome:
  partially accurate; the sources characterise their positions differently, and the
  cell should use their terms. Pavlick (full text, Europe PMC PMC10239679) "take[s] for
  granted" that symbolic structures in some form are necessary to explain human
  cognition; the open question is "whether a neural network, with no inherent inductive
  biases, can learn to implement representations that match the explanatory power of
  traditional symbolic components". She holds that the in-principle potential of networks
  to implement symbolic structures "is not up for debate", citing Fodor and Pylyshyn's
  concession and quoting Quilty-Dunn, Porot and Mandelbaum, so the primary debate is
  whether networks "*do*, or more precisely, whether they can *learn to* implement them";
  whether learned implementations "truly constitute symbols, as opposed to being
  approximations or 'mere implementations'" she calls "a distraction at the present
  moment" that becomes an empirical question; she argues that networks "can encode
  compositional symbolic structure without inductive biases" towards it, while stating
  that her goal is "not to argue per se in favour of one side" and that the debate is
  still "anybody's game". [Marr:A] [Evidence:theoretical] [@pavlick2023symbols] Geiger,
  Carstensen, Frank and Potts find that networks learn identity, ABA sequences from
  positive instances only, and a hierarchical equality task zero-shot, and conclude that
  "essential aspects of symbolic reasoning can emerge from data-driven, nonsymbolic
  learning processes". [Marr:A] [Evidence:computational] [@geiger2023relational] The
  causal-abstraction papers propose a method, not an emergence thesis: neural
  representations are aligned with variables in interpretable causal models, and
  interchange interventions test whether they "have the causal properties of their
  aligned variables"; a BERT-based model "successfully realizes parts of" a natural-logic
  model's causal structure, whereas a simpler baseline shows none [@geiger2021causal]; the
  later theory presents causal abstraction as the foundation for "intelligible algorithms
  that are faithful simplifications" of opaque models [@geiger2025causala].
  [Marr:A/I] [Evidence:formal] [Evidence:computational] Linking inference (the authors'
  method): interventions on internal vectors [Marr:I] test their alignment with the
  variables of a high-level algorithm [Marr:A]. Suggested cell: "learned implementation
  (Pavlick); emergence from non-symbolic learning, with causal abstraction as the test of
  whether a network realises a symbolic causal model (Geiger and colleagues)". Symbolic
  camp's response: Fodor and Pylyshyn grant that a network may implement a classical
  architecture, and Fodor and McLaughlin require that constituents be tokened and causally
  efficacious (findings 82, 84) [@fodor1988connectionism; @fodor1990connectionism]; on
  that criterion a demonstrated, learned implementation of discrete, causally used
  constituents would implement the classical architecture rather than refute it.
  Pavlick's own framing grants this, so her position concerns where the symbols come
  from, not a rival architecture; causal abstraction supplies the kind of intervention
  test the criterion asks for, and how far its alignment maps must be constrained is
  discussed in note 12.

## Sources

- [@albright2003rules] Albright, A., & Hayes, B. (2003). Rules vs. analogy in English past tenses: A computational/experimental study. *Cognition*, 90(2), 119–161. https://doi.org/10.1016/S0010-0277(03)00146-X — verified (Crossref; PubMed 14599751; abstract checked)
- [@barrett2005enzymatic] Barrett, H. C. (2005). Enzymatic computation and cognitive modularity. *Mind & Language*, 20(3), 259–287. https://doi.org/10.1111/j.0268-1064.2005.00285.x — verified (Crossref; OpenAlex; abstract checked)
- [@barrett2006modularity] Barrett, H. C., & Kurzban, R. (2006). Modularity in cognition: Framing the debate. *Psychological Review*, 113(3), 628–647. https://doi.org/10.1037/0033-295X.113.3.628 — verified (Crossref; OpenAlex; abstract checked)
- [@beck2012generality] Beck, J. (2012). The generality constraint and the structure of thought. *Mind*, 121(483), 563–600. https://doi.org/10.1093/mind/fzs077 — verified (Crossref; OpenAlex; abstract checked)
- [@beck2015analogue] Beck, J. (2015). Analogue magnitude representations: A philosophical introduction. *British Journal for the Philosophy of Science*, 66(4), 829–855. https://doi.org/10.1093/bjps/axu014 — verified (Crossref; issue December 2015, online 2014; abstract checked)
- [@beck2017bootstrapping] Beck, J. (2017). Can bootstrapping explain concept learning? *Cognition*, 158, 110–121. https://doi.org/10.1016/j.cognition.2016.10.017 — verified (Crossref; PubMed 27816843; online 2016; abstract checked)
- [@berwick2016why] Berwick, R. C., & Chomsky, N. (2016). *Why Only Us: Language and Evolution*. MIT Press. https://doi.org/10.7551/mitpress/9780262034241.001.0001 — verified (Crossref; OpenAlex; publisher and chapter abstracts checked)
- [@berwick2019all] Berwick, R. C., & Chomsky, N. (2019). All or nothing: No half-Merge and the evolution of syntax. *PLOS Biology*, 17(11), e3000539. https://doi.org/10.1371/journal.pbio.3000539 — verified (Crossref; OpenAlex; abstract checked)
- [@block2023border] Block, N. (2023). *The Border Between Seeing and Thinking*. Oxford University Press. https://doi.org/10.1093/oso/9780197622223.001.0001 — verified (Crossref; OpenAlex; publisher abstract checked; claim corrected: the book says cognition does not have perception's properties constitutively, not that cognition is discursive)
- [@block2023perception] Block, N. (2023). Perception is iconic, perceptual working memory is discursive. *Behavioral and Brain Sciences*, 46, e265. https://doi.org/10.1017/S0140525X23001899 — verified (Crossref; OpenAlex; abstract checked; commentary on quiltydunn2023best; article number e265 added)
- [@bolhuis2014language] Bolhuis, J. J., Tattersall, I., Chomsky, N., & Berwick, R. C. (2014). How could language have evolved? *PLOS Biology*, 12(8), e1001934. https://doi.org/10.1371/journal.pbio.1001934 — verified (Crossref; OpenAlex; abstract checked; claim corrected: the dating and stability claims are hedged in the source)
- [@buijsman2021acquiring] Buijsman, S. (2021). Acquiring mathematical concepts: The viability of hypothesis testing. *Mind & Language*, 36(1), 48–61. https://doi.org/10.1111/mila.12272 — verified (Crossref; issue year 2021, online 2019; abstract checked)
- [@camp2007thinking] Camp, E. (2007). Thinking with maps. *Philosophical Perspectives*, 21(1), 145–182. https://doi.org/10.1111/j.1520-8583.2007.00124.x — verified (Crossref; no abstract available; content not checked against text)
- [@carey2009origin] Carey, S. (2009). *The Origin of Concepts*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780195367638.001.0001 — verified (Crossref; publisher abstract checked)
- [@carey2011concept] Carey, S. (2011). Concept innateness, concept continuity, and bootstrapping. *Behavioral and Brain Sciences*, 34(3), 152–162. https://doi.org/10.1017/S0140525X10003092 — verified (Crossref; abstract checked; author's response to commentaries)
- [@carey2011precis] Carey, S. (2011). Précis of *The Origin of Concepts*. *Behavioral and Brain Sciences*, 34(3), 113–124. https://doi.org/10.1017/S0140525X10000919 — verified (Crossref; abstract checked)
- [@carey2014learning] Carey, S. (2014). On learning new primitives in the language of thought: Reply to Rey. *Mind & Language*, 29(2), 133–166. https://doi.org/10.1111/mila.12045 — verified (Crossref; abstract checked)
- [@carruthers2002cognitive] Carruthers, P. (2002). The cognitive functions of language. *Behavioral and Brain Sciences*, 25(6), 657–674. https://doi.org/10.1017/S0140525X02000122 — verified (Crossref; abstract checked)
- [@carruthers2003fodor] Carruthers, P. (2003). On Fodor's problem. *Mind & Language*, 18(5), 502–523. https://doi.org/10.1111/1468-0017.00240 — verified (Crossref; abstract checked)
- [@carruthers2006architecture] Carruthers, P. (2006). *The Architecture of the Mind: Massive Modularity and the Flexibility of Thought*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780199207077.001.0001 — verified (Crossref; publisher abstract checked)
- [@carruthers2008fodor] Carruthers, P. (2008). On Fodor-fixation, flexibility, and human uniqueness: A reply to Cowie, Machery, and Wilson. *Mind & Language*, 23(3), 293–303. https://doi.org/10.1111/j.1468-0017.2008.00344.x — verified (Crossref; abstract checked; claim corrected: the 'Fodor-fixation' charge is aimed at Cowie and Wilson, while Machery's content-flexibility objection is answered separately)
- [@chomsky1995minimalist] Chomsky, N. (1995). *The Minimalist Program*. MIT Press. (20th anniversary edition 2014: https://doi.org/10.7551/mitpress/9780262527347.001.0001) — verified (1995 MIT Press edition confirmed in the Open Library catalogue; the Crossref record and DOI are for the 2014 edition)
- [@clarke2021number] Clarke, S., & Beck, J. (2021). The number sense represents (rational) numbers. *Behavioral and Brain Sciences*, 44, e178. https://doi.org/10.1017/S0140525X21000571 — verified (Crossref; OpenAlex; abstract checked; article number e178 added)
- [@clarke2021numbers] Clarke, S., & Beck, J. (2021). Numbers, numerosities, and new directions. *Behavioral and Brain Sciences*, 44, e205. https://doi.org/10.1017/S0140525X21001503 — verified (Crossref; OpenAlex; abstract checked; authors' response; article number e205 added)
- [@cogitate2025adversarial] Cogitate Consortium, Ferrante, O., Gorska-Klimowska, U., Henin, S., Hirschhorn, R., Khalaf, A., Lepauvre, A., et al. (2025). Adversarial testing of global neuronal workspace and integrated information theories of consciousness. *Nature*, 642(8066), 133–142. https://doi.org/10.1038/s41586-025-08888-1 — verified (Crossref; PubMed 40307561; abstract and PMC full text checked; landmark-table population corrected to 256 participants)
- [@cosmides1989logic] Cosmides, L. (1989). The logic of social exchange: Has natural selection shaped how humans reason? Studies with the Wason selection task. *Cognition*, 31(3), 187–276. https://doi.org/10.1016/0010-0277(89)90023-1 — verified (Crossref; PubMed 2743748; abstract checked)
- [@culicover2005simpler] Culicover, P. W., & Jackendoff, R. (2005). *Simpler Syntax*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780199271092.001.0001 — verified (Crossref; OpenAlex; publisher abstract checked)
- [@dehaene1998neuronal] Dehaene, S., Kerszberg, M., & Changeux, J.-P. (1998). A neuronal model of a global workspace in effortful cognitive tasks. *PNAS*, 95(24), 14529–14534. https://doi.org/10.1073/pnas.95.24.14529 — verified (Crossref; PubMed 9826734; abstract checked)
- [@dehaene2001towards] Dehaene, S., & Naccache, L. (2001). Towards a cognitive neuroscience of consciousness: Basic evidence and a workspace framework. *Cognition*, 79(1–2), 1–37. https://doi.org/10.1016/S0010-0277(00)00123-2 — verified (PubMed 11164022 lists both authors; Crossref lists only the first; abstract checked)
- [@dehaene2022symbols] Dehaene, S., Al Roumi, F., Lakretz, Y., Planton, S., & Sablé-Meyer, M. (2022). Symbols and mental programs: A hypothesis about human singularity. *Trends in Cognitive Sciences*, 26(9), 751–766. https://doi.org/10.1016/j.tics.2022.06.010 — verified (Crossref; PubMed 35933289; abstract checked)
- [@dehaene2025origins] Dehaene, S., Sablé-Meyer, M., & Ciccione, L. (2025). Origins of numbers: A shared language-of-thought for arithmetic and geometry? *Trends in Cognitive Sciences*, 29(6), 526–540. https://doi.org/10.1016/j.tics.2025.03.001 — verified (Crossref; PubMed 40234140; online April 2025; abstract checked)
- [@duncan2010multiple] Duncan, J. (2010). The multiple-demand (MD) system of the primate brain: Mental programs for intelligent behaviour. *Trends in Cognitive Sciences*, 14(4), 172–179. https://doi.org/10.1016/j.tics.2010.01.004 — verified (Crossref; PubMed 20171926; abstract checked)
- [@embick2005cognitive] Embick, D., & Marantz, A. (2005). Cognitive neuroscience and the English past tense: Comments on the paper by Ullman et al. *Brain and Language*, 93(2), 243–247. https://doi.org/10.1016/j.bandl.2004.10.003 — verified (Crossref; PubMed 15781308, no abstract; content checked against the authors' 2000 draft, the open copy linked by Semantic Scholar; pass p90, R62: the published text is still not accessible, so the characterisation rests on the draft)
- [@everaert2015structures] Everaert, M. B. H., Huybregts, M. A. C., Chomsky, N., Berwick, R. C., & Bolhuis, J. J. (2015). Structures, not strings: Linguistics as part of the cognitive sciences. *Trends in Cognitive Sciences*, 19(12), 729–743. https://doi.org/10.1016/j.tics.2015.09.008 — verified (Crossref; PubMed 26564247; abstract checked)
- [@everett2005cultural] Everett, D. L. (2005). Cultural constraints on grammar and cognition in Pirahã: Another look at the design features of human language. *Current Anthropology*, 46(4), 621–646. https://doi.org/10.1086/431525 — verified (Crossref; OpenAlex; abstract checked)
- [@everett2009piraha] Everett, D. L. (2009). Pirahã culture and grammar: A response to some criticisms. *Language*, 85(2), 405–442. https://doi.org/10.1353/lan.0.0104 — verified (Crossref, which misprints the middle initial as "E."; OpenAlex; abstract checked)
- [@fedorenko2013broad] Fedorenko, E., Duncan, J., & Kanwisher, N. (2013). Broad domain generality in focal regions of frontal and parietal cortex. *PNAS*, 110(41), 16616–16621. https://doi.org/10.1073/pnas.1315235110 — verified (Crossref; PubMed 24062451; abstract checked)
- [@fedorenko2016language] Fedorenko, E., & Varley, R. (2016). Language and thought are not the same thing: Evidence from neuroimaging and neurological patients. *Annals of the New York Academy of Sciences*, 1369(1), 132–153. https://doi.org/10.1111/nyas.13046 — verified (Crossref; PubMed 27096882; abstract checked)
- [@fedorenko2024language] Fedorenko, E., Piantadosi, S. T., & Gibson, E. A. F. (2024). Language is primarily a tool for communication rather than thought. *Nature*, 630(8017), 575–586. https://doi.org/10.1038/s41586-024-07522-w — verified (Crossref; PubMed 38898296; abstract checked)
- [@firestone2016cognition] Firestone, C., & Scholl, B. J. (2016). Cognition does not affect perception: Evaluating the evidence for "top-down" effects. *Behavioral and Brain Sciences*, 39, e229. https://doi.org/10.1017/S0140525X15000965 — verified (Crossref; PubMed 26189677; online 2015; abstract checked)
- [@fitch2005evolution] Fitch, W. T., Hauser, M. D., & Chomsky, N. (2005). The evolution of the language faculty: Clarifications and implications. *Cognition*, 97(2), 179–210. https://doi.org/10.1016/j.cognition.2005.02.005 — verified (Crossref; PubMed 16112662; abstract checked)
- [@fitch2010three] Fitch, W. T. (2010). Three meanings of "recursion": Key distinctions for biolinguistics. In R. K. Larson, V. Déprez, & H. Yamakido (Eds.), *The Evolution of Human Language* (pp. 73–90). Cambridge University Press. https://doi.org/10.1017/CBO9780511817755.005 — verified (Crossref chapter and book records, editors confirmed; chapter abstract checked)
- [@fodor1975language] Fodor, J. A. (1975). *The Language of Thought*. Thomas Y. Crowell (reprinted Harvard University Press, 1979). No DOI — verified (Library of Congress record LCCN 75004843: Crowell, New York, c1975; content checked against SEP "Concepts")
- [@fodor1981present] Fodor, J. A. (1981). The present status of the innateness controversy. In *RePresentations: Philosophical Essays on the Foundations of Cognitive Science* (pp. 257–316). MIT Press / Harvester. No DOI — verified (Library of Congress record LCCN 81081008 for the MIT Press edition; chapter confirmed in the SEP "Concepts" bibliography and a Crossref-indexed reference; chapter pages not confirmed)
- [@fodor1983modularity] Fodor, J. A. (1983). *The Modularity of Mind: An Essay on Faculty Psychology*. MIT Press. https://doi.org/10.7551/mitpress/4737.001.0001 — verified (Crossref; publisher abstract; content checked against SEP "Modularity of Mind")
- [@fodor1988connectionism] Fodor, J. A., & Pylyshyn, Z. W. (1988). Connectionism and cognitive architecture: A critical analysis. *Cognition*, 28(1–2), 3–71. https://doi.org/10.1016/0010-0277(88)90031-5 — verified (Crossref; PubMed 2450716, no abstract; content checked against SEP "Connectionism")
- [@fodor1990connectionism] Fodor, J., & McLaughlin, B. P. (1990). Connectionism and the problem of systematicity: Why Smolensky's solution doesn't work. *Cognition*, 35(2), 183–204. https://doi.org/10.1016/0010-0277(90)90014-B — verified (Crossref; PubMed 2354612; abstract checked)
- [@fodor1998concepts] Fodor, J. A. (1998). *Concepts: Where Cognitive Science Went Wrong*. Oxford University Press. https://doi.org/10.1093/0198236360.001.0001 — verified (Crossref; publisher abstract checked)
- [@fodor2000mind] Fodor, J. A. (2000). *The Mind Doesn't Work That Way: The Scope and Limits of Computational Psychology*. MIT Press. https://doi.org/10.7551/mitpress/4627.001.0001 — verified (Crossref; publisher abstract; content cross-checked against pinker2005mind and ludwig2008fodor abstracts and SEP "Modularity of Mind")
- [@fodor2005reply] Fodor, J. (2005). Reply to Steven Pinker "So how does the mind work?". *Mind & Language*, 20(1), 25–32. https://doi.org/10.1111/j.0268-1064.2005.00275.x — verified (Crossref; no abstract; text not read; stance corroborated by citing literature)
- [@fodor2007revenge] Fodor, J. A. (2007). The revenge of the given. In B. P. McLaughlin & J. Cohen (Eds.), *Contemporary Debates in Philosophy of Mind* (pp. 105–116). Blackwell. (2nd ed. reprint 2023: https://doi.org/10.1002/9781394259847.ch7) — verified (Library of Congress record LCCN 2007010201 and its table of contents: Blackwell, Malden, Mass., c2007; chapter 7 begins p. 105 and chapter 8 p. 117, so pp. 105–116 confirmed; Crossref record for the 2023 second-edition reprint, pp. 99–109; content checked against the 2023 chapter abstract and secondary summaries, not the full text)
- [@fodor2008lot] Fodor, J. A. (2008). *LOT 2: The Language of Thought Revisited*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780199548774.001.0001 — verified (Crossref, typed edited-book but sole-authored; OpenAlex; publisher abstract; LOT 2 claim checked against SEP "Concepts": no concepts, not even complex ones, can be learned, and they are acquired by merely biological processes)
- [@fodor2010woof] Fodor, J. (2010, October 8). Woof, woof [Review of *The Origin of Concepts*, by S. Carey]. *Times Literary Supplement*, pp. 7–8. — non-peer-reviewed; unverifiable (no Crossref, OpenAlex or library-catalogue record of the review; date and pages agree in the SEP "Language of Thought Hypothesis" bibliography and in the Crossref-indexed reference lists of beck2017bootstrapping and Carey 2015, *Disputatio*, doi:10.2478/disp-2015-0008, which summarises Fodor (2010) as denying that bootstrapping creates new primitives; review not read) [UNVERIFIED]
- [@frankland2020concepts] Frankland, S. M., & Greene, J. D. (2020). Concepts and compositionality: In search of the brain's language of thought. *Annual Review of Psychology*, 71, 273–303. https://doi.org/10.1146/annurev-psych-122216-011829 — verified (Crossref; PubMed 31550985; abstract checked)
- [@futrell2016corpus] Futrell, R., Stearns, L., Everett, D. L., Piantadosi, S. T., & Gibson, E. (2016). A corpus investigation of syntactic embedding in Pirahã. *PLOS ONE*, 11(3), e0145289. https://doi.org/10.1371/journal.pone.0145289 — verified (Crossref; PubMed 26934636; abstract checked)
- [@gallistel2000nonverbal] Gallistel, C. R., & Gelman, R. (2000). Non-verbal numerical cognition: From reals to integers. *Trends in Cognitive Sciences*, 4(2), 59–65. https://doi.org/10.1016/S1364-6613(99)01424-2 — verified (Crossref; PubMed 10652523, which misrenders Gelman's forename; abstract checked)
- [@gallistel2000time] Gallistel, C. R., & Gibbon, J. (2000). Time, rate, and conditioning. *Psychological Review*, 107(2), 289–344. https://doi.org/10.1037/0033-295X.107.2.289 — verified (Crossref; PubMed 10789198; abstract checked; pass p90, R16: source for conditioning recast as the learning of intervals and rates; full text closed)
- [@gallistel2009memory] Gallistel, C. R., & King, A. P. (2009). *Memory and the Computational Brain: Why Cognitive Science Will Transform Neuroscience*. Wiley-Blackwell. https://doi.org/10.1002/9781444310498 — verified (Crossref monograph record; Library of Congress record LCCN 2008044683, Chichester and Malden: Wiley-Blackwell, 2009; OpenAlex table of contents; full text not read)
- [@gallistel2011prelinguistic] Gallistel, C. R. (2011). Prelinguistic thought. *Language Learning and Development*, 7(4), 253–262. https://doi.org/10.1080/15475441.2011.578548 — verified (Crossref; OpenAlex; abstract checked)
- [@gallistel2013neuroscience] Gallistel, C. R., & Matzel, L. D. (2013). The neuroscience of learning: Beyond the Hebbian synapse. *Annual Review of Psychology*, 64, 169–200. https://doi.org/10.1146/annurev-psych-113011-143807 — verified (Crossref; PubMed 22804775; abstract checked; pass p90, R16: supports only the LTP and change-of-framework claims, not "learning recast as computation" or rejection of association altogether; finding 75 and the D9 takeaway tightened)
- [@gallistel2017coding] Gallistel, C. R. (2017). The coding question. *Trends in Cognitive Sciences*, 21(7), 498–508. https://doi.org/10.1016/j.tics.2017.04.012 — verified (Crossref; PubMed 28522379; abstract checked; claim corrected: the source says a coding hypothesis is much easier to formulate for a cell-intrinsic molecular engram, not that quantities are better encoded there)
- [@gallistel2018finding] Gallistel, C. R. (2018). Finding numbers in the brain. *Philosophical Transactions of the Royal Society B*, 373(1740), 20170119. https://doi.org/10.1098/rstb.2017.0119 — verified (Crossref; PMC5784051; online January 2018; abstract checked; claim corrected: the two's-complement code is said to be easier to imagine implemented in polynucleotides than in plastic synapses, not shown to be so realised)
- [@gallistel2021physical] Gallistel, C. R. (2021). The physical basis of memory. *Cognition*, 213, 104533. https://doi.org/10.1016/j.cognition.2020.104533 — verified (Crossref; PubMed 33375954; online December 2020; abstract checked)
- [@geiger2021causal] Geiger, A., Lu, H., Icard, T., & Potts, C. (2021). Causal abstractions of neural networks. In *Advances in Neural Information Processing Systems 34 (NeurIPS 2021)* (pp. 9574–9586). Curran Associates. https://papers.nips.cc/paper_files/paper/2021/hash/4f5c422f4d49a5a807eda27434231040-Abstract.html — verified (NeurIPS proceedings citation metadata; arXiv:2106.02997 abstract checked; added in pass p90, R65)
- [@geiger2023relational] Geiger, A., Carstensen, A., Frank, M. C., & Potts, C. (2023). Relational reasoning and generalization using nonsymbolic neural networks. *Psychological Review*, 130(2), 308–333. https://doi.org/10.1037/rev0000371 — verified (Crossref; published abstract checked via OpenAlex; added in pass p90, R65)
- [@geiger2025causala] Geiger, A., Ibeling, D., Zur, A., Chaudhary, M., Chauhan, S., Huang, J., Arora, A., Wu, Z., Goodman, N., Potts, C., & Icard, T. (2025). Causal abstraction: A theoretical foundation for mechanistic interpretability. *Journal of Machine Learning Research*, 26(83), 1–64. https://jmlr.org/papers/v26/23-0058.html — verified (JMLR citation metadata, 11 authors; no DOI; arXiv:2301.04709 abstract checked; added in pass p90, R65)
- [@green2021object] Green, E. J., & Quilty-Dunn, J. (2021). What is an object file? *British Journal for the Philosophy of Science*, 72(3), 665–699. https://doi.org/10.1093/bjps/axx055 — verified (Crossref; OpenAlex; advance access 2017; abstract checked)
- [@hauser2002faculty] Hauser, M. D., Chomsky, N., & Fitch, W. T. (2002). The faculty of language: What is it, who has it, and how did it evolve? *Science*, 298(5598), 1569–1579. https://doi.org/10.1126/science.298.5598.1569 — verified (Crossref; PubMed 12446899; abstract checked)
- [@hauser2014mystery] Hauser, M. D., Yang, C., Berwick, R. C., Tattersall, I., Ryan, M. J., Watumull, J., Chomsky, N., & Lewontin, R. C. (2014). The mystery of language evolution. *Frontiers in Psychology*, 5, 401. https://doi.org/10.3389/fpsyg.2014.00401 — verified (Crossref and PubMed 24847300 list all eight authors; abstract checked)
- [@hermervazquez1999sources] Hermer-Vazquez, L., Spelke, E. S., & Katsnelson, A. S. (1999). Sources of flexibility in human cognition: Dual-task studies of space and language. *Cognitive Psychology*, 39(1), 3–36. https://doi.org/10.1006/cogp.1998.0713 — verified (Crossref; PubMed 10433786; abstract checked)
- [@hupbach2007spatial] Hupbach, A., Hardt, O., Nadel, L., & Bohbot, V. D. (2007). Spatial reorientation: Effects of verbal and spatial shadowing. *Spatial Cognition & Computation*, 7(2), 213–226. https://doi.org/10.1080/13875860701418206 — verified (Crossref; OpenAlex; abstract checked; landmark-table status corrected: the study tested a large square room, not the original small rectangular one, so it is not a failed replication)
- [@jackendoff1999possible] Jackendoff, R. (1999). Possible stages in the evolution of the language capacity. *Trends in Cognitive Sciences*, 3(7), 272–279. https://doi.org/10.1016/S1364-6613(99)01333-9 — verified (Crossref; PubMed 10377542; abstract checked: nine partially ordered steps)
- [@jackendoff2002foundations] Jackendoff, R. (2002). *Foundations of Language: Brain, Meaning, Grammar, Evolution*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780198270126.001.0001 — verified (Crossref, typed edited-book but sole-authored; publisher abstract checked)
- [@jackendoff2005nature] Jackendoff, R., & Pinker, S. (2005). The nature of the language faculty and its implications for evolution of language (Reply to Fitch, Hauser, and Chomsky). *Cognition*, 97(2), 211–225. https://doi.org/10.1016/j.cognition.2005.04.006 — verified (Crossref; same issue as fitch2005evolution; no abstract; text not read)
- [@jackendoff2011human] Jackendoff, R. (2011). What is the human language faculty? Two views. *Language*, 87(3), 586–624. https://doi.org/10.1353/lan.2011.0063 — verified (Crossref; abstract checked)
- [@johansson2014memory] Johansson, F., Jirenhed, D.-A., Rasmussen, A., Zucca, R., & Hesslow, G. (2014). Memory trace and timing mechanism localized to cerebellar Purkinje cells. *PNAS*, 111(41), 14930–14934. https://doi.org/10.1073/pnas.1415371111 — verified (Crossref; PubMed 25267641; abstract checked)
- [@josselyn2020memory] Josselyn, S. A., & Tonegawa, S. (2020). Memory engrams: Recalling the past and imagining the future. *Science*, 367(6473), eaaw4325. https://doi.org/10.1126/science.aaw4325 — verified (Crossref; PubMed 31896692; abstract checked; claim corrected: the review says the findings are "beginning to define" the engram as the basic unit of memory)
- [@kanwisher2010functional] Kanwisher, N. (2010). Functional specificity in the human brain: A window into the functional architecture of the mind. *PNAS*, 107(25), 11163–11170. https://doi.org/10.1073/pnas.1005062107 — verified (Crossref; PubMed 20484679; abstract and PMC full text checked; claim corrected: Kanwisher lists faces, places, bodies, visually presented words and thinking about others' thoughts, and treats language specificity as unresolved)
- [@kazanina2023neural] Kazanina, N., & Poeppel, D. (2023). The neural ingredients for a language of thought are available. *Trends in Cognitive Sciences*, 27(11), 996–1007. https://doi.org/10.1016/j.tics.2023.07.012 — verified (Crossref; PubMed 37625973; abstract checked)
- [@kean2026evidence] Kean, H., Fung, A., Jaggers, P., Chen, J., Rule, J. S., Benn, Y., et al. (2026). Evidence from formal logical reasoning reveals that the language of thought is not natural language. *PNAS*, 123(28), e2520095123. https://doi.org/10.1073/pnas.2520095123 — verified (Crossref, 10 authors; OpenAlex abstract checked; article number added; bioRxiv preprint 2025, 10.1101/2025.07.26.666979)
- [@lake2023human] Lake, B. M., & Baroni, M. (2023). Human-like systematic generalization through a meta-learning neural network. *Nature*, 623(7985), 115–121. https://doi.org/10.1038/s41586-023-06668-3 — verified (Crossref; PubMed 37880371; abstract checked)
- [@langille2020locating] Langille, J. J., & Gallistel, C. R. (2020). Locating the engram: Should we look for plastic synapses or information-storing molecules? *Neurobiology of Learning and Memory*, 169, 107164. https://doi.org/10.1016/j.nlm.2020.107164 — verified (Crossref; PubMed 31945459; abstract checked)
- [@laurence2002radical] Laurence, S., & Margolis, E. (2002). Radical concept nativism. *Cognition*, 86(1), 25–55. https://doi.org/10.1016/S0010-0277(02)00127-0 — verified (Crossref; PubMed 12208650; abstract checked)
- [@laurence2024building] Laurence, S., & Margolis, E. (2024). *The Building Blocks of Thought: A Rationalist Account of the Origins of Concepts*. Oxford University Press. https://doi.org/10.1093/9780191925375.001.0001 — verified (Crossref; publisher abstract and Crossref chapter list checked, incl. "The Evolution of Fodor's Case against Concept Learning")
- [@leslie2008generative] Leslie, A. M., Gelman, R., & Gallistel, C. R. (2008). The generative basis of natural number concepts. *Trends in Cognitive Sciences*, 12(6), 213–218. https://doi.org/10.1016/j.tics.2008.03.004 — verified (Crossref; PubMed 18468942; abstract checked)
- [@ludwig2008fodor] Ludwig, K., & Schneider, S. (2008). Fodor's challenge to the classical computational theory of mind. *Mind & Language*, 23(1), 123–143. https://doi.org/10.1111/j.1468-0017.2007.00332.x — verified (Crossref; OpenAlex; abstract checked)
- [@machery2008massive] Machery, E. (2008). Massive modularity and the flexibility of human cognition. *Mind & Language*, 23(3), 263–272. https://doi.org/10.1111/j.1468-0017.2008.00341.x — verified (Crossref; abstract checked; content-flexibility focus confirmed by the carruthers2008fodor abstract)
- [@maley2011analog] Maley, C. J. (2011). Analog and digital, continuous and discrete. *Philosophical Studies*, 155(1), 117–131. https://doi.org/10.1007/s11098-010-9562-8 — verified (Crossref; online 2010, print 2011; abstract checked via Semantic Scholar)
- [@mandelbaum2018seeing] Mandelbaum, E. (2018). Seeing and conceptualizing: Modularity and the shallow contents of perception. *Philosophy and Phenomenological Research*, 97(2), 267–283. https://doi.org/10.1111/phpr.12368 — verified (Crossref; OpenAlex abstract checked; online 2017, print 2018)
- [@mandelbaum2022problems] Mandelbaum, E., Dunham, Y., Feiman, R., Firestone, C., Green, E. J., Harris, D., et al. (2022). Problems and mysteries of the many languages of thought. *Cognitive Science*, 46(12), e13225. https://doi.org/10.1111/cogs.13225 — verified (Crossref, 13 authors; abstract checked)
- [@marcus1995german] Marcus, G. F., Brinkmann, U., Clahsen, H., Wiese, R., & Pinker, S. (1995). German inflection: The exception that proves the rule. *Cognitive Psychology*, 29(3), 189–256. https://doi.org/10.1006/cogp.1995.1015 — verified (Crossref; PubMed 8556846; abstract checked; claim corrected: the 21 default circumstances are documented for English, and German -t and -s are shown to behave likewise)
- [@marcus1999rule] Marcus, G. F., Vijayan, S., Bandi Rao, S., & Vishton, P. M. (1999). Rule learning by seven-month-old infants. *Science*, 283(5398), 77–80. https://doi.org/10.1126/science.283.5398.77 — verified (Crossref; PubMed 9872745; abstract checked)
- [@marcus2001algebraic] Marcus, G. F. (2001). *The Algebraic Mind: Integrating Connectionism and Cognitive Science*. MIT Press. https://doi.org/10.7551/mitpress/1187.001.0001 — verified (Crossref monograph record; publisher abstract via OpenAlex checked)
- [@marcus2006cognitive] Marcus, G. F. (2006). Cognitive architecture and descent with modification. *Cognition*, 101(2), 443–465. https://doi.org/10.1016/j.cognition.2006.04.009 — verified (Crossref; PubMed 16750185; abstract checked)
- [@marcus2020next] Marcus, G. (2020). The next decade in AI: Four steps towards robust artificial intelligence. arXiv:2002.06177. https://arxiv.org/abs/2002.06177 — preprint; non-peer-reviewed; verified (arXiv API record; DataCite 10.48550/arXiv.2002.06177; abstract checked)
- [@margolis2008learn] Margolis, E., & Laurence, S. (2008). How to learn the natural numbers: Inductive inference and the acquisition of number concepts. *Cognition*, 106(2), 924–939. https://doi.org/10.1016/j.cognition.2007.03.003 — verified (Crossref; PubMed 17482155; abstract checked; online 2007)
- [@margolis2011learning] Margolis, E., & Laurence, S. (2011). Learning matters: The role of learning in concept acquisition. *Mind & Language*, 26(5), 507–539. https://doi.org/10.1111/j.1468-0017.2011.01429.x — verified (Crossref; OpenAlex abstract checked)
- [@martins2019language] Martins, P. T., & Boeckx, C. (2019). Language evolution and complexity considerations: The no half-Merge fallacy. *PLOS Biology*, 17(11), e3000389. https://doi.org/10.1371/journal.pbio.3000389 — verified (Crossref; PubMed 31774810; PLOS Biology Essay; abstract and full text checked)
- [@mashour2020conscious] Mashour, G. A., Roelfsema, P., Changeux, J.-P., & Dehaene, S. (2020). Conscious processing and the global neuronal workspace hypothesis. *Neuron*, 105(5), 776–798. https://doi.org/10.1016/j.neuron.2020.01.026 — verified (Crossref; PubMed 32135090; abstract checked)
- [@mclaughlin2009systematicity] McLaughlin, B. P. (2009). Systematicity redux. *Synthese*, 170(2), 251–274. https://doi.org/10.1007/s11229-009-9582-0 — verified (Crossref; OpenAlex; publisher abstract and full text not accessible; claim narrowed to the Semantic Scholar abstract summary)
- [@monti2009boundaries] Monti, M. M., Parsons, L. M., & Osherson, D. N. (2009). The boundaries of language and thought in deductive inference. *PNAS*, 106(30), 12554–12559. https://doi.org/10.1073/pnas.0902422106 — verified (Crossref; PubMed 19617569; abstract checked)
- [@naccache2025gnw] Naccache, L., Sergent, C., Dehaene, S., Wang, X.-J., Farisco, M., & Changeux, J.-P. (2025). GNW theoretical framework and the "adversarial testing of global neuronal workspace and integrated information theories of consciousness". *Neuroscience of Consciousness*, 2025(1), niaf037. https://doi.org/10.1093/nc/niaf037 — verified (Crossref; PubMed 41080705; abstract checked; correction 2026, 10.1093/nc/niag020)
- [@nevins2009evidence] Nevins, A., Pesetsky, D., & Rodrigues, C. (2009). Evidence and argumentation: A reply to Everett (2009). *Language*, 85(3), 671–681. https://doi.org/10.1353/lan.0.0140 — verified (Crossref; Project MUSE record; not read beyond title and exchange context)
- [@nevins2009piraha] Nevins, A., Pesetsky, D., & Rodrigues, C. (2009). Pirahã exceptionality: A reassessment. *Language*, 85(2), 355–404. https://doi.org/10.1353/lan.0.0107 — verified (Crossref; OpenAlex abstract checked; claim 26 narrowed to "most" of the other properties, per abstract)
- [@pavlick2023symbols] Pavlick, E. (2023). Symbols and grounding in large language models. *Philosophical Transactions of the Royal Society A*, 381(2251), 20220041. https://doi.org/10.1098/rsta.2022.0041 — verified (Crossref; OpenAlex abstract checked; claim 87 rewritten to match abstract; pass p90, R65: full text checked via Europe PMC PMC10239679)
- [@pearson2015heterogeneity] Pearson, J., & Kosslyn, S. M. (2015). The heterogeneity of mental representation: Ending the imagery debate. *PNAS*, 112(33), 10089–10092. https://doi.org/10.1073/pnas.1504933112 — verified (Crossref; OpenAlex abstract checked; D5 Status use re-attributed: the authors argue from the depictive side, not inside the symbolic camp)
- [@piantadosi2012bootstrapping] Piantadosi, S. T., Tenenbaum, J. B., & Goodman, N. D. (2012). Bootstrapping in a language of thought: A formal model of numerical concept learning. *Cognition*, 123(2), 199–217. https://doi.org/10.1016/j.cognition.2011.11.005 — verified (Crossref; PubMed abstract and author PDF checked; claim 43 now states the authors' own claim and their answer to Rips et al.; inference framing out of scope)
- [@pietraszewski2022why] Pietraszewski, D., & Wertz, A. E. (2022). Why evolutionary psychology should abandon modularity. *Perspectives on Psychological Science*, 17(2), 465–490. https://doi.org/10.1177/1745691621997113 — verified (Crossref; PubMed; full text checked via Europe PMC PMC8902029; online 2021)
- [@pinker1988language] Pinker, S., & Prince, A. (1988). On language and connectionism: Analysis of a parallel distributed processing model of language acquisition. *Cognition*, 28(1–2), 73–193. https://doi.org/10.1016/0010-0277(88)90032-7 — verified (Crossref; PubMed record without abstract; content checked against SEP "Connectionism" and the pinker2002past abstract)
- [@pinker1990natural] Pinker, S., & Bloom, P. (1990). Natural language and natural selection. *Behavioral and Brain Sciences*, 13(4), 707–727. https://doi.org/10.1017/S0140525X00081061 — verified (Crossref; OpenAlex abstract checked)
- [@pinker1997mind] Pinker, S. (1997). *How the Mind Works*. W. W. Norton. No DOI — verified (Library of Congress catalogue, LCCN 97001855: New York: Norton, c1997; https://lccn.loc.gov/97001855)
- [@pinker1999words] Pinker, S. (1999). *Words and Rules: The Ingredients of Language*. Basic Books. No DOI — verified (Library of Congress catalogue, LCCN 99043013: New York: Basic Books, c1999; https://lccn.loc.gov/99043013)
- [@pinker2002past] Pinker, S., & Ullman, M. T. (2002). The past and future of the past tense. *Trends in Cognitive Sciences*, 6(11), 456–463. https://doi.org/10.1016/S1364-6613(02)01990-3 — verified (Crossref; PubMed abstract checked)
- [@pinker2005faculty] Pinker, S., & Jackendoff, R. (2005). The faculty of language: What's special about it? *Cognition*, 95(2), 201–236. https://doi.org/10.1016/j.cognition.2004.08.004 — verified (Crossref; PubMed abstract checked)
- [@pinker2005mind] Pinker, S. (2005). So how does the mind work? *Mind & Language*, 20(1), 1–24. https://doi.org/10.1111/j.0268-1064.2005.00274.x — verified (Crossref; OpenAlex abstract checked)
- [@progovac2015evolutionary] Progovac, L. (2015). *Evolutionary Syntax*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780198736547.001.0001 — verified (Crossref; OpenAlex publisher abstract checked)
- [@pylyshyn1999vision] Pylyshyn, Z. (1999). Is vision continuous with cognition? The case for cognitive impenetrability of visual perception. *Behavioral and Brain Sciences*, 22(3), 341–365. https://doi.org/10.1017/S0140525X99002022 — verified (Crossref; OpenAlex abstract checked)
- [@pylyshyn2002mental] Pylyshyn, Z. W. (2002). Mental imagery: In search of a theory. *Behavioral and Brain Sciences*, 25(2), 157–182. https://doi.org/10.1017/S0140525X02000043 — verified (Crossref; OpenAlex abstract checked)
- [@quiltydunn2020perceptual] Quilty-Dunn, J. (2020). Perceptual pluralism. *Noûs*, 54(4), 807–838. https://doi.org/10.1111/nous.12285 — verified (Crossref; OpenAlex abstract checked; online 2019)
- [@quiltydunn2023best] Quilty-Dunn, J., Porot, N., & Mandelbaum, E. (2023). The best game in town: The reemergence of the language-of-thought hypothesis across the cognitive sciences. *Behavioral and Brain Sciences*, 46, e261. https://doi.org/10.1017/S0140525X22002849 — verified (Crossref; OpenAlex abstract checked; online 2022; article number e261 added)
- [@quiltydunn2023language] Quilty-Dunn, J., Porot, N., & Mandelbaum, E. (2023). The language-of-thought hypothesis as a working hypothesis in cognitive science. *Behavioral and Brain Sciences*, 46, e292. https://doi.org/10.1017/S0140525X23002431 — verified (Crossref; OpenAlex abstract checked; authors' response; article number e292 added)
- [@ratliff2008language] Ratliff, K. R., & Newcombe, N. S. (2008). Is language necessary for human spatial reorientation? Reconsidering evidence from dual task paradigms. *Cognitive Psychology*, 56(2), 142–163. https://doi.org/10.1016/j.cogpsych.2007.06.002 — verified (Crossref; PubMed abstract checked; online 2007)
- [@rey2014innate] Rey, G. (2014). Innate *and* learned: Carey, mad dog nativism, and the poverty of stimuli and analogies (yet again). *Mind & Language*, 29(2), 109–132. https://doi.org/10.1111/mila.12044 — verified (Crossref; OpenAlex abstract checked; claim 38 qualified with Rey's ecumenical conclusion)
- [@rips2006giving] Rips, L. J., Asmuth, J., & Bloomfield, A. (2006). Giving the boot to the bootstrap: How not to learn the natural numbers. *Cognition*, 101(3), B51–B60. https://doi.org/10.1016/j.cognition.2005.12.001 — verified (Crossref; PubMed abstract checked; Mod-10 example confirmed in piantadosi2012bootstrapping's summary of the paper)
- [@rips2008numerical] Rips, L. J., Bloomfield, A., & Asmuth, J. (2008). From numerical concepts to concepts of number. *Behavioral and Brain Sciences*, 31(6), 623–642. https://doi.org/10.1017/S0140525X08005566 — verified (Crossref; OpenAlex abstract checked)
- [@rips2013statistical] Rips, L. J., Asmuth, J., & Bloomfield, A. (2013). Can statistical learning bootstrap the integers? *Cognition*, 128(3), 320–330. https://doi.org/10.1016/j.cognition.2013.04.001 — verified (Crossref; PubMed abstract checked)
- [@ryan2015engram] Ryan, T. J., Roy, D. S., Pignatelli, M., Arons, A., & Tonegawa, S. (2015). Engram cells retain memory under retrograde amnesia. *Science*, 348(6238), 1007–1013. https://doi.org/10.1126/science.aaa5542 — verified (Crossref; PubMed abstract checked; claim 73 qualified: connectivity proposed for storage, synaptic strengthening for retrieval)
- [@samuels1998evolutionary] Samuels, R. (1998). Evolutionary psychology and the massive modularity hypothesis. *British Journal for the Philosophy of Science*, 49(4), 575–602. https://doi.org/10.1093/bjps/49.4.575 — verified (Crossref; OpenAlex abstract checked)
- [@samuels2010classical] Samuels, R. (2010). Classical computationalism and the many problems of cognitive relevance. *Studies in History and Philosophy of Science Part A*, 41(3), 280–293. https://doi.org/10.1016/j.shpsa.2010.07.006 — verified (Crossref; OpenAlex; publisher abstract elided in open indexes, content checked against the Semantic Scholar summary of the abstract: relevance problems do not ground rejecting classical computationalism)
- [@schneider2011language] Schneider, S. (2011). *The Language of Thought: A New Philosophical Direction*. MIT Press. https://doi.org/10.7551/mitpress/9780262015578.001.0001 — verified (Crossref monograph record, title and subtitle; publisher abstract checked: the central system is given a computational theory based on the Global Workspace approach; claim 9 and the D1' table row qualified accordingly)
- [@shanahan2005applying] Shanahan, M., & Baars, B. (2005). Applying global workspace theory to the frame problem. *Cognition*, 98(2), 157–176. https://doi.org/10.1016/j.cognition.2004.11.007 — verified (Crossref; PubMed 16307957; abstract checked)
- [@smolensky1988proper] Smolensky, P. (1988). On the proper treatment of connectionism. *Behavioral and Brain Sciences*, 11(1), 1–23. https://doi.org/10.1017/S0140525X00052432 — verified (Crossref; abstract checked; claim 83 rewritten: the 1988 paper proposes the subsymbolic level and rule-governed competence as a higher-level description, while vector encoding of structures is the tensor-product paper's contribution)
- [@smolensky1990tensor] Smolensky, P. (1990). Tensor product variable binding and the representation of symbolic structures in connectionist systems. *Artificial Intelligence*, 46(1–2), 159–216. https://doi.org/10.1016/0004-3702(90)90007-M — verified (Crossref; DBLP journals/ai/Smolensky90; abstract elided in open indexes, content checked against the Semantic Scholar summary)
- [@smolensky2006harmonic] Smolensky, P., & Legendre, G. (2006). *The Harmonic Mind: From Neural Computation to Optimality-Theoretic Grammar* (2 vols.). MIT Press. No DOI located — verified (Library of Congress record LCCN 2005054385: Cambridge, Mass.: MIT Press, c2006, 2 v., v. 1 Cognitive architecture, v. 2 Linguistic and philosophical implications; Crossref-indexed reviews, e.g. https://doi.org/10.1017/S0952675709001766; content checked against secondary summaries only)
- [@smolensky2022neurocompositional] Smolensky, P., McCoy, R. T., Fernandez, R., Goldrick, M., & Gao, J. (2022). Neurocompositional computing: From the central paradox of cognition to a new generation of AI systems. *AI Magazine*, 43(3), 308–322. https://doi.org/10.1002/aaai.12065 — verified (Crossref, 5 authors; abstract checked)
- [@sperber1994modularity] Sperber, D. (1994). The modularity of thought and the epidemiology of representations. In L. A. Hirschfeld & S. A. Gelman (Eds.), *Mapping the Mind: Domain Specificity in Cognition and Culture* (pp. 39–67). Cambridge University Press. https://doi.org/10.1017/CBO9780511752902.003 — verified (Crossref chapter and book records, editors confirmed; content checked against SEP "Modularity of Mind" and secondary sources)
- [@sperber2005modularity] Sperber, D. (2005). Modularity and relevance: How can a massively modular mind be flexible and context-sensitive? In P. Carruthers, S. Laurence, & S. Stich (Eds.), *The Innate Mind: Structure and Contents* (pp. 53–68). Oxford University Press. https://doi.org/10.1093/acprof:oso/9780195179675.003.0004 — verified (Crossref chapter record with subtitle; book record confirms editors; abstract checked)
- [@spelke2003makes] Spelke, E. S. (2003). What makes us smart? Core knowledge and natural language. In D. Gentner & S. Goldin-Meadow (Eds.), *Language in Mind* (pp. 277–312). MIT Press. https://doi.org/10.7551/mitpress/4117.003.0017 — verified (Crossref chapter record, pp. 277–312; no abstract deposited; content consistent with secondary summaries)
- [@spelke2017core] Spelke, E. S. (2017). Core knowledge, language, and number. *Language Learning and Development*, 13(2), 147–170. https://doi.org/10.1080/15475441.2016.1263572 — verified (Crossref; OpenAlex abstract checked)
- [@tooby1992psychological] Tooby, J., & Cosmides, L. (1992). The psychological foundations of culture. In J. H. Barkow, L. Cosmides, & J. Tooby (Eds.), *The Adapted Mind* (pp. 19–136). Oxford University Press. https://doi.org/10.1093/oso/9780195060232.003.0002 — verified (Crossref chapter and book records, editors confirmed; content checked against SEP "Evolutionary Psychology")
- [@trettenbrein2016demise] Trettenbrein, P. C. (2016). The demise of the synapse as the locus of memory: A looming paradigm shift? *Frontiers in Systems Neuroscience*, 10, 88. https://doi.org/10.3389/fnsys.2016.00088 — verified (Crossref; OpenAlex abstract checked)
- [@ullman1997neural] Ullman, M. T., Corkin, S., Coppola, M., Hickok, G., Growdon, J. H., Koroshetz, W. J., & Pinker, S. (1997). A neural dissociation within language: Evidence that the mental dictionary is part of declarative memory, and that grammatical rules are processed by the procedural system. *Journal of Cognitive Neuroscience*, 9(2), 266–276. https://doi.org/10.1162/jocn.1997.9.2.266 — verified (Crossref, 7 authors; abstract checked)
- [@ullman2005moving] Ullman, M. T., & Walenski, M. (2005). Moving past the past tense. *Brain and Language*, 93(2), 248–252. https://doi.org/10.1016/j.bandl.2004.10.004 — verified (Crossref; PubMed 15781308 lists pp. 248–252 as the discussion of embick2005cognitive; text not accessible, content not checked; non-peer-reviewed reply; added in pass p90, R62)
- [@ullman2005neural] Ullman, M. T., Pancheva, R., Love, T., Yee, E., Swinney, D., & Hickok, G. (2005). Neural correlates of lexicon and grammar: Evidence from the production, reading, and judgment of inflection in aphasia. *Brain and Language*, 93(2), 185–238. https://doi.org/10.1016/j.bandl.2004.10.001 — verified (Crossref, 6 authors; PubMed 15781306; full text read for the Distributed Morphology passage, p. 227; added in pass p90, R62)
- [@varley2005agrammatic] Varley, R. A., Klessinger, N. J. C., Romanowski, C. A. J., & Siegal, M. (2005). Agrammatic but numerate. *PNAS*, 102(9), 3519–3524. https://doi.org/10.1073/pnas.0407470102 — verified (Crossref; PubMed; abstract checked)
- [@watumull2014recursion] Watumull, J., Hauser, M. D., Roberts, I. G., & Hornstein, N. (2014). On recursion. *Frontiers in Psychology*, 4, 1017. https://doi.org/10.3389/fpsyg.2013.01017 — verified (Crossref; OpenAlex abstract checked; published January 2014 in volume 4)
- [@watumull2024language] Watumull, J. (2024). Language is a "quite useless" tool: A rejoinder to Fedorenko, Piantadosi, and Gibson's "Language is primarily a tool for communication rather than thought". *Biolinguistics*, 18, e15229. https://doi.org/10.5964/bioling.15229 — verified (Crossref; abstract checked; article number e15229 added)
- [@woolgar2018fluid] Woolgar, A., Duncan, J., Manes, F., & Fedorenko, E. (2018). Fluid intelligence is supported by the multiple-demand system not the language system. *Nature Human Behaviour*, 2(3), 200–204. https://doi.org/10.1038/s41562-017-0282-3 — verified (Crossref publisher title; PubMed 31620646 lists the author-manuscript title "The multiple-demand system but not the language system supports fluid intelligence"; abstract checked)
- [@yang2016price] Yang, C. (2016). *The Price of Linguistic Productivity: How Children Learn to Break the Rules of Language*. MIT Press. https://doi.org/10.7551/mitpress/9780262035323.001.0001 — verified (Crossref, typed edited-book but sole-authored; publisher abstract checked for the Tolerance Principle)

### Seed-list corrections

- "Fodor 2010 TLS 'Woof, woof'": confirmed as a review of Carey (2009), *Times Literary
  Supplement*, 8 October 2010, pp. 7-8 (non-peer-reviewed); one secondary source gives "p. 78".
- "Rey 2014; Carey 2014 reply": Carey's reply is titled "On learning new primitives in the
  language of thought: Reply to Rey", *Mind & Language* 29(2), 133-166.
- "Fodor 2007 'The revenge of the given'": Crossref indexes only the 2023 second-edition
  reprint (pp. 99-109); the 2007 first-edition page range (105-116) is from memory and
  unconfirmed.
- "Quilty-Dunn 2020 Noûs": issue year 2020 (54(4)); published online 2019.
- "Pietraszewski & Wertz": issue year 2022 (17(2)); published online 2021 (not in seed list,
  added).
- "Clarke & Beck 2021 BBS": confirmed; the authors' response is "Numbers, numerosities, and
  new directions".
- "Smolensky & Legendre 2006": confirmed as a two-volume MIT Press work via reviews; no DOI
  located.
- "Martins & Boeckx 2019": confirmed; Berwick and Chomsky's reply in the same journal
  ("All or nothing", e3000539) added.
- All other seeds confirmed as stated.
