---
title: "Digest of Chapter 02"
status: reviewed
date: 2026-12-07
sources: ["02"]
method: LLM-assisted digest of a reviewed chapter, see workflows/chapters.js
---

# Digest of Chapter 02: Biolinguistics: Merge, hierarchy and the neurobiology of syntax

## Thesis

The evidence for the biolinguistic hypothesis is strongly graded by Marr level
[@marr1982vision]. Its best-supported claim is computational: grammatical rules are stated
over hierarchical structure, never over linear strings, and the strongest current form of
the poverty-of-the-stimulus argument concerns the learner, since no learner tested without
built-in hierarchy has generalised structure-dependently across constructions from
child-like input [Marr:C]; learner evidence [Marr:A]. Comprehension builds hierarchical
constituents incrementally, and hierarchical models generally beat sequential ones fitted to
the same neural data, though linear effects are widespread and the parser varies [Marr:A].
A left fronto-temporal network implements structure building, but which node builds it is
unresolved, frequency tagging cannot by itself separate constituency from rule-based
chunking, and nearly all neural evidence is correlational: neural "merge" signatures index
a parser's operations, not Merge [Marr:I] [Marr:A/I]. The developmental double dissociation
for a grammar module has not survived, and the thesis that language is primarily an
instrument of thought faces a robust dissociation from reasoning whose best reply concedes
that the generative capacity is not exclusively linguistic. The programme has established
a computational-level fact more securely than the biological story told about it.

## Key claims

1. Finite-state models cannot generate English; the object of study is an I-language, an
   internal, intensional generative procedure distinct from performance
   [@chomsky1956three; @chomsky1957syntactic; @chomsky1965aspects; @chomsky1986knowledge]
   [Marr:C]. An I-language is not an algorithm in Marr's sense, so neural tests must pass
   through a parsing theory. *Established framework.*
2. "Recursion" is a recursively defined computable function, not centre-embedding in
   outputs [@watumull2014recursion] [Marr:C]; infinite generation "cannot be reached with a
   stepwise approach" [@huybregts2019infinite] [Marr:C]. *Definitional; the Pirahã dispute
   is contested but would not bear on it.*
3. Merge "just forms the set containing X and Y"; by definition it yields hierarchy,
   discrete infinity, order only at externalisation, and role–filler independence through
   Internal Merge copies [@chomsky1995minimalist; @everaert2015structures] [Marr:C]. It is
   atemporal, fixes no algorithm and is still under formal revision
   [@chomsky2013problems; @collins2016formalization; @chomsky2023merge] [Marr:C].
   *Established as theory; internal questions open.*
4. Auxiliary fronting and c-command licensing of negative polarity show that "linear order
   should not enter into the syntactic–semantic computation" [@everaert2015structures;
   @chomsky1980rules] [Marr:C]; children aged three to five "unerringly hypothesize
   structure-dependent rules" [@crain1987structure] [Marr:C]. *Strong; the elicitation
   study is contested and lacks a large multi-site replication.*
5. The data premise is disputed: the evidence occurs in corpora [@pullum2002empirical] but
   is far too rare to suffice [@legate2002empirical] [Marr:C]. *Contested.*
6. The learner premise has grown stronger: most sequential networks generalise question
   formation linearly and only tree-structured models are hierarchical on both tasks
   [@mccoy2020syntax] [Marr:A]; LSTMs and Transformers on child-directed speech follow a
   linear rule [@yedetore2023poor]; networks on child-sized corpora fail parasitic-gap and
   across-the-board wh-movement [@lan2024large] [Marr:A]. *Replicated across
   architectures; filler–gap learning contested* [@wilcox2024using].
7. Adults learning an artificial language favour structural similarity over surface order
   [@culbertson2014language] [Marr:C/A]. *Single study.*
8. The core system is modality-independent: sign and speech share a left-lateralised network
   with a supramodal Broca's-area hub [@hickok1996neurobiology;
   @trettenbrein2021functional; @matchin2022cortical] [Marr:I], and emerging sign languages
   develop hierarchical structure absent from co-speech gesture [@senghas2004children;
   @sandler2005emergence] [Marr:C/A]. *Established at region level.*
