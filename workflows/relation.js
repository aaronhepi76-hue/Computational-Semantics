export const meta = {
  name: 'symbolic-cognition-relation',
  description: 'Add the marked, non-evidential "Relation to the semantics and harness" section (ADR-0006) to reviewed chapters, then to the report and agenda, each checked by an independent adversarial checker',
  whenToUse: 'Last synthesis stage, after workflows/report.js; args = {root, title, chapters: [chapter ids], targets: ["report", "agenda"] (optional)}',
  phases: [
    { title: 'Chapters', detail: 'one relation writer then one adversarial checker per chapter' },
    { title: 'Report and agenda', detail: 'relation sections for the integrated report and the research agenda, drawing on the chapter sections' },
  ],
}

// LLM-assisted. Implements point 2 of docs/decisions/ADR-0006-marked-relation-sections.md.

const A = args || {}
const ROOT = A.root
const TITLE = A.title
const IDS = A.chapters || []
const TARGETS = A.targets || []
const REPORT = `${ROOT}/reports/${TITLE}.md`
const AGENDA = `${ROOT}/agenda/research_agenda.md`
const DATE = A.date || '2026-12-08'
const HEADING = '## Relation to the semantics and harness (non-evidential)'

const WRITE_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    word_count: { type: 'number', description: 'words in the relation section only' },
    n_supports: { type: 'number' },
    n_constrains: { type: 'number' },
    n_cuts_against: { type: 'number' },
    residual_concerns: { type: 'array', items: { type: 'string' }, description: 'problems noticed in the evidential part of the document, left unfixed for a later review' },
  },
  required: ['file', 'word_count', 'n_supports', 'n_constrains', 'n_cuts_against', 'residual_concerns'],
}
const CHECK_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    issues: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          type: { type: 'string', enum: ['cfs_fidelity', 'harness_fidelity', 'new_claim', 'citation', 'asymmetry', 'overclaim', 'level_confusion', 'containment', 'style'] },
          description: { type: 'string', description: '<= 40 words, including the fix applied' },
        },
        required: ['type', 'description'],
      },
    },
    residual_concerns: { type: 'array', items: { type: 'string' } },
  },
  required: ['file', 'issues', 'residual_concerns'],
}

const CONTEXT = `You work in the git repository at ${ROOT}. Read first, and follow: ${ROOT}/CLAUDE.md, ${ROOT}/docs/decisions/ADR-0005-semantics-and-harness-mission.md and ${ROOT}/docs/decisions/ADR-0006-marked-relation-sections.md (binding for this task), and ${ROOT}/semantics/README.md.

Material on the semantics and harness side:
- The Claude Fable Semantics (CFS), the versioned baseline: ${ROOT}/semantics/claude_fable_semantics.md. Read Part 0 and the navigation in full, and every Part your section refers to. Never edit it.
- Candidate strengthenings and the harness specifications: ${ROOT}/semantics/spec/01_cfs_strengthening_proposals.md (CFS-S01 to CFS-S12; mode contract in section 6), 02 (CFS-IR and driver protocol), 03 (verification kernel and witnesses), and 00 (overview).
- Research behind them: ${ROOT}/semantics/research/ (00 to 03, and the survey symbolic_languages_for_fable_harness.md read with semantics/audit/00 to 03).
- The harness code: ${ROOT}/src/fable_harness/ (ir/ and kernel/).
- Known defects: ${ROOT}/semantics/audit/05_owner_additions_audit.md (read "Lane verdicts" and the critical and major findings). Where a harness behaviour you discuss is the subject of a finding there, say so and cite the finding id.

THE SECTION. Exactly one section headed

${HEADING}

It is non-evidential: it relates evidence that the document already reports to CFS and to the harness. It does not add evidence.`

