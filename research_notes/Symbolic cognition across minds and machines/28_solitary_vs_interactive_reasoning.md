---
id: "28"
slug: solitary_vs_interactive_reasoning
title: "Reasoning alone and reasoning with others: experimental evidence on when individuals, interacting groups and combined independent judgements reach correct answers"
cluster: F
status: verified
created: 2026-12-10
method: LLM-assisted literature search; see workflows/
tools: [web search, Crossref, OpenAlex, arXiv full text]
queries: ["Moshman Geil collaborative reasoning selection task", "Laughlin Ellis demonstrability truth wins", "Laughlin letters-to-numbers groups better than best individual", "group-to-individual problem-solving transfer", "Trouche Sander Mercier arguments confidence groups", "selective laziness of reasoning choice blindness", "argumentative theory critique Evans reasoning is for thinking", "deliberation two-response paradigm fake news", "hidden profile meta-analysis", "brainstorming productivity loss nominal groups meta-analysis", "Asch conformity meta-analysis culture", "group polarization meta-analysis", "groupthink review Bay of Pigs declassified", "social influence wisdom of crowds network", "sequential voting cascade wisdom of crowd", "debates aggregated wisdom of crowds Navajas", "discussion large groups wisdom of crowds Mercier Claidiere", "optimally interacting minds confidence", "two heads better than one Koriat", "superforecasters teaming tournament", "dialectical bootstrapping inner crowd replication", "inner crowd natural experiments", "considering the opposite", "advice taking egocentric discounting averaging", "minority influence meta-analysis", "devil's advocate authentic dissent", "dissent hidden profile", "accountability review", "collective intelligence factor re-analysis", "IQ origin of collective intelligence", "multiagent debate language models", "multi-agent debate self-consistency equal compute"]
related_topics: ["24", "25", "29", "30", "31", "11", "22"]
---

# Reasoning alone and reasoning with others: experimental evidence on when individuals, interacting groups and combined independent judgements reach correct answers

## Scope

This note covers controlled experiments, meta-analyses, field datasets and a small
number of formal or historical analyses that compare three ways of reaching an answer:
(a) a single person reasoning alone; (b) an interacting group that discusses and
reaches a joint answer; (c) a "nominal" group or "crowd", in which independent
individual answers are combined by a rule (best member, majority, mean, median) with no
interaction. It also covers procedures by which one person can obtain part of the group
benefit alone (considering the opposite, averaging one's own repeated estimates,
taking advice), the role of a dissenting individual, whether a group-level ability
exists over and above members' abilities, and, briefly, comparable measurements on
machine reasoners.

Throughout, "the individual" and "the group" are distinguished explicitly: where a
claim concerns a group-level outcome (accuracy of a group answer or of an aggregate),
the claim says so. Marr tags follow the cluster-F convention: `[Marr:C]` for what a
reasoning process is for or what makes its result correct; `[Marr:A]` for procedures,
strategies and formats of interaction; `[Marr:I]` for physical or neural realisation
(no implementational claims were needed here).

Left to other subtopics: the role of single investigators and communities in the
history and sociology of science (29); social epistemology and formal models of
communities of inquirers (30; network-structure models such as Zollman's are cited
there and not here); the claim that reason is social in origin or constitution and
its individualist critics (31); problem formulation (24); analogical transfer (25);
machine-written checking methods (22, 23); and verifier-based architectures for
language models (11).

A methodological caution applies to everything below. Whether a group "beats" an
individual depends on the comparison: the average individual, the best individual in
a nominal group of the same size, or a statistical aggregate of independent answers.
Many headline claims of "group superiority" are claims against the average individual
only; the stronger claim that an interacting group beats its best member is rarer and
is flagged where it occurs [@kerr2004group].

## Key findings

### A. Problems with a demonstrably correct answer (key question 1)

1. On mathematical problems, five-person groups follow a "truth wins" pattern:
   a single member with the correct answer is enough for the group to give it. Of six
   social combination models fitted to group answers on 10 problems, "truth wins"
   fitted best, "truth-supported wins" (two correct members needed) second, and the
   other four were rejected. The authors tie this to demonstrability: an answer wins
   from a minority to the extent that members share a conceptual system and the
   correct member has the ability, motivation and time to show it to the others.
   This is a claim about a group-level combination rule. [Marr:A] [Evidence:behavioural]
   [@laughlin1986demonstrability; @kerr2004group]

2. On the Wason selection task, interacting groups did far better than individuals.
   Experiment with 143 undergraduates: 32 worked alone and 20 groups of five or six
   worked together. The correct falsification pattern was chosen by 9% of individuals
   and 75% of groups. Analysis of discussion indicated that groups co-constructed
   arguments more sophisticated than most individuals produced, and the authors argue
   that the gain was not due to imitation or peer pressure. The comparison is with the
   average individual, not with a nominal group's best member; the 75% exceeds what a
   "truth wins" rule applied to a 9% individual rate would predict for groups of five or six
   (about 38 to 43%), which suggests that some groups built the answer that no member
   had held (this arithmetic is an inference from the reported rates, not a result
   reported by the authors). [Marr:A] [Evidence:behavioural] [@moshman1998collaborative]

3. Groups of three or more beat the best of an equal number of individuals on a
   highly intellective induction task (letters-to-numbers decoding: propose an
   equation in letters, receive the answer, propose a hypothesis, receive feedback).
   Groups of 3, 4 and 5 used more complex equations and needed fewer trials than the
   best of the same number of individuals working alone; two-person groups did not
   reach this level, and groups of 3, 4 and 5 did not differ from one another. This is
   the clearest laboratory case of a group-level answer exceeding the nominal
   group's best member. [Marr:A] [Evidence:behavioural] [@laughlin2006groups]

4. What is gained in group problem solving can stay with the individual. In a
   letters-to-numbers design with five sequences of group (G) and individual (I)
   problems (GGGG, GGGI, GGII, GIII, IIII), groups outperformed individuals, one group
   experience was sufficient for positive group-to-individual transfer, and transfer
   was complete on two of three later problems. [Marr:A] [Evidence:behavioural]
   [@laughlin2008group]. In incentivised market experiments on the Monty Hall problem
   and the Wason selection task, teams traded closer to the normative solution and
   learned it faster than individuals, and individuals who had previously decided in
   teams performed better alone up to five weeks later. [Marr:A] [Evidence:behavioural]
   [@maciejovsky2013teams]

5. In intellective tasks with one correct answer, the correct member usually
   persuades the group because of argument quality, not confidence. In Experiments 1
   and 2, individuals shown an argument against their answer (with no confidence
   cues) often switched to the correct answer and almost never to an incorrect one;
   the least confident were no more likely to switch than the most confident. In
   Experiments 3 (adults) and 4 (10-year-olds), participants solved problems alone,
   then in groups, then transfer problems alone: groups adopted the correct answer when
   any member held it, the correct member nearly always prevailed even when not the
   most confident, and many individuals transferred the understanding to new
   problems. [Marr:A] [Evidence:behavioural] [@trouche2014arguments]

