---
id: "18"
slug: modularity_tests_dissociation_complexity
title: "Testing modularity: dissociation evidence for a grammar module and for words-and-rules, the computational complexity of central processes, parser encapsulation and the social-contract exchange"
cluster: D
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, web fetch, Consensus, PubMed, Crossref, OpenAlex]
queries:
  - "Bird Lambon Ralph Seidenberg McClelland Patterson deficits in phonology and past-tense morphology"
  - "Ullman Pancheva Love Yee Swinney Hickok neural correlates of lexicon and grammar aphasia"
  - "Tyler Marslen-Wilson past tense priming left inferior frontal; phonology and neuropsychology of the English past tense"
  - "Longworth basal ganglia rule-governed language use; Meteyard lesions regular irregular past tense"
  - "Sahin Pinker Cash Schomer Halgren intracranial Broca's area lexical grammatical phonological"
  - "Gopnik Crago familial aggregation; Vargha-Khadem praxic nonverbal KE family; Watkins Dronkers behavioural analysis"
  - "van der Lely grammatical SLI; Fonteneau ERP G-SLI; Bishop Adams Norbury twins tense marking; CATALISE DLD terminology"
  - "Clahsen Almazan Williams syndrome; Thomas past tense Williams syndrome; Karmiloff-Smith how intact is intact; Brock critical review"
  - "Paterson Karmiloff-Smith cognitive modularity genetic disorders infants; residual normality"
  - "Enard molecular evolution FOXP2; Krause Neandertal FOXP2; Coop timing of selection; Maricic POU3F2; Atkinson no evidence recent selection"
  - "Pinker Jackendoff faculty of language FOXP2 section 2.8; Jackendoff Pinker reply FHC FOXP2"
  - "McCarthy Hayes frame problem; Dennett cognitive wheels; Pylyshyn robot's dilemma; Fodor fridgeons"
  - "Bylander computational complexity of abduction; Eiter Gottlob logic-based abduction; Nordh Zanuttini tractable abduction"
  - "Eiter Gottlob propositional knowledge base revision complexity Pi2P"
  - "Thagard Verbeurgt coherence constraint satisfaction NP-hard; van Rooij coherence fixed-parameter tractable negative constraints"
  - "Cherniak minimal rationality truth table 138 beliefs; Frixione tractable competence invariance thesis"
  - "van Rooij tractable cognition thesis FPT; Rich Blokpoel intractability massive modularity; Samuels complexity of cognition"
  - "Swinney lexical access context; Tabossi selective access; Duffy Morris Rayner reordered access"
  - "Frazier Fodor sausage machine; Ferreira Clifton independence of syntactic processing; Trueswell animacy; Clifton autonomy revisited"
  - "Altmann Steedman referential context; Britt argument structure; Tanenhaus visual world; Spivey; Snedeker Trueswell children; Ferreira preview"
  - "Friederici syntax-first ELAN; Steinhauer Drury ELAN critique"
  - "Cheng Holyoak pragmatic reasoning schemas; Sperber Cara Girotto relevance theory selection task; Fiddick Cosmides Tooby; Sperber Girotto rejoinder"
  - "Stone Cosmides Tooby Kroll Knight limbic social exchange; Ermer ToM; Fiddick precautions fMRI; Sugiyama Shiwiar; Carlisle Shafir cheater detection"
  - "Karmiloff-Smith beyond modularity representational redescription modularization"
related_topics: ["01", "02", "13", "14", "15", "16", "17", "19", "20", "21"]
---

# Testing modularity: dissociation evidence, central-process complexity, parser encapsulation and the social-contract exchange

## Scope

This note supplies the empirical and formal evidence for two internal debates mapped in
note 13: D1 (massive modularity versus a domain-general central system or workspace) and
D9 (the role of association inside symbolic architectures). It covers six bodies of work:

1. acquired dissociations between regular and irregular inflection (the neural case for
   Words and Rules), with the phonological-confound challenge and its replies;
2. developmental dissociations offered as evidence for a grammar module (specific language
   impairment, the KE family, Williams syndrome), with the critiques;
3. FOXP2 and the argument from a gene selected in the human lineage;
4. formal complexity results on the "central" processes Fodor called Quinean and isotropic
   (abduction, coherence, belief revision, consistency), reported as computational-level
   limits;
5. psycholinguistic tests of whether the language input system is informationally
   encapsulated;
6. the experimental exchange over social-contract reasoning, the main empirical support for
   massive modularity, with Karmiloff-Smith's developmental alternative.

Left to other notes: whether thought runs in language and aphasic dissociations between
language and arithmetic (15); object files (16); role structure in animals (17); recursive
mentalising (19); the general catalogue of counter-evidence (20). Note 02 holds the
neurobiology of syntax and the savant Christopher; note 13 holds the theoretical positions
in D1, D3 and D9, which this note does not repeat.

Framing note (charter §4.1). Single-mechanism network models of inflection (Joanisse and
Seidenberg 1999), constraint-based lexicalist parsing models, and the developmental
simulations of Thomas and Karmiloff-Smith appear only as the targets or vehicles of
challenges, in a sentence each; the weight falls on the empirical exchange and the symbolic
camp's reply. Complexity results are reported as computational-level limits, not as
probabilistic explanations. Relevance theory (Sperber) is a modularist, inferential account
inside the symbolic tradition and is reported as such.

## Key findings

Findings are numbered continuously and grouped by key question. Each group opens with a
takeaway and closes with this note's own inferences (marked) and gaps.

### KQ1. Words and rules in acquired disorders

**Takeaway.** The aphasic double dissociation between regular and irregular past tense is
real in some patients but is not robust across patients once phonological complexity is
matched. One single-mechanism group found the regular deficit vanished with matched items;
two dual-mechanism groups found it survived matching, in production and in perception.
Meanwhile, work from inside the dual-mechanism camp has disputed Ullman's mapping of the
rule system onto basal-ganglia "procedural" circuits. The status line in note 13 D9 needs
correcting: the strongest empirical challenge to the neural evidence for the dual route came
from single-mechanism researchers, and the strongest theoretical challenges to its
associative half come from inside the rule camp.

1. Ullman and colleagues reported that posterior aphasia and Alzheimer's disease impair
   irregulars more than regulars and novel verbs, and anterior aphasia and Parkinson's
   disease the reverse, mapping irregulars onto declarative memory and the "-ed" rule onto a
   fronto-basal-ganglia procedural system; Pinker and Ullman later restated the dual-route
   claim as the "past and future of the past tense". [Marr:A/I] [Evidence:lesion]
   [@ullman1997neural; @ullman2004contributions; @pinker2002past; @pinker1999words]
   Linking inference: a double dissociation between two behavioural classes is taken to
   show two separable computations, and lesion site to locate them.
2. The target of the challenge: Joanisse and Seidenberg built a single-system network in
   which damage to phonological representations impaired novel (nonce) forms most, with
   smaller effects on regular and irregular verbs that did not differ reliably, and damage
   to semantic representations impaired irregulars most, so that the dissociation need not
   imply a rule. [Marr:A] [Evidence:computational] [@joanisse1999impairments]
   [corrected by verifier]
3. Bird, Lambon Ralph, Seidenberg, McClelland and Patterson tested 10 nonfluent aphasic
   patients: their apparent regular-verb disadvantage in production disappeared when
   phonological complexity was controlled; in same-different judgements the patients were
   equally poor at hearing that *man/manned* differ and that the non-morphological pair
   *men/mend* differ, which the authors read as a central phonological deficit rather than a
   morphological one. [Marr:A] [Evidence:lesion] [@bird2003deficits]
4. Error analyses in the same 10 patients showed predominantly phonologically related errors
   that simplified the target form, and in a study of 8 nonfluent patients those with the
   largest regular-irregular gap were the most sensitive to consonant clusters and stress
   position. [Marr:A] [Evidence:lesion] [@braber2005relationship; @lambonralph2005what]
   [corrected by verifier]
5. McClelland and Patterson argued in a paired *TICS* exchange that the evidence favours
   a single, integrated mechanism for regular and irregular forms, dependent jointly on
   phonology and semantics, with gradual acquisition and graded sensitivity to phonological
   and semantic content; Pinker and Ullman defended the dual-route theory in the same
   issue. [Marr:A] [Evidence:review] [@mcclelland2002rules; @pinker2002past]
   [corrected by verifier]
6. Reply with matched items: in 20 aphasic patients, those with nonfluent agrammatic speech
   and left frontal lesions were more impaired on regulars than irregulars in production,
   reading and judgement, and fluent patients with temporal or temporo-parietal lesions
   showed the reverse; the patterns held "even when measures of frequency, phonological
   complexity, articulatory difficulty, and other factors were held constant". [Marr:A/I]
   [Evidence:lesion] [@ullman2005neural] Embick and Marantz's comment on this paper is
   covered in note 13 (D9) [@embick2005cognitive].
7. Reply from perception: four patients with left inferior frontal damage were slower to
   detect the difference between regular past and stem (*hugged/hug*) than for irregulars
   (*taught/teach*), phonologically matched pseudo-pairs (*trade/tray*) or nonwords
   (*nugged/nug*), and their degree of general phonological impairment did not correlate
   with this effect; Tyler and colleagues infer a specialised morpho-phonological parsing
   process. [Marr:A] [Evidence:lesion] [@tyler2002phonology] This directly conflicts with
   the *men/mend* result in finding 3.
8. Priming dissociations: regular and irregular past tenses dissociated in auditory priming
   after brain damage; in a larger study five nonfluent patients with left inferior frontal
   damage showed no priming from regular past to stem but significant priming for
   irregulars, while four patients with temporal damage after herpes encephalitis were
   impaired on irregulars in elicitation. [Marr:A/I] [Evidence:lesion]
   [@marslenwilson1997dissociating; @tyler2002dissociations]
9. Mixed lesion evidence: among 12 stroke patients, 6 showed a regular disadvantage when
   regulars were phonologically more complex, but only 3 kept it when complexity was closely
   matched; all 6 had ventral pars opercularis damage, and the 3 with a persisting deficit
   also had supramarginal damage. [Marr:I] [Evidence:lesion] [@meteyard2013lesions]
10. A challenge from inside the dual-mechanism camp: in patients with subcortical stroke,
    Parkinson's disease or Huntington's disease, Longworth and colleagues found no
    consistent association between striatal dysfunction and a selective regular-past
    deficit, contrary to the declarative/procedural mapping; comprehension of morphological
    structure was spared. [Marr:I] [Evidence:lesion] [@longworth2005basal]
11. Intracranial recordings from neighbouring probes in Broca's area, while patients read
    words verbatim or inflected them, showed distinct activity for lexical (about 200 ms),
    grammatical (about 320 ms) and phonological (about 450 ms) processing, identically for
    nouns and verbs; the authors describe this as a processing sequence "predicted on
    computational grounds" implemented in spatiotemporally patterned activity. [Marr:A/I]
    [Evidence:neurophysiological] [@sahin2009sequential] Linking inference: a temporally
    distinct inflection stage at the circuit level is what a separate grammatical
    computation predicts; it does not by itself show that the stage applies a rule rather
    than retrieving a stored form.
12. The inferential logic of double dissociations is itself contested: dissociations are
    taken to reveal separable components when the "subtraction" and "transparency"
    assumptions hold [@shallice1988neuropsychology]; Coltheart defines a cognitive system
    as modular "when and only when it is domain-specific", leaving Fodor's other properties
    (innateness, for example) as empirical questions for each proposed module
    [@coltheart1999modularity] [corrected by verifier]; a network demonstration showed that
    double dissociations can arise without separate modules; and Marcus argues that partly
    overlapping deficits fit "descent-with-modification" modules better than wholly
    independent ones. [Marr:A] [Evidence:theoretical] [@plaut1995double;
    @marcus2006cognitive]

*Inferences (this note).* (a) The acquired-dissociation case for two mechanisms now rests
on a subset of patients and on the matched-item and perceptual studies (findings 6 to 9),
which disagree with the Bird et al. matched-item data. The disagreement is about item
matching and patient selection, not about whether the regular deficit can ever survive
matching (finding 9 shows it sometimes does). (b) The dual-route claim at Marr's
algorithmic level (a rule over a variable plus stored exceptions) is partly separable from
the implementational claim that the rule runs in basal-ganglia procedural circuits;
finding 10 weakens the second without touching the first. (c) Correction to note 13, D9
"Status": the claim that "the strongest current challenges come from inside the rule camp,
not from associationism" is not supported as stated. The most direct empirical challenge to
the neuropsychological evidence came from single-mechanism researchers (findings 3 and 4),
met by replies (findings 6 to 9). Challenges from inside the rule camp are of two other
kinds: to the associative half of the dual route (Albright and Hayes; Embick and Marantz;
note 13 [@albright2003rules; @embick2005cognitive]) and to its procedural-memory mapping
(finding 10). Suggested status: "Unresolved; the dissociation evidence is contested by
single-mechanism accounts on phonological grounds, with partial replies; the associative
component and the neural mapping are contested from inside the rule camp."

*Gaps.* No meta-analysis of the aphasic regular-irregular dissociation with phonologically
matched items was found. The full text of Marslen-Wilson and Tyler (1997) was not read;
the patient-level details of finding 8 come from Tyler et al. (2002).

### KQ2. Developmental double dissociations

**Takeaway.** The strong developmental argument (a grammar module impaired with intelligence
spared in SLI, and spared with intelligence impaired in Williams syndrome) has not survived
in its original form. The KE family's disorder is broad, centred on orofacial sequencing,
and not grammar-specific. Williams-syndrome grammar is not better than nonverbal ability
predicts, and the regular-irregular split there failed to replicate. What remains is
narrower: claims of a grammatical subgroup of SLI with domain-specific deficits, twin
evidence that a grammatical marker is heritable independently of phonological memory, and
evidence that some core syntactic principles are present, though delayed, in Williams
syndrome.

13. Gopnik reported a "feature-blind" grammar in a family with inherited dysphasia, and
    Gopnik and Crago, testing the three-generation family (later named KE), argued that
    abstract morphology was impaired, that affected members learned inflected forms as
    unanalysed lexical items, and that the disorder was associated with a single dominant
    gene. [Marr:A] [Evidence:behavioural] [@gopnik1990feature; @gopnik1991familial]
14. In the same family, affected members failed to produce overregularisations (*digged*)
    or novel regular pasts (*plammed*) but did produce novel irregularisations
    (*crive-crove*), and showed frequency effects on regular forms; Ullman and Gopnik
    attributed this to a deficit of rules or paradigms, possibly in frontal/basal-ganglia
    procedural memory, with compensation by declarative memory. [Marr:A/I]
    [Evidence:behavioural] [@ullman1999inflectional]
15. Vargha-Khadem and colleagues found that the KE phenotype "transcends impaired
    generation of syntactical rules" and includes a striking articulatory impairment and
    deficits in intellectual, linguistic and orofacial praxic functions, concluding that
    the family "provides no support for the existence of 'grammar genes'". [Marr:A]
    [Evidence:behavioural] [@varghakhadem1995praxic]
16. Affected KE members and adult stroke aphasics had "remarkably similar profiles of
    impairment", although the aphasic patients, whose development had been normal before
    the stroke, performed significantly better on a number of tests; repetition of
    nonwords with complex articulation patterns discriminated affected from unaffected
    members. The authors suggest that the verbal and non-verbal deficits arise from a
    common impairment in sequencing movement or in procedural learning, or alternatively
    that the articulation deficit is separate from a more general verbal and non-verbal
    developmental delay. [corrected by verifier] [Marr:A] [Evidence:behavioural]
    [@watkins2002behavioural] The
    affected members show structural and functional abnormalities in motor and speech
    regions including the caudate nucleus. [Marr:I] [Evidence:neuroimaging]
    [@varghakhadem2005foxp2]
