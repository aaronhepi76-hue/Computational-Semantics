---
id: "30"
slug: individual_and_community_epistemology
title: "Individual and community in theories of knowledge: social epistemology, philosophy of science and formal models on what a single inquirer can and cannot establish"
cluster: F
status: verified
created: 2026-12-10
method: LLM-assisted literature search; see workflows/
tools: [web search, Crossref, OpenAlex, public-domain full texts (Project Gutenberg, Wikisource)]
queries: ["Popper Open Society chapter 23 Robinson Crusoe objectivity", "Peirce fixation of belief social impulse community", "Peirce how to make our ideas clear fated to be agreed", "Mill On Liberty chapter 2 liberty of contradicting", "Locke Essay men must think and know for themselves", "Longino critical contextual empiricism four norms", "Solomon Social Empiricism decision vectors dissent", "Goldman veritism Knowledge in a Social World", "Goldman experts which ones should you trust", "Kitcher division of cognitive labor", "Strevens priority rule", "Heesen reward structure reproducibility", "Hardwig epistemic dependence trust", "Coady testimony reductive approach Hume", "Burge content preservation acceptance principle", "Fricker testimony and epistemic autonomy", "Lackey learning from words dualism transmission", "Zagzebski epistemic authority preemption review", "Jager epistemic authority preemptive reasons", "Foley intellectual trust in oneself and others review", "Dellsen epistemic value of expert autonomy", "Zollman communication structure epistemic communities", "Zollman transient diversity", "Rosenstock Bruner O'Connor less really more", "Frey Seselja robustness idealizations agent-based models", "Mason Watts collaborative learning in networks", "Mayo-Wilson Zollman Danks independence thesis", "Weisberg Muldoon epistemic landscapes", "Alexander Himmelreich Thompson epistemic landscapes optimal search", "Thoma epistemic division of labor revisited", "Hong Page diverse problem solvers", "Thompson does diversity trump ability", "Singer diversity not randomness", "Grim Singer diversity ability expertise", "List Goodin generalizing Condorcet jury theorem", "Ladha correlated votes", "Dietrich Spiekermann defensible premises", "List Pettit aggregating sets of judgments impossibility", "Gilbert modelling collective belief", "Bird social knowing", "Lackey epistemology of groups group knowledge", "Christensen disagreement good news", "Kelly epistemic significance of disagreement", "De Cruz De Smedt Homo floresiensis disagreement", "Fricker epistemic injustice", "Nguyen echo chambers epistemic bubbles", "O'Connor Weatherall scientific polarization"]
related_topics: ["28", "29", "31", "24", "26", "22", "23"]
---

# Individual and community in theories of knowledge: social epistemology, philosophy of science and formal models on what a single inquirer can and cannot establish

## Scope

This note covers philosophical and formal work on the parts played by a single inquirer
and by a community in reaching and warranting true beliefs: (a) positions that place
objectivity or warrant in criticism among several people; (b) the individualist
tradition and present-day defences of intellectual autonomy; (c) testimony, epistemic
dependence and the novice's problem of choosing between experts; (d) formal models of
the division of cognitive labour and of communication in scientific communities, with
their robustness checks; (e) aggregation and jury theorems; (f) group belief, group
knowledge and group agency; (g) peer disagreement, the community value of dissent,
and social conditions that damage individual judgement.