6. Argumentation, more than seeing others' answers, spreads a counter-intuitive
   correct answer through a population. In large discussion groups the correct answer
   to a reasoning problem spread when people could argue, and spread little or not
   at all when they could only show each other their answers; in transmission-chain
   experiments arguments carried the belief without loss, while conformist bias did
   not help and prestige played a minimal role. This is a claim about a population
   outcome built from individual evaluations of arguments. [Marr:A]
   [Evidence:behavioural] [@claidiere2017argumentation]

7. The group gain on logical problems is not confined to Western samples. Japanese
   participants solving a standard logical problem did better in groups than
   individually (Experiment 1). In a quantity-estimation task (Experiment 2) the
   benefit of discussion appeared only in a final private estimate, not in the
   dyad's public answer, which the authors interpret as deference for the sake of
   social harmony: an interacting pair can carry information it does not express
   publicly. [Marr:A] [Evidence:behavioural] [@mercier2016benefits]

8. When answers are aggregated across many discussion groups, discussion improves
   both individual and aggregate accuracy on demonstrative problems. With 1,958
   participants in groups of 22 to 212 (mean about 59), discussion improved
   individual answers and the aggregated answer on logical or mathematical problems,
   and on factual questions improved individual answers while improving or leaving
   unchanged the aggregate. Abstract-level reporting; full text not seen. [Marr:A]
   [Evidence:behavioural] [@mercier2022does]

Takeaway for key question 1. On tasks where a correct answer can be shown, an
interacting group typically does at least as well as its best member ("truth wins"),
sometimes better (letters-to-numbers; selection task), and the gain often transfers
to later solitary performance. Each result depends on someone in the group holding,
or being able to construct, a demonstrable answer and on others being able to
recognise it. Replication status: truth-wins and transfer results are replicated
within the Laughlin programme and by independent teams (findings 4 and 5); the
selection-task group effect is robust in direction but its size depends on the
prompt and on the distribution of cues among members (see Challenges, C1). Gaps: I
found no large preregistered multi-site replication of the selection-task group
advantage or of transfer.

### B. The argumentative account and its critics (key question 2)

9. Thesis of the argumentative (interactionist) account: the function of reasoning
   is to produce arguments that convince others and to evaluate others' arguments, so
   that reasoning performs well in dialogue and poorly when used alone. It predicts a
   myside bias in production, low standards for one's own arguments, and demanding
   but discriminating standards for others' arguments; and it explains good group
   performance as the product of these two halves working against each other. Stated
   as a target article with open peer commentary (section 2 sets out the theory;
   sections on confirmation bias and group reasoning give the evidence). [Marr:C]
   [Evidence:theoretical] [@mercier2011why]

10. The predictions were later restated with a review of tests: argument production is
    biased and "lazy", argument evaluation is more demanding and more sensitive to
    quality, and exchange of arguments improves accuracy on intellective tasks.
    [Marr:C] [Evidence:review] [@mercier2016argumentative]. Abstract checked by verifier;
    full text not seen.

11. People apply looser standards to their own arguments than to others'. In two
    choice-blindness experiments, participants produced arguments for their answers to
    reasoning problems and then evaluated "other people's" arguments; on one trial the
    argument was secretly their own. Of those who did not detect the switch, 56% and
    58% rejected their own argument, and they rejected it more often when their own
    answer had been invalid, i.e. they discriminated valid from invalid better when
    they thought the argument was someone else's. [Marr:A] [Evidence:behavioural]
    [@trouche2016selective]

12. Against the claim that solitary reasoning mostly rationalises: when people are
    made to reason more, alone, they often correct their own errors. In a two-response
    design (N = 1,635 online participants), headline judgements made under time
    pressure and working-memory load were followed by unconstrained reconsideration;
    belief in false headlines (not true ones) fell after deliberation, and partisan
    differences did not grow, contrary to the prediction that reasoning mainly serves
    identity-protective rationalisation. [Marr:A] [Evidence:behavioural] [@bago2020fake]

13. The critic's thesis: granting that reasoning may have evolved primarily as
    argumentation, the capacity was exapted to support uniquely human reflective
    thinking and consequential decision making, so its function is not only
    argumentative. Stated in a short BBS commentary on the target article; it concedes
    the evolutionary claim and contests only the present-function claim. [Marr:C]
    [Evidence:theoretical] [@evans2011reasoning] [corrected by verifier]

14. Solitary reasoning accuracy varies reliably between people. In a series of the
    authors' experiments on most classic heuristics-and-biases tasks, individual
    differences in normative responding were used to test four explanations of the
    normative/descriptive gap: performance errors were a minor factor; computational
    limitations underlay non-normative responding on several tasks, particularly those
    requiring cognitive decontextualisation; and on some tasks the pattern of
    covariance suggested that the experimenter's norm or the task construal was at
    fault. The computational-limit explanation is thus task-specific, not general.
    [Marr:A] [Evidence:behavioural; target article summarising the authors'
    experiments] [@stanovich2000individual] [corrected by verifier]

Takeaway for key question 2. Two core behavioural claims of the argumentative account
(selective laziness; argument quality beats confidence in groups) have direct support
(findings 5, 11). Its stronger functional claim, that solitary reasoning is
systematically poor because reasoning is designed for dialogue, is contested by
evidence that solitary deliberation corrects intuitive errors (finding 12) and by
individual-difference evidence (finding 14). Gap: I found no independent
preregistered replication of the selective-laziness choice-blindness result.

### C. When groups do worse than individuals or than a plain average (key question 3)

