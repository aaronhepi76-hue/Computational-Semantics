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
the poverty-of-the-stimulus argument concerns the learner: learners without built-in
hierarchy trained at child scale mostly generalised linearly or failed on wh-movement, but
models that learned filler–gap dependencies and islands from adult-directed text, and
deeper networks that showed a majority (not consistent) hierarchical preference after
pretraining on child-directed speech, contest it [Marr:C]; learner evidence [Marr:C],
bearing on the learner's biases [Marr:A] through the linking inference that the rule a
learner adopts on ambiguous data reveals its inductive bias.
Comprehension builds hierarchical constituents incrementally, and hierarchical models
generally beat sequential ones fitted to the same neural data, though linear effects are
widespread and the parser varies [Marr:A]. A left fronto-temporal network implements
structure building, but which node builds it is unresolved, frequency tagging cannot by
itself separate constituency from rule-based chunking, and nearly all neural evidence is
correlational: neural "merge" signatures index a parser's operations, not Merge [Marr:I]
[Marr:A/I]. The developmental double dissociation for a grammar module has not survived,
and the thesis that language is primarily an instrument of thought faces a dissociation
from reasoning, consistent in imaging that localises language regions in individual
participants but resting in patients on small case series, whose
best reply concedes that the generative capacity is not exclusively linguistic. The
programme has established a computational-level fact more securely than the biological
story told about it.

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
   atemporal and fixes no algorithm [@chomsky2013problems; @collins2016formalization]
   [Marr:C]. Chomsky's recent formulation maps one workspace to the next, "Merge(X1, … ,
   Xn, WS) = WS′", under Minimal Yield, motivated by "conditions of resource restriction"
   (pp. 17–20) [@chomsky2021minimalism]; the later Element, known here through a review,
   holds that merged items leave the workspace because the "computational system seeks to
   minimize resources" [@chomsky2023merge; @vangelderen2024review] [Marr:C]. *Established
   as theory; the reviewer finds the choice among search operations arbitrary in places
   and Merge's first-factor status "less clear than before"; labelling open.*
4. Auxiliary fronting and c-command licensing of negative polarity show that "linear order
   should not enter into the syntactic–semantic computation" [@everaert2015structures;
   @chomsky1980rules] [Marr:C]; children aged three to five "unerringly hypothesize
   structure-dependent rules" [@crain1987structure] [Marr:C]. *Strong; the elicitation
   study is contested and lacks a large multi-site replication.*
5. The data premise is disputed: the evidence occurs in corpora [@pullum2002empirical] but
   is far too rare to suffice [@legate2002empirical] [Marr:C]. *Contested.*