It leaves to other notes: controlled experiments comparing individuals, interacting
groups and statistical crowds (note 28); historical, sociological and bibliometric
evidence on individual investigators and scientific communities, including simultaneous
discovery, resistance to discovery, replication and peer review (note 29); claims that
reasoning is social in origin or constitution, and the argumentative theory of
reasoning (note 31; the argumentative theory's experimental record is in note 28);
problem formulation and theory revision (note 24); formalisation of philosophical
claims (note 26).

Conventions (cluster F). `[Marr:C]` marks a claim about what a process of inquiry is
for, what problem it solves, or what makes its result correct; `[Marr:A]` a claim about
procedures, strategies or formats of interaction; `[Marr:I]` physical or neural
realisation (no finding here is at that level). Claims about a group, community or
institution rather than an individual are flagged "(group-level)". Evidence tags:
`[Evidence:theoretical]` philosophical argument; `[Evidence:formal]` theorem;
`[Evidence:computational]` simulation or agent-based model; `[Evidence:behavioural]`
experiment on people; `[Evidence:review]`. Historical case studies are named as such in
the text.

**Modelling assumption (charter §4.1).** Several network models below (Zollman;
Rosenstock et al.; Frey & Šešelja; O'Connor & Weatherall) give their agents a
probabilistic belief-updating rule over the outcomes of a two-armed bandit; the jury
theorems treat each voter's correctness as a probability. This note reports only the
structural result — what network density, incentive or independence structure does to
a community's chance of ending at the true answer — and treats the updating rule as a
modelling assumption, not as an account of how anyone reasons.

## Key findings

### A. Objectivity located in criticism among several people (key question 1)

1. Peirce argued that of four methods of fixing belief (tenacity, authority, a priori,
   science), tenacity "will be unable to hold its ground in practice" because "the
   social impulse is against it": meeting others who think differently shakes one's
   confidence, so "the problem becomes how to fix belief, not in the individual merely,
   but in the community"; only the method of science, which appeals to an "external
   permanency" upon which "our thinking has no effect", is fitted so that "the ultimate
   conclusion of every man shall be the same" (section V). [Marr:C]
   [Evidence:theoretical] [@peirce1877fixation]
2. Peirce then defined truth by the convergence of a community of inquirers: different
   minds "may set out with the most antagonistic views, but the progress of
   investigation carries them by a force outside of themselves to one and the same
   conclusion"; "the opinion which is fated to be ultimately agreed to by all who
   investigate, is what we mean by the truth". The thesis makes the community the
   bearer of the end-point of inquiry; it does not say any particular step requires
   more than one inquirer. [Marr:C] [Evidence:theoretical] [@peirce1878how]
3. Mill (chapter 2 of *On Liberty*) made a person's warrant depend on exposure to
   contradiction: "Complete liberty of contradicting and disproving our opinion, is the
   very condition which justifies us in assuming its truth for purposes of action" [corrected by verifier: the qualifier "for purposes of action" restored]; a human being "is capable
   of rectifying his mistakes, by discussion and experience"; "He who knows only his
   own side of the case, knows little of that"; unchallenged truths become "dead
   dogma"; and conflicting doctrines often "share the truth between them". The argument
   gives the individual a role (weighing objections) but makes freedom for objectors a
   condition of justified confidence in acting on an opinion. Its empirical premise — that open
   discussion moves people towards truth — is tested by the group experiments in note
   28 (group polarisation; argument exchange). [Marr:C/A] [Evidence:theoretical]
   [@mill1859liberty]
4. Popper (*The Open Society and Its Enemies*, vol. 2, chapter 23, "The sociology of
   knowledge") argued that scientific objectivity is not a product of the individual
   scientist's impartiality but of the social or public character of scientific method,
   and illustrated it with a Robinson Crusoe who builds laboratories and observatories
   and writes papers whose systems "actually coincide with the results accepted at
   present by our own scientists": his "Crusonian science" is still "revealed" science
   because "there is nobody but himself to check his results; nobody but himself to
   correct those prejudices which are the unavoidable consequence of his peculiar mental
   history", nobody to help him get rid of a "strange blindness" about the possibilities
   of his results, and no occasion to acquire standards of clear communication by
   explaining his work to someone who has not done it (1945, pp. 207-208). Objectivity
   "can be described as the inter-subjectivity of scientific method" and results from
   "the co-operation of many scientists"; the individual's impartiality is "not the
   source but rather the result of this socially or institutionally organized
   objectivity". (The phrase "friendly-hostile co-operation" belongs to later revised
   editions, not the 1945 text.) What the isolated inquirer lacks on this view is
   (i) independent checking of results, (ii) correction of unrecognised prejudice and
   blind spots, and (iii) the discipline of communicating to others. Popper's own wording
   ("nobody but himself") grants that Crusoe checks his own results; the claim is that
   self-checking is limited by blind spots, not absent, a reading Jarvie also stresses.
   [corrected by verifier: quotations checked against the 1945 Routledge text; the
   phrase "interpersonal mutual checking" is not Popper's and was removed]
   [Marr:C/A] [Evidence:theoretical] [@popper1945open]
5. Longino's critical contextual empiricism starts from underdetermination: evidential
   relevance depends on background assumptions, and only criticism from people with
   other assumptions can expose idiosyncratic ones. A community's knowledge is
   objective to the degree it meets four norms — recognised venues for criticism,
   uptake of criticism, publicly recognised standards, and tempered equality of
   intellectual authority (1990, chapter 4 "Values and objectivity"; restated in 2002,
   chapter 6 "Socializing knowledge"). In 2002 (chapters 1 and 4) she argues against the
   "rational–social dichotomy": observation and reasoning are themselves social
   processes, so there is no individual rationality that social factors merely help or
   hinder. Objectivity here is a property of a community's practices (group-level),
   and comes in degrees. [Marr:C/A] [Evidence:theoretical]
   [@longino1990science; @longino2002fate]
6. Solomon's *Social Empiricism* also places normativity in the community but not in
   critical deliberation. Individual belief is moved by "decision vectors" (salience,
   availability, ideology, motivation) whether or not they bear on truth (chapter
   "Decision vectors"); a community is doing well when research effort is distributed in
   proportion to the "empirical successes" of rival theories, and individual biases can
   serve that distribution by keeping neglected data in view (chapters "Empirical
   success", "Dissent", "Social empiricism"). Dissent is the normal state of a healthy
   field, not a failure. This denies that the individual's unbiased reasoning is what
   makes science work, and equally denies Longino's claim that structured criticism is
   what does it. [Marr:C/A] [Evidence:theoretical] [@solomon2001social]
7. Against the claim that social procedures are constitutive of warrant, Goldman's
   veritism evaluates social practices instrumentally: true belief has fundamental
   value, and a practice (testimony, argumentation, the organisation of science, law,
   education) is good to the degree it raises the community's degree of true belief
   ("V-value") (chapter 3 "The framework"), a standard he defends against "consensus
   consequentialism" and "pure proceduralism" and against social-constructivist
   "veriphobia" (chapter 1, "Epistemology and postmodern resistance"). On this view
   criticism among people matters as a means; it follows (an inference from veritism, not
   a claim Goldman states in these terms) that a lone inquirer whose methods were as
   truth-conducive would lose nothing in veritistic value. [corrected by verifier]
   [Marr:C] [Evidence:theoretical] [@goldman1999knowledge]

### B. The individualist tradition and intellectual autonomy (key question 2)

8. Locke states the individualist ideal directly (*Essay*, Book I, chapter 4, §24 "Men
   must think and know for themselves" in the Project Gutenberg text; numbered §23 in
   some editions): "we may as rationally hope to see with other men's eyes, as to know by
   other men's understandings"; "the floating of other men's opinions in our brains,
   makes us not one jot the more knowing, though they happen to be true"; what was
   science in them "is in us but opiniatrety". Knowledge on this view requires that the
   knower grasp the grounds herself; true belief on another's say-so is not knowledge.
   [Marr:C] [Evidence:theoretical] [@locke1690essay]
9. Elizabeth Fricker argues that the ideal of the fully autonomous knower who trusts no
   one else's word describes "an irrational dogmatist"; it is epistemically apt to
   defer to someone better placed on a topic, and one keeps responsibility for one's
   beliefs "by being discriminating in whom we trust". What the individual retains is
   the judgement of whom to trust and when. Her earlier local reductionism ("Against
   gullibility", 1994, not cited here) requires the hearer to monitor the speaker for
   signs of untrustworthiness. [Marr:C/A] [Evidence:theoretical] [@fricker2006testimony]
10. Foley grounds trust in others on self-trust: one cannot coherently trust one's own
    faculties while refusing all trust to others whose faculties and intellectual
    formation are similar, so "epistemic egotism" and "epistemic egoism" are incoherent
    and a modest universal presumption of trust in others follows (chapter 4,
    "Self-trust and the authority of others"). The individual retains first-person
    authority: the presumption in favour of others is defeated when their opinions
    conflict with one's own considered views. [Marr:C] [Evidence:theoretical]
    [@foley2001intellectual]
11. Zagzebski extends this "consistency argument" — the general trust I have in myself
    commits me to a presumption in favour of the belief of any other person (chapter 3,
    "Epistemic trust in others", pp. 55, 69) — into a theory of epistemic authority
    modelled on Raz: an authority's belief is a pre-emptive reason that *replaces* my
    other reasons relevant to p, and it is justified when I conscientiously judge that I
    am more likely to form a belief that survives my conscientious self-reflection by
    believing what the authority believes (chapter 5, "Trust and epistemic authority",
    pp. 107-111). Autonomy, on her account (chapter 11, "Autonomy"), is exercised in
    conscientious self-reflection, including the reflective judgement to defer.
    [corrected by verifier: chapter numbers corrected from the Oxford chapter list and
    the Notre Dame Philosophical Reviews page references] [Marr:C]
    [Evidence:theoretical] [@zagzebski2012epistemic]
12. Dellsén defends a restricted Enlightenment ideal: autonomy is the appropriate ideal
    for experts within their field (an expert should accept a claim on the evidence she
    has assessed, not on colleagues' say-so), because expert autonomy makes the experts'
    joint testimony more reliable — agreement among autonomous experts is better
    evidence — which benefits laypeople and experts in other fields. Autonomy here is
    valued for what it does for the community's testimony (group-level benefit of an
    individual norm). [Marr:C] [Evidence:theoretical] [@dellsen2020epistemic]

### C. Testimony, epistemic dependence and choosing between experts (key question 3)

13. Hardwig argued that in modern science and in everyday life the rational layperson
    often cannot assess the evidence and should defer; that experts themselves depend on
    other experts for parts of their own results (his examples are multi-author
    experimental papers in which no author can vouch for every part); and that
    therefore either knowledge can be held by people who lack the evidence, or the
    community rather than any individual is the knower (1985). In 1991 he concluded
    that such knowledge rests on trust in the competence and moral character of others,
    so that the ethics of researchers is part of the epistemology of science.
    [Marr:C] [Evidence:theoretical] [@hardwig1985epistemic; @hardwig1991role]
14. Coady's anti-reductionism: Hume's reductive approach — trust in testimony is
    justified by one's own observations of its reliability — fails because (1) the
    "observation" in question is already communal and testimony-laden, (2) where it is
    restricted to one person's observations, the task of checking the extent of our
    reliance is "impossibly difficult", and (3) the language in which the reductive
    project is framed presupposes the broad reliability of testimony (chapter 4). The
    dependence of an individual on testimony therefore cannot be discharged by checking
    it oneself. [Marr:C] [Evidence:theoretical] [@coady1992testimony]
15. Burge's non-reductionism: a person is entitled, a priori and defeasibly, to accept
    what is presented as true and intelligible to her unless there are stronger reasons
    not to (the "Acceptance Principle"), and testimony preserves content and warrant
    from the source as memory preserves them across time. [Marr:C]
    [Evidence:theoretical] [@burge1993content]
16. Lackey rejects both camps and the "transmission" model: in her Creationist Teacher
    case a teacher who does not believe evolutionary theory reliably teaches it, and
    the students come to know what the teacher does not, so testimony can *generate*
    knowledge (chapters 2–3). Her dualism requires both a reliable statement by the
    speaker and positive reasons on the hearer's side; neither reductionism (too
    demanding, e.g. strangers giving directions) nor non-reductionism (too permissive,
    e.g. a found notebook in an alien script) succeeds alone (chapters 5–6). [Marr:C]
    [Evidence:theoretical] [@lackey2008learning]
17. Goldman's novice/2-expert problem: a layperson cannot assess the domain arguments,
    so must use indirect evidence — the experts' argumentative performance (dialectical
    superiority), agreement from other experts, appraisals by meta-experts (credentials),
    evidence of interests and biases, and past track records. He argues that numbers of
    agreeing experts count only when their agreement is not merely followership of a
    common source (conditional independence), and that track records can sometimes be
    checked by a novice when past predictions become observable. The single inquirer
    keeps an active but indirect role. [Marr:C/A] [Evidence:theoretical]
    [@goldman2001experts]

### D. Division of cognitive labour and communication structure (key question 4)

18. Kitcher's model (*Journal of Philosophy* 1990) asks how a community should distribute
    workers between rival research programmes and shows that if every scientist chose
    the programme with the best individual prospect of success, all would crowd onto
    one, while the community optimum often divides effort; scientists motivated by
    credit ("sullied" motives) will, because credit is shared among those on the
    successful programme, distribute themselves closer to the community optimum
    (group-level claim). Individual rationality (going where truth is likeliest) and
    community rationality (diversified effort) come apart. [Marr:C/A]
    [Evidence:formal] [@kitcher1990division]
19. Strevens explains the priority rule — the first discoverer gets all the credit — as
    an allocation device: in races where any success after the first adds little
    social benefit, rewarding priority alone leads scientists to choose programmes
    so as to yield an efficient allocation of effort (group-level). [Marr:C]
    [Evidence:formal] [@strevens2003role]
20. Heesen turns the reward model against the optimism: a rational-choice model shows
    that the priority-based reward structure gives scientists incentives to trade
    reproducibility for speed and impact, so under plausible conditions reproducibility
    problems are inevitable, and proposed remedies will not fully address them. This
    links to the replication evidence in note 29. [Marr:C/A] [Evidence:formal]
    [@heesen2018why]
21. Zollman's network model (scientists choose between two methods whose success rates
    are unknown, observe outcomes from their own trials and their network neighbours',
    and update) found that a community in a sparse network (a cycle) more often settled
    on the better method than one in a complete network, at the cost of speed: "in some
    contexts, a community of scientists is, as a whole, more reliable when its members
    are less aware of their colleagues' experimental results" [corrected by verifier:
    the qualifier "in some contexts" restored from the abstract], with "a robust tradeoff between
    the reliability of a community and the speed with which it reaches a correct
    conclusion" (group-level; the "Zollman effect"). [Marr:A] [Evidence:computational]
    [@zollman2007communication]
22. Zollman (2010) located the benefit in "transient diversity": rival methods must be
    kept in play long enough that a community does not abandon the better one after
    early bad luck, but not so long that it never converges. Two means produce it —
    limited communication and more extreme (stubborn) priors — and using both together
    makes diversity too stable and performance worse than either alone. Individually
    "irrational" stubbornness can be good for the group. [Marr:A] [Evidence:computational]
    [@zollman2010epistemic]
23. Mayo-Wilson, Zollman and Danks prove an "Independence Thesis": under four stated
    criteria of epistemic rationality for learning methods, there are methods rational
    for individuals that make the group irrational, and irrational individual methods
    that make the group rational, so that prescriptions for individual scientists and
    for communities are logically independent. [Marr:C] [Evidence:formal]
    [@mayowilson2011independence]
24. Robustness failure 1: Rosenstock, Bruner and O'Connor show that the benefit of
    decreased connectivity in Zollman's and Kummerfeld & Zollman's models is not robust
    across parameter values; it appears only in a small region where learning is
    especially hard (few agents, small difference between the methods, little data per
    round). Their robust conclusions are that network structure matters less when
    inquiry is easier, and that there are better ways to improve exploration than
    cutting communication. [Marr:A] [Evidence:computational]
    [@rosenstock2017epistemic]
25. Robustness failure 2: Frey and Šešelja rebuilt Zollman's 2010 model, changing
    idealisations about how theories' success is represented (dynamic rather than
    fixed), adding critical interaction and rational inertia; whether and how much
    connectedness affects efficiency turned out to be "a highly context-dependent
    matter", and they conclude that such simple models need extensive robustness
    analysis before their target phenomenon can be specified. [Marr:A]
    [Evidence:computational] [@frey2020robustness]
