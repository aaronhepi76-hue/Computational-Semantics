---
id: "02"
slug: biolinguistics_merge_hierarchy
title: "Biolinguistics: generative syntax, Merge, recursion, structure dependence, and the human neurobiology of hierarchical syntax"
cluster: A
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, Consensus, PubMed, Crossref, OpenAlex]
queries:
  - "Crossref bibliographic queries for every seed landmark (titles plus first authors)"
  - "Everaert Huybregts Chomsky Berwick Bolhuis Structures not strings (full text, Utrecht repository)"
  - "Smith Tsimpli Ouhalla 1993 Learning the impossible Epun (full text)"
  - "Musso Moro 2003 unreal rules Broca's area"
  - "intracranial recordings hierarchical syntactic structure building sentence comprehension (2021-2026)"
  - "frequency tagging syntactic structure lexical properties challenge Ding 2016"
  - "What neural oscillations can and cannot do for syntactic structure building; replies"
  - "response to Fedorenko Piantadosi Gibson 2024 language tool for communication rather than thought"
  - "Chomsky 2021 Minimalism where are we now Gengo Kenkyu; Merge and the Strong Minimalist Thesis 2023"
  - "Poeppel Embick 2005 Defining the relation between linguistics and neuroscience"
  - "sign language syntax supramodal Broca's area meta-analysis"
  - "Pass p90 (2026-12-07): Crossref author queries Martorell and Slaats (2025-2026 posted content); bioRxiv API details; J-STAGE full text of Chomsky 2021; review of Merge and the Strong Minimalist Thesis; Smith Tsimpli Ouhalla 1993 full text; Musso et al. 2003 full text; Lidz Waxman Freedman 2003 full text; Skeide Brauer Friederici Cerebral Cortex; Lan Chemla Katzir HAL manuscript"
related_topics: ["01", "05", "06", "07", "08", "10", "12", "13"]
---

# Biolinguistics: Merge, recursion, structure dependence, and the neurobiology of hierarchical syntax

## Scope

This note covers Chomsky's biolinguistic programme as a theory of a discrete, recursive,
hierarchically compositional symbol system: the competence/performance and I-/E-language
distinctions; discrete infinity; Merge (external and internal; binary set formation;
labelling); structure dependence and the poverty-of-the-stimulus (POS) argument; the
FLN/FLB distinction (summary only); the evolutionary account in *Why Only Us*; the thesis
that language is primarily an instrument of thought with externalisation ancillary, and
the evidence from sign languages; the human neuroimaging, electrophysiological and lesion
evidence that brains compute hierarchical constituent structure rather than linear
strings; impossible-language studies in human brains; and the linking problem between
linguistic computation and neural implementation.

Left to other subtopics: the Language of Thought and Marr's levels in general (01); infant
core knowledge (05); how Merge combines core systems (06); animal sequence and recursion
studies, songbird syntax and the comparative side of FLN (07); neural implementation of
variable binding and addressable memory (08); LLMs, impossible languages for machines and
formal vs functional competence (10); mechanistic interpretability (12); the
Pinker–Jackendoff vs Hauser–Chomsky–Fitch debate, Pirahã and recursion, and the
language–thought relation as an internal debate (13). These are cross-referenced, not
researched in depth.

Verification note for the verifier: every DOI below was matched against Crossref, and
abstracts were checked through PubMed or OpenAlex where they exist. Claims marked
`[fidelity: not checked]` rest on the author's knowledge of the full text and still need
checking. Corrections to the seed list: Lidz, Waxman & Freedman (2003) is at *Cognition*
89(3), B65–B73 (PubMed). Crossref gives 295–303, so the two records disagree. Ding et al.
(2016) and Matchin & Hickok (2020) appeared online in the year before their issue year.
*Language in Our Brain* (2017) is by Friederici alone, with a foreword by Chomsky; Crossref
wrongly lists Chomsky as co-author. Zaccarella et al. "Building by syntax" is *Cerebral
Cortex* 27(1), 2017 (online 2015). Smith & Tsimpli (1995) is a monograph. The Epun
experiment itself is reported in Smith, Tsimpli & Ouhalla (1993), *Lingua* 91, which is
added here.

## Key findings

### KQ1. What is Merge, and why does it yield discrete infinity and hierarchy?

**Takeaway.** Merge is a binary set-forming operation, Merge(X, Y) = {X, Y}. It leaves its
inputs unchanged and applies to its own outputs. External Merge combines distinct objects.
Internal Merge re-merges a term of an object and so yields displacement with copies. Linear
order is not part of Merge; it is imposed only at externalisation. Recursive application
gives a discretely infinite set of hierarchically structured expressions. This is a claim
at Marr's computational level about the function computed (competence), not about a
real-time process.

1. Chomsky's early formal work argued that finite-state (Markov) models cannot generate
   English and that phrase-structure and transformational grammars are needed. This put
   hierarchical rather than string-based description at the centre of the theory.
   [Marr:C] [Evidence:formal] [@chomsky1956three; @chomsky1957syntactic]
2. *Aspects* fixed the competence/performance distinction: the grammar characterises the
   knowledge of an idealised speaker-hearer, not the processing algorithm. *Knowledge of
   Language* recast the object of study as I-language, an internal, individual and
   intensional generative procedure, as opposed to E-language, a set of utterances. These
   are computational-level commitments. [Marr:C] [Evidence:theoretical]
   [@chomsky1965aspects; @chomsky1986knowledge]
3. The Minimalist Program reduces phrase-structure building to the single operation Merge.
   [Marr:C] [Evidence:theoretical] [@chomsky1995minimalist]
4. Everaert et al. (2015, Box 1) define Merge as a dyadic operation that "just forms the
   set containing X and Y", with neither modified. Merge is External when X and Y are
   distinct, as in {read, that book}. It is Internal when one is a term of the other, as in
   {which book, John read which book}, and only the structurally most prominent copy is
   pronounced. Internal Merge is the source of displacement. Merge is mapped to the
   conceptual–intentional interface, with an ancillary mapping to the sensory–motor
   interface. [Marr:C] [Evidence:theoretical] [@everaert2015structures]
5. The Strong Minimalist Thesis holds that language is an optimal solution to interface
   conditions. In the "three factors" framework, the properties of an attained I-language
   come from (i) genetic endowment (UG), (ii) experience, and (iii) principles not specific
   to language, such as computational efficiency. Accounting for properties of language
   by third-factor principles is meant to eliminate "some of the technology postulated as
   specific to language" [corrected by verifier]. [Marr:C] [Evidence:theoretical]
   [@chomsky2005three]
6. In *Problems of projection*, labels (projection) are not built into Merge. A labelling
   algorithm based on minimal search assigns labels after Merge. In {H, XP} the head labels
   the set. In {XP, YP} labelling fails unless one phrase moves or the two share a
   prominent feature. Chomsky uses this to derive several movement and EPP-type phenomena.
   [Marr:C] [Evidence:theoretical] [@chomsky2013problems] [fidelity: checked by verifier
   against secondary summaries; full text not read]
7. Later statements restate the Strong Minimalist Thesis around Merge as the sole
   structure-building operation and examine its form, its language-specific conditions and
   its history. Chomsky et al. (2023) is a peer-reviewed Cambridge Element; Chomsky (2021)
   is an invited lecture published in *Gengo Kenkyu*. [Marr:C] [Evidence:theoretical]
   [@chomsky2021minimalism; @chomsky2023merge]
8. Merge-based grammars have been given explicit formalisations. Stabler's Minimalist
   Grammars give a derivational formalism. Collins & Stabler (2016) formalise Merge,
   workspaces and Transfer, comparing token-based (multidominance) and chain-based views
   and proposing a version of Transfer that respects the No-Tampering Condition. Marcolli,
   Chomsky & Berwick (2025) give an algebraic formalisation of the current theory of Merge
   and argue that it is formally coherent. [Marr:C] [Evidence:formal]
   [@stabler1997derivational; @collins2016formalization; @marcolli2025mathematical]
9. "Recursion" in the HCF sense is the mathematical notion of a recursively defined
   (computable) function, as in Gödel and Turing. It is not the presence of
   centre-embedding in outputs, so a language whose attested outputs lack embedding does
   not refute it. [Marr:C] [Evidence:theoretical] [@watumull2014recursion]
10. Huybregts (2019) argues that infinite generation is the null hypothesis for any
    generative procedure. Arguments that an infinitely productive language must evolve
    step by step from a finite proto-language, he claims, confuse performance with
    competence, weak with strong generation, and cardinal with ordinal numbers. In his
    words, "infinite generation cannot be reached with a stepwise approach". [Marr:C]
    [Evidence:formal] [@huybregts2019infinite]

*Inferences.* At Marr's computational level, Merge is the clearest available statement of
"hierarchical compositionality" in the charter's sense: an operation over variables (any
two syntactic objects) that is blind to their content and to linear position. Role–filler
independence follows because the same object can be merged into different positions, and
Internal Merge leaves copies in several of them. None of this specifies an algorithm or a
neural mechanism. The neural evidence below therefore bears on Merge only through linking
hypotheses (KQ7).

*Gaps.* The full text of Chomsky (2021) and of Chomsky et al. (2023) was not read. Their
workspace-based reformulation of Merge (often written MERGE) and its resource
restrictions are therefore not summarised here.

### KQ2. The empirical case for structure dependence and the poverty of the stimulus

**Takeaway.** Grammatical rules refer to hierarchical structure, never to linear position.
Children respect this early, and adult learners prefer structure-based generalisations even
under impoverished input. The POS argument says the data available to children
underdetermine this choice. Every serious challenge has targeted the data premise (is the
evidence really absent?) or the learner premise (can a learner without a hierarchical bias
succeed?). On the learner premise, no non-hierarchical learner has yet generalised
structure-dependently across constructions.

11. Chomsky's classic POS argument for structure dependence runs as follows. Children form
    yes/no questions by fronting the main-clause auxiliary, "Is the man who is tall __
    happy?", and never the linearly first auxiliary. They do so although the decisive
    sentences are rare or absent in their input. The argument is for an innate constraint
    on the form of rules. Chomsky gives this example in many works from *Aspects* onward,
    including *Knowledge of Language* (1986: 7–8), as catalogued by Pullum & Scholz
    (2002). The *Behavioral and Brain Sciences* précis of *Rules and Representations*
    (1980) states the general "argument from poverty of the stimulus" (a rich innate
    endowment, with experience as trigger) but is not among the sources Pullum & Scholz
    list for the auxiliary example. [corrected by verifier] [Marr:C]
    [Evidence:theoretical]
    [@chomsky1965aspects; @chomsky1986knowledge; @pullum2002empirical; @chomsky1980rules]
12. Crain & Nakayama (1987) elicited yes/no questions from thirty children aged 3–5. They
    report that children "unerringly hypothesize structure-dependent rules", and that the
    rules children use are insensitive to the semantic properties of noun phrases.
    [Marr:C] [Evidence:developmental] [@crain1987structure]
13. Ambridge, Rowland & Pine (2008) found that children occasionally produce
    structure-dependence errors. They argued that the pattern of auxiliary-doubling errors
    reflects surface co-occurrence statistics, and concluded that the data do not support
    an innate constraint. This is a challenge (see Challenges). [Marr:A]
    [Evidence:developmental] [@ambridge2008structure]
14. On the data premise, Pullum & Scholz (2002) argued that the putatively absent evidence
    occurs in corpora. Legate & Yang (2002) replied with a quantitative comparison against
    other parameters children learn on known amounts of evidence. Their conclusion: the
    relevant evidence is present but far too rare to be sufficient, so the POS argument
    "stand[s] unchallenged". [Marr:C] [Evidence:computational]
    [@pullum2002empirical; @legate2002empirical]
15. On the learner premise, Reali & Christiansen (2005) claimed that bigram statistics in
    child-directed speech suffice to prefer the correct complex question. Kam et al. (2008)
    replicated the result for that one construction. They then showed that the model's
    success was "highly circumscribed": it failed on related constructions in English and
    Dutch, and its apparent success came from accidental bigram cues. [Marr:A]
    [Evidence:computational] [@reali2005uncovering; @kam2008bigrams]
16. Berwick, Pietroski, Yankama & Chomsky (2011) review three rebuttals and argue that
    none succeeds. Clark & Eyraud's substitutability learner overgenerates even for
    English and Dutch strings. The bigram successes of Reali & Christiansen rest on
    accidental cues such as the frequent *who is* bigram (following Kam et al., 2008).
    Perfors et al.'s Bayesian learner shows at most that hierarchical constituency can be
    inferred, which they argue is orthogonal to whether rules are structure-dependent. The
    core point is that structure dependence concerns which sound–meaning pairings a grammar
    generates (constrained ambiguity), which none of these models addresses. [corrected by
    verifier] [Marr:C] [Evidence:theoretical] [@berwick2011poverty]
17. Everaert et al. (2015) extend the argument beyond auxiliary inversion. Negative
    polarity licensing requires c-command, not linear precedence: "The book I bought did
    not appeal to anybody" is well formed, but "*The book I did not buy appealed to
    anybody" is not, even though *not* linearly precedes *anybody* in both. They conclude
    that "linear order should not enter into the syntactic–semantic computation".
    [Marr:C] [Evidence:theoretical] [@everaert2015structures]
18. Infant evidence: Lidz, Waxman & Freedman (2003) report that 18-month-olds interpret
    anaphoric *one* as substituting for a noun-bar constituent, not a bare noun. Their
    corpus analysis indicated that the input does not contain enough information for
    unaided learning. [Marr:C] [Evidence:developmental] [@lidz2003infants]
19. Adult artificial-language evidence: Culbertson & Adger (2014) exposed learners to
    noun-phrase patterns that were equally consistent with two grammars. One grammar
    preserved English linear order; the other preserved English abstract structure, with
    isomorphic meaning-to-form mapping. Learners "overwhelmingly favor[ed] structural
    similarity over preservation of superficial order". [Marr:C/A]
    [Evidence:behavioural] [@culbertson2014language]
20. Computational analogues of the POS argument support the learner premise. In
    sequence-to-sequence networks, most of the nine sequential recurrent-unit/attention
    combinations generalised question formation by the linear rule, but two (a GRU with
    location-based attention and an SRN with content-based attention) preferred the
    hierarchical rule. Only tree-structured
    models chose the hierarchical generalisation on both question formation and tense
    reinflection, so only they showed a consistent hierarchical bias (McCoy et al., 2020)
    [corrected by verifier]. LSTMs and Transformers trained on about a child's quantity
    of child-directed speech also generalised yes/no questions "more consistent with an incorrect linear
    rule" (Yedetore et al., 2023). Detailed treatment belongs to subtopic 10. [Marr:C]
    [Evidence:computational] [@mccoy2020syntax; @yedetore2023poor] Linking inference: the
    rule adopted on ambiguous data is read as the learner's inductive bias. [Marr:C/A]
21. Acquisition research inside the generative camp now models a three-factor
    interaction. Children use Merge-built hierarchical structures from the earliest stages.
    Developmental trajectories are also sensitive to input quantities, which implies
    inductive learning mechanisms working within UG constraints. [Marr:C/A] [Evidence:review]
    [@yang2017growth]

*Inferences.* The strongest current form of the POS argument concerns the learner, not the
input. Even a learner exposed to realistic child-directed input generalises linearly unless
hierarchy is built into its representations (findings 15, 20). Structure dependence is
therefore a property of the hypothesis space: in the charter's terms, a representational
commitment to constituent structure.

