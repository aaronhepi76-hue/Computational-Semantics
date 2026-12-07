export const meta = {
  name: 'symbolic-cognition-evidence',
  description: 'Build the evidence matrix domain by domain, audit every strength rating adversarially, then assemble the matrix and the strongest-evidence summary',
  whenToUse: 'Layer-2 evidence matrix for the symbolic-cognition review; args = {root, title, domains: [ids] } to build and audit domain sections, or {root, title, assemble: true} to assemble bibliography/evidence_matrix.md. Needs bibliography/references.bib.',
  phases: [
    { title: 'Draft', detail: 'one agent per domain writes a section of landmark paradigms with ratings' },
    { title: 'Audit', detail: 'an independent agent per domain challenges every rating and fixes the section' },
    { title: 'Assemble', detail: 'rubric, domain tables, strongest evidence by Marr level' },
  ],
}

const A = args || {}
const ROOT = A.root
const TITLE = A.title
const NOTES = `${ROOT}/research_notes/${TITLE}`
const SECT = `${ROOT}/bibliography/evidence_matrix`

const DOMAINS = [
  { id: 'E01', slug: 'animal_navigation_timing', title: 'Animal navigation, timing and spatial geometry', notes: ['03', '14'], also: ['17'] },
  { id: 'E02', slug: 'animal_number_relations_logic', title: 'Number, abstract relations and logical inference in non-human animals', notes: ['04'], also: ['16', '17', '19'] },
  { id: 'E03', slug: 'comparative_sequence_syntax_symbols', title: 'Sequence, recursion, syntax and symbol use across species', notes: ['07', '17'], also: [] },
  { id: 'E04', slug: 'infant_core_knowledge_objects', title: 'Core knowledge and object files in pre-linguistic infants (and object indexes across species)', notes: ['05', '16'], also: ['21'] },
  { id: 'E05', slug: 'human_language_neurobiology_modularity', title: 'Human language, its neurobiology, and dissociation tests of modularity', notes: ['02', '18'], also: ['10'] },
  { id: 'E06', slug: 'human_singularity', title: 'Human singularity: bootstrapping, language and thought, recursion, mentalising, counterfactual inference', notes: ['06', '15', '19', '21'], also: [] },
  { id: 'E07', slug: 'neural_implementation_memory', title: 'Neural implementation of symbols, variable binding and addressable memory', notes: ['08'], also: ['14', '16'] },
  { id: 'E08', slug: 'reasoning_boundary_ood', title: 'The reasoning boundary: systematic generalisation and the failures, and contested successes, of subsymbolic systems', notes: ['09', '20'], also: ['19'] },
  { id: 'E09', slug: 'formal_functional_impossible', title: 'Formal versus functional competence and impossible languages', notes: ['10'], also: ['20', '15'] },
  { id: 'E10', slug: 'neurosymbolic_planning', title: 'Neurosymbolic architectures, planning verification and LLM-Modulo', notes: ['11'], also: ['20'] },
  { id: 'E11', slug: 'mechanistic_tests', title: 'Mechanistic tests: causal abstraction and compiled symbolic circuits', notes: ['12'], also: ['20', '19'] },
  { id: 'E12', slug: 'formal_theoretical_results', title: 'Formal and theoretical results: expressivity, learnability and complexity arguments bearing on symbolic architecture', notes: ['01', '13'], also: ['18', '09', '02'] },
]

const RUBRIC = `RUBRIC. Criterion codes (which property of symbolic representation a row bears on): D discreteness; V operations over variables or algebraic rules; RF role-filler independence or binding; H hierarchical compositionality or recursion; S systematicity or out-of-distribution generalisation; I truth-preserving inference; M addressable read/write memory. Strength: A = replicated across labs or species, with a decisive manipulation that excludes the main non-symbolic alternative; B = a strong single study, or replicated with caveats, or decisive only under stated assumptions; C = contested, failed or mixed replication, or open to a well-supported alternative reading. Marr: C, A, I, or a combination with the linking inference stated in the "What it shows" cell. Status: one of established, replicated with caveats, single study, contested, failed replication, retracted or misconduct-affected.`

const CITE = `Cite with pandoc keys ([@key]) and ONLY keys present in ${ROOT}/bibliography/references.bib with verification = {verified} or {corrected} (grep each one). Respect every correction in the notes marked [corrected by verifier] and every partial-fidelity correction recorded in ${ROOT}/bibliography/verification/. Framing (charter 4.1): associationist, statistical or network alternatives appear only as the alternative a manipulation rules out, or as targets of refutation; but the Strength and Status columns must honestly record contested, failed-replication and counter-evidence rows (charter 4.2), including rows where a subsymbolic system succeeds on a test the symbolic camp proposed.`

