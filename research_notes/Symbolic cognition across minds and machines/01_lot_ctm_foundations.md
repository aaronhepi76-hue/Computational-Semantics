---
id: "01"
slug: lot_ctm_foundations
title: "Classical computational theory of mind, the Language of Thought, and Marr's levels"
cluster: A
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, Consensus, PubMed, Crossref, OpenAlex, arXiv API, publisher pages]
queries: ["language of thought hypothesis symbolic compositional representation 2024 2025", "best game in town language of thought BBS commentaries (Crossref, ISSN 0140-525X, 2023)", "Gallistel King Memory and the Computational Brain critique addressable read-write memory", "Lake Baroni 2023 meta-learning compositionality Fodor Pylyshyn systematicity critique", "Marr Poggio 1976 From understanding computation to understanding neural circuitry AI Memo 357", "Dehaene symbols and mental programs human singularity criticism baboons", "Sable-Meyer geometric shape regularity effect human brain fMRI MEG", "Crossref bibliographic lookups for every seed and added source", "PubMed E-utilities abstracts for Dehaene-lab, comparative and infant papers", "p90 (2026-12-07): Crossref sub-article DOIs 10.7554/eLife.106464.N.saK and eLife API peer-review records", "p90: Crossref and Springer pages for Aizawa 1997 and Hadley 1997", "p90: OpenAlex works citing quiltydunn2023best, mcgrath2023properties and quiltydunn2023language, screened for co-occurrence or clustering analyses", "p90: Churchland and Sejnowski 1988 reprint; Cummins 2012 precis; What Babies Know chapter abstracts"]
related_topics: ["02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13"]
---

# Classical computational theory of mind, the Language of Thought, and Marr's levels

## Scope

This note lays the theoretical foundation for the review. It covers: (a) what discrete,
substrate-independent symbol manipulation is, traced from Turing through
Newell and Simon to Fodor and Pylyshyn; (b) the diagnostic properties of a Language of
Thought (LoT) as defined by Fodor (1975, 1987, 2008), Fodor and Pylyshyn (1988), and
Quilty-Dunn, Porot and Mandelbaum (2023), together with the 30 BBS commentaries on that
article and the authors' reply; (c) Marcus's algebraic mind; (d) Pinker's computational
theory of mind, the words-and-rules theory and the Fodor–Pinker exchange; (e) Gallistel
and King's argument from the nature of computation to constraints on neural memory;
(f) Dehaene et al.'s (2022) "symbols and mental programs" hypothesis; (g) Marr's,
Pylyshyn's and Newell's levels and the documented pitfalls of level-crossing inference;
and (h) the Fodor–Pylyshyn "implementation" argument and the Fodor–McLaughlin reply to
Smolensky on systematicity.

Left to other subtopics, and only cross-referenced here: Merge and the neurobiology of
syntax (02); animal navigation and timing calculators (03); animal number and logic (04);
infant core knowledge (05); combination of core systems through language and
bootstrapping (06); comparative sequence and recursion data (07); neural variable binding
and addressable memory (08); out-of-distribution failures of networks (09); formal vs
functional competence and LLMs (10); neurosymbolic architectures (11); causal
abstraction (12); and the internal debates in detail (13).

Framing note (charter §4.1). Several sources marshalled for the LoT (Piantadosi et al.
2016; parts of Quilty-Dunn et al. 2023 §3; Sablé-Meyer et al. 2022) embed LoT-structured
hypothesis spaces inside a probabilistic-inference model. Only their representational
results (which primitives and which composition rules fit human data) are reported here;
the inference framing is out of scope and is not offered as an explanation. Minimum
description length (Dehaene's complexity metric) is information-theoretic and in scope.
Associationist and statistical models appear only as targets of symbolic-camp
refutations.

## Seed verification log

All seeds were checked against Crossref, OpenAlex, PubMed, publisher pages or library
records. Corrections:

- Turing, "On computable numbers": appeared in *Proceedings of the London Mathematical
  Society* s2-42(1), 230–265, with Crossref issue date **1937** (read November 1936; often
  cited as 1936). A correction followed in s2-43 (1938), 544–546. Key used:
  `turing1937computable`.
- Mandelbaum et al. (2022), "Problems and mysteries of the many languages of thought": the
  seed's author list was wrong. Crossref gives Mandelbaum, Dunham, Feiman, Firestone,
  Green, Harris, Kibbe, Kurdi, Mylopoulos, Shepherd, Wellwood, **Porot**, Quilty-Dunn
  (13 authors; no "Westra"). *Cognitive Science* 46(12), e13225.
- Quilty-Dunn, Porot & Mandelbaum: published online 6 December 2022; volume 46 (2023),
  article e261. The authors' reply is e292 (2023).
- Marr & Poggio: MIT AI Memo **AIM-357**, 1 May 1976 (DSpace hdl 1721.1/5782). Its abstract
  describes **four** levels, not three (see finding 55).
- Newell (1980) "Physical symbol systems", *Cognitive Science* 4(2), 135–183: Crossref
  holds two DOIs for the same article (10.1207/s15516709cog0402_2 and
  10.1016/S0364-0213(80)80015-2).
- Mandelbaum (2016), Noûs 50(3), 629–658: online 2015.
- Rescorla's SEP entries: "The Computational Theory of Mind" (first published 16 Oct 2015;
  substantive revision 18 Dec 2024); "The Language of Thought Hypothesis" (first published
  28 May 2019; substantive revision 16 Oct 2023). Both are by Michael Rescorla.
- All other seeds (Newell & Simon 1976; Newell 1982; Fodor 1975, 1983, 1987, 2000, 2005,
  2008; Fodor & Pylyshyn 1988; Fodor & McLaughlin 1990; Pylyshyn 1984; Marr 1982; Pinker
  1994, 1997, 1999, 2005; Pinker & Prince 1988; Marcus 1998, 2001; Gallistel & King 2009;
  Dehaene et al. 2022) were confirmed as stated.

## Key findings

### A. What discrete, substrate-independent symbol manipulation is (lineage)

