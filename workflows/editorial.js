export const meta = {
  name: 'symbolic-cognition-editorial',
  description: 'One bounded editorial pass on evidential errors that the relation stage surfaced (blind to the semantics and harness), then align the relation sections that relied on the corrected wording',
  whenToUse: 'After workflows/relation.js; args = {root, title, date, groups (optional)}; items in workflows/editorial_items_<date>.json',
  phases: [
    { title: 'Fix', detail: 'one blind fixer per file group' },
    { title: 'Check', detail: 'one blind adversarial checker per group' },
    { title: 'Sync', detail: 'apply cross-group proposals to the report, glossary, agenda and matrix; rebuild and validate' },
    { title: 'Relation', detail: 'align relation sections with the corrected evidential text (ADR-0006)' },
  ],
}

// LLM-assisted. Evidential stages are blind (ADR-0006); only the last stage reads the semantics material.

const A = args || {}
const ROOT = A.root
const TITLE = A.title
const DATE = A.date || '2026-12-08'
const ITEMS = `${ROOT}/workflows/editorial_items_${DATE}.json`
const GROUPS = A.groups || ['A', 'B', 'C']
const REPORT = `${ROOT}/reports/${TITLE}.md`
const NOTES = `${ROOT}/research_notes/${TITLE}`
const HEADING = '## Relation to the semantics and harness (non-evidential)'

const CHECK_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    issues: { type: 'array', items: { type: 'string' }, description: 'one line per problem found and the fix applied' },
    residual_concerns: { type: 'array', items: { type: 'string' } },
  },
  required: ['file', 'issues', 'residual_concerns'],
}
const FIX_SCHEMA = {
  type: 'object',
  properties: {
    group: { type: 'string' },
    applied: { type: 'array', items: { type: 'string' }, description: 'one line per item id: what changed, in which files and sections' },
    not_applied: { type: 'array', items: { type: 'string' }, description: 'item id and why; for a change in a file outside the group, the file, location and exact proposed wording' },
    matrix_rows: { type: 'array', items: { type: 'string' }, description: 'evidence-matrix rows whose content the change affects, with the proposed cells (do not edit the matrix)' },
  },
  required: ['group', 'applied', 'not_applied', 'matrix_rows'],
}

const BLIND = `BLIND STAGE (ADR-0006, ${ROOT}/docs/decisions/ADR-0006-marked-relation-sections.md). This is evidential work: do not open, read or grep anything under ${ROOT}/semantics/ or ${ROOT}/src/fable_harness/, and never mention CFS, the Claude Fable Semantics, the harness, its modes or semantics/ paths. Each chapter, the report and the agenda now end with a section headed "${HEADING}", and chapter Review logs contain "### Relation stage" and "### Relation check" sub-sections. These are out of scope: do not read them, do not let them influence any evidential wording, and never edit them. Find their line numbers with grep -n and read only the other line ranges (Read with offset and limit, or: awk '/^## Relation to the semantics and harness/{s=1;next} /^### Relation (stage|check)/{s=2;next} /^## /{s=0} /^### /{if(s==2)s=0} s==0' FILE).`

const HONESTY = `Charter 4.2 (honesty clause) applies: notable challenges, failed replications, critiques and replies are reported with the symbolic camp's response, whichever side they favour; nothing contested is stated as settled. Charter 4.1 (framing) excludes framing cognition as Bayesian inference, predictive processing, free-energy minimisation, connectionist pattern matching or next-token prediction, but not reporting such models as refutation targets or reporting evidence against symbolic-camp claims.`