const RULES = `RULES.
1. Change nothing outside the section, except one line added to "## Review log" when the document has one. If the evidential part looks wrong, put that in residual_concerns and leave it.
2. No new empirical claims and no new citation keys. A [@key] in the section must already be cited in the evidential part of the same document (check with grep). Refer to semantics files by path and heading, for example "semantics/claude_fable_semantics.md, Part V, 'Fidelity at a standard'", and to code by path and function name.
3. Fidelity to CFS. Every statement about CFS quotes the baseline or paraphrases it closely, and names the Part and heading. Do not attribute to CFS claims it does not make: read "What this document claims" and "What this document does not claim" in Part 0 first. In particular, do not present CFS as a theory of human or animal cognition unless the baseline says it is one. Keep candidate strengthenings (CFS-S01 to CFS-S12, which await author approval) separate from the baseline, and label them as candidates.
4. Fidelity to the harness. Every statement about the harness names the spec section or the module and function, and matches what it says or does. Distinguish what is specified from what is implemented (milestones M1 and M2 are implemented; M3 to M5 are pending).
5. Symmetry. Report where the evidence cuts against or constrains CFS or the harness as fully as where it supports them. A section that only supports is incomplete. If you find nothing that cuts against, say which candidate tensions you checked and why each fails.
6. No overclaiming. Evidence about minds or models cannot prove or refute a definition. Say which kind of bearing it has: it motivates a design choice, it supplies a test case or witness, it shows that an assumption is non-trivial, it is an analogy only, or it is a genuine tension.
7. Levels. Marr levels ([Marr:C], [Marr:A], [Marr:I]) describe the cited evidence. The CFS part-whole grain index ℓ is a different thing; never equate the two.
8. Framing (charter 4.1) and the honesty clause (4.2) apply as in the rest of the document.
9. Containment. References to CFS, the Claude Fable Semantics, fable_harness, the harness mode names (strengthened_v1, strict_baseline) and semantics/ paths go only inside the section (or in a Review log line). Run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming the file.`

function structure(kind) {
  const len = kind === 'report' ? '1,200 to 2,500 words' : kind === 'agenda' ? '600 to 1,500 words' : '400 to 1,000 words'
  const agendaPart = kind === 'agenda'
    ? `\n- "### Agenda questions that bear on the semantics and harness": the agenda's question ids (Q-NN) whose answers would most change a CFS clause, a candidate strengthening or a harness design choice, each with the locus and one sentence on how an answer would bear on it. You may add, inside this section only, up to five questions that the semantics or harness raises for the literature, each marked "raised by the semantics project", each phrased so that an experiment, proof or formal analysis could settle it.`
    : ''
  const reportPart = kind === 'report'
    ? `\nSynthesise across the chapters' relation sections (read all of them) rather than repeating them. Resolve or report disagreements between chapters' sections.`
    : ''
  return `STRUCTURE (${len}):
- One opening paragraph saying what the section does and that it is non-evidential (ADR-0006).
- "### Bearing on the Claude Fable Semantics": items, each giving (a) the CFS locus (Part and heading; candidate strengthening id where relevant), (b) the claim in this document it draws on (section, with the keys already cited there), (c) the kind of bearing (supports, constrains, cuts against, supplies a test case, analogy only), and (d) the argument in two to five sentences.
- "### Bearing on the harness": the same for harness design choices (spec section or module and function).
- "### Tensions and counter-evidence": required; see rule 5.
- "### Candidate follow-ups for the semantics area": proposals that belong in semantics/research/, semantics/audit/ or semantics/spec/ (ADR-0005). List them; do not write or edit those files.${agendaPart}${reportPart}`
}

function placement(kind) {
  if (kind === 'chapter') return `Place the section after "## Open questions" and before "## Review log" (at the end if there is no Review log). Then add to "## Review log" a sub-heading "### Relation stage" with one line saying the section was added (date ${DATE}).`
  if (kind === 'report') return 'Place the section after the last evidential section of the report and before "## Method and review note" (and before any references heading). Then add one sentence to "## Method and review note" saying the relation section was added afterwards by a separate stage under ADR-0006 and is non-evidential.'
  return 'Place the section at the end of the agenda (before any references heading).'
}