15. Process loss in idea generation: interacting brainstorming groups produce fewer
    and no better ideas than the same number of people working alone whose ideas are
    pooled. In four experiments, free riding and evaluation apprehension did not
    explain the loss, and direct manipulation of blocking showed that production
    blocking (having to wait one's turn) accounted for most of it. [Marr:A]
    [Evidence:behavioural] [@diehl1987productivity]. A meta-analysis found the loss
    in both quantity and quality, larger in larger groups, with an experimenter
    present, and with spoken rather than written contributions. [Marr:A]
    [Evidence:review] [@mullen1991productivity]

16. Unshared information: groups discuss what all members already know and neglect
    what only one member knows. In the original hidden-profile experiment (a political
    caucus simulation), members individually read partial candidate information biased
    against the best candidate; although discussion could have pooled an unbiased
    picture, groups chose the candidate initially preferred by a plurality rather than
    the best one, and discussion perpetuated rather than corrected members' distorted
    views. [Marr:A] [Evidence:behavioural] [@stasser1985pooling] [corrected by verifier]. A meta-analysis of 65 studies (101 effects, 3,189 groups)
    found that groups mention common information about two standard deviations more
    than unique information, and hidden-profile groups were about eight times less
    likely to find the correct option than groups with full information;
    communication medium did not matter, and task demonstrability moderated the
    effects. These are group-level outcomes. [Marr:A] [Evidence:review]
    [@lu2012twentyfive]

17. Conformity: in 133 Asch-type line-judgement studies from 17 countries, people
    reported a visibly wrong majority answer at substantial rates; conformity in US
    studies declined after the 1950s, and conformity was higher in more collectivist
    countries. [Marr:A] [Evidence:review] [@bond1996culture]

18. Group polarisation: after discussion, group positions move further in the
    direction members already leaned. A review and meta-analysis of 21 published
    studies found effects attributable both to social comparison and to exposure to
    persuasive arguments. Polarisation concerns the direction of group judgement, not
    accuracy as such. [Marr:A] [Evidence:review] [@isenberg1986group]

19. Groupthink: the thesis that cohesive groups under stress suppress dissent and
    reach fiasco decisions came from qualitative case studies. A re-examination of the two founding cases (Bay of
    Pigs, Vietnam escalation) using declassified documents, oral histories and memoirs
    concluded that cohesion-seeking dynamics were less prominent than claimed and that
    the presidents' construal of political costs drove the decisions. This is an
    organisational psychologist's re-examination of the founding case studies using
    later historical evidence, not an experimental test [corrected by verifier]. [Marr:A] [Evidence:review;
    historical case study] [@kramer1998revisiting]

20. Sequential social information can lock in wrong majorities (information
    cascades). When participants stated in sequence which of two answers was correct,
    majorities were more often wrong when people saw earlier choices than when they
    did not, even though seeing them made each person's individual vote more
    accurate; in a larger online experiment, early mistakes on easy questions were
    eventually corrected, but on hard questions wrong majorities persisted. This is a
    group-level outcome arising from individually sensible use of others' choices.
    [Marr:A] [Evidence:behavioural] [@frey2021social]

21. Social influence can reduce the accuracy benefit of aggregation. With N = 144,
    people who could revise factual estimates after seeing others' estimates
    converged, without improving collective error; the truth moved toward the edge
    of the range of estimates, and confidence rose without accuracy gains. [Marr:A]
    [Evidence:behavioural] [@lorenz2011how]

22. Social influence can also improve aggregate accuracy, depending on network
    structure. In decentralised networks, where no one dominates, group estimates
    became reliably more accurate after exchange even though individual beliefs
    converged; in centralised networks, the estimate was more likely to worsen. The
    authors give a formal model and experiments; the model's updating rule is a
    modelling assumption, which this note reports for its structural result only.
    [Marr:A] [Evidence:behavioural; Evidence:computational] [@becker2017network]

23. Small-group deliberation before aggregation beats aggregation of independent
    answers. With a live crowd of 5,180 people answering general-knowledge estimation
    questions, individuals answered alone, then groups of five deliberated to a
    consensus; averaging consensus answers was substantially more accurate than
    averaging initial independent answers, and averaging as few as four consensus
    answers beat the aggregate of thousands of independent individuals. Abstract-level
    reporting. [Marr:A] [Evidence:behavioural] [@navajas2018aggregated]

24. In a perceptual task, an interacting pair beats its better member only when the
    two are of similar sensitivity and can communicate freely; with very unequal
    sensitivities, the pair is worse than the better member. [Marr:A]
    [Evidence:behavioural] [@bahrami2010optimally]. The same pair advantage was
    reproduced without any interaction by taking, on each trial, the answer of the
    more confident member of a virtual pair; but because confidence tracks consensus
    rather than accuracy, on items where most people err, following the more
    confident member gave worse answers than the better individual. This specifies a
    case in which a group does worse than its best member. [Marr:A]
    [Evidence:behavioural] [@koriat2012when]

Takeaway for key question 3. Interacting groups underperform pooled individuals when
the task is idea generation (production blocking), when crucial information is
unshared (hidden profiles), when answers are given sequentially and publicly
(cascades), when a confident majority is wrong (Koriat), or when influence flows
through central figures (Becker). They outperform plain aggregates when small groups
deliberate independently before aggregation (Navajas; Mercier and Claidière) or when
networks are decentralised. The disagreement between Lorenz et al. and Becker et al.
is a disagreement about conditions, not about facts (see Internal debates, D2).
Groupthink, as a causal model of real fiascos, faces a re-examination of its founding
cases using later historical evidence.

### D. What a single reasoner can do alone (key question 4)

25. Individual forecasting accuracy is stable and partly trainable, and teams add
    to it. In a two-year geopolitical forecasting tournament, probability training,
    teaming (forecasters sharing information and rationales) and tracking (placing the
    top 2% in elite teams) each improved calibration and resolution; statistical
    aggregation further improved accuracy. [Marr:A] [Evidence:behavioural; field
    tournament] [@mellers2014psychological]. Top performers ("superforecasters")
    kept their accuracy across hundreds of questions for two years against the
    expectation of regression to the mean; the authors attribute this to cognitive
    abilities and styles, task-specific skills, motivation and the enriched team
    environment, i.e. superforecasters are "partly discovered and partly created".
    [Marr:A] [Evidence:review; observational tournament data]
    [@mellers2015identifying]

26. One mind can simulate part of a crowd. Averaging a person's first estimate with
    a second estimate made after considering why the first might be wrong
    ("dialectical bootstrapping") reduced error beyond what reliability gains alone
    would give. [Marr:A] [Evidence:behavioural] [@herzog2009wisdom]. A high-powered
    preregistered replication of the original "crowd within" experiment (averaging two
    guesses from the same person, made immediately or three weeks apart) replicated
    the effect. [Marr:A] [Evidence:behavioural] [@steegen2014measuring]

27. The inner crowd is weaker than a real one. In three large natural experiments
    (promotional estimation contests run by a casino chain in 2013 to 2015, in which
    many people entered several estimates), averaging a person's repeated estimates
    improved accuracy, more so with a time delay between estimates, but the average
    of a large number of estimates from one person was only barely better than the
    average of two estimates from different people, even when the advantage of time
    delay was exploited. [Marr:A] [Evidence:behavioural; observational
    natural-experiment data] [@vandolder2018wisdom] [corrected by verifier]. Abstract
    checked by verifier.

28. Instructing people to "consider the opposite" reduced biased assimilation of
    evidence and biased hypothesis testing more than instructions to be fair and
    unbiased. Two experiments, one on social-policy evidence, one on testing
    personality hypotheses. [Marr:A] [Evidence:behavioural] [@lord1984considering]

29. People use advice poorly. When revising a quantitative estimate after seeing
    another person's, people mostly either keep one estimate or average; formal
    analysis (the probability, accuracy, redundancy model) and experiments show that
    averaging is the better strategy across a wide range of environments, yet people
    prefer choosing and most participants would have been more accurate had they
    always averaged. [Marr:A] [Evidence:behavioural; Evidence:formal]
    [@soll2009strategies]

Takeaway for key question 4. A single reasoner can obtain a measurable fraction of
the crowd benefit by generating and averaging a second, deliberately different
estimate, and can reduce bias by considering the opposite; but these gains are
smaller than those from consulting an independent person (finding 27), and people
underuse the advice they do get (finding 29). Stable individual differences in
reasoning and forecasting accuracy are real (findings 14, 25), and in the forecasting
tournament the best individuals did better still when placed in teams.

### E. The individual who disagrees (key question 5)

30. Exposure to a persistent minority view fosters more, and more divergent,
    thinking about the issue; exposure to a majority fosters convergent thought and
    unreflective acceptance. Theory plus three experiments. [Marr:A]
    [Evidence:behavioural; Evidence:theoretical] [@nemeth1986differential]

31. A meta-analysis of 97 minority-influence experiments found that minorities
    exert most influence on measures that are both private from the source and
    indirect (attitudes related to, but not identical with, the advocated position),
    and less on direct private measures and on public measures; minorities perceived
    as especially consistent were especially influential. [Marr:A]
    [Evidence:review] [@wood1994minority] [corrected by verifier]

32. Authentic dissent beats assigned devil's advocacy. An authentic minority
    produced more and better solutions than three forms of devil's advocate (known
    to agree, known to disagree, or unknown); earlier work had found that devil's
    advocacy mainly led to bolstering of the initial view. [Marr:A]
    [Evidence:behavioural] [@nemeth2001devils]

