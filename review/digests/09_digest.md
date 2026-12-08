---
title: "Digest of Chapter 09"
status: reviewed
date: 2026-12-07
sources: ["09"]
method: LLM-assisted digest of a reviewed chapter, see workflows/chapters.js
---

# Digest of Chapter 09: The reasoning boundary: criteria, and the failures of subsymbolic systems

## Thesis

The symbolic criteria for reasoning (operations over variables, systematicity and
productivity, truth-preserving inference over structured models, generalisation outside the
training distribution) converge on one test: behaviour invariant to a rule's variable values
and to irrelevant change, degrading only with the algorithm's own complexity [Marr:C/A].
Networks trained from scratch fail it at novel roles and structures, converse relations,
greater length or depth, and perturbed or obfuscated variants; pretrained and
reasoning-tuned LLMs show the same signature with a higher threshold [Marr:C/A]. SCAN, CFQ
and COGS are largely solved, but every method near ceiling on the length,
compound-divergence and structural splits contains an explicit grammar, parser,
decomposition or executor, and structural generalisation remains the hard core
[Marr:C/A]. Hierarchical generalisation without built-in structure has appeared mostly
with more data or training than children receive or with particular objectives; near child
scale, models pretrained on 5 million words of child-directed speech generalised
hierarchically only by majority on question formation (almost always on passivisation,
where models pretrained on every corpus were near ceiling from 10 million words), and
language models learned filler-gap dependencies and islands from adult-directed text of
late-childhood size [Marr:C/A]. LLM theory-of-mind and
causal-counterfactual successes on canonical items fail structure-sensitivity, renaming and
coherence diagnostics, and imposed symbolic states or procedures restore much of the gap
[Marr:C/A]. The evidence supports the weaker thesis that systematic generalisation needs
symbolic structure somewhere in the system, not the stronger thesis that no trained network
can acquire it; each thesis is contested [Marr:A]. Behavioural results are tagged [Marr:C];
used as evidence about procedures they are tagged [Marr:C/A], by the linking inference that
behaviour varying with a factor the computed function ignores is evidence against a
procedure over variables (for hybrids, the procedure is known by construction).

## Key claims

1. Strong systematicity requires correct processing of known words in positions never seen
   in training [@hadley1994systematicity] [Marr:C]; only a combinatorial syntax and semantics
   explains systematicity, productivity and inferential coherence [@fodor1988connectionism]
   [Marr:C/A]. *Contested*: the systematicity claim for language may be ill defined
   [@johnson2004systematicity] [Marr:C].
2. Networks trained by back-propagation cannot extend universally quantified one-to-one
   mappings beyond the training space [@marcus1998rethinking; @marcus2001algebraic]
   [Marr:C/A]. *Contested* in reach: for operations over variables the gap has narrowed but
   familiarity dependence persists [Marr:C/A].
3. Children's overregularisation is rare (median 2.5%), steady and uncorrelated with parental
   regular-verb proportion [@marcus1992overregularization]; the German *-s* plural is a
   minority default [@marcus1995german; @pinker1999words] [Marr:C/A]. *Contested*
   [@mcclelland2002rules] [Marr:A/I]; [@maratsos2000overregularizations] [Marr:C/A].
4. From scratch, recurrent networks reached 99.8% on random SCAN splits but at best 20.8% on
   length and 1.2% on add-jump [@lake2018generalization]; COGS models scored 96–99% in
   distribution and 16–35% on generalisation [@kim2020cogs] [Marr:C]. *Replicated with
   caveats*: configuration raised COGS to 81% [@csordas2021devil; @ontanon2022making]
   [Marr:C].
5. By 2023, methods built on pretrained Transformers reached 95% or more on every SCAN split,
   CFQ MCD and COGS generalisation; every method near ceiling on the hard splits contains an
   explicit compositional component [@zhou2023least; @drozdov2023compositional;
   @qiu2022improving; @shaw2021compositional; @weissenhorn2022compositional] [Marr:C/A].
   *Established* as results; their reading is *contested*.
6. Fine-tuned T5 reached 99.5% on add-jump but 2.0% on SCAN length and 40.9% mean on CFQ MCD
   (preprint) [@furrer2020compositional] [Marr:C]. *Single study*.
