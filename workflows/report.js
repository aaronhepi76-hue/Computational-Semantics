export const meta = {
  name: 'symbolic-cognition-report',
  description: 'Write the integrated synthesis, research agenda and glossary (blind to the semantics and harness, ADR-0006); review the synthesis through three independent lenses and revise',
  whenToUse: 'Layer-4 synthesis for the symbolic-cognition review; args = {root, title, skill}',
  phases: [
    { title: 'Write', detail: 'integrated report, research agenda, glossary' },
    { title: 'Review', detail: 'three independent lenses: framing and honesty, citation fidelity, argument and completeness' },
    { title: 'Revise', detail: 'apply every review finding to the report' },
    { title: 'Check', detail: 'adversarial checks of the agenda and glossary; a final check that the report revision applied every major issue' },
  ],
}

const A = args || {}
const ROOT = A.root
const TITLE = A.title
const SKILL = A.skill
const NOTES = `${ROOT}/research_notes/${TITLE}`
const REPORT = `${ROOT}/reports/${TITLE}.md`
const DATE = A.date || '2026-12-08'

const DOC_SCHEMA = {
  type: 'object',
  properties: { file: { type: 'string' }, word_count: { type: 'number' }, summary: { type: 'string', description: '<= 150 words' } },
  required: ['file', 'word_count', 'summary'],
}
const ISSUES_SCHEMA = {
  type: 'object',
  properties: {
    lens: { type: 'string' },
    issues: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          location: { type: 'string', description: 'section heading and a short quote' },
          problem: { type: 'string' },
          fix: { type: 'string', description: 'the exact change to make' },
          severity: { type: 'string', enum: ['major', 'minor'] },
        },
        required: ['location', 'problem', 'fix', 'severity'],
      },
    },
  },
  required: ['lens', 'issues'],
}
const CHECK_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    issues: { type: 'array', items: { type: 'string' }, description: 'one line per problem found and the fix applied' },
    residual_concerns: { type: 'array', items: { type: 'string' } },
  },
  required: ['file', 'issues', 'residual_concerns'],
}
const REVISE_SCHEMA = {
  type: 'object',
  properties: {
    applied: { type: 'number' },
    not_applied: { type: 'array', items: { type: 'string' }, description: 'issues not applied and why' },
    word_count: { type: 'number' },
  },
  required: ['applied', 'not_applied', 'word_count'],
}

const READ_FIRST = `Read first, and follow: ${ROOT}/CLAUDE.md; ${ROOT}/docs/00_research_charter.md; ${ROOT}/docs/01_protocol.md; ${ROOT}/docs/03_search_plan.md; and the project lead's original request, verbatim, in ${ROOT}/docs/04_original_brief.md.

BLIND STAGE (ADR-0006, ${ROOT}/docs/decisions/ADR-0006-marked-relation-sections.md). This stage writes or reviews evidential content, so it is blind to the repository's semantics and harness projects: do not open, read or grep anything under ${ROOT}/semantics/ or ${ROOT}/src/fable_harness/, and do not let those projects influence what evidence you include, how you weigh it or how you phrase it. Never mention CFS, the Claude Fable Semantics, the harness, its modes or semantics/ paths; python3 ${ROOT}/scripts/validate_repo.py reports any such reference outside a marked relation section as an ERROR. Because CFS names the semantics, never abbreviate any other term as CFS (write "continuous flash suppression" in full). If a file you read has a section headed "## Relation to the semantics and harness (non-evidential)", skip that section and do not edit it; a later stage writes it.`

const CITE_RULES = `Cite with pandoc keys ([@key]) and ONLY keys present in ${ROOT}/bibliography/references.bib with verification {verified} or {corrected}. Tag substantive claims [Marr:C], [Marr:A] or [Marr:I] (combined with the linking inference stated). Framing rules (charter 4.1) and the honesty clause (charter 4.2) are binding.`