9. Hierarchical parsers predict neural activity better than sequential models
   [@nelson2017neurophysiological] [Marr:A/I] [@zacharopoulos2026disentangling] [Marr:A],
   but linear effects are widespread [@brennan2016abstract] and the best-fitting parser
   varies [@coopmans2025language; @giglio2024diverging] [Marr:A]. *Strong where models are
   compared; Nelson et al. not directly replicated.*
10. Frequency tagging tracks phrases and sentences for a known language
    [@ding2016cortical; @ding2017characterizing; @sheng2019cortical; @lu2026intracranial]
    [Marr:I]. *Weak for constituency; strong only for endogenous multi-word units.*
11. Minimal phrases engage ventral-anterior BA44 and pSTS, convergent after confounds are
    removed [@zaccarella2015merge; @zaccarella2017reviewing], and BA44 tracks embedding
    independently of memory load [@makuuchi2009segregating] [Marr:I]. *Contested, not
    refuted.*
12. By Embick and Poeppel's standard, results are correlational, model comparisons
    integrated at the algorithmic level only, and none explanatory [@embick2015towards]
    [Marr:C/A/I]. *Chapter's assessment.*
13. Count-based "impossible" rules do not recruit Broca's area as possible rules do
    [@tettamanti2002neural; @musso2003brocas] [Marr:I] and defeated a savant and his
    controls [@smith1993learning] [Marr:C/A]; BA44 also serves non-rigid visuo-spatial rules
    [@tettamanti2009syntax] [Marr:I]. *Single studies, small, one research circle.*
14. FLN/FLB is a research proposal [@hauser2002faculty] [Marr:C]; Merge's emergence in one
    recent step [@berwick2013evolution; @bolhuis2014language] [Marr:C] rests on indirect,
    archaeological evidence that proponents acknowledge [@hauser2014mystery] [Marr:C].
    *Weak, untestable at present.*
15. The grammar-module dissociations have mostly failed: the KE phenotype is broad
    [@varghakhadem1995praxic; @watkins2002behavioural] [Marr:A], FOXP2 shows no recent
    selection [@atkinson2018evidence] [Marr:I], and Williams-syndrome grammar is no better
    than nonverbal ability predicts [@brock2007language]. *Weak; G-SLI contested.*

## Strongest evidence

- **Intracranial phrase-structure build-up** (12 patients reading English or French):
  high-gamma activity rose with each word and "decreased suddenly whenever words could be
  merged into a phrase"; phrase-structure beat transition-probability models at most sites
  except pMTG, with a bottom-up or left-corner parser best [@nelson2017neurophysiological]
  [Marr:A/I]. ECoG gamma rises less for jabberwocky and is absent for nonword lists despite
  their higher memory demand [@fedorenko2016neural].
- **Learners on ambiguous data** (nine sequential architectures, tree-structured models;
  LSTMs and Transformers on child-directed speech): sequential learners mostly chose the
  linear rule; only tree-structured models were hierarchical on both tasks
  [@mccoy2020syntax; @yedetore2023poor] [Marr:A].
- **Modality independence** (23 studies, 316 signers; Nicaraguan Sign Language cohorts):
  a supramodal sign-comprehension hub in Broca's area [@trettenbrein2021functional]
  [Marr:I]; children sequenced event elements hierarchically "according to principles not
  observed in gestures accompanying speech" [@senghas2004children] [Marr:C/A].
- **Minimal phrases in BA44** (German speakers; meta-analysis): two-word phrases selectively
  activated ventral-anterior BA44 relative to word lists [@zaccarella2015merge];
  convergence survived confound removal in BA44 and inferior pSTS/STG
  [@zaccarella2017reviewing] [Marr:I].
- **Language–reasoning dissociation** (individually localised networks; aphasic patients):
  language regions show "little or no response" to arithmetic or working memory
  [@fedorenko2011functional]; agrammatic patients solved recursive bracket problems
  [@varley2005agrammatic]; severe aphasia left logic intact [@kean2026evidence] [Marr:I].