*Gaps.* The Crain & Nakayama elicitation design has been replicated and extended, but no
large multi-site replication was found. Error rates reported by Ambridge et al. (2008)
were not extracted.

### KQ3. Neural tracking of hierarchical constituents: results, challenges, responses

**Takeaway.** Several independent methods find brain responses that scale with
constituent structure and not merely with word position or transition statistics:
parametric fMRI, frequency-tagged MEG/EEG/ECoG/sEEG, intracranial high gamma, and model
comparison of parsers on naturalistic data. The responses localise to a left
frontotemporal network: BA44/BA45 of the IFG and pSTS/pMTG, with the anterior temporal
lobe for meaning composition. Each paradigm faces specific methodological challenges. The
most serious target the frequency-tagging results, where lexical, prosodic and generic
chunking confounds remain partly unresolved. The strongest evidence comes from studies
that pit hierarchical against sequential models on the same data (findings 25, 27, 33,
37).

22. Pallier, Devauchelle & Dehaene (2011) presented 12-word visual streams made of
    constituents of varying size. Activation increased parametrically with constituent
    size in a left-hemisphere network. In the IFG and posterior temporal regions the
    effect survived replacement of content words by pseudowords (jabberwocky), suggesting
    abstract syntactic frames built from function words and morphology. The temporal pole,
    aSTS and TPJ showed the effect only with real words (semantic constituents). [Marr:I]
    [Evidence:neuroimaging] [@pallier2011cortical]
23. Ding, Melloni, Zhang, Tian & Poeppel (2016) used MEG and ECoG. Monosyllabic words
    were presented isochronously so that syllable, phrase and sentence rates differed
    (about 4, 2 and 1 Hz). Cortical activity concurrently tracked words, phrases and
    sentences. The higher-level tracking was dissociated from acoustic cues and from word
    predictability, and appeared only when listeners knew the language. [Marr:I]
    [Evidence:neurophysiological] [@ding2016cortical]
24. The frequency-tagging effect has been reproduced with EEG (Ding et al., 2017a), and
    with MEG source imaging, where phrase- or sentence-rate responses selectively
    recruited the left ATL and left IFG (Sheng et al., 2019). Most recently it was mapped
    with sEEG in 20 patients: superior temporal and inferior frontal sites built phrasal
    and sentential levels, and Heschl's gyrus tracked syllables (Lu et al., 2026). [Marr:I]
    [Evidence:neurophysiological]
    [@ding2017characterizing; @sheng2019cortical; @lu2026intracranial]
25. Nelson et al. (2017) recorded intracranially while patients read sentences and word
    lists. In superior temporal and inferior frontal sites, high-gamma power increased
    with each successive word and "decreased suddenly whenever words could be merged into
    a phrase". Each word or multiword phrase added a similar amount of activity, "evidence
    for a merge operation that applies equally to linguistic objects of arbitrary
    complexity". Phrase-structure models beat transition-probability models at most sites
    except pMTG, and the data fit a bottom-up or left-corner parser. [Marr:A/I; the link
    is model comparison of parser node-count predictors against site-wise activity]
    [Evidence:neurophysiological] [@nelson2017neurophysiological]
26. Fedorenko et al. (2016, ECoG) found that gamma power rises monotonically across a
    sentence. The rise is reduced for jabberwocky and for word lists and absent for
    nonword lists, despite the higher memory demand of the lists. This rules out generic
    working-memory and load accounts and implicates compositional processing. [Marr:I]
    [Evidence:neurophysiological] [@fedorenko2016neural]
27. With naturalistic stimuli, hierarchical-grammar complexity metrics predicted fMRI time
    courses in left temporal regions beyond Markov-chain (linear) metrics (Brennan et al.,
    2016). In MEG delta-band activity to Dutch stories, node counts from a top-down parser
    fitted left frontal and temporal regions best (Coopmans et al., 2025). In
    fMRI of naturalistic speaking and listening, comprehension was better fitted by a
    bottom-up parser and production by a top-down parser (Giglio et al., 2024). [Marr:A]
    [Evidence:neuroimaging]
    [@brennan2016abstract; @coopmans2025language; @giglio2024diverging]
28. A combined MEG/EEG study pitted hierarchical against sequential (local, word-by-word)
    computations in the same sentences and found "a large dominance of hierarchical
    processing" (Zacharopoulos et al., 2026). An EEG decoding study found that the
    syntactic category of a phrasal head (the verb) is reactivated at a verb-phrase
    boundary, about 600 ms after the boundary word. The effect was not explained by
    conceptual association or predictability (Zhao et al., 2025). [Marr:A/I]
    [Evidence:neurophysiological] [@zacharopoulos2026disentangling; @zhao2025decoding]
29. Minimal-phrase studies from the Friederici group compared two-word phrases with word
    lists. The syntactic phrases selectively activated the ventral-anterior part of the
    left pars opercularis (BA44), consistently across individuals, whereas the adjacent
    frontal operculum/anterior insula responded equally to both (Zaccarella & Friederici,
    2015). In a second study, prepositional phrases and sentences activated BA44 and a
    smaller pSTS region (Zaccarella et al., 2017a). [Marr:I] [Evidence:neuroimaging]
    [@zaccarella2015merge; @zaccarella2017building]
30. An ALE meta-analysis of syntax-versus-word-list studies found that, once confounding
    activity was removed, convergence for Merge held only in left BA44 and the inferior
    pSTS/STG (BA22). Tractography linked the two regions (Zaccarella et al., 2017b).
    [Marr:I] [Evidence:review] [@zaccarella2017reviewing]
31. Converging Leipzig evidence: violations of a hierarchical (phrase-structure)
    artificial grammar additionally engaged BA44, whereas the frontal operculum responded
    to violations of both that grammar and a local-transition (finite-state) grammar
    (Friederici et al., 2006) [corrected by verifier]. Left pars opercularis activity rose with hierarchical
    centre-embedding independently of dependency-distance memory load (Makuuchi et al.,
    2009). BA44 tracked structure as semantic information was removed, while BA45 tracked
    semantics (Goucha & Friederici, 2015). [Marr:I] [Evidence:neuroimaging]
    [@friederici2006brain; @makuuchi2009segregating; @goucha2015language]
    [fidelity: Goucha result checked against the full PubMed abstract by verifier]
32. Friederici's synthesis (2017a) proposes that BA44 and the arcuate fasciculus, the
    dorsal pathway to posterior temporal cortex, "are those brain structures that have
    evolved to subserve the human capacity to process syntax", building on the
    minimal-phrase localisation of Merge in BA44 (finding 29). The phrase "core syntax
    network" could not be confirmed in the book's published summaries [corrected by
    verifier]. Friederici et al. (2017) describe language as "a biologically
    determined computational cognitive mechanism that yields an unbounded array of
    hierarchically structured expressions" implemented in IFG–STC networks.
    [Marr:I] [Evidence:review] [@friederici2017languagea; @friederici2017languageb]
33. Matchin & Hickok (2020) propose a competing architecture. The pMTG houses
    "hierarchical lexical-syntactic" structure for both comprehension and production. The
    posterior IFG transforms these hierarchies "into morpho-syntactic sequences, primarily
    tied to production". [Marr:A/I] [Evidence:review] [@matchin2020cortical]
34. Intracranial evidence favours an early posterior-temporal locus for composition. In
    pSTS, closely neighbouring sites responded either to lexicality or to phrase structure,
    not both. Phrase composition effects arose at 210–300 ms, and pars triangularis and
    the temporal pole encoded anticipation of composition (Murphy et al., 2022).
    Phrase composition and agreement violations both raised high gamma first in
    pMTG/pSTS (about 300 ms) and then in IFC (about 500 ms) (Murphy et al., 2024a).
    [Marr:I] [Evidence:neurophysiological] [@murphy2022minimal; @murphy2024multiple]
35. High-density ECoG of Chinese sentences found distinct spatiotemporal patterns for
    syntactic and semantic processing in the left IFG, with syntax possibly earlier. The
    authors argue this supports syntax being implemented independently of semantics, and
    they present it as countering claims that Chinese syntax is processed "under the
    semantic umbrella" (Zhu et al., 2022). [Marr:I] [Evidence:neurophysiological]
    [@zhu2022distinct]
36. Two lines of composition research point the same way. Meaning composition in minimal
    phrases engages the left ATL early and the ventromedial prefrontal cortex later, and
    these regions "appear to compute meaning, not syntactic structure" (Pylkkänen, 2019).
    Separately, neighbouring sub-regions of left mid-superior temporal cortex carry
    information about the current agent and patient, and the authors suggest that they
    "may function like topographically defined data registers" (Frankland & Greene, 2015;
    role–filler binding, see subtopic 08). [corrected by verifier] [Marr:A/I]
    [Evidence:neuroimaging] [@pylkkanen2019neural; @frankland2015architecture]
37. In the frequency-tagging controversy, several studies test lexical against
    hierarchical accounts directly. Reversing words within phrases ("sheep white grass
    eat") preserves lexical regularities but abolished delta synchronisation (Lo et al.,
    2022). Paired semantically related words that a word2vec model predicted would match
    sentences produced a weaker 1 Hz response than sentences in a word-level task (Lu et
    al., 2023). Lo et al. conclude that the synchrony reflects hierarchical structure, not
    lexical regularity. Lu et al. conclude that it tracks multi-word chunks built by
    syntactic or task-related rules, with semantic relatedness contributing only in a
    minor way. [corrected by verifier] [Marr:I] [Evidence:neurophysiological]
    [@lo2022hierarchy; @lu2023deltaband]
38. Lesion and atrophy evidence: in primary progressive aphasia, damage to dorsal tracts
    (SLF/arcuate) predicted deficits in syntactic comprehension and production, whereas
    damage to ventral tracts did not (Wilson et al., 2011). In stroke lesion-symptom
    mapping, paragrammatic production deficits were associated with receptive syntactic
    deficits, but agrammatic deficits were not (Matchin et al., 2023). This weakens the
    classic "overarching agrammatism" link between Broca's area and core syntax.
    [Marr:I] [Evidence:lesion] [@wilson2011syntactic; @matchin2023grammatical]
39. Ontogeny and phylogeny of the substrate: at 2 days of age the language network is
    active bilaterally, but its intrahemispheric connectivity is immature (Perani et al.,
    2011). The BA44–pSTC dorsal pathway matures late and is linked to the development of
    complex syntax (Skeide & Friederici, 2016). The arcuate fasciculus shows expanded
    temporal projections in humans compared with chimpanzees and macaques (Rilling et al.,
    2008; comparative detail in subtopic 07). [Marr:I] [Evidence:neuroimaging]
    [@perani2011neural; @skeide2016ontogeny; @rilling2008evolution]
    [fidelity: Skeide & Friederici checked by verifier against the abstract only, which
    reports late-maturing structural connectivity of left inferior frontal cortex and
    complex grammar not mastered before about age 7; the BA44–pSTC pathway detail was not
    confirmed]
40. Dehaene et al. (2015) distinguish five levels of sequence coding: transition
    probabilities and timing, chunking, ordinal knowledge, algebraic patterns, and nested
    trees. They argue that tree structures "require a specific recursive neural code, as
    yet unidentified by electrophysiology, possibly unique to humans". [Marr:A/I]
    [Evidence:review] [@dehaene2015neural]

*Inferences.* The evidence is strongest at the algorithmic level. Parsers that build trees
predict neural activity better than sequential predictors (25, 27, 28). At the
implementational level, the field agrees on a left IFG–pSTS/pMTG network but disagrees on
which node builds structure (BA44 vs pMTG; findings 29–34). The intracranial "mosaic" in
pSTS (34) suggests that fMRI non-selectivity (see Challenges) may partly reflect spatial
resolution, the granularity-mismatch problem of KQ7. This is an inference, not the
authors' own claim.

*Gaps.* No direct replication of Nelson et al. (2017) with the same design was found.
A 2026 bioRxiv preprint reporting structure- rather than lexically-driven low-frequency
synchrony (Martorell et al.) and a 2026 preprint on joint coding of structure and
probability in high gamma (Slaats et al.) were seen only as titles or abstracts and are not
used.

### KQ4. Impossible languages in human brains

**Takeaway.** Languages built on rules that real languages never use (rules stated over
linear position or word counts) are learnable, but not like natural languages. They do not
recruit Broca's area in the way possible rules do, and in Christopher's case
structure-independent rules defeated even a gifted language learner. The neuroimaging
evidence is implementational: it shows a correlate of the distinction. The savant
evidence is behavioural and bears on modularity at the computational and algorithmic
levels.

41. Tettamanti et al. (2002) taught 14 adults novel rules. Grammatical rules were based on
    hierarchical relations; nongrammatical rules placed a word at a fixed position
    (rigid-distance rules, never found in natural languages). Grammatical rules
    selectively activated a left network including Broca's area. Higher proficiency
    raised Broca's activation for grammatical rules only. [Marr:I] [Evidence:neuroimaging]
    [@tettamanti2002neural; @tettamanti2009syntax]
42. Musso et al. (2003) ran two fMRI studies in which German speakers learned "real" rules
    of Italian or Japanese and "unreal" rules built from the same lexicon but violating
    UG. "Increase of activation over time in Broca's area was specific for 'real' language
    acquisition only, independent of the kind of language." A News and Views commentary
    summarised the result as Broca's area tracking acquisition of rules consistent with
    real languages but not of comparable inconsistent rules. [Marr:I]
    [Evidence:neuroimaging] [@musso2003broca; @marcus2003brocas]
    [fidelity: the specific "unreal" rules (e.g., fixed word-position rules) not checked against full text]
43. Tettamanti et al. (2009) extended the contrast to a visuo-spatial "syntax". Acquiring
    non-rigid (structure-based) rules activated left BA44 in both the language and the
    visuo-spatial domain; rigid rules did not. They conclude that "one single 'grammar
    without words' serves different higher cognitive functions". [Marr:I]
    [Evidence:neuroimaging] [@tettamanti2009syntax]
44. Smith, Tsimpli & Ouhalla (1993) taught the polyglot savant Christopher, who has
    impaired general ("central") cognition, and four controls the invented language Epun.
    Epun mixed possible constructions, structure-dependent but linguistically impossible
    ones, and structure-independent ones. The latter included an emphatic suffix attached
    to "the third orthographic word" of the clause. Results: "Structure-independent
    operations proved impossible for everyone". Structure-dependent but impossible
    operations "were within the abilities of the control group but proved beyond
    Christopher in the initial stages". Possible operations were learned by all. The
    authors attribute the controls' success on structure-dependent impossible rules to
    central-system problem solving that Christopher lacks. [Marr:C/A]
    [Evidence:behavioural] [@smith1993learning; @smith1995mind]
45. Correction to a common retelling: the controls did **not** solve the word-counting
    (structure-independent) rule by puzzle solving. They "all admitted to being baffled" by
    it. What the controls solved by general intelligence were the structure-dependent but
    UG-violating rules. [Marr:C/A] [Evidence:behavioural] [@smith1993learning]
46. Moro (2016) synthesises the programme. The boundaries of possible human languages are
    neurobiologically real, and Broca's area responds selectively to hierarchical,
    non-linear rules. Moro, Greco & Cappa (2023) argue that, because LLMs have no
    counterpart to impossible languages, they are unsuitable models of the human language
    faculty. The machine side, including Kallini et al. (2024) and Kallini & Potts (2026),
    belongs to subtopic 10. [Marr:C/I] [Evidence:review]
    [@moro2016impossible; @moro2023large; @kallini2024mission; @kallini2026language]