function writePrompt(kind, file, id) {
  return `You are writing the marked, non-evidential relation section of ONE document of an academic literature review on symbolic representation across human reasoning, non-human cognition and non-reasoning artificial systems.

${CONTEXT}

THE DOCUMENT: ${file}${id ? ` (the entry with "id": "${id}" in ${ROOT}/workflows/chapters.json gives its brief)` : ''}. It has been written and reviewed blind to the semantics and the harness. Read it in full first, and decide what it establishes before you read the semantics material, so that the evidence drives the section and not the reverse.

${structure(kind)}

${placement(kind)}

${RULES}

Return the structured object.`
}

function checkPrompt(kind, file, id, written) {
  return `You are an adversarial checker of the marked, non-evidential relation section of ONE document of an academic literature review. Assume the section contains errors until you have checked; fix what you find directly in the file.

${CONTEXT}

THE DOCUMENT: ${file}${id ? ` (chapter "${id}" in ${ROOT}/workflows/chapters.json)` : ''}. Read the evidential part in full, then the section. The writer reported: ${JSON.stringify(written || 'nothing')}

CHECK, in this order:
1. CFS fidelity: open every CFS locus the section names and check the quotation or paraphrase. Fix or delete misstatements, claims CFS does not make, and candidate strengthenings presented as the baseline.
2. Harness fidelity: open every spec section, module and function named; fix statements that do not match, and mark specified-but-unimplemented behaviour as such. Where a statement touches a finding in semantics/audit/05_owner_additions_audit.md, make sure it is cited.
3. New claims and citations: delete any empirical claim not made in the evidential part and any [@key] not cited there.
4. Symmetry: name the strongest piece of evidence in the document that constrains or cuts against CFS or the harness. If the section misses it or understates it, add it under "### Tensions and counter-evidence".
5. Overclaiming and levels: no evidence "proves" or "refutes" a definition; the kind of bearing is stated; Marr levels are never equated with the grain index ℓ.
6. Containment and placement: exactly one section with the exact heading, placed as required (${placement(kind)}); no reference to CFS or the harness outside it except the Review log line. Nothing outside the section was changed by the writer: compare with git diff -- "${file}" and revert any change outside the section and the Review log.
7. Structure and length as required:
${structure(kind)}

${RULES}

${kind === 'chapter' ? 'Add to "## Review log" a sub-heading "### Relation check" listing your changes, one line each.' : kind === 'report' ? 'Extend the sentence in "## Method and review note" to say the section was independently checked.' : ''} Return the structured object.`
}

const chapterFile = id => `the chapter file named by the entry with "id": "${id}" in ${ROOT}/workflows/chapters.json (field "file"; under ${ROOT}/review/)`

phase('Chapters')
const chapters = await pipeline(
  IDS,
  id => agent(writePrompt('chapter', chapterFile(id), id), { label: `relation:${id}`, phase: 'Chapters', schema: WRITE_SCHEMA }),
  (w, id) => agent(checkPrompt('chapter', chapterFile(id), id, w), { label: `check:${id}`, phase: 'Chapters', schema: CHECK_SCHEMA })
    .then(c => ({ id, written: w, check: c ? { n_issues: c.issues.length, types: c.issues.reduce((m, x) => { m[x.type] = (m[x.type] || 0) + 1; return m }, {}), residual: c.residual_concerns } : null })),
)

let docs = []
if (TARGETS.length) {
  phase('Report and agenda')
  // Runs after the chapter stage: the report's section synthesises the chapters' sections.
  const FILES = { report: REPORT, agenda: AGENDA }
  docs = await pipeline(
    TARGETS.filter(t => FILES[t]),
    t => agent(writePrompt(t, FILES[t], null), { label: `relation:${t}`, phase: 'Report and agenda', schema: WRITE_SCHEMA }),
    (w, t) => agent(checkPrompt(t, FILES[t], null, w), { label: `check:${t}`, phase: 'Report and agenda', schema: CHECK_SCHEMA })
      .then(c => ({ target: t, written: w, check: c ? { n_issues: c.issues.length, residual: c.residual_concerns } : null })),
  )
}

return { chapters: chapters.filter(Boolean), docs: docs.filter(Boolean) }