- **Structure-dependent knowledge in Williams syndrome**: participants know scope,
  c-command, entailments and De Morgan's laws, falling slightly below mental-age controls
  only on their relation [@musolino2010uncovering] [Marr:C/A].

## Challenges and responses

- **Usage-based sequential accounts** [@frank2012hierarchical; @christiansen2015language]
  [Marr:A]: the mapping must be stated over hierarchy whatever the algorithm
  [@everaert2015structures] [Marr:C]; parser comparisons supply the empirical reply. Holds.
- **Bigram and ideal-learner rebuttals** [@reali2005uncovering; @perfors2011learnability]:
  bigram success is "highly circumscribed" [@kam2008bigrams] [Marr:A]; inferring
  constituency is orthogonal to structure dependence [@berwick2011poverty] [Marr:C].
  Answered. Anaphoric *one* [@regier2004learning] versus
  [@pearl2009domaingeneral] [Marr:A]: contested.
- **Children's auxiliary-doubling errors** [@ambridge2008structure; @ambridge2014child]
  [Marr:A]: the canonical structure-independent error is absent, so the dispute concerns
  the constraint's source; Merge-built structures with input-sensitive trajectories
  [@yang2017growth] [Marr:C/A]. Open on source.
- **Language models acquire filler–gap dependencies and islands** [@wilcox2024using]:
  answered by [@lan2024large]; no published counter-reply. Contested.
- **Dissociation from reasoning**: dissociation studies test performance, not competence
  [@watumull2024language] [Marr:C]; an inferred reply relocates Merge to a domain-general
  Universal Generative Faculty [@hauser2017universal], conceding the capacity is not
  exclusively linguistic. Contested.
- **Constituent-size effects as anticipation** [@matchin2017role; @pattamadilok2016role]:
  neither denies encoding; both question whether these regions build structure. Open.
- **Frequency tagging**: a lexical model reproduces the spectra [@frank2018lexical],
  answered by reversal, paired-word and n-gram results [@lo2022hierarchy;
  @lu2023deltaband; @ding2017rulebased]; the preregistered null [@kalenkovich2022frequency]
  is unanswered; prosody [@glushko2022overt], category repetition
  [@burroughs2021grammatical] and task chunking [@jin2020lowfrequency] remain [Marr:I].
  Partly resolved.
- **BA44**: no syntax-selective region per individual [@fedorenko2020lack]; BA45 in
  Chinese [@wu2019universal] [Marr:I]. Responses: meta-analytic convergence, BA44→pMTG
  modulation [@wu2019universal], IFG syntax–semantics separation [@zhu2022distinct].
  Contested, not refuted.
- **Pirahã** [@everett2005cultural]: [@nevins2009piraha; @futrell2016corpus], and absence
  of embedding would not refute recursion anyway [@watumull2014recursion]. Defused.
- **FOXP2 selection** [@enard2002molecular; @pinker2005faculty]: shared with Neanderthals
  [@krause2007derived] and no recent selection [@atkinson2018evidence] [Marr:I]; neutral
  for Merge.
- **Williams irregular deficit** [@clahsen1998syntax] failed to replicate
  [@thomas2001past]. Grammar not intact.
- **Impossible-language confounds**: unreal rules may be harder; the savant's controls were
  linguistically trained [@smith1993learning]; no reply to the domain-general reading of
  [@tettamanti2009syntax]. Unreplicated.

## Debates touched

- **Medium of thought**: a Fodorian language of thought [@fodor1975language] accepts the
  language–reasoning dissociation outright, as Kean and colleagues do; Chomsky and Berwick
  identify I-language with the instrument of thought [@chomsky2017language;
  @berwick2016only]. Both reject the view that language serves only communication
  (Chapters 07 and 13).
- **Domain-specificity**: hierarchy and structure dependence are distinct
  [@berwick2011poverty]; BA44's role in visuo-spatial hierarchy and the Universal
  Generative Faculty push towards a capacity domain-general in use yet human-specific.