phase('Write')
const agendaP = agent(`You are writing the research agenda for an academic literature review in the git repository at ${ROOT}.

${READ_FIRST}

Sources: the "## Open questions" and "## Summary" sections of every chapter in ${ROOT}/review/, chapter 13 (internal debates) in full, the "Open questions" sections of the notes in "${NOTES}/" (quote the path), and ${ROOT}/bibliography/evidence_matrix.md.

Write ${ROOT}/agenda/research_agenda.md with front matter (title, status: draft, date: ${DATE}, sources: [chapter ids], method: LLM-assisted, see workflows/report.js). Content:
1. How to use and extend the agenda (statuses: open, in progress, partly answered, answered; how to add a question; link every question to evidence).
2. Open questions grouped by research question RQ1 to RQ6 of the charter. Each question gets an id (Q-01, Q-02, ...), a one-sentence statement phrased so that an experiment, proof or formal analysis could settle it, the Marr level, why it matters (which claim or debate it would decide), the most promising paradigm or method, the key citations, and the chapter that discusses it. Deduplicate across chapters; aim for 30 to 50 questions.
3. A short priority list: the ten questions whose answers would most change the overall picture, with one sentence each on why.
${CITE_RULES}
Return the structured object.`, { label: 'agenda', phase: 'Write', schema: DOC_SCHEMA })
  .then(w => w && agent(`You are an independent adversarial checker of the research agenda of an academic literature review in the git repository at ${ROOT}. Assume it contains errors until you have checked; fix what you find directly in the file.

${READ_FIRST}

Agenda: ${ROOT}/agenda/research_agenda.md (the writer reported: ${JSON.stringify(w)}). Sources: the "## Open questions" and "## Summary" sections of every chapter in ${ROOT}/review/, chapter 13 in full, the notes' "Open questions" sections in "${NOTES}/" (quote the path), and ${ROOT}/bibliography/evidence_matrix.md.

CHECK: (1) coverage: every open question in every chapter's "## Open questions" is either an agenda question or merged into one (list any you add); (2) each question is phrased so that an experiment, proof or formal analysis could settle it, and says which claim or debate it would decide; (3) the stated status of the evidence behind each question matches the chapters, including failed replications and contested results (charter 4.2); (4) every key exists in references.bib with verification {verified} or {corrected} and supports what it is cited for; (5) Marr levels are correct; (6) the priority list follows from the questions; (7) framing (charter 4.1) and no reference to CFS, the harness or semantics/ paths. Then set front matter status: reviewed, add a "## Review note" at the end (LLM-assisted; independently checked; one line per change), run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming the agenda. Return the structured object.`, { label: 'check:agenda', phase: 'Check', schema: CHECK_SCHEMA }).then(c => ({ written: w, check: c })))

const glossP = agent(`You are writing the glossary for an academic literature review in the git repository at ${ROOT}.

${READ_FIRST}

Sources: the chapters in ${ROOT}/review/ and the notes in "${NOTES}/" (quote the path).

Write ${ROOT}/docs/02_glossary.md with front matter (title, status: draft, date: ${DATE}, sources: [chapter ids], method: LLM-assisted, see workflows/report.js). Define, alphabetically, every technical term the review relies on (aim for 60 to 100), for example: algebraic rule, approximate number system, assembly calculus, bootstrapping (Quinian), causal abstraction, central complex, core knowledge, discrete infinity, distributed alignment search, ephemeris function, externalisation, FLN/FLB, formal vs functional competence, I-language, impossible language, inferential promiscuity, interchange intervention, language of thought, LLM-Modulo, Marr's levels, Merge (external, internal), object file, path integration, poverty of the stimulus, productivity, read/write memory, role-filler independence, structure dependence, systematicity, tensor-product representation, variable binding. Each entry: a precise one- to three-sentence definition as used in this review, the Marr level(s) it concerns where relevant, a key citation, and the chapter(s) where it matters. ${CITE_RULES}
Return the structured object.`, { label: 'glossary', phase: 'Write', schema: DOC_SCHEMA })
  .then(w => w && agent(`You are an independent adversarial checker of the glossary of an academic literature review in the git repository at ${ROOT}. Assume it contains errors until you have checked; fix what you find directly in the file.

${READ_FIRST}

Glossary: ${ROOT}/docs/02_glossary.md (the writer reported: ${JSON.stringify(w)}). Sources: the chapters in ${ROOT}/review/ and the notes in "${NOTES}/" (quote the path).

CHECK: (1) every definition matches how the chapters use the term and how the cited source defines it (fix contested terms so that the definition says which camp's usage it gives and notes the rival usage); (2) coverage: grep the chapters for technical terms used in two or more chapters that have no entry, and add them; (3) every key exists in references.bib with verification {verified} or {corrected}; (4) Marr levels and chapter pointers are correct; (5) entries are alphabetical; (6) framing (charter 4.1), and no reference to CFS, the harness or semantics/ paths (the glossary is a blind layer under ADR-0006; spell out "continuous flash suppression" if needed). Then set front matter status: reviewed, add a "## Review note" at the end (LLM-assisted; independently checked; one line per change), run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming the glossary. Return the structured object.`, { label: 'check:glossary', phase: 'Check', schema: CHECK_SCHEMA }).then(c => ({ written: w, check: c })))

