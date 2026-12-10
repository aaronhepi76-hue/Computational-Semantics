---
id: "25"
slug: method_transfer_novel_problems
title: "Adapting known methods to verifiably novel problems: analogical transfer in people, and language models and hybrid systems on contamination-controlled tasks"
cluster: E
status: verified
created: 2026-12-10
method: LLM-assisted literature search; see workflows/
tools: [web search, Crossref, OpenAlex, alphaXiv]
queries:
  - "Gick Holyoak 1980 analogical problem solving; Gick Holyoak 1983 schema induction analogical transfer"
  - "Gentner Rattermann Forbus 1993 roles of similarity in transfer; MAC/FAC similarity-based retrieval"
  - "Holyoak Koh 1987 surface and structural similarity; Novick 1988 analogical transfer expertise; Catrambone Holyoak 1989"
  - "Gentner Loewenstein Thompson 2003 analogical encoding; Alfieri Nokes-Malach Schunn 2013 case comparisons meta-analysis"
  - "Barnett Ceci 2002 taxonomy far transfer; Detterman 1993 case for the prosecution; Sala Gobet far transfer meta-analysis"
  - "Dunbar analogical paradox naturalistic; Blanchette Dunbar 2000 how analogies are generated; Trench Minervino distant analogues retrieval"
  - "Kubricht Lu Holyoak individual differences spontaneous analogical transfer radiation problem"
  - "counterfactual tasks reasoning or reciting; GSM-Symbolic; MATH-Perturb hard perturbations; Putnam-AXIOM variations; functional MATH reasoning gap"
  - "ConceptARC; humans GPT-4 GPT-4V ConceptARC; reasoning models ConceptARC rules intended unintended"
  - "Hodel West response emergent analogical reasoning; Stevenson children analogy transfer LLMs; Lewis Mitchell robustness analogical reasoning"
  - "LiveCodeBench contamination; LiveBench; data contamination through the lens of time; FrontierMath unpublished problems"
  - "proving test set contamination black box; time travel in LLMs contamination; membership inference attacks LLM; dated data knowledge cutoffs"
  - "is self-repair a silver bullet; teaching LLMs to self-debug"
  - "LILO library learning; Stitch top-down synthesis library learning; LEGO-Prover; library learning doesn't single-use library"
  - "analogical prompting LLMs; relevant or random analogical reasoning; thought propagation"
  - "AlphaEvolve 4x4 complex matrix 48 multiplications; FrontierMath OpenAI funding holdout clarification"
related_topics: ["09", "11", "20", "22", "23", "24", "27"]
---

# Adapting known methods to verifiably novel problems: analogical transfer in people, and language models and hybrid systems on contamination-controlled tasks

## Scope

This note asks how well people, language models, and hybrid systems (a language model
coupled to a symbolic checker, interpreter, solver or evaluator) adapt a known method to a
problem unlike those previously met, when the novelty of the problem is checked rather than
assumed. It extends notes 09 and 20 and does not repeat them. Note 09 already records
counterfactual tasks [@wu2024reasoning], GSM-Symbolic [@mirzadeh2025gsmsymbolic], Mystery
Blocksworld and PlanBench [@valmeekam2023planbench; @valmeekam2023planning], the first round
of the letter-string analogy dispute [@webb2023emergent; @lewis2024using; @webb2025evidence],
ARC-AGI results to 2025 [@chollet2024arc; @chollet2025arcagi; @chollet2026arc] and
Chollet's definition of intelligence [@chollet2019measure]. Note 20 records lexical-exposure
controls [@kim2022uncontrolled], GSM1k [@zhang2024careful] and MathArena
[@balunovic2025matharena]. Note 11 records the self-critique versus sound-verifier
experiments and LLM-Modulo [@stechly2025self; @kambhampati2024position]; note 23 records
evaluator design in FunSearch and AlphaEvolve; note 24 records expert-novice problem
representation [@chi1981categorization] and the structure-mapping debate over representation
construction; note 27 records structure-mapping theory as an analogy formalism
[@gentner1983structure]. Those results are cited here by finding number and are not
restated.

What this note adds: (1) the human analogical-transfer literature, with its failures and
critiques; (2) contamination-controlled results not covered elsewhere (hard perturbations,
functional variants, post-cutoff code, unpublished research problems, ConceptARC with 2025
reasoning models, child and adult analogy transfer); (3) results on whether checker
feedback recovers performance; (4) evidence on constructing new methods (library learning,
analogical prompting, evolutionary code search); and (5) an audit of how novelty is
verified. Machine systems are described by what they did and how it was measured; nothing
here is a claim about how a model works internally.

## Key findings

### KQ1. Spontaneous and prompted analogical transfer in people

#### Takeaway
In the classic paradigm, people rarely apply a solution method from a superficially
different source problem unless told the source is relevant; once told, most apply it.
Retrieval of a source is governed mainly by surface similarity, whereas mapping and judged
soundness are governed by relational structure. Comparing two sources, expertise, and
attention to relations raise spontaneous transfer. Reviews of "far transfer" across a
century are sharply divided, partly because studies differ on many unmeasured dimensions.

#### Cited findings

1. **The convergence paradigm.** Gick and Holyoak gave participants Duncker's radiation
   problem (destroy a tumour with rays that harm healthy tissue at high intensity) after a
   story in which a general captures a fortress by dividing his army along converging
   roads. As summarised by Kubricht, Lu and Holyoak, about 10% of participants produce the
   convergence solution with no source, about 30% after reading the source story with no
   hint, and roughly 80% in total once given a hint to use the story. People "often failed
   to spontaneously notice the relevance of the source ... though they could successfully
   form mappings and derive inferences when prompted". [Marr:C] [Evidence:behavioural]
   [@gick1980analogical; @kubricht2017individual] (the percentages are taken from the 2017
   summary, not from the 1980 tables, which were not read)
2. **Schema induction from two analogues.** Gick and Holyoak (1983) found that comparing two
   convergence stories fostered spontaneous transfer more than a single story, which they
   attributed to an induced problem schema; later work replicates the advantage of close
   comparison of multiple sources [@gick1983schema; @catrambone1989overcoming;
   @gentner2003learning], as summarised in [@kubricht2017individual]. Linking inference:
   the schema is an algorithmic-level construct inferred from the behavioural effect of
   comparison. [Marr:C/A] [Evidence:behavioural]
3. **Retrieval versus mapping.** Gentner, Rattermann and Forbus separated "retrievability"
   from "inferential soundness": surface similarity governs which stored case is reminded,
   while relational structure governs which match people judge sound. The MAC/FAC model
   implements this as a cheap non-structural filter followed by structural mapping, to
   explain three facts: structure dominates similarity judgments in working memory,
   superficial similarity dominates retrieval, and purely structural remindings sometimes
   occur. [Marr:A] [Evidence:behavioural; Evidence:computational]
   [@gentner1993roles; @forbus1995macfac; @falkenhainer1989structure]
4. **Surface and structural similarity both matter.** Holyoak and Koh varied surface and
   structural similarity of a source to the radiation problem; transfer is facilitated by
   a source that permits a clear, isomorphic mapping to the target [@holyoak1987surface],
   as summarised in [@kubricht2017individual]. Reed, Ernst and Banerji had earlier found
   limited transfer between isomorphic river-crossing problems unless the relation was
   pointed out [@reed1974role]. Bassok and Holyoak found asymmetric transfer: an equation
   learned in algebra transferred to isomorphic physics problems far more than the reverse
   [@bassok1989interdomain]. [Marr:C] [Evidence:behavioural] (abstract-level and secondary
   summaries; full texts not read)
5. **Expertise.** Novick proposed that experts' representations include structural
   features that novices lack, predicting that experts show more positive transfer from
   remote analogues and less negative transfer from surface-similar but structurally
   different distractors, and reported results consistent with both predictions in
   mathematical word problems. This parallels expert sorting by deep principle (note 24,
   [@chi1981categorization]). [Marr:A] [Evidence:behavioural] [@novick1988analogical]