17. The causal mutation is a point mutation in the forkhead domain of FOXP2, which is also
    disrupted by a translocation in an unrelated individual (CS) with a similar disorder.
    [Marr:I] [Evidence:comparative] [@lai2001forkhead] Marcus and Fisher argue that FOXP2,
    although specific neither to the brain nor to humans, offers an entry point into the
    genetic cascades and neural pathways that contribute to speech and language.
    [Marr:I] [Evidence:review] [@marcus2003foxp2] [corrected by verifier]
18. Ullman, a dual-route theorist, himself proposed that SLI is "not specific to language":
    the procedural deficit hypothesis attributes it to abnormal frontal/basal-ganglia
    procedural memory affecting grammar and non-linguistic skills alike. [Marr:A/I]
    [Evidence:review] [@ullman2005specific; @ullman2020neurocognition]
19. Grammatical SLI: van der Lely reported a boy (AZ) with normal auditory and nonverbal
    cognitive performance and severe grammatical impairment; G-SLI children (aged 9 to 12)
    lacked the regular-over-irregular advantage of language-matched controls and showed
    frequency effects on regulars; van der Lely argues that SLI is heterogeneous and that at
    least one subgroup has an impairment specific to grammar. [Marr:A]
    [Evidence:developmental] [@vanderlely1998evidence; @vanderlely2001past;
    @vanderlely2005domain]
20. Further G-SLI evidence: an ERP study reported a selective abnormality in
    grammar-specific responses to syntactic violations with normal semantic and auditory
    responses, and a cross-modal priming study found that G-SLI children primed at the verb
    rather than at the gap in *wh*-questions, consistent with failure to build filler-gap
    dependencies. [Marr:A/I] [Evidence:developmental] [@fonteneau2008electrical;
    @marinis2007online]
21. In 173 twin pairs, impairments in verb tense marking and in phonological short-term
    memory were each significantly heritable but showed "minimal phenotypic and etiological
    overlap", suggesting different genes; Bishop concludes that most SLI has a complex,
    multifactorial basis. [Marr:A/I] [Evidence:developmental]
    [@bishop2006distinct; @bishop2006what] The 2017 CATALISE consensus replaced "SLI" with
    "developmental language disorder" and no longer requires a discrepancy with nonverbal
    ability. [Evidence:review] [@bishop2017phase]
22. Williams syndrome as the mirror image: Bellugi and colleagues describe relative
    strengths in language and face processing with profound spatial impairment; Clahsen and
    Almazan reported four English-speaking children with WS whose syntax and regular
    inflection were unimpaired while irregular inflection was error-prone, the reverse of
    SLI, and took this to support a computational system distinct from associative memory.
    [Marr:A] [Evidence:developmental] [@bellugi2000neurocognitive; @clahsen1998syntax]
23. Failed replication: with 21 WS participants and four typically developing control
    groups, Thomas and colleagues found no selective irregular deficit once verbal mental
    age was controlled, although the WS group showed lower levels of generalisation to
    novel strings. [corrected by verifier]
    [Marr:A] [Evidence:developmental] [@thomas2001past]
24. Critiques of "intact" language in WS: Karmiloff-Smith and colleagues found persistent
    deficits in French grammatical gender agreement and difficulty with embedded sentences
    despite high verbal mental age; Brock's review concludes that syntax, morphology,
    phonology and pragmatics are no better than nonverbal ability predicts, though receptive
    vocabulary is relatively good. [Marr:A] [Evidence:review]
    [@karmiloffsmith1997language; @brock2007language]
25. What survives in WS: individuals with WS showed knowledge of scope and c-command, of
    entailments and De Morgan's laws with negation and disjunction, and of their relation,
    with performance slightly below mental-age controls only on that relation, which the
    authors attribute to limited processing resources [corrected by verifier]; reflexive
    binding (a
    c-commanding antecedent) was intact in all WS participants, though pronoun constraints
    were delayed and raising was severely delayed. [Marr:C/A] [Evidence:developmental]
    [@musolino2010uncovering; @perovic2007complex]
26. Developmental-trajectory critique: WS infants did relatively well on numerosity and
    poorly on vocabulary, the reverse of the adult profile, a within-syndrome double
    dissociation across age; Karmiloff-Smith argues that adult end states do not reveal
    infant starting states and that domain-specific modules emerge through
    "modularisation" from initially domain-relevant biases. [Marr:A] [Evidence:developmental]
    [@paterson1999cognitive; @karmiloffsmith1998development] Thomas and Karmiloff-Smith argue
    that inference from developmental deficits to modular structure requires a "Residual
    Normality" assumption (the rest of the system develops normally), which their
    simulations suggest is often violated. [Marr:A] [Evidence:theoretical]
    [@thomas2002developmental]