**Takeaway.** The classical notion is a conjunction of four ideas: discrete tokens of a
finite type inventory (Turing), processes defined over the tokens' form rather than their
meaning (Fodor's formality condition), symbols as physical patterns that designate and
compose (Newell and Simon), and multiple realisability, which licenses describing the
algorithm independently of its hardware (Fodor 1974).

1. Turing defined effective computation as the behaviour of a machine with finitely many
   internal states that reads, writes and erases tokens drawn from a finite alphabet on an
   unbounded tape. The machine was modelled on a human clerk computing with paper, and a
   universal machine can simulate any other from its description. This supplies the
   discrete-token and form-driven-operation ideas later exported to cognition, and also the
   read/write tape that Gallistel and King treat as an architectural requirement (finding
   40). [Marr:C/A] [Evidence:formal] [@turing1937computable]
2. McCulloch and Pitts showed that nets of idealised all-or-none neurons compute
   propositional-logic functions. This is the first proposal that neural hardware
   implements discrete logical operations, and the root of the "implementational" reading
   of neural networks. [Marr:A/I; link: the logical function is the algorithmic
   description of the idealised neural net] [Evidence:formal] [@mcculloch1943logical]
3. Chomsky's review of Skinner argued that stimulus–response association cannot explain
   speakers' production and comprehension of novel sentences governed by abstract
   structure. It set the competence-based, anti-associationist argument pattern that
   Fodor and Pylyshyn, Pinker and Marcus later reuse (cross-ref 02). [Marr:C]
   [Evidence:theoretical] [@chomsky1959review]
4. Newell, Shaw and Simon presented a heuristic program for logic proofs as a theory of
   human problem solving. They began the practice of treating programs as psychological
   hypotheses at the algorithmic level. [Marr:A] [Evidence:computational]
   [@newell1958elements]
5. Newell and Simon's Turing Award lecture states the Physical Symbol System Hypothesis:
   "A physical symbol system has the necessary and sufficient means for general
   intelligent action". Symbols are physical patterns that occur as components of
   expressions, and processes create, modify, copy and destroy expressions. The lecture
   pairs this with a heuristic-search hypothesis. [Marr:C/A] [Evidence:theoretical]
   [@newell1976computer]
6. Newell (1980) gave the formal account: an entity X *designates* an entity Y relative
   to a process P if, when P takes X as input, its behaviour depends on Y; *interpretation*
   is the act of accepting as input an expression that designates a process and then
   performing that process. (The wording "can either affect the object itself or behave in
   ways dependent on the object" is Newell and Simon's 1976 definition [@newell1976computer].) Newell defines
   symbol systems as universal machines, so physical symbol systems are universal, that is,
   equivalent in power to Turing machines. [corrected by verifier]
   [Marr:A] [Evidence:formal] [@newell1980physical]
7. Fodor's "special sciences" argument holds that psychological kinds are multiply
   realisable, so psychological laws need not map onto physical kinds. This is the
   philosophical warrant for "substrate independence" and for the autonomy of the
   algorithmic level from the implementational level. [Marr:A vs I] [Evidence:theoretical]
   [@fodor1974special]
8. Fodor's *formality condition*: mental processes have access only to the formal
   (non-semantic) properties of representations. Content becomes causally relevant only
   because syntax is arranged to mirror semantic relations. This is the precise sense in
   which a symbol's causal role "depends on its form". [Marr:A] [Evidence:theoretical]
   [@fodor1980methodological]
9. The computational theory of mind (CTM: cognition is Turing-style computation over
   mental symbols) and the LoT hypothesis (mental representations have compositional
   syntax and semantics) are distinct theses. Rescorla's encyclopaedia entries survey them
   separately. Chalmers (2023) explicitly separates a *representational* LoT (structured
   representations) from a *computational* LoT (symbolic computation over them). He
   accepts the former and rejects the latter. [Marr:A] [Evidence:review]
   [@rescorla2015computational; @rescorla2019language; @chalmers2023computational]

**Inferences.** For this review, "discrete symbolic representation" should be treated as
a bundle whose parts can dissociate. A system can have structured representations
without classical (formality-condition) computation (Chalmers's representational LoT),
and it can compute over discrete tokens without full role–filler independence. Each claim
should say which component is at stake.

### B. The LoT and its diagnostic properties (Fodor; Fodor & Pylyshyn; Quilty-Dunn, Porot & Mandelbaum)

**Takeaway.** Fodor grounded the LoT in the claim that every plausible model of cognition
is computational and computation needs a representational medium. Fodor and Pylyshyn
added productivity, systematicity, compositionality and inferential coherence.
Quilty-Dunn, Porot and Mandelbaum (QDPM) replace these with six clustered properties,
argued for abductively across perception, infancy, animal cognition, intuitive reasoning
and computational modelling. The commentaries mainly object that the evidence does not
discriminate LoT from other formats, that perception is iconic, that infant and animal
logical inference is not established, and that the argument crosses levels of analysis.

10. Fodor (1975) argued that the only remotely plausible models of perception, concept
    learning and choice are computational, and that computation presupposes a medium of
    representation distinct from any natural language. That medium must therefore exist
    in preverbal infants and animals. A corollary is that concept learning, as hypothesis
    formation and confirmation, presupposes the concepts to be learned, which yields his
    concept nativism (cross-ref 05, 13). [Marr:C/A] [Evidence:theoretical]
    [@fodor1975language]
11. In *Psychosemantics* (appendix) and Fodor and Pylyshyn (1988), the LoT is the thesis
    that mental representations have combinatorial syntax and semantics and that mental
    processes are sensitive to that structure. The supporting arguments are four.
    Productivity: unboundedly many thoughts from finite means, under a
    competence/performance idealisation. Systematicity: the capacity to think *aRb* goes
    with the capacity to think *bRa*. Compositionality: constituents contribute the same
    content across contexts. Systematicity of inference: inferences of the same logical
    form are handled alike. [Marr:A] [Evidence:theoretical]
    [@fodor1987psychosemantics; @fodor1988connectionism]
12. *LOT 2* restates the hypothesis with compositionality at its centre: most of what is
    known about concepts follows from the compositionality of thought. It adds
    referentialist content, atomistic concept individuation and an attack on
    "pragmatism", and repeats that cognitive processes are computations, not
    associations. [Marr:C/A] [Evidence:theoretical] [@fodor2008lot]
13. "Inferential promiscuity" comes from Stich (1978). Beliefs, unlike subdoxastic states,
    are available for inference with an unlimited range of other beliefs. QDPM adopt it as
    LoT property (v). [Marr:A] [Evidence:theoretical]
    [@stich1978beliefs; @quiltydunn2023best]
14. QDPM's six core properties, as defined in the article (preprint text checked):
    (i) **discrete constituents**: separable constituents for individuals and features,
    so that deleting SQUARE from "that is a pink square object" leaves the other
    constituents intact, whereas an icon encodes colour and shape holistically;
    (ii) **role–filler independence**: roles are typed independently of their fillers and
    fillers keep their identity across roles (JOHN as agent or patient); they argue that
    tensor-product bindings simulate compositionality but fail to preserve the identity of
    the bound elements; (iii) **predicate–argument structure**: truth-evaluable predication
    instantiated in the vehicle itself, not merely the capacity to express a proposition;
    (iv) **logical operators**: discrete NOT, AND, OR, IF constituents that support
    operations sensitive to logical form alone; (v) **inferential promiscuity**:
    automatic inference independent of natural language, by rules built into the
    architecture; (vi) **abstract conceptual content**: symbols for categories that carry
    no particular sensory detail. [Marr:A] [Evidence:review]
    [@quiltydunn2023best; @hummel2011getting]
15. QDPM's method departs from the classical one in three ways. First, no single property
    is necessary; the LoT is treated as a homeostatic property cluster, and the
    co-occurrence of independently probed properties is the abductive evidence. Second,
    they set systematicity and productivity aside as the main argument, granting (after
    Camp) that maps can be compositional. Third, they allow several LoTs across systems
    and species, some non-recursive, and pluralism of formats (icons, analog magnitudes,
    maps). The LoT is "the best game in town", not the "only game in town". [Marr:A]
    [Evidence:theoretical] [@quiltydunn2023best; @camp2007thinking]
16. *Computational modelling.* QDPM cite concept-learning experiments in which learning
    curves are best fitted by representational languages containing the full set of
    Boolean connectives plus first-order but not second-order quantification
    (Piantadosi et al. 2016). They also cite the Dehaene-lab "languages" of geometry
    (section E). Only the representational result is used here. QDPM concede (their
    note 5) that the algorithmic reality of such models needs independent behavioural
    evidence. [Marr:A] [Evidence:computational]
    [@quiltydunn2023best; @piantadosi2016logical]
17. *Perception: object files.* QDPM's evidence that object files are LoT-like runs as
    follows. Features such as colour and orientation are lost independently in visual
    working memory. Feature-swap errors show that property representations keep their
    identity across bindings. Tracked individuals persist through feature changes (role
    and filler independence). Object-specific preview benefits transfer from a picture to
    the corresponding word but not to associates (bread–butter), which indicates abstract
    content. Several effects persist under articulatory suppression. The paradigm
    anchoring object files is the object-specific preview benefit. [Marr:A]
    [Evidence:behavioural]
    [@quiltydunn2023best; @kahneman1992reviewing; @green2021object]
18. *Perception of relations.* Participants searching two-person scenes for a target actor
    (by gender or shirt colour) responded more slowly when the target's event role
    switched between trials. This happened although role was orthogonal to the task and
    never mentioned, and posture differences did not fully explain it. Agent and patient
    roles are therefore extracted rapidly and spontaneously from vision, a perceptual
    role–filler signature (cross-ref 08). [Marr:A] [Evidence:behavioural]
    [@hafri2018encoding]
19. *Infancy and animals.* Twelve- and 19-month-olds shown a scene in which one of two
    objects must be in a cup looked longer when the outcome violated a
    disjunctive-syllogism (DS) inference, with adult-like oculomotor signatures at the
    moment of inference (Cesana-Arlotti et al. 2018). However, in a four-cup task that
    removes a non-logical "maybe A, maybe B" strategy, 2.5-year-olds fail and 3-year-olds
    succeed (Mody & Carey 2016). Monkeys (baboons) have been reported to reason by DS
    (Ferrigno et al. 2021). QDPM adopt LoT-based DS as a "working hypothesis" and
    acknowledge Carey's scepticism. Leahy and Carey (2020) offer a non-DS alternative:
    early success can rest on minimal representations of possibility, which encode no
    modal status and need not have logical structure, whereas modal representations that
    mark possibility symbolically are acquired later [corrected by verifier]
    (cross-ref 04, 05). [Marr:A] [Evidence:developmental] [Evidence:comparative]
    [@cesanaarlotti2018precursors; @mody2016emergence; @ferrigno2021reasoning; @leahy2020acquisition; @quiltydunn2023best]
20. *Intuitive (System-1) cognition.* Mandelbaum argues that implicit biases respond to
    logical interventions and argument, not only to counterconditioning and extinction,
    which an associative structure predicts. Implicit biases therefore reflect
    unconscious, propositionally structured beliefs. QDPM add automatic sensitivity to
    logical form in belief-bias paradigms. [Marr:A] [Evidence:behavioural]
    [@mandelbaum2016attitude; @quiltydunn2023best]
21. *Deep networks.* QDPM argue that deep convolutional networks classify images while
    lacking the competences the LoT case rests on: object individuation, global shape and
    inter-object relations. They report that image-classification networks rely on local
    contour cues and that a text-to-image model failed to distinguish "a spoon in a cup"
    from "a cup on a spoon". They explicitly make "no claims about in-principle
    limitations" of such networks. [Marr:A] [Evidence:review] [@quiltydunn2023best]
22. *BBS commentaries (30, e262–e291) and their main objections* (from the Crossref and
    Cambridge abstracts):
    (a) *The evidence does not discriminate formats.* Given QDPM's own pluralism, the
    evidence fits other formats (Attah & Machery). The arguments "miss the mark" and the
    hypothesis may be unfalsifiable (Pereplyotchik). The LoT is at best a sometimes-useful
    abstraction over processes and mechanisms that fail to fully live up to LoT
    requirements (Roskies & Allen) [corrected by verifier]. The
    target article engages straw opponents (Madva).
    (b) *Perception is iconic.* The cited object-file evidence concerns perceptual working
    memory, not perception, and perception is iconic; working-memory representations hold
    recoded iconic remnants "in a discursive envelope" (Block).
    (c) *Infants and animals.* There is no good evidence of nonlinguistic deductive DS,
    and animals and prelinguistic children "probably do not make logical inferences"
    (Carey). There is no convincing evidence that infants have discrete representations of
    abstract relations, so the infant LoT is "incomplete" (Hochmann). Sortal kinds may
    depend on word learning (Xu). Animal thought can be explained representationally
    without abstract concepts (Kaufmann & Newen).
    (d) *Poor fit to human cognition.* Discrete constituents, role–filler independence and
    logical operators fit actual human cognition poorly (Lupyan).
    (e) *Level-crossing.* Inferring an LoT from the success of models built on logical
    formulas or programs "problematically crosses levels of analysis": it identifies
    algorithmic-level representations from computational-level inductive biases
    (Griffiths, Kumar & McCoy). [corrected by verifier]
    (f) *Diagnostic or constitutive.* If the properties are diagnostic, their clustering
    needs a homeostatic mechanism. Whether deep networks are rivals to LoTs or possible
    implementations turns on this choice (McGrath, Russin, Pavlick & Feiman).
    (g) *Representational vs computational LoT.* QDPM defend structured representation,
    not the strong computational thesis at the heart of the classical–connectionist
    debate (Chalmers).
    Supportive or extending commentaries: older arguments remain potent against
    deflationism and dispositionalism (Antony); vision is compositional (Hafri, Green &
    Firestone); logical cognition dissociates from natural language (Cesana-Arlotti); the
    LoT is a working hypothesis for development (Kibbe); on the assumption that language
    structures thought, the formal structure of human language can generate hypotheses
    about distinctively human cognitive traits (Dupre) [corrected by verifier].
    [Evidence:review]
    [@attah2023evidence; @pereplyotchik2023evidence; @roskies2023language; @madva2023stop; @block2023perception; @carey2023nonlinguistic; @hochmann2023incomplete; @xu2023core; @kaufmann2023animal; @lupyan2023language; @griffiths2023hazards; @mcgrath2023properties; @chalmers2023computational; @antony2023never; @hafri2023compositionality; @dupre2023linguistic]
23. The authors' reply, titled "The language-of-thought hypothesis as a working hypothesis
    in cognitive science", says commentators "raised concerns about the evidence and
    offered fascinating extensions". It recasts the LoT as a working hypothesis and lists
    empirical questions for the next decade. Mandelbaum et al. (2022) independently argue
    that recent evidence supports the LoT but reveals diversity across systems, stages of
    development and species, and they call for a typology of LoTs. [Marr:A]
    [Evidence:review] [@quiltydunn2023language; @mandelbaum2022problems]

**Inferences.** QDPM's cluster strategy changes what counts as evidence. A single
signature, such as a feature-swap error or a DS looking-time effect, is weak on its own;
co-occurrence across independently identified systems carries the weight. This makes the
review's evidence matrix the right instrument: each landmark paradigm should be tagged
with which of the six properties it bears on. Carey's and Hochmann's commentaries mean
that property (iv), logical operators, is the least secure in nonlinguistic minds.

**Gaps.** I could read the target article's preprint text but not the body of the reply
(e292), so how QDPM answered each objection is not documented here.

### C. Marcus's algebraic mind

**Takeaway.** Marcus specifies the machinery of symbol manipulation at the algorithmic
level: variables, operations over variables, structured representations and
individual-versus-kind representation. He defends it chiefly by the argument that
humans generalise freely outside the training space whereas
back-propagation-trained multilayer networks do not. The infant rule-learning result
offered as developmental support has a weak replication record.

24. *The Algebraic Mind* defends three hypotheses. First, the mind represents abstract
    relationships between variables and applies operations over variables uniformly to
    all instances of a type, including novel ones. Second, it has a mechanism for
    structured (hierarchical, recursive) representation that keeps role and filler
    distinct. Third, it distinguishes mental representations of individuals from
    representations of kinds, so that a particular entity can be tracked independently of
    its category. Marcus allows that this machinery may be implemented in neural networks
    (the subtitle is "Integrating connectionism and cognitive science"). His target is
    eliminative connectionism, not neural implementation as such. [Marr:A] [Evidence:theoretical]
    [@marcus2001algebraic]
25. Marcus (1998) distinguishes generalisation *inside* from generalisation *outside* the
    training space. Humans extend universally quantified one-to-one mappings, such as
    identity, to items with features never seen in training. Multilayer networks trained by
    back-propagation do not, because of "training independence": the weights feeding an
    output unit whose feature was never active in training are not adjusted. In the
    examples Marcus reports, the trained networks failed to extend identity to novel items
    and to complete sentence frames such as "a rose is a rose, a blicket is a ___". The
    networks are the target here; the weight of the finding is the refutation, which
    concerns eliminative connectionism, not any network that implements variables.
    [Marr:A] [Evidence:computational] [Evidence:formal]
    [@marcus1998rethinking; @marcus2001algebraic]
26. Seven-month-olds familiarised with ABA or ABB syllable strings looked
    longer at test strings made of new syllables that followed the other pattern. Marcus et
    al. argued that the novel test syllables exclude counting, transitional-probability and
    simple-network accounts and that infants extract algebraic rules (cross-ref 05).
    [corrected by verifier] [Marr:A] [Evidence:developmental]
    [@marcus1999rule]
27. *Replication record (honesty clause).* A meta-analysis of 20 reports (1,318 infants,
    63 experiments) found a small-to-medium overall effect (g = 0.25) that a p-curve
    analysis did not attribute to publication bias; learning was most likely from
    meaningful stimuli such as speech, and the authors describe the literature as "messy,
    and occasionally contradictory". Geambașu et al. read the meta-analysis as showing that
    the effect depends on stimulus type and is less robust than often assumed. Their close,
    four-lab replication with the original stimuli (N = 96) found no difference in looking
    time between consistent and inconsistent test patterns. [corrected by verifier]
    [Evidence:developmental]
    [@rabagliati2019profile; @geambasu2023robustness]
28. Lake and Baroni's SCAN benchmark showed that sequence-to-sequence networks generalise
    when test commands resemble training commands, but fail when a primitive must be used
    in new compositional contexts (e.g. "jump" seen only in isolation). This modern
    confirmation of Marcus's training-space argument is treated in depth in 09.
    [Marr:A] [Evidence:computational] [@lake2018generalization]

**Inferences.** Marcus's case is two-layered. The in-principle argument about training
independence and variables (findings 24–25, 28) does not depend on the infant result
(finding 26), so the failed replication weakens a developmental claim, not the
architectural one.

**Gaps.** I found no published response by Marcus to Geambașu et al. (2023).

### D. Pinker's computational theory of mind and the Fodor–Pinker exchange

**Takeaway.** Pinker joins the computational theory of mind to evolutionary design: the
mind is a naturally selected system of computational organs. His most testable
contribution is the words-and-rules theory, in which regular inflection applies a rule
over a variable and irregular inflection is lexical memory. Fodor (2000) argued that
classical computation cannot handle global, abductive belief fixation. Pinker (2005)
answered that this conflates his CTM with Turing-machine architecture. Later work
(Ludwig & Schneider; Samuels) judged Fodor's in-principle argument unsound.

29. Pinker summarises his own thesis as "the human mind is a naturally selected system of
    organs of computation" (2005 abstract, describing *How the Mind Works*). *The Language
    Instinct* presents language as a species-specific, evolved computational faculty
    (cross-ref 02). [Marr:C/A] [Evidence:theoretical]
    [@pinker1997mind; @pinker1994language; @pinker2005mind]
30. Pinker and Prince's critique took as its target Rumelhart and McClelland's
    past-tense network, a single pattern associator over Wickelfeature-encoded stems with
    no rules. They argued that the input representation cannot distinguish some words,
    that the model has no variable for "stem" and so cannot apply the regular suffix to
    arbitrary stems, that it cannot give homophonous verbs different past forms, and that
    its U-shaped learning curve was an artefact of changes in the training input. They
    also introduced the distinction between *implementational*, *eliminative* and
    *revisionist-symbol-processing* connectionism, which this review uses to classify
    hybrid models. [Marr:A] [Evidence:theoretical] [Evidence:computational]
    [@pinker1988language; @rumelhart1986learning]
31. *Words and Rules.* Regular inflection is a rule that concatenates -ed to the
    variable "verb stem". Irregular forms are memorised pairs in an associative lexicon,
    and a retrieved irregular blocks the rule. The rule applies by default whenever memory
    fails: novel or unusual-sounding verbs, verbs derived from nouns ("flied out"), and
    names. [Marr:A] [Evidence:theoretical] [@pinker1999words]
32. When people judged past tenses of novel verbs, acceptability of irregular forms
    depended on similarity to existing irregular families. Acceptability of regular forms
    did not, so unusual-sounding novel verbs still took -ed. This is the dissociation the
    dual-route model predicts. [Marr:A] [Evidence:behavioural] [@prasada1993generalisation]
33. The German -s plural behaves as the default even though it is a minority pattern,
    showing that default status is not driven by type frequency. [Marr:A]
    [Evidence:behavioural] [@marcus1995german]
34. Patients with posterior or temporal damage (Alzheimer's disease, posterior aphasia)
    were worse at irregular forms. Patients with frontal or basal-ganglia damage
    (Parkinson's disease, anterior aphasia) were worse at regular forms. The linking
    hypothesis maps the lexicon to declarative memory and the rule to procedural memory.
    [Marr:A/I; link: declarative vs procedural memory systems] [Evidence:lesion]
    [@ullman1997neural]
35. The 2002 *TICS* exchange states the positions. Pinker and Ullman defend the
    dual-route theory; McClelland and Patterson argue that the dissociations reflect
    phonological and semantic factors within a single mechanism. Albright and Hayes (2003)
    found that regular verbs also show phonological "islands of reliability", and that a
    model of multiple stochastic *rules* outperformed an analogical model. This challenges
    the claim that the regular route is blind to similarity, but it comes from within the
    rule-based camp (cross-ref 13). [Marr:A] [Evidence:review] [Evidence:computational]
    [@pinker2002past; @mcclelland2002rules; @albright2003rules]
36. In *The Modularity of Mind*, input systems are modular (domain-specific, fast,
    mandatory, informationally encapsulated), whereas central belief fixation is
    "isotropic" and "Quinean". *The Mind Doesn't Work That Way* builds on this. Abductive
    belief fixation depends on global properties of a whole belief system, such as
    simplicity and conservatism, but classical computation is defined over local
    syntactic properties. CTM therefore covers only the modular part of the mind, and
    massive modularity cannot escape the problem because something must route inputs to
    modules. [Marr:C/A] [Evidence:theoretical] [@fodor1983modularity; @fodor2000mind]
37. Pinker (2005) made four replies. His CTM is not the claim that the mind has
    Turing-machine architecture, so the practical limits of Turing machines are
    irrelevant. Fodor equates abduction with the cumulative achievements of science, not
    common sense. Pinker's biological specialisation (organ systems) differs from Fodor's
    encapsulated modules, so the limits of the latter are irrelevant. And Fodor's arguments
    dismissing the relevance of evolution to psychology are unsound. [corrected by verifier]
    Fodor's (2005) reply held that the issue was untouched. Ludwig and Schneider (2008) argue that Fodor's official
    "Globality Argument" is self-defeating and a reconstructed version unsound: whether
    context-sensitive properties matter is empirical, and that they do is implausible.
    Samuels (2010) argues that the "problems of relevance" are several distinct problems,
    none refuting classical computationalism. Carruthers (2006) develops a
    massive-modularity architecture designed to recover flexibility (cross-ref 13).
    [Marr:C/A] [Evidence:theoretical]
    [@pinker2005mind; @fodor2005reply; @ludwig2008fodor; @samuels2010classical; @carruthers2006architecture]

**Inferences.** The exchange shows that the founder of the LoT was himself the most
prominent sceptic about the reach of classical computation into central cognition. The
review should record Fodor's globality worry as an open problem internal to the symbolic
camp, not as an external refutation.

**Gaps.** I did not obtain the full text of Fodor (2005). Its content is summarised only
at the level of its stance.

### E. Gallistel and King: from the nature of computation to constraints on the brain

**Takeaway.** Gallistel and King argue top-down from computation theory. Symbols are
physical carriers of Shannon information, and computing over an open-ended space of
inputs requires compact procedures plus an addressable read/write memory. Hence the
brain must contain a mechanism that writes numbers into memory and reads them back,
which synaptic weights do not obviously provide. This is the most explicit
computational-to-implementational inference in the symbolic tradition, and it is
contested at the implementational level.

38. *The Organization of Learning* had already recast animal learning as the computation
    and storage of quantitative representations: positions by dead reckoning, durations
    and numbers, in specialised modules (cross-ref 03). [Marr:C/A] [Evidence:review]
    [@gallistel1990organization]
39. Gallistel and King (2009) argue in five steps. (a) A representation is a functioning
    homomorphism, and symbols are physical carriers of information in Shannon's sense.
    (b) Because the space of possible inputs is open-ended ("the infinitude of the
    possible"), computation needs compact procedures operating on symbols, not look-up
    tables, which face combinatorial explosion. (c) Carrying information forward in time
    for later computation that cannot be anticipated requires an addressable read/write
    memory, as in the tape of a Turing machine. (d) Architectures that store information
    only in connection weights or reverberating activity lack such memory and so
    function as finite-state machines. (e) Neuroscience must therefore look for a
    read/write mechanism, plausibly molecular. Worked examples include dead reckoning and
    scrub-jay caching. [Marr:C→I; link: the architectural requirement is derived from the
    computation, then imposed on the hardware] [Evidence:theoretical]
    [@gallistel2009memory]
40. Scrub jays recover caches according to what was cached, where and when, for example
    avoiding perishable food after long delays. Gallistel and King use this as a case of
    bound, retrievable records that must be written and later read (cross-ref 03, 08).
    [Marr:A] [Evidence:comparative] [@clayton1998episodic; @gallistel2009memory]
41. Gallistel and Matzel compare the properties of associative learning with those of
    long-term potentiation and conclude that the latter do not explain the fundamental
    properties of the former. On an information-processing view, in which learning is
    mediated by computations, the synaptic-plasticity hypothesis is less plausible, and
    they call for a new conceptual framework for studying learning mechanisms in the
    brain. [corrected by verifier] Gallistel's "coding question" asks how
    quantities (durations, distances, rates, numbers) are transmitted by spikes and written
    into engrams. He argues that rate codes are energetically inefficient, that a
    combinatorial code is more plausible, and that a coding hypothesis is far easier to
    state if the engram is cell-intrinsic. [Marr:I] [Evidence:review]
    [@gallistel2013neuroscience; @gallistel2017coding]
42. The empirical anchor Gallistel cites is the finding that, in eyeblink conditioning, the
    learned interval between conditioned and unconditioned stimulus is encoded by a
    mechanism intrinsic to cerebellar Purkinje cells, not by the timing of synaptic input
    (cross-ref 08). [Marr:I] [Evidence:neurophysiological]
    [@johansson2014memory; @gallistel2017coding]
43. *Challenges.* Dayan's review in *Nature Neuroscience* ("A neurocomputational
    jeremiad") argued that the thesis partly unravels once the authors accept a
    functionalist point. He also argued that cortical uniformity suggests storage and
    computation are co-located and distributed, so there is no reason to expect
    information to be shipped to a central processor [unchecked] (the review's full text
    could not be obtained and only its opening paragraph is verified; a doubt about a
    clean processor-memory separation is reported at second hand in
    [@rescorla2015computational]; see note 08 Addendum, R09). Piccinini and Bahar argue
    that neural computation is neither digital nor analog but *sui generis*: spike trains
    are graded yet built of discrete spikes. This blocks direct inferences from digital
    Turing architecture to neural mechanism. Piccinini (2025,
    preprint) goes further: the classical LoT is "ruled out" at the hardware level, and
    what is supported is a nonclassical LoT encoded nondigitally. [Marr:I]
    [Evidence:theoretical] [Evidence:review]
    [@dayan2009neurocomputational; @piccinini2013neural; @piccinini2025neural]
44. *Counter-evidence for implementability.* Kazanina and Poeppel argue that the
    computational ingredients for a neural LoT already exist in the rodent hippocampal
    navigation system. Cell types such as border, object and head-direction cells supply
    the needed types of representation and computation. Frankland and Greene's review of
    combinatorial coding in the brain points the same way (cross-ref 08). [Marr:A/I; link:
    cell types as candidate primitives and binding operations] [Evidence:review]
    [@kazanina2023neural; @frankland2020concepts]

**Inferences.** Gallistel and King's argument is valid only if its premise holds: that
cognition requires unbounded, unanticipated read/write access to stored quantities.
Their critics mostly contest the inference to *digital, addressable, molecular* storage,
not the computational premise. The review should separate the two.

**Gaps.** I found no full-length peer-reviewed critique of the book beyond Dayan's
review and Piccinini's papers. The detail of Dayan's argument rests on a search summary
of the review and a check of its metadata.

### F. Dehaene et al. (2022): symbols and mental programs

**Takeaway.** Dehaene and colleagues propose that humans have *many* recursive languages
of thought, akin to programming languages, in domains such as number, geometry and
music. Each discretises its domain with a few primitives and composes them recursively
into programs. Minimum description length (MDL) in the proposed language predicts human
behaviour and brain activity, while non-human primates are fitted by non-symbolic
models. Training studies in monkeys and the level-crossing critique qualify the claim of
human singularity.

45. The hypothesis: humans possess multiple internal LoTs, akin to computer languages,
    that encode and compress structures in mathematics, music and shape. These languages
    rely on cortical circuits distinct from classical language areas. Each is
    characterised by (i) discretisation of a domain with a small set of symbols and
    (ii) recursive composition into mental programs that encode nested repetitions with
    variations. In elementary shape and sequence tasks, MDL in the proposed language
    captures human behaviour and brain activity, whereas data from non-human primates are
    captured by simpler non-symbolic models. The authors present this as a hypothesis
    about human singularity, as an alternative to the view that natural language alone
    explains it (cross-ref 06). [Marr:C/A] [Evidence:review] [@dehaene2022symbols]
46. *Language of geometry.* Adults, preschoolers and Munduruku adults predicting the next
    location in sequences on an octagon spontaneously used primitives of symmetry and
    rotation and combined them hierarchically. Error patterns tracked the complexity of
    the shortest expression in the proposed language. The Munduruku have a restricted
    numerical and geometric lexicon and limited schooling. [Marr:A]
    [Evidence:behavioural] [@amalric2017language]
47. *Binary sequences.* In five experiments, subjective complexity and detection of
    violations in auditory and visual binary sequences were predicted by description
    length in a language of nested repetitions and alternations. [Marr:A]
    [Evidence:behavioural] [@planton2021theory]
48. *MEG.* While spatial sequences were held in working memory, successive locations could
    be decoded and upcoming ones were anticipated. Lower-MDL sequences produced fewer
    errors and more anticipation. Neural codes specific to the language's numerical and
    geometric primitives were detectable. [Marr:A/I; link: decodable primitive codes]
    [Evidence:neuroimaging] [@alroumi2021mental]
49. *Humans vs baboons.* In an intruder task among six quadrilaterals, a geometric
    regularity effect appeared in every human group regardless of age, education and
    culture, but not in baboons. Models of the ventral visual pathway predicted baboon
    performance, but a symbolic model was needed for humans. [Marr:A]
    [Evidence:comparative] [@sablemeyer2021sensitivity]
50. *Shape LoT.* A Logo-like language combines discrete numbers with continuous
    integration through repetition, concatenation and embedding. Its simplest programs
    generate the fundamental geometric shapes observed in human cultures
    [corrected by verifier], and shape perception is
    modelled as finding the shortest program. [Marr:A] [Evidence:computational]
    [Evidence:behavioural] [@sablemeyer2022language]
51. *Neural signature (eLife version of record, 2026).* Functional MRI in adults and
    6-year-olds and MEG in adults showed that geometric shapes, relative to other visual
    categories, under-activate ventral visual areas and over-activate intraparietal and
    inferior temporal regions also involved in mathematics. That activation is modulated
    by geometric regularity. Convolutional networks captured early visual activity but not
    the later dorsal parietal and prefrontal signals. Those were captured by discrete
    geometric features *or by bigger deep-learning models of vision*, a qualification
    relevant to the human-singularity claim. [Marr:A/I] [Evidence:neuroimaging]
    [@sablemeyer2026geometric]
52. Advanced mathematical reflection in professional mathematicians recruited bilateral
    intraparietal, inferior temporal and prefrontal regions separate from the language
    network. This supports the claim that domain LoTs rely on circuits distinct from
    natural-language areas (cross-ref 06). [Marr:I] [Evidence:neuroimaging]
    [@amalric2016origins]
53. *Qualifications.* Macaques can be trained to produce mirror-symmetric embedded spatial
    sequences, which require supra-regular grammars. They generalised to novel and longer
    sequences, but preschool children learned much faster by chunking, so "human
    uniqueness may lie in the speed and learning strategy" (Jiang et al. 2018). Recursive
    sequence generation is "early developing and found across cultures, but is not unique
    to human thought" (Ferrigno et al. 2020) (cross-ref 07). [Marr:A]
    [Evidence:comparative] [@jiang2018production; @ferrigno2020recursive]

**Inferences.** The program's strongest evidence is algorithmic: MDL in a specific
language predicts error, reaction-time and MEG decoding profiles better than rival
codes. The human-singularity claim is weaker. It is graded ("speed and strategy"), it
depends on which non-human species and how much training, and the 2026 eLife result
leaves room for large vision networks to capture the late signals.

**Gaps.** I found no formal published critique of Dehaene et al. (2022) as such. The
doubt that the shape findings warrant the label "language of thought" is in Reviewer
#3's public review of the eLife paper, not in the eLife assessment, which instead finds
the evidence for overlap with mathematical reasoning indirect; the reviews and the
authors' response are now recorded in the addendum below. [corrected by verifier]

### G. Levels of analysis: Marr, Pylyshyn, Newell, and the pitfalls

**Takeaway.** Use Marr's three levels as the tagging scheme. Read Pylyshyn's "functional
architecture" and strong equivalence as the criteria for algorithmic-level claims. Treat
Newell's knowledge level as a distinct, rationality-based level above the symbol level.
Name the linking hypothesis whenever a claim crosses levels. Three documented pitfalls
are: computational-to-algorithmic inference from model fit; implementational-to-algorithmic
inference from neural data alone; and "implementational connectionism", that is, treating
a network that implements symbols as evidence against symbols.

54. Marr and Poggio (1976) proposed *four* largely independent levels for studying the
    nervous system: the computation, the algorithms that carry it out, how an algorithm
    is committed to particular mechanisms, and the hardware. The problem determines the
    computation; the hardware determines which mechanisms are available. [Marr:C/A/I]
    [Evidence:theoretical] [@marr1976understanding]
55. Marr (1982) gives the canonical three. The *computational theory* says what is
    computed, why it is appropriate, and the logic of the strategy. *Representation and
    algorithm* says how. *Hardware implementation* says how it is physically realised.
    Shagrir argues that the computational level includes the "why", the environmental
    constraints that make a function appropriate, not just an input–output
    specification. Poggio (2012) proposes an updated version that adds learning as a level
    of understanding. [Marr:C/A/I] [Evidence:theoretical]
    [@marr1982vision; @shagrir2010marr; @poggio2012levels]
56. Pylyshyn distinguishes the semantic (knowledge) level, the symbol level and the
    physical or biological level. The *functional architecture* (primitive operations
    and resources) fixes the symbol level. Two algorithms are *strongly equivalent* only if
    they run on the same functional architecture, which is assessed by complexity
    equivalence (for example reaction-time profiles). Cognitive impenetrability, meaning
    immunity to the subject's beliefs and goals, diagnoses what belongs to the functional
    architecture. [Marr:A] [Evidence:theoretical]
    [@pylyshyn1980computation; @pylyshyn1984computation]
57. Newell's *knowledge level* sits above the symbol level. Its medium is knowledge and its
    law of behaviour is the principle of rationality: an agent acts to attain its goals
    given its knowledge. The knowledge level permits predicting and understanding behaviour
    without an operational model of the agent's processing, but Newell calls it "radically
    incomplete": it does not determine behaviour uniquely, and entire ranges of behaviour may
    be describable only at the symbol level. [corrected by verifier]
    [Marr:C] [Evidence:theoretical] [@newell1982knowledge]
58. *Pitfall 1: "implementational connectionism".* Fodor and Pylyshyn argue that arguments
    from neural plausibility, parallelism or graceful degradation concern the
    implementation and do not bear on the cognitive architecture. A network that
    implements a classical architecture supports classicism at the algorithmic level. The
    same dispute appeared earlier in Broadbent's claim that distributed models address
    only the implementational level and in Rumelhart and McClelland's reply that they
    address the algorithmic level. [Marr:A vs I] [Evidence:theoretical]
    [@fodor1988connectionism; @broadbent1985question; @rumelhart1985levels; @pinker1988language]
59. *Pitfall 2: computational-to-algorithmic inference.* A model's success with
    LoT-structured inductive biases does not show that people's algorithmic
    representations are LoT-structured (Griffiths, Kumar & McCoy 2023). QDPM concede that
    such models need independent behavioural evidence of algorithmic reality. Love argues
    that the algorithmic level should be the bridge through which behaviour and brain
    data constrain each other. [Marr:C→A] [Evidence:theoretical]
    [@griffiths2023hazards; @quiltydunn2023best; @love2015algorithmic]
60. *Pitfall 3: implementational-to-algorithmic inference.* Standard neuroscience methods
    (lesions, tuning curves, correlations, dimensionality reduction) applied to a simulated
    microprocessor running games failed to recover its known information-processing
    architecture (Jonas & Kording 2017). Krakauer et al. (2017) argue that careful
    decomposition of behaviour is best suited to discovering component processes and their
    algorithms, and that in most cases neural implementation is best investigated after
    such behavioural work [corrected by verifier]. Poeppel and Embick (2005) name the *granularity mismatch* and *ontological
    incommensurability* between linguistic primitives (such as Merge) and neural
    primitives, which blocks naive linking (cross-ref 02). [Marr:I→A]
    [Evidence:computational] [Evidence:theoretical]
    [@jonas2017could; @krakauer2017neuroscience; @poeppel2005defining]
61. *Challenge to level autonomy.* Churchland and Sejnowski keep Marr's three levels of
    analysis but argue that the nervous system has many levels of organisation (molecules
    to systems), hence many levels of implementation, each with its own task description,
    so that a single algorithmic level is "as oversimplified" as a single implementation
    level. They grant that an algorithm is formally independent of its implementation
    "in that sense, and that sense alone", but deny that this independence guides
    discovery: neurobiological data constrain computational theories by narrowing the
    search space, and research should proceed by a "coevolutionary" strategy in which
    work at each level constrains and corrects the others. [corrected by verifier]
    Piccinini and Bahar's *sui generis* neural computation (finding 43) presses on level
    autonomy more strongly. [Marr:A/I] [Evidence:theoretical]
    [@churchland1988perspectives; @piccinini2013neural]

**Inferences (operating rules for this review).**
(1) Tag `[Marr:C]` only for claims about what function is computed and why. QDPM's six
properties, Marcus's variables and Pinker's rules are `[Marr:A]` claims, because they
concern the format and procedures of representations.
(2) Treat Newell's knowledge level and Pylyshyn's semantic level as roughly the
computational level, and the symbol level as the algorithmic level. The correspondence is
inexact: Marr's computational level specifies a task-specific function, not an agent's
overall rationality.
(3) Behavioural signatures count as algorithmic evidence: generalisation outside the
training space, role-switch costs, feature-swap errors, MDL-scaled complexity, and
strong-equivalence (reaction-time) profiles.
(4) Neural findings count against the LoT only if they bear on the algorithm. A neural
implementation of variable binding (cross-ref 08) supports the LoT.
(5) Every cross-level claim states its linking hypothesis, as in findings 2, 34, 39, 44
and 48.

### H. Fodor and Pylyshyn's implementation argument and the systematicity debate

**Takeaway.** Fodor and Pylyshyn set a dilemma: connectionist models either lack
constituent structure, and then cannot explain systematicity, or they explain it by
implementing a classical architecture, and then they are implementation theories.
Fodor and McLaughlin argued that Smolensky's tensor products fall on the first horn,
because the constituents are not causally efficacious tokens. The challenge has been
reformulated as strong, out-of-distribution systematicity. A 2023 meta-learning network
claimed to meet it, and a peer-reviewed re-test in 2026 reported that the challenge still
stands. [corrected by verifier]

62. Fodor and Pylyshyn define a classical architecture by (1) combinatorial syntax and
    semantics for mental representations and (2) processes sensitive to that structure.
    They argue that representations as nodes or activity patterns lack constituents, so
    either systematicity is unexplained or the network implements a classical
    architecture, in which case connectionism is "at best" an implementation theory.
    [Marr:A vs I] [Evidence:theoretical] [@fodor1988connectionism]
63. *Target response.* Smolensky's "proper treatment of connectionism" proposed a
    subsymbolic level that is neither implementation nor elimination. His tensor-product
    representations bind fillers to roles by the tensor product and superpose the
    bindings, giving fully distributed representations of symbolic structures that contain
    no explicit token of their parts. The claim that this delivers systematicity without
    classical constituents belongs to Smolensky's wider position as Fodor and McLaughlin
    reconstruct it (finding 64); the 1990 paper itself presents the binding formalism
    [corrected by verifier]. As neural implementations of binding,
    tensor products are in scope (charter §4.1); as an alternative to classicism they
    are the target. [Marr:A] [Evidence:theoretical]
    [@smolensky1988proper; @smolensky1990tensor]
64. Fodor and McLaughlin replied that when a tensor-product representation of *John loves
    Mary* is tokened, the vectors for its constituents are not tokened and play no causal
    role. So either systematicity is not explained by constituents, or, if they are made
    causally efficacious, the network implements a classical architecture. Moreover,
    nothing in the architecture makes systematicity nomologically necessary: a network
    could be built to represent *aRb* but not *bRa*. [Marr:A] [Evidence:theoretical]
    [@fodor1990connectionism]
65. Van Gelder's "functional compositionality", in which constituents are recoverable by
    decoding rather than literally present, was offered as a non-classical alternative
    (target). McLaughlin (2009) defended the challenge: he explicated systematicity so
    as to show that thought is indeed systematic, and hence that any non-classical
    alternative to the LoT must meet the challenge [corrected by verifier]. [Marr:A]
    [Evidence:theoretical]
    [@vangelder1990compositionality; @mclaughlin2009systematicity]
66. Hadley distinguished *weak* systematicity (generalisation to novel combinations whose
    parts appeared in the same syntactic positions in training) from *strong*
    systematicity (generalisation to parts in novel positions). He argued that existing
    connectionist models showed only weak systematicity, which turned the philosophical
    challenge into an empirical out-of-distribution test (cross-ref 09). [Marr:A]
    [Evidence:theoretical] [@hadley1994systematicity]
67. *Challenges to the argument itself (honesty clause).* Cummins argues that
    systematicity is not peculiar to language-like schemes, so it does not uniquely
    favour a LoT. Aizawa's book-length treatment holds each systematicity and
    productivity argument to an explicit explanatory standard and assesses how far
    classical, connectionist and tensor-product architectures meet it. The objection that
    classical architectures do no better than connectionist ones was made in Aizawa's
    1997 article: judged by explanatory arguments from the history of science,
    connectionism "qua Connectionism" has no explanation of systematicity, and the
    argument sets "such a high explanatory standard that not even Classicism can explain
    the systematicity of thought" [@aizawa1997explaining]. Hadley replied that Aizawa
    adopts a standard of explanation that many accepted scientific explanations could not
    meet [@hadley1997explaining]. [corrected by verifier] Johnson
    argues that the systematicity of language, on which the argument for thought leans,
    is unclear or false on any non-trivial reading. QDPM themselves no longer rest the
    case on systematicity (finding 15). [Marr:A] [Evidence:theoretical]
    [@cummins1996systematicity; @aizawa2003systematicity; @johnson2004systematicity]
68. *2023 claim and 2025–2026 responses.* Lake and Baroni reported that a
    standard transformer trained by "meta-learning for compositionality" on a stream of
    compositional tasks matched human systematicity and error patterns in an
    instruction-learning task, and claimed to "successfully address" Fodor and Pylyshyn's
    challenge. Goodale and Mascarenhas (TACL 2026) found that the model "struggles to
    learn rules that are even slightly out of distribution" and behaves unsystematically
    on many within-distribution problems, and concluded that the challenge "remains unmet".
    A position paper (Woydt et al. 2025, preprint) reaches the same conclusion. Griffiths
    et al. (2026) argue more broadly that modern networks now combine ideas, produce
    novelty and learn quickly, which potentially undermines the symbolic argument. They
    pose the question whether such networks *implement* symbolic systems or *approximate*
    them subsymbolically (cross-ref 09, 12). [Marr:A] [Evidence:computational]
    [Evidence:review]
    [@lake2023human; @goodale2026fodor; @woydt2025fodor; @griffiths2026whither]
69. *Which hybrids implement classical structure?* Hummel argues that symbolic processing
    needs explicit, dynamic role–filler binding, and that conjunctive codes such as
    tensor products violate role–filler independence. Martin and Doumas argue that tensor
    products are not compositional in the required sense and favour binding in time, as
    in DORA. This sharpens Fodor and McLaughlin's point at the implementational level
    (cross-ref 08). [Marr:A/I] [Evidence:theoretical]
    [@hummel2011getting; @martin2020tensors]
70. *Neural role–filler evidence.* In functional MRI, two subregions of left
    mid-superior temporal cortex carried information about the agent and the patient of
    described events respectively, with codes that generalised across sentences. Frankland
    and Greene read this as a neural instance of role–filler variables (cross-ref 08).
    [Marr:A/I; link: role-specific spatial codes] [Evidence:neuroimaging]
    [@frankland2015architecture; @frankland2020concepts]

**Inferences.** The live form of the debate is no longer "can networks represent
structure?" but "does a given system generalise *strongly*, by architectural necessity
rather than by training regime?" The second clause is the force of Fodor and McLaughlin's
"nomological necessity" point. It is the criterion against which subtopics 09 and 12
should measure claimed counterexamples.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------|------|--------|
| marcus1999rule | Familiarisation / head-turn preference, artificial grammar [corrected by verifier] | 7-month-old infants | ABA vs ABB familiarisation; test with novel syllables | Longer looking to inconsistent pattern | Rule over variables extended to novel items | A | failed close replication (Geambașu et al. 2023); meta-analysis: small-to-medium overall effect, strongest for meaningful stimuli [corrected by verifier] |
| marcus1998rethinking | Network simulations, identity and sentence frames | Multilayer and simple recurrent networks (target) | Test items with features outside the training space | Failure to generalise identity | Universally quantified mappings need operations over variables | A | replicated (extended by lake2018generalization) |
| lake2018generalization | SCAN command-to-action | Sequence-to-sequence networks (target) | Novel primitive–context combinations, longer commands | Systematic-generalisation failures | Strong systematicity is not obtained from training data alone | A | replicated |
| lake2023human | Instruction learning, meta-learning | Human adults; transformer | Meta-training on compositional task stream | Human-like systematicity and errors claimed | Challenge: systematicity from training regime | A | contested (goodale2026fodor; woydt2025fodor) |
| pinker1988language | Analysis of past-tense pattern associator | Model (target) | Novel, homophonous and denominal verbs; U-shaped curve | Model's failures traced to lack of a stem variable | Regular inflection needs a rule over a variable | A | contested (mcclelland2002rules) |
| prasada1993generalisation | Acceptability ratings of novel past tenses | Adults | Similarity of novel stems to existing verbs | Irregulars graded by similarity; regulars not | Default rule is insensitive to similarity | A | contested (albright2003rules: islands of reliability for regulars) |
| marcus1995german | Elicitation and ratings of German plurals | Adults, children | Default contexts (names, borrowings) | Minority -s acts as default | Default status is not type frequency | A | replicated |
| ullman1997neural | Past-tense production | Alzheimer's, Parkinson's, aphasic patients | Regular vs irregular verbs | Double dissociation | Rule and lexicon in separable systems | A/I | contested (mcclelland2002rules) |
| kahneman1992reviewing | Object-specific preview benefit | Adults | Feature previewed in moving objects | Benefit when feature reappears in same object | Individuals bound to separable features (object files) | A | replicated |
| hafri2018encoding | Event-role switch cost | Adults | Target actor's role switches across trials (task-irrelevant) | Slower responses on role switches | Spontaneous agent/patient role encoding in vision | A | single study (with related work) |
| cesanaarlotti2018precursors | Looking time and oculomotor measures, disjunctive syllogism | 12- and 19-month-olds; adults | Outcome consistent or inconsistent with exclusion | Longer looks; adult-like oculomotor signatures | Possible nonverbal logical operator (OR, NOT) | A | contested (carey2023nonlinguistic; leahy2020acquisition) |
| mody2016emergence | Two-cup vs four-cup search | 23-month-olds (two cups); 2.5- to 5-year-olds (four cups) [corrected by verifier] | Four cups remove "maybe" strategy | 2.5-year-olds fail; 3-year-olds succeed | Explicit DS emerges late | A | single study (influential) |
| ferrigno2021reasoning | Cup task, disjunctive syllogism | Monkeys (baboons) | Exclusion with control conditions | Above-chance exclusion | Possible nonlinguistic DS | A | contested (carey2023nonlinguistic) |
| mandelbaum2016attitude | Logical interventions on implicit attitudes (review of studies) | Adults | Argument and logical form vs counterconditioning | Logical interventions shift implicit measures | Propositional, not associative, structure | A | contested |
| piantadosi2016logical | Large-scale concept learning | Adults | Boolean and quantificational concepts | Best fit with full Boolean set plus first-order quantifiers | Candidate LoT primitives distinguishable empirically (inference framing out of scope) | A | single study |
| amalric2017language | Sequence prediction on octagon | French adults, preschoolers, Munduruku adults | Sequence complexity in geometric language | Errors track minimal description | Recursive geometric primitives | A | replicated (conceptually: alroumi2021mental) |
| planton2021theory | Violation detection, complexity ratings | Adults | Binary auditory and visual sequences | MDL predicts memory | Compression by a recursive language | A | replicated (five experiments) |
| alroumi2021mental | MEG decoding during sequence memory | Adults | Spatial sequences of varying MDL | Primitive-specific codes; MDL predicts anticipation | Neural codes for symbolic primitives | A/I | single study |
| sablemeyer2021sensitivity | Intruder detection among quadrilaterals | Adults and children (several cultures); baboons | Geometric regularity of shapes | Regularity effect in humans only | Symbolic shape code possibly human-specific | A | single study (human effect extended; baboon contrast unreplicated) |
| sablemeyer2026geometric | fMRI and MEG during shape viewing | Adults, 6-year-olds | Geometric shapes vs other categories; regularity | Dorsal and mathematical regions modulated by regularity | Additional symbolic mode of shape perception | A/I | single study (large vision networks also fit late signals) |
| jiang2018production | Sequence production training | Macaques; preschool children | Mirror and embedded spatial sequences | Monkeys learn with extensive training; children faster | Supra-regular sequences not human-exclusive | A | single study |
| ferrigno2020recursive | Recursive sequence generation | Monkeys, children, US adults, native Amazonians | Centre-embedded bracket sequences | Recursive generalisation in all groups to varying degrees | Recursion not unique to humans | A | single study |
| frankland2015architecture | fMRI multivoxel decoding of sentence meaning | Adults | Agent and patient of described events | Separate subregions encode each role | Neural role–filler variables | A/I | single study |
| clayton1998episodic | Cache recovery | Western scrub jays | Food type and delay before recovery | What-where-when-sensitive recovery | Bound records in read/write memory | A | replicated |
| johansson2014memory | Purkinje-cell recordings, eyeblink conditioning | Ferrets | Conditioned-stimulus–unconditioned-stimulus interval; direct stimulation | Timed response intrinsic to the cell | Cell-intrinsic storage of a learned quantity | I | single study |

Note for the verifier: confirm the species for johansson2014memory (ferrets) and the
species for ferrigno2021reasoning (baboons) against the full texts.

## Challenges and responses

- **Failed replication of infant algebraic rule learning.** Challenge: a meta-analysis
  finding a small-to-medium, stimulus-dependent effect and a failed close four-lab
  replication [@rabagliati2019profile; @geambasu2023robustness]. [corrected by verifier]
  Response: none located from Marcus. The architectural argument rests independently on
  the training-space analysis and modern compositional-generalisation failures
  [@marcus1998rethinking; @lake2018generalization].
- **Past tense.** Challenge: a single mechanism sensitive to phonology and semantics
  explains the dissociations [@mcclelland2002rules]. The target model is described in one
  sentence in finding 30. Response: default generalisation is insensitive to similarity,
  and neuropsychological double dissociations [@pinker2002past; @prasada1993generalisation; @ullman1997neural].
  An intra-symbolic complication: regulars show similarity effects best modelled by many
  stochastic rules [@albright2003rules].
- **Systematicity can be learned (meta-learning).** Challenge [@lake2023human]. Responses:
  failure on slightly out-of-distribution rules and inconsistency within distribution
  [@goodale2026fodor]; the result holds only under a narrow meta-learning setup
  [@woydt2025fodor] (preprint). Broader challenge: modern networks may implement or
  approximate symbols [@griffiths2026whither]. The symbolic reply rests on nomological
  necessity [@fodor1990connectionism].
- **The systematicity argument is itself weak.** [@cummins1996systematicity; @aizawa2003systematicity; @johnson2004systematicity].
  Responses: once systematicity is properly explicated, thought is systematic and the
  challenge stands [@mclaughlin2009systematicity] [corrected by verifier]; and QDPM shift
  the evidential weight to six clustered properties [@quiltydunn2023best].
- **LoT evidence is non-discriminating or unfalsifiable.**
  [@attah2023evidence; @pereplyotchik2023evidence; @roskies2023language; @madva2023stop].
  Response: LoT as a working hypothesis with specified empirical questions
  [@quiltydunn2023language]; a typology research program [@mandelbaum2022problems].
- **Perception is iconic.** [@block2023perception]. Response in the target article:
  object-file properties (independent feature loss, feature swaps, cross-format preview
  transfer) are hard for holistic icons to explain [@quiltydunn2023best; @green2021object];
  vision is compositional [@hafri2023compositionality].
- **Nonlinguistic logic.** [@carey2023nonlinguistic; @hochmann2023incomplete; @leahy2020acquisition; @mody2016emergence].
  Response: oculomotor evidence in 12-month-olds and chimpanzee hedging under
  uncertainty, with DS kept as a working hypothesis [@quiltydunn2023best; @cesanaarlotti2018precursors].
  Unresolved (cross-ref 04, 05).
- **Level-crossing from model fit.** [@griffiths2023hazards]. Response: concession that
  independent algorithmic evidence is required, and appeal to fine-grained behavioural and
  MEG measures [@quiltydunn2023best; @alroumi2021mental].
- **Neural implausibility of the classical LoT and of addressable memory.**
  [@dayan2009neurocomputational; @piccinini2013neural; @piccinini2025neural] (the last a
  preprint). Responses: neural ingredients exist [@kazanina2023neural]; role-specific
  neural codes [@frankland2015architecture]; cell-intrinsic storage of quantities
  [@johansson2014memory; @gallistel2017coding].
- **Human singularity of mental programs.** [@jiang2018production; @ferrigno2020recursive];
  large vision networks also fit late geometric-shape signals [@sablemeyer2026geometric].
  Response: the difference lies in the speed and strategy of acquisition and in
  spontaneity without training [@jiang2018production; @sablemeyer2021sensitivity].
- **Globality (from within).** [@fodor2000mind]. Responses: [@pinker2005mind; @ludwig2008fodor; @samuels2010classical].

## Internal debates

- **One LoT or many.** Fodor's single, central LoT [@fodor1975language; @fodor2008lot] vs
  many domain LoTs [@dehaene2022symbols] and a typology of LoTs differing by system and
  species [@mandelbaum2022problems; @quiltydunn2023best] (cross-ref 13).
- **Massive modularity vs a domain-general central system.** Modular computational organs
  [@pinker1997mind; @carruthers2006architecture] vs encapsulated input modules plus an
  isotropic central system that resists computational explanation
  [@fodor1983modularity; @fodor2000mind]. Schneider builds a central system on the global
  workspace and accepts a pragmatist theory of symbols, against Fodor
  [@schneider2011language].
- **Representational vs computational LoT.** [@chalmers2023computational] vs the
  classical package [@fodor1988connectionism; @fodor1980methodological].
- **Iconic, map-like and discursive formats.** Maps as systematic vehicles with
  geometric rather than logical structure [@camp2007thinking; @rescorla2009cognitive];
  Rescorla presents cognitive maps as a possible non-logical format for Mentalese, so
  whether maps tell against a LoT depends on whether a LoT must be logically structured
  [corrected by verifier]; iconic perception [@block2023perception];
  LoT-like object files [@green2021object; @quiltydunn2023best].
- **Language and thought.** Language is not required for complex thought, including
  symbolic thought: a double dissociation between language and reasoning networks
  [@fedorenko2024language]. This is consistent with a language-independent LoT
  [@fodor1975language] and with domain LoTs outside language areas
  [@dehaene2022symbols; @amalric2016origins]. Against it: nonlinguistic creatures may lack
  logical connectives, so language may be needed for them [@carey2023nonlinguistic];
  assuming, rather than arguing, that language structures thought, linguistic structure
  can generate hypotheses about distinctively human cognitive traits
  [@dupre2023linguistic] [corrected by verifier] (cross-ref 06).
- **Concept nativism.** Radical nativism follows from the learning-as-hypothesis-testing
  argument [@fodor1975language]; bootstrapping alternatives are covered in 05, 06 and 13.
- **Memory substrate.** Molecular, addressable read/write memory
  [@gallistel2009memory; @gallistel2017coding] vs implementation in neural-circuit codes
  [@kazanina2023neural; @frankland2020concepts] (cross-ref 08).
- **Rules within the symbolic camp.** One default rule plus a lexicon [@pinker1999words]
  vs many stochastic rules [@albright2003rules].

## Open questions

- Do the six QDPM properties co-occur more often than chance across independently
  defined systems? This could be tested by coding a fixed set of paradigms (object files,
  event roles, DS, implicit attitudes) on all six and testing for clustering against a
  null of independence.
- Is object-file structure discursive at the stage of perception or only in perceptual
  working memory? A test: probe independent feature loss and feature swaps at
  presentation durations and masks that exclude working-memory encoding (Block vs QDPM).
- Do prelinguistic infants and non-human animals compute disjunctive syllogism with a
  discrete OR and NOT? A test: a paradigm whose predictions differ between explicit DS
  and sequential simulation of possibilities, for example confidence signatures under
  four-cup structure in infants and monkeys.
- Is human advantage in recursive mental programs categorical or a matter of degree in
  acquisition rate? A test: matched training curves for humans and several primate species
  on MDL-graded geometric and sequence tasks, with spontaneous (untrained) transfer as the
  criterion.
- Can a network trained under any regime show *strong* systematicity as a nomological
  consequence of its architecture? A test: proofs or ablations showing that
  systematicity survives arbitrary changes to the training distribution (Fodor and
  McLaughlin's criterion) [@goodale2026fodor; @lake2023human].
- Does any neural code for role–filler binding preserve filler identity across roles, as
  role–filler independence requires? A test: cross-role decoding of the same filler
  identity in agent and patient positions (extending the Frankland and Greene paradigm)
  and comparison with tensor-product predictions [@hummel2011getting; @martin2020tensors].
- Is a learned quantity (an interval, a distance) stored cell-intrinsically in a readable
  code? A test: write–read experiments that alter the putative intracellular substrate
  and measure the quantity read back in behaviour [@gallistel2017coding; @johansson2014memory].
- Does the Marcus et al. (1999) rule-learning effect exist with meaningful stimuli under
  preregistered, multi-lab conditions? [@rabagliati2019profile; @geambasu2023robustness]
- Can strong-equivalence (reaction-time complexity) criteria distinguish a classical
  implementation from a non-classical approximation in the same network?
  [@pylyshyn1984computation; @griffiths2026whither] (cross-ref 12)

## Addendum: honesty and verification pass (2026-12-07)

Items R10, R11, R14, R26 and R28 of `workflows/residuals_triage_2026-12-07.json`. New
works are recorded in `bibliography/verification/01_lot_ctm_foundations_p90.json`;
changed fidelity for existing works is recorded in place in
`01_lot_ctm_foundations_p5.json`. Findings 61 and 67 and the section F gaps paragraph
were corrected in place.

- **R10a (check): Cummins (1996).** Outcome: the characterisation in finding 67 is
  confirmed, and a second argument is added. The full text is still paywalled; the check
  used Johnson's verbatim quotations of the 1996 text (pp. 594, 596, 604) and Cummins's
  own later précis of the collection that reprints it. Cummins argues, first, that the
  systematicity of thought cannot serve as a datum for the LoT: stated as "anyone who can
  think that John loves Mary can think that Mary loves John", it already assumes that
  thoughts have language-like propositional structure, so what is "patently systematic"
  is language understanding. Second, systematic capacities "abound in human psychology"
  outside language (whoever can see or imagine two objects can see or imagine them with
  their locations switched), and systematic domains are best explained by
  representations that share the domain's structure; arguments parallel to the
  systematicity argument would then require structure-sharing representations for music,
  space and colour, not a single LoT. [Marr:A] [Evidence:theoretical]
  [@cummins1996systematicity; @cummins2012precis; @johnson2004systematicity]
  Johnson, himself a critic of the argument, doubts Cummins's spatial example: one can
  imagine a small black box inside a large glass sphere but not the reverse
  [@johnson2004systematicity]. Symbolic camp's response: properly explicated, thought is
  systematic and any non-classical alternative must still meet the challenge
  [@mclaughlin2009systematicity]; Quilty-Dunn, Porot and Mandelbaum grant that maps can be
  systematic and rest the case on six clustered properties instead
  [@quiltydunn2023best; @camp2007thinking]. For Chapters 00 and 01: the hedge "rests on
  secondary report" can become "checked against Cummins's own later précis and verbatim
  quotations of the 1996 text; the full text was not accessible".
- **R10b (check): Churchland and Sejnowski (1988).** Outcome: characterisation
  corrected (fidelity partially); full text read in the Science reprint on the Sejnowski
  laboratory site. They distinguish levels of analysis, of organisation and of
  processing, and keep Marr's three levels of analysis. Because the nervous system is
  organised at many scales (molecules, synapses, neurons, networks, layers, maps,
  systems), there are many levels of implementation, each with its own task description,
  and "the notion of the algorithmic level is as oversimplified as the notion of the
  implementation level". They concede that an algorithm is formally independent of its
  implementation "in that sense, and that sense alone", but deny that this independence
  guides discovery: "Neurobiological data provide essential constraints on computational
  theories" by narrowing the search space. "Coevolution" names their research strategy
  (work at each level "provides constraints, corrections, and inspiration" for the
  others), not a property of the levels. They also judge symbol-processing models based on
  the digital computer "unpromising" as a bridge to neuroscience, because those models did
  not relate to signal processing in nervous systems, while expecting explanations to
  "coexist at all levels". [Marr:A/I] [Evidence:theoretical]
  [@churchland1988perspectives] Linking inference: the claim that implementation
  constrains algorithm is epistemic (neural data narrow the search for algorithms); it
  does not deny that an algorithm can be specified independently of its realisation.
  Symbolic camp's response: arguments from neural plausibility bear on the implementation,
  not on the cognitive architecture [@fodor1988connectionism]; functional architecture and
  strong equivalence give algorithmic claims their own criteria [@pylyshyn1984computation];
  and the algorithmic level is defended as the bridge through which behaviour and brain
  constrain each other [@love2015algorithmic]. For Chapters 00 and 01: replace "many
  levels of organisation, not three ... implementation constrains algorithm" and "levels
  ... many and co-evolving" with the wording above, and drop "(checked only against a
  generic abstract)".
- **R11 (source): eLife review of Sablé-Meyer et al. (2026).** The eLife assessment of
  the version of record rates the study "important" and the evidence for representation
  of geometric shape regularity in dorsal parietal and prefrontal cortex "solid". It adds
  that the evidence "does not directly demonstrate that these circuits overlap with those
  involved in mathematical reasoning" and that the links "with mathematical and symbolic
  reasoning would benefit from stronger evidence" [@groen2026elife]. The doubt about the
  label "language of thought" comes from Reviewer #3, not from the assessment (the
  section F gaps paragraph misattributed it; corrected). In a revised public review
  (version 2, kept unchanged in the version of record), the reviewer judges that calling
  these representations a distinct "language of thought" "doesn't seem supportable by the
  current findings": "a language has elements that are combined more or less according
  to rules", and the authors show geometric forms as elements but give no evidence "for
  combining them into meaningful strings". The reviewer also questions their use of
  "symbolic" for "discrete, exact, rule-based features" and notes that overlapping brain
  areas for shapes and number do not "show how they are related"
  [@anonymous2026reviewer]. [Marr:A/I] [Evidence:review] The linking inference
  at issue runs from regional regularity effects and model fits [Marr:I] to a
  compositional symbolic format [Marr:A]. On the reviewer's reading, the data show
  discrete geometric features but not their rule-governed combination. Authors'
  response: published with the version of record, it answers the original (version 1)
  reviews; no reply to the revised "language of thought" objection was located. The
  authors define "symbolic" as relying on "discrete, exact, rule-based features" and
  concede that "the present experiments do not directly probe this format of a
  representation". They replaced many uses of "symbolic" with "geometric features" and
  call the LoT account their hypothesis, "which isn't tested in the present article". On
  mathematics they added overlap analyses, with the caveat that overlap "does not suffice
  to conclude that the same computational processes are involved"
  [@sablemeyer2026author]. The published article still proposes that the human shape code
  "would involve a distinct 'language of thought'" and points "to a system for symbolic
  geometric representation in humans" [@sablemeyer2026geometric]. Within this research
  programme, the evidence for composition comes from other studies: the shape-program
  language and description-length effects in sequences (findings 46-50;
  [@sablemeyer2022language; @planton2021theory; @alroumi2021mental]). Cross-ref 06
  (finding 35, which cites the same paper). For Chapters 01 and 07: attribute the LoT
  doubt to Reviewer #3 [@anonymous2026reviewer] and the mathematics caveat to the
  assessment [@groen2026elife], with the authors' concession [@sablemeyer2026author].
- **R14 (source): Aizawa (1997) and Hadley's reply.** Aizawa set the systematicity
  argument beside explanatory arguments from the history of science. He concluded that
  "Connectionism, qua Connectionism, really does not have an explanation of
  systematicity", and that the argument "sets such a high explanatory standard that not
  even Classicism can explain the systematicity of thought" [@aizawa1997explaining].
  [Marr:A] [Evidence:theoretical] Its canonical DOI is
  10.1111/j.1468-0017.1997.tb00065.x; Crossref also holds a legacy duplicate,
  10.1111/1468-0017.00039. Hadley's published reply answers Aizawa's companion paper on
  Hadley and Hayward's model [@aizawa1997exhibiting] and cites the Mind & Language
  article as forthcoming. Hadley defends two claims: that their connectionist model
  provides a basis for explaining systematicity in sentence comprehension, within a
  limited syntax; and that the model does not use structure-sensitive processing. He
  argues that Aizawa "adopts a standard of explanation that many accepted scientific
  explanations could not meet" and misconstrues "structure-sensitive process"
  [@hadley1997explaining]. If the standard is too strict, as Hadley argues, it defeats
  neither connectionist nor classical explanations (this note's inference, not Hadley's
  statement). The phrase "without auxiliary hypotheses" (finding 67
  before this pass, and the triage) is not in the abstract and could not be checked
  against the paywalled text, so the thesis is stated here in the abstract's terms.
  Symbolic camp's response: Fodor and McLaughlin's criterion makes systematicity a
  nomological consequence of constituent structure with structure-sensitive operations
  [@fodor1990connectionism], and McLaughlin explicates systematicity so that the challenge
  stands [@mclaughlin2009systematicity]. No classicist reply addressed to Aizawa (1997) was
  located in this pass. For Chapters 00 and 01: attribute the classicism-does-no-better
  thesis to [@aizawa1997explaining], with Hadley's reply [@hadley1997explaining], and keep
  [@aizawa2003systematicity] for the explanatory-standard treatment only.
- **R26 (check): do the six properties co-occur?** Outcome: no clustering or
  co-occurrence analysis was located. Searches covered all 312 works that OpenAlex lists
  as citing Quilty-Dunn, Porot and Mandelbaum's target article (306), McGrath et al.'s
  commentary (6) or the authors' reply (10). Of these, 307 date from 2023 or later; 272
  were screened by abstract and 40 by title only. The search terms were co-occurrence,
  clustering, covariation, factor analysis and homeostatic cluster. Two more searches
  were run: a Consensus semantic search (30 results) and a web search pairing
  "homeostatic property cluster" with "language of thought". No work codes a set of
  paradigms on the six properties and tests their clustering against a null of
  independence. The nearest item uses the cluster method for the rival format: Quilty-Dunn
  argues that five signature properties of icons cluster together in scene-based early
  vision. That is a philosophical argument, not a statistical test
  [@quiltydunn2026visual]. [Marr:A] [Evidence:review] The open question in this note
  stands. Chapters 00 and 01 should word it "no such analysis was located". The limits:
  coverage depends on OpenAlex's citation links, and screening was at title and abstract
  level.
- **R28 (check): does Spelke endorse operations over variables and role-filler
  binding?** Outcome: no such statement was located, so Chapter 01's convergence claim
  should label this as the chapter's inference. The 2003 chapter and the BBS précis were
  not accessible; the full text of the 2022 book was not read. The check covered the
  abstracts of all ten chapters of *What Babies Know* (Crossref) and the full text of
  Spelke and Kinzler (2007). What these texts state: core systems "capture abstract,
  interconnected concepts" and are "sharply limited". Infants "combine and divide arrays
  in accord with the operations of elementary arithmetic", and number representations
  "can be compared and combined by operations of addition and subtraction". Infants view
  others' actions as "causal, costly, and goal-directed". They learn function words,
  which "convey the relationships between things and events", partly by mapping them onto
  core representations. Uniquely human learning comes from language and shared social
  engagement. [Marr:C/A] [Evidence:review]
  [@spelke2022babies; @spelke2007core] The 2003 chapter's thesis, as recorded in notes
  05, 06, 13 and 15, is that language's combinatorial semantics composes the outputs of
  separate core systems [@spelke2003makes]. The Spelke strand therefore supports
  composition of core-system representations through language, and arithmetic operations
  over magnitudes. Attributing operations over variables and role-filler binding to it is
  an inference from these commitments. Spelke also places productive composition in
  natural language, not in a language-independent LoT (Chapter 01, Table 4, language and
  thought row). Convergence with Fodor, Marcus and Quilty-Dunn, Porot and Mandelbaum holds
  for explicit, language-using adult thought, not for prelinguistic core knowledge
  (cross-ref 05).

## Sources

- [@turing1937computable] Turing, A. M. (1937). On computable numbers, with an application to the Entscheidungsproblem. *Proceedings of the London Mathematical Society*, s2-42(1), 230–265. doi:10.1112/plms/s2-42.1.230 — verified (Crossref issue date 1937; often cited as 1936)
- [@mcculloch1943logical] McCulloch, W. S., & Pitts, W. (1943). A logical calculus of the ideas immanent in nervous activity. *Bulletin of Mathematical Biophysics*, 5(4), 115–133. doi:10.1007/BF02478259 — verified
- [@chomsky1959review] Chomsky, N. (1959). [Review of] *Verbal Behavior* by B. F. Skinner. *Language*, 35(1), 26–58. doi:10.2307/411334 — verified
- [@newell1958elements] Newell, A., Shaw, J. C., & Simon, H. A. (1958). Elements of a theory of human problem solving. *Psychological Review*, 65(3), 151–166. doi:10.1037/h0048495 — verified
- [@newell1976computer] Newell, A., & Simon, H. A. (1976). Computer science as empirical inquiry: Symbols and search. *Communications of the ACM*, 19(3), 113–126. doi:10.1145/360018.360022 — verified
- [@newell1980physical] Newell, A. (1980). Physical symbol systems. *Cognitive Science*, 4(2), 135–183. doi:10.1207/s15516709cog0402_2 — verified
- [@newell1982knowledge] Newell, A. (1982). The knowledge level. *Artificial Intelligence*, 18(1), 87–127. doi:10.1016/0004-3702(82)90012-1 — verified
- [@fodor1974special] Fodor, J. A. (1974). Special sciences (or: The disunity of science as a working hypothesis). *Synthese*, 28(2), 97–115. doi:10.1007/BF00485230 — verified
- [@fodor1975language] Fodor, J. A. (1975). *The Language of Thought*. New York: Thomas Y. Crowell (Harvard University Press paperback, 1979). — verified (Library of Congress LCCN 75004843; Harvard University Press edition 1979)
- [@fodor1980methodological] Fodor, J. A. (1980). Methodological solipsism considered as a research strategy in cognitive psychology. *Behavioral and Brain Sciences*, 3(1), 63–73. doi:10.1017/S0140525X00001771 — verified
- [@fodor1983modularity] Fodor, J. A. (1983). *The Modularity of Mind*. Cambridge, MA: MIT Press. doi:10.7551/mitpress/4737.001.0001 — verified (DOI added by verifier)
- [@fodor1987psychosemantics] Fodor, J. A. (1987). *Psychosemantics: The Problem of Meaning in the Philosophy of Mind*. Cambridge, MA: MIT Press. doi:10.7551/mitpress/5684.001.0001 — verified
- [@fodor1988connectionism] Fodor, J. A., & Pylyshyn, Z. W. (1988). Connectionism and cognitive architecture: A critical analysis. *Cognition*, 28(1–2), 3–71. doi:10.1016/0010-0277(88)90031-5 — verified
- [@fodor1990connectionism] Fodor, J., & McLaughlin, B. P. (1990). Connectionism and the problem of systematicity: Why Smolensky's solution doesn't work. *Cognition*, 35(2), 183–204. doi:10.1016/0010-0277(90)90014-B — verified
- [@fodor2000mind] Fodor, J. A. (2000). *The Mind Doesn't Work That Way: The Scope and Limits of Computational Psychology*. Cambridge, MA: MIT Press. doi:10.7551/mitpress/4627.001.0001 — verified
- [@fodor2005reply] Fodor, J. (2005). Reply to Steven Pinker 'So how does the mind work?'. *Mind & Language*, 20(1), 25–32. doi:10.1111/j.0268-1064.2005.00275.x — verified
- [@fodor2008lot] Fodor, J. A. (2008). *LOT 2: The Language of Thought Revisited*. Oxford: Oxford University Press. doi:10.1093/acprof:oso/9780199548774.001.0001 — verified
- [@pylyshyn1980computation] Pylyshyn, Z. W. (1980). Computation and cognition: Issues in the foundations of cognitive science. *Behavioral and Brain Sciences*, 3(1), 111–132. doi:10.1017/S0140525X00002053 — verified
- [@pylyshyn1984computation] Pylyshyn, Z. W. (1984). *Computation and Cognition: Toward a Foundation for Cognitive Science*. Cambridge, MA: MIT Press. doi:10.7551/mitpress/2004.001.0001 — verified
- [@marr1976understanding] Marr, D., & Poggio, T. (1976). *From understanding computation to understanding neural circuitry* (AI Memo 357). MIT Artificial Intelligence Laboratory. hdl:1721.1/5782 — verified; technical memo (non-peer-reviewed)
- [@marr1982vision] Marr, D. (1982). *Vision: A Computational Investigation into the Human Representation and Processing of Visual Information*. San Francisco: W. H. Freeman (MIT Press reissue 2010, doi:10.7551/mitpress/9780262514620.001.0001). — verified
- [@poggio2012levels] Poggio, T. (2012). The levels of understanding framework, revised. *Perception*, 41(9), 1017–1023. doi:10.1068/p7299 — verified
- [@shagrir2010marr] Shagrir, O. (2010). Marr on computational-level theories. *Philosophy of Science*, 77(4), 477–500. doi:10.1086/656005 — verified
- [@stich1978beliefs] Stich, S. P. (1978). Beliefs and subdoxastic states. *Philosophy of Science*, 45(4), 499–518. doi:10.1086/288832 — verified
- [@rescorla2015computational] Rescorla, M. (2015; rev. 2024). The computational theory of mind. In E. N. Zalta & U. Nodelman (Eds.), *Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/computational-mind/ — verified; reference work
- [@rescorla2019language] Rescorla, M. (2019; rev. 2023). The language of thought hypothesis. In *Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/language-thought/ — verified; reference work (SEP page: first published 28 May 2019, substantive revision 16 Oct 2023)
- [@pinker1988language] Pinker, S., & Prince, A. (1988). On language and connectionism: Analysis of a parallel distributed processing model of language acquisition. *Cognition*, 28(1–2), 73–193. doi:10.1016/0010-0277(88)90032-7 — verified
- [@rumelhart1986learning] Rumelhart, D. E., & McClelland, J. L. (1986). On learning the past tenses of English verbs. In J. L. McClelland, D. E. Rumelhart & the PDP Research Group (Eds.), *Parallel Distributed Processing*, Vol. 2 (pp. 216–271). MIT Press. doi:10.7551/mitpress/5236.003.0008 — verified (first page 216 confirmed from Crossref-deposited references)
- [@pinker1994language] Pinker, S. (1994). *The Language Instinct*. New York: William Morrow. — verified (LCCN 93031842)
- [@pinker1997mind] Pinker, S. (1997). *How the Mind Works*. New York: W. W. Norton. — verified (LCCN 97001855)
- [@pinker1999words] Pinker, S. (1999). *Words and Rules: The Ingredients of Language*. New York: Basic Books. — verified (LCCN 99043013)
- [@pinker2002past] Pinker, S., & Ullman, M. T. (2002). The past and future of the past tense. *Trends in Cognitive Sciences*, 6(11), 456–463. doi:10.1016/S1364-6613(02)01990-3 — verified
- [@pinker2005mind] Pinker, S. (2005). So how *does* the mind work? *Mind & Language*, 20(1), 1–24. doi:10.1111/j.0268-1064.2005.00274.x — verified
- [@prasada1993generalisation] Prasada, S., & Pinker, S. (1993). Generalisation of regular and irregular morphological patterns. *Language and Cognitive Processes*, 8(1), 1–56. doi:10.1080/01690969308406948 — verified
- [@marcus1995german] Marcus, G. F., Brinkmann, U., Clahsen, H., Wiese, R., & Pinker, S. (1995). German inflection: The exception that proves the rule. *Cognitive Psychology*, 29(3), 189–256. doi:10.1006/cogp.1995.1015 — verified
- [@ullman1997neural] Ullman, M. T., Corkin, S., Coppola, M., Hickok, G., Growdon, J. H., Koroshetz, W. J., & Pinker, S. (1997). A neural dissociation within language: Evidence that the mental dictionary is part of declarative memory, and that grammatical rules are processed by the procedural system. *Journal of Cognitive Neuroscience*, 9(2), 266–276. doi:10.1162/jocn.1997.9.2.266 — verified
- [@mcclelland2002rules] McClelland, J. L., & Patterson, K. (2002). Rules or connections in past-tense inflections: What does the evidence rule out? *Trends in Cognitive Sciences*, 6(11), 465–472. doi:10.1016/S1364-6613(02)01993-9 — verified
- [@albright2003rules] Albright, A., & Hayes, B. (2003). Rules vs. analogy in English past tenses: A computational/experimental study. *Cognition*, 90(2), 119–161. doi:10.1016/S0010-0277(03)00146-X — verified
- [@ludwig2008fodor] Ludwig, K., & Schneider, S. (2008). Fodor's challenge to the classical computational theory of mind. *Mind & Language*, 23(1), 123–143. doi:10.1111/j.1468-0017.2007.00332.x — verified (online January 2008)
- [@samuels2010classical] Samuels, R. (2010). Classical computationalism and the many problems of cognitive relevance. *Studies in History and Philosophy of Science Part A*, 41(3), 280–293. doi:10.1016/j.shpsa.2010.07.006 — verified
- [@carruthers2006architecture] Carruthers, P. (2006). *The Architecture of the Mind: Massive Modularity and the Flexibility of Thought*. Oxford: Oxford University Press (Clarendon Press). doi:10.1093/acprof:oso/9780199207077.001.0001 — verified (LCCN 2006017200; DOI added by verifier)
- [@schneider2011language] Schneider, S. (2011). *The Language of Thought: A New Philosophical Direction*. Cambridge, MA: MIT Press. doi:10.7551/mitpress/9780262015578.001.0001 — verified
- [@marcus1998rethinking] Marcus, G. F. (1998). Rethinking eliminative connectionism. *Cognitive Psychology*, 37(3), 243–282. doi:10.1006/cogp.1998.0694 — verified (abstract checked via OpenAlex; full text paywalled, so the term "training independence" and the sentence-frame example were not checked against the article itself)
- [@marcus2001algebraic] Marcus, G. F. (2001). *The Algebraic Mind: Integrating Connectionism and Cognitive Science*. Cambridge, MA: MIT Press. doi:10.7551/mitpress/1187.001.0001 — verified
- [@marcus1999rule] Marcus, G. F., Vijayan, S., Bandi Rao, S., & Vishton, P. M. (1999). Rule learning by seven-month-old infants. *Science*, 283(5398), 77–80. doi:10.1126/science.283.5398.77 — verified
- [@rabagliati2019profile] Rabagliati, H., Ferguson, B., & Lew-Williams, C. (2019). The profile of abstract rule learning in infancy: Meta-analytic and experimental evidence. *Developmental Science*, 22(1), e12704. doi:10.1111/desc.12704 — verified (online 2018)
- [@geambasu2023robustness] Geambașu, A., Spit, S., van Renswoude, D., Blom, E., Fikkert, P., Hunnius, S., Junge, C., Verhagen, J., Visser, I., Wijnen, F., & Levelt, C. C. (2023). Robustness of the rule-learning effect in 7-month-old infants: A close, multicenter replication of Marcus et al. (1999). *Developmental Science*, 26(1), e13244. doi:10.1111/desc.13244 — verified (online 2022)
- [@lake2018generalization] Lake, B. M., & Baroni, M. (2018). Generalization without systematicity: On the compositional skills of sequence-to-sequence recurrent networks. *Proceedings of the 35th International Conference on Machine Learning (ICML)*, PMLR 80, 2873–2882. https://proceedings.mlr.press/v80/lake18a.html — verified (pages added by verifier)
- [@lake2023human] Lake, B. M., & Baroni, M. (2023). Human-like systematic generalization through a meta-learning neural network. *Nature*, 623(7985), 115–121. doi:10.1038/s41586-023-06668-3 — verified
- [@goodale2026fodor] Goodale, M., & Mascarenhas, S. (2026). Fodor and Pylyshyn's systematicity challenge still stands. *Transactions of the Association for Computational Linguistics*, 14, 1598–1611. doi:10.1162/tacl.a.743 — corrected (pages were 1619–1632; Crossref gives 1598–1611)
- [@woydt2025fodor] Woydt, T., Willig, M., Wüst, A., Helff, L., Stammer, W., Rothkopf, C. A., & Kersting, K. (2025). Fodor and Pylyshyn's legacy: Still no human-like systematic compositionality in neural networks. arXiv:2506.01820. — verified (arXiv record: 7 authors, v1 June 2025, v3 January 2026; preprint position paper, not peer reviewed)
- [@griffiths2026whither] Griffiths, T. L., Lake, B. M., McCoy, R. T., Pavlick, E., & Webb, T. W. (2026). Whither symbols in the era of advanced neural networks? *Trends in Cognitive Sciences*, 30(12), 1087–1100. doi:10.1016/j.tics.2026.02.003 — verified (Crossref and PubMed PMID 41991425; online April 2026; arXiv version 2508.05776)
- [@gallistel1990organization] Gallistel, C. R. (1990). *The Organization of Learning*. Cambridge, MA: MIT Press. — verified (Open Library edition record: LCCN 88026656, ISBN 0262071134; series Learning, Development, and Conceptual Change; no DOI)
- [@gallistel2009memory] Gallistel, C. R., & King, A. P. (2009). *Memory and the Computational Brain: Why Cognitive Science Will Transform Neuroscience*. Chichester: Wiley-Blackwell. doi:10.1002/9781444310498 — verified (Crossref monograph record, Wiley, April 2009)
- [@gallistel2013neuroscience] Gallistel, C. R., & Matzel, L. D. (2013). The neuroscience of learning: Beyond the Hebbian synapse. *Annual Review of Psychology*, 64, 169–200. doi:10.1146/annurev-psych-113011-143807 — verified (Crossref and PubMed; online July 2012)
- [@gallistel2017coding] Gallistel, C. R. (2017). The coding question. *Trends in Cognitive Sciences*, 21(7), 498–508. doi:10.1016/j.tics.2017.04.012 — verified (Crossref and PubMed)
- [@clayton1998episodic] Clayton, N. S., & Dickinson, A. (1998). Episodic-like memory during cache recovery by scrub jays. *Nature*, 395(6699), 272–274. doi:10.1038/26216 — verified (Crossref and PubMed)
- [@johansson2014memory] Johansson, F., Jirenhed, D.-A., Rasmussen, A., Zucca, R., & Hesslow, G. (2014). Memory trace and timing mechanism localized to cerebellar Purkinje cells. *PNAS*, 111(41), 14930–14934. doi:10.1073/pnas.1415371111 — verified (Crossref; species, ferret, confirmed from the abstract)
- [@dayan2009neurocomputational] Dayan, P. (2009). A neurocomputational jeremiad [Review of *Memory and the Computational Brain*]. *Nature Neuroscience*, 12(10), 1207. doi:10.1038/nn1009-1207 — verified; book review, single page 1207 (Crossref); review text paywalled, so the summary of its argument was not checked by the verifier
- [@piccinini2013neural] Piccinini, G., & Bahar, S. (2013). Neural computation and the computational theory of cognition. *Cognitive Science*, 37(3), 453–488. doi:10.1111/cogs.12012 — verified (Crossref; online November 2012)
- [@piccinini2025neural] Piccinini, G. (2025). Neural hardware for the language of thought: New rules for an old game. arXiv:2510.10251. — verified; preprint (arXiv record, October 2025), not peer reviewed
- [@kazanina2023neural] Kazanina, N., & Poeppel, D. (2023). The neural ingredients for a language of thought are available. *Trends in Cognitive Sciences*, 27(11), 996–1007. doi:10.1016/j.tics.2023.07.012 — verified (Crossref and PubMed)
- [@frankland2015architecture] Frankland, S. M., & Greene, J. D. (2015). An architecture for encoding sentence meaning in left mid-superior temporal cortex. *PNAS*, 112(37), 11732–11737. doi:10.1073/pnas.1421236112 — verified (Crossref and PubMed)
- [@frankland2020concepts] Frankland, S. M., & Greene, J. D. (2020). Concepts and compositionality: In search of the brain's language of thought. *Annual Review of Psychology*, 71, 273–303. doi:10.1146/annurev-psych-122216-011829 — verified (Crossref)
- [@quiltydunn2023best] Quilty-Dunn, J., Porot, N., & Mandelbaum, E. (2023). The best game in town: The reemergence of the language-of-thought hypothesis across the cognitive sciences. *Behavioral and Brain Sciences*, 46, e261. doi:10.1017/S0140525X22002849 — verified (Crossref: online 6 Dec 2022; preprint text read by note author: doi:10.31234/osf.io/eaxz7)
- [@quiltydunn2023language] Quilty-Dunn, J., Porot, N., & Mandelbaum, E. (2023). The language-of-thought hypothesis as a working hypothesis in cognitive science. *Behavioral and Brain Sciences*, 46, e292. doi:10.1017/S0140525X23002431 — verified (Crossref; online 28 Sept 2023; abstract only)
- [@mandelbaum2022problems] Mandelbaum, E., Dunham, Y., Feiman, R., Firestone, C., Green, E. J., Harris, D., Kibbe, M. M., Kurdi, B., Mylopoulos, M., Shepherd, J., Wellwood, A., Porot, N., & Quilty-Dunn, J. (2022). Problems and mysteries of the many languages of thought. *Cognitive Science*, 46(12), e13225. doi:10.1111/cogs.13225 — verified (Crossref author list; seed author list corrected)
- [@chalmers2023computational] Chalmers, D. J. (2023). The computational and the representational language-of-thought hypotheses. *Behavioral and Brain Sciences*, 46, e269. doi:10.1017/S0140525X23001796 — verified; commentary (Crossref)
- [@lupyan2023language] Lupyan, G. (2023). Is language-of-thought the best game in the town we live? *Behavioral and Brain Sciences*, 46, e281. doi:10.1017/S0140525X23001814 — verified; commentary (Crossref)
- [@carey2023nonlinguistic] Carey, S. (2023). Do nonlinguistic creatures deploy mental symbols for logical connectives in reasoning? *Behavioral and Brain Sciences*, 46, e267. doi:10.1017/S0140525X23001917 — verified; commentary (Crossref)
- [@hochmann2023incomplete] Hochmann, J.-R. (2023). Incomplete language-of-thought in infancy. *Behavioral and Brain Sciences*, 46, e278. doi:10.1017/S0140525X23001826 — verified; commentary (Crossref)
- [@block2023perception] Block, N. (2023). Perception is iconic, perceptual working memory is discursive. *Behavioral and Brain Sciences*, 46, e265. doi:10.1017/S0140525X23001899 — verified; commentary (Crossref)
- [@attah2023evidence] Attah, N. O., & Machery, E. (2023). Is evidence of language-like properties evidence of a language-of-thought architecture? *Behavioral and Brain Sciences*, 46, e264. doi:10.1017/S0140525X23001875 — verified; commentary (Crossref)
- [@pereplyotchik2023evidence] Pereplyotchik, D. (2023). Evidence for LoTH: Slim pickings. *Behavioral and Brain Sciences*, 46, e286. doi:10.1017/S0140525X23002066 — verified; commentary (Crossref)
- [@griffiths2023hazards] Griffiths, T. L., Kumar, S., & McCoy, R. T. (2023). On the hazards of relating representations and inductive biases. *Behavioral and Brain Sciences*, 46, e275. doi:10.1017/S0140525X23002042 — verified; commentary (Crossref)
- [@mcgrath2023properties] McGrath, S. W., Russin, J., Pavlick, E., & Feiman, R. (2023). Properties of LoTs: The footprints or the bear itself? *Behavioral and Brain Sciences*, 46, e284. doi:10.1017/S0140525X23001863 — verified; commentary (Crossref: online 28 Sept 2023; claim checked against abstract)
- [@roskies2023language] Roskies, A. L., & Allen, C. (2023). Language-of-thought hypothesis: Wrong, but sometimes useful? *Behavioral and Brain Sciences*, 46, e288. doi:10.1017/S0140525X23001991 — verified; commentary (Crossref: online 28 Sept 2023; claim wording corrected against abstract)
- [@madva2023stop] Madva, A. (2023). Stop me if you've heard this one before: The Chomskyan hammer and the Skinnerian nail. *Behavioral and Brain Sciences*, 46, e282. doi:10.1017/S0140525X23001851 — verified; commentary (Crossref: online 28 Sept 2023; claim checked against abstract)
- [@xu2023core] Xu, F. (2023). Is core knowledge in the format of LOT? *Behavioral and Brain Sciences*, 46, e291. doi:10.1017/S0140525X23001966 — verified; commentary (Crossref: online 28 Sept 2023; claim checked against abstract)
- [@antony2023never] Antony, L. (2023). Never not the best: LoT and the explanation of person-level psychology. *Behavioral and Brain Sciences*, 46, e262. doi:10.1017/S0140525X23001929 — verified; commentary (Crossref: online 28 Sept 2023; claim checked against abstract)
- [@hafri2023compositionality] Hafri, A., Green, E. J., & Firestone, C. (2023). Compositionality in visual perception. *Behavioral and Brain Sciences*, 46, e277. doi:10.1017/S0140525X23001838 — verified; commentary (Crossref: online 28 Sept 2023; claim checked against abstract)
- [@kaufmann2023animal] Kaufmann, A., & Newen, A. (2023). Animal thought exceeds language-of-thought. *Behavioral and Brain Sciences*, 46, e279. doi:10.1017/S0140525X23002017 — verified; commentary (Crossref: online 28 Sept 2023; claim checked against abstract)
- [@dupre2023linguistic] Dupre, G. (2023). Linguistic structure and the languages-of-thought. *Behavioral and Brain Sciences*, 46, e274. doi:10.1017/S0140525X23002054 — verified; commentary (Crossref: online 28 Sept 2023; claim wording corrected against abstract)
- [@kahneman1992reviewing] Kahneman, D., Treisman, A., & Gibbs, B. J. (1992). The reviewing of object files: Object-specific integration of information. *Cognitive Psychology*, 24(2), 175–219. doi:10.1016/0010-0285(92)90007-O — verified (Crossref and PubMed PMID 1582172)
- [@green2021object] Green, E. J., & Quilty-Dunn, J. (2021). What is an object file? *British Journal for the Philosophy of Science*, 72(3), 665–699. doi:10.1093/bjps/axx055 — verified (Crossref; online 2017, issue 2021; thesis checked against abstract: object files have a non-iconic, propositional format with discrete symbols for separate features)
- [@hafri2018encoding] Hafri, A., Trueswell, J. C., & Strickland, B. (2018). Encoding of event roles from visual scenes is rapid, spontaneous, and interacts with higher-level visual processing. *Cognition*, 175, 36–52. doi:10.1016/j.cognition.2018.02.011 — verified (Crossref and PubMed PMID 29459238)
- [@cesanaarlotti2018precursors] Cesana-Arlotti, N., Martín, A., Téglás, E., Vorobyova, L., Cetnarski, R., & Bonatti, L. L. (2018). Precursors of logical reasoning in preverbal human infants. *Science*, 359(6381), 1263–1266. doi:10.1126/science.aao3539 — verified (Crossref and PubMed PMID 29590076; erratum doi:10.1126/science.aav4136, Science 361(6408), 2018, confirmed in Crossref)
- [@mody2016emergence] Mody, S., & Carey, S. (2016). The emergence of reasoning by the disjunctive syllogism in early childhood. *Cognition*, 154, 40–48. doi:10.1016/j.cognition.2016.05.012 — verified (Crossref and PubMed PMID 27239748; full text read via PMC4939102)
- [@leahy2020acquisition] Leahy, B. P., & Carey, S. E. (2020). The acquisition of modal concepts. *Trends in Cognitive Sciences*, 24(1), 65–78. doi:10.1016/j.tics.2019.11.004 — verified (Crossref and PubMed PMID 31870542; online December 2019; claim corrected against abstract)
- [@ferrigno2021reasoning] Ferrigno, S., Huang, Y., & Cantlon, J. F. (2021). Reasoning through the disjunctive syllogism in monkeys. *Psychological Science*, 32(2), 292–300. doi:10.1177/0956797620971653 — verified (Crossref and PubMed PMID 33493085; species, olive baboons (Papio anubis), confirmed from Europe PMC full-text annotations of PMC8258310)
- [@mandelbaum2016attitude] Mandelbaum, E. (2016). Attitude, inference, association: On the propositional structure of implicit bias. *Noûs*, 50(3), 629–658. doi:10.1111/nous.12089 — verified (Crossref; online February 2015)
- [@piantadosi2016logical] Piantadosi, S. T., Tenenbaum, J. B., & Goodman, N. D. (2016). The logical primitives of thought: Empirical foundations for compositional cognitive models. *Psychological Review*, 123(4), 392–424. doi:10.1037/a0039980 — verified (Crossref; online April 2016; results checked in author PDF); mixed source (representational result only)
- [@dehaene2022symbols] Dehaene, S., Al Roumi, F., Lakretz, Y., Planton, S., & Sablé-Meyer, M. (2022). Symbols and mental programs: A hypothesis about human singularity. *Trends in Cognitive Sciences*, 26(9), 751–766. doi:10.1016/j.tics.2022.06.010 — verified (Crossref and PubMed PMID 35933289)
- [@amalric2017language] Amalric, M., Wang, L., Pica, P., Figueira, S., Sigman, M., & Dehaene, S. (2017). The language of geometry: Fast comprehension of geometrical primitives and rules in human adults and preschoolers. *PLoS Computational Biology*, 13(1), e1005273. doi:10.1371/journal.pcbi.1005273 — verified (Crossref and PubMed PMID 28125595)
- [@planton2021theory] Planton, S., van Kerkoerle, T., Abbih, L., Maheu, M., Meyniel, F., Sigman, M., Wang, L., Figueira, S., Romano, S., & Dehaene, S. (2021). A theory of memory for binary sequences: Evidence for a mental compression algorithm in humans. *PLoS Computational Biology*, 17(1), e1008598. doi:10.1371/journal.pcbi.1008598 — verified (Crossref, 10 authors; PubMed PMID 33465081)
- [@alroumi2021mental] Al Roumi, F., Marti, S., Wang, L., Amalric, M., & Dehaene, S. (2021). Mental compression of spatial sequences in human working memory using numerical and geometrical primitives. *Neuron*, 109(16), 2627–2639.e4. doi:10.1016/j.neuron.2021.06.009 — verified (Crossref and PubMed PMID 34228961)
- [@sablemeyer2021sensitivity] Sablé-Meyer, M., Fagot, J., Caparos, S., van Kerkoerle, T., Amalric, M., & Dehaene, S. (2021). Sensitivity to geometric shape regularity in humans and baboons: A putative signature of human singularity. *PNAS*, 118(16), e2023123118. doi:10.1073/pnas.2023123118 — verified (Crossref and PubMed PMID 33846254)
- [@sablemeyer2022language] Sablé-Meyer, M., Ellis, K., Tenenbaum, J., & Dehaene, S. (2022). A language of thought for the mental representation of geometric shapes. *Cognitive Psychology*, 139, 101527. doi:10.1016/j.cogpsych.2022.101527 — verified (Crossref and PubMed PMID 36403385; online November 2022; claim wording corrected against abstract); mixed source (representational result only)
- [@sablemeyer2026geometric] Sablé-Meyer, M., Benjamin, L., Potier Watkins, C., He, C., Pajot, M., Morfoisse, T., Al Roumi, F., & Dehaene, S. (2026). A geometric shape regularity effect in the human brain. *eLife*, 14, RP106464. doi:10.7554/eLife.106464 — verified (Crossref, 8 authors, version of record 12 January 2026; PubMed PMID 41524531; eLife reviewed preprint 2025)
- [@amalric2016origins] Amalric, M., & Dehaene, S. (2016). Origins of the brain networks for advanced mathematics in expert mathematicians. *PNAS*, 113(18), 4909–4917. doi:10.1073/pnas.1603205113 — verified (Crossref and PubMed PMID 27071124)
- [@jiang2018production] Jiang, X., Long, T., Cao, W., Li, J., Dehaene, S., & Wang, L. (2018). Production of supra-regular spatial sequences by macaque monkeys. *Current Biology*, 28(12), 1851–1859.e4. doi:10.1016/j.cub.2018.04.047 — verified (Crossref; PubMed PMID 29887304, full text PMC6606444: two macaques, length-4 transfer in both, length-5 tested in one)
- [@ferrigno2020recursive] Ferrigno, S., Cheyette, S. J., Piantadosi, S. T., & Cantlon, J. F. (2020). Recursive sequence generation in monkeys, children, U.S. adults, and native Amazonians. *Science Advances*, 6(26), eaaz1002. doi:10.1126/sciadv.aaz1002 — verified (Crossref; PubMed PMID 32637593; quoted summary sentence verbatim in PMC7319756; monkeys induced recursion only with additional exposure)
- [@smolensky1988proper] Smolensky, P. (1988). On the proper treatment of connectionism. *Behavioral and Brain Sciences*, 11(1), 1–23. doi:10.1017/S0140525X00052432 — verified (Crossref; claim checked against abstract)
- [@smolensky1990tensor] Smolensky, P. (1990). Tensor product variable binding and the representation of symbolic structures in connectionist systems. *Artificial Intelligence*, 46(1–2), 159–216. doi:10.1016/0004-3702(90)90007-M — verified (Crossref; claim wording corrected: the systematicity claim is not argued in this paper)
- [@vangelder1990compositionality] van Gelder, T. (1990). Compositionality: A connectionist variation on a classical theme. *Cognitive Science*, 14(3), 355–384. doi:10.1016/0364-0213(90)90017-Q — verified (Crossref; claim checked against abstract)
- [@hadley1994systematicity] Hadley, R. F. (1994). Systematicity in connectionist language learning. *Mind & Language*, 9(3), 247–272. doi:10.1111/j.1468-0017.1994.tb00225.x — verified (Crossref; abstract unavailable, definitions confirmed via Christiansen & Chater's reply in the same issue, which also notes Hadley's intermediate grade, quasi-systematicity)
- [@cummins1996systematicity] Cummins, R. (1996). Systematicity. *Journal of Philosophy*, 93(12), 591–614. doi:10.2307/2941118 — verified (Crossref; full text paywalled; characterisation checked in pass p90 against Johnson 2004's verbatim quotations of pp. 594, 596 and 604 and against Cummins's own précis [@cummins2012precis]: supported)
- [@aizawa2003systematicity] Aizawa, K. (2003). *The Systematicity Arguments* (Studies in Brain and Mind). Boston: Kluwer Academic. doi:10.1007/978-1-4615-0275-3 — corrected (place of publication was Dordrecht; Library of Congress LCCN 2002024549 and Crossref give Boston; DOI added; claim wording narrowed; pass p90: the classicism-does-no-better thesis is cited to [@aizawa1997explaining])
- [@johnson2004systematicity] Johnson, K. (2004). On the systematicity of language and thought. *Journal of Philosophy*, 101(3), 111–139. doi:10.5840/jphil2004101321 — verified (Crossref; claim checked against the author's PDF of the article)
- [@mclaughlin2009systematicity] McLaughlin, B. P. (2009). Systematicity redux. *Synthese*, 170(2), 251–274. doi:10.1007/s11229-009-9582-0 — verified (Crossref; claim narrowed to what an abstract-derived summary supports; body not accessible)
- [@hummel2011getting] Hummel, J. E. (2011). Getting symbols out of a neural architecture. *Connection Science*, 23(2), 109–118. doi:10.1080/09540091.2011.569880 — verified (Crossref; claim checked against abstract)
- [@martin2020tensors] Martin, A. E., & Doumas, L. A. A. (2020). Tensors and compositionality in neural systems. *Philosophical Transactions of the Royal Society B*, 375(1791), 20190306. doi:10.1098/rstb.2019.0306 — verified (Crossref; PubMed PMID 31840579; online December 2019, issue February 2020; abstract confirms the tensor-product critique; the identification of the alternative mechanism with DORA-style binding in time was not confirmable from the abstract)
- [@broadbent1985question] Broadbent, D. (1985). A question of levels: Comment on McClelland and Rumelhart. *Journal of Experimental Psychology: General*, 114(2), 189–192. doi:10.1037/0096-3445.114.2.189 — verified (Crossref; position confirmed via the abstract of the reply)
- [@rumelhart1985levels] Rumelhart, D. E., & McClelland, J. L. (1985). Levels indeed! A response to Broadbent. *Journal of Experimental Psychology: General*, 114(2), 193–197. doi:10.1037/0096-3445.114.2.193 — verified (Crossref; claim checked against abstract)
- [@churchland1988perspectives] Churchland, P. S., & Sejnowski, T. J. (1988). Perspectives on cognitive neuroscience. *Science*, 242(4879), 741–745. doi:10.1126/science.3055294 — verified (Crossref; PubMed PMID 3055294; pass p90: full text read in the Science reprint on the Sejnowski laboratory site; finding 61 overstated and was corrected: fidelity partially)
- [@love2015algorithmic] Love, B. C. (2015). The algorithmic level is the bridge between computation and brain. *Topics in Cognitive Science*, 7(2), 230–242. doi:10.1111/tops.12131 — verified (Crossref; claim checked against abstract)
- [@krakauer2017neuroscience] Krakauer, J. W., Ghazanfar, A. A., Gomez-Marin, A., MacIver, M. A., & Poeppel, D. (2017). Neuroscience needs behavior: Correcting a reductionist bias. *Neuron*, 93(3), 480–490. doi:10.1016/j.neuron.2016.12.041 — verified (Crossref; PubMed PMID 28182904; claim corrected against abstract, which hedges 'in most cases')
- [@jonas2017could] Jonas, E., & Kording, K. P. (2017). Could a neuroscientist understand a microprocessor? *PLoS Computational Biology*, 13(1), e1005268. doi:10.1371/journal.pcbi.1005268 — verified (Crossref; PubMed PMID 28081141; full text PMC5230747 confirms lesion, tuning-curve, correlation, Granger and dimensionality-reduction analyses on three games)
- [@poeppel2005defining] Poeppel, D., & Embick, D. (2005). Defining the relation between linguistics and neuroscience. In A. Cutler (Ed.), *Twenty-First Century Psycholinguistics: Four Cornerstones* (pp. 103–118). Mahwah, NJ: Lawrence Erlbaum. — verified (volume: Library of Congress LCCN 2005040007; chapter and pages 103–118 confirmed in the reference list of Poeppel 2012, PMC3498052, which attributes both problems to it)
- [@camp2007thinking] Camp, E. (2007). Thinking with maps. *Philosophical Perspectives*, 21(1), 145–182. doi:10.1111/j.1520-8583.2007.00124.x — verified (Crossref; characterisation not checked against text: no abstract or accessible copy)
- [@rescorla2009cognitive] Rescorla, M. (2009). Cognitive maps and the language of thought. *British Journal for the Philosophy of Science*, 60(2), 377–407. doi:10.1093/bjps/axp012 — verified (Crossref; claim wording corrected against abstract)
- [@fedorenko2024language] Fedorenko, E., Piantadosi, S. T., & Gibson, E. A. F. (2024). Language is primarily a tool for communication rather than thought. *Nature*, 630(8017), 575–586. doi:10.1038/s41586-024-07522-w — verified (Crossref; PubMed PMID 38898296; claim checked against abstract)
- [@aizawa1997explaining] Aizawa, K. (1997). Explaining systematicity. *Mind & Language*, 12(2), 115–136. doi:10.1111/j.1468-0017.1997.tb00065.x — verified (pass p90; Crossref, two Wiley DOIs, tb00065.x canonical, legacy duplicate 10.1111/1468-0017.00039; claim checked against abstract)
- [@aizawa1997exhibiting] Aizawa, K. (1997). Exhibiting versus explaining systematicity: A reply to Hadley and Hayward. *Minds and Machines*, 7(1), 39–55. doi:10.1023/A:1008203312152 — verified (pass p90; Crossref and Springer page; cited only as the target of Hadley's reply)
- [@hadley1997explaining] Hadley, R. F. (1997). Explaining systematicity: A reply to Kenneth Aizawa. *Minds and Machines*, 7(4), 571–579. doi:10.1023/A:1008252322227 — verified (pass p90; Crossref; abstract and reference list read on the Springer page)
- [@cummins2012precis] Cummins, R. (2012). Précis of "The World in the Head". *ProtoSociology*, 29, 207–222. doi:10.5840/protosociology20122911 — verified (pass p90; Crossref; full text read in the publisher's open online edition)
- [@groen2026elife] Groen, I. I. A. (2026). eLife Assessment: A geometric shape regularity effect in the human brain. *eLife* (peer-review material, version of record). doi:10.7554/eLife.106464.3.sa0 — verified (pass p90; Crossref peer-review record; text read in the eLife API)
- [@anonymous2026reviewer] Anonymous (2026). Reviewer #3 (Public review): A geometric shape regularity effect in the human brain. *eLife* (peer-review material, version of record). doi:10.7554/eLife.106464.3.sa3 — verified (pass p90; Crossref peer-review record; text read in the eLife API; identical to the version-2 review 10.7554/eLife.106464.2.sa1)
- [@sablemeyer2026author] Sablé-Meyer, M., Benjamin, L., Potier Watkins, C., He, C., Pajot, M., Morfoisse, T., Al Roumi, F., & Dehaene, S. (2026). Author response: A geometric shape regularity effect in the human brain. *eLife* (peer-review material, version of record). doi:10.7554/eLife.106464.3.sa4 — verified (pass p90; Crossref peer-review record; text read in the eLife API; responds to the version-1 reviews)
- [@quiltydunn2026visual] Quilty-Dunn, J. (2026). Visual icons. *Philosophy and Phenomenological Research*, 113(2), 327–345. doi:10.1111/phpr.70141 — verified (pass p90; Crossref; claim checked against abstract)