7. T5 scored 0–5.3% on COGS structural cases (preprint) [@kim2022uncontrolled] [Marr:C]; on
   SLOG deeper centre embedding every Transformer scored 0% and the AM parser 99.5–100%
   [@li2023slog] [Marr:C/A]. *Replicated with caveats*: format artefacts explain part
   [@wu2023recogs] [Marr:C], not centre embedding (7.8–9.4% variable-free) [Marr:C].
8. Replacing "novel" COGS words by unseen strings cut T5-base from 83.3% to 64–69%, and new
   embeddings to about 6–32% [@kim2022uncontrolled] [Marr:C]. *Single study* (preprint,
   unreplicated).
9. Only tree-structured models consistently generalised hierarchically [@mccoy2020syntax];
   LSTMs and Transformers trained on 8.5 million words of child-directed speech favoured a
   linear rule [@yedetore2023poor]; networks trained on child-sized corpora did not acquire
   parasitic gaps or across-the-board extraction [@lan2024large] [Marr:C/A]. *Contested*
   [@mueller2022coloring; @murty2023grokking; @ahuja2025learning] [Marr:C]: deeper
   encoder-decoder Transformers pretrained on 5 million words of child-directed speech,
   then fine-tuned on ambiguous examples, preferred the hierarchical rule by majority, not
   consistently, on question formation (main-auxiliary accuracy 0.73; web text needed 100
   million words to reach "well over 50%") and almost always on passivisation (object
   accuracy 0.99, with every corpus near ceiling from 10 million words); English, two
   tasks, T5-like models only [@mueller2023plant] [Marr:C]; language models trained on 90
   million tokens of text or more learned filler-gap dependencies and islands, with
   failures in some cases [@wilcox2024using] [Marr:C/A].
10. LLM accuracy tracks task and output probability (GPT-4 shift cipher 51% versus 13%)
    [@mccoy2024embers], falls on counterfactual variants [@wu2024reasoning], and drops by up
    to 65% with one irrelevant clause [@mirzadeh2025gsmsymbolic] [Marr:C/A]. *Replicated
    with caveats*: o1 is more robust yet probability-sensitive (preprint)
    [@mccoy2024language] [Marr:C/A].
11. Fine-tuning on "A is B" does not yield the converse above chance (GPT-4 79% versus 33%)
    [@berglund2024reversal], across scale [@allenzhu2025physics; @kitouni2024factorization]
    [Marr:C/A]. *Replicated*; mitigated [@golovneva2024reverse; @wang2025reversal]
    [Marr:C/A].
12. Accuracy falls from near perfect to near zero as computation-graph depth grows
    [@dziri2023faith]; large reasoning models collapse beyond a complexity threshold
    [@shojaee2025illusion] [Marr:C/A]. *Replicated with caveats*.
13. Taxi-route Transformers give valid next turns yet fail Myhill-Nerode coherence and
    detours [@vafa2024evaluating]; Othello board states emerge [@li2023emergent], but on
    Vafa's metrics only from synthetic, not championship, games [Marr:C/A]. *Single
    studies*.
14. Log-precision single-pass Transformers lie in uniform TC0 [@merrill2023parallelism];
    polynomially many intermediate steps give exactly P [@merrill2024expressive] [Marr:A].
    *Established under stated assumptions*; expressivity is not learnability [@deletang2023neural;
    @abbe2023generalization] [Marr:A].
15. Verifier-rewarded RL raised DeepSeek-R1-Zero's AIME pass@1 from 15.6% to 77.9%
    [@guo2025deepseekr1] [Marr:C/A]; whether it adds reasoning is *contested*
    [@yue2025does; @liu2025prorl] [Marr:C]; traces are weak evidence [@valmeekam2025beyond]
    [Marr:A].
16. ToM successes [@kosinski2024evaluating; @strachan2024testing; @street2026llms] [Marr:C]
    fail premise perturbations (preprint) [@ullman2023large] and coherence tests
    [@kim2023fantom; @gu2026simpletom] [Marr:C/A]. *Contested*.
17. GPT-4 scored 62.03% against a 49.27% baseline on CLadder, with near-perfect graph
    extraction but about 53% estimand derivation [@jin2023cladder]; an explicit procedure
    raised CounterBench to about 90% against 97.75% for two PhD annotators expert in
    causal inference, with practice items, reasoning guidelines and a calibration phase
    [@chen2025counterbench]
    [Marr:C/A]. *Replicated with caveats*.