33. Dissent helps a group find a hidden profile even when no dissenter is right. In
    135 three-person groups on a personnel-selection hidden profile, groups with
    homogeneous suboptimal pre-discussion preferences hardly ever found the correct
    option; groups with pre-discussion dissent did so significantly more often even
    when no member preferred the correct option, and more often still when a member
    did. The effect was mediated by greater discussion intensity and somewhat less
    discussion bias. This is a group-level outcome produced by individual
    disagreement. [Marr:A] [Evidence:behavioural] [@schulzhardt2006group]

34. Accountability to an audience improves individual reasoning only under specific
    conditions: pre-decisional accountability to an audience whose views are unknown
    and who is interested in accuracy promotes self-critical, more complex thinking;
    accountability to an audience with known views promotes conformity to those
    views, and post-decisional accountability promotes defensive bolstering. The
    review treats thought as internalised dialogue. [Marr:A] [Evidence:review]
    [@lerner1999accounting]

35. A correct lone member is overruled when the answer is not demonstrable or when
    confidence rather than argument decides. On judgemental or poorly demonstrable
    tasks, group decisions follow majority-type combination rules
    [@laughlin1986demonstrability; @kerr2004group]; in conformity paradigms people
    publicly adopt a wrong majority answer [@bond1996culture]; and where confidence
    tracks consensus, the confident majority prevails even when wrong
    [@koriat2012when]. [Marr:A] [Evidence:review; Evidence:behavioural]

Takeaway for key question 5. A dissenter improves a group answer by stimulating
search and discussion (findings 30, 33), and authenticity matters (finding 32). A
correct lone member prevails reliably only when the answer is demonstrable and the
others can evaluate arguments (findings 1, 5); otherwise majority and confidence
dominate (finding 35).

### F. Is there a group-level ability? (key question 6)

36. Original claim: across two studies with 699 people in groups of two to five, a
    single "collective intelligence" factor (c) explained group performance on
    varied tasks, was not strongly correlated with average or maximum member
    intelligence, and was correlated with members' average social sensitivity,
    equality of conversational turn-taking, and proportion of women. This is a claim
    about a group-level property. [Marr:A] [Evidence:behavioural] [@woolley2010evidence]

37. Re-analysis of six previously published samples found the general factor
    explained little variance in many group tasks, and identified low-effort responding
    and the nested structure of the data as artefacts that may have inflated the
    covariation; the authors conclude that support for the construct is insufficient.
    [Marr:A] [Evidence:review; re-analysis] [@crede2017structure]

38. Failed replication of the predictors: across three studies with 312 people,
    individual IQ accounted for about 80% of group-IQ differences; the predicted
    effects of number of women and turn-taking were not supported, and in a combined
    structural model, social sensitivity (reading the mind in the eyes) had no
    influence on the latent group factor, while individual IQ accounted for all of
    it. [Marr:A] [Evidence:behavioural] [@bates2017smart]

39. Reply by the original group: a meta-analysis of 22 studies (5,279 individuals,
    1,356 groups) found a robust collective-intelligence factor across diverse tasks,
    predicted by the proportion of women (mediated by social perceptiveness), with
    out-of-sample predictive validity, and concluded that collaboration process
    predicted it more strongly than individual members' skill. Most included studies
    come from the original authors' laboratories and the analysis is by the original
    authors. [Marr:A] [Evidence:review] [@riedl2021quantifying]

Takeaway for key question 6. Whether a group-level general ability exists beyond the
members' abilities is contested. The proposers' meta-analysis supports it; an
independent re-analysis and an independent replication do not, and the replication
locates group performance largely in individual IQ. The two sides differ in samples,
task batteries and modelling choices, so the dispute is not settled.

### G. Machine reasoners: single model versus exchanging model instances (key question 7, at most five sources)

40. Original report: three instances of the same language model, each answering and
    then reading the others' answers over two rounds, reached higher accuracy than a
    single instance on arithmetic (81.8% vs 67.0%) and grade-school mathematics
    (85.0% vs 77.0%), and higher than majority voting over three independent
    instances (69.0% and 81.0%). The debate condition used more model calls than
    the single-agent and majority baselines, so computation was not held equal.
    [Marr:A] [Evidence:computational] [@du2024improving]

41. When the number of model responses is equalised, debate did not beat simple
    aggregation in one test: on grade-school mathematics, majority voting over six
    independent responses reached 85.3% and debate with the same number of responses
    83.2%; the authors attribute debate's gains to consistency across samples rather
    than to correction through exchange. The same paper reports that asking a single
    model to criticise and revise its own answer, without external feedback, did not
    improve and sometimes reduced accuracy. [Marr:A] [Evidence:computational]
    [@huang2024large]

42. Across a benchmark of debate protocols (reporting trade-offs among cost, time and
    accuracy), multi-agent debate in its current form did not reliably beat other
    prompting strategies such as self-consistency and ensembling over multiple
    reasoning paths; several debate protocols did better after hyperparameter tuning,
    and adjusting agent agreement levels let debate surpass all the non-debate
    protocols evaluated. [Marr:A] [Evidence:computational] [@smit2024should]
    [corrected by verifier]. With strong prompts that include
    demonstrations, a single model matched the best discussion method across reasoning
    tasks; discussion helped only when the prompt had no demonstrations. [Marr:A]
    [Evidence:computational] [@wang2024rethinking]