const CONTEXT = `You work in the git repository at ${ROOT} on an exhaustive academic literature review of symbolic representation across human reasoning, non-human cognition and non-reasoning artificial systems. Follow ${ROOT}/docs/00_research_charter.md (sections 4 and 5) and ${ROOT}/docs/01_protocol.md (sections 3 and 4). Notes are in "${NOTES}/" (quote the path). Verification records are JSON arrays in ${ROOT}/bibliography/verification/; ${ROOT}/bibliography/references.bib is generated from them by python3 ${ROOT}/scripts/build_bib.py. Chapters are listed in ${ROOT}/workflows/chapters.json; digests are in ${ROOT}/review/digests/; the evidence matrix is ${ROOT}/bibliography/evidence_matrix.md with domain sections in ${ROOT}/bibliography/evidence_matrix/. The integrated report is ${REPORT}.

${HONESTY}

${BLIND}`

const BOUNDED = `This is ONE bounded editorial pass on evidential errors found after the review was finished. Fix what the items name and anything wrong you find while doing so in the same passages; whatever you cannot settle, list in not_applied or residual_concerns: it will be recorded as a known limitation, not triaged again. Other groups edit other files at the same time: edit only the files your group names, and in git diff look only at those files. Do not edit research notes, verification records or the evidence matrix: if one of them is wrong, say so in not_applied with the exact proposed change.`

const LOGS = `Record each change: in a chapter, a "### Editorial pass (${DATE})" sub-heading in its "## Review log" (place it before "### Relation stage" if that sub-heading exists), one line per change, and update the chapter's digest to match; in the report, one sentence per item in "## Method and review note" under a bullet "Editorial pass (${DATE})". Cite only keys in references.bib with verification {verified} or {corrected}; a key you add must already be cited somewhere in the review (grep review/ and reports/), otherwise propose it in not_applied.`

const groupInfo = id => `group ${id} in ${ITEMS} (read the file: its "groups" entry with "id": "${id}" lists the files you may edit and the items)`

phase('Fix')
const fixed = await pipeline(
  GROUPS,
  g => agent(`${CONTEXT}

TASK: you are the fixer for ${groupInfo(g)}. ${BOUNDED}

For each item: read the passages named (and grep your group's files for every other place that states the same matter), the relevant notes and their addenda, the verification records (grep the keys in ${ROOT}/bibliography/verification/), and, where a record is thin and the text is open (PubMed Central, arXiv or alphaXiv, ACL Anthology, publisher page), the primary text. Then make the single correct statement, exact in scope, sample, species, level, Marr tag and status, with keys, and apply it to every place in your group's files that states the matter. Keep each chapter's Summary, tables, Open questions and digest coherent with the change.

${LOGS}

Run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming your files. Return the structured object.`, { label: `fix:${g}`, phase: 'Fix', schema: FIX_SCHEMA }),
  (f, g) => agent(`${CONTEXT}

TASK: you are the independent adversarial checker of the editorial fix to ${groupInfo(g)}. ${BOUNDED}
The fixer reported: ${JSON.stringify(f || 'nothing')}

Check with git diff on your group's files and by reading the changed passages and their sources:
1. Each item was handled: the new statement matches the records and the texts they quote (no inflation of sample, effect, species, generality or level; no deflation either), and it was applied at every place in the group's files that states the matter (grep).
2. Every key is verified or corrected in references.bib; Marr tags are right and any level crossing states its linking inference.
3. Honesty: challenges come with the response; nothing contested is stated as settled; Summary bullets, tables, Open questions and digests follow the change.
4. Nothing outside the items was changed; in particular no line inside a "${HEADING}" section or a "### Relation stage" or "### Relation check" sub-section changed (git diff). Revert any such change. The logs record each change.
Fix problems in place (within the group's files), add a line for each fix under "Adversarial check, editorial pass" in the same logs, then run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming the files. Return the structured object (file: the group id).`, { label: `check:${g}`, phase: 'Check', schema: CHECK_SCHEMA }).then(c => ({ group: g, fix: f, check: c })),
)