## Strongest evidence

- **SCAN** (recurrent sequence-to-sequence networks, from scratch): "jump" seen only in
  isolation, or longer outputs; at best 1.2% and 20.8% against 99.8% on a random split
  [@lake2018generalization] [Marr:C].
- **SLOG** (Transformer from scratch, T5, LLaMA, AM parser): seventeen structural cases; 0%
  on deeper centre embedding for every Transformer, 99.5–100% for the parser [@li2023slog]
  [Marr:C/A].
- **Reversal curse** (fine-tuned LLMs across sizes and families): train "A is B", query the
  converse; not above chance [@berglund2024reversal] [Marr:C/A].
- **Embers of autoregression** (five LLMs, eleven deterministic tasks): output probability
  varied where it is irrelevant; accuracy tracked it [@mccoy2024embers] [Marr:C/A].
- **Corr2Cause** (seventeen LLMs; fine-tuned models): near random unscaffolded; fine-tuned
  models dropped by up to 62.30 points under variable renaming [@jin2024large] [Marr:C/A].
- **Ullman perturbations** (GPT-3.5): transparent bag labelled "chocolate"; 95% probability
  on the false belief, 87–98% in other variants (preprint) [@ullman2023large] [Marr:C/A].

## Challenges and responses

- **Johnson on kinds** [@johnson2004systematicity]. Response: rest the LoT on six format
  properties [@quiltydunn2023best] [Marr:C]. Benchmarks do not answer the kinds argument.
- **Past tense** [@kirov2018recurrent]. Response: fits unstable across runs and worse than a
  rule-based model; no speaker-like plural extension [@corkery2019encoder;
  @mccurdy2020inflecting] [Marr:C/A]. Contested.
- **Benchmarks largely solved** (Table 3). Response: removing the scaffold drops SCAN length
  to 2–17%, so it does the compositional work [Marr:C/A]. Residual: in least-to-most prompting
  the network parses and composes itself; no reply by the camp's principal figures located.
  Unresolved.
- **MLC** [@lake2023human] [Marr:C/A]. Response: unsystematic slightly outside
  meta-training [@goodale2026fodor; @woydt2025fodor] [Marr:C/A]; grammars generate the
  episodes (an inference).
- **Metalearning, neurocompositional encoding, rich experience** [@russin2024frege]
  [Marr:C/A]; [@smolensky2022neurocompositional] [Marr:A/I]; [@pavlick2023symbols;
  @botvinick2017building; @hill2020environmental] [Marr:C/A]. Response: structure remains the
  target whatever its source [@lake2017building]; distribution-dependent systematicity fails
  the challenge [@goodale2026fodor; @fodor1990connectionism] [Marr:C/A].
- **Format artefacts** [@wu2023recogs] [Marr:C]; hand-written RASP programs reach
  near-perfect scores on most COGS and ReCOGS_pos structural splits (92.2 on ReCOGS_pos
  obj_pp_to_subj_pp) (preprint) [@bruns2025exploring], so a Transformer-expressible
  procedure exists [Marr:A]. Status: failures concern what training finds, not
  expressivity [Marr:C/A].
- **Lexical exposure reply's limits**: unreplicated preprint; contamination evidence mixed
  [@zhang2024careful; @balunovic2025matharena] [Marr:C].
- **Hierarchical generalisation emerges** [@mueller2022coloring; @murty2023grokking;
  @ahuja2025learning; @wilcox2024using]. Response: data requirement and child-scale results
  [@yedetore2023poor; @lan2024large] [Marr:C/A]. Unanswered: the objective result. No reply
  specific to the bias after pretraining on 5 million words of child-directed speech (by
  majority on question formation; passivisation near ceiling for every corpus from 10
  million words) [@mueller2023plant]; set against children's near-categorical structure
  dependence at 3 to 5 years [@crain1987structure] (occasional errors aside
  [@ambridge2008structure]), a 0.73 majority falls short, and the two child-scale studies
  from overlapping authors point in opposite directions (an inference) [Marr:C/A].