Takeaway for key question 7. The reported advantage of exchanging model instances
largely disappears once the number of model calls is held equal and compared with
aggregation of independent answers, though tuned protocols can exceed it. This
parallels the human contrast between interacting groups and nominal-group
aggregation; it is a parallel in measured outcomes, not evidence about shared
mechanism.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about the individual reasoner | Marr | Status |
|---|---|---|---|---|---|---|---|
| laughlin1986demonstrability | Social combination model fitting, math problems | US students, 5-person groups | Fit of six combination models | "Truth wins" fits best | One correct, able member suffices when the answer is demonstrable | A | replicated (within programme; reviewed in kerr2004group) |
| moshman1998collaborative | Wason selection task, individual vs group | 143 US undergraduates (32 individuals, 20 groups) | Solve alone or in groups of 5 to 6 | 9% vs 75% correct | Individuals alone rarely find falsification; groups co-construct it | A | replicated in direction (trouche2014arguments, mercier2016benefits); size cue-dependent (augustinova2008falsification) |
| laughlin2006groups | Letters-to-numbers induction | US students; groups of 2 to 5 vs individuals | Group size; comparison with best of equal number of individuals | Groups of 3+ beat best individual | Even the best solitary reasoner is outperformed on hypothesis-testing induction | A | replicated (laughlin2008group) |
| laughlin2008group | Group-to-individual transfer | US students, triads | Sequences GGGG to IIII | Transfer after one group experience | Group gains stay with the individual | A | single study (consistent with maciejovsky2013teams) |
| maciejovsky2013teams | Markets on Monty Hall and Wason task | German students | Team vs individual trading; later individual tests | Teams closer to normative; transfer up to 5 weeks | Gains persist in later solitary decisions | A | single study |
| trouche2014arguments | Intellective tasks, argument exposure and groups | French adults and 10-year-olds | Arguments without confidence cues; groups then transfer | Argument quality beats confidence | Individuals evaluate others' arguments well | A | replicated in part (claidiere2017argumentation; mercier2022does) |
| trouche2016selective | Choice blindness with own arguments | French/online adults | Own argument presented as another's | 56 to 58% reject own argument | Individuals apply lax standards to their own arguments | A | single study (two experiments) |
| bago2020fake | Two-response deliberation | 1,635 US online participants | Intuitive response under load, then reconsideration | Deliberation lowers belief in false headlines | Solitary reflection corrects errors | A | single study (consistent findings in the same programme) |
| diehl1987productivity | Brainstorming, real vs nominal groups | German students | Free riding, evaluation apprehension, blocking | Blocking explains most loss | Individuals alone, pooled, out-produce interacting groups | A | replicated (mullen1991productivity) |
| stasser1985pooling / lu2012twentyfive | Hidden profile | Students and others; 3,189 groups in meta | Distributed vs full information | Groups 8 times less likely to solve | Individuals' unique information is lost in discussion | A | replicated (meta-analysis) |
| bond1996culture | Asch line judgement | 133 studies, 17 countries | Unanimous wrong majority | Substantial conformity; cultural variation | Correct individuals publicly yield | A | replicated (meta-analysis) |
| lorenz2011how | Estimation with social information | 144 Swiss students | No info vs mean vs full info | Diversity falls without accuracy gain | Social information narrows individual estimates | A | contested (becker2017network) |
| becker2017network | Networked estimation | Online participants | Decentralised vs centralised networks | Decentralised improves accuracy | Individuals revise well when no one dominates | A | replicated in later work by same group; contested by lorenz2011how |
| frey2021social | Sequential binary choice | Lab and online participants | Visible vs hidden earlier choices | Wrong majorities more frequent and persistent | Individually sensible imitation harms group accuracy | A | single study (two experiments) |
| navajas2018aggregated | Deliberation then aggregation | 5,180 attendees of a live event | Groups of 5 reach consensus | 4 consensus answers beat thousands of individuals | Deliberation in small groups beats independent individuals | A | replicated in direction (mercier2022does) |
| koriat2012when | Virtual dyads by confidence | Adults | Choose more confident member | Dyad gain without interaction; worse when majority wrong | Individual confidence tracks consensus, not truth | A | single study |
| herzog2009wisdom / steegen2014measuring | Inner crowd | Adults | Second estimate, averaged | Error reduced; preregistered replication succeeded | One mind can simulate part of a crowd | A | replicated |
| vandolder2018wisdom | Natural experiments, repeated estimates | Large public contest samples | Number of own estimates | Inner crowd gain smaller than two-person crowd | Self-averaging is weaker than consulting another | A | replicated across three datasets |
| schulzhardt2006group | Hidden profile with dissent | 135 German triads | Pre-discussion preference diversity | Dissent raises solution rate | Disagreeing individuals improve group search | A | single study |
| nemeth2001devils | Authentic dissent vs devil's advocate | US students | Type of dissent | Authentic dissent superior | Role-played dissent does not replace a real dissenter | A | single study (with earlier companion study) |
| woolley2010evidence | Group test battery | 699 people, groups of 2 to 5 | Factor analysis | c factor; social sensitivity | Group performance not reducible to member IQ (claimed) | A | contested; failed replication (bates2017smart) |
| du2024improving / huang2024large | Multi-instance debate in language models | One model family | Debate vs single vs majority vote; equalised calls | Gains vs single; not vs equal-call voting | (machine) Exchange adds little beyond aggregation at equal computation | A | contested |

## Challenges and responses

C1. **Claim: groups reason better than individuals on logical problems
(Moshman and Geil; Trouche et al.).** Challenge: the group effect on the selection task depends on what members bring:
in three experiments, groups (but not individuals) given a falsification cue focused
more on cue-consistent evidence, the size of this increment depended on how the cue
was distributed among members, and the effect ran through members mentioning the cue
in discussion [@augustinova2008falsification]. The author frames this as groups using
information that individuals fail to use, so it qualifies rather than contradicts
the group advantage: the advantage is contingent on the cue entering the discussion
[corrected by verifier]. Challenge: most comparisons are with the average
individual, not with the best member of a nominal group [@kerr2004group]. Response:
letters-to-numbers results show that groups of three or more beat the best member
[@laughlin2006groups], and argument-exposure experiments show that individuals
switch only towards correct answers [@trouche2014arguments].

C2. **Claim: reasoning works poorly alone because its function is argumentative
[@mercier2011why].** Challenge: solitary deliberation corrects intuitive errors
without any interlocutor [@bago2020fake]; reasoning serves individual hypothetical
thinking, to which it was exapted even if it evolved for argument
[@evans2011reasoning] [corrected by verifier]; reliable individual differences in normative
responding indicate that limits on solitary reasoning are partly computational
[@stanovich2000individual]. Response: the argumentative account predicts that
solitary reasoning improves when the reasoner anticipates objections or evaluates
arguments as if they were another's, and the selective-laziness result shows that
the same person discriminates better when evaluating [@trouche2016selective;
@mercier2016argumentative]; on the account, individual differences concern how well
people produce arguments and do not bear on the function. Residual point: the
functional claim is at the computational level and is not directly tested by any of
these experiments.

C3. **Claim: social influence undermines the wisdom of crowds [@lorenz2011how].**
Challenge: in decentralised networks influence improves aggregate accuracy
[@becker2017network]; small-group deliberation before aggregation improves it
[@navajas2018aggregated]; discussion in large groups improves it on demonstrative
problems [@mercier2022does]. Response (from the side reporting harm): sequential
exposure to others' choices produces persistent wrong majorities on hard questions
[@frey2021social], and centralised networks degrade accuracy [@becker2017network].
The conditions (simultaneous vs sequential; estimate vs choice; who sees whom)
reconcile most of the results.

C4. **Claim: groupthink explains major policy fiascos.** Challenge:
a re-examination of the founding cases using declassified documents, oral histories
and memoirs attributes the decisions to the leaders' political construal rather
than cohesion-seeking [@kramer1998revisiting]. Response: I found no strong recent
experimental defence of the full causal model; experimental reviews of groupthink
were not consulted because of the source cap (recorded as a gap).

