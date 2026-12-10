---
id: "24"
slug: problem_formulation_theory_revision
title: "Problem formulation, hypothesis generation and theory revision: how ill-defined problems are made well defined"
cluster: E
status: verified
created: 2026-12-10
method: LLM-assisted literature search; see workflows/
tools: [web search, Crossref, OpenAlex, arXiv API, alphaXiv]
queries:
  - "Simon 1973 structure of ill structured problems; Reitman 1965 cognition and thought"
  - "Getzels Csikszentmihalyi creative vision problem finding; discovery-oriented behavior artists"
  - "problem finding and creativity meta-analysis"
  - "Simon Hayes understanding process problem isomorphs; Kotovsky Hayes Simon Tower of Hanoi isomorphs"
  - "Kaplan Simon in search of insight; Ohlsson restructuring revisited; Knoblich constraint relaxation chunk decomposition"
  - "MacGregor Ormerod Chronicle nine-dot process model; Fleck Weisberg insight versus analysis; Weisberg integrated theory insight"
  - "Schooler Ohlsson Brooks verbal overshadowing insight; Fleck Weisberg verbal protocols candle problem"
  - "Goel Pirolli design problem spaces; Chi Feltovich Glaser physics problems; Rittel Webber wicked problems"
  - "Wareham computational complexity insight representation change theory"
  - "BACON data-driven discovery; Bradshaw Langley Simon; Kulkarni Simon KEKADA; Klahr Dunbar dual space search"
  - "Ritchie Hanna AM case study; Lenat Brown why AM and EURISKO appear to work"
  - "Chalmers French Hofstadter high-level perception critique; Forbus Gentner Markman Ferguson reply"
  - "King robot scientist 2004; automation of science Adam 2009; Eve drug repositioning"
  - "Schmidt Lipson distilling natural laws; AI Feynman; SINDy; SRBench; symbolic regression NP-hard"
  - "AI Scientist Sakana; evaluating Sakana's AI Scientist; plagiarism AI generated research"
  - "can LLMs generate novel research ideas; ideation-execution gap"
  - "AI co-scientist; cf-PICI phage tails Penades Cell 2025; Coscientist autonomous chemical research"
  - "Bylander complexity of abduction; Eiter Gottlob logic-based abduction; Nordh Zanuttini tractable abduction; parameterized complexity of abduction"
  - "abductive logic programming Kakas Kowalski Toni; interpretation as abduction Hobbs; ILP at 30"
  - "explanatory coherence Thagard; abductive commonsense reasoning ART"
  - "AGM partial meet contraction revision; recovery postulate; Katsuno Mendelzon; Darwiche Pearl iterated revision"
  - "complexity propositional knowledge base revision; size of revised knowledge base; model checking revision; parameterized complexity of belief revision"
  - "Elio Pelletier belief change propositional update; Johnson-Laird inconsistency to consistency; Chinn Brewer anomalous data"
  - "Wason 2-4-6; Klayman Ha positive test strategy"
  - "ripple effects knowledge editing; Belief-R belief revision language models"
  - "mixed-initiative interaction Allen Guinn Horvitz; principles of mixed-initiative user interfaces"
  - "requirements elicitation techniques systematic review Dieste Juristo"
  - "problem structuring methods Rosenhead Mingers; evaluating systemic problem structuring methods"
  - "clarifying questions LLM code generation ClarifyGPT; MediQ question-asking; task ambiguity; GATE eliciting preferences; LLMs get lost in multi-turn conversation"
  - "Berry Broadbent verbalizable knowledge; Nisbett Wilson telling more than we can know"
  - "van Rooij Wright Wareham intractability heuristics"
related_topics: ["09", "11", "13", "18", "21", "22", "23", "25", "26", "27"]
---

# Problem formulation, hypothesis generation and theory revision: how ill-defined problems are made well defined

## Scope

This note covers the step *before* search: how a problem solver, human or machine, turns
an ill-defined situation into a well-defined problem (states, operators, goal test,
hypothesis language), how candidate hypotheses and explanations are generated (abduction,
induction), how theories are revised when data conflict with them, and what each of these
operations costs computationally. It extends two existing notes and does not repeat them:

- **Note 13 (D1)** records Fodor's argument that belief fixation is "Quinean and isotropic"
  and therefore a problem for classical computation, the in-camp replies, and the gap that
  "no formal result on the tractability of Fodorian abduction was located"
  [@fodor2000mind]. KQ3, KQ4 and KQ6 below supply the formal complexity literature that
  note 13 did not cover.
- **Note 21** covers conceptual change in childhood and science (Carey's Quinian
  bootstrapping, Nersessian's model-based reasoning, the Vosniadou framework-theory
  dispute) [@carey2009origin; @nersessian2008creating]. KQ4 here covers the formal and
  experimental literature on belief and theory revision of already-available concepts and
  only cross-references conceptual change.

Left to other notes: verification of machine-written models and specifications (22);
test oracles and machine-written checkers, including FunSearch and AlphaEvolve as
propose-and-select systems (23); analogical transfer to novel problems (25); formalisation
of philosophical claims (26); category-theoretic transfer (27); LLM planning failures and
LLM-Modulo (09, 11). Machine systems are described by what they did and how it was
measured; nothing here is a claim about their internal workings.

## Key findings

### KQ1. Ill-structured problems, problem finding and representational change

**Takeaway.** The classical symbolic account treats an ill-structured problem as one whose
problem space is not yet fixed, and problem formulation as the construction (or change) of a
representation over which ordinary search then runs. There is good experimental support for
the claim that representation, not search capacity, governs difficulty, and for specific
mechanisms of representational change in insight. It is contested whether insight needs a
special process at all, and the evidence that "problem finding" predicts creative quality is
real but modest and heterogeneous.

1. Reitman introduced the notion of "ill-defined" problems as problems with "open
   constraints": parameters of the start state, goal or transformations that the statement
   leaves unspecified and that the solver must close. [Marr:C] [Evidence:theoretical]
   [@reitman1965cognition]
2. Newell and Simon's problem-space theory models problem solving as heuristic search in a
   space of knowledge states generated by operators from an initial state towards a goal
   test; the theory applies directly only once such a space has been constructed. [Marr:C/A]
   [Evidence:theoretical; behavioural: think-aloud protocols on cryptarithmetic, logic and
   chess] [@newell1972human]
3. Simon argued that "the boundary between well structured and ill structured problems is
   vague, fluid and not susceptible to formalization", that any problem looks ill structured
   to a serial solver with access to a very large memory or to the real-world consequences of
   its actions, and that no new kinds of concept or technique are needed for AI to handle
   such domains: ill-structured problems are solved by decomposing them into well-structured
   subproblems whose spaces are fetched from memory as the work proceeds. [Marr:C/A]
   [Evidence:theoretical] [@simon1973structure]
4. Rittel and Webber's "wicked problems" give the opposing characterisation for social
   planning: such problems have no definitive formulation, no stopping rule, and solutions
   that are better or worse rather than true or false; formulating the problem is the
   problem. [Marr:C] [Evidence:theoretical] [@rittel1973dilemmas]
5. Simon and Hayes's UNDERSTAND work showed that people solving formally isomorphic
   problems build problem representations that follow the wording of the instructions
   rather than the abstract structure, so isomorphs of the same space differ in difficulty;
   Kotovsky, Hayes and Simon found several-fold differences in solution time among Tower of
   Hanoi isomorphs, attributing them to how the move rules are represented and to the
   working-memory load of applying them. [Marr:A] [Evidence:behavioural; computational]
   [@simon1976understanding; @kotovsky1985why]
6. Chi, Feltovich and Glaser found that physics experts sort problems by underlying
   principle (for example conservation of energy) while novices sort by surface features
   (inclined planes, springs), indicating that expertise changes the representation a
   problem is given before any search starts. [Marr:A] [Evidence:behavioural]
   [@chi1981categorization]
7. Goel and Pirolli compared think-aloud protocols from architects, mechanical engineers
   and instructional designers and argued that design problem spaces differ systematically
   from those of well-structured puzzles, with an extended problem-structuring phase,
   incremental commitment and personalised stopping criteria. [Marr:A] [Evidence:behavioural]
   [@goel1992structure]
8. **Problem finding.** In a study of 31 advanced art students producing a still-life
   drawing, "discovery-oriented" behaviour during problem formulation (handling and
   arranging objects, changing the arrangement) correlated with judged originality but not
   with craftsmanship of the product; the book-length follow-up reports that these
   problem-finding measures also related to artistic success years later. [Marr:C]
   [Evidence:behavioural] [@csikszentmihalyi1971discovery; @getzels1976creative]