26. Experimental counter-evidence: Mason and Watts ran 256 web-based experiments in
    which groups of 16 people searched a complex payoff landscape while seeing
    neighbours' results through different networks. Collective exploration beat
    independent exploration, and — contrary to prior simulations favouring inefficient
    networks — efficient networks outperformed inefficient ones, which the authors
    trace to how network structure changed individuals' explore–exploit choices.
    Design: experiment; population: online participants; replication: single study
    (note 28 covers related wisdom-of-crowds network experiments). [Marr:A]
    [Evidence:behavioural] [@mason2012collaborative]
27. Weisberg and Muldoon's epistemic-landscape model compared lone scientists who ignore
    others, "followers" biased towards approaches already explored, and "mavericks" who
    avoid them: pure follower populations did worse than independent scientists, pure
    maverick populations did far better, and in mixed populations mavericks raised
    followers' productivity, favouring a division of labour (group-level). [Marr:A]
    [Evidence:computational] [@weisberg2009epistemic]
28. Robustness failure 3: Alexander, Himmelreich and Thompson identify errors in
    Weisberg and Muldoon's implementation and argue that a strategy deliberately seeking
    novelty need not be optimal, that no epistemic reason for diversifying strategies
    has been shown, and, generalising the landscape model, that one should be sceptical
    about the benefits of social learning in epistemically complex environments. Thoma
    traces the all-maverick result to implausible modelling choices and builds an
    alternative landscape model in which the benefit of dividing labour between
    explorers and exploiters does appear, "with one restriction". [Marr:A]
    [Evidence:computational] [@alexander2015epistemic; @thoma2015epistemic]
29. Hong and Page's "diversity trumps ability": in their framework of agents with
    different heuristics searching a fixed landscape, a team of randomly selected agents
    outperforms a team of the individually best-performing agents, because the best
    agents become similar as the pool grows (simulation plus a stated theorem). [Marr:A]
    [Evidence:formal; computational] [@hong2004groups]
30. Critique and response: Thompson argues that once errors are corrected Theorem 1 is
    "little more than a straightforward restatement of its hypotheses", that the
    winning "diverse" group wins because it contains a copy of every agent including
    the best one, that "diversity" is undefined in the theorem, and that the
    simulation is unrelated to the theorem; she reproduced the simulation. Singer
    defends the diversity interpretation, arguing that Thompson's argument fails and
    that the value of functional diversity requires clearer measures of diversity.
    Grim, Singer, Bramson, Holman and colleagues show that the result is sensitive to
    the randomness of the landscape and advise against broad readings.
    [Marr:A] [Evidence:formal; computational]
    [@thompson2014does; @singer2019diversity; @grim2019diversity]

### E. Aggregation and deliberation: conditions on individuals (key question 5)

31. Condorcet's jury theorem (here in List and Goodin's generalisation): if each voter
    is more likely than chance to be correct and voters are independent given the
    truth, majority (or, for k options, plurality) accuracy rises towards certainty as
    the group grows. The theorem is a result about a group built from individuals that
    each meet a competence condition; it does not need any individual to be very good.
    [Marr:C] [Evidence:formal] [@list2001epistemic]
32. When independence fails: Ladha generalises the theorem to correlated votes, showing
    it can still hold when average correlation is low enough, and reads this as an
    argument for free speech (diverse information lowers correlation). Dietrich and
    Spiekermann argue that independence is "notoriously violated" (voters share
    evidence and opinion leaders) and prove a jury theorem under defensible premises:
    "large crowds are fallible but better than small groups", with accuracy capped by
    the quality of the shared evidence — which, they note, restores a role for
    deliberation and education. When competence falls below one half (systematically
    misleading shared evidence), larger groups become more surely wrong. [Marr:C]
    [Evidence:formal] [@ladha1992condorcet; @dietrich2013epistemic]
33. Goldman applies the same structure to testimony: two experts who agree because one
    copies the other add nothing over one (finding 17). The experimental record on how
    social influence destroys independence in real crowds is in note 28. [Marr:C]
    [Evidence:theoretical] [@goldman2001experts]
34. Deliberation over connected propositions: List and Pettit's impossibility theorem
    shows that no aggregation function can always produce consistent and complete group
    judgements on logically connected propositions while satisfying universal domain,
    anonymity and systematicity; the "discursive dilemma" is the case where majority
    votes on premises and on the conclusion yield an inconsistent group view.
    [Marr:A] [Evidence:formal] [@list2002aggregating]

### F. Group belief, group knowledge and group reasoning (key question 6)

35. Gilbert's non-summative account: a group believes p when its members have openly
    expressed willingness jointly to accept p as the group's view (later: are jointly
    committed to believe p "as a body"); this allows a group to believe something that
    no member personally believes (group-level). [Marr:C] [Evidence:theoretical]
    [@gilbert1987modelling]