C5. **Claim: two heads are better than one when members share confidence
[@bahrami2010optimally].** Challenge: the gain can be produced without interaction by
selecting the more confident member's answer, and reverses when most people are
wrong, because confidence tracks consensus rather than accuracy [@koriat2012when].
Response: the original study already showed that the gain requires similar
competence and is lost for unequal pairs. The dispute is over whether interaction
adds anything beyond confidence selection.

C6. **Claim: one person can obtain the crowd benefit alone [@herzog2009wisdom].**
Challenge: the effect replicates [@steegen2014measuring] but is smaller than averaging
with another person [@vandolder2018wisdom]. Response: dialectical bootstrapping is
offered as a substitute when no other person is available, not as an equal to one.

C7. **Claim: there is a group-level collective intelligence factor
[@woolley2010evidence].** Challenge: weak factor and statistical artefacts
[@crede2017structure]; failed replication of predictors and IQ explaining most
group variance [@bates2017smart]. Response: meta-analysis of 22 studies supports a
robust factor predicted by collaboration process [@riedl2021quantifying]. Unresolved.

C8. **Claim: exchanging arguments among language-model instances improves their
reasoning [@du2024improving].** Challenge: equal-call majority voting does as well or
better [@huang2024large]; debate does not reliably beat self-consistency
[@smit2024should]; a single well-prompted model matches discussion
[@wang2024rethinking]. Response: tuned debate protocols can exceed other methods
[@smit2024should]; Du et al. report further gains with more agents and rounds, but
without a compute-matched comparison.

C9. **Claim: dissent improves group decisions.** Challenge: minorities often fail to
win public agreement [@wood1994minority], and in conformity settings correct
individuals yield [@bond1996culture]. Response: the benefit of dissent operates
through the process (search, discussion intensity), even when the dissenter is wrong
or does not prevail [@nemeth1986differential; @schulzhardt2006group].

## Internal debates

D1. **Social psychology of groups: process loss vs process gain.** The classical
process-loss view holds that groups at best reach their potential productivity and
usually fall short of it; the review notes that more recent work finds process gains
as well as losses, explained by situational and procedural contexts that affect
motivation and coordination [@kerr2004group]. Positions: process-loss
results [@diehl1987productivity; @mullen1991productivity; @lu2012twentyfive] vs
process-gain results [@laughlin2006groups; @moshman1998collaborative].

D2. **Collective-estimation research: is social influence harmful or helpful to
crowd accuracy?** Harmful [@lorenz2011how; @frey2021social] vs helpful under
decentralised or deliberative structures [@becker2017network;
@navajas2018aggregated; @mercier2022does].

D3. **Reasoning research: function of reasoning.** Argumentative/interactionist
[@mercier2011why; @mercier2016argumentative] vs individual-inference views
[@evans2011reasoning; @stanovich2000individual], with the two-response evidence
[@bago2020fake] used against claims that solitary reasoning mainly rationalises.
Cross-reference topic 31 for the broader question of whether reason is social in
origin.

D4. **Mechanism of dyadic advantage: interaction or confidence selection?**
[@bahrami2010optimally] vs [@koriat2012when]; and in group reasoning, argument
quality vs confidence [@trouche2014arguments].

D5. **Collective intelligence factor.** Proponents [@woolley2010evidence;
@riedl2021quantifying] vs critics [@crede2017structure; @bates2017smart].

D6. **Minority influence: does dissent work by conversion or by stimulating
thought?** [@nemeth1986differential; @wood1994minority; @nemeth2001devils].

D7. **Machine debate: genuine exchange vs ensembling.** [@du2024improving] vs
[@huang2024large; @smit2024should; @wang2024rethinking].

## Open questions

- Does the group advantage on the selection task survive a preregistered,
  multi-site comparison with the best member of size-matched nominal groups, under
  several prompt wordings?
- How long, and to how distant problems, does group-to-individual transfer last, and
  does it exceed what an individual gains from reading the same arguments in writing?
- Is the selective-laziness effect replicable by an independent laboratory, and does
  it predict who benefits from group discussion?
- Under what network and timing structures does social information raise rather than
  lower aggregate accuracy for choices (not only estimates)?
- How much of the inner-crowd gain can be raised, by better prompting of the second
  estimate, to the level of averaging with an independent person?
- Does a collective-intelligence factor survive in independent samples once
  individual IQ, effort and nesting are modelled?
- Does argument exchange among machine reasoners beat compute-matched independent
  aggregation on problems where no instance initially has the right answer?

## What would settle it

- **Group vs best member on demonstrable problems:** a preregistered multi-site study
  with randomly assigned individuals and groups on selection, cognitive-reflection,
  logic and insight items, comparing interacting groups with the best member and
  the majority of size-matched nominal groups, and coding discussion to determine
  whether correct group answers were held by any member beforehand (truth wins vs
  co-construction).
- **Transfer:** delayed individual tests (weeks) on near and far transfer problems
  after group discussion, after reading the same arguments in writing, and after
  solitary reflection with a consider-the-opposite instruction, with equal time.
- **Function of reasoning:** experiments crossing audience (none, anticipated,
  present) with evaluation of own vs others' arguments, measuring accuracy on
  problems where intuitive answers are wrong; independent replication of the
  choice-blindness selective-laziness design.
- **Social influence and crowds:** factorial experiments crossing simultaneous vs
  sequential disclosure, estimates vs binary choices, and centralised vs
  decentralised networks, with easy and hard items, reporting both individual and
  aggregate accuracy.
- **Inner crowd vs real crowd:** within-person designs comparing self-averaging after
  dialectical instructions with averaging a randomly chosen peer, on the same items.
- **Dissent:** hidden-profile experiments manipulating authentic vs assigned dissent
  vs none, with measures of information pooling, and with dissenters right or wrong.
- **Collective intelligence:** independent preregistered studies with large samples
  using the original task battery, modelling member IQ, effort and nesting, and
  testing out-of-sample prediction.
- **Machine reasoners:** compute-matched comparisons (equal model calls and tokens)
  of debate, independent voting and single-model revision, on problems verified to
  be absent from training data and on items where no initial answer is correct.

## Sources