*Inferences (this note).* (a) The KE family and Williams syndrome, the two cases most
often cited for a grammar module in the 1990s, no longer support a double dissociation
between grammar and general intelligence (findings 15, 16, 23, 24). (b) The residual
developmental case is: G-SLI as a putative grammar-specific subgroup (contested by
heterogeneity and by Ullman's own procedural account; findings 18 to 20), heritable
tense-marking deficits dissociable from phonological memory (finding 21; this shows
separable components, not a grammar module), and preserved but delayed knowledge of
structure-dependent principles such as c-command in WS (finding 25). (c) Note 02 rests its
developmental support on one savant, Christopher [@smith1993learning]. This note adds
finding 25 as the strongest current evidence that structure-dependent principles develop
in a population with low general cognitive ability, and findings 19 to 21 as contested
evidence for grammar-specific impairment. Neither is a clean double dissociation.

*Gaps.* No large replication of the G-SLI subgroup criteria by an independent group was
found. No study tested WS individuals and G-SLI children on the same structure-dependence
battery.

### KQ3. FOXP2 as a "language gene" under selection

**Takeaway.** The premise that FOXP2 underwent a recent selective sweep in modern humans
has collapsed. The two derived amino-acid changes are on the human lineage after the
split from chimpanzees but were shared with Neanderthals, and a reanalysis across diverse
human populations found no evidence of recent selection. This removes the genetic premise
from Pinker and Jackendoff's argument that a gene affecting grammar was selected in the
human lineage, but it neither supports nor dates single-step Merge, because the Chomskyan
side never tied Merge to FOXP2.

27. Enard and colleagues reported that human FOXP2 carries amino-acid changes and a pattern
    of polymorphism that "strongly suggest that this gene has been the target of selection
    during recent human evolution". [Marr:I] [Evidence:comparative] [@enard2002molecular]
28. Pinker and Jackendoff cite this as "Some genetic evidence" against the recursion-only
    hypothesis: the normal FOXP2 "diverged from the primate homologue subsequent to the
    evolutionary split between humans and chimpanzees" and "was a target of natural
    selection"; because the KE phenotype affects articulation and several domains of
    grammar, not only recursion, they argue it supports piecemeal evolution of language.
    [Marr:C/I] [Evidence:theoretical] [@pinker2005faculty] Fitch, Hauser and Chomsky assign
    FOXP2 to the broad faculty (FLB); Jackendoff and Pinker reply that its exact sequence is
    uniquely human and that selection for language is more likely than selection for
    orofacial praxis. [Marr:C] [Evidence:theoretical] [@fitch2005evolution;
    @jackendoff2005nature]
29. Neanderthal DNA carries both derived changes, on the haplotype previously linked to the
    sweep, suggesting that the changes and the sweep predate the common ancestor of about
    300,000 to 400,000 years ago. [Marr:I] [Evidence:comparative] [@krause2007derived]
    Coop and colleagues reply that the data are unlikely under that scenario and may instead
    reflect low gene flow, and that contamination may need to be ruled out. [Marr:I]
    [Evidence:comparative] [@coop2008timing]
30. A regulatory substitution in intron 8 (a POU3F2 binding site), derived in nearly all
    present-day humans but absent or polymorphic in Neanderthals, reduces transcriptional
    activation in reporter assays and was proposed as a candidate cause of a recent sweep.
    [Marr:I] [Evidence:comparative] [@maricic2013recent]
31. Reanalysing hundreds of globally distributed genomes, Atkinson and colleagues found no
    evidence of recent positive or balancing selection at FOXP2; the original signal
    "appears to have been due to sample composition". [Marr:I] [Evidence:comparative]
    [@atkinson2018evidence] Fisher, a co-discoverer of the KE mutation, described this as a
    revision of the gene's evolutionary story. [Evidence:review] [@fisher2019human]
32. Mice carrying the two human amino-acid substitutions show altered ultrasonic
    vocalisations, reduced dopamine and longer dendrites with increased plasticity in
    striatal medium spiny neurons, implicating cortico-basal-ganglia circuits; Fisher argues
    that genes such as FOXP2 are entry points into neural mechanisms rather than genes "for"
    language. [Marr:I] [Evidence:comparative] [@enard2009humanized; @fisher2017evolution]
33. Berwick and Chomsky place FOXP2 on the side of externalisation (the sensory-motor
    interface), not Merge, and argue against treating it as "the" language gene; Bolhuis
    and colleagues argue that the faculty "is likely to have emerged quite recently", some
    70,000 to 100,000 years ago, inferring the date from the archaeological record of
    symbolic objects rather than from FOXP2, which they say "cannot be regarded as 'the'
    gene 'for' language". [Marr:C/I] [Evidence:theoretical]
    [@berwick2016why; @bolhuis2014language] [corrected by verifier]

*Inferences (this note).* (a) For note 13 finding 20: Pinker and Jackendoff's genetic
argument had two premises, that the KE phenotype affects non-recursive parts of grammar
and that the normal allele was selected in the human lineage. The second is now
unsupported for recent selection (findings 29 to 31); ancient selection before the
Neanderthal split is neither established nor excluded. The first premise survives, but
the phenotype is centred on orofacial sequencing (findings 15 and 16), which Fitch, Hauser
and Chomsky already placed in FLB. The argument therefore no longer discriminates between
the piecemeal-adaptation and recursion-only hypotheses. (b) For single-step Merge (note 13,
D3; note 02): FOXP2 evidence is neutral. A derived variant shared with Neanderthals cannot
mark a change specific to *Homo sapiens* around 70,000 to 100,000 years ago, but the
Chomskyan timing never relied on it (finding 33). No gene has been linked to
hierarchical structure building as such.

*Gaps.* Ptak et al. (2009) on linkage disequilibrium at FOXP2 was located but its content
was not checked, so it is not used. The status of the intron-8 regulatory change after
Atkinson et al. (2018) was not traced further.

### KQ4. The computational complexity of central processes

**Takeaway.** There is now a body of proofs that the core computational-level problems
Fodor had in mind are intractable in general: finding a best explanation (abduction),
maximising coherence, deciding what follows from a revised belief set, and checking a
belief set for consistency. These results make the "globality" half of Fodor's argument
formal for specific, well-defined problems. They do not prove the "isotropy" half, because
no theorem defines relevance. Because complexity classes are invariant across reasonable
machine models, the limits bind every architecture, including networks, workspace
broadcast and massively modular systems, not only the language of thought.
Parameterised analyses identify when the problems become tractable: for coherence, when
the number of negative (incoherence) constraints is small; for abduction, roughly when the
knowledge base cannot express both causal links and conflicts between hypotheses.

34. The frame problem began as a technical problem in logic-based AI (how to state the
    effects of an action without listing its non-effects); Dennett recast it as the
    epistemological problem of how a system determines what is relevant to update; the
    problem was collected in Pylyshyn's *The Robot's Dilemma*; and Fodor used it in *The
    Modularity of Mind* to support the claim that central belief fixation is isotropic and
    Quinean (informationally unencapsulated), called it "Hamlet's problem" and a problem of
    inductive relevance in his 1987 essay, and later applied the term to all unencapsulated
    processes. [corrected by verifier] The technical (logical) problem
    is regarded as largely solved; the epistemological one is not, and no formal
    complexity proof of the frame problem as such exists. [Marr:C] [Evidence:theoretical]
    [@mccarthy1969philosophical; @dennett1984cognitive; @pylyshyn1987robot;
    @fodor1987modules; @fodor1983modularity; @fodor2000mind; @shanahan2016frame]
35. Abduction (finding the most plausible composite hypothesis that explains all the data)
    is NP-hard in general; choosing between incompatible hypotheses, cancellation effects
    among hypotheses and the maximum-plausibility requirement are the main sources of
    intractability; a restricted class is tractable. [Marr:C] [Evidence:formal]
    [@bylander1991computational]
36. Logic-based abduction over propositional theories is harder than deduction: with the
    basic minimality criteria the decision problems are complete for the second level of
    the polynomial hierarchy, and prioritisation raises some to the third level. [Marr:C]
    [Evidence:formal] [@eiter1995complexity] A complete classification found that
    tractability "essentially requires that the language for knowledge bases is unable to
    express both causal links and conflicts between hypotheses", generalising Bylander et
    al.; parameterised analyses map which natural parameters do and do not make abduction
    fixed-parameter tractable. [Marr:C] [Evidence:formal]
    [@nordh2008what; @fellows2012parameterized]
37. For propositional belief revision and update, deciding whether a formula follows from a
    revised knowledge base is Π2P-complete in the general case for most of the operators
    analysed; Dalal's cardinality-based operator is the exception, complete for the lower
    class P^NP[O(log n)]. Restricting to Horn knowledge bases lowers the complexity for most
    operators but not for Dalal's, and bounding the size of the update lowers it for the
    model-based operators but not for Ginsberg's syntax-based one. [corrected by verifier]
    [Marr:C] [Evidence:formal] [@eiter1992complexity]
38. Thagard and Verbeurgt formalised coherence as maximising the satisfaction of positive
    and negative constraints and compared five algorithms, one of them a network; the
    problem is NP-hard by reduction from MAX-CUT. Millgram argues from this result that
    coherence can be used only approximately and that the constraint-satisfaction account
    gives no guarantee that the most coherent theory available is true, so that it is
    inadequate as a philosophical standard of justification. [corrected by verifier]
    [Marr:C] [Evidence:formal]
    [@thagard1998coherence; @millgram2000coherence]
39. Cherniak argued that a truth-table test of the consistency of 138 logically
    independent beliefs could not be completed in the history of the universe even by an
    idealised machine, and that rationality must be "minimal": agents avoid blatant but
    not all inconsistency. [Marr:C] [Evidence:theoretical]
    [@cherniak1984computational; @cherniak1986minimal]
40. The tractable-cognition thesis holds that cognitive capacities are restricted to
    tractable functions. Van Rooij argues for replacing polynomial-time tractability with
    fixed-parameter tractability (the FPT-cognition thesis): a function is tractable if its
    super-polynomial cost can be confined to parameters that are small in the inputs the
    system actually meets. [Marr:C] [Evidence:formal]
    [@frixione2001tractable; @vanrooij2008tractable; @vanrooij2019cognition]
41. Applied to coherence: Coherence restricted to positive constraints is solvable in
    polynomial time; it is fixed-parameter tractable for the number of negative constraints
    |C−| and for the target coherence value c; it is not fixed-parameter tractable for the
    number of positive constraints unless P = NP. [Marr:C] [Evidence:formal]
    [@vanrooij2003tractable]
42. Architecture independence: by the Invariance thesis (widely accepted, but a thesis
    rather than a theorem), complexity classifications hold up to a polynomial factor
    across reasonable machine models, including neural networks; for reasonable parallel
    machines the speed-up is widely believed to be at most polynomial (a constant factor
    for a fixed number of processors), so a polynomial number of processors cannot turn an
    exponential cost into a polynomial one. [corrected by verifier] [Marr:C]
    [Evidence:formal] [@frixione2001tractable; @vanrooij2003tractable] Haselager and van
    Rappard argue that the frame problem arises for network models as well as for
    classical ones. [Marr:A] [Evidence:theoretical] [@haselager1998connectionism] The same limit applies to
    probabilistic rivals, whose central computations are intractable and are not rescued by
    approximation (stated here only as a target-limiting result).
    [Evidence:formal] [@kwisthout2011bayesian]
43. Massive modularity does not escape: Samuels argues that tractability arguments give no
    reason to prefer massive modularity to a rationalist architecture with a general
    processor; Rich, Blokpoel, de Haan and van Rooij prove that massive modularity, like
    adaptive-toolbox and resource-rational proposals, only relocates intractability from
    the cognitive to the evolutionary level (finding a tractable modular architecture is
    itself intractable). [Marr:C] [Evidence:formal]
    [@samuels2005complexity; @rich2020how] Van Rooij and colleagues prove that, even under
    idealised conditions, learning from data a program of bounded size that behaves
    human-like non-negligibly better than chance (their AI-by-Learning problem) is
    intractable (no learning mechanism solves it in polynomial time for arbitrary data
    distributions unless NP ⊆ BPP), and that this holds even if the learned program
    itself runs in polynomial time; the limit binds the acquisition of such systems by
    learning, not their run-time computation. [corrected by verifier] [Marr:C] [Evidence:formal]
    [@vanrooij2024reclaiming]
44. Workspace and relevance: Shanahan and Baars propose that parallel specialists competing
    for global broadcast solve the relevance problem without serial search, and Samuels
    argues that the "many problems of cognitive relevance" are not special difficulties for
    classical computationalism. [Marr:A] [Evidence:theoretical]
    [@shanahan2005applying; @samuels2010classical]

*Inferences (this note).* (a) *Formal or not?* The results formalise "globality" for
specific problems: when the acceptability of a belief depends on its fit with the whole
set (coherence), on the best overall explanation (abduction) or on what survives revision,
the general problem is NP-hard or harder (findings 35 to 39). They do not formalise
"isotropy", that any belief may be relevant to any other, because relevance has no
agreed formal definition (finding 34). Fodor's argument thus becomes a family of
conditional theorems: if belief fixation computes these functions over unrestricted
inputs, it is intractable unless P = NP (or the polynomial hierarchy collapses). (b)
*Every architecture.* The theorems are computational-level and invariant across
architectures (finding 42), so they bind a classical central processor, a global
workspace, a massively modular system (finding 43) and networks alike. The frame problem
is not a special embarrassment for the LoT; the workspace proposal (finding 44) is an
algorithmic proposal whose tractability would still need proof for the function it
computes. (c) *Which parameters?* For coherence, the number of incoherence relations
(finding 41); for abduction, the absence of either expressible conflicts or expressible
causal chains, and parameter combinations studied by Fellows et al. (finding 36); for
revision, Horn-form belief bases and small updates (finding 37). (d) *Answer to note 13,
D1, "what would decide it (i)".* Half decided: for the general problems there is no
tractable exact algorithm unless P = NP, for any architecture. The open half is
empirical: whether the parameters that confine intractability (for example the number of
active incoherence constraints) are small in real belief revision. That is a measurable
question, not a reason for pessimism about classical computation in particular.

*Gaps.* No complexity result was found for a formal model of relevance-sensitive belief
revision that builds in a relevance relation (as opposed to coherence or abduction). The
Eiter and Gottlob (1992) abstract was not retrieved; finding 37 rests on secondary
statements of the result. The parameterised results of Fellows et al. (2012) were checked
only at the level of the abstract.

### KQ5. Encapsulation of the language input system

**Takeaway.** Fodor's paradigm input module was the language processor. The early
evidence (exhaustive lexical access; garden paths unaffected by plausibility) supported
encapsulation. Later work showed that referential context, plausibility and visual context
can affect attachment decisions within a few hundred milliseconds. The interactive
challenge came first from a symbolic but "weakly interactive" model (Altmann and Steedman),
in which the parser proposes structures and context selects among them. The resulting
picture is graded: structure-building looks autonomous, while selection among the
structures built is not encapsulated. This gives D1 a second test domain besides vision.

45. Cross-modal priming showed that both meanings of an ambiguous word were facilitated
    immediately after it, even in a strongly biasing context, with only the appropriate
    meaning facilitated a few syllables later: evidence for exhaustive, context-independent
    lexical access followed by post-access selection. [Marr:A] [Evidence:behavioural]
    [@swinney1979lexical]
46. Challenge and refinement: when the context primed a salient feature of the dominant
    meaning, only that meaning was facilitated (selective access); in reading, context
    altered the relative availability of meanings without preventing access to the
    dominant one ("reordered access"). [Marr:A] [Evidence:behavioural]
    [@tabossi1988accessing; @duffy1988lexical]
47. The "sausage machine" proposed two stages: a preliminary phrase packager with a narrow
    window that builds local phrases, and a sentence structure supervisor that combines
    them; eye-movement studies then documented garden paths predicted by minimal attachment
    and late closure. [Marr:A] [Evidence:behavioural]
    [@frazier1978sausage; @frazier1982making]
48. Ferreira and Clifton found that readers showed garden-path difficulty on reduced
    relatives whether the head noun was animate or inanimate (an implausible agent) and
    that discourse context did not prevent minimal-attachment effects, and concluded that
    syntactic processing is initially independent of semantic and discourse information.
    [Marr:A] [Evidence:behavioural] [@ferreira1986independence]
49. Trueswell, Tanenhaus and Garnsey re-ran the animacy comparison with stronger
    constraints and found immediate animacy effects, interpreting them in a constraint-based
    framework (here the target); Clifton and colleagues re-ran it again and found initial
    difficulty at the *by*-phrase regardless of animacy, consistent with serial,
    syntax-first parsing. [Marr:A] [Evidence:behavioural]
    [@trueswell1994semantic; @clifton2003use]
50. Referential context: Altmann and Steedman showed that a context supplying two possible
    referents for a definite noun phrase shifted prepositional-phrase attachment towards the
    noun-modifier reading, contrary to minimal attachment; their model is symbolic and only
    "weakly" interactive, with context choosing among analyses the parser proposes.
    [Marr:A] [Evidence:behavioural] [@altmann1988interaction] Clifton and Ferreira replied
    that the data are consistent with the garden-path theory and questioned the semantic
    claims behind referential support; Britt found that referential context affected
    attachment for verbs with optional arguments but not for verbs with obligatory
    arguments. [Marr:A] [Evidence:behavioural] [@clifton1989ambiguity; @britt1994interaction]
51. The visual-world challenge: with head-mounted eye tracking while listeners followed
    instructions such as "Put the apple on the towel in the box", a visual display with two
    apples eliminated the garden-path looks to the empty towel that a one-apple display
    produced; the authors concluded that visual context "mediated syntactic processing, even
    during the earliest moments of language processing". [Marr:A] [Evidence:behavioural]
    [@tanenhaus1995integration] A full report of two experiments replicated the effect:
    eye movements showed that the initial interpretation of the ambiguous phrase was the
    one consistent with the visual context, and the second experiment used prerecorded
    speech to rule out prosodic differences and experimenter demand. [corrected by verifier]
    [Evidence:behavioural] [@spivey2002eye]
52. Limits of the visual-world challenge: five-year-olds relied exclusively on verb bias
    in their final interpretations, whereas adults combined verb bias with the
    two-referent scene, although the children's eye movements showed an emerging
    sensitivity to the scene; the authors read this developmental pattern as support for
    a constraint-based lexicalist account [corrected by verifier]; and garden-path looks were obtained only
    with a preview of the display and with displays containing few objects, suggesting
    that listeners use preview to anticipate. [Marr:A] [Evidence:developmental]
    [Evidence:behavioural] [@snedeker2004developing; @ferreira2013language]
53. Neurophysiology: a syntax-first model placed an early left-anterior negativity for
    phrase-structure violations before semantic integration; a review of the ELAN
    literature raised serious issues about the reliability and validity of the findings,
    showed how baseline problems and contextual factors can contribute to early effects in
    word-category-violation studies, and concluded that the functional significance of the
    ELAN remains largely unclear, while stating that it does not claim to have falsified
    the ELAN; the ERP evidence for an encapsulated first syntactic stage is therefore
    uncertain rather than refuted. [corrected by verifier] [Marr:A/I]
    [Evidence:neurophysiological] [@friederici2002towards; @steinhauer2012early]

*Inferences (this note).* (a) Lexical access shows a robust modular signature for
balanced and dominant meanings (finding 45), qualified by context effects on relative
availability (finding 46). (b) For syntax, context and visual scene affect *which*
analysis is pursued within a few hundred milliseconds (findings 50 to 52), so a strong
claim that the parser's output selection is encapsulated is not supported. The weakly
interactive model keeps a symbolic parser that generates structured analyses
autonomously, which is compatible with encapsulation of structure-building but not of
selection. (c) For D1, the language system thus resembles vision as reviewed in note 13
(finding 16 there) only in part: lexical access and structure generation look modular,
but ambiguity resolution draws on world knowledge and perception. Encapsulation is graded
across stages, not a property of the whole input system.

*Gaps.* No study was found that separates, within one paradigm, the time course of
structure generation from that of selection among structures. The full text of Ferreira,
Foucart and Engelhardt (2013) was not read.

### KQ6. The experimental basis of massive modularity: the social-contract exchange

**Takeaway.** The social-contract content effect in the Wason selection task is robust: it
recurs across studies, across cultures, and in neural dissociations. What is contested is
the inference to a dedicated cheater-detection module. The rivals are learned pragmatic
schemas, relevance-guided comprehension (proposed from inside the modularist camp by
Sperber), and the logical form of deontic rules. Neural dissociations between social
contracts and precautions are the strongest support, but they rest on one lesion case and
two imaging studies. Karmiloff-Smith's account of modularisation through development is
the main alternative to innate modules. On this evidence D1 remains unresolved, with
specialisation established and its innateness, encapsulation and number contested.

54. Background: on the abstract selection task few people select the falsifying cards
    (P and not-Q); some thematic contents such as a drinking-age rule improve performance.
    [Marr:A] [Evidence:behavioural] [@wason1968reasoning; @griggs1982elusive]
55. Cheng and Holyoak proposed pragmatic reasoning schemas, sets of rules induced for
    classes of goals such as permission and obligation; an abstract permission rule
    improved performance over an arbitrary concrete rule, which they took as evidence for
    a schema free of specific content. [Marr:A] [Evidence:behavioural]
    [@cheng1985pragmatic]
56. Cosmides proposed that social-contract algorithms, including a cheater detector, were
    selected for social exchange; she reported facilitation for unfamiliar social
    contracts and, for "switched" contracts, choices that detect cheaters rather than
    logically falsifying cases; Cosmides and Tooby elaborated the account. [Marr:C/A]
    [Evidence:behavioural] [@cosmides1989logic; @cosmides1992cognitive] Cheng and Holyoak
    replied that permission schemas explain these data without a specialised evolved
    mechanism. [Marr:A] [Evidence:theoretical] [@cheng1989natural]
57. Perspective effects: which cards people select depends on whose perspective they take
    (for example employer or employee), as cheater detection predicts and a content-free
    logic does not; Manktelow and Over gave a related account in terms of social roles and
    utilities. [Marr:A] [Evidence:behavioural]
    [@gigerenzer1992domain; @manktelow1991social]
58. From inside the modularist camp, Sperber, Cara and Girotto argued that selections in
    all true versions of the task result from relevance-guided comprehension: people derive
    testable consequences of the rule in order of accessibility and stop when expectations
    of relevance are met; with suitable rule-context pairs, correct performance can be
    elicited "in any conceptual domain", as four experiments corroborated. [Marr:A]
    [Evidence:behavioural] [@sperber1995relevance]
59. Fiddick, Cosmides and Tooby replied that relevance theory cannot explain a range of
    content effects predicted in advance by social-contract and hazard-management theories;
    in experiments where the theories diverge, the domain-specific systems "override
    content-general relevance factors"; they propose a principle of pre-emptive specificity
    (specialised systems pre-empt general ones when inputs fit their conditions).
    [Marr:C/A] [Evidence:behavioural] [@fiddick2000interpretation]
60. Sperber and Girotto rejoined with two experiments, arguing that Fiddick et al. had
    mixed the true selection task with a simpler categorisation task, and concluded that
    the extensive use of selection tasks "should be discontinued". [Marr:A]
    [Evidence:behavioural] [@sperber2002use]
61. Fodor argued that deontic conditionals and their indicative controls differ in
    logical structure, so that the cheater-detection effect is "a materials artifact"
    predicted without assumptions about cognitive architecture; Beaman replied.
    [Marr:C/A] [Evidence:theoretical] [@fodor2000why; @beaman2002why]
62. Carlisle and Shafir obtained the pattern attributed to cheater detection (good
    performance with standard rules, poor with switched rules) in problems with no
    cheater-detection context, and poor performance in some cheater-detection problems;
    they question the need for a specialised module. [Marr:A] [Evidence:behavioural]
    [@carlisle2005questioning]
63. Cosmides, Barrett and Tooby report tests showing that deontic rules as a class do not
    elicit violation search: performance rises only when violations of social-exchange
    rules would reveal intentional cheating, not when violations are accidental, do not
    benefit the violator, or cheating is difficult. [Marr:C/A] [Evidence:behavioural]
    [@cosmides2010adaptive] Shiwiar hunter-horticulturalists were as accurate at cheater
    detection as Harvard undergraduates and as poor on descriptive conditionals.
    [Marr:A] [Evidence:comparative] [@sugiyama2002cross]
64. Neural dissociation: patient R.M., with bilateral limbic damage (orbitofrontal cortex,
    temporal pole, amygdala), performed significantly worse on social-contract than on
    precaution rules matched for form and difficulty, compared with controls and other
    brain-damaged patients. [Marr:A/I] [Evidence:lesion] [@stone2002selective] Imaging
    studies found different activations for social contracts and precautions, with
    theory-of-mind regions engaged only by social exchange; behavioural studies found a
    systematic distinction between the two kinds of deontic rule. [Marr:I]
    [Evidence:neuroimaging] [Evidence:behavioural]
    [@fiddick2005social; @ermer2006theory; @fiddick2004domains]
65. Karmiloff-Smith's alternative: in *Beyond Modularity* (with a *BBS* précis and
    commentaries), she argues that the mind does not begin with prespecified modules:
    domain-specific predispositions give development a small "kickstart" and modules
    emerge through development ("modularisation"), while representational redescription
    makes information that is in a cognitive system progressively explicit knowledge to
    that system. [Marr:A] [Evidence:theoretical]
    [@karmiloffsmith1992beyond; @karmiloffsmith1994precis] [corrected by verifier]
66. Inside the symbolic camp, Samuels's "library model" (a general processor over innate
    domain-specific bodies of information) accommodates content effects without massive
    modularity, and Sperber's and Carruthers's versions of massive modularity differ from
    Cosmides and Tooby's on what a module is (note 13, D1). [Marr:A] [Evidence:theoretical]
    [@samuels1998evolutionary; @sperber1994modularity; @carruthers2006architecture]