9. A meta-analysis of 40 studies (1960–2015; N = 6,649) found a pooled correlation of
   r = .22 (95% CI .11–.32) between problem-finding measures and creativity, with high
   heterogeneity moderated by age, divergent-thinking index and problem domain. The
   effect is reliable but small. [Marr:C] [Evidence:review] [@abdulla2020problem]
10. **Insight as representational change.** Kaplan and Simon modelled insight in the
    mutilated-checkerboard problem as search for a new representation (the parity of
    covered squares), guided by a "notice invariants" heuristic; cues that made parity
    salient shortened solution. Ohlsson's representational change theory holds that
    impasses arise from an inappropriate initial representation and are broken by
    elaboration, constraint relaxation or re-encoding. [Marr:A] [Evidence:behavioural;
    theoretical] [@kaplan1990search; @ohlsson1984restructuring]
11. Knoblich, Ohlsson, Haider and Rhenius tested two mechanisms of representational
    change, constraint relaxation and chunk decomposition, in four matchstick-arithmetic
    experiments. Their difficulty and transfer predictions were confirmed: problems needing
    relaxation of tighter constraints (on operators rather than values) or decomposition of
    tighter perceptual chunks were harder. [Marr:A] [Evidence:behavioural]
    [@knoblich1999constraint]
12. Wareham formalised an extended representational change theory (problem-space search
    plus restructuring) and proved it intractable in general, while identifying parameter
    restrictions under which it can and cannot be solved quickly; several informal
    conjectures about what makes insight feasible turned out to be incomplete explanations.
    [Marr:C] [Evidence:formal] [@wareham2018roles]

**Challenges inside KQ1.** MacGregor, Ormerod and Chronicle modelled the nine-dot problem
with ordinary means-ends heuristics (maximisation and progress monitoring); their model
predicted performance across five experiments without a special restructuring process,
which they offer as an account of insight within standard problem-space search
[@macgregor2001information]. Fleck and Weisberg's think-aloud study (60 solvers plus 35
silent controls) found the "classic" impasse–restructuring–insight sequence in only a small
minority of solutions, with most solutions coming from direct application of knowledge,
heuristics or information gained from failed attempts [@fleck2013insight]. Weisberg proposes
an integrated theory in which both "special-process" and "business-as-usual" mechanisms
contribute [@weisberg2015toward]. These are disputes *within* the symbolic,
problem-space framework about whether representational change is a distinct operation;
none abandons structured representation.

*Inferences (this note).* Simon's position (finding 3) and the wicked-problems position
(finding 4) are both compatible with the data in findings 5–11, because those data concern
puzzles whose final space is well defined. No study located measures human formulation of
a genuinely open problem against an independent criterion of formulation quality; the
art-student and meta-analytic evidence (findings 8–9) uses product creativity as the
criterion.

*Gaps.* No replication of the Getzels and Csikszentmihalyi longitudinal finding with a
preregistered design was located.

### KQ2. Computational scientific discovery: formulating versus solving

**Takeaway.** Discovery systems from BACON to current symbolic-regression and
language-model systems have repeatedly succeeded at *solving* a discovery problem once
someone has fixed the variables, the hypothesis language and the evaluation criterion.
Systems that also choose the question have been demonstrated in narrower settings (robot
scientists within a fixed logical model; language-model idea generators judged by human
reviewers), and their measured weaknesses concentrate exactly at formulation: novelty
judgement, feasibility, and whether an idea survives execution.

1. BACON rediscovered quantitative laws (for example Kepler's third law, Ohm's law) by
   heuristic search for invariants over data supplied as named variables; the programme was
   presented as evidence that discovery is ordinary problem solving and is the source of the
   "normal problem solving" view of discovery. [Marr:A] [Evidence:computational]
   [@langley1981data; @bradshaw1983studying; @langley1987scientific]
2. KEKADA simulated the experimental strategy of Krebs's discovery of the urea cycle using
   surprise-driven heuristics for choosing the next experiment; Klahr and Dunbar's
   participants (20 and 10 adults) discovering the function of an unfamiliar device either
   searched a hypothesis space from memory or generalised from experiments (an experiment
   space), and participants who could not generate the correct rule beforehand found it
   only by experimenting. [Marr:A] [Evidence:computational; behavioural]
   [@kulkarni1988processes; @klahr1988dual]
3. **Critique of hand-supplied representations.** Chalmers, French and Hofstadter argued
   that BACON (and the Structure-Mapping Engine) succeed only because their inputs are
   hand-coded representations that already encode the relevant variables, so the hard part
   of discovery ("high-level perception") is done by the programmers; Forbus, Gentner,
   Markman and Ferguson replied that most of the specific arguments against the
   Structure-Mapping Engine were incorrect, that "analogy as high-level perception" is too
   vague to serve as a technical proposal, and that analogical mapping is a domain-general
   process that can be modelled separately from representation construction (analogy only
   "looks like" high-level perception). [corrected by verifier]
   [Marr:A] [Evidence:theoretical] [@chalmers1992high; @forbus1998analogy]
4. Ritchie and Hanna argued that the published accounts of Lenat's AM left its
   techniques obscure despite its impressive performance, so that its reported discoveries
   could not clearly be attributed to the stated mechanisms; Lenat and Brown conceded that
   AM worked largely because the syntax of its LISP representation mapped closely onto
   elementary mathematical concepts, and that discovering new heuristics proved far harder
   than expected because heuristics lacked a comparable representation, while reporting
   some recent progress on that problem with EURISKO. [corrected by verifier] [Marr:A] [Evidence:computational; theoretical]
   [@ritchie1984am; @lenat1984why]
5. **Robot scientists.** King and colleagues' Robot Scientist selected experiments to
   identify gene function in a yeast aromatic-amino-acid pathway within a logical model of
   metabolism with deleted genes, and its active selection strategy outperformed random and
   cheapest-experiment strategies. "Adam" later generated and tested functional-genomics
   hypotheses about orphan enzymes in yeast, with conclusions confirmed by manual
   experiments; "Eve" screened and repositioned compounds against neglected tropical
   disease targets. In each case the hypothesis space was bounded by a human-built
   ontology and background model. [Marr:A] [Evidence:computational; behavioural
   (laboratory)] [@king2004functional; @king2009automation; @williams2015cheaper]
6. **Equation discovery.** Schmidt and Lipson's search over free-form expressions
   recovered Hamiltonians, Lagrangians and conservation laws from motion-tracking data
   "without any prior knowledge about physics", using a nontriviality criterion the
   authors specified; AI Feynman recovered all 100 test equations from the Feynman Lectures
   (previous public software 71) and raised success on a harder set from 15% to 90%;
   sparse identification (SINDy) recovers governing equations given a chosen library of
   candidate terms. [Marr:A] [Evidence:computational]
   [@schmidt2009distilling; @udrescu2020ai; @brunton2016discovering]
7. Benchmarking and complexity qualify these successes: SRBench compared symbolic
   regression methods on real-world and ground-truth problems and found that rankings
   differed between those settings and that exact recovery fell as noise was added;
   symbolic regression has been proved NP-hard. [Marr:C/A] [Evidence:computational;
   formal] [@lacava2021contemporary; @virgolin2022symbolic]
8. Language-model-assisted equation discovery (LLM-SR) and the LLM-SRBench critique that
   standard test equations may be recalled rather than discovered are covered in note 22;
   FunSearch's human-written evaluator is covered in note 23. Both are cases of a human
   formulating the problem as a scoring function. [Marr:A] [Evidence:computational]
   [@shojaee2025llmsr; @shojaee2025llmsrbench; @romeraparedes2024mathematical]
9. **Literature-based hypothesis generation** predates language models: Swanson
   generated the hypothesis that dietary fish oil might benefit Raynaud's syndrome by
   linking two literatures that did not cite each other. [Marr:A] [Evidence:computational
   (manual procedure)] [@swanson1986fish]
10. **Language-model idea generation, human-judged.** In a blinded study with over 100
    NLP researchers, ideas from a language-model ideation agent were rated more novel
    (p < 0.05) than expert-written ideas and slightly weaker on feasibility; the authors
    also report failures of the system's self-evaluation and low diversity of generated
    ideas. In a follow-up, 43 experts each spent over 100 hours executing randomly assigned
    ideas; after execution, scores for the model-generated ideas fell significantly more
    than for human ideas on all metrics, and for many metrics the ranking flipped.
    [Marr:C] [Evidence:behavioural (expert review)]
    [@si2025can; @si2025ideation] (follow-up published at ICLR 2026; arXiv v1 2025-06-25)