*Inferences.* The impossible-language data show a dissociation in *how* rule types are
acquired and implemented. Linear rules are acquired more slowly or by general problem
solving and do not engage BA44 the way hierarchical rules do. That fits a computational
hypothesis space restricted to structure-dependent rules, with linear "rules" handled
outside the language faculty. Tettamanti et al. (2009) cut both ways. BA44 is selective for
hierarchical rules, but not for language. This supports the HCF suggestion that the core
computation may be domain-general in use while still human-specific (cross-ref 06, 13).

*Gaps.* Neither fMRI study has been directly replicated with the same rules. Both are
small (Tettamanti n = 14). Group sizes and exact rule inventories for Musso et al. were
not extracted.

### KQ5. FLN/FLB (summary only; debate in subtopic 13)

47. Hauser, Chomsky & Fitch (2002) distinguish the faculty of language in the broad sense
    (FLB) from the narrow sense (FLN). FLB comprises a sensory-motor system, a
    conceptual-intentional system, and computational mechanisms for recursion. FLN is
    hypothesised to include "only recursion" and the mappings to the interfaces, and to be
    the only uniquely human component. FLN "may have evolved for reasons other than
    language". Comparative work should therefore look for such computations in number,
    navigation and social relations. [Marr:C] [Evidence:theoretical] [@hauser2002faculty]
48. Pinker & Jackendoff (2005) challenged the hypothesis, and Fitch, Hauser & Chomsky
    (2005) replied with clarifications. The exchange, Pirahã (Everett, 2005; Nevins et al.,
    2009; Futrell et al., 2016) and the recursion-as-embedding confusion
    (Watumull et al., 2014) are treated in subtopic 13. [Marr:C] [Evidence:theoretical]
    [@pinker2005faculty; @fitch2005evolution; @everett2005cultural; @nevins2009piraha;
    @futrell2016corpus; @watumull2014recursion]

### KQ6. Language as an instrument of thought; externalisation secondary; sign languages