const report = await agent(`You are writing the integrated theoretical synthesis of an exhaustive academic literature review in the git repository at ${ROOT}.

As a first step, read ${SKILL}/references/report-writer.md for how to write the report. Then:
${READ_FIRST}

The question the report must answer is the project lead's full request in docs/04_original_brief.md (read it closely; every element it asks for must be addressed), as interpreted by the charter.

Sources: (1) the fourteen chapter digests in ${ROOT}/review/digests/ (read all in full; they summarise the reviewed chapters' claims, keys, Marr levels, strongest evidence, challenges and verdicts); (2) ${ROOT}/bibliography/evidence_matrix.md (read in full, especially the strongest-evidence, counter-evidence and criteria-coverage sections); (3) the reviewed chapters in ${ROOT}/review/: read the "## Summary" and "## Open questions" of every chapter, and the full sections behind every claim you make (the chapters are the authority where a digest is unclear or terse); (4) the notes in "${NOTES}/" (quote the path) only where you need detail the chapters lack. Plan the report's structure before writing, and write it section by section.

Save the report to exactly: ${REPORT}

The report synthesises across chapters; it does not repeat them. Whatever structure report-writer.md asks for, the report must contain:
- YAML front matter: title, status: draft, date: ${DATE}, sources: [chapter ids and note ids], method: LLM-assisted synthesis, see workflows/report.js.
- An executive summary that answers the question directly.
- The criteria for symbolhood (brief; refer to Chapter 00) and how they map onto Marr's levels.
- The strongest empirical proofs for discrete symbolic representation, graded by strength and organised by Marr level, with exact papers, authors and paradigms (draw on the evidence matrix).
- Symbols without language: what animals and pre-linguistic infants compute, with what specialised mechanisms, and why associative accounts fail where they do.
- What language and recursion add: Merge, bootstrapping, cross-domain composition, counterfactual inference, recursive mentalising; and the precise state of the language-thought debate.
- The architectural boundary of genuine reasoning, stated as explicit necessary conditions, and a systematic evaluation of LLMs and subsymbolic networks against it (formal vs functional competence; impossible languages, with the complicating evidence reported honestly; out-of-distribution failures; planning verification and LLM-Modulo).
- Mechanistic tests: the conditions under which continuous hardware demonstrably compiles a discrete symbolic circuit, and what the current evidence does and does not establish.
- A map of the unresolved internal debates of the symbolic camp, as a table with positions, proponents, decisive evidence and status.
- An integrated comparison table: rows = systems (adult humans, pre-linguistic infants, non-human animals, LLMs, LLM-Modulo/neurosymbolic systems); columns = the criteria (discreteness, operations over variables, role-filler binding, hierarchical recursion, systematic OOD generalisation, truth-preserving inference, addressable memory); cells = verdict, Marr level and evidence strength.
- Limitations of this review (effects of the framing exclusions, LLM-assisted method, verification limits, literature cut-off). For the verification limits, read the "## Honesty and verification pass (2026-12-07)" section of ${ROOT}/bibliography/README.md and the residual concerns in ${ROOT}/workflows/residuals3_outcomes_2026-12-07.json (round 3, the final round of that pass), and state the main ones plainly: sources known only from abstracts or never read in full; the three items on neural implementation and memory (round 2 items S01, S06 and S08 in ${ROOT}/workflows/residuals2_triage_2026-12-07.json: a rejoinder by the PKMzeta-knockout authors, the network-model critiques of Gallistel and King, and whether Raymond and Medina's review is independent of the laboratory whose work it assesses) that the pass did not complete; and chapters longer than the brief's targets (an accepted deviation).
${CITE_RULES}
Length: roughly 9,000 to 14,000 words. When the file is written, run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR that names the report.

Return the structured object.`, { label: 'report', phase: 'Write', schema: DOC_SCHEMA })