- **Nested agreement** [@lampinen2024can] [Marr:C]: the zero-shot below-chance Transformer
  result (embedded dependency only; main dependency above chance) [@lakretz2022transformers]
  recurs zero-shot in a larger (70B) model, and two-shot or eight-shot prompts remove it,
  beating the human error rates. Response: no reply by Lakretz and colleagues located;
  prompting need not make the human comparison fairer [@dentella2025language]. A
  preprint (not peer reviewed), Lampinen among its authors, finds most of 12 models below
  chance at intermediate depths (total depth 1 to 10) zero-shot where English-speaking
  humans are above chance, and with Lampinen's eight-shot prompt parity, not superiority,
  for the best two; its authors describe Lampinen's result as superiority on shallow
  centre-embedding and theirs as a test at greater depth, without comparing the two
  directly, so the two need not conflict (the chapter's inference: models, stimuli, human
  samples and tasks also differ) [@zhang2026humanlike] [Marr:C]. Unresolved; no
  mechanism either way.
- **Analogy** [@webb2023emergent; @webb2025evidence]. Response: humans stay accurate on
  permuted and symbol alphabets (overall accuracy across alphabets 0.753 against
  0.350–0.488 for GPT models), though these
  participants scored above Webb and colleagues' on the originals [@lewis2024using]; a
  code-executing LLM is a hybrid [Marr:C/A]. No peer-reviewed exchange.
- **Puzzle collapse** [@lawsen2025comment]. Response: failures "not purely" output limits
  [@dellibardavarela2025rethinking] [Marr:C/A]; USAMO proofs below 30% [@petrov2025proof]
  [Marr:C]. Conclusion stands in part.
- **ARC-AGI-1 progress** (33% to 55.5% in 2024) [@chollet2024arc] [Marr:C]: deep-learning
  guidance did not decisively beat brute-force program search, transduction-only and
  induction-only submissions both scored about 40%, and 49% of the private set fell to
  2020 brute-force search [@chollet2024arc; @li2025combining] [Marr:C]. Qualifies the
  program-synthesis reading. Response: the organisers expect guided search to pull away
  from brute force and built ARC-AGI-2 in answer [@chollet2024arc]; ARC-AGI-2 remains far
  below humans.
- **Natural-language olympiad scores** (35 of 42) [@luong2025advanced; @bechard2025openai]
  [Marr:C]: the
  most direct challenge to unreliable learned self-verification; no published reply.
  Non-peer-reviewed; proof-validity gaps persist [@dekoninck2025open] [Marr:C]. Qualified.
- **Reasoning models on ToM** [@dehaan2026evaluating] [Marr:C/A]: more robust, but not on
  transparent containers; perturbation studies lack human baselines [@hu2025reevaluating]
  [Marr:C].
- **Causal success** [@kiciman2024causal]. Response: causal parrots [@zecevic2023causal]
  [Marr:C]. Collider judgments more normative than humans' [@dettki2025large] [Marr:C].
- **Human content effects** [@lampinen2024language] [Marr:C]. Response:
  competence-performance; robustness differs [@lewis2024using; @chollet2025arcagi]
  [Marr:C/A].

## Debates touched

- **Innate or learned structure**: architectural [@fodor1988connectionism;
  @marcus2001algebraic], learned to learn [@lake2017building; @lake2023human], or
  skill-acquisition efficiency relative to priors, with skills synthesised as programs over
  built-in Core Knowledge priors [@chollet2019measure] [Marr:C/A].
- **Implementation versus elimination**: causally efficacious [@fodor1990connectionism] or
  graded constituents [@smolensky1988proper]; revived by the binding diagnosis of reversal
  [@wang2025reversal] [Marr:C/A].
- **Where the symbolic component sits**: modules [@marcus2020next], external verifiers
  [@kambhampati2024large], or the serial output buffer [@merrill2024expressive] [Marr:C/A].
- **Expressivity or learning**: circuit bounds [@merrill2023parallelism; @peng2024limitations]
  versus learnability [@marcus1998rethinking; @abbe2023generalization; @liu2023transformers]
  [Marr:C/A].
- **Human baseline**: idealised competence [@fodor1988connectionism] or measured performance
  [@lake2019human; @lampinen2024language] [Marr:C/A].

## Verdicts on the criteria

- **Discreteness**: a format property [@quiltydunn2023best] [Marr:A]; not tested directly;
  chain-of-thought steps write discrete tokens later steps read (interpretation) [Marr:A/I].