6. **Comparison as an intervention: meta-analysis.** Across 57 experiments (336 tests),
   case-comparison activities produced greater learning than sequential, single-case,
   non-analogous or traditional instruction (d = 0.50, 95% CI 0.44–0.56); asking learners to
   find similarities and giving principles after comparison moderated the effect. Gentner,
   Loewenstein and Thompson found the same advantage for comparing two negotiation cases over
   studying them separately, with transfer to a live negotiation. [Marr:C]
   [Evidence:review; Evidence:behavioural] [@alfieri2013learning; @gentner2003learning]
7. **Individual differences.** Across two experiments, fluid intelligence (abridged
   Raven's matrices) predicted spontaneous transfer to the radiation problem, mediated by
   comprehension of the source (a moderated mediation model fitted to the pooled data of
   both experiments); animated sources helped low-scoring participants most. In
   Experiment 1 (126 participants, 42 per condition), with cannon-scenario sources,
   spontaneous transfer was 55% (verbal), 50% (diagram plus verbal) and 83% (animation plus
   verbal), and total transfer after a hint 83%, 69% and 88%, the latter consistent with
   the roughly 80% of the classic studies. [Marr:C] [Evidence:behavioural]
   [@kubricht2017individual] [corrected by verifier]
8. **The naturalistic-versus-laboratory "analogical paradox".** Dunbar reported that
   scientists in laboratory meetings and people producing analogies in political argument
   generate many structurally based, distant analogies, unlike participants in
   retrieval experiments; when people generate their own sources, structural similarity
   dominates [@dunbar2001analogical; @blanchette2000how]. Against this, a 2025 cued-recall
   study found that distant analogues were retrieved no more often than objects-only surface
   matches with more shared objects, and less often than matches sharing objects and
   first-order relations, across two experiments [@trench2025accessing]. [Marr:C]
   [Evidence:behavioural]
9. **Far transfer under dispute.** Barnett and Ceci argued that a century of disagreement
   comes from comparing studies that differ on nine dimensions (content: skill, performance
   change, memory demand; context: knowledge domain, physical, temporal, functional and
   social context, modality), and that a single effect size for "far transfer" is
   misguided; they also concluded that evidence for transfer under some conditions is
   substantial, while critical conditions for many key questions remain untested
   [corrected by verifier]. Detterman's chapter in *Transfer on trial* argued that significant transfer
   is rare and that most claimed instances are near transfer or induced by hints. Meta-analyses
   of chess, music and working-memory training found effects on far-transfer measures
   inversely related to design quality and near zero with active controls, and a
   second-order meta-analysis found that working-memory training produces near transfer but
   that far-transfer effects of cognitive training (working memory, video games, music,
   chess, exergames) are small or null, and zero once placebo effects and publication bias
   are controlled [corrected by verifier]. Day and Goldstone review the theories and argue that
   transfer depends on how knowledge is represented when learned. [Marr:C]
   [Evidence:review] [@barnett2002when; @detterman1993case; @sala2017does; @sala2019near;
   @day2012import]
10. **Computational accounts in scope.** Structure mapping specifies a computational-level
    constraint (prefer systems of connected relations; ignore object attributes) and SME an
    algorithm; ACME treats mapping as parallel constraint satisfaction; LISA/DORA implement
    role-filler binding by synchrony in a symbolic-connectionist hybrid that accounts for
    working-memory limits on mapping. These are implementational theories of symbolic
    mapping in the sense allowed by charter §4.1. [Marr:C/A/I — the systematicity
    constraint is computational; SME and ACME are algorithms; LISA's synchrony binding is
    an implementational proposal] [Evidence:computational; Evidence:theoretical]
    [@gentner1983structure; @falkenhainer1989structure; @holyoak1989analogical;
    @hummel2003symbolic]

#### Inferences
- The human profile is dissociated: retrieval of a remote source is the bottleneck, while
  mapping and adaptation once the source is in hand succeed for most adults (findings 1, 3,
  7). This gives two distinct targets for machine comparison: noticing that a known method
  applies, and adapting it once named.
- Interventions that work on people (comparison, stated principles, expertise) all act on
  the relational encoding of the source (findings 2, 5, 6), which is what the structure
  mapping account predicts.

#### Gaps
- No preregistered direct replication of Gick and Holyoak (1980) with the original story
  materials was found; an OSF entry titled as a replication of Gick and Holyoak (1983)
  exists but has no reported results that could be checked. The base rates rest on the
  original studies and conceptual replications [@kubricht2017individual].
- The 1980 and 1983 full texts, Holyoak and Koh (1987) and Detterman (1993) were not read;
  their findings are stated at the level of abstracts and secondary summaries.

### KQ2. Language-model performance on procedurally generated, counterfactual, renamed or post-cutoff tasks, by task family, to 2026

#### Takeaway
Across task families, accuracy is lower on controlled variants than on familiar versions.
The size of the drop depends on the kind of change: numeric and naming changes cost later
models little on grade-school mathematics (note 20, GSM1k), while changes that make the
familiar method inapplicable ("hard perturbations"), counterfactual alphabets, and
unpublished research problems produce large drops that later models (2024–2025 reasoning
models) reduce but do not remove. Where humans were tested on the same variants, their
accuracy held across variants.

#### Cited findings

11. **Mathematics, hard perturbations.** MATH-Perturb built 279 pairs of minimal edits to
    level-5 MATH problems, verified by 12 mathematically trained annotators with cross-checks:
    simple perturbations keep the solution method; hard perturbations make it inapplicable.
    All 18 models tested, including o1-mini and Gemini 2.0 Flash Thinking, lost about 10 to
    25 points on hard perturbations; on simple perturbations drops were small and
    concentrated on items drawn from MATH's training split. The authors classify a
    prominent error type as applying the original technique without checking that its
    assumptions still hold (about 40% of analysed o1-mini errors and 25% of Claude 3.5
    Sonnet errors). Giving the original problem and solution as a one-shot example both
    fixed and broke items (wrong-to-correct 24–40% of errors, correct-to-wrong 18–40% for
    large closed models), so the net gain was usually under 5 points. [Marr:C]
    [Evidence:computational] [@huang2025mathperturb] (ICML 2025; read in structured summary
    of the arXiv version)
12. **Mathematics, functional variants.** Putnam-AXIOM pairs Putnam problems with
    programmatically varied versions (changed variables and constants). o1-preview scored
    41.9% on the full original set. The ICML 2025 (PMLR) abstract reports a drop of 19.6%
    (46.8% relative) on the paired variations, but the authors' later arXiv revision (v3)
    corrected the abstract to match their Table 2: on the 100 paired problems o1-preview
    fell from 51% to 43% (8 points). The other 18 models showed the same direction, ten
    with non-overlapping 95% intervals. Magnitudes differ across versions, so the version
    must be named and the 8-point Table 2 figure preferred. [corrected by verifier]
    Functional MATH, which
    regenerates MATH problems from code, reported "reasoning gaps" of 58.35% to 80.31%
    with simple few-shot prompting in 2024 models, which the authors expect to shrink with
    better prompting (preprint). [Marr:C] [Evidence:computational]
    [@gulati2025putnamaxiom; @srivastava2024functional]
13. **Mathematics, unpublished research problems.** FrontierMath consists of new,
    unpublished problems written and vetted by mathematicians, with automatically checkable
    answers; at release (November 2024) state-of-the-art models solved under 2%
    (preprint). [Marr:C] [Evidence:computational] [@glazer2024frontiermath] (on the soundness
    of its novelty guarantee, see finding 36)
14. **Code, post-cutoff problems.** LiveCodeBench collects contest problems over time and
    tags each with its release date. DeepSeek models showed a stark drop on LeetCode problems
    released after the model's release (September 2023), and GPT-4o on problems released
    after its stated cutoff (November 2023); the drop was concentrated on LeetCode, with
    other platforms flat over months. Roberts et al. used GPT training cutoffs as a natural
    experiment on Codeforces and Project Euler and found pass rates correlated with a
    problem's GitHub popularity and release date before the cutoff, which they report as
    strong evidence of contamination. [Marr:C] [Evidence:computational]
    [@jain2025livecodebench; @roberts2024data]
15. **Abstraction tasks, ConceptARC.** ConceptARC groups 480 ARC-style tasks into 16
    concepts with 30 tasks each, each designed to be easy for people. In 2023 humans averaged
    about 91% (three attempts), the best ARC program 52% and GPT-4 25% with a simple prompt
    [@moskvichev2023conceptarc]; with a detailed one-shot prompt text GPT-4 reached 33% on
    all 480 tasks, still far below humans, and GPT-4V, tested only on the 48 simplest
    "minimal" tasks, did worse than text-only GPT-4 on those tasks (23–25% against 65–69%)
    (workshop paper) [@mitchell2023comparing]. [corrected by verifier] In 2025 reasoning models changed the picture in text: with
    single attempts (humans 73% under the same pass@1 scoring), o3 at medium effort reached
    77.1% and o4-mini with Python tools 77.7%; Gemini 2.5 Pro reached 66.0% and Claude Sonnet
    4 60.2%. With the grids presented as images, the best result was 29.2% (o3 with tools).
    [Marr:C] [Evidence:computational; Evidence:behavioural] [@beger2026distinguishing]
16. **Rules behind correct answers.** The same study had models and humans state the
    transformation rule. About 27% of o3's correct textual outputs came with a rule that
    fitted the demonstrations but was not the intended concept or was wrong (for example
    keyed to colour codes or bounding boxes); of humans' classifiable rules for correct
    outputs, 91.1% were the intended rule, 3.9% unintended and 5.0% incorrect (about 7% of
    all human correct outputs rested on unintended or incorrect rules; about 19% of human
    rules could not be classified) [corrected by verifier]. Generated rules described the model's own
    output grid in over 90% of tasks, by manual rating. [Marr:C] [Evidence:computational;
    Evidence:behavioural] [@beger2026distinguishing] (arXiv 2510.02125, first version
    2025-10-02, read as a structured summary; listed at NeurIPS 2026 under the title cited)
17. **Analogy transfer across alphabets, children and adults.** 42 children aged 7–9, 62
    adults and four LLMs (Claude 3.5, Gemma 2 27B, GPT-4o, Llama 3.1 405B; 55 runs each)
    solved letter-string analogies in the Latin alphabet, a near-transfer domain (Greek)
    and a far-transfer domain (a list of symbols). Children and adults generalised to the
    unfamiliar domains; the models did not. [Marr:C] [Evidence:behavioural;
    Evidence:developmental; Evidence:computational] [@stevenson2026can] (TACL 2026)
18. **Analogy robustness, later round.** Extending their CogSci study (note 09, finding 36),
    Lewis and Mitchell tested humans and GPT models on variants of three of Webb et al.'s
    four domains. On simple letter strings human accuracy stayed high on two kinds of
    variant while GPT accuracy fell sharply; on harder letter strings humans and models
    were both poor on originals and variants; on digit matrices the same pattern held for
    one of two variant types; on story analogies GPT models, unlike humans, were sensitive
    to answer order. Hodel and West's early response reported GPT-3 failing the simplest
    modifications of the letter-string tasks on which humans stayed high (non-peer-reviewed
    preprint). [Marr:C] [Evidence:behavioural; Evidence:computational]
    [@lewis2025evaluating; @hodel2023response]
19. **Planning, renamed domains.** As recorded in note 11 (findings 3 and 11), renaming
    Blocksworld actions and predicates cut GPT-4 from about 35% to 0.16% zero-shot, and o1-preview
    reached 52.8% on Mystery Blocksworld against 97.8% on the standard domain, while a
    classical planner solved all instances of both. [Marr:C] [Evidence:computational]
    [@valmeekam2023planning; @valmeekam2025systematic]

#### Inferences
- **By task family (this note's synthesis).** Grade-school arithmetic with renamed values:
  small drops for frontier models by 2024 (note 20, finding 23; finding 11 here). Competition
  mathematics with changed constants: moderate-to-large drops through o1-preview (finding
  12). Competition mathematics whose method no longer applies: 10–25 points for every model
  through early 2025 (finding 11). Unpublished research mathematics: near floor at release
  (finding 13). Code after cutoff: drops in specific model–platform pairs (finding 14).
  Abstract grid concepts: text accuracy at or above human pass@1 by 2025, but with a larger
  share of unintended rules and a large text–image gap (findings 15–16). Letter-string
  analogy in unfamiliar alphabets: model drops with human stability through 2024 models
  (findings 17–18). Renamed planning: large drops, narrowed by o1 (finding 19).
- **Change over time.** Every family with repeated measurement shows later models narrowing
  the gap (ConceptARC 25% to 77%; Mystery Blocksworld near 0 to 53%). No family shows the gap
  closed on the variants that block the familiar method (MATH-P-Hard, Mystery Blocksworld at
  scale), and the ConceptARC gain comes with a different rule profile from humans'. On the
  symbolic-camp criterion (note 09, KQ1), invariance to the values of variables is the test,
  and narrowing is not invariance.

#### Gaps
- No study was found that runs the same hard-perturbation or counterfactual set on 2026
  frontier reasoning models with human controls; Putnam-AXIOM and MATH-Perturb stop at
  o1-class models.
- Stevenson et al.'s per-model accuracies and Beger et al.'s confidence intervals were not
  read.

### KQ3. Does external verification or tool feedback recover performance on verified-novel problems?

#### Takeaway
A sound external checker reliably filters wrong outputs and, combined with resampling,
raises accuracy where the checker exists and candidate generation sometimes succeeds (note
11). Code execution as a tool restores human-level accuracy on counterfactual letter-string
analogies and lifts visual ConceptARC. Gains are bounded by the generator: on problems
where it rarely proposes a correct candidate, and in self-repair without strong feedback,
gains are modest or absent; the checker's soundness and coverage, written by people,
bound what is certified.

#### Cited findings

20. **Sound verifier versus self-critique (cross-reference).** With GPT-4 on Game of 24,
    graph colouring, Blocksworld and Mystery Blocksworld, a sound verifier raised accuracy
    (Blocksworld to the mid-80s), self-critique lowered it in three of four domains, and
    resampling until the sound verifier accepted kept most of the gain (note 11, finding 8).
    [Marr:A] [Evidence:computational] [@stechly2025self; @huang2024large]
21. **Code execution on counterfactual analogies.** GPT-4 with the ability to write and run
    code solved permuted-alphabet letter-string analogies at a level statistically
    indistinguishable from human participants (published version: P = 0.92; the arXiv
    preprint reported P = 0.496) [corrected by verifier], whereas GPT-4 without code was
    reliably below humans; the code was written by the model and used only to convert
    letters to indices. Without code, GPT-4 could not reliably report the interval between
    two letters in the synthetic alphabet. Webb, Holyoak and Lu read this as evidence for
    emergent analogical reasoning with a counting deficit. [Marr:C] [Evidence:computational;
    Evidence:behavioural] [@webb2025evidence] (figures from search excerpts of the published
    version and preprint; the journal text was not read in full)
22. **Tools on ConceptARC.** With grids as images, enabling Python raised o3 from 5.6% to
    29.2%; in text, more reasoning effort helped more than tools, except for o4-mini, where
    tools also helped. Human pass@1 was 73%. [Marr:C] [Evidence:computational]
    [@beger2026distinguishing]
23. **Execution feedback in code generation.** Self-Debugging, in which the model reads
    execution results and explains its code, improved results on several code benchmarks,
    including Spider text-to-SQL, over the authors' baselines [@chen2024teaching]. Olausson
    et al. found, on HumanEval and APPS with Code Llama, GPT-3.5 and GPT-4, that once the
    cost of repair samples is counted, self-repair gains are "often modest, vary a lot
    between subsets of the data, and are sometimes not present at all"; feedback from a
    stronger model or from humans helped substantially, locating the bottleneck in the
    model's feedback on its own code [@olausson2024selfrepair]. [Marr:C]
    [Evidence:computational]
24. **Evaluator-driven search on open problems.** FunSearch and AlphaEvolve pair LLM code
    proposals with a human-written evaluator (note 23, finding 26). AlphaEvolve reports a
    procedure multiplying two 4 × 4 complex-valued matrices with 48 scalar multiplications,
    described as the first improvement in this setting over Strassen's algorithm in 56 years,
    with provably correct outputs (white paper, preprint, v1 2025-06-16). The novelty is of
    the output object, checked by the evaluator, not of the method family; the evaluator and
    problem encoding were supplied by people (note 23). [Marr:C] [Evidence:computational]
    [@novikov2025alphaevolve; @romeraparedes2024mathematical]
25. **Solver-backed geometry and formal proof (cross-reference).** AlphaGeometry and
    AlphaProof obtain certified proofs on olympiad problems by pairing a learned proposer
    with a symbolic deduction engine or the Lean kernel (notes 11 and 20). The novelty
    controls differ: AlphaGeometry's language model was trained only on synthetic theorems
    and proofs, without human demonstrations, and tested on 30 past olympiad problems (25
    solved); AlphaProof was also run on the 2024 IMO, held after its training, solving three
    of the five non-geometry problems with multi-day computation [corrected by verifier].
    The checker certifies each proof but not that the proposer's method is new. [Marr:A]
    [Evidence:computational]
    [@trinh2024solving; @hubert2025olympiad]
26. **Where loops are untested or limited.** A sound checker can only accept candidates the
    generator proposes within the sample budget; this is a property of generate-and-test, not
    an empirical finding. On 110 larger Blocksworld instances (20 or more plan steps),
    o1-preview alone solved 23.63%, mostly on problems needing fewer than 28 steps (note 11,
    finding 11); in the same study an LRM-Modulo loop with a sound external plan verifier and
    back-prompting raised o1-preview to 98.2% within 7 iterations, and Sokoban from 12.7% to
    43.6% (Table 5; these larger instances are unobfuscated Blocksworld, not a renamed
    domain) [corrected by verifier]. FrontierMath reports under 2% at release (finding 13,
    where automatic answer checking is used for scoring, not as feedback); no verifier-loop
    result on FrontierMath was found. In MATH-Perturb, supplying a worked example of the
    original method helped and hurt in similar measure (finding 11), so in-context guidance
    without a check did not recover performance. [Marr:C] [Evidence:computational]
    [@valmeekam2025systematic; @glazer2024frontiermath; @huang2025mathperturb]

#### Inferences
- The pattern across findings 20–26: a sound checker turns generate-and-test into a system
  whose returned answers are correct, and whose accuracy then depends on how often the
  generator proposes a correct candidate within the budget. On verified-novel problems the
  recovered accuracy is therefore an empirical property of generator coverage, not a
  guarantee. Where the "tool" supplies an exact operation the model lacks (counting indices,
  parsing an image), gains are large and narrowly located (findings 21–22).
- Webb et al. read finding 21 as support for emergent analogy in the language model;
  Lewis and Mitchell's position, and the symbolic camp's (note 09, KQ6), is that the
  successful system is a hybrid whose exact operation comes from an interpreter. Both
  readings fit the measured result; they differ on how to attribute it.

#### Gaps
- No study was found that runs a sound-verifier loop on MATH-P-Hard, Putnam-AXIOM
  variations or the counterfactual tasks of Wu et al. with matched sample budgets, which is
  the comparison that would separate generator coverage from checking.
- Webb et al. (2025) tested GPT-4 with code on permuted alphabets only; no code-augmented
  result on Stevenson et al.'s symbol domain was found.

### KQ4. Constructing a new method rather than applying a known one

#### Takeaway
Library-learning systems demonstrably build reusable abstractions inside a domain-specific
language and re-use them, measured by compression and task coverage. For LLM-based library
learners in mathematics, an ablation found that the learned "libraries" were almost never
reused and that gains came from self-correction and self-consistency. Analogical prompting
improves accuracy, but a controlled study found that self-generated irrelevant examples
help as much on some tasks. Evaluator-driven code search produces new objects (algorithms
with fewer operations), whose novelty is checked; whether a new method was constructed is
not measured.

#### Cited findings

27. **Symbolic library learning.** DreamCoder grows a library of lambda abstractions by
    wake-sleep compression and reuses them on later tasks (note 11). Stitch finds
    abstractions by corpus-guided top-down synthesis, 3–4 orders of magnitude faster than
    DreamCoder's deductive method with comparable or better compression. LILO pairs LLM-guided
    synthesis with Stitch compression and automatic documentation of the abstractions,
    improving on DreamCoder in the authors' string-editing, scene-reasoning and graphics
    domains. [Marr:A] [Evidence:computational] [@ellis2021dreamcoder; @bowers2023topdown;
    @grand2024lilo]
28. **LLM libraries that are not reused.** LEGO-Prover keeps a growing library of verified
    Isabelle lemmas for theorem proving and reported accuracy gains [@wang2024legoprover].
    Re-analysing LEGO-Prover and TroVE on miniF2F and MATH, Berlot-Attwell, Rudzicz and Si
    found function reuse "extremely infrequent", and ablations indicated that
    self-correction and self-consistency, not reuse, drove the reported gains (workshop
    paper, preprint). [Marr:C] [Evidence:computational] [@berlotattwell2024library]
29. **Analogical prompting.** Prompting a model to generate relevant problems and solutions
    before solving outperformed zero-shot and manual few-shot chain-of-thought on GSM8K,
    MATH, Codeforces and BIG-Bench tasks [@yasunaga2024large]; Thought Propagation, which
    solves analogous problems and reuses their results, reported gains on shortest-path
    and planning tasks [@yu2024thought]. A controlled study found that self-generated
    *random* examples (for example biological examples for GSM8K) matched or beat relevant
    ones on some tasks, and identified the accuracy of the generated examples as the
    key factor [@qin2025relevant]. [Marr:C] [Evidence:computational]
30. **New objects from evaluator-driven search.** FunSearch (cap-set constructions, bin
    packing heuristics) and AlphaEvolve (finding 24) output programs that are new and
    checked; the search modifies and recombines code fragments under an evaluator. That
    this is "constructing a method" rather than searching a space of programs is the
    authors' framing, and the measured quantity is the evaluator score. [Marr:C]
    [Evidence:computational] [@romeraparedes2024mathematical; @novikov2025alphaevolve]
31. **ARC as a test of method construction.** ARC Prize 2024–2025 progress came from
    program synthesis and test-time refinement loops (note 09, finding 44), and a combined
    induction (program) and transduction approach approached human-level on ARC-AGI-1
    (note 11) [@li2025combining; @chollet2026arc]. ARC-AGI-2 remains far below human
    performance for frontier systems (note 09). [Marr:C] [Evidence:computational]

#### Inferences
- In this literature, "constructing a new method" is operationalised three ways: a new
  abstraction enters a library and is reused (finding 27); a prompted analogue is
  generated and used (finding 29); a new program scores better under an evaluator (finding
  30). Only the first measures reuse directly, and for LLM-based libraries that measure
  came out negative (finding 28). The second has a confound that, controlled, removes the
  relevance effect on some tasks. The third certifies outputs, not methods.
- Human analogy research measures transfer of a method by whether it is applied to a
  structurally matched target after a remote source (KQ1). No machine study found here
  uses that design with a verified-novel target and a human control.

#### Gaps
- No study was found that measures library reuse for LILO or DreamCoder under the
  Berlot-Attwell protocol, so the negative result is not shown to extend to symbolic
  compression-based libraries.
- No replication of Berlot-Attwell et al. was found; it is a workshop paper.

### KQ5. How novelty is verified, and how sound the verifications are

#### Takeaway
Studies use six methods: (a) procedural or template generation; (b) counterfactual
re-parameterisation of a familiar task; (c) expert-written perturbations; (d) post-cutoff
or live collection; (e) newly written, unpublished items; and (f) statistical detection of
contamination. Each guarantees less than "the system has not seen this problem": (a)–(c)
guarantee that the exact item is new but not that its method is unfamiliar; (d) depends on
reported cutoffs that measurement shows are unreliable; (e) depends on custody of the items;
(f) detects only some forms of contamination and can miss others.

#### Cited findings

32. **Generated and counterfactual variants.** GSM-Symbolic, Functional MATH and
    Putnam-AXIOM generate new instances from templates; Wu et al. and the letter-string
    studies change a default assumption (base, indexing, alphabet). These guarantee item
    novelty and preserve the method; they test application, not adaptation. MATH-Perturb's
    hard set is the one design here that also changes the method, verified by expert
    cross-checking; its own similarity measures show the perturbed items remain highly
    retrievable from the originals (mean reciprocal rank 0.986). [Marr:C]
    [Evidence:computational] [@mirzadeh2025gsmsymbolic; @srivastava2024functional;
    @gulati2025putnamaxiom; @wu2024reasoning; @huang2025mathperturb]
33. **Live and post-cutoff collection.** LiveCodeBench and LiveBench refresh items from
    recent sources and score them automatically; LiveBench also avoids LLM and crowd judges
    [@jain2025livecodebench; @white2025livebench]. MathArena evaluates only on competitions
    held after a model's release (note 20). [Marr:C] [Evidence:computational]
34. **Reported cutoffs are unreliable.** Cheng et al. defined an "effective cutoff" per
    resource and found that effective cutoffs often differ from the cutoffs model developers
    report, attributing this to deduplication problems and to old data in new web dumps
    (preprint). [Marr:C] [Evidence:computational] [@cheng2024dated]
35. **Statistical detection.** Oren et al. give a test with provable false-positive control:
    exchangeable benchmark items should be equally likely in any order, so a model's
    preference for the canonical order flags contamination; it needs no access to training
    data or weights. Golchin and Surdeanu flag contamination when a model completes a
    reference instance given its dataset and split name. Duan et al. found that membership
    inference attacks "barely outperform random guessing" on models trained on the Pile
    (160M–12B parameters), because of large data, few epochs and fuzzy member/non-member
    boundaries. A test that detects verbatim ordering or completion can therefore certify
    contamination but not its absence. [Marr:C] [Evidence:computational; Evidence:formal]
    [@oren2024proving; @golchin2024time; @duan2024membership]
36. **Unpublished items depend on custody.** FrontierMath's guarantee is that problems are
    new and unpublished. Its organisers later disclosed that OpenAI commissioned 300 of the
    problems, owns them and has access to their statements and solutions, except for a
    50-problem set then being finalised for which OpenAI receives statements but not
    solutions, so that models can be tested independently on solutions no developer holds
    (non-peer-reviewed blog statement). The cited post does not itself describe any
    agreement about training or any statement on verifying OpenAI's o3 result; those
    claims are not supported by this source. [corrected by verifier] [Marr:C] [Evidence:theoretical]
    [@epochai2025clarifying]
37. **Lexical and partial exposure.** Note 20 records that uncontrolled lexical exposure
    inflates compositional scores by 14–19 points or more [@kim2022uncontrolled], and the
    generalisation taxonomy treats the shift between pretraining data and test data as a
    distinct locus of distribution shift (a "locus" axis, separate from its "shift source"
    axis) that evaluations of pretrained models must account for [@hupkes2023taxonomy]
    [corrected by verifier]. The same applies to method-level novelty: no study here
    verifies that the *method* (as against the item) was absent from training. [Marr:C]
    [Evidence:review]
38. **Novelty on the human side.** Human transfer studies control novelty by design (an
    unfamiliar target such as the radiation problem, measured base rates without a source,
    and counterbalanced sources) and check familiarity by asking or by the no-source control
    group's base rate [@gick1980analogical; @kubricht2017individual]. Children in the
    analogy study were not familiar with the Greek alphabet by design [@stevenson2026can].
    [Marr:C] [Evidence:behavioural]

#### Inferences
- The strongest designs combine method-changing perturbation verified by experts (32)
  with temporal control (33) and a no-source baseline (38). No machine study found combines
  all three.
- Soundness is asymmetric: contamination can be shown (35) but non-contamination of a
  method cannot, so claims that a system adapted a method to a novel problem rest on
  design arguments, not on certificates. This holds for evidence in both directions: a
  drop on variants does not show absence of the skill, and parity does not show absence of
  exposure.

#### Gaps
- No publicly documented contamination audit of the 2025–2026 reasoning models on the
  ConceptARC or letter-string variant sets was found.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|---|---|---|---|---|---|---|---|
| gick1980analogical | Radiation problem after fortress story | College students | Source story; hint vs no hint | ~10% no source, ~30% with source, ~80% after hint | Mapping succeeds once retrieved; retrieval of remote source fails | C | replicated (conceptual, kubricht2017individual) |
| gick1983schema | Two analogues with comparison | College students | One vs two sources; schema quality | Comparison raises spontaneous transfer | Abstract schema supports transfer | C/A | replicated (catrambone1989overcoming; alfieri2013learning) |
| gentner1993roles | Reminding and soundness ratings | Adults | Surface vs relational match | Surface drives retrieval; structure drives soundness | Structural mapping separable from retrieval | A | replicated (programme; trench2025accessing in direction) |
| novick1988analogical | Math word problems | Experts vs novices | Remote analogue; surface distractor | Experts more positive, less negative transfer | Expertise = structural encoding | A | single study (consistent with chi1981categorization) |
| alfieri2013learning | Meta-analysis of case comparison | 57 experiments | Comparison vs other instruction | d = 0.50 | Relational encoding by comparison aids transfer | C | review |
| sala2019near | Second-order meta-analysis | Cognitive-training studies | Near vs far outcomes | Near transfer from WM training; far transfer null once placebo and publication bias controlled [corrected by verifier] | Far transfer of trained skills rare | C | review |
| huang2025mathperturb | Hard vs simple perturbations of MATH | 18 LLMs incl. o1-mini | Method-preserving vs method-breaking edits | 10–25 point drops on hard; small on simple | Application of familiar technique without checking applicability | C | single study |
| gulati2025putnamaxiom | Functional Putnam variants | 19 LLMs incl. o1-preview | Changed constants/variables | o1-preview 51% to 43% on 100 paired problems (Table 2; PMLR abstract's −19.6 later corrected) [corrected by verifier] | Variant sensitivity persists in reasoning model | C | single study (direction matches srivastava2024functional) |
| beger2026distinguishing | ConceptARC with rule reports | o3, o4-mini, Gemini 2.5 Pro, Claude Sonnet 4; humans | Text vs image; effort; tools | Text ≥ human pass@1; image ≤ 29%; ~27% of o3 correct outputs with unintended or wrong rules | Accuracy parity without matching rule profile | C | single study |
| stevenson2026can | Letter-string analogies across alphabets | Children 7–9, adults, 4 LLMs | Latin, Greek, symbols | Humans transfer; LLMs do not | Human transfer domain-general; model transfer not shown | C | replicated in direction (lewis2025evaluating; hodel2023response) |
| webb2025evidence | Counterfactual letter strings with code | GPT-4; humans | Code execution on/off | With code, on par with humans (P = 0.92 published; 0.496 preprint) [corrected by verifier] | Exact operation supplied by interpreter closes gap | C | contested (attribution) |
| olausson2024selfrepair | Self-repair under cost accounting | Code Llama, GPT-3.5, GPT-4 | Repair vs resampling; feedback source | Modest or no gains; better with stronger feedback | Feedback quality, not loop, is the bottleneck | C | single study (direction matches stechly2025self) |
| berlotattwell2024library | Reuse audit of LLM library learners | LEGO-Prover, TroVE | Count reuse; ablations | Reuse extremely infrequent; gains from self-correction | Reported "libraries" not reused | C | single study (preprint) |
| jain2025livecodebench | Date-stamped contest problems | 52 LLMs | Release date vs model cutoff | Stark post-cutoff drop for some models on LeetCode | Temporal control reveals contamination | C | replicated in direction (roberts2024data) |
| oren2024proving | Exchangeability test | Black-box LMs | Canonical vs shuffled order | Provable contamination flags | Contamination certifiable; absence not | C | single study |

## Challenges and responses

- **C1. Reasoning models reach human accuracy on held-out abstraction tasks.** o3 and
  o4-mini with tools matched or exceeded human pass@1 on textual ConceptARC
  [@beger2026distinguishing], and o1-preview solved over half of Mystery Blocksworld
  [@valmeekam2025systematic]. This challenges a blanket claim that language models fail on
  verified-novel tasks. *Response (from the same studies):* the textual success came with a
  larger share of unintended rules than humans' and collapsed with image input; Mystery
  Blocksworld accuracy remained far below the standard domain and below a classical
  planner's guaranteed 100%. On the symbolic-camp criterion, parity on a test set is not
  invariance under the change of variables (note 09, KQ1). Both points concern this
  benchmark; neither shows the capacity absent.
- **C2. Code execution closes the analogy gap.** [@webb2025evidence] *Response:* the result
  shows a hybrid (model plus interpreter) succeeding, with the interpreter supplying the
  exact index arithmetic; Lewis and Mitchell and Stevenson et al. tested models without
  tools [@lewis2025evaluating; @stevenson2026can]. No peer-reviewed reply addressing
  attribution was found (note 09, KQ6 gap).
- **C3. Human far transfer is itself weak.** The human baseline is not a universal
  transferrer: spontaneous remote transfer is about 30% in the classic paradigm, and
  far-transfer effects of training largely vanish under good controls
  [@gick1980analogical; @sala2019near; @detterman1993case]. A comparison that treats humans
  as perfect transferrers overstates the gap. *Response:* the human weakness is in
  retrieval; given the source, about 80% map and apply it [@kubricht2017individual], and
  children and adults transfer letter-string rules to unfamiliar alphabets
  [@stevenson2026can]. The comparable machine condition is therefore the hinted one, in
  which the method is in context, and there models still drop (MATH-Perturb one-shot
  results, finding 11).
- **C4. Perturbation benchmarks may be harder, not just novel.** Hard perturbations change
  difficulty as well as method, and functional variants can introduce harder constants.
  *Response:* MATH-Perturb's simple perturbations control for item novelty, and drops
  concentrate on the hard set; Putnam-AXIOM pairs each variant with its original. No study
  equated difficulty with human solvers; that remains open.
- **C5. Contamination evidence is strong only one way.** Detection methods certify
  contamination but cannot certify its absence [@duan2024membership; @oren2024proving], and
  post-cutoff designs depend on cutoffs that are reported unreliably [@cheng2024dated].
  This weakens successes and failures alike.
- **C6. Library-learning claims overstated.** [@berlotattwell2024library] against
  [@wang2024legoprover]. No reply from the LEGO-Prover or TroVE authors was found.
- **C7. Analogical prompting may not be analogy.** [@qin2025relevant] against
  [@yasunaga2024large]: accuracy, not relevance, of self-generated examples predicted
  gains on some tasks.

## Internal debates

- **Retrieval versus mapping as the locus of human failure.** Structure-mapping theorists
  hold that remote retrieval is hard because retrieval is surface-driven
  [@gentner1993roles; @forbus1995macfac]; Dunbar argues that naturalistic analogising is
  structural and frequent, so laboratory paradigms understate it [@dunbar2001analogical;
  @blanchette2000how]. Trench et al. (2025) find distant analogues retrieved no more than
  surface matches [@trench2025accessing]. Unresolved.
- **Analogy as a domain-general symbolic mapper versus representation construction.**
  Forbus, Gentner and colleagues defend a separable mapping engine; critics argue that the
  hard part is building the representations (note 24). The machine results here bear on
  the same point: rule reports in ConceptARC show that a correct output can come from an
  unintended representation [@beger2026distinguishing].
- **Is transfer a phenomenon or an epiphenomenon?** Detterman argues the latter
  [@detterman1993case]; Barnett and Ceci argue the question is ill-posed without a
  taxonomy [@barnett2002when]; Day and Goldstone argue for representation-dependent
  transfer [@day2012import].
- **Implementing mapping.** SME and ACME are classical algorithms; LISA/DORA implement
  relational binding in a symbolic-connectionist architecture with capacity limits
  [@falkenhainer1989structure; @holyoak1989analogical; @hummel2003symbolic]. Whether
  capacity limits explain the human retrieval bottleneck is not settled by the studies
  here.

## Open questions

- On MATH-P-Hard, does a generate-and-verify loop with a sound answer checker and a fixed
  sample budget recover accuracy to the level of the original problems? Matched-budget
  comparison against unaided sampling would answer it.
- Do 2026 reasoning models with and without code execution transfer letter-string rules to
  Stevenson et al.'s symbol domain at child level? A rerun of the published materials would
  answer it.
- When the source method is supplied in context (the analogue of the human hint), does
  model accuracy on method-breaking perturbations exceed accuracy without it, as human
  accuracy does after a hint? MATH-Perturb's one-shot design with a "check applicability"
  instruction would test it.
- Do symbolic compression-based library learners (DreamCoder, LILO) reuse their learned
  abstractions on held-out tasks at rates that explain their gains? The Berlot-Attwell
  reuse count applied to these systems would answer it.
- Does a human sample given ConceptARC with image input reach the 73% text pass@1, and do
  humans' unintended-rule rates change with modality? A within-subject modality
  manipulation would answer it.

## What would settle it

The subtopic's question is whether people, models and hybrids adapt known methods to
verifiably novel problems, and whether checker feedback closes the gap. Results that would
change the answer:

1. **A matched three-way study.** The same method-breaking problems (MATH-P-Hard style,
   expert-verified, written after every tested model's release and held in custody) given to
   adults with and without a hint naming the source method, to models with and without the
   source in context, and to models in a sound-verifier loop at a fixed sample budget. If
   verified-loop accuracy reached hinted-human accuracy, the claim that checker feedback
   closes the gap would hold for this family; if it stayed at unaided levels, the bottleneck
   would be generation.
2. **Invariance curves.** Accuracy as a function of graded distance from the familiar
   version (renaming only, re-parameterisation, method-breaking), for humans and models. A
   flat curve for models would meet the variable-invariance criterion of note 09; a curve
   that falls only for models would confirm the gap.
3. **Method-level contamination audit.** A training-data search, on an open-data model,
   for the method a "novel" problem requires (not the item), paired with performance. If
   performance tracked method exposure, current novelty verification would be shown
   unsound at the method level; if not, design-based novelty claims would be strengthened.
4. **Reuse evidence for constructed methods.** A system that builds an abstraction on one
   task family and reuses it, as measured by call counts and ablation, on a held-out family
   whose novelty is verified as in (1). Positive reuse with ablation-confirmed benefit would
   be the first direct evidence of method construction in the sense the human literature
   uses.
5. **Rule-profile parity.** Machine rule reports on ConceptARC (or ARC-AGI-2) matching the
   human 90% intended-rule share at human accuracy, in both text and image input. That
   would remove the strongest current objection to the reasoning-model parity results.
6. **Human replication.** A preregistered direct replication of Gick and Holyoak's
   spontaneous-transfer rate, and an extension of Trench et al. to problem-solving
   transfer, would fix the human baseline against which machine "spontaneous" adaptation
   is judged.

## Sources

- [@alfieri2013learning] Alfieri, L., Nokes-Malach, T. J., & Schunn, C. D. (2013). Learning through case comparisons: A meta-analytic review. *Educational Psychologist*, 48(2), 87–113. doi:10.1080/00461520.2013.775712. verified
- [@balunovic2025matharena] Existing key in references.bib (MathArena, NeurIPS 2025 Datasets and Benchmarks). verified
- [@barnett2002when] Barnett, S. M., & Ceci, S. J. (2002). When and where do we apply what we learn? A taxonomy for far transfer. *Psychological Bulletin*, 128(4), 612–637. doi:10.1037/0033-2909.128.4.612. verified
- [@bassok1989interdomain] Bassok, M., & Holyoak, K. J. (1989). Interdomain transfer between isomorphic topics in algebra and physics. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 15(1), 153–166. doi:10.1037/0278-7393.15.1.153. verified
- [@beger2026distinguishing] Beger, C., Yi, R., Fu, S., Denton, K., Moskvichev, A., Tsai, S. W., Rajamanickam, S., & Mitchell, M. (2026). Distinguishing performance from competence in evaluations of humanlike abstract reasoning. *NeurIPS 2026, Track on Evaluations and Datasets*. arXiv:2510.02125 (v5, 2026-10-16, read in full by verifier; earlier title: "Do AI models perform human-like abstract reasoning across modalities?"). verified
- [@berlotattwell2024library] Berlot-Attwell, I., Rudzicz, F., & Si, X. (2024). Library learning doesn't: The curious case of the single-use "library". arXiv:2410.20274 (4th MATH-AI Workshop at NeurIPS 2024; workshop paper; preprint). verified
- [@blanchette2000how] Blanchette, I., & Dunbar, K. (2000). How analogies are generated: The roles of structural and superficial similarity. *Memory & Cognition*, 28(1), 108–124. doi:10.3758/BF03211580. verified
- [@bowers2023topdown] Bowers, M., Olausson, T. X., Wong, L., Grand, G., Tenenbaum, J. B., Ellis, K., & Solar-Lezama, A. (2023). Top-down synthesis for library learning. *Proceedings of the ACM on Programming Languages*, 7(POPL), 1182–1213. doi:10.1145/3571234. verified
- [@catrambone1989overcoming] Catrambone, R., & Holyoak, K. J. (1989). Overcoming contextual limitations on problem-solving transfer. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 15(6), 1147–1156. doi:10.1037/0278-7393.15.6.1147. verified
- [@chen2024teaching] Chen, X., Lin, M., Schärli, N., & Zhou, D. (2024). Teaching large language models to self-debug. *ICLR 2024*. arXiv:2304.05128. verified
- [@cheng2024dated] Cheng, J., Marone, M., Weller, O., Lawrie, D., Khashabi, D., & Van Durme, B. (2024). Dated data: Tracing knowledge cutoffs in large language models. arXiv:2403.12958 (preprint). verified
- [@chi1981categorization] Existing key used in note 24: Chi, M. T. H., Feltovich, P. J., & Glaser, R. (1981). *Cognitive Science*, 5(2), 121–152. doi:10.1207/s15516709cog0502_2. verified (note 24; re-checked against OpenAlex)
- [@chollet2019measure] Existing key in references.bib. verified
- [@chollet2024arc] Existing key in references.bib (non-peer-reviewed technical report). verified
- [@chollet2025arcagi] Existing key in references.bib (preprint). verified
- [@chollet2026arc] Existing key in references.bib (non-peer-reviewed technical report). verified
- [@day2012import] Day, S. B., & Goldstone, R. L. (2012). The import of knowledge export: Connecting findings and theories of transfer of learning. *Educational Psychologist*, 47(3), 153–176. doi:10.1080/00461520.2012.696438. verified
- [@detterman1993case] Detterman, D. K. (1993). The case for the prosecution: Transfer as an epiphenomenon. In D. K. Detterman & R. J. Sternberg (Eds.), *Transfer on trial: Intelligence, cognition, and instruction* (pp. 1–24). Ablex. Pages 1–24 confirmed (PsycINFO record; full text read by verifier). verified
- [@duan2024membership] Duan, M., Suri, A., Mireshghallah, N., Min, S., Shi, W., Zettlemoyer, L., Tsvetkov, Y., Choi, Y., Evans, D., & Hajishirzi, H. (2024). Do membership inference attacks work on large language models? arXiv:2402.07841 (preprint; the arXiv comment states acceptance at COLM 2024, not confirmed in a proceedings record). verified
- [@dunbar2001analogical] Dunbar, K. (2001). The analogical paradox: Why analogy is so easy in naturalistic settings yet so difficult in the psychological laboratory. In D. Gentner, K. J. Holyoak, & B. N. Kokinov (Eds.), *The analogical mind* (pp. 313–334). MIT Press. doi:10.7551/mitpress/1251.003.0013. verified
- [@ellis2021dreamcoder] Existing key in references.bib (PLDI 2021). verified
- [@epochai2025clarifying] Besiroglu, T., & Sevilla, J. (2025, January 23). Clarifying the creation and use of the FrontierMath benchmark. Epoch AI. https://epoch.ai/blog/openai-and-frontiermath (non-peer-reviewed). corrected
- [@falkenhainer1989structure] Falkenhainer, B., Forbus, K. D., & Gentner, D. (1989). The structure-mapping engine: Algorithm and examples. *Artificial Intelligence*, 41(1), 1–63. doi:10.1016/0004-3702(89)90077-5. verified
- [@forbus1995macfac] Forbus, K. D., Gentner, D., & Law, K. (1995). MAC/FAC: A model of similarity-based retrieval. *Cognitive Science*, 19(2), 141–205. doi:10.1207/s15516709cog1902_1. verified
- [@gentner1983structure] Existing key used in note 27: Gentner, D. (1983). Structure-mapping: A theoretical framework for analogy. *Cognitive Science*, 7(2), 155–170. doi:10.1207/s15516709cog0702_3. verified (note 27; re-checked against Crossref)
- [@gentner1993roles] Gentner, D., Rattermann, M. J., & Forbus, K. D. (1993). The roles of similarity in transfer: Separating retrievability from inferential soundness. *Cognitive Psychology*, 25(4), 524–575. doi:10.1006/cogp.1993.1013. verified
- [@gentner2003learning] Gentner, D., Loewenstein, J., & Thompson, L. (2003). Learning and transfer: A general role for analogical encoding. *Journal of Educational Psychology*, 95(2), 393–408. doi:10.1037/0022-0663.95.2.393. verified
- [@gick1980analogical] Gick, M. L., & Holyoak, K. J. (1980). Analogical problem solving. *Cognitive Psychology*, 12(3), 306–355. doi:10.1016/0010-0285(80)90013-4. verified
- [@gick1983schema] Gick, M. L., & Holyoak, K. J. (1983). Schema induction and analogical transfer. *Cognitive Psychology*, 15(1), 1–38. doi:10.1016/0010-0285(83)90002-6. verified
- [@glazer2024frontiermath] Glazer, E., Erdil, E., Besiroglu, T., Chicharro, D., Chen, E., Gunning, A., Falkman Olsson, C., et al. (24 authors) (2024). FrontierMath: A benchmark for evaluating advanced mathematical reasoning in AI. arXiv:2411.04872 (preprint). verified
- [@golchin2024time] Golchin, S., & Surdeanu, M. (2024). Time travel in LLMs: Tracing data contamination in large language models. *ICLR 2024*. arXiv:2308.08493. verified
- [@grand2024lilo] Grand, G., Wong, L., Bowers, M., Olausson, T. X., Liu, M., Tenenbaum, J. B., & Andreas, J. (2024). LILO: Learning interpretable libraries by compressing and documenting code. *ICLR 2024*. arXiv:2310.19791. verified
- [@gulati2025putnamaxiom] Gulati, A., Miranda, B., Chen, E., Xia, E., Fronsdal, K., De Moraes Dumont, B., & Koyejo, S. (2025). Putnam-AXIOM: A functional & static benchmark for measuring higher level mathematical reasoning in LLMs. *Proceedings of the 42nd International Conference on Machine Learning*, PMLR 267, 20723–20747. arXiv:2508.08292 (v3 adds an author and corrects the o1-preview drop). verified
- [@hodel2023response] Hodel, D., & West, J. D. (2023). Response: Emergent analogical reasoning in large language models. arXiv:2308.16118 (non-peer-reviewed preprint). verified
- [@holyoak1987surface] Holyoak, K. J., & Koh, K. (1987). Surface and structural similarity in analogical transfer. *Memory & Cognition*, 15(4), 332–340. doi:10.3758/BF03197035. verified
- [@holyoak1989analogical] Holyoak, K. J., & Thagard, P. (1989). Analogical mapping by constraint satisfaction. *Cognitive Science*, 13(3), 295–355. doi:10.1207/s15516709cog1303_1. verified
- [@huang2024large] Existing key in references.bib (ICLR 2024). verified
- [@huang2025mathperturb] Huang, K., Guo, J., Li, Z., Ji, X., Ge, J., Li, W., Guo, Y., et al. (18 authors) (2025). MATH-Perturb: Benchmarking LLMs' math reasoning abilities against hard perturbations. *Proceedings of the 42nd International Conference on Machine Learning*, PMLR 267, 25311–25328. arXiv:2502.06453 (read in full by verifier). verified
- [@hubert2025olympiad] Existing key in references.bib (Nature 2025). verified
- [@hummel2003symbolic] Hummel, J. E., & Holyoak, K. J. (2003). A symbolic-connectionist theory of relational inference and generalization. *Psychological Review*, 110(2), 220–264. doi:10.1037/0033-295X.110.2.220. Existing key in references.bib. verified
- [@hupkes2023taxonomy] Existing key in references.bib: Hupkes, D., Giulianelli, M., Dankers, V., Artetxe, M., et al. (20 authors) (2023). A taxonomy and review of generalization research in NLP. *Nature Machine Intelligence*, 5(10), 1161–1174. doi:10.1038/s42256-023-00729-y. verified
- [@jain2025livecodebench] Jain, N., Han, K., Gu, A., Li, W.-D., Yan, F., Zhang, T., Wang, S. I., et al. (10 authors) (2025). LiveCodeBench: Holistic and contamination free evaluation of large language models for code. *ICLR 2025*. arXiv:2403.07974. verified
- [@kambhampati2024position] Existing key in references.bib (ICML 2024). verified
- [@kim2022uncontrolled] Existing key in references.bib: Kim, N., Linzen, T., & Smolensky, P. (2022). Uncontrolled lexical exposure leads to overestimation of compositional generalization in pretrained models. arXiv:2212.10769 (preprint; no peer-reviewed version found). verified
- [@kubricht2017individual] Kubricht, J. R., Lu, H., & Holyoak, K. J. (2017). Individual differences in spontaneous analogical transfer. *Memory & Cognition*, 45(4), 576–588. doi:10.3758/s13421-016-0687-7 (full text read). verified
- [@lewis2024using] Existing key in references.bib (CogSci 2024). corrected
- [@lewis2025evaluating] Existing key in references.bib (TMLR 2025). verified
- [@li2025combining] Existing key in references.bib (ICLR 2025). corrected
- [@mirzadeh2025gsmsymbolic] Existing key in references.bib (ICLR 2025). verified
- [@mitchell2023comparing] Mitchell, M., Palmarini, A. B., & Moskvichev, A. (2023). Comparing humans, GPT-4, and GPT-4V on abstraction and reasoning tasks. *Proceedings of the LLM-CP Workshop, AAAI 2024*. arXiv:2311.09247. corrected
- [@moskvichev2023conceptarc] Moskvichev, A., Odouard, V. V., & Mitchell, M. (2023). The ConceptARC benchmark: Evaluating understanding and generalization in the ARC domain. *Transactions on Machine Learning Research*. arXiv:2305.07141. verified
- [@novick1988analogical] Novick, L. R. (1988). Analogical transfer, problem similarity, and expertise. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 14(3), 510–520. doi:10.1037/0278-7393.14.3.510. verified
- [@novikov2025alphaevolve] Existing key used in note 23: Novikov, A., et al. (2025). AlphaEvolve: A coding agent for scientific and algorithmic discovery. arXiv:2506.13131 (white paper; preprint, v1 2025-06-16). verified
- [@olausson2024selfrepair] Olausson, T. X., Inala, J. P., Wang, C., Gao, J., & Solar-Lezama, A. (2024). Is self-repair a silver bullet for code generation? *ICLR 2024*. arXiv:2306.09896. verified
- [@oren2024proving] Oren, Y., Meister, N., Chatterji, N. S., Ladhak, F., & Hashimoto, T. B. (2024). Proving test set contamination in black-box language models. *ICLR 2024*. arXiv:2310.17623. verified
- [@qin2025relevant] Qin, C., Xia, W., Wang, T., Jiao, F., Hu, Y., Ding, B., Chen, R., et al. (2025). Relevant or random: Can LLMs truly perform analogical reasoning? *Findings of the Association for Computational Linguistics: ACL 2025*, 23993–24010. doi:10.18653/v1/2025.findings-acl.1230. verified
- [@reed1974role] Reed, S. K., Ernst, G. W., & Banerji, R. (1974). The role of analogy in transfer between similar problem states. *Cognitive Psychology*, 6(3), 436–450. doi:10.1016/0010-0285(74)90020-6. verified
- [@roberts2024data] Roberts, M., Thakur, H., Herlihy, C., White, C., & Dooley, S. (2024). Data contamination through the lens of time. *ICLR 2024*. arXiv:2310.10628. verified
- [@romeraparedes2024mathematical] Existing key in references.bib (Nature 2024). verified
- [@sala2017does] Sala, G., & Gobet, F. (2017). Does far transfer exist? Negative evidence from chess, music, and working memory training. *Current Directions in Psychological Science*, 26(6), 515–520. doi:10.1177/0963721417712760. verified
- [@sala2019near] Sala, G., Aksayli, N. D., Tatlidil, K. S., Tatsumi, T., Gondo, Y., & Gobet, F. (2019). Near and far transfer in cognitive training: A second-order meta-analysis. *Collabra: Psychology*, 5(1), 18. doi:10.1525/collabra.203. verified
- [@srivastava2024functional] Srivastava, S., M B, A., P, A., Menon, S., Sukumar, A., T, A. S., Philipose, A., Prince, S., & Thomas, S. (2024). Functional benchmarks for robust evaluation of reasoning performance, and the reasoning gap. arXiv:2402.19450 (preprint). verified
- [@stechly2025self] Existing key in references.bib (ICLR 2025). verified
- [@stevenson2026can] Stevenson, C. E., Pafford, A., van der Maas, H. L. J., & Mitchell, M. (2026). Can large language models generalize analogy solving like children can? *Transactions of the Association for Computational Linguistics*, 14, 612–626. doi:10.1162/tacl.a.614. verified
- [@trench2025accessing] Trench, M., Tavernini, L. M., & Minervino, R. A. (2025). Accessing distant analogues over surface matches: How efficient is our retrieval system? *Quarterly Journal of Experimental Psychology*, 78(11), 2379–2389. doi:10.1177/17470218241308032. verified
- [@trinh2024solving] Existing key in references.bib (Nature 2024). verified
- [@valmeekam2023planbench] Existing key in references.bib (NeurIPS 2023 Datasets and Benchmarks). verified
- [@valmeekam2023planning] Existing key in references.bib (NeurIPS 2023). verified
- [@valmeekam2025systematic] Existing key in references.bib (TMLR 2025). verified
- [@wang2024legoprover] Wang, H., Xin, H., Zheng, C., Li, L., Liu, Z., Cao, Q., Huang, Y., et al. (2024). LEGO-Prover: Neural theorem proving with growing libraries. *ICLR 2024*. arXiv:2310.00656. verified
- [@webb2023emergent] Existing key in references.bib (Nature Human Behaviour 2023). verified
- [@webb2025evidence] Existing key in references.bib (PNAS Nexus 2025). verified
- [@white2025livebench] White, C., Dooley, S., Roberts, M., Pal, A., Feuer, B., Jain, S., Shwartz-Ziv, R., et al. (18 authors) (2025). LiveBench: A challenging, contamination-limited LLM benchmark. *ICLR 2025*. arXiv:2406.19314. verified
- [@wu2024reasoning] Existing key in references.bib (NAACL 2024). verified
- [@yasunaga2024large] Existing key used in earlier notes: Yasunaga, M., Chen, X., Li, Y., Pasupat, P., Leskovec, J., Liang, P., Chi, E. H., & Zhou, D. (2024). Large language models as analogical reasoners. *ICLR 2024*. arXiv:2310.01714. verified
- [@yu2024thought] Yu, J., He, R., & Ying, R. (2024). Thought propagation: An analogical approach to complex reasoning with large language models. *ICLR 2024*. arXiv:2310.03965. verified
- [@zhang2024careful] Existing key in references.bib (GSM1k, NeurIPS 2024 Datasets and Benchmarks). verified