phase('Review')
const LENSES = [
  { key: 'framing-honesty', text: `FRAMING AND HONESTY. Find (a) any sentence that frames human, animal or machine intelligence as Bayesian inference, predictive processing, free-energy minimisation, connectionist pattern matching or next-token prediction other than as a refuted target, any scaling narrative, any autocomplete deflationism; (b) any place where the report hides or understates a notable challenge, failed replication or contested status that the chapters report, or states a contested claim as settled; (c) any overclaiming beyond what the cited evidence shows; (d) any sign that a downstream application biased emphasis, and any reference to CFS, the Claude Fable Semantics, the harness or semantics/ paths (ADR-0006: none may appear in the report at this stage).` },
  { key: 'citation-fidelity', text: `CITATION AND CLAIM FIDELITY. For every citation: the key exists in references.bib with verification {verified} or {corrected}; the claim matches what the chapters, the evidence matrix and the verification records say the source shows (authors, year, species, paradigm, effect, level). Spot-check at least 15 landmark claims against the sources online (Crossref or OpenAlex with curl; WebSearch via ToolSearch). Report every mismatch with the exact fix.` },
  { key: 'argument-completeness', text: `ARGUMENT, LEVELS AND COMPLETENESS. Check the report against every element of the original request in docs/04_original_brief.md and every research question RQ1-RQ6 in the charter: list anything missing or thin (for example: Marr levels distinguished throughout; strongest empirical proofs identified; the named theorists' frameworks each represented; path integration in insects AND birds; geometric sensitivity; core number and object systems; conceptual bootstrapping; counterfactual inference; recursive mentalising; exact architectural boundary; Mahowald/Fedorenko formal-functional dissociation; Moro's impossible languages; Kambhampati's LLM-Modulo; causal abstraction with its limits; massive modularity vs domain-general workspace; molecular memory vs circuit abstraction; exact landmark papers, authors and paradigms). Also check Marr tags (correct level; linking inferences stated), the logic of the argument, internal consistency with the chapters, and the comparison table.` },
]
const reviews = report ? await parallel(LENSES.map(L => () => agent(`You are an independent reviewer of the integrated synthesis report of an academic literature review in the git repository at ${ROOT}. Do NOT edit any file: report issues with exact fixes.

${READ_FIRST}

Report: ${REPORT} (read in full). Supporting material: ${ROOT}/review/ chapters, ${ROOT}/bibliography/references.bib, ${ROOT}/bibliography/evidence_matrix.md, ${ROOT}/bibliography/verification/.

Your lens: ${L.text}

Be specific: give the location (section and a short quote), the problem, and the exact change. Return the structured object with lens "${L.key}".`, { label: `review:${L.key}`, phase: 'Review', schema: ISSUES_SCHEMA }))) : []

phase('Revise')
const allIssues = reviews.filter(Boolean).flatMap(r => r.issues.map(i => ({ lens: r.lens, ...i })))
log(`${allIssues.length} review issues (${allIssues.filter(i => i.severity === 'major').length} major)`)
const revised = report ? await agent(`You are revising the integrated synthesis report of an academic literature review in the git repository at ${ROOT}.

${READ_FIRST}

Report: ${REPORT}. Three independent reviewers raised these issues:
${JSON.stringify(allIssues, null, 1)}

Apply every issue that is correct; for any you judge wrong, verify against the chapters, bibliography and sources before rejecting it, and say why in not_applied. ${CITE_RULES}
Then append a short section "## Method and review note" stating that the report was LLM-assisted, synthesised from reviewed chapters and verified notes, independently reviewed through three lenses (framing and honesty; citation fidelity; argument and completeness), and listing the major changes made in revision (one line each). Set front matter status: reviewed. Run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming the report.

Return the structured object.`, { label: 'revise', phase: 'Revise', schema: REVISE_SCHEMA }) : null

phase('Check')
const majors = allIssues.filter(i => i.severity === 'major')
const finalCheck = revised ? await agent(`You are the final independent checker of the integrated synthesis report of an academic literature review in the git repository at ${ROOT}. Fix what you find directly in the file.

${READ_FIRST}

Report: ${REPORT}. Reviewers raised these MAJOR issues: ${JSON.stringify(majors, null, 1)}
The reviser reported: ${JSON.stringify(revised)}

CHECK: (1) every major issue was applied correctly, or rejected for a reason that holds up when you check the chapters and sources; apply any that were not; (2) the revision introduced no new error: run git diff on the report if it is tracked, otherwise read the changed sections named in "## Method and review note", and check new claims against the chapters and references.bib (verification {verified} or {corrected} only); (3) the executive summary and the comparison table agree with the body; (4) no reference to CFS, the harness or semantics/ paths. Extend "## Method and review note" with one line saying a final check was made and listing its changes. Run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming the report. Return the structured object.`, { label: 'check:report', phase: 'Check', schema: CHECK_SCHEMA }) : null

const agenda = await agendaP
const glossary = await glossP

return {
  report,
  review_counts: reviews.filter(Boolean).map(r => ({ lens: r.lens, n: r.issues.length, major: r.issues.filter(i => i.severity === 'major').length })),
  revised,
  finalCheck,
  agenda,
  glossary,
}