*Inferences (this note).* (a) Status of the evidence. The content effect is replicated
(findings 54 to 57, 63). The inference to a cheater-detection module is contested, with
evidence on both sides (findings 58 to 62 against; 59, 63 and 64 for). The neural
dissociation rests on a single patient and two imaging studies, and is unreplicated as a
lesion finding. Note 13's label ("contested in interpretation") is correct for the
module claim, but the effect itself should be marked as replicated, and Carlisle and
Shafir (2005) as a challenge to the claim that the effect needs a cheater-detection
context. (b) Even if a social-exchange specialisation is granted, it shows
domain-specific inference, which Samuels's library model and Fodor's modest modularity
can accommodate. It does not show that *all* central cognition is modular, which is what
massive modularity claims. (c) Empirical status of D1, combining KQ1 to KQ6: specialised
systems exist at the input level (lexical access, structure generation) and probably for
some content domains (social exchange). The developmental route to evidence for innate,
encapsulated modules is much weaker than in the 1990s (KQ2). Complexity results bind any
architecture and do not favour massive modularity (KQ4). D1 remains unresolved. The
evidence now favours a mixed architecture of specialised and general systems, with the
origin of specialisation (innate module or developmental modularisation) open.

*Gaps.* No independent replication of the R.M. dissociation in another patient was found.
No preregistered replication of the social-contract effect was located; an OSF
registration for a conceptual replication was seen in search results but its results
were not available and it is not cited.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------|------|--------|
| ullman1997neural | Past-tense production and reading | Aphasic, Alzheimer's, Parkinson's, Huntington's patients | Regular, irregular, novel verbs | Double dissociation by lesion and disease | Rule vs lexicon separable; rule in procedural circuits | A/I | contested |
| bird2003deficits | Production; same-different judgement | 10 nonfluent aphasics | Regulars vs irregulars matched for phonological complexity; *man/manned* vs *men/mend* | Regular disadvantage vanished when matched; equal failure on morphological and non-morphological pairs | Regular deficit may be phonological, not rule-based | A | contested |
| ullman2005neural | Production, reading, judgement | 20 aphasics | Frequency, phonological complexity and articulation held constant | Frontal: regular < irregular; temporal: reverse | Dissociation survives matching | A/I | contested |
| tyler2002phonology | Speeded same-different | 4 left frontal patients | *hugged/hug* vs *trade/tray*, *taught/teach*, nonwords | Slowest on regular pairs; not predicted by phonological deficit | Specialised morpho-phonological parsing | A | contested |
| tyler2002dissociations | Auditory priming; elicitation | 5 nonfluent LIFG, 4 HSE patients | Regular vs irregular past-stem priming | No regular priming in LIFG group; irregular deficit in HSE group | Separable regular and irregular routes | A/I | replicated (with marslenwilson1997dissociating) |
| meteyard2013lesions | Production with lesion mapping | 12 stroke patients | Phonological complexity matched vs unmatched | Regular deficit in 6 unmatched, 3 matched | Partial survival of dissociation; lesion-specific | I | single study |
| longworth2005basal | Elicitation and priming | Subcortical stroke, PD, HD | Striatal dysfunction | No consistent selective regular deficit | Rule not tied to basal ganglia | I | single study |
| sahin2009sequential | Intracranial LFP + fMRI | Epilepsy patients | Read verbatim vs inflect | Lexical ~200, grammatical ~320, phonological ~450 ms in Broca's area | Distinct grammatical stage in circuit timing | A/I | single study |
| gopnik1991familial | Morphology tests | KE family | Tense, number, derivation | Abstract morphology impaired | Grammar-specific inherited deficit (claimed) | A | contested |
| varghakhadem1995praxic | Neuropsychological battery | KE family | Linguistic, nonverbal, orofacial praxis | Broad phenotype incl. articulation, IQ, praxis | No support for "grammar genes" | A | replicated (watkins2002behavioural) |
| lai2001forkhead | Positional cloning | KE family; patient CS | Mapping SPCH1; translocation | FOXP2 forkhead point mutation | Single gene with speech/language phenotype, not grammar-specific | I | replicated |
| vanderlely1998evidence | Case study | Child AZ (G-SLI) | Grammar vs auditory vs nonverbal tests | Normal auditory/nonverbal; severe grammar deficit | Grammar-specific developmental deficit (claimed) | A | single study |
| bishop2006distinct | Twin study | 173 twin pairs | Tense marking vs nonword repetition | Both heritable; minimal overlap | Separable heritable components | A/I | single study |
| clahsen1998syntax | Syntax and inflection tests | 4 WS children | Regular vs irregular, syntax | Syntax and regulars intact; irregular errors | Computational system spared (claimed) | A | failed replication (thomas2001past) |
| thomas2001past | Past-tense elicitation | 21 WS; 4 TD groups | Verbal mental age control | No selective irregular deficit | Delay, not dissociation | A | single study |
| musolino2010uncovering | Truth-value judgement | WS, MA-matched children, adults | Negation, disjunction, c-command, De Morgan | Knowledge present in all groups | Structure-dependent principles despite low IQ | C/A | single study (cf. perovic2007complex) |
| paterson1999cognitive | Infant looking; vocabulary | WS and Down syndrome infants and adults | Numerosity vs vocabulary across age | Profiles reversed between infancy and adulthood | Adult end states do not reveal start states | A | single study |
| krause2007derived | Ancient DNA | Neanderthals | Sequence of FOXP2 | Both derived changes shared | Changes predate 300-400 kya split | I | contested (coop2008timing) |
| atkinson2018evidence | Population-genetic reanalysis | Hundreds of global genomes | Tests for recent selection | No recent positive or balancing selection | Removes "recent sweep" premise | I | single study |
| bylander1991computational | Complexity proof | Formal | Hypothesis interactions | Best-explanation abduction NP-hard; restricted class tractable | Global belief fixation intractable in general | C | formal result |
| thagard1998coherence | Complexity proof + algorithms | Formal | Coherence as constraint satisfaction | NP-hard (MAX-CUT) | Coherence-based acceptance intractable in general | C | formal result |
| vanrooij2003tractable | Parameterised complexity | Formal | Parameters of Coherence | FPT in number of negative constraints | Tractable if incoherences are few | C | formal result |
| swinney1979lexical | Cross-modal priming | Adults | Biasing context; probe timing | Both meanings primed at offset | Exhaustive, encapsulated lexical access | A | contested (tabossi1988accessing) |
| ferreira1986independence | Eye tracking | Adults | Animacy; discourse context | Garden paths despite semantic cues | Syntax initially autonomous | A | contested (trueswell1994semantic; clifton2003use) |
| altmann1988interaction | Reading with discourse context | Adults | One vs two referents | Context reverses attachment preference | Weak interaction within a symbolic parser | A | replicated, with limits (britt1994interaction) |
| tanenhaus1995integration | Visual-world eye tracking | Adults | One- vs two-referent displays | Garden-path looks eliminated | Visual context in early syntactic decisions | A | replicated (spivey2002eye); qualified (ferreira2013language) |
| cosmides1989logic | Wason selection task | Adults | Social contract vs descriptive; switched rules | Facilitation; cheater-relevant choices | Content-specific inference | C/A | replicated (effect); contested (module) |
| sperber1995relevance | Wason selection task | Adults | Relevance-manipulated rule-context pairs | Correct performance in non-deontic domains | Effects explained by relevance-guided comprehension | A | contested (fiddick2000interpretation) |
| stone2002selective | Lesion case | Patient R.M. | Social contract vs precaution | Selective social-contract deficit | Separable social-exchange reasoning | A/I | single study |
| sugiyama2002cross | Adapted selection task | Shiwiar | Social exchange vs descriptive | Cheater detection at Harvard levels | Species-typical specialisation | A | single study |

## Challenges and responses

- **Phonological confound in aphasic dissociations.** Challenge: regular deficits in
  nonfluent aphasia disappear with phonologically matched items and match deficits on
  non-morphological pairs [@bird2003deficits; @braber2005relationship;
  @lambonralph2005what]; target model [@joanisse1999impairments]. Response: dissociations
  persist with matched items in production, reading and judgement [@ullman2005neural] and
  in perception, without correlation with phonological deficit [@tyler2002phonology]; a
  lesion study finds partial persistence [@meteyard2013lesions]. Status: contested.
- **Procedural-memory mapping.** Challenge from inside the dual-route camp: no consistent
  striatal association with regular deficits [@longworth2005basal]. Response: the
  declarative/procedural model treats the frontal component, including Broca's area, as
  part of the procedural system [@ullman2004contributions]; intracranial timing supports a
  distinct grammatical stage in Broca's area [@sahin2009sequential]. Status: the
  algorithmic claim survives better than the basal-ganglia mapping.
- **KE family not grammar-specific.** Challenge: [@varghakhadem1995praxic;
  @watkins2002behavioural]. Response: Gopnik and Ullman describe a rule or paradigm deficit
  with compensatory memorisation [@ullman1999inflectional]; Pinker and Jackendoff accept a
  broad phenotype and use it against the recursion-only hypothesis [@pinker2005faculty].
  Status: the grammar-specific reading is not supported.
- **SLI heterogeneity.** Challenge: SLI has a multifactorial basis and nonverbal-discrepancy
  criteria have been dropped [@bishop2006what; @bishop2017phase]; Ullman argues SLI is not
  language-specific [@ullman2005specific]. Response: a grammatical subgroup with normal
  auditory and nonverbal performance exists [@vanderlely2005domain;
  @fonteneau2008electrical]. Status: contested.
- **Williams syndrome.** Challenge: failed replication of the irregular deficit
  [@thomas2001past]; language no better than nonverbal ability [@brock2007language;
  @karmiloffsmith1997language]; developmental-trajectory and residual-normality arguments
  [@paterson1999cognitive; @thomas2002developmental]. Response: core structural principles
  are present though delayed [@musolino2010uncovering; @perovic2007complex]. Status: the
  "intact grammar, impaired cognition" claim is not supported; a weaker claim about
  structure-dependent principles survives.
- **FOXP2 selection.** Challenge: [@krause2007derived; @atkinson2018evidence]. Response:
  gene flow or contamination could explain the Neanderthal data [@coop2008timing]; a
  human-specific regulatory change remains a candidate [@maricic2013recent]. Status: the
  recent-sweep premise is unsupported.
- **Complexity of central processes.** Challenge to Fodor's pessimism from inside the
  classical camp: tractability arguments do not favour modularity [@samuels2005complexity];
  relevance problems are not special to classical computation [@samuels2010classical].
  Response (this note's reading of the formal results): the general problems are
  intractable for every architecture, so the issue is parameterisation, not architecture
  [@vanrooij2008tractable; @rich2020how].
- **Encapsulation of parsing.** Challenge: referential and visual context effects
  [@altmann1988interaction; @tanenhaus1995integration]; animacy effects
  [@trueswell1994semantic], with the constraint-based lexicalist model as the target.
  Response: data consistent with garden-path theory [@clifton1989ambiguity;
  @clifton2003use]; argument structure limits context effects [@britt1994interaction];
  children's final interpretations do not use referential scenes, although their eye
  movements show an emerging sensitivity to them, a pattern the authors take to support
  the constraint-based lexicalist account [@snedeker2004developing]
  [corrected by verifier]; visual-world effects
  depend on preview [@ferreira2013language]. Status: strong encapsulation of selection
  rejected; autonomy of structure generation open.
- **Social-contract module.** Challenges: pragmatic schemas [@cheng1985pragmatic;
  @cheng1989natural]; relevance [@sperber1995relevance; @sperber2002use]; logical form of
  deontic rules [@fodor2000why]; effect without cheater context [@carlisle2005questioning].
  Responses: [@fiddick2000interpretation; @cosmides2010adaptive; @stone2002selective;
  @ermer2006theory; @beaman2002why]. Status: effect replicated; module contested.

## Internal debates

- **Dual route versus single grammar (D9).** Pinker and Ullman: a symbolic rule plus an
  associative lexicon [@pinker1999words; @pinker2002past]. Embick and Marantz: every past
  tense is built by the grammar, irregulars additionally consulting memorised lists of the
  stems that take a given affix or stem change rather than being stored as unanalysed
  wholes; Albright and Hayes: multiple stochastic rules with no analogical route (note 13)
  [@embick2005cognitive; @albright2003rules] [corrected by verifier]. The aphasic evidence here (KQ1) bears on
  whether regular and irregular forms dissociate, not on whether irregulars are stored or
  derived by minor rules, so it does not decide this internal debate.
- **Where the rule system lives.** Declarative/procedural mapping to fronto-striatal
  circuits [@ullman2004contributions] versus fronto-temporal morpho-phonological parsing
  without a basal-ganglia requirement [@tyler2002phonology; @longworth2005basal].
- **Gradual adaptation versus FLN and single-step Merge (D3).** Pinker and Jackendoff used
  FOXP2 for piecemeal selection [@pinker2005faculty; @jackendoff2005nature]; Fitch, Hauser
  and Chomsky assign it to FLB [@fitch2005evolution]; Berwick and Chomsky to
  externalisation [@berwick2016why]. The collapse of the recent-sweep evidence weakens the
  first position without strengthening the second (KQ3).
- **Massive modularity, modest modularity and the library model (D1).** Cosmides and Tooby
  [@cosmides1992cognitive]; Sperber, who is a massive modularist but explains selection-task
  effects by relevance [@sperber1994modularity; @sperber1995relevance]; Carruthers
  [@carruthers2006architecture]; Fodor's non-modular central system [@fodor1983modularity;
  @fodor2000mind]; Samuels's library model [@samuels1998evolutionary].
- **Tractability.** Fodor's pessimism about classical central processes [@fodor2000mind]
  versus the tractable-cognition programme, which accepts intractability of general
  problems and seeks parameters [@vanrooij2008tractable; @vanrooij2019cognition], and
  Samuels's argument that tractability does not favour modularity
  [@samuels2005complexity].
- **Garden-path autonomy versus weak interaction.** Frazier, Fodor, Clifton and Ferreira
  [@frazier1978sausage; @ferreira1986independence; @clifton2003use] versus Altmann and
  Steedman [@altmann1988interaction]: both symbolic, differing on whether context can
  select among parser-proposed analyses.
- **Innate modules versus modularisation.** Karmiloff-Smith's neuroconstructivism, which
  keeps innate domain-relevant biases but denies innate domain-specific modules
  [@karmiloffsmith1992beyond; @karmiloffsmith1998development], against nativist readings
  of developmental disorders [@vanderlely2005domain; @clahsen1998syntax].

## Open questions

- In nonfluent aphasic patients selected without regard to their regular-irregular
  profile, does a regular deficit survive matching for phonological complexity, and in
  what proportion of patients? (A preregistered multi-site study with shared item sets
  would settle the conflict between [@bird2003deficits] and [@ullman2005neural].)
- Do patients with a regular-past deficit also fail on regular plural and third-person
  *-s* matched for phonology? If they do, a deficit tied to the affixation operation over a
  variable would be supported; if not, a form-specific phonological deficit.
- Does the intracranial grammatical stage [@sahin2009sequential] differ in latency or site
  for regular and irregular inflection of the same stems?
- Do G-SLI children and WS individuals tested on the same battery of structure-dependence,
  c-command and inflection tasks show a crossed pattern, once each group is matched to
  controls on both verbal and nonverbal ability?
- Is there any locus at which an allele affects hierarchical structure building
  (for example acceptability of centre-embedded or crossing dependencies) without affecting
  articulation or general cognition?
- In naturalistic belief revision, how many active incoherence constraints does a revision
  involve? If the number is small and bounded, fixed-parameter algorithms for coherence
  [@vanrooij2003tractable] would make Fodor's globality problem tractable in practice.