phase('Sync')
const sync = await agent(`${CONTEXT}

TASK: the editorial groups (${ITEMS}) have been fixed and checked. Their results: ${JSON.stringify(fixed.filter(Boolean))}

1. Apply each proposal in a "not_applied" list that names a file outside its group with exact wording (for example the report, ${ROOT}/docs/02_glossary.md or ${ROOT}/agenda/research_agenda.md on counterfactual reasoning): check the proposal against the records and the receiving file's current text, apply it if right (adjusting to fit), and log it (chapter: its "### Editorial pass (${DATE})" sub-heading and its digest; report: the "Editorial pass (${DATE})" bullet in "## Method and review note"; agenda: its "## Review note"; glossary: the entry's Status note needs no log). Then grep the report, the agenda, the glossary and every digest for any other statement of the matters the groups changed and align it.
2. For each "matrix_rows" proposal, check it against the chapter text and the records; if right, change the row in the domain section in ${ROOT}/bibliography/evidence_matrix/ with a line in its "### Audit log", copy the row into the assembled ${ROOT}/bibliography/evidence_matrix.md, update the assembled counts and summaries the change affects, and log it in the assembled file's change log. Proposals to edit notes or verification records: apply only clear factual corrections, logged in the note's addendum or the record's note field, then run python3 ${ROOT}/scripts/build_bib.py.
3. Do not touch any "${HEADING}" section or Relation stage/check sub-section.
4. Run python3 ${ROOT}/scripts/validate_repo.py --require-pandoc and fix every ERROR. Return the structured object (file: "sync"; issues: one line per change; residual_concerns: what is still open).`, { label: 'sync', phase: 'Sync', schema: CHECK_SCHEMA })

phase('Relation')
const relation = await agent(`You work in the git repository at ${ROOT}. Read first, and follow: ${ROOT}/CLAUDE.md, ${ROOT}/docs/decisions/ADR-0005-semantics-and-harness-mission.md and ${ROOT}/docs/decisions/ADR-0006-marked-relation-sections.md (binding), and ${ROOT}/semantics/README.md.

This is NOT a blind stage: you may read ${ROOT}/semantics/ (the baseline semantics/claude_fable_semantics.md, never edited; candidate strengthenings in semantics/spec/01; specs 00, 02, 03; semantics/audit/05_owner_additions_audit.md for known defects) and ${ROOT}/src/fable_harness/.

TASK: a blind editorial pass has just corrected evidential text in the chapters, the report, the agenda and possibly the glossary and evidence matrix. See its results: ${JSON.stringify({ fixed: fixed.filter(Boolean), sync })}. Every chapter, the report and the agenda end with a marked section headed "${HEADING}", written before these corrections.

1. Run git diff to see every evidential change. For each changed document, read its relation section and decide whether any statement in it relied on wording, a status, a figure or a citation that has now changed. Do the same for the report's and the agenda's relation sections, which draw on all chapters (for example the Sutter result on unconstrained alignment maps, the status of multi-step counterfactual propagation in adults, and the Mystery Blocksworld figures).
2. Where a relation statement no longer matches the corrected evidential part, rewrite it inside the relation section only: same rules as when it was written (no new empirical claims; no [@key] that the evidential part of the same document does not cite; every CFS statement names its Part and heading and matches the baseline; candidate strengthenings labelled as candidates; harness statements name the spec section or module and function, and say specified or implemented; the kind of bearing stated; Marr levels never equated with the grain index ℓ; report counter-evidence as fully as support). Keep each section within its length cap (chapters 1,000 words, report 2,500, agenda 1,500): cut to make room.
3. Change nothing outside relation sections except one line per changed document: in a chapter, under its "### Relation check" sub-heading in "## Review log" ("Editorial alignment (${DATE}): ..."); in the report, extend the relation sentence in "## Method and review note"; in the agenda, its "## Review note".
4. If no relation statement relied on changed text, change nothing and say so.
5. Run python3 ${ROOT}/scripts/validate_repo.py --require-pandoc and fix every ERROR you caused. Return the structured object (file: "relation"; issues: one line per relation section changed and why; residual_concerns).`, { label: 'relation-align', phase: 'Relation', schema: CHECK_SCHEMA })

return { fixed: fixed.filter(Boolean), sync, relation }