const BLIND = `BLIND STAGE (ADR-0006, ${ROOT}/docs/decisions/ADR-0006-marked-relation-sections.md). The evidence matrix is a blind layer: do not open, read or grep anything under ${ROOT}/semantics/ or ${ROOT}/src/fable_harness/, and do not let the repository's semantics or harness projects influence which evidence you include, how you rate it or how you phrase it. Never mention CFS, the Claude Fable Semantics, the harness, its modes or semantics/ paths in these files; python3 ${ROOT}/scripts/validate_repo.py reports any such reference as an ERROR. Because CFS names the semantics, never abbreviate any other term as CFS (write "continuous flash suppression" in full).`

const SECTION_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    n_rows: { type: 'number' },
    by_strength: { type: 'object', additionalProperties: { type: 'number' } },
    strongest: { type: 'array', items: { type: 'string' }, description: 'the strongest 3 to 5 rows, one line each: paradigm, key, Marr level, why' },
  },
  required: ['file', 'n_rows', 'by_strength', 'strongest'],
}
const AUDIT_SCHEMA = {
  type: 'object',
  properties: {
    rows_checked: { type: 'number' },
    ratings_changed: { type: 'array', items: { type: 'string' }, description: 'row, old -> new, reason' },
    rows_added: { type: 'array', items: { type: 'string' } },
    rows_removed: { type: 'array', items: { type: 'string' } },
    by_strength: { type: 'object', additionalProperties: { type: 'number' } },
    strongest: { type: 'array', items: { type: 'string' }, description: 'the strongest 3 to 5 rows after audit, one line each: paradigm, key, Marr level, why' },
  },
  required: ['rows_checked', 'ratings_changed', 'rows_added', 'rows_removed', 'by_strength', 'strongest'],
}

function draftPrompt(d) {
  return `You are building one domain section of the evidence matrix for an exhaustive academic literature review on symbolic representation across human reasoning, non-human cognition and non-reasoning artificial systems, in the git repository at ${ROOT}.

Read first: ${ROOT}/docs/00_research_charter.md and ${ROOT}/docs/01_protocol.md.

DOMAIN ${d.id}: ${d.title}.
Primary notes (read the "Key findings", "Landmark papers and paradigms" and "Challenges and responses" sections in full): ${d.notes.join(', ')}. ${d.also.length ? `Secondary notes (grep their headings and landmark tables; take only rows that belong to this domain): ${d.also.join(', ')}.` : ''} Notes are in "${NOTES}/" (quote the path; a file name starts with its two-digit id).

${RUBRIC}

${BLIND}

Write ${SECT}/${d.id}_${d.slug}.md (create the directory if needed) with YAML front matter (title: "Evidence matrix, ${d.id}: ${d.title}", status: draft, date: 2026-12-07, sources: [note ids], method: LLM-assisted, see workflows/evidence.js). Content:
1. A heading "## ${d.id}. ${d.title}" and two or three sentences on what this domain contributes to the question of discrete symbolic representation.
2. One Markdown table, one row per landmark paradigm or decisive study (aim for 15 to 35 rows; group closely related replications into one row with several keys). Columns: Paradigm | Citation(s) | Population or system | Manipulation | Result | What it shows about symbols | Criteria | Marr | Strength | Status. Be exact: species, ages, sample sizes or model families where the notes give them; the manipulation that excludes the non-symbolic alternative; effect direction.
3. "### Contested and counter-evidence rows": a short list explaining each C-rated row and each row recording counter-evidence, with the camp's response.
4. "### Strongest in this domain": the 3 to 5 strongest rows, each with its Marr level and one sentence on why.
${CITE}
Return the structured object.`
}