36. List and Pettit argue that a group can be an agent with its own attitudes: because
    of the discursive dilemma, a coherent group must sometimes adopt (by a
    premise-based procedure) a conclusion that a majority of members reject, so the
    group's attitudes are not a function of members' attitudes on the same proposition,
    though they supervene on members' attitudes overall. A group so organised can
    "reason" — maintain consistency across judgements — in a way the majority of its
    members, taken proposition by proposition, does not (chapters 2–4; chapter 4 is
    "The epistemic desideratum") [corrected by verifier: chapter numbers checked against
    the Oxford chapter list]. [Marr:A] [Evidence:formal; theoretical]
    [@list2011group]
37. Bird argues for a "social sense" of scientific knowledge: knowledge held by science
    as a whole is a functional analogue of individual knowing, realised in structures
    such as journals and libraries, and need not be known by any individual — for
    instance a published result that no living person recalls. [Marr:C]
    [Evidence:theoretical] [@bird2010social]
38. Lackey rejects both inflationary (joint acceptance) and deflationary (summative)
    views: joint acceptance cannot explain how groups lie or bullshit, and group
    belief cannot be fixed by processes under members' voluntary control; her Group
    Agent Account makes group belief depend partly on members' beliefs and partly on
    relations among the bases of those beliefs (chapter 1, "Group belief"; justified group
    belief is chapter 2). She argues that "social
    knowledge" (Bird's sense) and "collective knowledge" aggregated without
    communication "sever the crucial connection between knowledge and action" and are
    not group knowledge "in any robust sense" (chapter 3, "Group knowledge") [corrected
    by verifier: chapter numbers checked against the Oxford chapter list]. [Marr:C]
    [Evidence:theoretical] [@lackey2021epistemology]

### G. Disagreement, dissent, and social damage to individual judgement (key question 7)

39. Conciliationism: Christensen argues that when people with roughly the same evidence
    who seem as likely to respond to it correctly disagree, that disagreement "often
    requires one to be much less confident in one's opinions"; he calls this the "good
    news" because disagreement is a resource for correcting oneself. [Marr:C]
    [Evidence:theoretical] [@christensen2007epistemology]
40. Steadfastness: Kelly argues that disagreement among peers "does not have the kind of
    significance that has often been claimed for it" — the person who has in fact
    evaluated the shared evidence correctly need not give way — while allowing that
    disagreement has some significance, which he sets out. [Marr:C]
    [Evidence:theoretical] [@kelly2005epistemic]
41. Community value of dissent, as distinct from individual rationality: Zollman's
    transient diversity (finding 22), Kitcher's distribution argument (finding 18) and
    Solomon (finding 6) all imply that a community can benefit from members who do not
    conciliate. De Cruz and De Smedt argue from the case history of the dispute over
    the taxonomic status of *Homo floresiensis* that peer disagreement in science helped
    researchers generate new evidence, re-evaluate old evidence and counter confirmation
    bias. Mill's "dead dogma" argument (finding 3) makes the same point for belief in
    general. [Marr:C/A] [Evidence:theoretical; historical case study]
    [@decruz2013value]
42. Testimonial injustice: Fricker argues that when identity prejudice leads a hearer to
    give a speaker less credibility than she deserves, the speaker is wronged in her
    capacity as a knower and the hearer loses knowledge; hermeneutical injustice arises
    when a group lacks shared concepts to make sense of some experience. The remedy is
    an individual virtue (testimonial justice) that corrects for prejudice in one's
    credibility judgements (chapters 1, 4; chapter 7 on hermeneutical injustice).
    [Marr:C/A] [Evidence:theoretical] [@fricker2007epistemic]
43. Nguyen distinguishes an epistemic bubble (other voices left out, perhaps
    accidentally) from an echo chamber (other voices actively discredited, so members
    "systematically distrust all outside sources"). Exposure to contrary evidence can
    burst a bubble but may reinforce an echo chamber; inside one, an agent "may act with
    epistemic virtue, but social context will pervert those actions". Individual
    virtue is thus not sufficient under some social structures. [Marr:C/A]
    [Evidence:theoretical] [@nguyen2020echo]
44. O'Connor and Weatherall's network model: when agents discount evidence from those
    whose beliefs differ from their own, a community of truth-seeking agents can settle
    into stable polarisation, and the accuracy of the community's beliefs is typically
    worse; they use the chronic Lyme disease dispute as an illustrative case
    (group-level; updating rule is a modelling assumption). [Marr:A]
    [Evidence:computational] [@oconnor2018scientific]
45. The disagreement literature also bears on autonomy: Jäger argues that Zagzebski's
    pre-emption thesis (a "Hobbesian approach") yields problematic results, especially
    when agent and authority already share a belief or a graded attitude, and proposes a
    "Socratic" alternative on which authorities not only motivate us to adopt their
    beliefs but also supply higher-order reasons for re-assigning our own considerations
    their proper place, fostering our understanding of the topic, instead of
    replacing our reasons wholesale. The individual keeps the work of understanding.
    [corrected by verifier] [Marr:C]
    [Evidence:theoretical] [@jager2016epistemic]

### Synthesis by key question

- **Q1.** The strongest "community-constitutive" positions are Popper's (objectivity as
  a product of public, institutionalised criticism), Longino's (objectivity as a degree
  property of a community meeting four norms) and Peirce's (truth as the end-point of a
  community's inquiry). What the isolated inquirer lacks: independent checking,
  correction of unrecognised prejudice, exposure to rival background assumptions, and
  (Peirce, Mill) the pressure of disagreement. The objections: Jarvie's reading leaves
  the lone inquirer self-critical; Goldman treats social procedures as means to true
  belief whose value is fixed by their reliability; Solomon denies that critical
  deliberation is what does the work.
- **Q2.** Today's defenders of autonomy (E. Fricker, Foley, Zagzebski, Dellsén, Jäger)
  agree that total self-reliance is irrational; the individual keeps the choice of whom
  to trust, the reflective endorsement of trust (Foley, Zagzebski), understanding
  (Jäger), responsibility for belief (E. Fricker), and, for experts, autonomy as a
  norm that improves the community's testimony (Dellsén).
- **Q3.** Coady and Hardwig argue that the dependence cannot be discharged by personal
  checking; reductionists reply that it can be checked locally, case by case (E.
  Fricker), and Lackey shows the hearer must contribute positive reasons. Goldman lays
  out what a novice can still assess.
- **Q4.** The formal results that "less communication" or "diversity" helps a community
  are real theorems or simulations under their assumptions, but each has a published
  robustness failure or critique (Rosenstock et al.; Frey & Šešelja; Mason & Watts'
  experiment; Alexander et al.; Thompson; Grim et al.). The most robust result is the
  Independence Thesis: individual and group rationality can come apart.
- **Q5.** Aggregation helps only when individuals are better than chance and not merely
  copying one another; with shared evidence the gain is bounded, and with
  systematically misleading shared evidence it reverses.
- **Q6.** Non-summative group belief (Gilbert) and group agency (List & Pettit) are
  defended; group knowledge independent of all members (Bird) is contested (Lackey).
- **Q7.** No consensus on conciliationism versus steadfastness for the individual; there
  is broad agreement that dissent has value for the community distinct from its
  rationality for the dissenter, and that social structures (prejudice, echo
  chambers, trust-based polarisation) can corrupt the judgement of individually
  virtuous agents.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about the individual reasoner | Marr | Status |