11. Thirteen experts asked to look for overlap with prior work judged 24% of 50
    model-generated research documents to be paraphrased or substantially borrowed from
    existing work (confirmed by the source papers' authors), with only a small fraction
    appearing completely novel; automated plagiarism detectors did not catch them.
    [Marr:C] [Evidence:behavioural (expert review)] [@gupta2025all] (ACL 2025; arXiv
    version 2025-09-05)
12. An independent evaluation of the "AI Scientist" pipeline [@lu2024ai] found poor novelty
    assessment (established techniques classified as novel), 42% of experiments failing
    from coding errors, minimal code modification between iterations, a median of five
    citations, and some hallucinated numerical results, while noting very low cost per
    paper. [Marr:C] [Evidence:computational] [@beel2025evaluating] (SIGIR Forum 2025;
    arXiv version 2025-10-15). The original system paper is a non-peer-reviewed preprint.
13. **Positive cases.** The multi-agent "co-scientist" system generated hypotheses
    conditioned on a stated research objective; its developers report drug-repurposing
    candidates for acute myeloid leukaemia validated in vitro (peer-reviewed, *Nature*
    2026; first posted 2025 as the preprint "Towards an AI co-scientist")
    [@gottweis2025accelerating]. Penadés and
    colleagues posed it a question their laboratory had resolved experimentally but not yet
    published (how capsid-forming phage-inducible chromosomal islands spread across
    species); its top-ranked hypothesis matched the confirmed mechanism (hijacking of
    diverse phage tails), and the authors benchmarked it against other models
    (peer-reviewed, Cell 2025) [@penades2025ai]. Coscientist planned and executed chemical
    experiments, including reaction optimisation, from goals stated by people
    [@boiko2023autonomous]. In all three the research question was posed by humans.
    [Marr:C] [Evidence:computational; behavioural (laboratory)]

*Inferences (this note).* Across five decades the division is stable: where formulation is
fixed by people (variables, candidate-term library, ontology, evaluator, research question)
machine systems have repeated, measurable successes; where the system must judge what is
worth asking, the measured failures cluster (findings 10–12). The Penadés case (finding 13)
is the strongest positive evidence of hypothesis generation, but the question was
human-posed and the evaluation is a single case with the investigators as judges.

*Gaps.* No study located compares machine and human *problem formulation* on a shared
open-ended task with an outcome measure (as in finding 10's execution design) rather than
idea ratings. Whether the co-scientist's matching hypothesis could have been reached from
published literature on related islands was not independently assessed in the sources read.

### KQ3. Abduction and hypothesis generation: formal accounts, complexity, systems, people

**Takeaway.** Logic-based abduction is well formalised and provably harder than deduction:
finding minimal or best explanations sits at the second level of the polynomial hierarchy
in general, with mapped tractable fragments and parameterised results. Implemented
abductive and inductive logic programming systems work, but rely on a user-specified
vocabulary of abducibles or a language bias, which is where formulation is located. Human
hypothesis generation is shaped by memory search and test strategy; language models show a
large gap to humans on a constructed abductive benchmark.

1. Josephson and Josephson treat abduction as inference to the best explanation and
   describe a family of implemented diagnostic and interpretive systems built on that
   account. [Marr:C/A] [Evidence:theoretical; computational] [@josephson1994abductive]
2. Bylander, Allemang, Tanner and Josephson showed that finding an explanation is
   polynomial when hypotheses contribute independently and monotonically, but becomes
   NP-hard when hypotheses can be incompatible or cancel one another's effects, and that
   finding a *best* explanation is NP-hard under weak conditions. [Marr:C] [Evidence:formal]
   [@bylander1991computational]
3. Eiter and Gottlob showed for propositional theories that the basic decision problems of
   abduction under subset-minimality and related criteria are complete for the second
   level of the polynomial hierarchy, rising to the third level with prioritisation:
   "abduction is harder than deduction". [Marr:C] [Evidence:formal] [@eiter1995complexity]
4. Tractable cases have been mapped: Nordh and Zanuttini classify restrictions on the
   theory and on hypotheses that make propositional abduction tractable; Fellows, Pfandler,
   Rosamond and Rümmele give a parameterised analysis across fragments and natural
   parameters, identifying both fixed-parameter-tractable cases and intractable ones.
   [Marr:C] [Evidence:formal] [@nordh2008what; @fellows2012parameterized]
5. Abductive logic programming extends logic programs with abducible predicates and
   integrity constraints, so that explanations are sets of abducibles consistent with the
   constraints; Hobbs and colleagues modelled discourse interpretation as finding the
   least-cost ("weighted") abductive proof of a sentence's logical form. [Marr:A]
   [Evidence:formal; computational] [@kakas1992abductive; @hobbs1993interpretation]
6. Inductive logic programming learns logic programs from examples and background
   knowledge; a 30-year review stresses that results depend on the language bias (which
   predicates and clause forms may appear) supplied by the user. [Marr:A]
   [Evidence:review] [@muggleton1991inductive; @cropper2022inductive]
7. Thagard's theory of explanatory coherence (ECHO) treats acceptance of hypotheses as
   maximising coherence among propositions linked by explanation and contradiction;
   Thagard and Verbeurgt proved the general coherence problem NP-hard and gave approximation
   algorithms. [Marr:C/A] [Evidence:theoretical; formal]
   [@thagard1989explanatory; @thagard1998coherence]
8. **People.** In Wason's 2-4-6 task, participants tended to propose and test instances
   consistent with their current hypothesis and announced over-specific rules; Klayman and
   Ha reinterpreted this as a positive test strategy that is often informative and fails
   mainly when the true rule is broader than the hypothesis. Klahr and Dunbar's
   participants generated hypotheses either by memory search or by generalising from
   experiments (KQ2, finding 2). [Marr:A] [Evidence:behavioural]
   [@wason1960failure; @klayman1987confirmation; @klahr1988dual]
9. When given an inconsistency, people tend to create an explanation of how it arose rather
   than only retracting a premise, and a computer implementation of the mental-model theory
   reproduces the main patterns. [Marr:A] [Evidence:behavioural; computational]
   [@johnsonlaird2004reasoning]
10. **Language models.** On αNLI (choosing the more plausible of two explanations for a
    pair of observations), the best model reported in the benchmark paper scored about 69%
    against about 91% for humans, and generation of explanations was weaker still.
    [Marr:C] [Evidence:computational] [@bhagavatula2020abductive]

*Inferences (this note).* Findings 2–4 give the formal content that note 13 reported as
missing: abduction of the Fodorian kind (best explanation relative to a whole theory) is
intractable in the worst case, with tractability only under restrictions on the theory or
the hypothesis vocabulary. This supports Fodor's pessimism only at the computational level
and only for unrestricted inputs; whether realistic inputs fall within the tractable
parameter ranges is an empirical question (KQ6).

*Gaps.* No study located measures how humans choose the set of abducibles (the hypothesis
vocabulary) itself, which is the formulation step in abductive logic programming.

### KQ4. Theory and belief revision: AGM and its critics, implemented systems, complexity, psychology

**Takeaway.** The AGM postulates define rational revision of a deductively closed theory
under minimal change; their critics target the recovery postulate, iteration and the
idealisation of closed theories. Revision of finite bases is intractable in general (second
level of the polynomial hierarchy; revised bases may be incompressible), with fixed-parameter
tractability when the knowledge base and the new information share few atoms. People do not
follow formal minimal-change definitions, and language models revise poorly on dedicated
benchmarks. Conceptual change proper is in note 21.

1. Alchourrón, Gärdenfors and Makinson characterised contraction and revision of a
   deductively closed theory by rationality postulates and showed that partial meet
   contraction functions satisfy them. [Marr:C] [Evidence:formal]
   [@alchourron1985logic; @gardenfors1988knowledge]
2. Critics question the recovery postulate (contracting and then re-adding a belief should
   restore the original theory) [@makinson1987status]; Darwiche and Pearl showed that
   AGM places almost no constraint on *iterated* revision and added postulates for it
   [@darwiche1997logic]; Katsuno and Mendelzon recast revision of finite propositional bases
   in model-theoretic terms (a preorder over interpretations) [@katsuno1991propositional].
   [Marr:C] [Evidence:formal]
3. Truth-maintenance systems implement revision bookkeeping: Doyle's TMS records
   justifications and retracts unsupported beliefs; de Kleer's ATMS labels each belief with
   minimal assumption sets (details in note 22). [Marr:A] [Evidence:formal; computational]
   [@doyle1979truth; @dekleer1986assumption]
4. Eiter and Gottlob showed that deciding whether a formula follows from a revised
   propositional base is complete for the second level of the polynomial hierarchy for most
   of the revision and update operators studied (one operator is lower); Liberatore and
   Schaerf showed that model checking for revision and update is also intractable for most
   operators; Cadoli, Donini, Liberatore and Schaerf showed that revision formalisms differ
   in this respect: for some the revised base can be represented in polynomial size, while
   for others it cannot unless the polynomial hierarchy collapses [corrected by verifier].
   [Marr:C] [Evidence:formal]
   [@eiter1992complexity; @liberatore2001belief; @cadoli1999size]
5. Pfandler, Rümmele, Wallner and Woltran gave the first systematic parameterised analysis
   of belief revision: an fpt algorithm based on the number of atoms shared by the knowledge
   base and the revision formula, which is fpt only when further parameters make the
   satisfiability of the base and of the revision formula fpt (with the shared-atom bound
   alone the problem is complete for FPT^NP[f(k)], i.e. solvable with f(k) NP-oracle
   calls), with hardness results (co-W[1], para-Θ2P) for other parameters. [corrected by
   verifier] [Marr:C] [Evidence:formal] [@pfandler2015parameterized]
6. **People.** Elio and Pelletier found that participants abandoned conditional sentences
   more readily than ground facts when new information contradicted a conclusion, even when
   either choice restored consistency; the preference was stronger with natural-language
   cover stories, depended on whether the contradicted conclusion came from modus ponens or
   modus tollens, and on multi-model problems participants followed none of four formal
   definitions of minimal change. [Marr:C/A] [Evidence:behavioural] [@elio1997belief]
7. Chinn and Brewer's review of science learners and scientists lists seven responses to
   anomalous data (ignore, reject, exclude, hold in abeyance, reinterpret, make peripheral
   change, change theory), only the last of which accepts the data and changes the theory;
   the other six discount the data to protect the prior theory, and the authors analyse the
   factors that make theory change more likely (no frequency ranking is reported in the
   abstract) [corrected by verifier]. [Marr:A]
   [Evidence:review] [@chinn1993role]
8. **Language models.** On RippleEdits (5,000 factual edits), knowledge-editing methods
   did not propagate an edit to the facts it entails, and a simple in-context baseline
   scored best; on Belief-R, about 30 language models generally failed to revise earlier
   conclusions given new premises, and models that revised readily did worse when no
   revision was needed. [Marr:C] [Evidence:computational]
   [@cohen2024evaluating; @wilie2024belief]
9. Conceptual change (new primitives, differentiation, coalescence) differs from revision
   of beliefs stated in a fixed vocabulary; for the developmental and historical evidence
   see note 21 [@carey2009origin; @nersessian2008creating]. [Marr:C] [Evidence:review]

*Inferences (this note).* Every AGM-style result presupposes a fixed language; revision that
requires new vocabulary (note 21) is outside its scope by construction. The parameterised
result (finding 5) suggests a precise empirical question: how many atoms do new
information and existing beliefs share in realistic revision problems?

*Gaps.* No psychological study located measures the shared-vocabulary parameter in real
revision episodes.

### KQ5. Mixed-initiative elicitation and refinement of problem statements

**Takeaway.** Mixed-initiative design principles are well articulated, but outcome evidence
is thin. In requirements engineering the aggregated evidence on elicitation techniques is
small and could not be meta-analysed; problem-structuring methods are supported mainly by
single case studies. For language models, controlled studies show clarifying questions can
raise task success in code generation and that model-led elicitation can beat user-written
prompts, but also that naive question-asking can lower diagnostic accuracy and that
performance falls sharply when tasks are specified across turns.

1. Allen, Guinn and Horvitz define mixed-initiative interaction as a flexible strategy in
   which each party contributes what it is best suited to, with initiative shifting
   opportunistically; Horvitz lists principles for mixed-initiative interfaces, including
   weighing the cost of interrupting the user against the value of acting. [Marr:C]
   [Evidence:theoretical] [@allen1999mixed; @horvitz1999principles]
2. Dieste and Juristo's systematic review of requirements-elicitation experiments located
   30 empirical studies (26 publications) testing 43 techniques on 50 response variables;
   meta-analysis could not be applied, and aggregation yielded 17 pieces of knowledge,
   chiefly about interviews, laddering, sorting and protocol analysis. [Marr:C]
   [Evidence:review] [@dieste2011systematic]
3. Problem structuring methods (soft systems methodology, strategic options development
   and analysis, strategic choice) aim to produce either a well-defined project for
   standard analysis or an agreed course of action among stakeholders; Midgley and
   colleagues note that evidence for their value usually rests on single case studies of
   intervention and propose a framework for cross-method evaluation.
   [Marr:C] [Evidence:review; theoretical]
   [@rosenhead1996what; @mingers2004problem; @midgley2013towards]
4. In code generation, ClarifyGPT detects ambiguous requirements by checking consistency of
   sampled programs and asks targeted questions; with ten human participants it raised
   GPT-4's Pass@1 on MBPP-sanitized from 70.96% to 80.80%, and with simulated users
   raised average performance across five benchmarks in the published version (four in the
   arXiv preprint). [Marr:C] [Evidence:computational;
   behavioural (n = 10)] [@mu2024clarifygpt] (FSE 2024; arXiv 2310.10996)
5. In preregistered experiments in three domains, language models prompted to elicit
   intended behaviour by asking questions or generating edge cases obtained responses that
   were often more informative than user-written prompts or labels, and users reported less
   effort. [Marr:C] [Evidence:behavioural] [@li2023eliciting] (ICLR 2025; arXiv 2023)
6. On MediQ, directly prompting models to ask clarifying questions *degraded* diagnostic
   performance; abstention-based strategies improved accuracy by 22.3% but stayed below
   the complete-information upper bound. [Marr:C] [Evidence:computational]
   [@li2024mediq] (NeurIPS 2024; arXiv version 2024-11-07)
7. In over 200,000 simulated conversations across six tasks, all tested models performed
   worse when the task was revealed across turns than when fully specified at once
   (average drop 39%), mostly through increased unreliability; models made early
   assumptions and attempted premature final answers. [Marr:C] [Evidence:computational]
   [@laban2025llms] (ICLR 2026; arXiv v1 2025-05-09)
8. Tamkin and colleagues compared humans and language models on deliberately ambiguous
   tasks in which the intended feature must be inferred from instructions and examples.
   [Marr:C] [Evidence:behavioural; computational] [@tamkin2022task] (ICLR 2023; arXiv 2022)

*Inferences (this note).* Findings 4–7 conflict only in appearance: clarification helps when
ambiguity detection is grounded in a check (finding 4) or abstention is calibrated (finding
6) and hurts when questions are asked indiscriminately. Outcome evidence with real users is
small (n = 10 in finding 4).

*Gaps.* No randomised study located compares human-led and machine-led problem structuring
on downstream outcome quality.

### KQ6. Tacit knowledge and tractability limits

**Takeaway.** There is behavioural evidence that some knowledge used in control and insight
tasks is not verbally reportable, but the evidence that verbalisation harms insight is
mixed. The formal evidence that realistic formulation and revision problems are intractable
is conditional: worst-case hardness is established, and whether real inputs fall within the
tractable parameter ranges has not been measured.

1. Berry and Broadbent found that practice improved control of a simulated system without
   improving answers to questions about it, while verbal instruction improved answers
   without improving control; Nisbett and Wilson reviewed evidence that people's reports
   about the causes of their own judgements are often inaccurate. [Marr:A]
   [Evidence:behavioural; review] [@berry1984relationship; @nisbett1977telling]
2. Schooler, Ohlsson and Brooks found across four experiments that verbalising impaired
   insight problem solving; in the experiment that also tested non-insight problems
   (Experiment 3), concurrent verbalisation had no effect on them [corrected by verifier]; Fleck and Weisberg found no such impairment
   from think-aloud in the candle problem and none in their later study of 60 solvers
   versus 35 silent controls. [Marr:A] [Evidence:behavioural]
   [@schooler1993thoughts; @fleck2004use; @fleck2013insight]
3. Expert representations (KQ1, finding 6) and the hand-supplied representations in
   discovery systems (KQ2, finding 3) show that formulation draws on domain knowledge that
   the solver may not state, but neither establishes that this knowledge *cannot* be made
   explicit. [Marr:A] [Evidence:behavioural; theoretical]
   [@chi1981categorization; @chalmers1992high]
4. The tractable-cognition thesis holds that cognitive functions must be computable in
   fixed-parameter-tractable time for parameters that are small in practice; heuristics do
   not escape intractability unless the inputs on which they succeed are characterised.
   [Marr:C] [Evidence:formal; theoretical]
   [@vanrooij2008tractable; @vanrooij2012intractability; @vanrooij2019cognition]
5. Applied to this subtopic: insight via representational change (KQ1, finding 12),
   abduction (KQ3, findings 2–4), coherence (KQ3, finding 7) and belief revision (KQ4,
   findings 4–5) are all intractable in general, with identified parameters under which they
   become tractable. [Marr:C] [Evidence:formal]
   [@wareham2018roles; @eiter1995complexity; @thagard1998coherence; @pfandler2015parameterized]

*Inferences (this note).* Both halves of the KQ6 question remain open: no study shows
formulation knowledge to be unarticulable in principle, and no study measures the relevant
parameters (shared atoms, hypothesis-vocabulary size, representation-change depth) in
realistic problems.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|---|---|---|---|---|---|---|---|
| simon1976understanding | Problem isomorphs (UNDERSTAND) | Adults | Same space, different wording | Representation follows wording; difficulty differs | Difficulty is set by the constructed representation | A | replicated (with kotovsky1985why) |
| kotovsky1985why | Tower of Hanoi isomorphs | Adults | Rule representation | Several-fold solution-time differences | Representation and rule application, not space size, set difficulty | A | replicated |
| chi1981categorization | Problem sorting | Physics experts vs novices | Expertise | Deep-principle vs surface sorting | Expertise changes problem representation | A | replicated |
| csikszentmihalyi1971discovery | Still-life drawing observation | 31 art students | None (correlational) | Problem-finding behaviour predicts originality, not craft | Formulation stage matters for quality | C | single study; meta-analytic r = .22 (abdulla2020problem) |
| kaplan1990search | Mutilated checkerboard | Adults | Parity-salience cues | Cues shorten solution | Insight as search for representation | A | replicated in kind |
| knoblich1999constraint | Matchstick arithmetic | Adults (4 experiments) | Constraint tightness; chunk tightness | Predicted difficulty and transfer | Specific mechanisms of representational change | A | replicated (multiple labs) |
| macgregor2001information | Nine-dot and variants | Adults (5 experiments) | Progress-monitoring criteria | Means-ends model predicts performance | Insight within ordinary search | A | contested |
| fleck2013insight | Think-aloud insight | 60 solvers + 35 controls | Verbalisation | Classic sequence rare; no verbal overshadowing | Insight is not a single process | A | contested (vs schooler1993thoughts) |
| klahr1988dual | Device-function discovery | 20 and 10 adults | Hypothesis listing before experiments | Two search spaces | Hypothesis and experiment spaces | A | replicated |
| king2004functional | Robot scientist | Yeast (automated lab) | Experiment-selection strategy | Beats random and cheapest | Closed-loop hypothesis testing in a fixed logical model | A | single system; extended in king2009automation |
| si2025ideation | Execution of research ideas | 43 expert executors | LLM vs human idea, blinded | LLM advantage vanishes or reverses after execution | Formulation judged by outcome, not appearance | C | single study (ICLR 2026) |
| elio1997belief | Belief-revision choices | Adults | Conditional vs ground; cover story | No formal minimal-change definition fits | People's revision is not AGM-minimal | C/A | single study |
| eiter1995complexity | Complexity proof | n/a | n/a | Abduction Σ2P/Π2P-complete in basic forms | Abduction harder than deduction | C | formal |
| pfandler2015parameterized | Parameterised complexity | n/a | n/a | FPT in number of shared atoms plus parameters bounding satisfiability; shared atoms alone give FPT^NP[f(k)] [corrected by verifier] | Locates a tractable range for revision | C | formal |

## Challenges and responses

1. **Is representational change a special process?** MacGregor and colleagues and Fleck
   and Weisberg explain most insight solutions with ordinary heuristic search and prior
   knowledge [@macgregor2001information; @fleck2013insight]. *Response:* representational
   change theorists reply that their mechanisms are specified and predictive where
   alternatives are not [@knoblich1999constraint]; Weisberg's integrated view grants both
   [@weisberg2015toward]. Both sides model insight with structured representations and
   operators.
2. **Discovery systems get their representations for free.** Chalmers, French and
   Hofstadter [@chalmers1992high]; Lenat and Brown's own concession on AM [@lenat1984why].
   *Response:* Forbus and colleagues argue that analogical mapping is a domain-general
   process separable from representation construction [@forbus1998analogy] [corrected by
   verifier]; Simon holds that ill-structured problems
   decompose into well-structured ones drawn from memory [@simon1973structure].
3. **Fodor's globality worry gets formal teeth.** Abduction and revision are intractable in
   general [@bylander1991computational; @eiter1995complexity; @eiter1992complexity].
   *Response from within the classical camp:* intractability holds for unrestricted inputs;
   parameterised analysis identifies restrictions under which these functions are tractable
   [@vanrooij2008tractable; @pfandler2015parameterized; @nordh2008what].
4. **Human revision does not follow formal minimal change** [@elio1997belief;
   @johnsonlaird2004reasoning]. *Response:* AGM is offered as a competence norm, not a
   process model; the behavioural results bear on the algorithmic level.
5. **Positive machine evidence.** The Penadés case and robot scientists show machine
   hypothesis generation that matched or produced confirmed results
   [@penades2025ai; @king2009automation]. *Qualification:* in each case people fixed the
   question and the hypothesis space.

Statistical models enter only as targets: knowledge-editing methods that change a stored
fact without propagating its entailments fail RippleEdits [@cohen2024evaluating], which
is the failure a dependency-tracking revision system avoids by construction
[@doyle1979truth].

## Internal debates

| Debate | Position A | Position B | Status |
|---|---|---|---|
| Are ill-structured problems special? | No new mechanisms; decomposition plus memory [@simon1973structure; @newell1972human] | Formulation is the problem and has no stopping rule [@rittel1973dilemmas; @reitman1965cognition] | Unresolved; no outcome-based test |
| Insight | Representational change [@ohlsson1984restructuring; @knoblich1999constraint; @kaplan1990search] | Business as usual [@macgregor2001information; @fleck2013insight] | Moving to integration [@weisberg2015toward] |
| Representation in discovery models | Hand-coded representations distort [@chalmers1992high] | Domain-general mapping is separable [@forbus1998analogy] | Unresolved |
| Revision norms | AGM minimal change [@alchourron1985logic] | Recovery and iteration critiques [@makinson1987status; @darwiche1997logic]; explanation-driven revision [@johnsonlaird2004reasoning] | Unresolved |
| Tractability | Intractability undermines classical central cognition [@fodor2000mind] | Parameterised tractability [@vanrooij2008tractable; @vanrooij2019cognition] | Unresolved (note 13, D1) |

## Open questions

- In realistic belief-revision episodes (scientific or everyday), how many atoms do new
  information and prior beliefs share, and does revision time scale with that parameter as
  the fixed-parameter algorithm predicts?
- Does the Getzels–Csikszentmihalyi problem-finding effect replicate with preregistration
  and outcome measures other than judged originality?
- Do participants given a hypothesis vocabulary (abducibles) solve abductive problems
  faster and more accurately than participants who must construct it, and by how much?
- Can a discovery system choose its own variables (rather than receive them) and recover a
  known law from raw sensor data without a human-specified nontriviality criterion?
- Do clarifying-question systems improve outcomes with real users at n > 100 on
  underspecified tasks, compared with fully specified baselines?

## What would settle it

- **For machine formulation:** a preregistered execution study, in the design of
  [@si2025ideation], in which systems and experts each *pose* the research question as well
  as the method, with outcomes judged blind after execution and contamination controlled by
  using questions resolved but unpublished at test time (as in [@penades2025ai]) across many
  laboratories rather than one.
- **Against machine formulation:** consistent failure of such systems on held-out,
  unpublished questions when they must also choose variables and evaluation criteria,
  while succeeding when those are given.
- **For tractability of realistic revision and abduction:** measurement of the relevant
  parameters (shared atoms, number of abducibles, representation-change depth) in corpora
  of real revision problems showing them to be small, together with human solution times
  that scale with those parameters [@pfandler2015parameterized; @wareham2018roles].
- **For tacit formulation knowledge:** a case in which experts' formulation advantage
  persists after exhaustive elicitation and transfer of their stated knowledge to novices,
  with verbalisation shown not to disrupt it.
- **For insight as a special process:** a manipulation that selectively impairs
  representational change (for example chunk decomposition) while sparing heuristic search
  on matched problems, or a failure to find such a dissociation.

## Sources

- [@abdulla2020problem] Abdulla, A. M., Paek, S. H., Cramond, B., & Runco, M. A. (2020). Problem finding and creativity: a meta-analytic review. *Psychology of Aesthetics, Creativity, and the Arts*, 14(1), 3–14. doi:10.1037/aca0000194 (online 2018). verified
- [@alchourron1985logic] Alchourrón, C. E., Gärdenfors, P., & Makinson, D. (1985). On the logic of theory change: partial meet contraction and revision functions. *Journal of Symbolic Logic*, 50(2), 510–530. doi:10.2307/2274239. verified
- [@allen1999mixed] Allen, J. E., Guinn, C. I., & Horvitz, E. (1999). Mixed-initiative interaction. *IEEE Intelligent Systems*, 14(5), 14–23. doi:10.1109/5254.796083. verified
- [@beel2025evaluating] Beel, J., Kan, M.-Y., & Baumgart, M. (2025). Evaluating Sakana's AI Scientist: bold claims, mixed results, and a promising future? *ACM SIGIR Forum*, 59(1), 1–20. doi:10.1145/3769733.3769747; arXiv:2502.14297 (version 2025-10-15). verified
- [@berry1984relationship] Berry, D. C., & Broadbent, D. E. (1984). On the relationship between task performance and associated verbalizable knowledge. *Quarterly Journal of Experimental Psychology A*, 36(2), 209–231. doi:10.1080/14640748408402156. verified
- [@bhagavatula2020abductive] Bhagavatula, C., Le Bras, R., Malaviya, C., Sakaguchi, K., Holtzman, A., Rashkin, H., Downey, D., Yih, W., & Choi, Y. (2020). Abductive commonsense reasoning. *ICLR 2020*. arXiv:1908.05739. verified
- [@boiko2023autonomous] Boiko, D. A., MacKnight, R., Kline, B., & Gomes, G. (2023). Autonomous chemical research with large language models. *Nature*, 624(7992), 570–578. doi:10.1038/s41586-023-06792-0. verified
- [@bradshaw1983studying] Bradshaw, G. F., Langley, P. W., & Simon, H. A. (1983). Studying scientific discovery by computer simulation. *Science*, 222(4627), 971–975. doi:10.1126/science.222.4627.971. verified
- [@brunton2016discovering] Brunton, S. L., Proctor, J. L., & Kutz, J. N. (2016). Discovering governing equations from data by sparse identification of nonlinear dynamical systems. *PNAS*, 113(15), 3932–3937. doi:10.1073/pnas.1517384113. verified
- [@bylander1991computational] Bylander, T., Allemang, D., Tanner, M. C., & Josephson, J. R. (1991). The computational complexity of abduction. *Artificial Intelligence*, 49(1–3), 25–60. doi:10.1016/0004-3702(91)90005-5. Existing key in references.bib. verified
- [@cadoli1999size] Cadoli, M., Donini, F. M., Liberatore, P., & Schaerf, M. (1999). The size of a revised knowledge base. *Artificial Intelligence*, 115(1), 25–64. doi:10.1016/S0004-3702(99)00074-0. verified
- [@carey2009origin] Carey, S. (2009). *The Origin of Concepts*. Oxford University Press. Existing key in references.bib. verified
- [@chalmers1992high] Chalmers, D. J., French, R. M., & Hofstadter, D. R. (1992). High-level perception, representation, and analogy: a critique of artificial intelligence methodology. *Journal of Experimental & Theoretical Artificial Intelligence*, 4(3), 185–211. doi:10.1080/09528139208953747. verified
- [@chi1981categorization] Chi, M. T. H., Feltovich, P. J., & Glaser, R. (1981). Categorization and representation of physics problems by experts and novices. *Cognitive Science*, 5(2), 121–152. doi:10.1207/s15516709cog0502_2. verified
- [@chinn1993role] Chinn, C. A., & Brewer, W. F. (1993). The role of anomalous data in knowledge acquisition: a theoretical framework and implications for science instruction. *Review of Educational Research*, 63(1), 1–49. doi:10.3102/00346543063001001. verified
- [@cohen2024evaluating] Cohen, R., Biran, E., Yoran, O., Globerson, A., & Geva, M. (2024). Evaluating the ripple effects of knowledge editing in language models. *Transactions of the ACL*, 12, 283–298. doi:10.1162/tacl_a_00644. verified
- [@cropper2022inductive] Cropper, A., & Dumančić, S. (2022). Inductive logic programming at 30: a new introduction. *Journal of Artificial Intelligence Research*, 74, 765–850. doi:10.1613/jair.1.13507. verified
- [@csikszentmihalyi1971discovery] Csikszentmihalyi, M., & Getzels, J. W. (1971). Discovery-oriented behavior and the originality of creative products: a study with artists. *Journal of Personality and Social Psychology*, 19(1), 47–52. doi:10.1037/h0031106. verified
- [@darwiche1997logic] Darwiche, A., & Pearl, J. (1997). On the logic of iterated belief revision. *Artificial Intelligence*, 89(1–2), 1–29. doi:10.1016/S0004-3702(96)00038-0. verified
- [@dekleer1986assumption] de Kleer, J. (1986). An assumption-based TMS. *Artificial Intelligence*, 28(2), 127–162. doi:10.1016/0004-3702(86)90080-9. Key reused from note 22 (verified there). verified
- [@dieste2011systematic] Dieste, O., & Juristo, N. (2011). Systematic review and aggregation of empirical studies on elicitation techniques. *IEEE Transactions on Software Engineering*, 37(2), 283–304. doi:10.1109/TSE.2010.33. verified
- [@doyle1979truth] Doyle, J. (1979). A truth maintenance system. *Artificial Intelligence*, 12(3), 231–272. doi:10.1016/0004-3702(79)90008-0. Key reused from note 22 (verified there). verified
- [@eiter1992complexity] Eiter, T., & Gottlob, G. (1992). On the complexity of propositional knowledge base revision, updates, and counterfactuals. *Artificial Intelligence*, 57(2–3), 227–270. doi:10.1016/0004-3702(92)90018-S. Existing key in references.bib. verified
- [@eiter1995complexity] Eiter, T., & Gottlob, G. (1995). The complexity of logic-based abduction. *Journal of the ACM*, 42(1), 3–42. doi:10.1145/200836.200838. Existing key in references.bib. verified
- [@elio1997belief] Elio, R., & Pelletier, F. J. (1997). Belief change as propositional update. *Cognitive Science*, 21(4), 419–460. doi:10.1207/s15516709cog2104_2. verified
- [@fellows2012parameterized] Fellows, M. R., Pfandler, A., Rosamond, F. A., & Rümmele, S. (2012). The parameterized complexity of abduction. *Proceedings of AAAI-12*, 26(1), 743–749. doi:10.1609/aaai.v26i1.8224. verified
- [@fleck2004use] Fleck, J. I., & Weisberg, R. W. (2004). The use of verbal protocols as data: an analysis of insight in the candle problem. *Memory & Cognition*, 32(6), 990–1006. doi:10.3758/BF03196876. verified
- [@fleck2013insight] Fleck, J. I., & Weisberg, R. W. (2013). Insight versus analysis: evidence for diverse methods in problem solving. *Journal of Cognitive Psychology*, 25(4), 436–463. doi:10.1080/20445911.2013.779248. verified
- [@fodor2000mind] Fodor, J. A. (2000). *The Mind Doesn't Work That Way: The Scope and Limits of Computational Psychology*. MIT Press. doi:10.7551/mitpress/4627.001.0001. Existing key in references.bib. corrected
- [@forbus1998analogy] Forbus, K. D., Gentner, D., Markman, A. B., & Ferguson, R. W. (1998). Analogy just looks like high level perception: why a domain-general approach to analogical mapping is right. *Journal of Experimental & Theoretical Artificial Intelligence*, 10(2), 231–257. doi:10.1080/095281398146842. verified
- [@gardenfors1988knowledge] Gärdenfors, P. (1988). *Knowledge in Flux: Modeling the Dynamics of Epistemic States*. Bradford Books, MIT Press. Book; existence confirmed via review in *Journal of Symbolic Logic* (Cambridge Core). verified
- [@getzels1976creative] Getzels, J. W., & Csikszentmihalyi, M. (1976). *The Creative Vision: A Longitudinal Study of Problem Finding in Art*. Wiley. Book; existence confirmed via review (School Review, doi:10.1086/443371) and publisher-side accounts. verified
- [@goel1992structure] Goel, V., & Pirolli, P. (1992). The structure of design problem spaces. *Cognitive Science*, 16(3), 395–429. doi:10.1207/s15516709cog1603_3. verified
- [@gottweis2025accelerating] Gottweis, J., Weng, W.-H., Daryin, A., Tu, T., et al. (51 authors) (2026). Accelerating scientific discovery with Co-Scientist. *Nature*, 655(8122), 487–496. doi:10.1038/s41586-026-10644-y. First posted 2025 as arXiv:2502.18864 ("Towards an AI co-scientist"). corrected
- [@gupta2025all] Gupta, T., & Pruthi, D. (2025). All that glitters is not novel: plagiarism in AI generated research. *Proceedings of the 63rd Annual Meeting of the ACL (Volume 1: Long Papers)*, 25721–25738. doi:10.18653/v1/2025.acl-long.1249. arXiv:2502.16487. verified
- [@hobbs1993interpretation] Hobbs, J. R., Stickel, M. E., Appelt, D. E., & Martin, P. (1993). Interpretation as abduction. *Artificial Intelligence*, 63(1–2), 69–142. doi:10.1016/0004-3702(93)90015-4. verified
- [@horvitz1999principles] Horvitz, E. (1999). Principles of mixed-initiative user interfaces. *Proceedings of CHI '99*, 159–166. doi:10.1145/302979.303030. verified
- [@johnsonlaird2004reasoning] Johnson-Laird, P. N., Girotto, V., & Legrenzi, P. (2004). Reasoning from inconsistency to consistency. *Psychological Review*, 111(3), 640–661. doi:10.1037/0033-295X.111.3.640. verified
- [@josephson1994abductive] Josephson, J. R., & Josephson, S. G. (Eds.) (1994). *Abductive Inference: Computation, Philosophy, Technology*. Cambridge University Press. doi:10.1017/CBO9780511530128. verified
- [@kakas1992abductive] Kakas, A. C., Kowalski, R. A., & Toni, F. (1992). Abductive logic programming. *Journal of Logic and Computation*, 2(6), 719–770. doi:10.1093/logcom/2.6.719. verified
- [@kaplan1990search] Kaplan, C. A., & Simon, H. A. (1990). In search of insight. *Cognitive Psychology*, 22(3), 374–419. doi:10.1016/0010-0285(90)90008-R. verified
- [@katsuno1991propositional] Katsuno, H., & Mendelzon, A. O. (1991). Propositional knowledge base revision and minimal change. *Artificial Intelligence*, 52(3), 263–294. doi:10.1016/0004-3702(91)90069-V. verified
- [@king2004functional] King, R. D., Whelan, K. E., Jones, F. M., Reiser, P. G. K., Bryant, C. H., Muggleton, S. H., Kell, D. B., & Oliver, S. G. (2004). Functional genomic hypothesis generation and experimentation by a robot scientist. *Nature*, 427(6971), 247–252. doi:10.1038/nature02236. verified
- [@king2009automation] King, R. D., Rowland, J., Oliver, S. G., Young, M., Aubrey, W., et al. (2009). The automation of science. *Science*, 324(5923), 85–89. doi:10.1126/science.1165620. verified
- [@klahr1988dual] Klahr, D., & Dunbar, K. (1988). Dual space search during scientific reasoning. *Cognitive Science*, 12(1), 1–48. doi:10.1207/s15516709cog1201_1. verified
- [@klayman1987confirmation] Klayman, J., & Ha, Y.-W. (1987). Confirmation, disconfirmation, and information in hypothesis testing. *Psychological Review*, 94(2), 211–228. doi:10.1037/0033-295X.94.2.211. verified
- [@knoblich1999constraint] Knoblich, G., Ohlsson, S., Haider, H., & Rhenius, D. (1999). Constraint relaxation and chunk decomposition in insight problem solving. *JEP: Learning, Memory, and Cognition*, 25(6), 1534–1555. doi:10.1037/0278-7393.25.6.1534. verified
- [@kotovsky1985why] Kotovsky, K., Hayes, J. R., & Simon, H. A. (1985). Why are some problems hard? Evidence from Tower of Hanoi. *Cognitive Psychology*, 17(2), 248–294. doi:10.1016/0010-0285(85)90009-X. verified
- [@kulkarni1988processes] Kulkarni, D., & Simon, H. A. (1988). The processes of scientific discovery: the strategy of experimentation. *Cognitive Science*, 12(2), 139–175. doi:10.1207/s15516709cog1202_1. verified
- [@laban2025llms] Laban, P., Hayashi, H., Zhou, Y., & Neville, J. (2026). LLMs get lost in multi-turn conversation. *International Conference on Learning Representations (ICLR 2026)*. arXiv:2505.06120 (v1 2025-05-09). corrected
- [@lacava2021contemporary] La Cava, W., Orzechowski, P., Burlacu, B., de França, F. O., Virgolin, M., Jin, Y., Kommenda, M., & Moore, J. H. (2021). Contemporary symbolic regression methods and their relative performance. *Proceedings of the Neural Information Processing Systems Track on Datasets and Benchmarks 1 (NeurIPS 2021)*. arXiv:2107.14351; https://openreview.net/forum?id=xVQMrDLyGst. verified
- [@langley1981data] Langley, P. (1981). Data-driven discovery of physical laws. *Cognitive Science*, 5(1), 31–54. doi:10.1111/j.1551-6708.1981.tb00869.x (Crossref also lists 10.1016/S0364-0213(81)80025-0). verified
- [@langley1987scientific] Langley, P., Simon, H. A., Bradshaw, G. L., & Zytkow, J. M. (1987). *Scientific Discovery: Computational Explorations of the Creative Processes*. MIT Press. doi:10.7551/mitpress/6090.001.0001. verified
- [@lenat1984why] Lenat, D. B., & Brown, J. S. (1984). Why AM and EURISKO appear to work. *Artificial Intelligence*, 23(3), 269–294. doi:10.1016/0004-3702(84)90016-X. verified
- [@li2023eliciting] Li, B. Z., Tamkin, A., Goodman, N., & Andreas, J. (2023). Eliciting human preferences with language models. arXiv:2310.11589 (v1 2023-10-17). Later published at *International Conference on Learning Representations (ICLR 2025)*. corrected
- [@li2024mediq] Li, S. S., Balachandran, V., Feng, S., Ilgen, J. S., Pierson, E., Koh, P. W., & Tsvetkov, Y. (2024). MediQ: question-asking LLMs and a benchmark for reliable interactive clinical reasoning. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*, 28858–28888. doi:10.52202/079017-0908. arXiv:2406.00922 (version 2024-11-07). corrected
- [@liberatore2001belief] Liberatore, P., & Schaerf, M. (2001). Belief revision and update: complexity of model checking. *Journal of Computer and System Sciences*, 62(1), 43–72. doi:10.1006/jcss.2000.1698. verified
- [@lu2024ai] Lu, C., Lu, C., Lange, R. T., Foerster, J., Clune, J., & Ha, D. (2024). The AI Scientist: towards fully automated open-ended scientific discovery. arXiv:2408.06292 (version 2024-09-01). Preprint, non-peer-reviewed. verified
- [@macgregor2001information] MacGregor, J. N., Ormerod, T. C., & Chronicle, E. P. (2001). Information processing and insight: a process model of performance on the nine-dot and related problems. *JEP: Learning, Memory, and Cognition*, 27(1), 176–201. doi:10.1037/0278-7393.27.1.176. verified
- [@makinson1987status] Makinson, D. (1987). On the status of the postulate of recovery in the logic of theory change. *Journal of Philosophical Logic*, 16(4), 383–394. doi:10.1007/BF00431184. verified
- [@midgley2013towards] Midgley, G., Cavana, R. Y., Brocklesby, J., Foote, J. L., Wood, D. R. R., & Ahuriri-Driscoll, A. (2013). Towards a new framework for evaluating systemic problem structuring methods. *European Journal of Operational Research*, 229(1), 143–154. doi:10.1016/j.ejor.2013.01.047. verified
- [@mingers2004problem] Mingers, J., & Rosenhead, J. (2004). Problem structuring methods in action. *European Journal of Operational Research*, 152(3), 530–554. doi:10.1016/S0377-2217(03)00056-0. verified
- [@mu2024clarifygpt] Mu, F., Shi, L., Wang, S., Yu, Z., Zhang, B., Wang, C., Liu, S., & Wang, Q. (2024). ClarifyGPT: a framework for enhancing LLM-based code generation via requirements clarification. *Proceedings of the ACM on Software Engineering*, 1(FSE), 2332–2354. doi:10.1145/3660810. Preprint version: "ClarifyGPT: empowering LLM-based code generation with intention clarification", arXiv:2310.10996 (2023). corrected
- [@muggleton1991inductive] Muggleton, S. (1991). Inductive logic programming. *New Generation Computing*, 8(4), 295–318. doi:10.1007/BF03037089. verified
- [@nersessian2008creating] Nersessian, N. J. (2008). *Creating Scientific Concepts*. MIT Press. doi:10.7551/mitpress/7967.001.0001. Existing key in references.bib. verified
- [@newell1972human] Newell, A., & Simon, H. A. (1972). *Human Problem Solving*. Prentice-Hall. Englewood Cliffs, NJ. Book; existence confirmed via review in *Ergonomics*, 16(6), 892–899 (1973), doi:10.1080/00140137308928443. verified
- [@nisbett1977telling] Nisbett, R. E., & Wilson, T. D. (1977). Telling more than we can know: verbal reports on mental processes. *Psychological Review*, 84(3), 231–259. doi:10.1037/0033-295X.84.3.231. verified
- [@nordh2008what] Nordh, G., & Zanuttini, B. (2008). What makes propositional abduction tractable. *Artificial Intelligence*, 172(10), 1245–1284. doi:10.1016/j.artint.2008.02.001. Existing key in references.bib. verified
- [@ohlsson1984restructuring] Ohlsson, S. (1984). Restructuring revisited: II. An information processing theory of restructuring and insight. *Scandinavian Journal of Psychology*, 25(2), 117–129. doi:10.1111/j.1467-9450.1984.tb01005.x. verified (full title confirmed via OpenAlex)
- [@penades2025ai] Penadés, J. R., Gottweis, J., He, L., Patkowski, J. B., et al. (2025). AI mirrors experimental science to uncover a mechanism of gene transfer crucial to bacterial evolution. *Cell*, 188(23), 6654–6665.e2. doi:10.1016/j.cell.2025.08.018. verified
- [@pfandler2015parameterized] Pfandler, A., Rümmele, S., Wallner, J. P., & Woltran, S. (2015). On the parameterized complexity of belief revision. *Proceedings of IJCAI-15*, 3149–3155. https://ijcai.org/proceedings/2015/444. corrected
- [@reitman1965cognition] Reitman, W. R. (1965). *Cognition and Thought: An Information Processing Approach*. Wiley. Book; existence confirmed via review (Psychology in the Schools, 3(2), 189, 1966). verified
- [@ritchie1984am] Ritchie, G. D., & Hanna, F. K. (1984). AM: a case study in AI methodology. *Artificial Intelligence*, 23(3), 249–268. doi:10.1016/0004-3702(84)90015-8. verified
- [@rittel1973dilemmas] Rittel, H. W. J., & Webber, M. M. (1973). Dilemmas in a general theory of planning. *Policy Sciences*, 4(2), 155–169. doi:10.1007/BF01405730. verified
- [@romeraparedes2024mathematical] Romera-Paredes, B., et al. (2024). Mathematical discoveries from program search with large language models. *Nature*, 625(7995), 468–475. doi:10.1038/s41586-023-06924-6. Existing key in references.bib. verified
- [@rosenhead1996what] Rosenhead, J. (1996). What's the problem? An introduction to problem structuring methods. *Interfaces*, 26(6), 117–131. doi:10.1287/inte.26.6.117. verified
- [@schmidt2009distilling] Schmidt, M., & Lipson, H. (2009). Distilling free-form natural laws from experimental data. *Science*, 324(5923), 81–85. doi:10.1126/science.1165893. verified
- [@schooler1993thoughts] Schooler, J. W., Ohlsson, S., & Brooks, K. (1993). Thoughts beyond words: when language overshadows insight. *Journal of Experimental Psychology: General*, 122(2), 166–183. doi:10.1037/0096-3445.122.2.166. verified (claim narrowed: non-insight problems tested in Experiment 3 only)
- [@shojaee2025llmsr] Shojaee, P., Meidani, K., Gupta, S., Barati Farimani, A., & Reddy, C. K. (2025). LLM-SR: scientific equation discovery via programming with large language models. *ICLR 2025*. arXiv:2404.18400. Key reused from note 22. verified
- [@shojaee2025llmsrbench] Shojaee, P., Nguyen, N.-H., Meidani, K., Barati Farimani, A., Doan, K. D., & Reddy, C. K. (2025). LLM-SRBench: a new benchmark for scientific equation discovery with large language models. *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)*. arXiv:2504.10415. Key reused from note 22. verified
- [@si2025can] Si, C., Yang, D., & Hashimoto, T. (2025). Can LLMs generate novel research ideas? A large-scale human study with 100+ NLP researchers. *ICLR 2025*. arXiv:2409.04109. verified
- [@si2025ideation] Si, C., Hashimoto, T., & Yang, D. (2026). The ideation-execution gap: execution outcomes of LLM-generated versus human research ideas. *International Conference on Learning Representations (ICLR 2026)*. arXiv:2506.20803 (v1 2025-06-25). corrected (published at ICLR 2026, not only a preprint; key retained)
- [@simon1973structure] Simon, H. A. (1973). The structure of ill structured problems. *Artificial Intelligence*, 4(3–4), 181–201. doi:10.1016/0004-3702(73)90011-8. verified
- [@simon1976understanding] Simon, H. A., & Hayes, J. R. (1976). The understanding process: problem isomorphs. *Cognitive Psychology*, 8(2), 165–190. doi:10.1016/0010-0285(76)90022-0. verified
- [@swanson1986fish] Swanson, D. R. (1986). Fish oil, Raynaud's syndrome, and undiscovered public knowledge. *Perspectives in Biology and Medicine*, 30(1), 7–18. doi:10.1353/pbm.1986.0087. verified
- [@tamkin2022task] Tamkin, A., Handa, K., Shrestha, A., & Goodman, N. (2023). Task ambiguity in humans and language models. *International Conference on Learning Representations (ICLR 2023)*. arXiv:2212.10711 (2022). corrected (published at ICLR 2023; key retained)
- [@thagard1989explanatory] Thagard, P. (1989). Explanatory coherence. *Behavioral and Brain Sciences*, 12(3), 435–467. doi:10.1017/S0140525X00057046. verified
- [@thagard1998coherence] Thagard, P., & Verbeurgt, K. (1998). Coherence as constraint satisfaction. *Cognitive Science*, 22(1), 1–24. doi:10.1207/s15516709cog2201_1. Existing key in references.bib. verified
- [@udrescu2020ai] Udrescu, S.-M., & Tegmark, M. (2020). AI Feynman: a physics-inspired method for symbolic regression. *Science Advances*, 6(16), eaay2631. doi:10.1126/sciadv.aay2631. verified
- [@vanrooij2008tractable] van Rooij, I. (2008). The tractable cognition thesis. *Cognitive Science*, 32(6), 939–984. doi:10.1080/03640210801897856. Existing key in references.bib. verified
- [@vanrooij2012intractability] van Rooij, I., Wright, C. D., & Wareham, T. (2012). Intractability and the use of heuristics in psychological explanations. *Synthese*, 187(2), 471–487. doi:10.1007/s11229-010-9847-7 (online 2010). verified
- [@vanrooij2019cognition] van Rooij, I., Blokpoel, M., Kwisthout, J., & Wareham, T. (2019). *Cognition and Intractability: A Guide to Classical and Parameterized Complexity Analysis*. Cambridge University Press. doi:10.1017/9781107358331. Existing key in references.bib. verified
- [@virgolin2022symbolic] Virgolin, M., & Pissis, S. P. (2022). Symbolic regression is NP-hard. *Transactions on Machine Learning Research*. https://openreview.net/forum?id=LTiaPxqe2e; arXiv:2207.01018. verified
- [@wareham2018roles] Wareham, T. (2018). The roles of internal representation and processing in problem solving involving insight: a computational complexity perspective. *Journal of Problem Solving*, 10(1). doi:10.7771/1932-6246.1201. verified
- [@wason1960failure] Wason, P. C. (1960). On the failure to eliminate hypotheses in a conceptual task. *Quarterly Journal of Experimental Psychology*, 12(3), 129–140. doi:10.1080/17470216008416717. verified
- [@weisberg2015toward] Weisberg, R. W. (2015). Toward an integrated theory of insight in problem solving. *Thinking & Reasoning*, 21(1), 5–39. doi:10.1080/13546783.2014.886625 (online 2014). verified
- [@wilie2024belief] Wilie, B., Cahyawijaya, S., Ishii, E., He, J., & Fung, P. (2024). Belief revision: the adaptability of large language models reasoning. *Proceedings of EMNLP 2024*, 10480–10496. doi:10.18653/v1/2024.emnlp-main.586. verified
- [@williams2015cheaper] Williams, K., Bilsland, E., Sparkes, A., Aubrey, W., Young, M., et al. (2015). Cheaper faster drug development validated by the repositioning of drugs against neglected tropical diseases. *Journal of the Royal Society Interface*, 12(104), 20141289. doi:10.1098/rsif.2014.1289. verified