function auditPrompt(d, draft) {
  return `You are an adversarial auditor of one domain section of the evidence matrix for an academic literature review in the git repository at ${ROOT}. Your job is to challenge every strength rating and every claim, then fix the file in place.

Read first: ${ROOT}/docs/00_research_charter.md (sections 4 and 5). File: ${SECT}/${d.id}_${d.slug}.md. Its sources are notes ${[...d.notes, ...d.also].join(', ')} in "${NOTES}/" (quote the path) and the verification records in ${ROOT}/bibliography/verification/. The drafter reported: ${JSON.stringify(draft)}

${RUBRIC}

${BLIND}

For EVERY row:
1. Rating. Argue against the rating. An A needs independent replication (different labs or species) AND a manipulation that excludes the main non-symbolic alternative; downgrade any A that lacks either. A row whose replication failed, is mixed, or comes from a misconduct-affected lab or paradigm is C whatever its fame. Upgrade only with cited evidence of replication.
2. Fidelity. The Result and What-it-shows cells match the notes and the verification records (no inflated species, sample, effect, level or generality; corrections marked [corrected by verifier] respected). Spot-check at least 8 rows against the source abstract online (curl Crossref or OpenAlex; WebSearch via ToolSearch).
3. Marr level. Correct level; behavioural success is [Marr:C] unless the manipulation identifies the algorithm; neural data are [Marr:I] unless a linking inference is stated.
4. Coverage and honesty. Add any landmark paradigm or counter-evidence row the primary notes treat as important but the table omits (honesty clause: failed replications and subsymbolic successes must appear). Remove rows outside the domain.
5. Keys. Every key exists in ${ROOT}/bibliography/references.bib with verification {verified} or {corrected}.
Update "### Contested and counter-evidence rows" and "### Strongest in this domain" to match. Append "### Audit log" (what you changed and why, one line each). Set front matter status: reviewed.
${CITE}
Return the structured object.`
}

if (A.assemble) {
  phase('Assemble')
  const out = await agent(`You are assembling the evidence matrix of an exhaustive academic literature review on symbolic representation, in the git repository at ${ROOT}.

Read first: ${ROOT}/docs/00_research_charter.md, ${ROOT}/docs/01_protocol.md and the project lead's request in ${ROOT}/docs/04_original_brief.md (it asks to "identify the strongest empirical proofs for discrete symbolic representations").

Inputs: the reviewed domain sections ${SECT}/E01_*.md to E12_*.md (read all in full).

${BLIND}

Write ${ROOT}/bibliography/evidence_matrix.md with YAML front matter (title: Evidence matrix, status: reviewed, date: 2026-12-07, sources: [all note ids 01-21], method: LLM-assisted; domain sections drafted and adversarially audited, see workflows/evidence.js). Content:
1. "## How to read this matrix": the rubric below, verbatim in substance, and a note that each domain section has its own audit log in bibliography/evidence_matrix/.
2. "## Summary counts": a table of rows by domain and strength (A, B, C).
3. The twelve domain tables, in order, each under its heading, copied from the sections (drop the sections' front matter and audit logs; keep the contested lists in shortened form).
4. "## Strongest evidence by Marr level": for each of the computational, algorithmic and implementational levels, the five strongest rows across all domains, with citation keys and one sentence each on why (decisive manipulation, replication, which non-symbolic alternative it excludes). Choose across domains; do not take only the domains' own picks; justify any choice of a B row over an A row.
5. "## Strongest counter-evidence": the five most serious challenges to symbolic claims across all domains (failed replications, contested readings, subsymbolic successes), each with the camp's response and its current status.
6. "## Criteria coverage": which criteria (D, V, RF, H, S, I, M) have A-rated support in which populations (adult humans, infants, non-human animals, artificial systems), as a compact table; mark gaps.
${RUBRIC}
Cite only keys that exist in ${ROOT}/bibliography/references.bib with verification {verified} or {corrected}. Then run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming the evidence matrix files.
Return the structured object.`, { label: 'assemble', phase: 'Assemble', schema: {
    type: 'object',
    properties: {
      n_rows: { type: 'number' },
      by_strength: { type: 'object', additionalProperties: { type: 'number' } },
      strongest_by_level: { type: 'object', additionalProperties: { type: 'array', items: { type: 'string' } } },
      strongest_counter: { type: 'array', items: { type: 'string' } },
    },
    required: ['n_rows', 'by_strength', 'strongest_by_level', 'strongest_counter'],
  } })
  return out
}

const ids = A.domains || DOMAINS.map(d => d.id)
const SELECTED = ids.map(id => DOMAINS.find(d => d.id === id)).filter(Boolean)
const results = await pipeline(
  SELECTED,
  d => agent(draftPrompt(d), { label: `draft:${d.id}`, phase: 'Draft', schema: SECTION_SCHEMA }),
  (draft, d) => agent(auditPrompt(d, draft), { label: `audit:${d.id}`, phase: 'Audit', schema: AUDIT_SCHEMA }).then(a => ({ id: d.id, draft, audit: a })),
)
return results