|-----|----------|----------------------|--------------|--------|---------------------------------------------|------|--------|
| popper1945open | Philosophical argument (thought experiment: Robinson Crusoe scientist) | — | Remove all other checkers | Objectivity said to be lost | Lone inquirer lacks independent checking and correction of unseen prejudice; self-criticism remains but is limited | C/A | contested |
| longino1990science | Philosophical argument (critical contextual empiricism) | Scientific communities | — | Four norms of objectivity | Individual reasoning cannot expose its own background assumptions; objectivity is a community property | C/A | contested |
| goldman1999knowledge | Philosophical argument (veritism) | — | — | Social practices valued by truth-conduciveness | Social procedures are means; the individual could in principle do as well with equally reliable methods | C | contested |
| coady1992testimony | Philosophical argument (anti-reductionism) | — | — | Reductive justification of testimony fails | No individual can check personally the testimony she depends on | C | contested |
| lackey2008learning | Philosophical argument with cases (Creationist Teacher) | — | Speaker lacks belief | Hearer still gains knowledge | Testimony can generate knowledge; hearer must bring positive reasons | C | contested |
| kitcher1990division | Formal model of allocation of effort | Idealised scientists | Truth-seeking vs credit-seeking motives | Credit-seekers approach community optimum | Individually best choice is not best for community | C/A | contested |
| zollman2007communication | Simulation (bandit network model) | Idealised agents | Network density | Sparse networks more reliable, slower | Less exposure to others' results can help group accuracy | A | failed robustness (rosenstock2017epistemic; frey2020robustness) |
| mason2012collaborative | Online experiment, 256 sessions, groups of 16 | Adult web participants | Network topology | Efficient networks outperform inefficient | Seeing others' results improved collective search; no Zollman-type benefit | A | single study |
| mayowilson2011independence | Theorems | Idealised learning methods | Individual vs group rationality criteria | Independence Thesis proved | Rational individuals can form irrational groups and vice versa | C | replicated (proof; not contested in sources seen) |
| weisberg2009epistemic | Simulation (epistemic landscape) | Idealised agents | Follower / maverick mix | Mavericks best; mixed populations help | Individual search strategy's value depends on others' strategies | A | contested (alexander2015epistemic; thoma2015epistemic) |
| hong2004groups | Theorem + simulation | Idealised heuristic agents | Random vs best-performing teams | Random team outperforms best team | Group performance may not track individual ability | A | contested (thompson2014does; singer2019diversity; grim2019diversity) |
| dietrich2013epistemic | Theorem | Voters with shared evidence | Relax independence | Large crowds fallible, better than small | Group gain is bounded by the quality of individuals' shared evidence | C | single study (formal) |
| list2002aggregating | Impossibility theorem | Judgement aggregation | Connected propositions | No rule meets all conditions | Group "reasoning" can differ from members' proposition-wise majorities | A | replicated (theorem generalised in later work) |
| lackey2021epistemology | Philosophical argument | Groups | — | Joint acceptance and social knowledge rejected | Group belief and knowledge partly constituted by individual members' beliefs | C | contested |
| oconnor2018scientific | Simulation (network model with mistrust) | Idealised agents | Discount evidence from dissimilar believers | Stable polarisation, lower accuracy | Individually reasonable trust policy can damage community accuracy | A | single study |

## Challenges and responses

Each main claim is listed with the strongest challenge, then the response where one is
published.

- **Popper: the lone inquirer cannot be objective.** *Challenge:* an individual can
  criticise her own work and test her conjectures against nature; Jarvie's reading of
  chapter 23 grants Crusoe self-criticism and makes the deficit one of degree (blind
  spots). Goldman's veritism treats criticism by others as one means among others.
  *Response:* Popper's point is that unknown prejudices cannot be targeted by the person
  who has them; Longino adds the underdetermination argument that background assumptions
  are invisible from inside one perspective [@popper1945open; @longino1990science;
  @goldman1999knowledge].
- **Longino: objectivity is constituted by community norms.** *Challenge:* Goldman and
  Kitcher evaluate social arrangements by their contribution to truth, which makes the
  norms instrumental; Solomon argues that productive science proceeds through biased
  individuals and dissent rather than idealised critical deliberation. *Response:*
  Longino (2002) argues that the rational–social dichotomy presupposed by the
  instrumental view is untenable [@longino2002fate; @solomon2001social;
  @goldman1999knowledge; @kitcher1990division].
- **Individualism (Locke): knowledge requires grasping the grounds oneself.**
  *Challenge:* Hardwig and Coady argue that no person can personally check more than a
  fraction of what she rationally believes, so Locke's ideal would make almost all
  knowledge impossible; E. Fricker calls the fully autonomous knower an irrational
  dogmatist. *Response:* modern autonomists relocate the individual's role to choosing
  whom to trust (E. Fricker), reflective endorsement (Foley, Zagzebski), understanding
  (Jäger), or expert-level autonomy (Dellsén) [@locke1690essay; @hardwig1985epistemic;
  @coady1992testimony; @fricker2006testimony; @dellsen2020epistemic].
- **Anti-reductionism: dependence cannot be discharged.** *Challenge:* local
  reductionism (E. Fricker) says the hearer can monitor the speaker on each occasion;
  Lackey's alien-notebook case shows non-reductionism licenses gullibility. *Response:*
  Lackey's dualism requires something from both speaker and hearer; the infant/child
  objection presses reductionists [@lackey2008learning; @burge1993content].
- **Zagzebski: authority pre-empts one's own reasons.** *Challenge:* Jäger's
  same-belief cases; reviewers have questioned whether self-trust commits one to trust
  in others. *Response:* not found in the sources seen [@jager2016epistemic;
  @zagzebski2012epistemic].
- **Zollman effect: less communication helps.** *Challenge:* Rosenstock et al. show
  the effect occupies a small parameter region; Frey and Šešelja show it is
  context-dependent under different idealisations; Mason and Watts found the opposite in
  human groups. *Response:* the robust residue — that more communication can speed
  premature convergence when inquiry is hard, and that transient diversity matters — is
  defended by Zollman (2010) and accepted by Rosenstock et al.
  [@zollman2010epistemic; @rosenstock2017epistemic; @frey2020robustness;
  @mason2012collaborative].
- **Weisberg & Muldoon: mavericks and division of labour.** *Challenge:* Alexander et
  al. find implementation errors and argue social learning can hurt in complex
  landscapes. *Response:* Thoma's alternative model recovers a restricted benefit
  of division of labour [@weisberg2009epistemic; @alexander2015epistemic;
  @thoma2015epistemic].
- **Hong & Page: diversity trumps ability.** *Challenge:* Thompson (theorem near-trivial;
  randomness and inclusion of the best agent do the work); Grim et al. (sensitivity to
  landscape). *Response:* Singer defends the diversity reading
  [@hong2004groups; @thompson2014does; @singer2019diversity; @grim2019diversity].