**Takeaway.** The biolinguistic argument is an asymmetry argument. The mapping to meaning
is hierarchical and blind to order, while order exists only for externalisation. Where
computational efficiency and communicative efficiency conflict, efficient computation wins.
Modality independence (sign languages processed by the same left-hemisphere network,
including Broca's area) supports the claim that the core system is not tied to speech.
The strongest counter-evidence is the dissociation of the fMRI-defined "language network"
from reasoning in neuroimaging and aphasia.

49. Everaert et al. (2015) state the asymmetry argument. Structure dependence "only makes
    sense if solutions that rely on linear order are not available to the system that
    computes the mapping to the conceptual–intentional system". Hence "using language for
    communicative purposes can only be a secondary property, making externalization (e.g.,
    as speech or sign) an ancillary process". Their example: "How many mechanics did they
    ask if fixed the cars?" is blocked although it expresses "a perfectly fine thought".
    "Communicative efficiency is sacrificed for the sake of internal computational
    efficiency", and cases running the other way "seem impossible to find". [Marr:C]
    [Evidence:theoretical] [@everaert2015structures]
50. Berwick & Chomsky (2016) and Chomsky (2017) develop the same architecture. A Merge-based
    generative procedure maps to thought. Externalisation to a sensory-motor modality is a
    later, variable and partly external process, which explains why languages differ
    mainly in externalisation. Asoulin (2016) assembles comparative, neuropathological,
    developmental and neuroscientific arguments for the "language as an instrument of
    thought" hypothesis. [Marr:C] [Evidence:theoretical]
    [@berwick2016why; @chomsky2017language; @asoulin2016language]
51. Modality independence, lesion evidence: 23 deaf signers with unilateral lesions showed
    the same left-hemisphere dominance for sign language as for speech. Sign-language
    production dissociated from production of non-linguistic gestures (Hickok et al.,
    1996). [Marr:I] [Evidence:lesion] [@hickok1996neurobiology]
52. Modality independence, imaging: deaf signers activated left inferior frontal cortex
    when producing signs and the planum temporale when viewing signs (Petitto et al.,
    2000). An ALE meta-analysis of 23 studies (316 signers) found sign comprehension
    strongly left-lateralised in Broca's area. The sign-specific voxels there are also
    engaged by spoken and written language, "a supramodal hub in Broca's area which
    computes linguistic information independent of speech" (Trettenbrein et al., 2021). In
    ASL, syntactic complexity engaged left aSTS and pSTS, so their combinatorial processing
    is supramodal (Matchin et al., 2022). [Marr:I] [Evidence:neuroimaging]
    [@petitto2000speechlike; @trettenbrein2021functional; @matchin2022cortical]
53. Emergent sign languages: the first cohorts of Nicaraguan Sign Language analysed events
    into elements and sequenced them "into hierarchically structured expressions according
    to principles not observed in gestures accompanying speech" (Senghas et al., 2004).
    Al-Sayyid Bedouin Sign Language developed systematic word order within one generation
    (Sandler et al., 2005). [Marr:C/A] [Evidence:developmental]
    [@senghas2004children; @sandler2005emergence]
54. Huybregts (2017) argues for a time gap between the capacity and its externalisation.
    All descendant human populations have language, but behavioural modernity appears after
    the population splits. In his reading, the restriction of click phonemes to Khoisan
    groups suggests that internal language preceded the split and externalisation
    followed it. [Marr:C] [Evidence:theoretical] [@huybregts2017phonemic]
55. Challenge: Fedorenko & Varley (2016) and Fedorenko, Piantadosi & Gibson (2024) review
    a double dissociation between the language network and thought. Arithmetic, logic,
    theory of mind and other reasoning are spared in severe aphasia and do not engage
    language regions. Fedorenko & Varley (2016) conclude that many aspects of thought
    "engage distinct brain regions from, and do not depend on, language". Only the 2024
    paper goes further: language is "primarily a tool for communication" that "reflects,
    rather than gives rise to" human cognitive sophistication. [corrected by verifier]
    [Marr:I] [Evidence:review] [@fedorenko2016language; @fedorenko2024language]
56. Key primary data for the challenge: three men with large left perisylvian lesions and
    severe agrammatism retained all basic calculation, including "problems involving
    recursiveness and structure-dependent operations (for example, in generating solutions
    to bracket equations)" (Varley et al., 2005). Logical inference recruited regions
    outside perisylvian language cortex (Monti et al., 2009). A 2026 study found the
    language network not engaged during logical reasoning and intact logic performance in
    severe aphasia (Kean et al., 2026). [Marr:I] [Evidence:lesion]
    [@varley2005agrammatic; @monti2009boundaries; @kean2026evidence]
57. Responses: Watumull (2024) argues that language is not "for" anything. It creates
    thoughts "primarily for communicating with oneself", so evidence about communicative
    use does not bear on its internal function. A further response, inferred here from
    the generative distinction rather than stated in any one paper, is that Chomsky's
    claim concerns the Merge-based generative procedure, not the fMRI-localised
    perisylvian network. On this reading, recursive structure preserved in agrammatic
    calculation (finding 56) fits a domain-general generative capacity (Hauser &
    Watumull, 2017) better than a communication-only view. It also concedes that this
    capacity is not exclusively linguistic, which is the substance of the internal
    debate in subtopic 13. [Marr:C] [Evidence:theoretical]
    [@watumull2024language; @hauser2017universal]

### KQ7. Linking linguistic computation to neural implementation

**Takeaway.** Poeppel & Embick identify two obstacles, granularity mismatch and
ontological incommensurability, and a hierarchy of linking ambitions: correlational,
integrated and explanatory. By that standard nearly all of the evidence above is
correlational. A few studies are "integrated", using neural data to choose among
algorithmic parsers that build the same structure. None is explanatory. There is also a
category problem: Merge is a competence-level operation without temporal properties,
whereas the neural signatures index real-time parsing operations.

58. Poeppel & Embick (2005) name two problems. The *granularity mismatch problem*:
    linguistics and neuroscience carve their domains at different grains. The *ontological
    incommensurability problem*: linguistic primitives (features, Merge, phrases) and
    neural primitives (neurons, oscillations, columns) may not map onto each other at all
    under current "parts lists". [Marr:C/I] [Evidence:theoretical]
    [@poeppel2005defining; @poeppel2012maps]
59. Embick & Poeppel (2015) distinguish three linking modes. In a *correlational* link,
    neural computation correlates with the computational-representational (CR) theory. In
    an *integrated* link, neural data decide among CR theories. In an *explanatory* link,
    neurobiological properties explain why the CR theory is as it is. They ask to what
    extent neural circuits could be specialised for particular computations. [Marr:C/A/I]
    [Evidence:theoretical] [@embick2015towards]
60. Syntax is atemporal in the competence theory, so it must be given a temporal spell-out
    for processing. Coopmans et al. (2025) test three parsers that "build exactly the same
    structure but differ in when syntactic information is added". This is an integrated
    link at the algorithmic level; it does not adjudicate between theories of Merge.
    [Marr:A] [Evidence:neurophysiological] [@coopmans2025language]
61. Candidate mechanisms bridging the levels:
    - **Oscillatory chunking and multiscale integration.** Kazanina & Tavano (2023) argue
      against the view that oscillations build syntactic structure by chunking the input
      into phrases: phrase durations are not regular, and linear chunking misses
      hierarchical structure. They see more promise in oscillations for integration,
      which relate elements by hierarchical principles (as in DORA and VS-BIND), while
      noting the limits of current models. [corrected by verifier]
    - **DORA-style symbolic-connectionist binding in time.** Martin & Doumas (2017) report
      that such a model produces cortical-tracking signatures of hierarchy (see subtopic
      08). [fidelity: checked by verifier against the abstract]
    - **ROSE.** Murphy (2024b) codes Representations at the single-unit and ensemble
      level, Operations in high-gamma activity, and Structures in low-frequency
      synchronisation and cross-frequency coupling. Encoding uses distinct forms of
      low-frequency and phase-amplitude coupling (delta–theta via pSTS–IFG, theta–gamma
      via IFG to conceptual hubs). Frontotemporal travelling oscillations connect
      Structures to Encoding rather than implementing Encoding. [corrected by verifier]

    [Marr:A/I] [Evidence:theoretical]
    [@kazanina2023neurala; @martin2017mechanism; @murphy2024rose]
62. Content-sensitivity of oscillations: delta-band mutual information was highest for
    natural Dutch sentences, compared with jabberwocky, word lists and acoustic controls.
    The authors read this as linguistic structure and meaning organising oscillations
    beyond stimulus rhythm (Kaufeld et al., 2020). [Marr:I] [Evidence:neurophysiological]
    [@kaufeld2020linguistic]

*Inferences.* Nelson et al.'s "merge" signature (finding 25) is a parser's reduce step,
not Chomsky's Merge. Calling both "Merge" invites a level confusion: the parser is an
algorithm that computes the structures the grammar defines. The best current evidence
therefore supports this thesis: human comprehension uses an algorithm that builds
hierarchical constituents incrementally, and its node operations have
implementational correlates in left IFG and pSTS/pMTG. Whether these regions implement
Merge itself, or memory and control for a parser, is not settled (see Internal debates).

### Evolution (from the objective: *Why Only Us*)

63. Berwick, Friederici, Chomsky & Bolhuis (2013) argue that the unity of human language
    comes from a "shared, species-specific computational ability" with identifiable brain
    correlates, "fixed since the origin of language approximately 100 thousand years
    ago". Songbirds share vocal imitation learning but not language. [Marr:C/I]
    [Evidence:review] [@berwick2013evolution]
64. Bolhuis, Tattersall, Chomsky & Berwick (2014) argue that the faculty "is likely to have
    emerged quite recently", "some 70,000–100,000 years ago", and "does not seem to have
    undergone modification since then" [corrected by verifier]. Its core is "a single
    repeatable operation that takes exactly two syntactic elements a and b and assembles
    them to form the set {a, b}". Berwick & Chomsky (2016) argue that so minimal an
    operation could arise by a small neural change and then be recruited for
    externalisation. [Marr:C]
    [Evidence:theoretical] [@bolhuis2014language; @berwick2016why; @chomsky2010simple]
65. Hauser et al. (2014) argue that the evidence base is poor. Animal studies offer
    "virtually no relevant parallels", fossils and archaeology do not reveal computations,
    genetics is far from connecting genes to linguistic processes, and models rest on
    untested assumptions. [Marr:C] [Evidence:review] [@hauser2014mystery]

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------|------|--------|
| crain1987structure | Elicited production of yes/no questions | 30 English-speaking children, 3–5 y | Complex subjects with relative clauses; structure-dependent vs linear auxiliary fronting | No structure-independent errors; rules blind to NP semantics | Rules are stated over constituents, not strings | C | contested (Ambridge et al. 2008 occasional errors) |
| lidz2003infants | Preferential looking plus corpus analysis | 18-month-olds, English | Anaphoric *one*: N-bar vs N reading | Infants pick the N-bar (constituent) reading; input insufficient | Early constituent-based reference | C | contested (Regier & Gahl 2004; response Pearl & Lidz 2009) |
| culbertson2014language | Artificial-language learning, poverty of input | English-speaking adults | Patterns ambiguous between order-preserving and structure-preserving grammars | Learners favour structural over surface-order similarity | Bias for isomorphic hierarchical meaning-to-form mapping | C/A | single study |
| smith1993learning | Controlled-input L2 learning of invented Epun | Polyglot savant (n = 1) and 4 controls | Possible, structure-dependent-impossible and structure-independent rules | Structure-independent rules defeated all; controls but not Christopher solved structure-dependent impossible rules | Language faculty restricts hypotheses to structure-dependent rules; central systems can compensate only partly | C/A | single study |
| tettamanti2002neural | fMRI rule learning | 14 adults (Italian) | Hierarchical (grammatical) vs rigid-position (nongrammatical) rules | Broca's area selective for grammatical rules; proficiency effect | Neural correlate of the possible/impossible boundary | I | single study (convergent with Musso 2003) |
| musso2003broca | fMRI rule learning over time | German adults | "Real" Italian or Japanese rules vs "unreal" UG-violating rules, same lexicon | Broca's activation rises over time for real rules only | Biological constraint on learnable rules has a neural correlate | I | single study (convergent with Tettamanti 2002) |
| tettamanti2009syntax | fMRI rule learning, non-linguistic | 16 Italian adults | Rigid vs non-rigid visuo-spatial "syntax" | BA44 for non-rigid rules in both domains | Hierarchical rule computation in BA44 is cross-domain | I | single study |
| pallier2011cortical | Parametric fMRI, constituent size | French adults | Constituents of 1–12 words in 12-item streams; real words vs jabberwocky | Parametric increase with constituent size; IFG and pSTS also for jabberwocky | Brain encodes nested constituents; abstract frames from function words | I | contested (interpretation; Matchin et al. 2017) |
| ding2016cortical | Frequency tagging, MEG and ECoG | Chinese and English listeners | Isochronous syllables; phrase and sentence rates; known vs unknown language | Peaks at phrase and sentence rates only for comprehended language; independent of acoustics and transition probability | Endogenous construction of multi-level constituents | I | contested (replicated, interpretation disputed) |
| nelson2017neurophysiological | Intracranial high gamma | 12 epilepsy patients, English or French (native language) [corrected by verifier] | Word-by-word sentences vs lists; node counts from phrase-structure parsers vs transition probabilities | Activity builds with words and drops at phrase closure; bottom-up/left-corner parser fits best | Incremental merge-like reductions in a parser; constituents of any size cost the same | A/I | single study |
| fedorenko2016neural | ECoG | Epilepsy patients, English | Sentences vs word lists vs jabberwocky vs nonword lists | Full monotonic gamma build-up only for sentences; reduced for jabberwocky and word lists, absent for nonword lists [corrected by verifier] | Compositional build-up, not working-memory load | I | single study |
| zaccarella2015merge | fMRI, minimal phrase vs list | German adults | Two-word phrases vs word lists | Ventral-anterior BA44 selective; FOP/aINS not | Proposed locus of Merge | I | contested (Matchin et al. 2017; Wu et al. 2019 BA45 in Chinese) |
| makuuchi2009segregating | fMRI factorial | German adults | Centre-embedding vs dependency distance | BA44 for hierarchy; separate region for memory load | Hierarchy is dissociable from working memory | I | single study |
| murphy2022minimal | Intracranial (sEEG/ECoG) | 19 patients, English | Adjective-noun vs pseudoword pairs | pSTS mosaic of lexical vs phrase-structure sites; composition at 210–300 ms | Posterior temporal hub for minimal composition | I | single study (convergent with Murphy et al. 2024a) |
| coopmans2025language | MEG, naturalistic stories, temporal response functions | Dutch listeners | Top-down vs bottom-up vs left-corner node counts | Top-down node counts best | Neural data choose among algorithms for the same structure | A | contested (differs from English and production results) |
| lo2022hierarchy | EEG frequency tagging | 31 Mandarin speakers | Well-formed vs within-phrase-reversed word sequences | Delta synchrony only for well-formed | Tracking depends on hierarchy, not lexical regularity | I | single study |
| kalenkovich2022frequency | Registered-report MEG frequency tagging | Russian listeners | Same words, one affix changes structure | No difference between structures | Challenges structure-based reading of Ding et al. | I | contested |
| zhu2022distinct | High-density ECoG | Chinese-speaking patients | Syntactic vs semantic manipulations | Distinct spatiotemporal IFG patterns; syntax possibly earlier | Syntax implemented independently of semantics | I | single study |
| hickok1996neurobiology | Lesion study | 23 deaf signers with unilateral lesions | Left vs right lesions; sign vs gesture | Left-hemisphere dominance for sign language; gesture dissociates | Language lateralisation is not speech-specific | I | replicated (Trettenbrein et al. 2021 meta-analysis) |
| trettenbrein2021functional | ALE meta-analysis | 23 studies, 316 deaf signers | Sign comprehension | Left Broca's area hub shared with spoken and written language | Supramodal syntax hub | I | replicated (meta-analysis) |
| senghas2004children | Cohort comparison of emerging sign language | Deaf Nicaraguan signers vs Spanish-speaking gesturers | Segmentation and combination of motion events | Children impose discrete, hierarchically combined units absent from co-speech gesture | Discrete combinatorial structure created by learners | C/A | single study |
| varley2005agrammatic | Neuropsychological case series | 3 men with severe agrammatism | Calculation, including bracket equations | Intact calculation, including recursive and structure-dependent operations | Recursive structure in mathematics survives loss of grammar | I | single study (small n) |
| wilson2011syntactic | DTI and fMRI in primary progressive aphasia | PPA patients | Dorsal vs ventral tract damage | Dorsal tract damage predicts syntactic deficits | White-matter basis of syntax | I | single study |
| mccoy2020syntax / yedetore2023poor | Neural-network generalisation tests | Sequence models (computational) | Training data ambiguous between linear and hierarchical rules; child-directed input | Only tree-structured models generalise hierarchically on both tasks (two sequential models do so on question formation alone); CHILDES-trained LSTMs and Transformers generalise linearly [corrected by verifier] | Computational POS: hierarchy must be in the representation | C/A | replicated across architectures (cross-ref 10) |

## Challenges and responses

**C1. Structure dependence learnable from the input.**
- *Challenge.* The relevant evidence exists (Pullum & Scholz, 2002). Bigram statistics
  favour correct auxiliary fronting (Reali & Christiansen, 2005). Children make occasional
  structure-dependence errors that track input co-occurrences (Ambridge et al., 2008).
  Proposed UG constraints do not simplify learning (Ambridge et al., 2014).
  [@pullum2002empirical; @reali2005uncovering; @ambridge2008structure; @ambridge2014child]
- *Response.* The evidence is too rare to suffice (Legate & Yang, 2002). The bigram model
  succeeds only for one construction (Kam et al., 2008). String-based learners fail
  even on the strings, inferring hierarchical constituency does not by itself yield
  structure-dependent rules, and none of the models addresses the form–meaning pairing
  (Berwick et al., 2011) [corrected by verifier]. Sequence models trained on child-like
  input generalise linearly (Yedetore et al., 2023). Note: Ambridge et al. report that children do not produce the
  canonical structure-independent error systematically; their argument concerns the
  source of the constraint, not its existence.
  [@legate2002empirical; @kam2008bigrams; @berwick2011poverty; @yedetore2023poor]
- *An ideal-learner challenge.* Perfors et al. (2011) argue that a learner comparing
  grammars can select a hierarchical grammar from child-directed speech, so that the
  hierarchical bias need not be innately specified as part of the language faculty. Its
  inference framing is out of scope (charter §4.1). Its representational premise is that
  hierarchical grammars are already in the hypothesis space. Berwick et al. (2011) reply
  that inferring hierarchical constituency leaves the POS question untouched: structure
  dependence of rules is orthogonal to hierarchy, the step from one to the other assumes
  a contingent and presumably language-specific constraint on "reasonable" grammars, and
  the model does not address constrained ambiguity. [corrected by verifier]
  [@perfors2011learnability; @berwick2011poverty]
- *Anaphoric* one. Regier & Gahl (2004) proposed that the N-bar reading can be learned
  from missing evidence. Pearl & Lidz (2009) responded that success requires domain-specific
  restrictions on which data the learner uses.
  [@regier2004learning; @pearl2009domaingeneral] [fidelity: checked by verifier against
  abstracts]

**C2. Language use is mostly sequential, not hierarchical.**
- *Challenge.* Frank, Bod & Christiansen (2012) argue that sequential structure has
  "considerable explanatory power" and that hierarchical processing is often not involved.
  Christiansen & Chater (2015) argue that recursion "emerges gradually by piggybacking on
  domain-general sequence learning abilities".
  [@frank2012hierarchical; @christiansen2015language]
- *Response.* Everaert et al. (2015) argue that structure dependence, NPI licensing and
  constrained ambiguity cannot be stated over strings. "Approximating observational
  phenomena is very different from formulating an explanatory account", and
  "structural properties of phrases ... cannot be reduced to linear properties of
  strings". Neural evidence favours hierarchical over sequential predictors when both are
  modelled: Nelson et al. (2017) and Zacharopoulos et al. (2026) found hierarchical
  processing dominant. Brennan et al. (2016) found that hierarchical metrics independently
  predicted left temporal activity, although linear (Markov) effects were widespread
  across the language network, including the IFG. [corrected by verifier] Huybregts (2019) answers the gradualist
  evolutionary argument: infinite generation "cannot be reached with a stepwise approach".
  Watumull et al. (2014) do not discuss evolution; they argue that recursion is a property
  of the generative procedure, not of embedded outputs, and that it "cannot be learned
  even in principle". [corrected by verifier]
  [@everaert2015structures; @nelson2017neurophysiological; @brennan2016abstract;
  @zacharopoulos2026disentangling; @watumull2014recursion; @huybregts2019infinite]

**C3. Frequency-tagging peaks are not syntactic.**
- *Challenge.* A word-level vector model reproduces Ding et al.'s spectra without
  combining words (Frank & Yang, 2018). A registered MEG study in Russian found no
  difference between sentences differing in structure by one affix: "peaks ... may stem
  from non-syntactic factors" (Kalenkovich et al., 2022). Overt and imagined prosody
  contribute to peaks at constituent rates: prosody aligned with the syntactic phrasing
  boosted them, and misaligned prosody reduced them (Glushko et al., 2022). [corrected by
  verifier] Phrase-rate entrainment appeared only when two-word phrases could be built,
  so grammatical-category repetition alone did not produce it; but it was reduced for
  phrases without category repetition. The authors conclude that word-level
  grammatical-category information is required to build larger units, contrary to a
  purely abstract-hierarchical account (Burroughs et al., 2021). [corrected by verifier]
  Oscillations cannot build syntactic structure by chunking the input into phrases,
  because phrase durations are irregular and linear chunking misses hierarchical
  structure (Kazanina & Tavano, 2023). [corrected by verifier]
  [@frank2018lexical; @kalenkovich2022frequency; @glushko2022overt;
  @burroughs2021grammatical; @kazanina2023neurala]
- *Response.* Reversing words within phrases abolishes the response although lexical
  regularities are kept (Lo et al., 2022). Lexical-semantic relatedness predicted by
  word2vec does not produce sentence-like responses (Lu et al., 2023). Ding et al.
  (2017b) review evidence that n-gram statistics do not explain the tracking. In
  correspondence, Lo et al. (2023) defended delta-band multi-word chunking against
  Kazanina & Tavano by questioning their premise that syntactic representations are
  hierarchical phrase structures. Kazanina & Tavano replied that the alternatives Lo et
  al. cite, construction grammar and dependency grammar, also use hierarchical
  representations. Ding (2023) distinguished two hypotheses about how cortical dynamics
  track linguistic structure and defended a hierarchical-structure-building account, on
  which neural population activity changes "when a new word is added to the structure
  or the unit closes". [corrected by verifier]
  [@lo2022hierarchy; @lu2023deltaband; @ding2017rulebased; @lo2023linguistic;
  @ding2023lowfrequency; @kazanina2023replya]
- *Caveat cutting both ways.* Low-frequency responses also track chunks defined by
  arbitrary, task-related rules (Jin et al., 2020). This rules out a purely lexical
  account but shows that frequency tagging alone cannot tell syntactic constituency from
  generic rule-based chunking. [@jin2020lowfrequency]

**C4. No syntax-selective cortex.**
- *Challenge.* In individual-subject fMRI across three paradigms, "no regions were more
  strongly engaged by syntactic than lexico-semantic processing" (Fedorenko et al., 2020).
  IFG and pSTS effects in minimal-phrase studies may reflect top-down syntactic
  anticipation, "not necessary for building syntactic structure" (Matchin et al., 2017).
  Tree-extraction effects in IFG/pSTS appeared only at probe verification, not online
  (Pattamadilok et al., 2016). In Chinese, phrases vs lists engaged BA45 and pSTG/pMTG,
  not BA44 (Wu et al., 2019).
  [@fedorenko2020lack; @matchin2017role; @pattamadilok2016role; @wu2019universal]
- *Response.* Meta-analytic convergence on BA44 and pSTS survives once word-list
  confounds are removed (Zaccarella et al., 2017b). Intracranial recordings show
  phrase-structure-selective sites interleaved with lexical sites in pSTS, on a scale of
  a few millimetres (Murphy et al., 2022); that such a mosaic would escape group-level
  fMRI is an inference drawn here, not the authors' claim. [corrected by verifier] ECoG
  dissociates syntax from semantics in IFG (Zhu et al., 2022). In their dynamic causal
  modelling, Wu et al. find that phrasal construction modulated the connection from
  BA44 to left pMTG, which they read as BA44's primary role in phrase-structure
  building. They attribute the BA45 effect to Chinese reliance on lexico-semantic
  information, and they interpret the network as a universal fronto-temporal basis
  modulated by language-specific properties. [corrected by verifier]
  [@zaccarella2017reviewing; @murphy2022minimal; @zhu2022distinct; @wu2019universal]

**C5. Language is for communication, not thought.** See findings 55–57. Responses exist
(Watumull, 2024; Everaert et al., 2015 for the asymmetry argument). The aphasia data are
not disputed. The open question is whether they bear on Merge or only on the perisylvian
network. [@fedorenko2024language; @watumull2024language; @everaert2015structures]

**C6. Impossible-language findings.** No failed replication was found. The limits are
small samples, a single savant, and the possibility that "unreal" rules are harder or
handled by non-linguistic systems. The last is the authors' own interpretation, not a
confound, since Smith et al. (1993) predicted it. On the machine side, Kallini et al.
(2024) report that language models learn impossible languages less efficiently, which
complicates the claim that LLMs learn possible and impossible languages equally. This
belongs to subtopic 10. [@smith1993learning; @kallini2024mission; @kallini2026language]

**C7. Pirahã and the universality of recursion.** Everett (2005) claimed that Pirahã lacks
embedding. Nevins et al. (2009) found "no evidence ... that Pirahã lacks embedded clauses".
A corpus study found no unambiguous recursive embedding but judged a regular-language
analysis "not the only plausible analysis" (Futrell et al., 2016). HCF recursion is not
embedding in outputs (Watumull et al., 2014). Detailed treatment is in subtopic 13.
[@everett2005cultural; @nevins2009piraha; @futrell2016corpus; @watumull2014recursion]

## Internal debates

- **Where Merge lives.**
  - *BA44 as the Merge locus*, connected by the dorsal pathway to pSTC (Friederici,
    2017a; Zaccarella & Friederici, 2015; Zaccarella et al., 2017b).
  - *pMTG as the hierarchical lexical-syntactic hub*, with IFG for linearisation, mainly
    in production (Matchin & Hickok, 2020; Matchin et al., 2023).
  - *Posterior temporal cortex first, then IFC*, from intracranial timing (Murphy et al.,
    2022, 2024a).
  - *Broca's region as the locus of syntactic movement (Internal Merge)* rather than of
    structure building in general. Grodzinsky & Santi (2008) compare four accounts of
    Broca's region (action perception, working memory, syntactic complexity, syntactic
    movement) and conclude that its role in comprehension "is best explained by the
    syntactic movement account". [@grodzinsky2008battle]

  Matchin & Hickok's assignment of IFG to producing linear morpho-syntactic sequences
  fits the biolinguistic thesis that linear order belongs to externalisation (Everaert et
  al., 2015). That alignment is an inference drawn here.
  [@friederici2017languagea; @zaccarella2015merge; @zaccarella2017reviewing;
  @matchin2020cortical; @matchin2023grammatical; @murphy2022minimal; @murphy2024multiple;
  @everaert2015structures]
- **Domain-specific vs domain-general hierarchical computation.** BA44 supports non-rigid
  rules in a visuo-spatial domain (Tettamanti et al., 2009). Recursive arithmetic survives
  agrammatism (Varley et al., 2005). Hauser & Watumull (2017) posit a Universal
  Generative Faculty shared by language, mathematics, morality and music. Each of these
  sits uneasily with FLN being *language*-specific, though not with its being
  *human*-specific (HCF 2002 allowed this). Cross-ref 06 and 13.
  [@tettamanti2009syntax; @varley2005agrammatic; @hauser2017universal; @hauser2002faculty]
- **Natural language vs a separate LoT as the medium of thought.** Chomsky and Berwick
  hold that the internal I-language is the instrument of thought. Fodorian LoT views, and
  results such as Kean et al. (2026), which on its own description shows that "the
  language of thought is not natural language", place thought in a non-linguistic
  symbolic medium. Both positions reject the communication-only view of thought; they
  differ on whether the medium of thought is I-language. Cross-ref 01 and 13.
  [@berwick2016why; @kean2026evidence; @fedorenko2024language]