- **Operations over variables**: networks from scratch fail beyond the training space
  [Marr:C/A]; LLMs narrowed, familiarity dependence persists [@wu2024reasoning;
  @mccoy2024embers] [Marr:C/A]; code-executing models succeed as hybrids [Marr:C/A]; adults
  stay accurate on counterfactual alphabets [@lewis2024using] [Marr:C/A]; children's rare,
  steady overregularisation and the German *-s* default are read as a rule over a stem
  variable, contested [Marr:C/A].
- **Role–filler binding**: LLMs fail reversal and Winoground [@thrush2022winoground]
  [Marr:C/A]; mitigated, multi-place relations untested [Marr:C/A]; collapse under renaming
  shows tokens, not roles [@jin2024large] [Marr:C/A]; binding IDs with pointer-dereference
  for stated visibility [@prakash2026language] [Marr:A/I].
- **Hierarchical recursion**: sequence models at child scale mostly prefer linear rules;
  pretrained ones generalise with far more data, except deeper encoder-decoder models
  pretrained on child-directed speech, hierarchical by majority on question formation and
  almost always on passivisation (where every corpus was near ceiling from 10 million
  words) [@mueller2023plant] [Marr:C/A]; Transformers 0% on SLOG centre embedding
  [Marr:C/A]; LSTMs below chance where humans above on embedded dependencies
  [@lakretz2021mechanisms], as their sparse mechanism predicts [Marr:C/A]; challenged:
  prompted (two-shot or eight-shot), a 70B Transformer beat the human error rates on the
  same stimuli, and the human advantage is marginal on reanalysis [@lampinen2024can]
  [Marr:C]; qualified: at total depths 1 to 10 zero-shot failure at intermediate depths
  recurs in most of 12 models, humans are above chance in English, and Lampinen's
  eight-shot prompt gives parity, not superiority (preprint, not peer reviewed)
  [@zhang2026humanlike] [Marr:C];
  stack-augmented networks generalise [@deletang2023neural] [Marr:C/A]; adults track at
  least seven mentalising orders [@ogrady2015ease], but errors rise steeply around fifth
  order [@kinderman1998theory; @wilson2023recursive] [Marr:C/A].
- **Systematic OOD generalisation**: from scratch fail; pretrained solve lexical, not
  structural, splits without explicit structure [Marr:C/A]; adults compose novel instructions
  [@lake2019human] [Marr:C/A]; ARC-AGI-2 frontier systems 0.9–3.0%, each task solved by at least
  two non-expert humans (organisers' report) [@chollet2025arcagi] [Marr:C]; animals
  transfer poorly in causal domains [Marr:C/A].
- **Truth-preserving inference**: LLMs make valid steps but plan greedily
  [@saparov2023language] and compound error [@dziri2023faith] [Marr:C/A]; guarantees only
  from symbolic checkers, e.g. Lean [@hubert2025olympiad] [Marr:A]; causal operations fail
  unscaffolded [Marr:C/A]; children hold supposed and factual worlds apart at four to five
  [@nyhout2019mature] [Marr:C/A].
- **Addressable memory**: digit-position embeddings act as addresses [@mcleish2024transformers;
  @zhou2024transformers] [Marr:A]; the chain-of-thought buffer as read/write tape
  (interpretation) [Marr:A/I]; memory layers aid reversal [@wang2025reversal] [Marr:C/A].

## Open questions

- Does MLC generalise at human accuracy to structurally novel grammars?
- Does dynamic least-to-most keep COGS structural accuracy with all words replaced?
- Does per-step Hanoi error stay flat with unlimited tokens and the algorithm given?
- Do disentangled-concept models pass fully crossed three-place converse inference?
- Does any architecture without built-in hierarchy generalise question formation
  consistently, not just by majority, hierarchically at child scale and without task
  training children do not receive?
- Under which training distributions does next-step accuracy coincide with Myhill-Nerode
  coherence?
- Do reasoning models pass CounterBench and Corr2Cause renaming unscaffolded, and do adults
  and models differ on identical ToM perturbations?
- Does RLVR solve grammar-defined instances the base never solves, via a new circuit?
- What fraction of gold-claimed IMO 2025 proofs pass the Lean kernel?