- Can a formal relevance relation be defined for which relevance-sensitive belief revision
  is provably intractable, or provably fixed-parameter tractable in a cognitively
  plausible parameter?
- Within one visual-world experiment, can the generation of a structure (measured by
  anticipatory looks licensed only by syntax) be shown to precede and be unaffected by the
  referential context that later selects among structures?
- Does a second patient with orbitofrontal or temporal-pole damage replicate R.M.'s
  selective social-contract deficit, with precaution reasoning spared, on a task other
  than the selection task?
- Do children show the social-contract advantage before they show permission-schema
  effects on matched non-exchange permissions, as an innate module predicts and
  developmental modularisation does not?

## Sources

All entries: verification status `unverified` (pending the verifier). The note after each
entry records what this agent checked.

- [@albright2003rules] Albright, A., & Hayes, B. (2003). Rules vs. analogy in English past tenses: A computational/experimental study. *Cognition*, 90(2), 119–161. https://doi.org/10.1016/S0010-0277(03)00146-X — verified (Crossref and PubMed 14599751 match; abstract: multiple stochastic rules and no analogy, against both the dual-mechanism and the purely analogical model)
- [@altmann1988interaction] Altmann, G., & Steedman, M. (1988). Interaction with context during human sentence processing. *Cognition*, 30(3), 191–238. https://doi.org/10.1016/0010-0277(88)90020-0 — verified (Crossref, PubMed 3215002 and Edinburgh research record match; abstract argues for an incremental architecture in which context selects among the parser's alternative analyses; the one- versus two-referent result as reported in Spivey et al. 2002 and in Steedman and Altmann's 1989 reply)
- [@atkinson2018evidence] Atkinson, E. G., Audesse, A. J., Palacios, J. A., Bobo, D. M., Webb, A. E., Ramachandran, S., & Henn, B. M. (2018). No evidence for recent selection at FOXP2 among diverse human populations. *Cell*, 174(6), 1424–1435.e15. https://doi.org/10.1016/j.cell.2018.06.048 — verified (Crossref; PubMed 30078708 abstract checked; online August 2018)
- [@beaman2002why] Beaman, C. P. (2002). Why are we good at detecting cheaters? A reply to Fodor. *Cognition*, 83(2), 215–220. https://doi.org/10.1016/S0010-0277(01)00169-X — verified (Crossref; PubMed 11869725 abstract: Fodor's variant improves performance independently of domain and cannot account for the cheater-detection effect; pages 215–220, discussion 221)
- [@bellugi2000neurocognitive] Bellugi, U., Lichtenberger, L., Jones, W., Lai, Z., & St. George, M. (2000). The neurocognitive profile of Williams syndrome: A complex pattern of strengths and weaknesses. *Journal of Cognitive Neuroscience*, 12(Suppl. 1), 7–29. https://doi.org/10.1162/089892900561959 — verified (Crossref; PubMed 10953231 abstract checked; the published title carries the part number "I.")
- [@berwick2016why] Berwick, R. C., & Chomsky, N. (2016). *Why Only Us: Language and Evolution*. MIT Press. https://doi.org/10.7551/mitpress/9780262034241.001.0001 — verified (Crossref monograph record; FOXP2 position confirmed by the authors' own account of the book, "The Siege of Paris", *Inference*, 2019: they "argued against the thesis that FOXP2 is the gene for language" and place it in externalisation)
- [@bird2003deficits] Bird, H., Lambon Ralph, M. A., Seidenberg, M. S., McClelland, J. L., & Patterson, K. (2003). Deficits in phonology and past-tense morphology: What's the connection? *Journal of Memory and Language*, 48(3), 502–526. https://doi.org/10.1016/S0749-596X(02)00538-7 — verified (Crossref; five-author list and abstract checked in the published PDF on J. L. McClelland's site)
- [@bishop2006distinct] Bishop, D. V. M., Adams, C. V., & Norbury, C. F. (2006). Distinct genetic influences on grammar and phonological short-term memory deficits: Evidence from 6-year-old twins. *Genes, Brain and Behavior*, 5(2), 158–169. https://doi.org/10.1111/j.1601-183X.2005.00148.x — verified (Crossref; PubMed 16507007 abstract checked; online 2005)
- [@bishop2006what] Bishop, D. V. M. (2006). What causes specific language impairment in children? *Current Directions in Psychological Science*, 15(5), 217–221. https://doi.org/10.1111/j.1467-8721.2006.00439.x — verified (Crossref; OpenAlex abstract checked)
- [@bishop2017phase] Bishop, D. V. M., Snowling, M. J., Thompson, P. A., Greenhalgh, T., & CATALISE-2 consortium. (2017). Phase 2 of CATALISE: A multinational and multidisciplinary Delphi consensus study of problems with language development: Terminology. *Journal of Child Psychology and Psychiatry*, 58(10), 1068–1080. https://doi.org/10.1111/jcpp.12721 — verified (Crossref; OpenAlex abstract states that DLD "does not require a mismatch between verbal and nonverbal ability"; online 2017)
- [@bolhuis2014language] Bolhuis, J. J., Tattersall, I., Chomsky, N., & Berwick, R. C. (2014). How could language have evolved? *PLoS Biology*, 12(8), e1001934. https://doi.org/10.1371/journal.pbio.1001934 — verified (Crossref; Europe PMC full text: the dating is hedged ("is likely to have emerged") and inferred from the symbolic archaeological record, and FOXP2 "cannot be regarded as 'the' gene 'for' language"; finding 33 qualified)
- [@braber2005relationship] Braber, N., Patterson, K., Ellis, K., & Lambon Ralph, M. A. (2005). The relationship between phonological and morphological deficits in Broca's aphasia: Further evidence from errors in verb inflection. *Brain and Language*, 92(3), 278–287. https://doi.org/10.1016/j.bandl.2004.05.012 — verified (Crossref; PubMed 15721960 abstract checked: the same 10 patients as Bird et al. 2003)
- [@britt1994interaction] Britt, M. A. (1994). The interaction of referential ambiguity and argument structure in the parsing of prepositional phrases. *Journal of Memory and Language*, 33(2), 251–283. https://doi.org/10.1006/jmla.1994.1013 — verified (Crossref; result checked against Spivey et al. 2002, *Cognitive Psychology* 45, 447–481, which reports that referential contexts were ineffective for verbs with obligatory goal arguments such as *put*)
- [@brock2007language] Brock, J. (2007). Language abilities in Williams syndrome: A critical review. *Development and Psychopathology*, 19(1), 97–127. https://doi.org/10.1017/S095457940707006X — verified (Crossref; PubMed 17241486 abstract checked)
- [@bylander1991computational] Bylander, T., Allemang, D., Tanner, M. C., & Josephson, J. R. (1991). The computational complexity of abduction. *Artificial Intelligence*, 49(1–3), 25–60. https://doi.org/10.1016/0004-3702(91)90005-5 — verified (Crossref; abstract of the book-chapter version on Cambridge Core, identical in substance, matches finding 35)
- [@carlisle2005questioning] Carlisle, E., & Shafir, E. (2005). Questioning the cheater-detection hypothesis: New studies with the selection task. *Thinking & Reasoning*, 11(2), 97–122. https://doi.org/10.1080/13546780442000079 — verified (Crossref; OpenAlex abstract checked)
- [@carruthers2006architecture] Carruthers, P. (2006). *The Architecture of the Mind: Massive Modularity and the Flexibility of Thought*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780199207077.001.0001 — verified (Crossref monograph record; OpenAlex abstract checked)
- [@cheng1985pragmatic] Cheng, P. W., & Holyoak, K. J. (1985). Pragmatic reasoning schemas. *Cognitive Psychology*, 17(4), 391–416. https://doi.org/10.1016/0010-0285(85)90014-3 — verified (Crossref; PubMed 4064622; abstract-permission-rule facilitation confirmed in Holyoak and Cheng's 1995 *Thinking & Reasoning* paper)
- [@cheng1989natural] Cheng, P. W., & Holyoak, K. J. (1989). On the natural selection of reasoning theories. *Cognition*, 33(3), 285–313. https://doi.org/10.1016/0010-0277(89)90031-0 — verified (Crossref; PubMed 2605884; content confirmed in Holyoak and Cheng 1995: social contracts are special cases of permission and obligation schemas, and an abstract precaution rule facilitated performance)
- [@cherniak1984computational] Cherniak, C. (1984). Computational complexity and the universal acceptance of logic. *Journal of Philosophy*, 81(12), 739–758. https://doi.org/10.2307/2026030 — verified (Crossref; JSTOR scan on the author's site confirms vol. 81, no. 12, pp. 739–758; pp. 739–748 read, with the truth-table intractability argument on pp. 743–745; the 138-proposition figure was confirmed in the book version, Cherniak 1986, p. 93)
- [@cherniak1986minimal] Cherniak, C. (1986). *Minimal Rationality*. Cambridge, MA: MIT Press. x + 161 pp. ISBN 0-262-03122-1; no DOI. — corrected (Library of Congress LCCN 86007497 confirms author, title, publisher, date and extent; the DOI previously reported for this book, 10.1086/289479, belongs to Stich's review in *Philosophy of Science* 56(1), 171–173; that review quotes the 138-proposition example from p. 93, not p. 143 n. 3)
- [@clahsen1998syntax] Clahsen, H., & Almazan, M. (1998). Syntax and morphology in Williams syndrome. *Cognition*, 68(3), 167–198. https://doi.org/10.1016/S0010-0277(98)00049-3 — verified (Crossref lists first author only; PubMed 9852664 lists both authors; abstract checked)
- [@clifton1989ambiguity] Clifton, C., Jr., & Ferreira, F. (1989). Ambiguity in context. *Language and Cognitive Processes*, 4(3–4), SI77–SI103. https://doi.org/10.1080/01690968908406364 — verified (Crossref; OpenAlex abstract checked)
- [@clifton2003use] Clifton, C., Jr., Traxler, M. J., Mohamed, M. T., Williams, R. S., Morris, R. K., & Rayner, K. (2003). The use of thematic role information in parsing: Syntactic processing autonomy revisited. *Journal of Memory and Language*, 49(3), 317–334. https://doi.org/10.1016/S0749-596X(03)00070-6 — verified (Crossref lists first author only; six authors confirmed in the Semantic Scholar record; abstract not retrieved, result checked against citing papers)
- [@coltheart1999modularity] Coltheart, M. (1999). Modularity and cognition. *Trends in Cognitive Sciences*, 3(3), 115–120. https://doi.org/10.1016/S1364-6613(99)01289-9 — verified (Crossref; PubMed 10322463 abstract: a cognitive system is modular when and only when it is domain-specific; the abstract does not discuss dissociation logic, so finding 12 now cites it only for the definition)
- [@coop2008timing] Coop, G., Bullaughey, K., Luca, F., & Przeworski, M. (2008). The timing of selection at the human FOXP2 gene. *Molecular Biology and Evolution*, 25(7), 1257–1259. https://doi.org/10.1093/molbev/msn091 — verified (Crossref and PubMed 18413354 match; abstract: data unlikely under the pre-split selection scenario, possibly consistent with low gene flow; further controls may be needed to rule out contamination)
- [@cosmides1989logic] Cosmides, L. (1989). The logic of social exchange: Has natural selection shaped how humans reason? Studies with the Wason selection task. *Cognition*, 31(3), 187–276. https://doi.org/10.1016/0010-0277(89)90023-1 — verified (Crossref and PubMed 2743748 match; full text on the CEP site confirms unfamiliar standard and switched social contracts, with not-P & Q choices on switched rules)
- [@cosmides1992cognitive] Cosmides, L., & Tooby, J. (1992). Cognitive adaptations for social exchange. In J. H. Barkow, L. Cosmides, & J. Tooby (Eds.), *The Adapted Mind* (pp. 163–228). Oxford University Press. https://doi.org/10.1093/oso/9780195060232.003.0004 — verified (Crossref chapter record, pp. 163–228; chapter text on the CEP site checked)
- [@cosmides2010adaptive] Cosmides, L., Barrett, H. C., & Tooby, J. (2010). Adaptive specializations, social exchange, and the evolution of human intelligence. *Proceedings of the National Academy of Sciences*, 107(Suppl. 2), 9007–9014. https://doi.org/10.1073/pnas.0914623107 — verified (Crossref and PubMed 20445099 match; abstract supports finding 63)
- [@dennett1984cognitive] Dennett, D. C. (1984). Cognitive wheels: The frame problem of AI. In C. Hookway (Ed.), *Minds, Machines and Evolution* (pp. 129–151). Cambridge University Press. Reprinted in Pylyshyn (Ed.) 1987. — verified (Wellcome Collection and CiNii catalogue records list "Cognitive wheels: the frame problem of AI" by Daniel Dennett in Hookway (Ed.), CUP 1984; Tufts Digital Library record hdl:10427/56704 dates it 1984; pp. 129–151 as cited in Shanahan & Baars 2005, *Cognition* 98, though one listing gives 129–152; essay text checked for the relevance framing)
- [@duffy1988lexical] Duffy, S. A., Morris, R. K., & Rayner, K. (1988). Lexical ambiguity and fixation times in reading. *Journal of Memory and Language*, 27(4), 429–446. https://doi.org/10.1016/0749-596X(88)90066-6 — verified (Crossref; reordered-access model and subordinate-bias result confirmed via Leinenger et al. 2017, *JML*; original abstract not read)
- [@eiter1992complexity] Eiter, T., & Gottlob, G. (1992). On the complexity of propositional knowledge base revision, updates, and counterfactuals. *Artificial Intelligence*, 57(2–3), 227–270. https://doi.org/10.1016/0004-3702(92)90018-S — verified (Crossref; abstract via OpenAlex record of the PODS version; operator-by-operator results checked in Nebel's survey, which reproduces Eiter and Gottlob's table: Dalal's operator is P^NP[O(log n)]-complete, not Π2P-complete; claim qualified in finding 37)
- [@eiter1995complexity] Eiter, T., & Gottlob, G. (1995). The complexity of logic-based abduction. *Journal of the ACM*, 42(1), 3–42. https://doi.org/10.1145/200836.200838 — verified (Crossref; OpenAlex abstract matches finding 36)
- [@embick2005cognitive] Embick, D., & Marantz, A. (2005). Cognitive neuroscience and the English past tense: Comments on the paper by Ullman et al. *Brain and Language*, 93(2), 243–247. https://doi.org/10.1016/j.bandl.2004.10.003 — verified (Crossref and PubMed 15781308, comment, no abstract; content checked against the authors' March 2000 draft: Verb-[past] built by the grammar for all verbs, irregulars also consult stored stem lists; internal-debates wording qualified)
- [@enard2002molecular] Enard, W., Przeworski, M., Fisher, S. E., Lai, C. S. L., Wiebe, V., Kitano, T., Monaco, A. P., & Pääbo, S. (2002). Molecular evolution of FOXP2, a gene involved in speech and language. *Nature*, 418(6900), 869–872. https://doi.org/10.1038/nature01025 — verified (Crossref and PubMed 12192408 match; quoted phrase is in the abstract)
- [@enard2009humanized] Enard, W., Gehre, S., Hammerschmidt, K., Hölter, S. M., Blass, T., Somel, M., et al. (2009). A humanized version of Foxp2 affects cortico-basal ganglia circuits in mice. *Cell*, 137(5), 961–971. https://doi.org/10.1016/j.cell.2009.03.041 — verified (Crossref and PubMed 19490899 match; abstract supports finding 32)
- [@ermer2006theory] Ermer, E., Guerin, S. A., Cosmides, L., Tooby, J., & Miller, M. B. (2006). Theory of mind broad and narrow: Reasoning about social exchange engages ToM areas, precautionary reasoning does not. *Social Neuroscience*, 1(3–4), 196–219. https://doi.org/10.1080/17470910600989771 — verified (Crossref and PubMed 18633788 match; abstract supports finding 64)
- [@fellows2012parameterized] Fellows, M. R., Pfandler, A., Rosamond, F. A., & Rümmele, S. (2012). The parameterized complexity of abduction. *Proceedings of the AAAI Conference on Artificial Intelligence*, 26(1), 743–749. https://doi.org/10.1609/aaai.v26i1.8224 — verified (Crossref, AAAI-12 proceedings vol. 26; Crossref's 2021 date is the OJS deposit; abstract checked; Mahmood et al. 2019, arXiv:1906.00703, describe it as starting the parameterised classification)
- [@ferreira1986independence] Ferreira, F., & Clifton, C., Jr. (1986). The independence of syntactic processing. *Journal of Memory and Language*, 25(3), 348–368. https://doi.org/10.1016/0749-596X(86)90006-9 — verified (Crossref; abstract and animate/inanimate reduced-relative conditions read in the authors' posted PDF)
- [@ferreira2013language] Ferreira, F., Foucart, A., & Engelhardt, P. E. (2013). Language processing in the visual world: Effects of preview, visual complexity, and prediction. *Journal of Memory and Language*, 69(3), 165–182. https://doi.org/10.1016/j.jml.2013.06.001 — verified (Crossref; abstract read in the authors' posted PDF: garden-path effect only with preview and relatively few objects)
- [@fiddick2000interpretation] Fiddick, L., Cosmides, L., & Tooby, J. (2000). No interpretation without representation: The role of domain-specific representations and inferences in the Wason selection task. *Cognition*, 77(1), 1–79. https://doi.org/10.1016/S0010-0277(00)00085-8 — verified (Crossref and PubMed 10980253 match; abstract supports finding 59)
- [@fiddick2004domains] Fiddick, L. (2004). Domains of deontic reasoning: Resolving the discrepancy between the cognitive and moral reasoning literatures. *Quarterly Journal of Experimental Psychology Section A*, 57(3), 447–474. https://doi.org/10.1080/02724980343000332 — verified (Crossref and PubMed 15204136 match; abstract: systematic distinction between social contracts and precautions)
- [@fiddick2005social] Fiddick, L., Spampinato, M. V., & Grafman, J. (2005). Social contracts and precautions activate different neurological systems: An fMRI investigation of deontic reasoning. *NeuroImage*, 28(4), 778–786. https://doi.org/10.1016/j.neuroimage.2005.05.033 — verified (Crossref and PubMed 15994098 match; abstract: different activations for social contracts and precautions)
- [@fisher2017evolution] Fisher, S. E. (2017). Evolution of language: Lessons from the genome. *Psychonomic Bulletin & Review*, 24(1), 34–40. https://doi.org/10.3758/s13423-016-1112-8 — verified (Crossref, online 2016, issue 2017; PubMed 27432000; full text: genes as entry points, "gene for language" accounts unconstructive)
- [@fisher2019human] Fisher, S. E. (2019). Human genetics: The evolving story of FOXP2. *Current Biology*, 29(2), R65–R67. https://doi.org/10.1016/j.cub.2018.11.047 — verified (Crossref and PubMed 30668952 match; dispatch abstract: new study finds no evidence of recent adaptive evolution at FOXP2)
- [@fitch2005evolution] Fitch, W. T., Hauser, M. D., & Chomsky, N. (2005). The evolution of the language faculty: Clarifications and implications. *Cognition*, 97(2), 179–210. https://doi.org/10.1016/j.cognition.2005.02.005 — verified (Crossref and PubMed 16112662 match; full text: FOXP2 is a candidate for FLB but not FLN)
- [@fodor1983modularity] Fodor, J. A. (1983). *The Modularity of Mind*. MIT Press. https://doi.org/10.7551/mitpress/4737.001.0001 — verified (Crossref monograph record; content as summarised in the SEP frame-problem entry)
- [@fodor1987modules] Fodor, J. A. (1987). Modules, frames, fridgeons, sleeping dogs, and the music of the spheres. In J. L. Garfield (Ed.), *Modularity in Knowledge Representation and Natural-Language Understanding* (pp. 25–36). MIT Press. https://doi.org/10.7551/mitpress/4735.003.0005 — verified (Crossref chapter record in Garfield (Ed.), pp. 25–36; also printed in Pylyshyn (Ed.) 1987, pp. 139–149; content checked via the SEP entry and Lormand's quotations: "Hamlet's problem", fridgeons, inductive relevance; the isotropy/Quineanness link is sourced to Fodor 1983 and 2000, finding 34 reworded)
- [@fodor2000mind] Fodor, J. A. (2000). *The Mind Doesn't Work That Way: The Scope and Limits of Computational Psychology*. MIT Press. https://doi.org/10.7551/mitpress/4627.001.0001 — verified (Crossref monograph record; publisher description checked)
- [@fodor2000why] Fodor, J. (2000). Why we are so good at catching cheaters. *Cognition*, 75(1), 29–32. https://doi.org/10.1016/S0010-0277(99)00077-3 — verified (Crossref and PubMed 10815776 match; abstract: "a materials artifact")
- [@fonteneau2008electrical] Fonteneau, E., & van der Lely, H. K. J. (2008). Electrical brain responses in language-impaired children reveal grammar-specific deficits. *PLoS ONE*, 3(3), e1832. https://doi.org/10.1371/journal.pone.0001832 — verified (Crossref and PubMed 18347740 match; abstract: selective impairment of grammar-specific ERP responses in G-SLI, non-grammar-specific and low-level auditory responses normal)
- [@frazier1978sausage] Frazier, L., & Fodor, J. D. (1978). The sausage machine: A new two-stage parsing model. *Cognition*, 6(4), 291–325. https://doi.org/10.1016/0010-0277(78)90002-1 — verified (Crossref; Semantic Scholar abstract: first-stage parser assigns lexical and phrasal nodes to substrings of roughly six words, second stage links the phrasal packages)
- [@frazier1982making] Frazier, L., & Rayner, K. (1982). Making and correcting errors during sentence comprehension: Eye movements in the analysis of structurally ambiguous sentences. *Cognitive Psychology*, 14(2), 178–210. https://doi.org/10.1016/0010-0285(82)90008-1 — verified (Crossref; abstract not displayed, but OpenAlex text index for the record matches "minimal attachment", "late closure", "garden path" and "eye movements")
- [@friederici2002towards] Friederici, A. D. (2002). Towards a neural basis of auditory sentence processing. *Trends in Cognitive Sciences*, 6(2), 78–84. https://doi.org/10.1016/S1364-6613(00)01839-8 — verified (Crossref and PubMed 15866191 match; abstract: temporal analyses support syntax-first models, syntactic structure building precedes semantic processes; ELAN details not checked in the full text)
- [@frixione2001tractable] Frixione, M. (2001). Tractable competence. *Minds and Machines*, 11(3), 379–397. https://doi.org/10.1023/A:1017503201702 — verified (Crossref; abstract via Consensus: resource limitations pertain to a theory of competence; van Rooij's 2003 dissertation, read, attributes to Frixione the polynomial-time (P-Cognition) thesis, the Invariance thesis and the point that parallel machines give at most a polynomial speed-up)
- [@gigerenzer1992domain] Gigerenzer, G., & Hug, K. (1992). Domain-specific reasoning: Social contracts, cheating, and perspective change. *Cognition*, 43(2), 127–171. https://doi.org/10.1016/0010-0277(92)90060-U — verified (Crossref and PubMed 1617917 match; abstract: perspective change in bilateral-cheating contracts turns P & not-Q into not-P & Q selections; employer/employee example not checked in the full text)
- [@gopnik1990feature] Gopnik, M. (1990). Feature-blind grammar and dysphasia. *Nature*, 344(6268), 715. https://doi.org/10.1038/344715a0 — verified (Crossref and PubMed 2330028, a one-page letter, no abstract; the 1990 Nature correspondence it drew ("Speech and language defects"; Gopnik, "Genetic basis of grammar defect") and Vargha-Khadem et al. 1995, which cites it, confirm it concerns the inherited family disorder)
- [@gopnik1991familial] Gopnik, M., & Crago, M. B. (1991). Familial aggregation of a developmental language disorder. *Cognition*, 39(1), 1–50. https://doi.org/10.1016/0010-0277(91)90058-C — verified (Crossref and PubMed 1934976 match; abstract: three-generation family, abstract morphology impaired, single dominant gene suggested, inflected forms learned as unanalysed items)
- [@griggs1982elusive] Griggs, R. A., & Cox, J. R. (1982). The elusive thematic-materials effect in Wason's selection task. *British Journal of Psychology*, 73(3), 407–420. https://doi.org/10.1111/j.2044-8295.1982.tb01823.x — verified (Crossref; OpenAlex abstract: two failures to replicate thematic facilitation, improvement in Expt 3 for a rule within subjects' experience, read as memory cueing)
- [@haselager1998connectionism] Haselager, W. F. G., & van Rappard, J. F. H. (1998). Connectionism, systematicity, and the frame problem. *Minds and Machines*, 8(2), 161–179. https://doi.org/10.1023/A:1008281603611 — verified (Crossref; publisher PDF on the VU research portal read: the frame problem is "no less serious" for connectionism than for classical cognitive science)
- [@jackendoff2005nature] Jackendoff, R., & Pinker, S. (2005). The nature of the language faculty and its implications for evolution of language (Reply to Fitch, Hauser, and Chomsky). *Cognition*, 97(2), 211–225. https://doi.org/10.1016/j.cognition.2005.04.006 — verified (Crossref; FOXP2 passage read in the PDF on Pinker's site, p. 215-216: exact sequence uniquely human; selection for language "far more likely" than for orofacial praxis)
- [@joanisse1999impairments] Joanisse, M. F., & Seidenberg, M. S. (1999). Impairments in verb morphology after brain injury: A connectionist model. *Proceedings of the National Academy of Sciences*, 96(13), 7592–7597. https://doi.org/10.1073/pnas.96.13.7592 — verified (Crossref and PubMed 10377460 match; PMC22131 text: phonological damage impaired nonwords most, regulars and irregulars did not differ reliably; semantic damage impaired irregulars most; finding 2 qualified)
- [@karmiloffsmith1992beyond] Karmiloff-Smith, A. (1992). *Beyond Modularity: A Developmental Perspective on Cognitive Science*. MIT Press. https://doi.org/10.7551/mitpress/1579.001.0001 — verified (Crossref monograph record and OpenAlex publisher description; positions checked against the 1994 BBS précis abstract, which speaks of domain-specific predispositions, not domain-relevant biases; finding 65 reworded)
- [@karmiloffsmith1994precis] Karmiloff-Smith, A. (1994). Précis of *Beyond Modularity: A Developmental Perspective on Cognitive Science*. *Behavioral and Brain Sciences*, 17(4), 693–707. https://doi.org/10.1017/S0140525X00036621 — verified (Crossref; OpenAlex abstract: no prespecified modules, gradual modularisation, domain-specific predispositions as a kickstart, representational redescription)
- [@karmiloffsmith1997language] Karmiloff-Smith, A., Grant, J., Berthoud, I., Davies, M., Howlin, P., & Udwin, O. (1997). Language and Williams syndrome: How intact is "intact"? *Child Development*, 68(2), 246–262. https://doi.org/10.2307/1131848 — verified (Crossref and PubMed 9180000 match; PubMed confirms pp. 246-262; abstract: French gender-assignment deficits despite high verbal mental age, difficulty with embedded sentences)
- [@karmiloffsmith1998development] Karmiloff-Smith, A. (1998). Development itself is the key to understanding developmental disorders. *Trends in Cognitive Sciences*, 2(10), 389–398. https://doi.org/10.1016/S1364-6613(98)01230-3 — verified (Crossref and PubMed 21227254 match; abstract: neuroconstructivism, modularisation, domain-relevant starting points becoming domain-specific)
- [@krause2007derived] Krause, J., Lalueza-Fox, C., Orlando, L., Enard, W., Green, R. E., Burbano, H. A., et al. (2007). The derived FOXP2 variant of modern humans was shared with Neandertals. *Current Biology*, 17(21), 1908–1912. https://doi.org/10.1016/j.cub.2007.10.008 — verified (Crossref, OpenAlex and PubMed 17949978 match, 13 authors; abstract: both derived changes on the swept haplotype in Neandertals, predating the common ancestor of about 300,000-400,000 years ago)
- [@kwisthout2011bayesian] Kwisthout, J., Wareham, T., & van Rooij, I. (2011). Bayesian intractability is not an ailment that approximation can cure. *Cognitive Science*, 35(5), 779–784. https://doi.org/10.1111/j.1551-6709.2011.01182.x — verified (Crossref and PubMed 21609357 match, no abstract; OpenAlex text index matches "NP-hard", "most probable" and "approximation"; cited only as a limiting result on a rival framework)
- [@lai2001forkhead] Lai, C. S. L., Fisher, S. E., Hurst, J. A., Vargha-Khadem, F., & Monaco, A. P. (2001). A forkhead-domain gene is mutated in a severe speech and language disorder. *Nature*, 413(6855), 519–523. https://doi.org/10.1038/35097076 — verified (Crossref and PubMed 11586359 match; abstract: forkhead-domain point mutation in KE, FOXP2 disrupted by translocation in CS)
- [@lambonralph2005what] Lambon Ralph, M. A., Braber, N., McClelland, J. L., & Patterson, K. (2005). What underlies the neuropsychological pattern of irregular > regular past-tense verb production? *Brain and Language*, 93(1), 106–119. https://doi.org/10.1016/j.bandl.2004.09.001 — verified (Crossref and PubMed 15766772 match; abstract: N = 8 nonfluent patients, those with the largest regular-irregular discrepancy more sensitive to clusters and stress; whether they are distinct from Bird et al.'s 10 is not stated, so "further" was dropped from finding 4)
- [@longworth2005basal] Longworth, C. E., Keenan, S. E., Barker, R. A., Marslen-Wilson, W. D., & Tyler, L. K. (2005). The basal ganglia and rule-governed language use: Evidence from vascular and degenerative conditions. *Brain*, 128(3), 584–596. https://doi.org/10.1093/brain/awh387 — verified (Crossref lists first author only; PubMed 15659423 lists all five; abstract: no consistent association between striatal dysfunction and selective regular-past impairment; normal morphological activation in comprehension)
- [@manktelow1991social] Manktelow, K. I., & Over, D. E. (1991). Social roles and utilities in reasoning with deontic conditionals. *Cognition*, 39(2), 85–105. https://doi.org/10.1016/0010-0277(91)90039-7 — verified (Crossref and PubMed 1934982 match; abstract: selections depend on utilities of the agent and actor of a permission rule, favouring mental models over schema theories)
- [@marcus2003foxp2] Marcus, G. F., & Fisher, S. E. (2003). FOXP2 in focus: What can genes tell us about speech and language? *Trends in Cognitive Sciences*, 7(6), 257–262. https://doi.org/10.1016/S1364-6613(03)00104-9 — verified (Crossref and PubMed 12804692 match; abstract: FOXP2, not specific to brain or species, is an entry point into genetic cascades and neural pathways; the quoted phrase "gene for grammar" could not be checked in the full text and was removed from finding 17)
- [@marcus2006cognitive] Marcus, G. F. (2006). Cognitive architecture and descent with modification. *Cognition*, 101(2), 443–465. https://doi.org/10.1016/j.cognition.2006.04.009 — verified (Crossref and PubMed 16750185 match; abstract: sui generis modularity incompatible with co-occurring deficits, descent-with-modification modularity compatible)
- [@maricic2013recent] Maricic, T., Günther, V., Georgiev, O., Gehre, S., Ćurlin, M., Schreiweis, C., et al. (2013). A recent evolutionary change affects a regulatory element in the human FOXP2 gene. *Molecular Biology and Evolution*, 30(4), 844–852. https://doi.org/10.1093/molbev/mss271 — verified (Crossref and PubMed 23197593 match, 17 authors; online 28 Nov 2012, issue April 2013; abstract: intron-8 POU3F2 site derived in nearly all present-day humans, absent or polymorphic in Neandertals, plausible candidate for a recent sweep)
- [@marinis2007online] Marinis, T., & van der Lely, H. K. J. (2007). On-line processing of wh-questions in children with G-SLI and typically developing children. *International Journal of Language & Communication Disorders*, 42(5), 557–582. https://doi.org/10.1080/13682820601058190 — verified (Crossref and PubMed 17729146 match; abstract: 14 G-SLI children aged 10;2–17;2 showed cross-modal picture priming only at the verb, age and vocabulary controls at the gap; supports finding 20)
- [@marslenwilson1997dissociating] Marslen-Wilson, W. D., & Tyler, L. K. (1997). Dissociating types of mental computation. *Nature*, 387(6633), 592–594. https://doi.org/10.1038/42456 — verified (Crossref and PubMed 9177345 match; abstract: regular and irregular past tense are 'supported by different neural systems, which can become dissociated by damage to the brain'; the abstract does not name the paradigm, so the priming detail in finding 8 was not checked against the full text)
- [@mccarthy1969philosophical] McCarthy, J., & Hayes, P. J. (1969). Some philosophical problems from the standpoint of artificial intelligence. In B. Meltzer & D. Michie (Eds.), *Machine Intelligence 4* (pp. 463–502). Edinburgh University Press. — verified (J. McCarthy's Stanford article page gives *Machine Intelligence 4*, eds. B. Meltzer & D. Michie, Edinburgh University Press, 1969, pp. 463–502, and the SEP bibliography matches; the 1981 reprint in *Readings in Artificial Intelligence*, pp. 431–450, is https://doi.org/10.1016/B978-0-934613-03-3.50033-7 per Crossref; SEP §2 credits this paper with the frame problem in its technical form)
- [@mcclelland2002rules] McClelland, J. L., & Patterson, K. (2002). Rules or connections in past-tense inflections: What does the evidence rule out? *Trends in Cognitive Sciences*, 6(11), 465–472. https://doi.org/10.1016/S1364-6613(02)01993-9 — verified (Crossref and PubMed 12457897 match; the abstract claims more than 'does not rule out': the evidence supports gradual acquisition, graded phonological and semantic sensitivity and 'a single, integrated mechanism'; finding 5 rewritten)
- [@meteyard2013lesions] Meteyard, L., Price, C. J., Woollams, A. M., & Aydelott, J. (2013). Lesions impairing regular versus irregular past tense production. *NeuroImage: Clinical*, 3, 438–449. https://doi.org/10.1016/j.nicl.2013.10.005 — verified (Crossref and PubMed 24273726 match; abstract confirms a regular disadvantage in 6 of 12 patients when unmatched and 3 when phonological complexity was closely matched, left ventral pars opercularis damage in all 6 and left ventral supramarginal damage in the 3)
- [@millgram2000coherence] Millgram, E. (2000). Coherence: The price of the ticket. *Journal of Philosophy*, 97(2), 82–93. https://doi.org/10.2307/2678447 — verified (Crossref, OpenAlex and the Philosophy Documentation Center record, alternate DOI 10.5840/jphil200097216, confirm 97(2), 82–93, February 2000; full text not read; the OpenAlex summary and Thagard's reply, 'Coherence: The price is right', *Southern Journal of Philosophy*, 2012, describe the argument as concerning usability by approximation and the lack of any guarantee that the most coherent theory is true; finding 38 qualified)
- [@musolino2010uncovering] Musolino, J., Chunyo, G., & Landau, B. (2010). Uncovering knowledge of core syntactic and semantic principles in individuals with Williams syndrome. *Language Learning and Development*, 6(2), 126–161. https://doi.org/10.1080/15475440903507772 — verified (Crossref; OpenAlex abstract: knowledge of scope and c-command, of entailments and De Morgan's laws, and of their relation is present in all three groups; WS performance slightly depressed relative to MA controls only on the relation; finding 25 qualified)
- [@nordh2008what] Nordh, G., & Zanuttini, B. (2008). What makes propositional abduction tractable. *Artificial Intelligence*, 172(10), 1245–1284. https://doi.org/10.1016/j.artint.2008.02.001 — verified (Crossref; abstract via Consensus record contains the quoted sentence verbatim and says it generalises an observation by Bylander et al. for set-covering abduction)
- [@paterson1999cognitive] Paterson, S. J., Brown, J. H., Gsödl, M. K., Johnson, M. H., & Karmiloff-Smith, A. (1999). Cognitive modularity and genetic disorders. *Science*, 286(5448), 2355–2358. https://doi.org/10.1126/science.286.5448.2355 — verified (Crossref and PubMed 10600749 match; abstract: WS infants do well on numerosity and poorly on language, adults the reverse, a within-syndrome double dissociation)
- [@perovic2007complex] Perovic, A., & Wexler, K. (2007). Complex grammar in Williams syndrome. *Clinical Linguistics & Phonetics*, 21(9), 729–745. https://doi.org/10.1080/02699200701541409 — verified (Crossref, PubMed 17701758 and OpenAlex abstract: reflexive binding intact in all participants; pronoun delay in the WS group younger than 12; raised structures extremely poorly comprehended in both WS groups)
- [@pinker1999words] Pinker, S. (1999). *Words and Rules: The Ingredients of Language*. Basic Books. — verified (Library of Congress LCCN 99043013: New York: Basic Books, c1999, xi + 348 pp.)
- [@pinker2002past] Pinker, S., & Ullman, M. T. (2002). The past and future of the past tense. *Trends in Cognitive Sciences*, 6(11), 456–463. https://doi.org/10.1016/S1364-6613(02)01990-3 — verified (Crossref and PubMed 12457895 match; abstract defends irregulars stored in a declarative-memory lexicon and regulars computed by a concatenation rule in the procedural system)
- [@pinker2005faculty] Pinker, S., & Jackendoff, R. (2005). The faculty of language: What's special about it? *Cognition*, 95(2), 201–236. https://doi.org/10.1016/j.cognition.2004.08.004 — verified (Crossref and PubMed 15694646 match; section 2.8, 'Some genetic evidence', p. 218, read in the PDF on stevenpinker.com: the quoted phrases in finding 28 are verbatim)
- [@plaut1995double] Plaut, D. C. (1995). Double dissociation without modularity: Evidence from connectionist neuropsychology. *Journal of Clinical and Experimental Neuropsychology*, 17(2), 291–321. https://doi.org/10.1080/01688639508405124 — verified (Crossref and PubMed 7629273 match; abstract: a concrete/abstract double dissociation after damage to a network with no separable components; cited as the target of the dissociation-logic debate only)
- [@pylyshyn1987robot] Pylyshyn, Z. W. (Ed.). (1987). *The Robot's Dilemma: The Frame Problem in Artificial Intelligence*. Norwood, NJ: Ablex. — verified (Library of Congress LCCN 86022127: Norwood, N.J.: Ablex, c1987, xi + 156 pp., series Theoretical Issues in Cognitive Science; SEP bibliography matches)
- [@rich2020how] Rich, P., Blokpoel, M., de Haan, R., & van Rooij, I. (2020). How intractability spans the cognitive and evolutionary levels of explanation. *Topics in Cognitive Science*, 12(4), 1382–1402. https://doi.org/10.1111/tops.12506 — verified (Crossref; online 4 June 2020; Europe PMC full text PMC7687229: the authors write 'We prove' that the adaptation problem is intractable for adaptive-toolbox, massively modular and resource-rational architectures (Theorems 2–4) but tractable for classically rational ones (Theorem 5), so the 'prove' wording in finding 43 is supported)
- [@sahin2009sequential] Sahin, N. T., Pinker, S., Cash, S. S., Schomer, D., & Halgren, E. (2009). Sequential processing of lexical, grammatical, and phonological information within Broca's area. *Science*, 326(5951), 445–449. https://doi.org/10.1126/science.1174481 — verified (Crossref and PubMed 19833971 match; abstract confirms the three latencies, the identity for nouns and verbs, the fMRI co-localisation and the quoted phrase)
- [@samuels1998evolutionary] Samuels, R. (1998). Evolutionary psychology and the massive modularity hypothesis. *British Journal for the Philosophy of Science*, 49(4), 575–602. https://doi.org/10.1093/bjps/49.4.575 — verified (Crossref and OpenAlex match; abstract: the two main evolutionary-psychology arguments give no reason to prefer massive modularity to the Library Model of Cognition)
- [@samuels2005complexity] Samuels, R. (2005). The complexity of cognition: Tractability arguments for massive modularity. In P. Carruthers, S. Laurence, & S. Stich (Eds.), *The Innate Mind: Structure and Contents* (pp. 107–121). Oxford University Press. https://doi.org/10.1093/acprof:oso/9780195179675.003.0007 — verified (Crossref chapter record, pp. 107–121, subtitle 'Tractability arguments for massive modularity'; Crossref edited-book record lists editors Carruthers, Laurence and Stich; OpenAlex abstract: the argument 'provides no good reason to prefer massive modularity to the more traditional rationalist alternative')
- [@samuels2010classical] Samuels, R. (2010). Classical computationalism and the many problems of cognitive relevance. *Studies in History and Philosophy of Science Part A*, 41(3), 280–293. https://doi.org/10.1016/j.shpsa.2010.07.006 — verified (Crossref and OpenAlex match; abstract not retrievable here; the verifications for notes 01 and 13 checked it via Semantic Scholar and Consensus: relevance problems rest on implausible assumptions or are research problems for any account, so none grounds rejecting classical computationalism)
- [@shallice1988neuropsychology] Shallice, T. (1988). *From Neuropsychology to Mental Structure*. Cambridge University Press. https://doi.org/10.1017/CBO9780511526817 — verified (Crossref monograph record; Open Library record, LCCN 87031478; publisher's abstract: examines when inferences from brain-damaged patients to normal function are valid and argues they are more problematic for non-modular theories; the attribution of the named 'subtraction' and 'transparency' assumptions in finding 12 was not checked against the book text)
- [@shanahan2005applying] Shanahan, M., & Baars, B. (2005). Applying global workspace theory to the frame problem. *Cognition*, 98(2), 157–176. https://doi.org/10.1016/j.cognition.2004.11.007 — verified (Crossref and PubMed 16307957 match; abstract: a global workspace architecture, managing massively parallel resources within a serial thread of computation, is advocated as an answer to the frame problem for unencapsulated processes)
- [@shanahan2016frame] Shanahan, M. (2016). The frame problem. In E. N. Zalta (Ed.), *The Stanford Encyclopedia of Philosophy* (substantive revision 8 February 2016). https://plato.stanford.edu/entries/frame-problem/ — verified (SEP entry read: first published 23 February 2004, substantive revision 8 February 2016, copyright Murray Shanahan; the technical problem is 'more-or-less solved', while for classical computationalists the epistemological problem remains 'a genuine threat'; reference work, refereed encyclopedia, not a journal article)
- [@smith1993learning] Smith, N., Tsimpli, I.-M., & Ouhalla, J. (1993). Learning the impossible: The acquisition of possible and impossible languages by a polyglot savant. *Lingua*, 91(4), 279–347. https://doi.org/10.1016/0024-3841(93)90002-E — verified (Crossref match; no abstract reachable here; content checked in the verifications for notes 02 and 10)
- [@snedeker2004developing] Snedeker, J., & Trueswell, J. C. (2004). The developing constraints on parsing decisions: The role of lexical-biases and referential scenes in child and adult sentence processing. *Cognitive Psychology*, 49(3), 238–299. https://doi.org/10.1016/j.cogpsych.2004.03.001 — verified (Crossref and PubMed 15342261 match; abstract: five-year-olds relied exclusively on verb bias in their final interpretations but their eye movements showed an emerging sensitivity to referential constraints, and the authors take the pattern to support a constraint-based lexicalist account; finding 52 and the Challenges entry qualified)
- [@sperber1994modularity] Sperber, D. (1994). The modularity of thought and the epidemiology of representations. In L. A. Hirschfeld & S. A. Gelman (Eds.), *Mapping the Mind* (pp. 39–67). Cambridge University Press. https://doi.org/10.1017/CBO9780511752902.003 — verified (Crossref book-chapter record: D. Sperber, in Hirschfeld & Gelman (Eds.), *Mapping the Mind*, CUP, pp. 39–67, issued 1994; OpenAlex abstract: the chapter takes Fodor's *Modularity of Mind* as its starting point and argues for modularity of conceptual processes)
- [@sperber1995relevance] Sperber, D., Cara, F., & Girotto, V. (1995). Relevance theory explains the selection task. *Cognition*, 57(1), 31–95. https://doi.org/10.1016/0010-0277(95)00666-M — verified (Crossref and PubMed 7587018 match, three authors; abstract: selections in all true versions of the task result from relevance-guided inference of testable consequences; correct performance predicted "in any conceptual domain" and corroborated with four experiments)
- [@sperber2002use] Sperber, D., & Girotto, V. (2002). Use or misuse of the selection task? Rejoinder to Fiddick, Cosmides, and Tooby. *Cognition*, 85(3), 277–290. https://doi.org/10.1016/S0010-0277(02)00125-7 — verified (Crossref and PubMed 12169412 match; abstract: two new experiments; Fiddick et al. mix the true selection task with a trivially simple categorization task; extensive use of selection tasks "should be discontinued")
- [@spivey2002eye] Spivey, M. J., Tanenhaus, M. K., Eberhard, K. M., & Sedivy, J. C. (2002). Eye movements and spoken language comprehension: Effects of visual context on syntactic ambiguity resolution. *Cognitive Psychology*, 45(4), 447–481. https://doi.org/10.1016/S0010-0285(02)00503-0 — verified (Crossref and PubMed 12480476 match, four authors; abstract: two experiments with "Put the apple on the towel in the box", initial interpretation consistent with visual context, Experiment 2 replicated with prerecorded speech; "more items" not supported by the abstract and the claim was rewritten)
- [@steinhauer2012early] Steinhauer, K., & Drury, J. E. (2012). On the early left-anterior negativity (ELAN) in syntax studies. *Brain and Language*, 120(2), 135–162. https://doi.org/10.1016/j.bandl.2011.07.001 — verified (Crossref and PubMed 21924483 match; online September 2011; abstract: raises serious issues of reliability and validity, discusses how baseline problems and contextual factors can contribute to early effects, functional significance "largely unclear", does not claim to have falsified ELANs; the claim was softened accordingly)
- [@stone2002selective] Stone, V. E., Cosmides, L., Tooby, J., Kroll, N., & Knight, R. T. (2002). Selective impairment of reasoning about social exchange in a patient with bilateral limbic system damage. *Proceedings of the National Academy of Sciences*, 99(17), 11531–11536. https://doi.org/10.1073/pnas.122352699 — verified (Crossref; PubMed 12177408 and OpenAlex abstract: R.M., bilateral orbitofrontal, temporal-pole and amygdala damage, significantly worse on social-contract than precaution rules relative to normal and brain-damaged controls)
- [@sugiyama2002cross] Sugiyama, L. S., Tooby, J., & Cosmides, L. (2002). Cross-cultural evidence of cognitive adaptations for social exchange among the Shiwiar of Ecuadorian Amazonia. *Proceedings of the National Academy of Sciences*, 99(17), 11537–11542. https://doi.org/10.1073/pnas.122352999 — verified (Crossref; OpenAlex abstract: Shiwiar cheater-relevant choices indistinguishable from Harvard undergraduates; same low performance on descriptive conditionals)
- [@swinney1979lexical] Swinney, D. A. (1979). Lexical access during sentence comprehension: (Re)consideration of context effects. *Journal of Verbal Learning and Verbal Behavior*, 18(6), 645–659. https://doi.org/10.1016/S0022-5371(79)90355-4 — verified (Crossref; abstract not deposited; result confirmed in Rodd's Oxford Handbook chapter preprint, OSF yezc6: both meanings facilitated at offset, only the contextually appropriate meaning 3 syllables later)
- [@tabossi1988accessing] Tabossi, P. (1988). Accessing lexical ambiguity in different types of sentential contexts. *Journal of Memory and Language*, 27(3), 324–340. https://doi.org/10.1016/0749-596X(88)90058-7 — verified (Crossref; OpenAlex/Consensus abstract: in a context biasing the dominant meaning, access is selective when the context constrains the semantic features of the congruent meaning, exhaustive otherwise; three cross-modal experiments)
- [@tanenhaus1995integration] Tanenhaus, M. K., Spivey-Knowlton, M. J., Eberhard, K. M., & Sedivy, J. C. (1995). Integration of visual and linguistic information in spoken language comprehension. *Science*, 268(5217), 1632–1634. https://doi.org/10.1126/science.7777863 — verified (Crossref; PubMed 7777863 abstract checked; "Put the apple on the towel in the box" paradigm confirmed in the Spivey et al. 2002 abstract)
- [@thagard1998coherence] Thagard, P., & Verbeurgt, K. (1998). Coherence as constraint satisfaction. *Cognitive Science*, 22(1), 1–24. https://doi.org/10.1207/s15516709cog2201_1 — verified (Crossref; OpenAlex abstract: coherence as maximising satisfaction of positive and negative constraints, five algorithms compared; NP-hardness of coherence maximisation restated in later literature; Elsevier also registered a duplicate DOI 10.1016/S0364-0213(99)80033-0)
- [@thomas2001past] Thomas, M. S. C., Grant, J., Barham, Z., Gsödl, M., Laing, E., Lakusta, L., Tyler, L. K., Grice, S., Paterson, S., & Karmiloff-Smith, A. (2001). Past tense formation in Williams syndrome. *Language and Cognitive Processes*, 16(2–3), 143–176. https://doi.org/10.1080/01690960042000021 — verified (Crossref, 10 authors; OpenAlex abstract: 21 WS participants, four TD groups aged 6, 8, 10 and adult; no selective irregular deficit with verbal mental age controlled; lower generalisation to novel strings; "differed only" not supported and the claim was rewritten)
- [@thomas2002developmental] Thomas, M. S. C., & Karmiloff-Smith, A. (2002). Are developmental disorders like cases of adult brain damage? Implications from connectionist modelling. *Behavioral and Brain Sciences*, 25(6), 727–750. https://doi.org/10.1017/S0140525X02000134 — verified (Crossref; OpenAlex abstract: Residual Normality assumption unsupported; simulations show it undermined by compensation; "in many cases it is an unlikely hypothesis")
- [@trueswell1994semantic] Trueswell, J. C., Tanenhaus, M. K., & Garnsey, S. M. (1994). Semantic influences on parsing: Use of thematic role information in syntactic ambiguity resolution. *Journal of Memory and Language*, 33(3), 285–318. https://doi.org/10.1006/jmla.1994.1014 — verified (Crossref; OpenAlex abstract: repeat of Ferreira and Clifton 1986 Exp. 1 with stronger items; animacy had immediate effects in two eye-movement experiments; constraint-based interpretation)
- [@tyler2002dissociations] Tyler, L. K., deMornay-Davies, P., Anokhina, R., Longworth, C., Randall, B., & Marslen-Wilson, W. D. (2002). Dissociations in processing past tense morphology: Neuropathology and behavioral studies. *Journal of Cognitive Neuroscience*, 14(1), 79–94. https://doi.org/10.1162/089892902317205348 — verified (Crossref and PubMed 11798389 match, six authors; abstract: five nonfluent LIFG patients showed no regular priming but significant irregular priming; four HSE patients impaired on irregulars in elicitation)
- [@tyler2002phonology] Tyler, L. K., Randall, B., & Marslen-Wilson, W. D. (2002). Phonology and neuropsychology of the English past tense. *Neuropsychologia*, 40(8), 1154–1166. https://doi.org/10.1016/S0028-3932(01)00232-9 — verified (Crossref and PubMed 11931919 match; abstract: four patients with regular past-tense difficulties consistently slowest on regular real-word pairs; phonological impairment did not correlate with this)
- [@ullman1997neural] Ullman, M. T., Corkin, S., Coppola, M., Hickok, G., Growdon, J. H., Koroshetz, W. J., & Pinker, S. (1997). A neural dissociation within language: Evidence that the mental dictionary is part of declarative memory, and that grammatical rules are processed by the procedural system. *Journal of Cognitive Neuroscience*, 9(2), 266–276. https://doi.org/10.1162/jocn.1997.9.2.266 — verified (Crossref, seven authors; OpenAlex abstract: posterior aphasia and Alzheimer's impair irregulars more; anterior aphasia and Parkinson's the reverse; Huntington's excess rule use)
- [@ullman1999inflectional] Ullman, M. T., & Gopnik, M. (1999). Inflectional morphology in a family with inherited specific language impairment. *Applied Psycholinguistics*, 20(1), 51–117. https://doi.org/10.1017/S0142716499001034 — verified (Crossref; OpenAlex abstract: no overregularisations or novel regulars, but novel irregularisations; frequency effects on regulars; rule or paradigm deficit possibly in frontal/basal-ganglia procedural memory, with conceptual selection relying on declarative memory and an explicitly learned compensatory strategy)
- [@ullman2004contributions] Ullman, M. T. (2004). Contributions of memory circuits to language: The declarative/procedural model. *Cognition*, 92(1–2), 231–270. https://doi.org/10.1016/j.cognition.2003.10.008 — verified (Crossref and PubMed 15037131 match; abstract: lexicon in temporal-lobe declarative memory; grammar in a frontal, basal-ganglia, parietal and cerebellar procedural system)
- [@ullman2005neural] Ullman, M. T., Pancheva, R., Love, T., Yee, E., Swinney, D., & Hickok, G. (2005). Neural correlates of lexicon and grammar: Evidence from the production, reading, and judgment of inflection in aphasia. *Brain and Language*, 93(2), 185–238. https://doi.org/10.1016/j.bandl.2004.10.001 — verified (Crossref and PubMed 15781306 match; abstract: 20 aphasics; patterns held with frequency, phonological complexity and articulatory difficulty held constant; PubMed lists discussion pp. 239–242)
- [@ullman2005specific] Ullman, M. T., & Pierpont, E. I. (2005). Specific language impairment is not specific to language: The procedural deficit hypothesis. *Cortex*, 41(3), 399–433. https://doi.org/10.1016/S0010-9452(08)70276-4 — verified (Crossref and PubMed 15871604 match; abstract: procedural deficit hypothesis; impairments of linguistic and non-linguistic functions depending on frontal/basal-ganglia circuits)
- [@ullman2020neurocognition] Ullman, M. T., Earle, F. S., Walenski, M., & Janacsek, K. (2020). The neurocognition of developmental disorders of language. *Annual Review of Psychology*, 71, 389–417. https://doi.org/10.1146/annurev-psych-122216-011555 — verified (Crossref; online 2019; OpenAlex abstract: updates the Procedural circuit Deficit Hypothesis across developmental language disorder, dyslexia and motor-speech disorders)
- [@vanderlely1998evidence] van der Lely, H. K. J., Rosen, S., & McClelland, A. (1998). Evidence for a grammar-specific deficit in children. *Current Biology*, 8(23), 1253–1258. https://doi.org/10.1016/S0960-9822(07)00534-9 — verified (Crossref and PubMed 9822577 match; abstract: AZ normal on auditory and cognitive tasks, severe grammatical impairments)
- [@vanderlely2001past] van der Lely, H. K. J., & Ullman, M. T. (2001). Past tense morphology in specifically language impaired and normally developing children. *Language and Cognitive Processes*, 16(2–3), 177–217. https://doi.org/10.1080/01690960042000076 — verified (Crossref; OpenAlex abstract: G-SLI aged 9;3–12;10 lacked regular advantage shown by language-ability controls; frequency affected their regular production)
- [@vanderlely2005domain] van der Lely, H. K. J. (2005). Domain-specific cognitive systems: Insight from Grammatical-SLI. *Trends in Cognitive Sciences*, 9(2), 53–59. https://doi.org/10.1016/j.tics.2004.12.002 — verified (Crossref and PubMed 15668097 match; abstract: SLI heterogeneous; impairment in at least one subgroup specific to grammar)
- [@vanrooij2003tractable] van Rooij, I. (2003). *Tractable Cognition: Complexity Theory in Cognitive Psychology* (Doctoral dissertation). University of Victoria. https://dspace.library.uvic.ca/items/270a306c-dd12-49c0-b19f-9f558183ed86 — verified (UVic DSpace record, handle http://hdl.handle.net/1828/8006, and title page: PhD, Department of Psychology, © 2003; not journal peer review; full text read: Observation 5.1 (positive-only Coherence in P, credited to Thagard and Verbeurgt), Corollary 5.10 (c-Coherence in FPT), Corollaries 5.11 and 5.14 (|C+|-Coherence not in FPT unless P = NP; |C−|-Coherence in FPT) support finding 41; section 2.4.4 presents the Invariance thesis as widely accepted and adopted, and section 8.2.6 says reasonable parallel machines are widely believed to give at most a polynomial speed-up, so finding 42 was reworded)
- [@vanrooij2008tractable] van Rooij, I. (2008). The tractable cognition thesis. *Cognitive Science*, 32(6), 939–984. https://doi.org/10.1080/03640210801897856 — verified (Crossref; OpenAlex abstract: argues to replace the P-Cognition thesis by the FPT-Cognition thesis; supports finding 40)
- [@vanrooij2019cognition] van Rooij, I., Blokpoel, M., Kwisthout, J., & Wareham, T. (2019). *Cognition and Intractability: A Guide to Classical and Parameterized Complexity Analysis*. Cambridge University Press. https://doi.org/10.1017/9781107358331 — verified (Crossref monograph record confirms the four authors, title and subtitle, Cambridge University Press, 2019; publisher description: classical and parameterized complexity analysis applied to intractability in cognitive models; cited for complexity methods only)
- [@vanrooij2024reclaiming] van Rooij, I., Guest, O., Adolfi, F., de Haan, R., Kolokolova, A., & Rich, P. (2024). Reclaiming AI as a theoretical tool for cognitive science. *Computational Brain & Behavior*, 7(4), 616–636. https://doi.org/10.1007/s42113-024-00217-5 — verified (Crossref: online 27 September 2024, issue 4, December 2024; open-access full text read: Theorem 2 (Ingenia Theorem) states that a learning mechanism solving AI-by-Learning in polynomial time would imply NP ⊆ BPP, under idealised conditions and allowing the learned programs to run in polynomial time; finding 43 reworded to say the limit attaches to learning, not to run-time computation; preprint version 2023 at https://doi.org/10.31234/osf.io/4cbuv)
- [@varghakhadem1995praxic] Vargha-Khadem, F., Watkins, K., Alcock, K., Fletcher, P., & Passingham, R. (1995). Praxic and nonverbal cognitive deficits in a large family with a genetically transmitted speech and language disorder. *Proceedings of the National Academy of Sciences*, 92(3), 930–933. https://doi.org/10.1073/pnas.92.3.930 — verified (Crossref and PubMed 7846081 match; abstract supports finding 15 verbatim; it adds that linguistic difficulties are nonetheless a prominent part of the phenotype)
- [@varghakhadem2005foxp2] Vargha-Khadem, F., Gadian, D. G., Copp, A., & Mishkin, M. (2005). FOXP2 and the neuroanatomy of speech and language. *Nature Reviews Neuroscience*, 6(2), 131–138. https://doi.org/10.1038/nrn1605 — verified (Crossref and PubMed 15685218 match; Nature summary text: reductions in the volumes of motor-related areas including the caudate nuclei, Broca's area, precentral gyrus and ventral cerebellum, and abnormal activation patterns in functional imaging; caudate abnormality also in Watkins et al. 2002, *Brain* 125(3), 465–478, https://doi.org/10.1093/brain/awf057, not separately cited)
- [@wason1968reasoning] Wason, P. C. (1968). Reasoning about a rule. *Quarterly Journal of Experimental Psychology*, 20(3), 273–281. https://doi.org/10.1080/14640746808400161 — verified (Crossref and OpenAlex match; abstract: two experiments on the difficulty of the contrapositive inference, i.e. selecting the not-Q card, which supports finding 54)
- [@watkins2002behavioural] Watkins, K. E., Dronkers, N. F., & Vargha-Khadem, F. (2002). Behavioural analysis of an inherited speech and language disorder: Comparison with acquired aphasia. *Brain*, 125(3), 452–464. https://doi.org/10.1093/brain/awf058 — verified (Crossref and PubMed 11872604 match; abstract checked; finding 16 reworded to add that aphasic patients outperformed affected members on several tests and that the authors give an alternative account, an articulation deficit separate from a general developmental delay)

### Seed-list corrections

- "Clahsen & Almazan 1998": confirmed; Crossref lists only Clahsen, PubMed lists both
  authors. The study tested four children with WS.
- "Bellugi, Lichtenberger, Jones, Lai & St George 2000": confirmed; the title begins "I. The
  neurocognitive profile of Williams syndrome", *J. Cogn. Neurosci.* 12 Suppl. 1, 7–29.
- "Ullman, Pancheva, Love, Yee et al. 2005": six authors (adds Swinney and Hickok); the
  PubMed record lists pages "185–238; discussion 239–42".
- "Thomas, Grant, Barham, Gsödl, Laing, Lakusta, Tyler, Grice, Paterson & Karmiloff-Smith
  2001": confirmed, ten authors.
- "Karmiloff-Smith 1998 TICS 2": confirmed (issue 10, 389–398).
- "Dennett 1984 in Hookway (ed.)": the essay and date are confirmed and the Hookway volume
  exists; the page range (129–151) was not confirmed.
- "McCarthy & Hayes 1969 Machine Intelligence 4": confirmed through the SEP bibliography,
  pp. 463–502, eds. Meltzer and Michie.
- "Cherniak 1986 Minimal Rationality": confirmed as an MIT Press book; the 138-belief
  example is also attributed to Cherniak (1984), *Journal of Philosophy*, added here.
- "van Rooij 2008 Cognitive Science 32": confirmed, issue 6, 939–984.
- "van Rooij, Blokpoel, Kwisthout & Wareham 2019": confirmed, Cambridge University Press.
- "Sperber, Cara & Girotto 1995 Cognition 57": confirmed, pp. 31–95; Crossref lists only
  the first author.
- "Cosmides, Barrett & Tooby 2010" (not a seed, added): pages are 9007–9014.
- "Karmiloff-Smith 1992 Beyond Modularity": confirmed; the 1994 *BBS* précis added.
- All other seeds were confirmed as stated.