6. The learner premise has grown stronger for most learners tested at child scale: most
   sequential networks generalise question formation linearly and only tree-structured
   models are hierarchical on both tasks [@mccoy2020syntax] [Marr:C]; LSTMs and
   Transformers trained on 8.5 million words of child-directed speech follow a linear rule
   [@yedetore2023poor] [Marr:C]; networks on child-sized corpora fail parasitic-gap and
   across-the-board wh-movement [@lan2024large] [Marr:C]. On the linking inference that
   the rule a learner adopts on ambiguous data reveals its inductive bias, these results
   bear on the learner's biases [Marr:C/A]. Two results
   cut the other way: language models trained on adult-directed text, the smallest on
   90 million tokens (about an eight-year-old's input by the authors' estimate), acquired
   filler–gap dependencies and islands, with some failures [@wilcox2024using], and
   T5-style encoder–decoder Transformers pretrained on 5 million words of child-directed
   speech ("a developmentally plausible amount of data", below the 8.5 million words that
   Yedetore et al. place near the lower end of a three-year-old's input [@yedetore2023poor]), then
   fine-tuned on ambiguous examples, moved the main auxiliary in 0.73 of question-formation
   items in the best, eight-layer model (0.49 with two layers): a majority, not a
   consistent, hierarchical preference, which web text reached "well over 50%" only at 100
   million words; passivisation was near ceiling for every corpus; English, two tasks, T5
   only [@mueller2023plant] [Marr:C] (the bias pretraining induced is inferred from the rule
   adopted, by the same linking inference [Marr:C/A]). *Single studies, mostly convergent at child scale; the two
   child-scale studies, from overlapping authors, point in opposite directions; contested
   at the edges.*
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
    [Marr:I]; a preprint reports synchrony "largely" to structural rather than lexical
    features, with lexical modulations [@martorell2026lowfrequency] [Marr:I]. *Weak for
    constituency; strong only for endogenous multi-word units.*
11. Minimal phrases engage ventral-anterior BA44 and pSTS, convergent after confounds are
    removed [@zaccarella2015merge; @zaccarella2017reviewing], and BA44 tracks embedding
    independently of memory load [@makuuchi2009segregating] [Marr:I]. *Contested, not
    refuted.*
12. By Embick and Poeppel's standard, results are correlational, model comparisons
    integrated at the algorithmic level only, and none explanatory [@embick2015towards]
    [Marr:C/A/I]. *Chapter's assessment.*
13. Rules over linear order do not recruit Broca's area as possible rules do
    [@tettamanti2002neural; @musso2003broca] [Marr:I]. Musso et al.'s six unreal rules,
    three per language (three count word positions: the two negation rules and the
    Japanese past tense; two reverse the string; one is last-noun agreement), were
    learned to equally high accuracy but answered more slowly, so the contrast is neural
    and in processing speed, not one of learnability [@musso2003broca] [Marr:A/I] (link:
    accuracy and response time are behavioural measures of the learned procedure, the
    Broca's-area contrast is implementational). A word-counting rule defeated a
    savant and his controls, but a structure-independent agreement rule was learned by him
    and one control [@smith1993learning] [Marr:C/A]; BA44 also serves non-rigid
    visuo-spatial rules [@tettamanti2009syntax] [Marr:I]. A fair test of any learner is an
    asymmetry between matched constituency-based and count-based non-adjacent
    dependencies, not a categorical gap: "the critical issue is an asymmetry" (p. 644)
    [@hunter2025kallini] [Marr:C/A]; cross-language measurement [@ziv2026biasless] and
    control of complexity [@bowers2026studies] are other authors' conditions, and a
    categorical or beyond-learning-curve signature is the chapter's own inference from the
    human evidence. *Single studies, small, one research circle; no matched-offset human
    study located.*
14. FLN/FLB is a research proposal [@hauser2002faculty] [Marr:C]; Merge's emergence in one
    recent step [@berwick2013evolution; @bolhuis2014language] [Marr:C] rests on indirect,
    archaeological evidence that proponents acknowledge [@hauser2014mystery] [Marr:C].
    *Why Only Us* places the change, speculatively, in completing a dorsal–ventral fibre
    ring that it says is incomplete in macaques and chimpanzees, over a window of some
    5,000–6,000 generations (pp. 156–164) [@berwick2016why] [Marr:I]. *Weak, untestable
    at present; the chimpanzee clause is challenged* [@becker2025long; @becker2026arcuate].
15. The grammar-module dissociations have mostly failed: the KE phenotype is broad
    [@varghakhadem1995praxic; @watkins2002behavioural] [Marr:A], the premise of recent
    selection on FOXP2 is unsupported [@krause2007derived; @atkinson2018evidence] [Marr:I],
    and Williams-syndrome grammar is no better than nonverbal ability predicts
    [@brock2007language]. *Weak; G-SLI contested.*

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
  [@mccoy2020syntax; @yedetore2023poor] [Marr:C]; on the linking inference that the
  adopted rule reveals the learner's inductive bias, the general sequence-processing
  biases of the sequential architectures tested did not reliably yield the hierarchical
  rule [Marr:C/A]. Deeper Transformers pretrained on 5
  million words of child-directed speech are a partial exception: a majority (0.73), not
  consistent, hierarchical preference on question formation [@mueller2023plant] [Marr:C].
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
  [@varley2005agrammatic]; in 29 adults (17 to 23 per task) individually localised
  language regions showed no reliable response to deductive difficulty, and two men with
  severe agrammatic aphasia performed like controls on rule induction and above age norms
  on matrix reasoning, though neither was given a purely deductive task
  [@kean2026evidence] [Marr:I]. The individually localised imaging is consistent; the
  lesion arm for logic is two cases.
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
- **Language models acquire filler–gap dependencies and islands** [@wilcox2024using],
  trained on adult-directed text, the smallest on about an eight-year-old's input by the
  authors' estimate: answered for parasitic gaps and across-the-board extraction at child
  scale by [@lan2024large]; no published counter-reply. Contested.
- **Language models "have already overturned" impossibility claims about acquiring
  hierarchical structure** [@mahowald2024dissociating] [Marr:A]: the POS argument concerns
  children's actual input, where the evidence is too rare [@legate2002empirical]
  (the chapter's reading; recursion is claimed unlearnable in principle
  [@watumull2014recursion]); on matched data, models generalise linearly or fail
  [@yedetore2023poor; @lan2024large] [Marr:C/A]. The authors themselves say that learning "from more
  realistic kinds and amounts of data" would allow testing more general versions of the
  argument. Holds for most learners tested at child scale; does not cover
  [@wilcox2024using; @mueller2023plant].
- **Hierarchical bias from child-directed pretraining** in deeper Transformers
  [@mueller2023plant] [Marr:C]: 5 million words of CHILDES, below the 8.5 million words
  that Yedetore et al. place near the lower end of a three-year-old's input
  [@yedetore2023poor]; a majority
  (0.73), not consistent, preference on question formation; passivisation uninformative
  (every corpus near ceiling); English, two tasks, T5 only; task training children do not
  receive. No reply specific to the study; children "unerringly" hypothesise
  structure-dependent rules [@crain1987structure], and on the chapter's inference a 0.73
  majority falls short of that profile. Partial exception; open.
- **Dissociation from reasoning**: dissociation studies test performance, not competence
  [@watumull2024language] [Marr:C]; an inferred reply relocates Merge to a domain-general
  Universal Generative Faculty [@hauser2017universal], conceding the capacity is not
  exclusively linguistic. The lesion support for logic is two cases given no purely
  deductive task [@kean2026evidence], and in 107 left-hemisphere stroke patients aphasia
  went with relational matrix deficits [@baldo2010relational] [Marr:A/I]; Kean et al.
  reply that such cases are rare and that dissociations outweigh associations because
  stroke damage "does not respect functional boundaries" [@kean2026evidence]. Contested.
- **Constituent-size effects as anticipation** [@matchin2017role; @pattamadilok2016role]:
  neither denies encoding; both question whether these regions build structure. Open.
- **Frequency tagging**: a lexical model reproduces the spectra [@frank2018lexical],
  answered by reversal, paired-word and n-gram results [@lo2022hierarchy;
  @lu2023deltaband; @ding2017rulebased] and a structural MEG preprint
  [@martorell2026lowfrequency]; the preregistered null [@kalenkovich2022frequency]
  is unanswered; prosody [@glushko2022overt], category repetition
  [@burroughs2021grammatical] and task chunking [@jin2020lowfrequency] remain [Marr:I].
  Partly resolved.
- **Joint coding of structure and lexical probability in high gamma** (ECoG re-analysis,
  preprint) [@slaats2026linguistic] [Marr:A/I]: constrains a purely structural reading. No
  reply; constituency is also coded in isolation, as in parser comparisons
  [@nelson2017neurophysiological; @brennan2016abstract], and cue weighting belongs to the
  parser, not the grammar (the chapter's inference) [Marr:C/A]. Open.
- **BA44**: no syntax-selective region per individual [@fedorenko2020lack]; BA45 in
  Chinese [@wu2019universal] [Marr:I]. Responses: meta-analytic convergence, BA44→pMTG
  modulation [@wu2019universal], IFG syntax–semantics separation [@zhu2022distinct].
  Contested, not refuted.
- **Pirahã** [@everett2005cultural]: [@nevins2009piraha; @futrell2016corpus], and absence
  of embedding would not refute recursion anyway [@watumull2014recursion]. Defused.
- **FOXP2 selection** [@enard2002molecular; @pinker2005faculty]: both derived changes
  shared with Neanderthals [@krause2007derived] (questioned on gene-flow and
  contamination grounds [@coop2008timing]) and no recent selection, the original signal
  "due to sample composition" [@atkinson2018evidence] [Marr:I]; a human-derived regulatory
  change remains a candidate for a later sweep [@maricic2013recent]; ancient selection
  neither established nor excluded. Recent-sweep premise unsupported; neutral for Merge.
- **Chimpanzee arcuate connection to the middle temporal gyrus** [@becker2025long]
  [Marr:I], read as doubt on saltatory emergence of Merge [@becker2026arcuate], which
  frames the book's claim as arcuate–middle temporal where the book draws an arcuate–STS
  gap [@berwick2016why]: no reply by Berwick or Chomsky; their "no half-Merge" argument
  [@berwick2019all], against [@martins2019language], addresses graded operations, not the
  anatomy. Open.
- **Williams irregular deficit** [@clahsen1998syntax] failed to replicate
  [@thomas2001past]. Grammar not intact.
- **Impossible-language confounds**: unreal rules may be harder; the savant's controls were
  linguistically trained, and the authors call their predictions "partially confirmed"
  [@smith1993learning] (quotations checked against a non-publisher transcription); no
  reply to the domain-general reading of [@tettamanti2009syntax]. Unreplicated.
- **Humans learn unreal rules to similar accuracy** [@futrell2026fight]: accuracy
  confirmed, learning rate not checked, and responses to unreal rules were slower
  [@musso2003broca]; an unattested alternating-position pattern was learned above chance
  with no significant hierarchical advantage in a language task (proceedings paper)
  [@srinivas2025pattern] [Marr:A], and a follow-up preprint reads the hierarchical bias as
  domain-general [@harrigan2026preferential]. Response: such patterns may be learned by
  faculties outside language [@smith1993learning; @hunter2025kallini], so the human
  signature is neural and processing, not accuracy. Contested.
- **Degree versus kind in the language-model tests** (non-peer-reviewed manuscript)
  [@milway2024modern] [Marr:C/A], beside [@hunter2025kallini]: no reply naming Milway;
  [@kallini2026language] favour gradient notions of learning, and [@futrell2026fight]
  deny that learning only possible languages is a prerequisite. Open (Chapter 10).

## Debates touched

- **Medium of thought**: a Fodorian language of thought [@fodor1975language] accepts the
  language–reasoning dissociation outright, as Kean and colleagues do; Chomsky and Berwick
  identify I-language with the instrument of thought [@chomsky2017language;
  @berwick2016why]. Both reject the view that language serves only communication
  (Chapters 07 and 13).
- **Domain-specificity**: hierarchy and structure dependence are distinct
  [@berwick2011poverty]; BA44's role in visuo-spatial hierarchy, a hierarchical learning
  advantage of comparable size in linguistic and non-linguistic tasks (preprint)
  [@harrigan2026preferential] and the Universal Generative Faculty, proposed as "the
  source of our expressive power in language, mathematics, morality, and music"
  (title-level claim only) [@hauser2017universal], push towards a capacity domain-general
  in use yet human-specific.
- **Modularity**: dissociation logic needs subtraction, transparency and residual-normality
  assumptions [@shallice1988neuropsychology; @thomas2002developmental]; partial overlap
  fits descent-with-modification [@marcus2006cognitive] [Marr:A] (Chapter 13).
- **Evolution**: recursion-only FLN versus piecemeal evolution [@pinker2005faculty;
  @fitch2005evolution; @jackendoff2005nature] (Chapter 13); whether a graded substrate
  implies a graded Merge [@berwick2019all; @martins2019language; @becker2026arcuate].
- **Within minimalism**: whether labelling belongs to Merge; the workspace formulation
  builds a resource restriction into Merge [@chomsky2021minimalism; @chomsky2023merge],
  and a reviewer finds its search operations partly arbitrary and Merge's first-factor
  status "less clear than before" [@vangelderen2024review] [Marr:C]. Minimal Yield is
  offered as a dependence of language design on brain properties, by argument, not neural
  data [Marr:C/I].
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
  [Marr:C]; role-specific patterns were reported for agent and patient in left
  mid-superior temporal cortex, which "may function like topographically defined data
  registers" [@frankland2015architecture] [Marr:A/I], but no test of whether one code
  generalises across roles was reported, and a preprint reanalysis, calling the evidence on
  role-selectivity "equivocal", argues the bindings are distributed and non-orthogonal
  [@lalisse2021distributed]; G-SLI priming suggests failed
  filler–gap dependencies [@marinis2007online] [Marr:A].
- **Hierarchical recursion.** Human adults: strong [Marr:C], strong where models compared
  [Marr:A], network strong but nodes contested [Marr:I]. Emerging sign languages: present
  [Marr:C/A]. Williams syndrome: c-command present, pronouns delayed, raising very limited
  [@perovic2007complex] [Marr:C/A]. Agrammatic patients: recursive bracket problems spared
  [Marr:I]. Sequential networks: mostly absent; tree-structured models: present
  [Marr:C/A].
  Songbirds: share vocal learning but, per Berwick and colleagues, lack the ability
  [@berwick2013evolution] [Marr:C].
- **Systematic OOD generalisation.** Children: structure-dependent generalisation from
  rare evidence [Marr:C], source disputed. Adults: structure over surface order, single
  study [Marr:C/A]. LSTMs and Transformers on child-directed speech: linear [Marr:C/A];
  filler–gap contested; deeper Transformers pretrained on 5 million words of
  child-directed speech: a majority (0.73), not consistent, hierarchical preference on
  question formation [@mueller2023plant] [Marr:C]. Impossible languages: humans fail some
  rules over linear order and learn others, sometimes to equal accuracy, but with slower
  responses and without the Broca's-area increase [Marr:C/A] [Marr:I]; GPT-2 small "can
  largely distinguish" attested from impossible languages with weaker biases
  [@yang2025anything] [Marr:A].
- **Truth-preserving inference.** Humans: logical reasoning recruits regions outside the
  language network, which does not respond to deductive difficulty [@monti2009boundaries;
  @kean2026evidence] [Marr:I]; two men with severe agrammatic aphasia performed like
  controls on rule induction and above age norms on matrix reasoning, but no purely
  deductive task was given to people with severe aphasia [@kean2026evidence] [Marr:I];
  Williams syndrome: entailments and De Morgan's laws present [Marr:C/A].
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
- Do human learners show an asymmetry, in accuracy, response time or Broca's-area
  recruitment, between constituency-defined and matched count-defined agreement offsets
  (the matched comparison Hunter's test specifies; he names no measure)? No such human
  study was located.
- Do deaf native signers show the constituent-size effect in BA44 and pSTS?
- Does recursive structure in bracket arithmetic or visuo-spatial hierarchies survive
  selective BA44 lesions?
- Do people with severe agrammatic aphasia, in more than the two cases tested so far, solve
  nonverbal, purely deductive problems (those two were given none), and does their matrix
  reasoning stay above norms where group studies find relational deficits?
- Does a learner with a child's input and a hierarchical but not language-specific bias
  acquire auxiliary fronting, negative-polarity licensing and across-the-board constraints
  together?
- Trained only on a child's quantity of child-directed speech, do models that learn
  filler–gap dependencies and islands from adult text still learn them, and parasitic
  gaps?
- Does the high-gamma signal of constituency survive control of lexical probability in
  the same populations, in a peer-reviewed replication?
- Do ability-matched G-SLI and Williams-syndrome groups show a crossed pattern on structure
  dependence and c-command?