- [@augustinova2008falsification] Augustinova, M. (2008). Falsification cueing in collective reasoning: Example of the Wason selection task. *European Journal of Social Psychology*, 38(5), 770-785. doi:10.1002/ejsp.532. verified
- [@bago2020fake] Bago, B., Rand, D. G., & Pennycook, G. (2020). Fake news, fast and slow: Deliberation reduces belief in false (but not true) news headlines. *Journal of Experimental Psychology: General*, 149(8), 1608-1613. doi:10.1037/xge0000729. verified
- [@bahrami2010optimally] Bahrami, B., Olsen, K., Latham, P. E., Roepstorff, A., Rees, G., & Frith, C. D. (2010). Optimally interacting minds. *Science*, 329(5995), 1081-1085. doi:10.1126/science.1185718. verified
- [@bates2017smart] Bates, T. C., & Gupta, S. (2017). Smart groups of smart people: Evidence for IQ as the origin of collective intelligence in the performance of human groups. *Intelligence*, 60, 46-56. doi:10.1016/j.intell.2016.11.004. verified
- [@becker2017network] Becker, J., Brackbill, D., & Centola, D. (2017). Network dynamics of social influence in the wisdom of crowds. *Proceedings of the National Academy of Sciences*, 114(26), E5070-E5076. doi:10.1073/pnas.1615978114. verified (pages E5070-E5076; Crossref records no page range)
- [@bond1996culture] Bond, R., & Smith, P. B. (1996). Culture and conformity: A meta-analysis of studies using Asch's (1952b, 1956) line judgment task. *Psychological Bulletin*, 119(1), 111-137. doi:10.1037/0033-2909.119.1.111. verified
- [@claidiere2017argumentation] Claidière, N., Trouche, E., & Mercier, H. (2017). Argumentation and the diffusion of counter-intuitive beliefs. *Journal of Experimental Psychology: General*, 146(7), 1052-1066. doi:10.1037/xge0000323. verified
- [@crede2017structure] Credé, M., & Howardson, G. (2017). The structure of group task performance: A second look at "collective intelligence": Comment on Woolley et al. (2010). *Journal of Applied Psychology*, 102(10), 1483-1492. doi:10.1037/apl0000176. verified (Crossref punctuates the title "The structure of group task performance—A second look at “collective intelligence”")
- [@diehl1987productivity] Diehl, M., & Stroebe, W. (1987). Productivity loss in brainstorming groups: Toward the solution of a riddle. *Journal of Personality and Social Psychology*, 53(3), 497-509. doi:10.1037/0022-3514.53.3.497. verified
- [@du2024improving] Du, Y., Li, S., Torralba, A., Tenenbaum, J. B., & Mordatch, I. (2024). Improving factuality and reasoning in language models through multiagent debate. *Proceedings of the 41st International Conference on Machine Learning (ICML 2024)*, PMLR 235, 11733-11763. arXiv:2305.14325 (first posted 2023 as a preprint). verified
- [@evans2011reasoning] Evans, J. St. B. T. (2011). Reasoning is for thinking, not just for arguing. *Behavioral and Brain Sciences*, 34(2), 77-78 (commentary on Mercier & Sperber). doi:10.1017/S0140525X10002773. verified
- [@frey2021social] Frey, V., & van de Rijt, A. (2021). Social influence undermines the wisdom of the crowd in sequential decision making. *Management Science*, 67(7), 4273-4286. doi:10.1287/mnsc.2020.3713. verified
- [@herzog2009wisdom] Herzog, S. M., & Hertwig, R. (2009). The wisdom of many in one mind: Improving individual judgments with dialectical bootstrapping. *Psychological Science*, 20(2), 231-237. doi:10.1111/j.1467-9280.2009.02271.x. verified
- [@huang2024large] Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A. W., Song, X., & Zhou, D. (2024). Large language models cannot self-correct reasoning yet. *International Conference on Learning Representations (ICLR 2024)*. arXiv:2310.01798. https://openreview.net/forum?id=IkmD3fKBPQ. verified (existing verified key in references.bib)
- [@isenberg1986group] Isenberg, D. J. (1986). Group polarization: A critical review and meta-analysis. *Journal of Personality and Social Psychology*, 50(6), 1141-1151. doi:10.1037/0022-3514.50.6.1141. verified
- [@kerr2004group] Kerr, N. L., & Tindale, R. S. (2004). Group performance and decision making. *Annual Review of Psychology*, 55, 623-655. doi:10.1146/annurev.psych.55.090902.142009. verified
- [@koriat2012when] Koriat, A. (2012). When are two heads better than one and why? *Science*, 336(6079), 360-362. doi:10.1126/science.1216549. verified
- [@kramer1998revisiting] Kramer, R. M. (1998). Revisiting the Bay of Pigs and Vietnam decisions 25 years later: How well has the groupthink hypothesis stood the test of time? *Organizational Behavior and Human Decision Processes*, 73(2-3), 236-271. doi:10.1006/obhd.1998.2762. verified
- [@laughlin1986demonstrability] Laughlin, P. R., & Ellis, A. L. (1986). Demonstrability and social combination processes on mathematical intellective tasks. *Journal of Experimental Social Psychology*, 22(3), 177-189. doi:10.1016/0022-1031(86)90022-3. verified (Crossref; abstract not retrieved, core result confirmed via secondary index)
- [@laughlin2006groups] Laughlin, P. R., Hatch, E. C., Silver, J. S., & Boh, L. (2006). Groups perform better than the best individuals on letters-to-numbers problems: Effects of group size. *Journal of Personality and Social Psychology*, 90(4), 644-651. doi:10.1037/0022-3514.90.4.644. verified (subtitle "Effects of group size"; the 2002 paper with the same main title is Laughlin, Bonner & Miner, OBHDP 88, 605-620)
- [@laughlin2008group] Laughlin, P. R., Carey, H. R., & Kerr, N. L. (2008). Group-to-individual problem-solving transfer. *Group Processes & Intergroup Relations*, 11(3), 319-330. doi:10.1177/1368430208090645. verified
- [@lerner1999accounting] Lerner, J. S., & Tetlock, P. E. (1999). Accounting for the effects of accountability. *Psychological Bulletin*, 125(2), 255-275. doi:10.1037/0033-2909.125.2.255. verified
- [@lord1984considering] Lord, C. G., Lepper, M. R., & Preston, E. (1984). Considering the opposite: A corrective strategy for social judgment. *Journal of Personality and Social Psychology*, 47(6), 1231-1243. doi:10.1037/0022-3514.47.6.1231. verified
- [@lorenz2011how] Lorenz, J., Rauhut, H., Schweitzer, F., & Helbing, D. (2011). How social influence can undermine the wisdom of crowd effect. *Proceedings of the National Academy of Sciences*, 108(22), 9020-9025. doi:10.1073/pnas.1008636108. verified
- [@lu2012twentyfive] Lu, L., Yuan, Y. C., & McLeod, P. L. (2012). Twenty-five years of hidden profiles in group decision making: A meta-analysis. *Personality and Social Psychology Review*, 16(1), 54-75. doi:10.1177/1088868311417243. verified (published online 2011)
- [@maciejovsky2013teams] Maciejovsky, B., Sutter, M., Budescu, D. V., & Bernau, P. (2013). Teams make you smarter: How exposure to teams improves individual decisions in probability and reasoning tasks. *Management Science*, 59(6), 1255-1270. doi:10.1287/mnsc.1120.1668. verified
- [@mellers2014psychological] Mellers, B., Ungar, L., Baron, J., Ramos, J., Gurcay, B., Fincher, K., et al. (2014). Psychological strategies for winning a geopolitical forecasting tournament. *Psychological Science*, 25(5), 1106-1115. doi:10.1177/0956797614524255. verified (13 authors)
- [@mellers2015identifying] Mellers, B., Stone, E., Murray, T., Minster, A., Rohrbaugh, N., Bishop, M., et al. (2015). Identifying and cultivating superforecasters as a method of improving probabilistic predictions. *Perspectives on Psychological Science*, 10(3), 267-281. doi:10.1177/1745691615577794. verified (12 authors)
- [@mercier2011why] Mercier, H., & Sperber, D. (2011). Why do humans reason? Arguments for an argumentative theory. *Behavioral and Brain Sciences*, 34(2), 57-74 (target article; commentary and response follow). doi:10.1017/S0140525X10000968. verified
- [@mercier2016argumentative] Mercier, H. (2016). The argumentative theory: Predictions and empirical evidence. *Trends in Cognitive Sciences*, 20(9), 689-700. doi:10.1016/j.tics.2016.07.001. verified (abstract checked via PubMed)
- [@mercier2016benefits] Mercier, H., Deguchi, M., Van der Henst, J.-B., & Yama, H. (2016). The benefits of argumentation are cross-culturally robust: The case of Japan. *Thinking & Reasoning*, 22(1), 1-15. doi:10.1080/13546783.2014.1002534. verified (published online 2015)
- [@mercier2022does] Mercier, H., & Claidière, N. (2022). Does discussion make crowds any wiser? *Cognition*, 222, 104912. doi:10.1016/j.cognition.2021.104912. verified (abstract checked via PubMed; published online 2021)
- [@moshman1998collaborative] Moshman, D., & Geil, M. (1998). Collaborative reasoning: Evidence for collective rationality. *Thinking & Reasoning*, 4(3), 231-248. doi:10.1080/135467898394148. verified
- [@mullen1991productivity] Mullen, B., Johnson, C., & Salas, E. (1991). Productivity loss in brainstorming groups: A meta-analytic integration. *Basic and Applied Social Psychology*, 12(1), 3-23. doi:10.1207/s15324834basp1201_1. verified
- [@navajas2018aggregated] Navajas, J., Niella, T., Garbulsky, G., Bahrami, B., & Sigman, M. (2018). Aggregated knowledge from a small number of debates outperforms the wisdom of large crowds. *Nature Human Behaviour*, 2(2), 126-132. doi:10.1038/s41562-017-0273-4. verified (abstract via arXiv:1703.00045)
- [@nemeth1986differential] Nemeth, C. J. (1986). Differential contributions of majority and minority influence. *Psychological Review*, 93(1), 23-32. doi:10.1037/0033-295X.93.1.23. verified
- [@nemeth2001devils] Nemeth, C., Brown, K., & Rogers, J. (2001). Devil's advocate versus authentic dissent: Stimulating quantity and quality. *European Journal of Social Psychology*, 31(6), 707-720. doi:10.1002/ejsp.58. verified
- [@riedl2021quantifying] Riedl, C., Kim, Y. J., Gupta, P., Malone, T. W., & Woolley, A. W. (2021). Quantifying collective intelligence in human groups. *Proceedings of the National Academy of Sciences*, 118(21), e2005737118. doi:10.1073/pnas.2005737118. verified
- [@schulzhardt2006group] Schulz-Hardt, S., Brodbeck, F. C., Mojzisch, A., Kerschreiter, R., & Frey, D. (2006). Group decision making in hidden profile situations: Dissent as a facilitator for decision quality. *Journal of Personality and Social Psychology*, 91(6), 1080-1093. doi:10.1037/0022-3514.91.6.1080. verified
- [@smit2024should] Smit, A. P., Grinsztajn, N., Duckworth, P., Barrett, T. D., & Pretorius, A. (2024). Should we be going MAD? A look at multi-agent debate strategies for LLMs. *Proceedings of the 41st International Conference on Machine Learning (ICML 2024)*, PMLR 235, 45883-45905. arXiv:2311.17371. corrected (author order follows PMLR; arXiv lists Duckworth before Grinsztajn)
- [@soll2009strategies] Soll, J. B., & Larrick, R. P. (2009). Strategies for revising judgment: How (and how well) people use others' opinions. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 35(3), 780-805. doi:10.1037/a0015145. verified
- [@stanovich2000individual] Stanovich, K. E., & West, R. F. (2000). Individual differences in reasoning: Implications for the rationality debate? *Behavioral and Brain Sciences*, 23(5), 645-665 (target article with commentary). doi:10.1017/S0140525X00003435. verified
- [@stasser1985pooling] Stasser, G., & Titus, W. (1985). Pooling of unshared information in group decision making: Biased information sampling during discussion. *Journal of Personality and Social Psychology*, 48(6), 1467-1478. doi:10.1037/0022-3514.48.6.1467. verified
- [@steegen2014measuring] Steegen, S., Dewitte, L., Tuerlinckx, F., & Vanpaemel, W. (2014). Measuring the crowd within again: A pre-registered replication study. *Frontiers in Psychology*, 5, 786. doi:10.3389/fpsyg.2014.00786. verified
- [@trouche2014arguments] Trouche, E., Sander, E., & Mercier, H. (2014). Arguments, more than confidence, explain the good performance of reasoning groups. *Journal of Experimental Psychology: General*, 143(5), 1958-1971. doi:10.1037/a0037099. verified
- [@trouche2016selective] Trouche, E., Johansson, P., Hall, L., & Mercier, H. (2016). The selective laziness of reasoning. *Cognitive Science*, 40(8), 2122-2136. doi:10.1111/cogs.12303. verified (published online 2015)
- [@vandolder2018wisdom] van Dolder, D., & van den Assem, M. J. (2018). The wisdom of the inner crowd in three large natural experiments. *Nature Human Behaviour*, 2(1), 21-26. doi:10.1038/s41562-017-0247-6. verified (abstract checked; published online 2017)
- [@wang2024rethinking] Wang, Q., Wang, Z., Su, Y., Tong, H., & Song, Y. (2024). Rethinking the bounds of LLM reasoning: Are multi-agent discussions the key? *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 6106-6131. doi:10.18653/v1/2024.acl-long.331. verified
- [@wood1994minority] Wood, W., Lundgren, S., Ouellette, J. A., Busceme, S., & Blackstone, T. (1994). Minority influence: A meta-analytic review of social influence processes. *Psychological Bulletin*, 115(3), 323-345. doi:10.1037/0033-2909.115.3.323. verified
- [@woolley2010evidence] Woolley, A. W., Chabris, C. F., Pentland, A., Hashmi, N., & Malone, T. W. (2010). Evidence for a collective intelligence factor in the performance of human groups. *Science*, 330(6004), 686-688. doi:10.1126/science.1193147. verified

Seed audit: all 24 seeds were found. Corrections: Laughlin, Hatch, Silver & Boh (2006)
has the subtitle "Effects of group size"; Trouche, Johansson, Hall & Mercier is
Cognitive Science 40 (2016), first online 2015; Lu, Yuan & McLeod is PSPR 16 (2012),
first online 2011; Credé & Howardson's title is "The structure of group task
performance: A second look at 'collective intelligence': Comment on Woolley et al.
(2010)"; Du et al. was published at ICML 2024. No seed was dropped.