- **Kitcher/Strevens: credit and priority produce good allocation.** *Challenge:*
  Heesen shows the same reward structure produces reproducibility failures; the
  allocation models assume idealised, uniform agents (Weisberg & Muldoon's complaint).
  *Response:* not found in the sources seen [@heesen2018why; @strevens2003role].
- **Jury theorems: crowds are wise.** *Challenge:* independence is violated in
  practice; with common evidence the asymptote is the shared evidence's reliability,
  and with below-chance competence majorities become surely wrong. *Response:*
  Ladha's and Dietrich & Spiekermann's theorems keep a weaker, bounded result
  [@ladha1992condorcet; @dietrich2013epistemic].
- **Group knowledge without individual knowers (Bird) and joint acceptance
  (Gilbert).** *Challenge:* Lackey: such "knowledge" cuts the link to action and would
  license abuses; joint acceptance cannot explain group lies. *Response:* not found in
  the sources seen [@bird2010social; @gilbert1987modelling; @lackey2021epistemology].
- **Conciliationism.** *Challenge:* Kelly's right-reasons asymmetry; the community
  argument that universal conciliation would kill productive dissent (De Cruz & De
  Smedt; Zollman). *Response:* Christensen's position concerns what the individual's
  evidence supports, which may diverge from what serves the community — exactly the
  gap the Independence Thesis formalises [@christensen2007epistemology;
  @kelly2005epistemic; @decruz2013value; @mayowilson2011independence].

## Internal debates

- **Constitutive vs instrumental role of the community.** Constitutive: Peirce, Popper,
  Longino, and in a different way Solomon. Instrumental: Goldman's veritism; Kitcher's
  external standard. [@peirce1878how; @popper1945open; @longino2002fate;
  @solomon2001social; @goldman1999knowledge; @kitcher1990division]
- **Critical deliberation vs aggregation of independent work.** Longino and Mill favour
  structured criticism; Solomon, the jury-theorem tradition and Goldman (on independent
  experts) favour aggregating independent outcomes; Dietrich & Spiekermann restore a
  role for deliberation through improving shared evidence.
  [@longino1990science; @mill1859liberty; @solomon2001social; @list2001epistemic;
  @dietrich2013epistemic]
- **Testimony.** Reductionism (Hume; E. Fricker's local version) vs anti-reductionism
  (Coady, Burge) vs Lackey's dualism; transmission vs generation of knowledge.
  [@coady1992testimony; @burge1993content; @fricker2006testimony; @lackey2008learning]
- **Autonomy and authority.** Pre-emption (Zagzebski) vs Socratic authority (Jäger) vs
  discriminating trust (E. Fricker) vs expert autonomy (Dellsén); self-trust as ground
  of trust in others (Foley, Zagzebski). [@zagzebski2012epistemic; @jager2016epistemic;
  @fricker2006testimony; @dellsen2020epistemic; @foley2001intellectual]
- **What formal models of inquiry can show.** Whether highly idealised agent-based
  models can support conclusions about real communities without extensive robustness
  analysis (Frey & Šešelja; Rosenstock et al.; Alexander et al.) or are useful as
  "how-possibly" demonstrations (Zollman; Weisberg & Muldoon). Thompson raises the
  further question of when a formal result has the content claimed for it.
  [@frey2020robustness; @rosenstock2017epistemic; @alexander2015epistemic;
  @zollman2007communication; @weisberg2009epistemic; @thompson2014does]
- **Group epistemology.** Joint acceptance (Gilbert) vs Group Agent Account (Lackey) vs
  functionalist social knowledge (Bird) vs group agency via premise-based aggregation
  (List & Pettit). [@gilbert1987modelling; @lackey2021epistemology; @bird2010social;
  @list2011group]
- **Peer disagreement.** Conciliationism (Christensen) vs steadfastness (Kelly), and
  whether the community value of dissent bears on individual rationality at all.
  [@christensen2007epistemology; @kelly2005epistemic; @decruz2013value]

## Open questions

- Does the Zollman effect occur in real scientific communities whose communication
  density can be measured, and under which difficulty conditions?
- In human-group experiments, does reduced connectivity ever improve accuracy on hard
  problems with misleading early evidence (the region where Rosenstock et al. find the
  effect)?
- Which of Longino's four norms, if any, predicts the rate at which a field corrects
  false published claims?
- Does the Hong–Page result survive with a definition of diversity independent of
  random selection, across landscape types?
- Can a non-summative account of group knowledge be given that keeps the link to action
  Lackey demands while allowing knowledge no member has?
- Is there a principled rule telling an individual when steadfastness, though
  individually less supported, is warranted by its value to the community?
- What, concretely, can a lone inquirer achieve with deliberate self-criticism methods
  (adversarial self-review, pre-registration) relative to outside criticism?

## What would settle it

- **Is objectivity constitutively social (Popper, Longino) or only instrumentally
  (Goldman)?** A conceptual test: a case in which a lone inquirer's procedure is
  demonstrably as reliable as community criticism; if veritists grant objectivity and
  Popper/Longino deny it, the dispute is about the concept, not the facts. An empirical
  proxy: compare error rates in single-author vs independently refereed and
  replicated work in the same field with matched difficulty (see note 29 for the
  existing evidence on peer review and replication).
- **Do individuals' blind spots require other people to detect?** Experiments in which
  people review their own versus others' reasoning with identical content (the
  selective-laziness paradigm in note 28) extended to expert scientists and to
  background-assumption errors rather than logic errors.
- **Zollman effect.** A pre-registered set of human-group experiments across a grid of
  problem difficulties (difference between options, noise, group size) and network
  densities; an observational study relating measured communication networks in
  fields to the time to abandon claims later shown false.
- **Division of labour models.** Calibrating landscape models against observed
  distributions of research effort and success (e.g. topic choice data) and reporting
  results across the full parameter range, as Rosenstock et al. and Frey & Šešelja
  did.
- **Diversity trumps ability.** A theorem with diversity defined independently of
  random selection and the best agent's membership, plus robustness across landscape
  smoothness; experiments with human problem-solving teams composed by measured
  heuristic diversity versus measured ability.
- **Jury theorems.** Field estimates of individual competence and of inter-voter
  correlation on questions with later-known answers, to check whether the premises of
  Dietrich & Spiekermann's theorem hold.
- **Testimony.** Developmental and adult evidence on whether hearers' acceptance is
  sensitive to defeaters without positive reasons (bears on reductionism vs
  non-reductionism; see note 31 for developmental work on selective trust).
- **Group knowledge.** A worked case in which treating a group as knowing p (without
  any member knowing p) gives better predictions of the group's action or better
  allocations of responsibility than any summative account.
- **Disagreement.** A formal model combining an individual's credence update rule with
  community outcomes, showing whether any single policy (conciliate, hold firm,
  split by role) is optimal for both; empirical comparison of fields with high and
  low rates of persistent dissent on later-resolved questions.
- **Echo chambers and polarisation.** Tests of whether exposure to contrary evidence
  reinforces belief in groups that discredit outside sources (Nguyen's prediction)
  but not in merely isolated groups.

## Sources

- [@alexander2015epistemic] Alexander, J. M., Himmelreich, J., & Thompson, C. (2015). Epistemic landscapes, optimal search, and the division of cognitive labor. *Philosophy of Science*, 82(3), 424-453. doi:10.1086/681766. verified (verifier: Crossref record matches authors, title, 82(3), 424-453; abstract matches finding 28)
- [@bird2010social] Bird, A. (2010). Social knowing: The social sense of 'scientific knowledge'. *Philosophical Perspectives*, 24(1), 23-56. doi:10.1111/j.1520-8583.2010.00184.x. verified (verifier: Crossref record matches, issue dated December 2010; thesis consistent with the description of "social knowledge" in Lackey 2021 chapter 3 abstract; text not seen)
- [@burge1993content] Burge, T. (1993). Content preservation. *The Philosophical Review*, 102(4), 457-488. doi:10.2307/2185680. verified (verifier: Crossref record matches; Acceptance Principle matches standard secondary accounts; text not seen)
- [@christensen2007epistemology] Christensen, D. (2007). Epistemology of disagreement: The good news. *The Philosophical Review*, 116(2), 187-217. doi:10.1215/00318108-2006-035. verified (verifier: Crossref record matches; abstract contains the quoted phrase)
- [@coady1992testimony] Coady, C. A. J. (1992). *Testimony: A Philosophical Study*. Oxford: Clarendon Press. doi:10.1093/0198235518.001.0001 (Oxford Scholarship Online, 1994). verified (verifier: Crossref record matches, online date 1994; chapter 4 'Testimony, Observation, and the Reductive Approach' abstract states the three objections in finding 14, including 'impossibly difficult')
- [@decruz2013value] De Cruz, H., & De Smedt, J. (2013). The value of epistemic disagreement in scientific practice. The case of *Homo floresiensis*. *Studies in History and Philosophy of Science Part A*, 44(2), 169-177. doi:10.1016/j.shpsa.2013.02.002. verified (verifier: Crossref record matches, issue dated June 2013; claims match the publisher highlights and PhilArchive record; text not seen)
- [@dellsen2020epistemic] Dellsén, F. (2020). The epistemic value of expert autonomy. *Philosophy and Phenomenological Research*, 100(2), 344-361 (first online 2018). doi:10.1111/phpr.12550. verified (verifier: Crossref record and abstract match the claim)
- [@dietrich2013epistemic] Dietrich, F., & Spiekermann, K. (2013). Epistemic democracy with defensible premises. *Economics and Philosophy*, 29(1), 87-120. doi:10.1017/S0266267113000096. verified (verifier: Crossref record and abstract match, including the quoted phrases and the role of deliberation and education; the claim about below-chance competence is a corollary within their framework, not quoted from the paper)
- [@foley2001intellectual] Foley, R. (2001). *Intellectual Trust in Oneself and Others*. Cambridge: Cambridge University Press. doi:10.1017/CBO9780511498923. verified (verifier: Crossref record matches; chapter 4 'Self-Trust and the Authority of Others', pp. 83-130, confirmed via Crossref chapter DOI; thesis from reviews; text not seen)
- [@fricker2006testimony] Fricker, E. (2006). Testimony and epistemic autonomy. In J. Lackey & E. Sosa (Eds.), *The Epistemology of Testimony* (pp. 225-250). Oxford: Clarendon Press. doi:10.1093/acprof:oso/9780199276011.003.0011. verified (verifier: Crossref record and chapter abstract match the claim, including 'irrational dogmatist' and 'discriminating in whom we trust')
- [@fricker2007epistemic] Fricker, M. (2007). *Epistemic Injustice: Power and the Ethics of Knowing*. Oxford: Oxford University Press. ISBN 9780198237907. doi:10.1093/acprof:oso/9780198237907.001.0001. verified (verifier: Crossref book record matches; DOI added (the book itself); chapter list via Crossref confirms chapter 1 "Testimonial Injustice", chapter 4 "The Virtue of Testimonial Justice" and chapter 7 "Hermeneutical Injustice"; chapter 4 abstract matches the virtue claim)
- [@frey2020robustness] Frey, D., & Šešelja, D. (2020). Robustness and idealizations in agent-based models of scientific interaction. *The British Journal for the Philosophy of Science*, 71(4), 1411-1437 (first online 2018). doi:10.1093/bjps/axy039. verified (verifier: Crossref and OpenAlex records match; abstract contains "a highly context-dependent matter" and the robustness-analysis conclusion)
- [@gilbert1987modelling] Gilbert, M. (1987). Modelling collective belief. *Synthese*, 73(1), 185-204. doi:10.1007/BF00485446. verified (verifier: Crossref record matches; joint-acceptance thesis consistent with the description of the joint acceptance account in Lackey 2021 chapter 1 abstract; text not seen)
- [@goldman1999knowledge] Goldman, A. I. (1999). *Knowledge in a Social World*. Oxford: Clarendon Press. doi:10.1093/0198238207.001.0001. verified (verifier: Crossref record matches; chapter abstracts read: chapter 3 'The Framework' defines V-value and rejects consensus consequentialism and pure proceduralism; chapter 1 responds to critics of truth-based epistemology; the lone-inquirer conclusion in finding 7 is flagged as an inference)
- [@goldman2001experts] Goldman, A. I. (2001). Experts: Which ones should you trust? *Philosophy and Phenomenological Research*, 63(1), 85-110. doi:10.1111/j.1933-1592.2001.tb00093.x. verified (verifier: Crossref record matches; the five sources of evidence (arguments, agreement of other experts, meta-expert appraisals, interests and biases, track records) and the non-independence point match standard summaries of the paper; text not seen)
- [@grim2019diversity] Grim, P., Singer, D. J., Bramson, A., Holman, B., McGeehan, S., & Berger, W. J. (2019). Diversity, ability, and expertise in epistemic communities. *Philosophy of Science*, 86(1), 98-123. doi:10.1086/701070. verified (verifier: Crossref record lists all six authors in this order; abstract matches finding 30)
- [@hardwig1985epistemic] Hardwig, J. (1985). Epistemic dependence. *The Journal of Philosophy*, 82(7), 335-349. doi:10.2307/2026523. verified (verifier: Crossref record matches; thesis matches standard secondary accounts; text not seen)
- [@hardwig1991role] Hardwig, J. (1991). The role of trust in knowledge. *The Journal of Philosophy*, 88(12), 693-708. doi:10.2307/2027007. verified (verifier: Crossref record matches; thesis matches standard secondary accounts; text not seen)
- [@heesen2018why] Heesen, R. (2018). Why the reward structure of science makes reproducibility problems inevitable. *The Journal of Philosophy*, 115(12), 661-674. doi:10.5840/jphil20181151239. verified (verifier: Crossref record and abstract match; rational-choice model giving sufficient conditions that plausibly apply widely)
- [@hong2004groups] Hong, L., & Page, S. E. (2004). Groups of diverse problem solvers can outperform groups of high-ability problem solvers. *Proceedings of the National Academy of Sciences*, 101(46), 16385-16389. doi:10.1073/pnas.0403723101. verified (verifier: Crossref record matches; abstract matches finding 29)
- [@jager2016epistemic] Jäger, C. (2016). Epistemic authority, preemptive reasons, and understanding. *Episteme*, 13(2), 167-185 (first online 2015). doi:10.1017/epi.2015.38. verified (verifier: Crossref record and abstract match; 'absurd' changed to the abstract's 'problematic' and the Socratic view restated in finding 45)
- [@kelly2005epistemic] Kelly, T. (2005). The epistemic significance of disagreement. In T. S. Gendler & J. Hawthorne (Eds.), *Oxford Studies in Epistemology*, Vol. 1 (pp. 167-196). Oxford: Oxford University Press. doi:10.1093/oso/9780199285891.003.0007. verified (verifier: Crossref chapter record matches, pp. 167-196; quoted sentence and the qualification that disagreement keeps some significance found in a copy of the introduction)
- [@kitcher1990division] Kitcher, P. (1990). The division of cognitive labor. *The Journal of Philosophy*, 87(1), 5-22. doi:10.2307/2026796. verified (verifier: Crossref record matches; formal-model design and thesis match standard secondary accounts (SEP); text not seen)
- [@lackey2008learning] Lackey, J. (2008). *Learning from Words: Testimony as a Source of Knowledge*. Oxford: Oxford University Press. ISBN 9780199219162. doi:10.1093/acprof:oso/9780199219162.001.0001. verified (verifier: Crossref record matches; DOI added; chapter titles 'Rejecting Transmission', 'A Defense of Learning from Words', 'A Critique of Reductionism and Non-Reductionism' and 'Dualism in the Epistemology of Testimony' match the chapters cited; text not seen)
- [@lackey2021epistemology] Lackey, J. (2021). *The Epistemology of Groups*. Oxford: Oxford University Press (Oxford Academic online 2020). doi:10.1093/oso/9780199656608.001.0001. verified (verifier: Crossref record matches (online December 2020; print 2021); chapter abstracts read; chapter numbers in finding 38 corrected: group belief is chapter 1, group knowledge chapter 3)
- [@ladha1992condorcet] Ladha, K. K. (1992). The Condorcet jury theorem, free speech, and correlated votes. *American Journal of Political Science*, 36(3), 617-634. doi:10.2307/2111584. verified (verifier: Crossref and OpenAlex records match, 36(3), first page 617; page range 617-634 from citing reference lists; abstract matches)
- [@list2001epistemic] List, C., & Goodin, R. E. (2001). Epistemic democracy: Generalizing the Condorcet jury theorem. *Journal of Political Philosophy*, 9(3), 277-306. doi:10.1111/1467-9760.00128. verified (verifier: Crossref record matches; plurality generalisation consistent with the title and opening text)
- [@list2002aggregating] List, C., & Pettit, P. (2002). Aggregating sets of judgments: An impossibility result. *Economics and Philosophy*, 18(1), 89-110. doi:10.1017/S0266267102001098. verified (verifier: Crossref record and abstract match; the listed conditions match the standard statement of the theorem; text not seen)
- [@list2011group] List, C., & Pettit, P. (2011). *Group Agency: The Possibility, Design, and Status of Corporate Agents*. Oxford: Oxford University Press. doi:10.1093/acprof:oso/9780199591565.001.0001. verified (verifier: Crossref monograph record matches; the DOI is the book itself; chapter list via Crossref chapter DOIs shows "The Epistemic Desideratum" is chapter 4 (pp. 81-103), corrected in finding 36; text not seen)
- [@locke1690essay] Locke, J. (1690). *An Essay Concerning Humane Understanding*. London: Printed by Eliz. Holt for Thomas Basset. Project Gutenberg eBook #10615 (Book I, chapter 4, §24 in that text). https://www.gutenberg.org/ebooks/10615. verified (verifier: Gutenberg text, title page dated MDCXC, read; §24 'Men must think and know for themselves' and the quotations found)
- [@longino1990science] Longino, H. E. (1990). *Science as Social Knowledge: Values and Objectivity in Scientific Inquiry*. Princeton, NJ: Princeton University Press. doi:10.1515/9780691209753. verified (verifier: Crossref record matches author, title, 1990, Princeton; the DOI is the De Gruyter digital edition of the book itself; chapter 4 'Values and Objectivity' confirmed from the table of contents; four norms confirmed from secondary sources; text not seen)
- [@longino2002fate] Longino, H. E. (2002). *The Fate of Knowledge*. Princeton, NJ: Princeton University Press. doi:10.1515/9780691187013. verified (verifier: Crossref record matches; the DOI is the digital edition of the book itself; chapter 1 'Introduction: The Rational-Social Dichotomy', chapter 4 'Disassembling the Rational-Social Dichotomy' and chapter 6 'Socializing Knowledge' confirmed from the table of contents; text not seen)
- [@mason2012collaborative] Mason, W., & Watts, D. J. (2012). Collaborative learning in networks. *Proceedings of the National Academy of Sciences*, 109(3), 764-769 (first online 2011). doi:10.1073/pnas.1110069108. verified (verifier: Crossref record matches; abstract confirms 256 experiments, groups of 16, and efficient networks outperforming inefficient ones)
- [@mayowilson2011independence] Mayo-Wilson, C., Zollman, K. J. S., & Danks, D. (2011). The independence thesis: When individual and social epistemology diverge. *Philosophy of Science*, 78(4), 653-677. doi:10.1086/661777. verified (verifier: Crossref record matches; abstract confirms four criteria and the proof)
- [@mill1859liberty] Mill, J. S. (1859). *On Liberty*. London: John W. Parker and Son. Project Gutenberg eBook #34901 (chapter 2). https://www.gutenberg.org/ebooks/34901. verified (verifier: Gutenberg text read; quotations found; the omitted qualifier 'for purposes of action' restored in finding 3)
- [@nguyen2020echo] Nguyen, C. T. (2020). Echo chambers and epistemic bubbles. *Episteme*, 17(2), 141-161 (first online 2018). doi:10.1017/epi.2018.32. verified (verifier: Crossref record matches; abstract contains the quoted phrases)
- [@oconnor2018scientific] O'Connor, C., & Weatherall, J. O. (2018). Scientific polarization. *European Journal for Philosophy of Science*, 8(3), 855-875. doi:10.1007/s13194-018-0213-9. verified (verifier: Crossref record matches; arXiv preprint text read: polarisation from discounting evidence of those with different beliefs, "the accuracy of scientific beliefs in the community is typically worse", Lyme disease case)
- [@peirce1877fixation] Peirce, C. S. (1877). The fixation of belief. *Popular Science Monthly*, 12, 1-15. Wikisource transcription: https://en.wikisource.org/wiki/Popular_Science_Monthly/Volume_12/November_1877/Illustrations_of_the_Logic_of_Science_I. verified (verifier: Wikisource transcription of the November 1877 issue read; scan pages map to printed pp. 1-15; all quoted phrases found in the text)
- [@peirce1878how] Peirce, C. S. (1878). How to make our ideas clear. *Popular Science Monthly*, 12, 286-302. Wikisource transcription: https://en.wikisource.org/wiki/Popular_Science_Monthly/Volume_12/January_1878/Illustrations_of_the_Logic_of_Science_II. verified (verifier: Wikisource transcription of the January 1878 issue read; scan pages map to printed pp. 286-302; the 'antagonistic views' passage found; the 'fated to be ultimately agreed' sentence is the standard text of section IV)
- [@popper1945open] Popper, K. R. (1945). *The Open Society and Its Enemies*, Vol. 2: *The High Tide of Prophecy: Hegel, Marx, and the Aftermath*. London: George Routledge & Sons (chapter 23, "The sociology of knowledge", pp. 200 ff.; Crusoe passage pp. 207-208). No DOI for the 1945 edition. verified (verifier: 1945 Routledge text read in the Internet Archive scan, identifier in.ernet.dli.2015.33968; Crusoe passage and the 'social or public character of scientific method' sentence confirmed; 'interpersonal mutual checking' is not in the text and 'friendly-hostile co-operation' is not in the 1945 wording, so finding 4 was corrected)
- [@rosenstock2017epistemic] Rosenstock, S., Bruner, J., & O'Connor, C. (2017). In epistemic networks, is less really more? *Philosophy of Science*, 84(2), 234-252. doi:10.1086/690717. verified (verifier: Crossref record matches; abstract names Zollman and Kummerfeld models and non-robustness; parameter-region details from the preprint abstract)
- [@singer2019diversity] Singer, D. J. (2019). Diversity, not randomness, trumps ability. *Philosophy of Science*, 86(1), 178-191. doi:10.1086/701074. verified (verifier: Crossref record and abstract match)
- [@solomon2001social] Solomon, M. (2001). *Social Empiricism*. Cambridge, MA: MIT Press. doi:10.7551/mitpress/6296.001.0001. verified (verifier: Crossref monograph record matches; chapters 'Empirical Success', 'Decision Vectors', 'Dissent', 'Consensus', 'Social Empiricism' confirmed via Crossref chapter DOIs; thesis consistent with SEP summary; text not seen)
- [@strevens2003role] Strevens, M. (2003). The role of the priority rule in science. *The Journal of Philosophy*, 100(2), 55-79. doi:10.5840/jphil2003100224. verified (verifier: Crossref record and abstract match the claim)
- [@thoma2015epistemic] Thoma, J. (2015). The epistemic division of labor revisited. *Philosophy of Science*, 82(3), 454-472. doi:10.1086/681768. verified (verifier: Crossref record matches; abstract contains "with one restriction")
- [@thompson2014does] Thompson, A. (2014). Does diversity trump ability? An example of the misuse of mathematics in the social sciences. *Notices of the American Mathematical Society*, 61(9), 1024-1030. doi:10.1090/noti1163. verified (verifier: Crossref record matches (October 2014 issue; Crossref gives only the main title); page range 1024-1030 and the quotations confirmed in the hosted copy)
- [@weisberg2009epistemic] Weisberg, M., & Muldoon, R. (2009). Epistemic landscapes and the division of cognitive labor. *Philosophy of Science*, 76(2), 225-252. doi:10.1086/644786. verified (verifier: Crossref record and abstract match finding 27)
- [@zagzebski2012epistemic] Zagzebski, L. T. (2012). *Epistemic Authority: A Theory of Trust, Authority, and Autonomy in Belief*. New York: Oxford University Press. doi:10.1093/acprof:oso/9780199936472.001.0001. verified (verifier: Crossref record matches; chapter page ranges from Crossref chapter DOIs place the consistency argument (pp. 55, 69) in chapter 3 and pre-emption and the justification thesis (pp. 107-111) in chapter 5, per A. Baril's NDPR review; chapter numbers in finding 11 corrected)
- [@zollman2007communication] Zollman, K. J. S. (2007). The communication structure of epistemic communities. *Philosophy of Science*, 74(5), 574-587. doi:10.1086/525605. verified (verifier: Crossref record and abstract match; the abstract's qualifier 'in some contexts' restored in finding 21)
- [@zollman2010epistemic] Zollman, K. J. S. (2010). The epistemic benefit of transient diversity. *Erkenntnis*, 72(1), 17-35 (first online 2009). doi:10.1007/s10670-009-9194-6. verified (verifier: Crossref record matches; full text read: abstract and conclusion state the two mechanisms and that both together keep diversity indefinitely and do worse)

Seed audit: 35 seed entries naming 40 works. Found: all 40. Cited: 38 (with corrections below). Found but not
cited, to stay within the 50-source cap: Popper (1959), *The Logic of Scientific
Discovery*, London: Hutchinson (section 8, "Scientific objectivity and subjective
conviction"; existence confirmed, Routledge Classics reprint doi:10.4324/9780203994627;
the Open Society chapter carries Popper's social thesis here); Kitcher (1993), *The
Advancement of Science*, New York: Oxford University Press (doi:10.1093/0195096533.001.0001;
chapter 8, "The organization of cognitive labor", extends the 1990 model; Kitcher 1990 is
cited instead). Corrections: Coady's *Testimony* is 1992 in print, Oxford Scholarship
Online 1994; Dellsén's article is in *PPR* 100(2) (2020), first online 2018; Nguyen's is
*Episteme* 17(2) (2020), first online 2018; Zollman's transient-diversity paper is
*Erkenntnis* 72(1) (2010), first online 2009; Lackey's *Epistemology of Groups* is dated
2020 by Oxford Academic and 2021 in print; Kelly (2005) is in *Oxford Studies in
Epistemology* vol. 1, eds. Gendler & Hawthorne; Thompson's subtitle is "An example of the
misuse of mathematics in the social sciences". No seed was dropped as not found. Works
found in the search and not cited for the cap: Elga (2007) "Reflection and disagreement"
(*Noûs* 41(3), doi:10.1111/j.1468-0068.2007.00656.x); Dietrich (2008) "The premises of
Condorcet's jury theorem are not simultaneously justified" (*Episteme* 5(1),
doi:10.3366/E1742360008000233); Kummerfeld & Zollman (2016) "Conservatism and the
scientific state of nature" (*BJPS* 67(4), doi:10.1093/bjps/axv013); Kuehn (2017) reply
to Thompson (*Critical Review* 29(1), doi:10.1080/08913811.2017.1288455); Hahn, Hansen &
Olsson (2020) on network connectivity and truth tracking (*Synthese* 197(4),
doi:10.1007/s11229-018-01936-6); Wray (2001) "Collective belief and acceptance"
(*Synthese* 129(3), doi:10.1023/A:1013148515033); Fagan (2011) "Is there collective
scientific knowledge?" (*Philosophical Quarterly* 61(243),
doi:10.1111/j.1467-9213.2010.676.x).