- **Parsing strategy.** Bottom-up/left-corner (Nelson et al., 2017, English and French
  reading [corrected by verifier]), top-down (Coopmans et al., 2025, Dutch listening) and
  a comprehension/production split (Giglio et al., 2024) may reflect language-specific or task-specific algorithms for one
  competence grammar.
  [@nelson2017neurophysiological; @coopmans2025language; @giglio2024diverging]
- **Merge and labelling.** Whether projection is part of Merge (earlier minimalism) or
  assigned by a separate labelling algorithm (Chomsky, 2013). Whether Merge must be
  restricted to obey resource limits and No-Tampering (Collins & Stabler, 2016; Chomsky et
  al., 2023).
  [@chomsky2013problems; @collins2016formalization; @chomsky2023merge]

## Open questions

- Does a neural signal distinguish External from Internal Merge? Test with intracranial
  recordings while matching filler-gap dependencies against non-displaced paraphrases,
  controlling for working-memory load as Makuuchi et al. (2009) did.
- Can frequency tagging separate syntactic constituency from task-defined chunking? Test
  with stimuli where the same word sequence admits two parses that differ only in
  constituent boundaries and must be resolved by syntax, in an incidental task (C3).
- Is BA44 necessary for building structure, as opposed to anticipating it? Test with
  focal TMS or lesion studies on minimal phrases versus lists, using comprehension tasks
  that require structure and do not reward anticipation (C4).
- Is the possible/impossible boundary implemented the same way in children? Test with an
  impossible-language learning study in school-age children with fMRI, replicating
  Musso et al. (2003) with preregistered rule sets and larger samples.
- Do deaf native signers show the same constituent-size parametric effect as Pallier et
  al. (2011) in BA44 and pSTS? This would test supramodality at the level of hierarchy
  rather than lexicality.
- Does recursive structure in non-linguistic domains (bracket arithmetic, visuo-spatial
  hierarchies) survive selective BA44 lesions? A positive answer would separate a
  domain-general generative engine from the language network.

## Addendum: honesty and verification pass (2026-12-07)

Pass p90 (LLM-assisted), covering residual items R18, R20, R22, R23, R30 and R67 of
`workflows/residuals_triage_2026-12-07.json`. New works are recorded in
`bibliography/verification/02_biolinguistics_merge_hierarchy_p90.json`. Checks of existing
works are appended to their records in `_p1` (Chomsky 2021; Chomsky et al. 2023), `_p2`
(Lidz et al. 2003), `_p4` (Skeide & Friederici 2016; Musso et al. 2003) and `_p5` (Smith et
al. 1993; Hauser & Watumull 2017). These entries supersede the *Gaps* remarks in KQ1, KQ3
and KQ4 and the fidelity markers on findings 39 and 42. Where they qualify findings 44–45
and the landmark table, the addendum governs.

**R18 (source). Two 2026 preprints on the lexical challenge to frequency tagging (C3).**
Both are verified against Crossref posted-content records and the bioRxiv API. Both are
bioRxiv preprints, version 1, not peer reviewed, and must not be used as sole support.
Abstracts were read. Full texts were not read because bioRxiv refused the requests (HTTP
429, rate limit), so sample sizes and condition-by-condition results are unchecked.

- A1. Martorell, Mancini, Paz-Alonso, Carreiras & Molinaro (2026, **preprint**) ran MEG
  frequency tagging with written words. They crossed internal structure (reversed word
  orders between verb-initial Spanish and verb-final Basque sentences) with lexical
  content (real words vs pseudowords). They report "converging evidence that neural
  responses largely synchronize to structural rather than lexical features". They found
  "robust phase synchronization strength to the frequency of sentences containing reversed
  structures, with certain lexical modulations depending on language-specific structural
  features". Phase angle differed between the Spanish and Basque structures "independently
  of word-level lexical characteristics". This adds to Lo et al. (2022) and Lu et al.
  (2023) as evidence against a purely lexical account of the low-frequency peaks (C3).
  Lexical content still modulated the response, so the result is "largely", not purely,
  structural. It does not touch the caveat that frequency tagging alone cannot separate
  syntactic constituency from rule-based chunking (Jin et al., 2020). [Marr:I]
  [Evidence:neurophysiological] [@martorell2026lowfrequency; @lo2022hierarchy;
  @lu2023deltaband; @jin2020lowfrequency]
- A2. Slaats & Hervais-Adelman (2026, **preprint**) appeared on bioRxiv, not PsyArXiv. It
  differs from Slaats, Meyer & Martin's 2024 OSF preprint on lexical surprisal. The authors
  re-analysed an open ECoG dataset with multivariate temporal response functions and model
  comparison. High-gamma power (70–150 Hz) was "sensitive to multi-word estimates of
  constituency structure and lexical probability estimates, both in isolation and
  jointly". Bottom-up syntactic information was "less likely to be encoded by neural
  populations that strongly code for lexical probability measures", while top-down syntactic
  information "shares neural resources with lexical uncertainty".
  - *Challenge.* The result counts against any claim that the high-gamma signal of
    structure building is purely structural. Structure and lexical probability are coded
    jointly, and partly in the same populations. The abstract frames comprehension as
    inference; that framing is out of scope (charter §4.1), and only the encoding results
    are recorded. [Marr:A/I; the link is model comparison of structural and
    probability predictors against site-wise high gamma] [Evidence:neurophysiological]
    [@slaats2026linguistic]
  - *Response.* No published reply was found. Two existing points bear on the result.
    First, the same study finds constituency structure coded "in isolation". This agrees
    with earlier head-to-head comparisons. Phrase-structure predictors beat
    transition-probability predictors at most intracranial sites except pMTG (Nelson et al.,
    2017). Hierarchical metrics predicted left temporal activity beyond Markov metrics,
    although linear effects were widespread (Brennan et al., 2016). Second, a parser that
    builds structure may use lexical probability as a cue without the grammar it computes
    being probabilistic: cue weighting belongs to the parsing algorithm (Marr:A), the
    grammar to the computational level (Marr:C). This level-separation reply is an inference
    drawn here, not a claim of the cited authors. [Marr:C/A; the link is that a
    computational-level grammar does not fix how a parser weights cues]
    [Evidence:neurophysiological] [@nelson2017neurophysiological; @brennan2016abstract]

**R20 (check). Workspace formulation of Merge in Chomsky (2021) and Chomsky et al. (2023).**

- A3. *Outcome: confirmed for Chomsky (2021), read in full; attested at second hand for
  Chomsky et al. (2023).* Chomsky (2021) calls the set of items already generated at a
  stage of a derivation "the Workspace (WS)", and "WS determines the current state of the
  derivation" (p. 16). The SMT "holds for organic systems, which face conditions of
  resource restriction that are not relevant for normal recursion" (p. 17). Under Minimal
  Yield, Merge "should construct the fewest possible new items that are accessible to
  further operations" (p. 19). Merge is defined over the workspace as "Merge(X1, … , Xn,
  WS) = WS′ = {{X1, … , Xn}, W, Y}", with n = 2 and Y null by Minimal Yield (p. 20).
  Minimal Yield removes the need to stipulate an operation Remove. It excludes parallel,
  multidimensional, sidewards and late Merge, and it makes derivations "strictly Markovian
  in a strong sense" (p. 20). The text writes "Merge", not "MERGE". In note 22 (p. 16),
  Chomsky credits Collins & Stabler (2016) with the clarified standard definition, which
  exposed "an explicit operation that removes the merged elements from the workspace" as
  an illegitimate assumption. The Cambridge Element (Chomsky et al., 2023) is closed
  access and was not read. A peer-reviewed review quotes its definitions of the workspace
  (p. 2) and of Merge as modifying the workspace (p. 3). It also quotes its Resource
  Restriction section (pp. 27–30): the targets of Merge do not stay in the workspace,
  because the "computational system seeks to minimize resources" (p. 28) (van Gelderen,
  2024). The reviewer reports open problems. The uses of Search, Least Search and Minimal
  Search look arbitrary in places. Form Copy depends on Theta Theory in a way the reviewer
  finds unclear. The status of Merge as a first-factor principle is "less clear than
  before". [Marr:C] [Evidence:theoretical] [@chomsky2021minimalism; @chomsky2023merge;
  @vangelderen2024review; @collins2016formalization]
- A3a. *Level crossing.* Chomsky (2021, p. 19) calls Minimal Yield "a plausible candidate
  for dependence of basic language design on properties of the brain". This links a
  computational-level condition to an implementational property. Chomsky supports it with
  an argument (discarding information as a basic neural process; note 31), not with neural
  data. [Marr:C/I; the linking inference is the author's conjecture that resource limits of
  brains shape the form of Merge] [Evidence:theoretical] [@chomsky2021minimalism]

**R22 (check). Smith, Tsimpli & Ouhalla (1993) quotations.**

- A4. *Outcome: verbatim in the copy used, but that copy is not the publisher's version;
  no page numbers; quotations stay marked as checked against a non-publisher transcription.*
  The publisher version is still closed (ScienceDirect refused access; OpenAlex lists no
  open copy). The ehu.eus copy behind findings 44–45 was re-read. It is a PDF generated
  from a Word document in 2001, a retyped transcription with typing errors and no Lingua
  page breaks. In it, the quotations are word for word: "Structure-independent operations
  proved impossible for everyone" (§5.1) and the controls "all admitted to being baffled by
  the distribution of the emphatic marker" (§5.3). Re-reading adds qualifications
  [corrected by verifier].
  - (i) The §5.1 sentence continues: Christopher "made some progress after prolonged
    exposure" on the structure-dependent impossible rules.
  - (ii) The abstract classes "a form of agreement which again violated putatively
    universal generalisations" with the word-counting rule as structure-independent. On that
    agreement rule, Christopher translated the impossible pattern correctly and generalised
    it, and one of the four controls "got the agreement (impossibly) correct" (§5.3). The
    authors attribute Christopher's result to his unusual sensitivity to morphology: his L2
    acquisition is "closely based on" morphological properties, "with overt evidence of a
    morphological nature being essentially unignorable" (§5.3). The summary
    "structure-independent rules defeated all" (landmark table) therefore holds clearly
    only for the word-counting emphatic rule.
  - (iii) The authors call their predictions "partially confirmed" (§3). They state that
    "the paucity of controls makes it impossible to provide statistically significant
    comparisons" (Appendix B; the controls were four first-year linguistics
    undergraduates).

  [Marr:C/A] [Evidence:behavioural] [@smith1993learning]

**R23 (check). Skeide & Friederici (2016) and Hauser & Watumull (2017).**