- **Modularity**: dissociation logic needs subtraction, transparency and residual-normality
  assumptions [@shallice1988neuropsychology; @thomas2002developmental]; partial overlap
  fits descent-with-modification [@marcus2006cognitive] [Marr:A] (Chapter 13).
- **Evolution**: recursion-only FLN versus piecemeal evolution [@pinker2005faculty;
  @fitch2005evolution; @jackendoff2005nature] (Chapter 13).
- **Within minimalism**: whether labelling belongs to Merge and whether Merge must respect
  resource limits.
- **Implementing symbols**: a recursive neural code [@dehaene2015neural], role–filler
  binding in time [@martin2017mechanism], and ROSE [@murphy2024rose] [Marr:A/I], none yet
  tested against a rival mechanism building the same structures.

## Verdicts on the criteria

- **Discreteness.** Human I-language: discrete infinity follows from Merge [Marr:C],
  established as theory. Neural: frequency tagging shows endogenous multi-word units, not
  constituents [Marr:I].
- **Operations over variables.** Human grammar: Merge applies to any two objects
  regardless of content [Marr:C]; rules stated over structural positions, strong [Marr:C].
- **Role–filler binding.** Humans: Internal Merge yields role–filler independence
  [Marr:C]; agent and patient subregions "may function like topographically defined data
  registers" [@frankland2015architecture] [Marr:A/I]; G-SLI priming suggests failed
  filler–gap dependencies [@marinis2007online] [Marr:A].
- **Hierarchical recursion.** Human adults: strong [Marr:C], strong where models compared
  [Marr:A], network strong but nodes contested [Marr:I]. Emerging sign languages: present
  [Marr:C/A]. Williams syndrome: c-command present, pronouns delayed, raising very limited
  [@perovic2007complex] [Marr:C/A]. Agrammatic patients: recursive bracket problems spared
  [Marr:I]. Sequential networks: mostly absent; tree-structured models: present [Marr:A].
  Songbirds: share vocal learning but, per Berwick and colleagues, lack the ability
  [@berwick2013evolution] [Marr:C].
- **Systematic OOD generalisation.** Children: structure-dependent generalisation from rare
  evidence [Marr:C], source disputed. Adults: structure over surface order, single study
  [Marr:C/A]. LSTMs and Transformers on child-directed speech: linear [Marr:A];
  filler–gap contested. Impossible languages: humans do not learn count-based rules as
  natural ones [Marr:C/A]; GPT-2 small "can largely distinguish" attested from impossible
  languages with weaker biases [@yang2025anything] [Marr:A].
- **Truth-preserving inference.** Humans: logical reasoning recruits regions outside the
  language network and survives severe aphasia [@monti2009boundaries; @kean2026evidence]
  [Marr:I]; Williams syndrome: entailments and De Morgan's laws present [Marr:C/A].
- **Addressable memory.** Bears only through the "data registers" reading [Marr:A/I]; no
  direct test.

## Open questions

- Does focal BA44 stimulation or lesion impair minimal-phrase building in tasks that do not
  reward anticipation?
- With memory load controlled, does a filler–gap dependency produce an intracranial signal
  absent in a matched paraphrase?
- For sequences admitting two parses, do phrase-rate responses follow the syntactic parse in
  an incidental task?
- Does the Broca's-area possible/impossible signature replicate preregistered, with over 40
  participants and individual localisers, in adults and children, and is it confined to the
  language network?
- Do human learners show a categorical asymmetry between constituency-defined and matched
  count-defined agreement offsets?
- Do deaf native signers show the constituent-size effect in BA44 and pSTS?
- Does recursive structure in bracket arithmetic or visuo-spatial hierarchies survive
  selective BA44 lesions?
- Does a learner with a child's input and a hierarchical but not language-specific bias
  acquire auxiliary fronting, negative-polarity licensing and across-the-board constraints
  together?
- Do ability-matched G-SLI and Williams-syndrome groups show a crossed pattern on structure
  dependence and c-command?