- A5. *Outcome for Skeide & Friederici (2016): full text still closed. Statements are
  restricted to the abstract, and the BA44–pSTC detail is reattributed* [corrected by
  verifier]. The article is an Opinion piece. Only its abstract and figure titles are
  public, among them "The ontogenetic emergence of complex syntax". It supports only the
  following: a first stage over the first 3 years (bottom-up processing, "primarily
  implemented bilaterally in the temporal cortices"); a second stage continuing into
  adolescence, in which top-down processes emerge "with the increasing functional
  selectivity and structural connectivity of the left inferior frontal cortex"; and
  grammatical complexity not fully mastered until at least age 7. Finding 39's specific
  dorsal-pathway claim rests instead on a primary study. In three groups of children aged
  3 to 10 and in young adults, accuracy on complex sentences correlated with activation in
  Broca's area and posterior STG. Accuracy and speed correlated with "the maturational
  status of the arcuate fasciculus, that is, the dorsal white matter fiber bundle
  connecting these 2 regions" (Skeide, Brauer & Friederici, 2016). The design is
  cross-sectional and correlational, and the abstract names Broca's area, not BA44.
  [Marr:I] [Evidence:neuroimaging] [@skeide2016ontogeny; @skeide2016brain]
- A6. *Outcome for Hauser & Watumull (2017): full text and abstract still inaccessible.
  Claims stay at title level.* The authors propose a Universal Generative Faculty as "the
  source of our expressive power in language, mathematics, morality, and music". Do not
  quote descriptions of it as a "generative engine" or as "contentless" generative
  procedures as the authors' wording. The first comes from a machine-generated summary; the
  second was seen only in a search-engine snippet. Finding 57 and the internal-debate
  bullet ("a Universal Generative Faculty shared by language, mathematics, morality and
  music") stay within this title-level claim. [Marr:C] [Evidence:theoretical]
  [@hauser2017universal]

**R30 (check). Lidz et al. (2003) stimuli; parasitic gaps and across-the-board movement.**

- A7. *Outcome: confirmed; "yellow bottle" is the study's own example item.* In each of four
  trials, infants were familiarised with one object named by determiner + adjective + noun
  ("Look! A yellow bottle."). They then saw "a yellow bottle and a blue bottle" and heard
  either "Now look. What do you see now?" (control) or "Now look. Do you see another one?"
  (anaphoric) (p. B70). The object categories were a bottle, a car, a shoe and a bear.
  Twenty-four children aged 16–18 months were tested, two were excluded, and 11 remained
  per condition. Control-condition infants preferred the novel image; anaphoric-condition
  infants preferred the familiar one (pp. B70–B71). A control experiment found no preference
  for "another bottle" and a familiar-object preference for "another yellow bottle"
  (p. B71). In the corpus, 750 of 792 anaphoric uses of *one* (about 95%) were uninformative
  and 2 (0.2%) unambiguously indicated anaphora to N-bar (p. B68). The challenge and reply
  (Regier & Gahl, 2004; Pearl & Lidz, 2009) stand as in C1. [Marr:C]
  [Evidence:developmental] [@lidz2003infants; @regier2004learning; @pearl2009domaingeneral]
- A8. *Glosses, sourced.* A parasitic gap is a case in which "an otherwise impossible gap
  inside an island is made possible by a separate gap elsewhere". An example is a
  subject-internal gap that is bad alone but good once a gap is added in the main-clause
  object position. Across-the-board movement is the case in which a gap inside one conjunct
  is bad, but good "where there is a gap in the other conjunct as well" (Lan, Chemla &
  Katzir, 2024, §4, examples 3–4, author manuscript). Not every island gap can be rescued
  this way (their note 17). [Marr:C] [Evidence:theoretical] [@lan2024large]

**R67 (check). Musso et al. (2003) "unreal" rules.**

- A9. *Outcome: inventory extracted from the full text. Only half the rules are count-based*
  [corrected by verifier]. The unreal Italian rules (pp. 775–776) were:
  - negation by "putting the negation word no always after the third word of the phrase";
  - questions by "inverting the linear sequence of the words of a sentence";
  - indefinite articles that "always agree with the last noun of the phrase".

  The unreal Japanese rules were:
  - negation *nai* "always after the third word in the linear sequence of words";
  - questions by inverting the order of the words;
  - past tense by adding *-ta* "on the second word, counting from right to left".

  The authors say the unreal rules "defined a mere linear order of the single words"
  (p. 775). Three of the six rules count word positions: both negation rules and the
  Japanese past tense. Two are full-string reversals, and one is agreement with the
  linearly last noun. Comparisons with count-based impossible languages for language
  models therefore hold for half the set; the reversals and the last-noun rule need
  separate comparison. Twelve and eleven participants were tested, and eight were analysed
  in each study (p. 779). Accuracy at the end was "equally high" for real and unreal
  rules: real Italian 97 ± 4.1%, unreal Italian 91.6 ± 10%, real Japanese 97 ± 3.2%,
  unreal Japanese 94 ± 4.68% (p. 776). Reaction times were faster for the real than for
  the unreal rule tasks (P < 0.03; p. 776). The dissociation is therefore neural, not one
  of learnability. Left IFG activity rose with accuracy for real rules only, and a right
  inferior frontal region was active for both (pp. 777–778). This sharpens the KQ4
  takeaway: adults learned the unreal rules to high accuracy, but without the
  Broca's-area increase. [Marr:I] [Evidence:neuroimaging] [@musso2003broca]

### Round 3, sync stage (2026-12-07)

- Marr tag (round 3, item T07, proposed by the chapter 02 pass): finding 20 tagged the
  question-formation results of McCoy et al. and Yedetore et al. [Marr:A]. They are
  behavioural results, now tagged [Marr:C], and the step to the learners' inductive bias
  is stated as a linking inference [Marr:C/A], as in Chapter 02 Section 3. The landmark
  row for the two studies now gives C/A. No source was re-read for this change; the
  yedetore2023poor record (`02_biolinguistics_merge_hierarchy_p2.json`) holds the round-3
  full-text check of its Sections 4.1, 6.4 and 7.

## Sources

Each entry ends with the verifier's status (`verified`, `corrected` or `unverifiable`) and
the record it was checked against. "Metadata matched" means the author matched the record
against Crossref and/or PubMed.

- [@chomsky1956three] Chomsky, N. (1956). Three models for the description of language. *IRE Transactions on Information Theory* 2(3), 113–124. doi:10.1109/TIT.1956.1056813. verified (verifier: Crossref; Crossref lists the journal under its later IEEE name)
- [@chomsky1957syntactic] Chomsky, N. (1957). *Syntactic Structures*. The Hague: Mouton. doi:10.1515/9783112316009. verified (verifier: Crossref/De Gruyter record of the 1957 Mouton edition)
- [@chomsky1965aspects] Chomsky, N. (1965). *Aspects of the Theory of Syntax*. Cambridge, MA: MIT Press. verified (verifier: library catalogue, Open Library; no DOI for the 1965 edition)
- [@chomsky1980rules] Chomsky, N. (1980). Rules and representations. *Behavioral and Brain Sciences* 3(1), 1–15. doi:10.1017/S0140525X00001515. verified (verifier: Crossref, Cambridge Core; pages 1–15 are the target article; claim in finding 11 corrected)
- [@chomsky1986knowledge] Chomsky, N. (1986). *Knowledge of Language: Its Nature, Origin, and Use*. New York: Praeger. verified (verifier: library catalogues, Open Library and CiNii; Convergence series)
- [@chomsky1995minimalist] Chomsky, N. (1995). *The Minimalist Program*. Cambridge, MA: MIT Press (20th-anniversary edn 2015, doi:10.7551/mitpress/9780262527347.001.0001). verified (verifier: Open Library for the 1995 edition; Crossref for the 20th-anniversary edition, released Dec 2014 with a 2015 imprint)
- [@chomsky2005three] Chomsky, N. (2005). Three factors in language design. *Linguistic Inquiry* 36(1), 1–22. doi:10.1162/0024389052993655. verified (verifier: Crossref, OpenAlex abstract; claim qualified)
- [@chomsky2010simple] Chomsky, N. (2010). Some simple evo devo theses: how true might they be for language? In R. K. Larson, V. Déprez & H. Yamakido (eds), *The Evolution of Human Language*, 45–62. Cambridge University Press. doi:10.1017/CBO9780511817755.003. verified (verifier: Crossref; volume subtitle *Biolinguistic Perspectives*)
- [@chomsky2013problems] Chomsky, N. (2013). Problems of projection. *Lingua* 130, 33–49. doi:10.1016/j.lingua.2012.12.003. verified (verifier: Crossref)
- [@chomsky2017language] Chomsky, N. (2017). The language capacity: architecture and evolution. *Psychonomic Bulletin & Review* 24(1), 200–203 (online 2016). doi:10.3758/s13423-016-1078-6. verified (verifier: Crossref, PubMed)
- [@chomsky2021minimalism] Chomsky, N. (2021). Minimalism: where are we now, and where can we hope to go. *Gengo Kenkyu* 160, 1–41. doi:10.11435/gengo.160.0_1 (DOI confirmed on the J-STAGE article page; not in Crossref search). verified (verifier: JaLC DOI record and J-STAGE; DOI registered with JaLC, not Crossref; a "Special Contribution")
- [@chomsky2023merge] Chomsky, N., Seely, T. D., Berwick, R. C., Fong, S., Huybregts, M. A. C., Kitahara, H., McInnerney, A., & Sugimoto, Y. (2023). *Merge and the Strong Minimalist Thesis*. Cambridge Elements in Generative Syntax. Cambridge University Press. doi:10.1017/9781009343244. verified (verifier: Crossref, Cambridge Core; series title is Elements in Generative Syntax)
- [@collins2016formalization] Collins, C., & Stabler, E. (2016). A formalization of minimalist syntax. *Syntax* 19(1), 43–78. doi:10.1111/synt.12117. verified (verifier: Crossref)
- [@stabler1997derivational] Stabler, E. (1997). Derivational minimalism. In C. Retoré (ed.), *Logical Aspects of Computational Linguistics* (LNCS 1328), 68–95. Springer. doi:10.1007/BFb0052152. verified (verifier: Crossref, OpenAlex)
- [@marcolli2025mathematical] Marcolli, M., Chomsky, N., & Berwick, R. C. (2025). *Mathematical Structure of Syntactic Merge: An Algebraic Model for Generative Linguistics*. MIT Press. doi:10.7551/mitpress/15811.001.0001. verified (verifier: Crossref; Linguistic Inquiry Monographs 89)
- [@watumull2014recursion] Watumull, J., Hauser, M. D., Roberts, I. G., & Hornstein, N. (2014). On recursion. *Frontiers in Psychology* 4, 1017. doi:10.3389/fpsyg.2013.01017. verified (verifier: Crossref, full text; C2 claim corrected)
- [@huybregts2019infinite] Huybregts, M. A. C. (2019). Infinite generation of language unreachable from a stepwise approach. *Frontiers in Psychology* 10, 425. doi:10.3389/fpsyg.2019.00425. verified (verifier: Crossref, OpenAlex abstract)
- [@hauser2002faculty] Hauser, M. D., Chomsky, N., & Fitch, W. T. (2002). The faculty of language: what is it, who has it, and how did it evolve? *Science* 298(5598), 1569–1579. doi:10.1126/science.298.5598.1569. verified (verifier: Crossref, PubMed)
- [@fitch2005evolution] Fitch, W. T., Hauser, M. D., & Chomsky, N. (2005). The evolution of the language faculty: clarifications and implications. *Cognition* 97(2), 179–210. doi:10.1016/j.cognition.2005.02.005. verified (verifier: Crossref)
- [@pinker2005faculty] Pinker, S., & Jackendoff, R. (2005). The faculty of language: what's special about it? *Cognition* 95(2), 201–236. doi:10.1016/j.cognition.2004.08.004. verified (verifier: Crossref, PubMed)
- [@berwick2013evolution] Berwick, R. C., Friederici, A. D., Chomsky, N., & Bolhuis, J. J. (2013). Evolution, brain, and the nature of language. *Trends in Cognitive Sciences* 17(2), 89–98. doi:10.1016/j.tics.2012.12.002. verified (verifier: Crossref, PubMed)
- [@bolhuis2014language] Bolhuis, J. J., Tattersall, I., Chomsky, N., & Berwick, R. C. (2014). How could language have evolved? *PLoS Biology* 12(8), e1001934. doi:10.1371/journal.pbio.1001934. verified (verifier: Crossref, PubMed; claim in finding 64 qualified)
- [@hauser2014mystery] Hauser, M. D., Yang, C., Berwick, R. C., Tattersall, I., Ryan, M. J., Watumull, J., Chomsky, N., & Lewontin, R. C. (2014). The mystery of language evolution. *Frontiers in Psychology* 5, 401. doi:10.3389/fpsyg.2014.00401. verified (verifier: Crossref, OpenAlex abstract)
- [@berwick2016why] Berwick, R. C., & Chomsky, N. (2016). *Why Only Us: Language and Evolution*. MIT Press. doi:10.7551/mitpress/9780262034241.001.0001. verified (verifier: Crossref, Open Library)
- [@huybregts2017phonemic] Huybregts, M. A. C. (2017). Phonemic clicks and the mapping asymmetry: how language emerged and speech developed. *Neuroscience & Biobehavioral Reviews* 81(Pt B), 279–294. doi:10.1016/j.neubiorev.2017.01.041. verified (verifier: Crossref, PubMed)
- [@everaert2015structures] Everaert, M. B. H., Huybregts, M. A. C., Chomsky, N., Berwick, R. C., & Bolhuis, J. J. (2015). Structures, not strings: linguistics as part of the cognitive sciences. *Trends in Cognitive Sciences* 19(12), 729–743. doi:10.1016/j.tics.2015.09.008. verified (verifier: Crossref, PubMed; all quotations checked against the Utrecht repository full text)
- [@friederici2017languagea] Friederici, A. D. (2017). *Language in Our Brain: The Origins of a Uniquely Human Capacity* (foreword by N. Chomsky). MIT Press. doi:10.7551/mitpress/9780262036924.001.0001. verified (verifier: Crossref monograph and chapter records; Crossref lists Chomsky as co-author because of his foreword; finding 32 claim corrected)
- [@friederici2017languageb] Friederici, A. D., Chomsky, N., Berwick, R. C., Moro, A., & Bolhuis, J. J. (2017). Language, mind and brain. *Nature Human Behaviour* 1(10), 713–722. doi:10.1038/s41562-017-0184-4. verified (verifier: Crossref, PubMed abstract; online 18 Sep 2017)
- [@crain1987structure] Crain, S., & Nakayama, M. (1987). Structure dependence in grammar formation. *Language* 63(3), 522–543. doi:10.2307/415004. verified (verifier: Crossref, abstract)
- [@legate2002empirical] Legate, J. A., & Yang, C. D. (2002). Empirical re-assessment of stimulus poverty arguments. *The Linguistic Review* 19(1–2), 151–162. doi:10.1515/tlir.19.1-2.151. verified (verifier: Crossref issue record 10.1515/tlir.2002.19.issue-1-2 confirms volume 19; the article-level volume field of 18 is a Crossref error; pages inferred from issue DOIs)
- [@pullum2002empirical] Pullum, G. K., & Scholz, B. C. (2002). Empirical assessment of stimulus poverty arguments. *The Linguistic Review* 19(1–2), 9–50. doi:10.1515/tlir.19.1-2.9. verified (verifier: Crossref issue record confirms volume 19(1–2), 2002; article-level volume field of 18 is a Crossref error; pages inferred from issue DOIs; OpenAlex abstract)
- [@reali2005uncovering] Reali, F., & Christiansen, M. H. (2005). Uncovering the richness of the stimulus: structure dependence and indirect statistical evidence. *Cognitive Science* 29(6), 1007–1028. doi:10.1207/s15516709cog0000_28. verified (verifier: Crossref, abstract)
- [@kam2008bigrams] Kam, X.-N. C., Stoyneshka, I., Tornyova, L., Fodor, J. D., & Sakas, W. G. (2008). Bigrams and the richness of the stimulus. *Cognitive Science* 32(4), 771–787. doi:10.1080/03640210802067053. verified (verifier: Crossref, abstract)
- [@berwick2011poverty] Berwick, R. C., Pietroski, P., Yankama, B., & Chomsky, N. (2011). Poverty of the stimulus revisited. *Cognitive Science* 35(7), 1207–1242. doi:10.1111/j.1551-6709.2011.01189.x. verified (verifier: Crossref, full text; findings 16 and C1 corrected)
- [@lidz2003infants] Lidz, J., Waxman, S., & Freedman, J. (2003). What infants know about syntax but couldn't have learned: experimental evidence for syntactic structure at 18 months. *Cognition* 89(3), B65–B73. doi:10.1016/S0010-0277(03)00116-1. verified (verifier: PubMed, Crossref; print pagination B65–B73, as also cited by Regier & Gahl 2004; Crossref gives the later continuous pagination 295–303)
- [@regier2004learning] Regier, T., & Gahl, S. (2004). Learning the unlearnable: the role of missing evidence. *Cognition* 93(2), 147–155. doi:10.1016/j.cognition.2003.12.003. verified (verifier: Crossref, PubMed abstract)
- [@pearl2009domaingeneral] Pearl, L., & Lidz, J. (2009). When domain-general learning fails and when it succeeds: identifying the contribution of domain specificity. *Language Learning and Development* 5(4), 235–265. doi:10.1080/15475440902979907. verified (verifier: Crossref, OpenAlex abstract)
- [@perfors2011learnability] Perfors, A., Tenenbaum, J. B., & Regier, T. (2011). The learnability of abstract syntactic principles. *Cognition* 118(3), 306–338. doi:10.1016/j.cognition.2010.11.001. verified (verifier: Crossref, PubMed abstract; C1 text corrected for the Berwick et al. reply)
- [@ambridge2008structure] Ambridge, B., Rowland, C. F., & Pine, J. M. (2008). Is structure dependence an innate constraint? New experimental evidence from children's complex-question production. *Cognitive Science* 32(1), 222–255. doi:10.1080/03640210701703766. verified (verifier: Crossref, abstract)
- [@ambridge2014child] Ambridge, B., Pine, J. M., & Lieven, E. V. M. (2014). Child language acquisition: why universal grammar doesn't help. *Language* 90(3), e53–e90. doi:10.1353/lan.2014.0051. verified (verifier: Crossref, abstract)
- [@yang2017growth] Yang, C., Crain, S., Berwick, R. C., Chomsky, N., & Bolhuis, J. J. (2017). The growth of language: Universal Grammar, experience, and principles of computation. *Neuroscience & Biobehavioral Reviews* 81(Pt B), 103–119. doi:10.1016/j.neubiorev.2016.12.023. verified (verifier: Crossref, PubMed abstract)
- [@culbertson2014language] Culbertson, J., & Adger, D. (2014). Language learners privilege structured meaning over surface frequency. *PNAS* 111(16), 5842–5847. doi:10.1073/pnas.1320525111. verified (verifier: Crossref, PubMed abstract)
- [@mccoy2020syntax] McCoy, R. T., Frank, R., & Linzen, T. (2020). Does syntax need to grow on trees? Sources of hierarchical inductive bias in sequence-to-sequence networks. *TACL* 8, 125–140. doi:10.1162/tacl_a_00304. verified (verifier: Crossref, ACL Anthology full text; finding 20 corrected)
- [@yedetore2023poor] Yedetore, A., Linzen, T., Frank, R., & McCoy, R. T. (2023). How poor is the stimulus? Evaluating hierarchical generalization in neural networks trained on child-directed speech. *Proceedings of ACL 2023 (Long Papers)*, 9370–9393. doi:10.18653/v1/2023.acl-long.521. verified (verifier: Crossref, OpenAlex abstract)
- [@frank2012hierarchical] Frank, S. L., Bod, R., & Christiansen, M. H. (2012). How hierarchical is language use? *Proceedings of the Royal Society B* 279(1747), 4522–4531. doi:10.1098/rspb.2012.1741. verified (verifier: Crossref, abstract)
- [@christiansen2015language] Christiansen, M. H., & Chater, N. (2015). The language faculty that wasn't: a usage-based account of natural language recursion. *Frontiers in Psychology* 6, 1182. doi:10.3389/fpsyg.2015.01182. verified (verifier: Crossref, OpenAlex abstract)
- [@pallier2011cortical] Pallier, C., Devauchelle, A.-D., & Dehaene, S. (2011). Cortical representation of the constituent structure of sentences. *PNAS* 108(6), 2522–2527. doi:10.1073/pnas.1018711108. verified (verifier: Crossref, abstract)
- [@ding2016cortical] Ding, N., Melloni, L., Zhang, H., Tian, X., & Poeppel, D. (2016). Cortical tracking of hierarchical linguistic structures in connected speech. *Nature Neuroscience* 19(1), 158–164 (online Dec 2015). doi:10.1038/nn.4186. verified (verifier: Crossref, PubMed, PMC full text)
- [@ding2017characterizing] Ding, N., Melloni, L., Yang, A., Wang, Y., Zhang, W., & Poeppel, D. (2017a). Characterizing neural entrainment to hierarchical linguistic units using electroencephalography (EEG). *Frontiers in Human Neuroscience* 11, 481. doi:10.3389/fnhum.2017.00481. verified (verifier: Crossref, PubMed abstract)
- [@ding2017rulebased] Ding, N., Melloni, L., Tian, X., & Poeppel, D. (2017b). Rule-based and word-level statistics-based processing of language: insights from neuroscience. *Language, Cognition and Neuroscience* 32(5), 570–575. doi:10.1080/23273798.2016.1215477. verified (verifier: Crossref, OpenAlex abstract; online Aug 2016)
- [@sheng2019cortical] Sheng, J., Zheng, L., Lyu, B., Cen, Z., Qin, L., Tan, L. H., Huang, M.-X., Ding, N., & Gao, J.-H. (2019). The cortical maps of hierarchical linguistic structures during speech perception. *Cerebral Cortex* 29(8), 3232–3240. doi:10.1093/cercor/bhy191. verified (verifier: Crossref, PubMed abstract; online Aug 2018)
- [@nelson2017neurophysiological] Nelson, M. J., El Karoui, I., Giber, K., Yang, X., Cohen, L., Koopman, H., Cash, S. S., Naccache, L., Hale, J. T., Pallier, C., & Dehaene, S. (2017). Neurophysiological dynamics of phrase-structure building during sentence processing. *PNAS* 114(18), E3669–E3678. doi:10.1073/pnas.1701590114. verified (verifier: Crossref, PubMed; pages E3669–E3678 confirmed in PubMed; PMC full text shows English- and French-speaking patients, population corrected in the landmark table and internal debates)
- [@fedorenko2016neural] Fedorenko, E., Scott, T. L., Brunner, P., Coon, W. G., Pritchett, B., Schalk, G., & Kanwisher, N. (2016). Neural correlate of the construction of sentence meaning. *PNAS* 113(41), E6256–E6262. doi:10.1073/pnas.1612132113. verified (verifier: Crossref, PubMed abstract; landmark-table result qualified)
- [@brennan2016abstract] Brennan, J. R., Stabler, E. P., Van Wagenen, S. E., Luh, W.-M., & Hale, J. T. (2016). Abstract linguistic structure correlates with temporal activity during naturalistic comprehension. *Brain and Language* 157–158, 81–94. doi:10.1016/j.bandl.2016.04.008. verified (verifier: Crossref, PubMed abstract; C2 response qualified: Markov effects were widespread)
- [@matchin2017role] Matchin, W., Hammerly, C., & Lau, E. (2017). The role of the IFG and pSTS in syntactic prediction: evidence from a parametric study of hierarchical structure in fMRI. *Cortex* 88, 106–123. doi:10.1016/j.cortex.2016.12.010. verified (verifier: Crossref, PubMed abstract)
- [@pattamadilok2016role] Pattamadilok, C., Dehaene, S., & Pallier, C. (2016). A role for left inferior frontal and posterior superior temporal cortex in extracting a syntactic tree from a sentence. *Cortex* 75, 44–55. doi:10.1016/j.cortex.2015.11.012. verified (verifier: Crossref, PubMed abstract)
- [@zaccarella2015merge] Zaccarella, E., & Friederici, A. D. (2015). Merge in the human brain: a sub-region based functional investigation in the left pars opercularis. *Frontiers in Psychology* 6, 1818. doi:10.3389/fpsyg.2015.01818. verified (verifier: Crossref, PubMed, PMC full text; German speakers, two-word sequences)
- [@zaccarella2017building] Zaccarella, E., Meyer, L., Makuuchi, M., & Friederici, A. D. (2017a). Building by syntax: the neural basis of minimal linguistic structures. *Cerebral Cortex* 27(1), 411–421 (online 2015). doi:10.1093/cercor/bhv234. verified (verifier: PubMed for volume and pages; Crossref, abstract)
- [@zaccarella2017reviewing] Zaccarella, E., Schell, M., & Friederici, A. D. (2017b). Reviewing the functional basis of the syntactic Merge mechanism for language: a coordinate-based activation likelihood estimation meta-analysis. *Neuroscience & Biobehavioral Reviews* 80, 646–656. doi:10.1016/j.neubiorev.2017.06.011. verified (verifier: Crossref, PubMed abstract)
- [@goucha2015language] Goucha, T., & Friederici, A. D. (2015). The language skeleton after dissecting meaning: a functional segregation within Broca's Area. *NeuroImage* 114, 294–302. doi:10.1016/j.neuroimage.2015.04.011. verified (verifier: Crossref, PubMed full abstract)
- [@makuuchi2009segregating] Makuuchi, M., Bahlmann, J., Anwander, A., & Friederici, A. D. (2009). Segregating the core computational faculty of human language from working memory. *PNAS* 106(20), 8362–8367. doi:10.1073/pnas.0810928106. verified (verifier: Crossref, PubMed abstract)
- [@friederici2006brain] Friederici, A. D., Bahlmann, J., Heim, S., Schubotz, R. I., & Anwander, A. (2006). The brain differentiates human and non-human grammars: functional localization and structural connectivity. *PNAS* 103(7), 2458–2463. doi:10.1073/pnas.0509389103. verified (verifier: Crossref, PubMed, PMC full text; finding 31 qualified: frontal operculum active for violations of both grammars)
- [@wu2019universal] Wu, C.-Y., Zaccarella, E., & Friederici, A. D. (2019). Universal neural basis of structure building evidenced by network modulations emerging from Broca's area: the case of Chinese. *Human Brain Mapping* 40(6), 1705–1717. doi:10.1002/hbm.24482. verified (verifier: Crossref, PubMed, PMC full text; online Nov 2018; C4 response rewritten: the authors assign the primary structure-building role to BA44)
- [@matchin2020cortical] Matchin, W., & Hickok, G. (2020). The cortical organization of syntax. *Cerebral Cortex* 30(3), 1481–1498 (online 2019). doi:10.1093/cercor/bhz180. verified (verifier: Crossref, PubMed abstract)
- [@matchin2023grammatical] Matchin, W., den Ouden, D.-B., Basilakos, A., Stark, B. C., Fridriksson, J., & Hickok, G. (2023). Grammatical parallelism in aphasia: a lesion-symptom mapping study. *Neurobiology of Language* 4(4), 550–574. doi:10.1162/nol_a_00117. verified (verifier: Crossref, PubMed abstract)
- [@murphy2022minimal] Murphy, E., Woolnough, O., Rollo, P. S., Roccaforte, Z. J., Segaert, K., Hagoort, P., & Tandon, N. (2022). Minimal phrase composition revealed by intracranial recordings. *Journal of Neuroscience* 42(15), 3216–3227. doi:10.1523/JNEUROSCI.1575-21.2022. verified (verifier: Crossref, PubMed, PMC full text; C4 "below fMRI resolution" qualified)
- [@murphy2024multiple] Murphy, E., Rollo, P. S., Segaert, K., Hagoort, P., & Tandon, N. (2024a). Multiple dimensions of syntactic structure are resolved earliest in posterior temporal cortex. *Progress in Neurobiology* 241, 102669. doi:10.1016/j.pneurobio.2024.102669. verified (verifier: Crossref, PubMed abstract)
- [@murphy2024rose] Murphy, E. (2024b). ROSE: a neurocomputational architecture for syntax. *Journal of Neurolinguistics* 70, 101180 (online 2023). doi:10.1016/j.jneuroling.2023.101180. verified (verifier: Crossref, OpenAlex; claim checked against the arXiv 2303.08877 preprint abstract; finding 61 Encoding mapping corrected)
- [@zhu2022distinct] Zhu, Y., Xu, M., Lu, J., Hu, J., Kwok, V. P. Y., Zhou, Y., Yuan, D., Wu, B., Zhang, J., Wu, J., & Tan, L. H. (2022). Distinct spatiotemporal patterns of syntactic and semantic processing in human inferior frontal gyrus. *Nature Human Behaviour* 6(8), 1104–1111. doi:10.1038/s41562-022-01334-6. verified (verifier: Crossref, PubMed abstract)
- [@coopmans2025language] Coopmans, C. W., de Hoop, H., Tezcan, F., Hagoort, P., & Martin, A. E. (2025). Language-specific neural dynamics extend syntax into the time domain. *PLoS Biology* 23(1), e3002968. doi:10.1371/journal.pbio.3002968. verified (verifier: Crossref, PubMed abstract)
- [@giglio2024diverging] Giglio, L., Ostarek, M., Sharoh, D., & Hagoort, P. (2024). Diverging neural dynamics for syntactic structure building in naturalistic speaking and listening. *PNAS* 121(11), e2310766121. doi:10.1073/pnas.2310766121. verified (verifier: Crossref, PubMed; article number e2310766121 confirmed)
- [@zacharopoulos2026disentangling] Zacharopoulos, C.-N., Dehaene, S., & Lakretz, Y. (2026). Disentangling hierarchical and sequential computations during sentence processing. *Cortex* 199, 165–186. doi:10.1016/j.cortex.2026.02.004. verified (verifier: Crossref, PubMed abstract)
- [@lu2026intracranial] Lu, L., Luo, L., Li, S., Xu, N., Wang, X., Luan, G., Wang, Q., & Gao, J. (2026). Intracranial mapping of linguistic structure building during listening speech comprehension. *Imaging Neuroscience* 4. doi:10.1162/imag.a.1158. verified (verifier: Crossref, PubMed abstract; article IMAG.a.1158)
- [@zhao2025decoding] Zhao, J., Gao, R., & Brennan, J. R. (2025). Decoding the neural dynamics of headed syntactic structure building. *Journal of Neuroscience* 45(17), e2126242025. doi:10.1523/JNEUROSCI.2126-24.2025. verified (verifier: Crossref, PubMed abstract)
- [@frank2018lexical] Frank, S. L., & Yang, J. (2018). Lexical representation explains cortical entrainment during speech comprehension. *PLoS ONE* 13(5), e0197304. doi:10.1371/journal.pone.0197304. verified (verifier: Crossref, PubMed, PMC full text)
- [@kalenkovich2022frequency] Kalenkovich, E., Shestakova, A., & Kazanina, N. (2022). Frequency tagging of syntactic structure or lexical properties; a registered MEG study. *Cortex* 146, 24–38. doi:10.1016/j.cortex.2021.09.012. verified (verifier: Crossref, PubMed abstract; online Oct 2021)
- [@glushko2022overt] Glushko, A., Poeppel, D., & Steinhauer, K. (2022). Overt and implicit prosody contribute to neurophysiological responses previously attributed to grammatical processing. *Scientific Reports* 12, 14759. doi:10.1038/s41598-022-18162-3. verified (verifier: Crossref, article number 14759 confirmed; OpenAlex abstract; C3 claim qualified)
- [@burroughs2021grammatical] Burroughs, A., Kazanina, N., & Houghton, C. (2021). Grammatical category and the neural processing of phrases. *Scientific Reports* 11, 2446. doi:10.1038/s41598-021-81901-5. verified (verifier: Crossref, article number 2446 confirmed; OpenAlex abstract; C3 claim qualified)
- [@lo2022hierarchy] Lo, C.-W., Tung, T.-Y., Ke, A. H., & Brennan, J. R. (2022). Hierarchy, not lexical regularity, modulates low-frequency neural synchrony during language comprehension. *Neurobiology of Language* 3(4), 538–555. doi:10.1162/nol_a_00077. verified (verifier: Crossref, OpenAlex abstract; N = 31 Mandarin speakers confirmed)
- [@lu2023deltaband] Lu, Y., Jin, P., Ding, N., & Tian, X. (2023). Delta-band neural tracking primarily reflects rule-based chunking instead of semantic relatedness between words. *Cerebral Cortex* 33(8), 4448–4458 (online 2022). doi:10.1093/cercor/bhac354. verified (verifier: Crossref, OpenAlex abstract; online Sep 2022; finding 37 conclusion qualified)
- [@jin2020lowfrequency] Jin, P., Lu, Y., & Ding, N. (2020). Low-frequency neural activity reflects rule-based chunking during speech listening. *eLife* 9, e55613. doi:10.7554/eLife.55613. verified (verifier: Crossref, OpenAlex abstract)
- [@kaufeld2020linguistic] Kaufeld, G., Bosker, H. R., ten Oever, S., Alday, P. M., Meyer, A. S., & Martin, A. E. (2020). Linguistic structure and meaning organize neural oscillations into a content-specific hierarchy. *Journal of Neuroscience* 40(49), 9467–9475. doi:10.1523/JNEUROSCI.0302-20.2020. verified (verifier: Crossref, OpenAlex abstract; online Oct 2020)
- [@kazanina2023neurala] Kazanina, N., & Tavano, A. (2023). What neural oscillations can and cannot do for syntactic structure building. *Nature Reviews Neuroscience* 24(2), 113–128 (online 2022). doi:10.1038/s41583-022-00659-5. verified (verifier: Crossref, PubMed; online Dec 2022; position checked against the OSF preprint of the revised manuscript and the published correspondence; finding 61 and C3 corrected: the authors argue against oscillatory chunking as a structure-building mechanism)
- [@lo2023linguistic] Lo, C.-W., Henke, L., Martorell, J., & Meyer, L. (2023). When linguistic dogma rejects a neuroscientific hypothesis. *Nature Reviews Neuroscience* 24(11), 725. doi:10.1038/s41583-023-00738-1. verified (verifier: Crossref, PubMed; correspondence; content checked against the publisher preview and the authors’ reply; C3 response corrected: Lo et al. question the hierarchical premise rather than defend it)
- [@ding2023lowfrequency] Ding, N. (2023). Low-frequency neural parsing of hierarchical linguistic structures. *Nature Reviews Neuroscience* 24(12), 792. doi:10.1038/s41583-023-00749-y. verified (verifier: Crossref, PubMed; correspondence; content checked against the publisher preview and Kazanina & Tavano’s published reply, doi:10.1038/s41583-023-00750-5; C3 response qualified)
- [@kazanina2023replya] Kazanina, N., & Tavano, A. (2023). Reply to 'When linguistic dogma rejects a neuroscientific hypothesis'. *Nature Reviews Neuroscience* 24(11), 726–727. doi:10.1038/s41583-023-00739-0. verified (verifier: Crossref, PubMed; correspondence; content checked against the publisher preview; C3 response corrected: the reply defends hierarchical representation)
- [@martin2017mechanism] Martin, A. E., & Doumas, L. A. A. (2017). A mechanism for the cortical computation of hierarchical linguistic structure. *PLoS Biology* 15(3), e2000663. doi:10.1371/journal.pbio.2000663. verified (verifier: Crossref, OpenAlex abstract)
- [@frankland2015architecture] Frankland, S. M., & Greene, J. D. (2015). An architecture for encoding sentence meaning in left mid-superior temporal cortex. *PNAS* 112(37), 11732–11737. doi:10.1073/pnas.1421236112. verified (verifier: Crossref, OpenAlex abstract; finding 36 hedge restored)
- [@dehaene2015neural] Dehaene, S., Meyniel, F., Wacongne, C., Wang, L., & Pallier, C. (2015). The neural representation of sequences: from transition probabilities to algebraic patterns and linguistic trees. *Neuron* 88(1), 2–19. doi:10.1016/j.neuron.2015.09.019. verified (verifier: Crossref, PubMed abstract; quotation verbatim)
- [@pylkkanen2019neural] Pylkkänen, L. (2019). The neural basis of combinatory syntax and semantics. *Science* 366(6461), 62–66. doi:10.1126/science.aax0050. verified (verifier: Crossref, OpenAlex abstract; quotation verbatim)
- [@fedorenko2020lack] Fedorenko, E., Blank, I. A., Siegelman, M., & Mineroff, Z. (2020). Lack of selectivity for syntax relative to word meanings throughout the language network. *Cognition* 203, 104348. doi:10.1016/j.cognition.2020.104348. verified (verifier: Crossref, PubMed abstract; quotation verbatim)
- [@grodzinsky2008battle] Grodzinsky, Y., & Santi, A. (2008). The battle for Broca's region. *Trends in Cognitive Sciences* 12(12), 474–480. doi:10.1016/j.tics.2008.09.001. verified (verifier: Crossref, PubMed abstract; quotation verbatim)
- [@wilson2011syntactic] Wilson, S. M., Galantucci, S., Tartaglia, M. C., Rising, K., Patterson, D. K., Henry, M. L., Ogar, J. M., DeLeon, J., Miller, B. L., & Gorno-Tempini, M. L. (2011). Syntactic processing depends on dorsal language tracts. *Neuron* 72(2), 397–403. doi:10.1016/j.neuron.2011.09.014. verified (verifier: Crossref, PubMed abstract)
- [@skeide2016ontogeny] Skeide, M. A., & Friederici, A. D. (2016). The ontogeny of the cortical language network. *Nature Reviews Neuroscience* 17(5), 323–332. doi:10.1038/nrn.2016.23. verified (verifier: Crossref, PubMed abstract; full text not accessible)
- [@perani2011neural] Perani, D., Saccuman, M. C., Scifo, P., Anwander, A., Spada, D., Baldoli, C., Poloniato, A., Lohmann, G., & Friederici, A. D. (2011). Neural language networks at birth. *PNAS* 108(38), 16056–16061. doi:10.1073/pnas.1102991108. verified (verifier: Crossref, OpenAlex abstract)
- [@rilling2008evolution] Rilling, J. K., Glasser, M. F., Preuss, T. M., Ma, X., Zhao, T., Hu, X., & Behrens, T. E. J. (2008). The evolution of the arcuate fasciculus revealed with comparative DTI. *Nature Neuroscience* 11(4), 426–428. doi:10.1038/nn2072. verified (verifier: Crossref, PubMed abstract; online Mar 2008)
- [@musso2003broca] Musso, M., Moro, A., Glauche, V., Rijntjes, M., Reichenbach, J., Büchel, C., & Weiller, C. (2003). Broca's area and the language instinct. *Nature Neuroscience* 6(7), 774–781. doi:10.1038/nn1077. verified (verifier: Crossref, PubMed abstract; quotation verbatim)
- [@marcus2003brocas] Marcus, G. F., Vouloumanos, A., & Sag, I. A. (2003). Does Broca's play by the rules? *Nature Neuroscience* 6(7), 651–652. doi:10.1038/nn0703-651. verified (verifier: Crossref, PubMed; News and Views, editorially reviewed; standfirst checked on the publisher page)
- [@tettamanti2002neural] Tettamanti, M., Alkadhi, H., Moro, A., Perani, D., Kollias, S., & Weniger, D. (2002). Neural correlates for the acquisition of natural language syntax. *NeuroImage* 17(2), 700–709. doi:10.1006/nimg.2002.1201. verified (verifier: Crossref, PubMed abstract)
- [@tettamanti2009syntax] Tettamanti, M., Rotondi, I., Perani, D., Scotti, G., Fazio, F., Cappa, S. F., & Moro, A. (2009). Syntax without language: neurobiological evidence for cross-domain syntactic computations. *Cortex* 45(7), 825–838. doi:10.1016/j.cortex.2008.11.014. verified (verifier: Crossref, PubMed abstract; 16 native Italian speakers and quotation confirmed; online Dec 2008)
- [@moro2016impossible] Moro, A. (2016). *Impossible Languages*. MIT Press. doi:10.7551/mitpress/9780262034890.001.0001. verified (verifier: Crossref monograph record; chapter abstract "The Boundaries of Babel" supports the neurobiological claim)
- [@smith1993learning] Smith, N., Tsimpli, I.-M., & Ouhalla, J. (1993). Learning the impossible: the acquisition of possible and impossible languages by a polyglot savant. *Lingua* 91(4), 279–347. doi:10.1016/0024-3841(93)90002-E. verified (verifier: Crossref; full text paywalled, so quotations not re-checked by verifier; four undergraduate controls and pattern of results confirmed by citing literature)
- [@smith1995mind] Smith, N., & Tsimpli, I.-M. (1995). *The Mind of a Savant: Language Learning and Modularity*. Oxford: Blackwell. verified (verifier: Open Library catalogue record, LCCN 94028662, OCLC 30736539, 243 pp.; reviews in *Language* 73(4), 849–851 and *Lingua* 99(4), 263–267)
- [@moro2023large] Moro, A., Greco, M., & Cappa, S. F. (2023). Large languages, impossible languages and human brains. *Cortex* 167, 82–85. doi:10.1016/j.cortex.2023.07.003. verified (verifier: Crossref, PubMed abstract)
- [@kallini2024mission] Kallini, J., Papadimitriou, I., Futrell, R., Mahowald, K., & Potts, C. (2024). Mission: Impossible language models. *Proceedings of ACL 2024 (Long Papers)*, 14691–14714. doi:10.18653/v1/2024.acl-long.787. verified (verifier: Crossref, abstract via OpenAlex)
- [@kallini2026language] Kallini, J., & Potts, C. (2026). Language models as tools for investigating the distinction between possible and impossible natural languages. *Behavioral and Brain Sciences* 49, e211 (Open Peer Commentary on Futrell & Mahowald, "How linguistics learned to stop worrying and love the language models"). doi:10.1017/S0140525X26104737. corrected (verifier: Crossref, Cambridge Core; an Open Peer Commentary, not a target article; article number added)
- [@poeppel2005defining] Poeppel, D., & Embick, D. (2005). Defining the relation between linguistics and neuroscience. In A. Cutler (ed.), *Twenty-First Century Psycholinguistics: Four Cornerstones*, 103–118. Mahwah, NJ: Lawrence Erlbaum. verified (verifier: Open Library record of the volume, LCCN 2005040007; chapter authors, title and pages confirmed in the reference list of Poeppel 2012, PMC3498052)
- [@embick2015towards] Embick, D., & Poeppel, D. (2015). Towards a computational(ist) neurobiology of language: correlational, integrated and explanatory neurolinguistics. *Language, Cognition and Neuroscience* 30(4), 357–366 (online 2014). doi:10.1080/23273798.2014.980750. verified (verifier: Crossref, abstract via OpenAlex)
- [@poeppel2012maps] Poeppel, D. (2012). The maps problem and the mapping problem: two challenges for a cognitive neuroscience of speech and language. *Cognitive Neuropsychology* 29(1–2), 34–55. doi:10.1080/02643294.2012.710600. verified (verifier: Crossref, PubMed abstract, PMC full text)
- [@petitto2000speechlike] Petitto, L. A., Zatorre, R. J., Gauna, K., Nikelski, E. J., Dostie, D., & Evans, A. C. (2000). Speech-like cerebral activity in profoundly deaf people processing signed languages: implications for the neural basis of human language. *PNAS* 97(25), 13961–13966. doi:10.1073/pnas.97.25.13961. verified (verifier: Crossref abstract)
- [@hickok1996neurobiology] Hickok, G., Bellugi, U., & Klima, E. S. (1996). The neurobiology of sign language and its implications for the neural basis of language. *Nature* 381(6584), 699–702. doi:10.1038/381699a0. verified (verifier: Crossref, PubMed abstract)
- [@trettenbrein2021functional] Trettenbrein, P. C., Papitto, G., Friederici, A. D., & Zaccarella, E. (2021). Functional neuroanatomy of language without speech: an ALE meta-analysis of sign language. *Human Brain Mapping* 42(3), 699–712. doi:10.1002/hbm.25254. verified (verifier: Crossref abstract; quotation verbatim; online Oct 2020)
- [@matchin2022cortical] Matchin, W., İlkbaşaran, D., Hatrak, M., Roth, A., Villwock, A., Halgren, E., & Mayberry, R. I. (2022). The cortical organization of syntactic processing is supramodal: evidence from American Sign Language. *Journal of Cognitive Neuroscience* 34(2), 224–235. doi:10.1162/jocn_a_01790. verified (verifier: Crossref, PubMed abstract)
- [@senghas2004children] Senghas, A., Kita, S., & Özyürek, A. (2004). Children creating core properties of language: evidence from an emerging sign language in Nicaragua. *Science* 305(5691), 1779–1782. doi:10.1126/science.1100199. verified (verifier: Crossref, PubMed abstract; quotation verbatim)
- [@sandler2005emergence] Sandler, W., Meir, I., Padden, C., & Aronoff, M. (2005). The emergence of grammar: systematic structure in a new language. *PNAS* 102(7), 2661–2665. doi:10.1073/pnas.0405448102. verified (verifier: Crossref abstract)
- [@fedorenko2016language] Fedorenko, E., & Varley, R. (2016). Language and thought are not the same thing: evidence from neuroimaging and neurological patients. *Annals of the New York Academy of Sciences* 1369(1), 132–153. doi:10.1111/nyas.13046. verified (verifier: Crossref, PubMed abstract)
- [@fedorenko2024language] Fedorenko, E., Piantadosi, S. T., & Gibson, E. A. F. (2024). Language is primarily a tool for communication rather than thought. *Nature* 630(8017), 575–586. doi:10.1038/s41586-024-07522-w. verified (verifier: Crossref, PubMed abstract; quotations verbatim)
- [@varley2005agrammatic] Varley, R. A., Klessinger, N. J. C., Romanowski, C. A. J., & Siegal, M. (2005). Agrammatic but numerate. *PNAS* 102(9), 3519–3524. doi:10.1073/pnas.0407470102. verified (verifier: Crossref, PubMed abstract; quotation verbatim)
- [@monti2009boundaries] Monti, M. M., Parsons, L. M., & Osherson, D. N. (2009). The boundaries of language and thought in deductive inference. *PNAS* 106(30), 12554–12559. doi:10.1073/pnas.0902422106. verified (verifier: Crossref abstract)
- [@kean2026evidence] Kean, H., Fung, A., Jaggers, P., Chen, J. A., Rule, J. S., Benn, Y., Tenenbaum, J. B., Piantadosi, S. T., Varley, R. A., & Fedorenko, E. (2026). Evidence from formal logical reasoning reveals that the language of thought is not natural language. *PNAS* 123(28), e2520095123. doi:10.1073/pnas.2520095123. corrected (verifier: Crossref and OpenAlex list ten authors; Varley and Fedorenko added; article number added; abstract checked)
- [@watumull2024language] Watumull, J. (2024). Language is a "quite useless" tool: a rejoinder to Fedorenko, Piantadosi, and Gibson's "Language is primarily a tool for communication rather than thought". *Biolinguistics* 18, e15229. doi:10.5964/bioling.15229. verified (verifier: Crossref abstract; quotations verbatim; article number added)
- [@asoulin2016language] Asoulin, E. (2016). Language as an instrument of thought. *Glossa: a journal of general linguistics* 1(1), 46. doi:10.5334/gjgl.34. verified (verifier: Crossref abstract; article number 46 not present in Crossref, OpenAlex or DOAJ records)
- [@hauser2017universal] Hauser, M. D., & Watumull, J. (2017). The Universal Generative Faculty: the source of our expressive power in language, mathematics, morality, and music. *Journal of Neurolinguistics* 43, 78–94. doi:10.1016/j.jneuroling.2016.10.005. verified (verifier: Crossref; abstract not available, claim matches the title and the Semantic Scholar summary)
- [@everett2005cultural] Everett, D. L. (2005). Cultural constraints on grammar and cognition in Pirahã: another look at the design features of human language. *Current Anthropology* 46(4), 621–646. doi:10.1086/431525. verified (verifier: Crossref, abstract via OpenAlex)
- [@nevins2009piraha] Nevins, A., Pesetsky, D., & Rodrigues, C. (2009). Pirahã exceptionality: a reassessment. *Language* 85(2), 355–404. doi:10.1353/lan.0.0107. verified (verifier: Crossref abstract; quotation verbatim)
- [@futrell2016corpus] Futrell, R., Stearns, L., Everett, D. L., Piantadosi, S. T., & Gibson, E. (2016). A corpus investigation of syntactic embedding in Pirahã. *PLoS ONE* 11(3), e0145289. doi:10.1371/journal.pone.0145289. verified (verifier: Crossref; abstract via OpenAlex; quotation verbatim)
- [@martorell2026lowfrequency] Martorell, J., Mancini, S., Paz-Alonso, P. M., Carreiras, M., & Molinaro, N. (2026). Low-frequency neural responses synchronize to distinct structural rather than lexical features during sentence comprehension. bioRxiv. doi:10.64898/2026.08.10.743974. **preprint**; verified (verifier, pass p90: Crossref posted-content record, bioRxiv API; posted 16 August 2026, version 1, not peer reviewed; abstract checked, full text not read)
- [@slaats2026linguistic] Slaats, S., & Hervais-Adelman, A. (2026). Linguistic structure and probability are jointly encoded in high gamma power. bioRxiv. doi:10.64898/2026.07.21.739808. **preprint**; verified (verifier, pass p90: Crossref posted-content record, bioRxiv API; posted 22 July 2026, version 1, not peer reviewed; abstract checked, full text not read)
- [@vangelderen2024review] van Gelderen, E. (2024). Review of *Merge and the Strong Minimalist Thesis*. *Biolinguistics* 18, e14525. doi:10.5964/bioling.14525. verified (verifier, pass p90: Crossref; open-access full text read; quotations of the Element with the Element's page numbers)
- [@skeide2016brain] Skeide, M. A., Brauer, J., & Friederici, A. D. (2016). Brain functional and structural predictors of language performance. *Cerebral Cortex* 26(5), 2127–2139 (online 2015). doi:10.1093/cercor/bhv042. verified (verifier, pass p90: Crossref, PubMed abstract; quotation verbatim)
- [@lan2024large] Lan, N., Chemla, E., & Katzir, R. (2024). Large language models and the argument from the poverty of the stimulus. *Linguistic Inquiry*, advance online publication, 1–28. doi:10.1162/ling_a_00533. verified (verifier, pass p90: record from the note 10 verification; glosses checked against the HAL author manuscript hal-04840975, section 4)
