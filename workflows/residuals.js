export const meta = {
  name: 'symbolic-cognition-residuals',
  description: 'Close the honesty, verification and consistency gaps that chapter reviewers left as residual concerns: triage, verify missing sources into notes and bibliography, rebuild; then patch and independently check each chapter, digest and evidence-matrix row',
  whenToUse: 'After workflows/chapters.js and the evidence matrix; args = {root, title, round: 1|2, stage: "verify"} first, then {root, title, round, stage: "patch", chapters: [ids], matrix: true|false}. Round 2 takes what round 1 left open. Round 3 is {root, title, round: 3, stage: "final"}.',
  phases: [
    { title: 'Triage', detail: 'deduplicate and classify every residual concern' },
    { title: 'Verify', detail: 'one verifier per affected note: find, verify and record missing sources and full-text checks' },
    { title: 'Rebuild', detail: 'rebuild references.bib, re-check new DOIs, validate' },
    { title: 'Patch', detail: 'apply the verified outcomes to each chapter, its digest and the evidence matrix' },
    { title: 'Check', detail: 'an independent adversarial checker per patched file' },
    { title: 'Fix', detail: 'round 3: one fixer per file-disjoint group of hand-triaged items' },
    { title: 'Sync', detail: 'round 3: apply cross-group proposals; align the assembled evidence matrix' },
  ],
}

// LLM-assisted. Round 1 input: workflows/residuals_2026-12-07.json (182 residual concerns
// and dropped findings returned by the chapter writers and reviewers of workflows/chapters.js).
// Round 2 input: workflows/residuals2_2026-12-07.json (what round 1's patchers did not apply
// and its checkers left as residual concerns).
// Round 3 (stage "final"): workflows/residuals3_items_2026-12-07.json, hand-triaged from round 2's
// residual concerns into file-disjoint groups; each group is fixed and then adversarially checked,
// and a sync stage applies cross-group proposals and aligns the assembled evidence matrix.

const A = args || {}
const ROOT = A.root
const TITLE = A.title
const NOTES = `${ROOT}/research_notes/${TITLE}`
const ROUND = A.round || 1
const SUF = ROUND === 1 ? '' : String(ROUND)
const RESIDUALS = `${ROOT}/workflows/residuals${SUF}_2026-12-07.json`
const TRIAGE = `${ROOT}/workflows/residuals${SUF}_triage_2026-12-07.json`
const DATE = '2026-12-07'
const OUTCOMES = `${ROOT}/workflows/residuals${SUF}_verify_outcomes_2026-12-07.json`
const TRIAGE1 = `${ROOT}/workflows/residuals_triage_2026-12-07.json`
const OUTCOMES1 = `${ROOT}/workflows/residuals_verify_outcomes_2026-12-07.json`
const PFILE = ['p90', 'p91', 'p92'][ROUND - 1]
const IDP = ['R', 'S', 'T'][ROUND - 1]
const PASS = ROUND === 1 ? `honesty and verification pass (${DATE})` : `honesty and verification pass, round ${ROUND} (${DATE})`

const BLIND = `BLIND STAGE (ADR-0006, ${ROOT}/docs/decisions/ADR-0006-marked-relation-sections.md). This is evidential work: do not open, read or grep anything under ${ROOT}/semantics/ or ${ROOT}/src/fable_harness/, and never mention CFS, the Claude Fable Semantics, the harness, its modes or semantics/ paths. Because CFS names the semantics, never abbreviate any other term as CFS.`

const HONESTY = `Charter 4.2 (honesty clause) governs this pass: notable challenges, failed replications, critiques and replies must be reported with the symbolic camp's response, whichever side they favour. Charter 4.1 (framing) excludes framing cognition as Bayesian inference, predictive processing, free-energy minimisation, connectionist pattern matching or next-token prediction, but it does NOT exclude reporting such models as targets of refutation or reporting evidence against symbolic-camp claims; content dropped only "for framing reasons" that is in fact a refutation target or counter-evidence should be restored.`

const TRIAGE_SCHEMA = {
  type: 'object',
  properties: {
    items: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string', description: 'R01, R02, ... in round 1; S01, S02, ... in round 2' },
          type: { type: 'string', enum: ['SOURCE', 'CHECK', 'CONSISTENCY', 'NOTES_FIX', 'RESTORE', 'BIB', 'MATRIX', 'DROP'] },
          priority: { type: 'string', enum: ['honesty', 'fidelity', 'consistency', 'minor'] },
          chapters: { type: 'array', items: { type: 'string' }, description: 'chapter ids to patch, e.g. ["07","10","13"]' },
          notes: { type: 'array', items: { type: 'string' }, description: 'note ids whose content or verification records are involved, e.g. ["15"]; the first is where a new source is recorded' },
          description: { type: 'string', description: 'what is wrong and what to do; for SOURCE give every bibliographic detail the concerns give (authors, year, venue, DOI)' },
          resolution: { type: 'string', description: 'for CONSISTENCY and RESTORE: the statement every chapter should make, with keys; for DROP: why no action' },
          from: { type: 'array', items: { type: 'number' }, description: 'indexes (0-based) of the residual entries this item covers' },
        },
        required: ['id', 'type', 'priority', 'chapters', 'notes', 'description', 'resolution', 'from'],
      },
    },
  },
  required: ['items'],
}
const VERIFY_SCHEMA = {
  type: 'object',
  properties: {
    note: { type: 'string' },
    outcomes: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string' },
          result: { type: 'string', enum: ['added', 'checked_confirmed', 'checked_corrected', 'not_found', 'unverifiable', 'notes_fixed', 'resolved'] },
          keys: { type: 'array', items: { type: 'string' }, description: 'bibliography keys added or affected' },
          finding: { type: 'string', description: '<= 80 words: what the source shows or what the check found, with Marr level' },
        },
        required: ['id', 'result', 'keys', 'finding'],
      },
    },
  },
  required: ['note', 'outcomes'],
}
const REBUILD_SCHEMA = {
  type: 'object',
  properties: { n_entries: { type: 'number' }, new_keys: { type: 'array', items: { type: 'string' } }, problems: { type: 'array', items: { type: 'string' } } },
  required: ['n_entries', 'new_keys', 'problems'],
}
const PATCH_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    applied: { type: 'array', items: { type: 'string' }, description: 'one line per item id: what changed' },
    not_applied: { type: 'array', items: { type: 'string' }, description: 'item id and why' },
  },
  required: ['file', 'applied', 'not_applied'],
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

const CONTEXT = `You work in the git repository at ${ROOT} on an exhaustive academic literature review of symbolic representation across human reasoning, non-human cognition and non-reasoning artificial systems. Follow ${ROOT}/docs/00_research_charter.md (sections 4 and 5) and ${ROOT}/docs/01_protocol.md (sections 3 and 4). Notes are in "${NOTES}/" (quote the path; a file name starts with its two-digit id). Verification records are JSON arrays in ${ROOT}/bibliography/verification/ (see any existing file for the fields); the bibliography ${ROOT}/bibliography/references.bib is generated from them by python3 ${ROOT}/scripts/build_bib.py. Chapters are listed in ${ROOT}/workflows/chapters.json; digests are in ${ROOT}/review/digests/; the evidence matrix is ${ROOT}/bibliography/evidence_matrix.md with domain sections in ${ROOT}/bibliography/evidence_matrix/.

${HONESTY}

${BLIND}`

// ---------------------------------------------------------------------------------------
if (A.stage === 'verify') {
  phase('Triage')
  const triage = await agent(`${CONTEXT}

TASK: triage the residual concerns in ${RESIDUALS}. ${ROUND === 1
  ? 'It is a JSON array of 182 entries, each {stage, chapter, kind, text}, returned by the writers ("dropped_findings") and reviewers ("residual_concerns") of the fourteen chapters.'
  : `It is a JSON array of entries, each {chapter, kind, text}, that round 1 of this pass left open: items its chapter and matrix patchers did not apply ("not_applied") and concerns its independent checkers raised ("residual_concerns"). Round 1's triage is ${TRIAGE1} (ids R01...) and its verifiers' outcomes are ${OUTCOMES1}; the chapters, digests, notes (with their "Addendum: honesty and verification pass" sections) and verification records already contain round 1's changes. Number this round's items S01, S02, ...`} Read all of them.

Group duplicates (the same missing source is often reported by several chapters) and classify each group:
- SOURCE: a specific work (a failed replication, critique, reply, challenge study, published comment, correction notice) that is missing from the notes and references.bib, or present only as unverifiable, and that should be verified and added. Include works the concerns describe without full details (for example "the PKMzeta-knockout studies") and say what to look for.
- CHECK: a claim in a chapter that rests on a thin record (abstract-only, search-excerpt-only, not_checked) and needs a full-text or primary-source check.
- CONSISTENCY: chapters that state the same matter differently, or a chapter that contradicts a verification record or a correction. Give the correct statement in resolution, after checking the notes and records yourself.
- NOTES_FIX: a correction confined to a notes file or a verification record (for example a note that still states a claim its verifier corrected).
- RESTORE: content a writer omitted on framing or scope grounds that the charter permits and the brief needs (see the honesty and framing rules above).
- BIB: bibliography hygiene with no change to what any text claims: duplicate keys or duplicate verification records for the same work (name the canonical key, usually the one with the canonical DOI, and every duplicate), or a check made at the chapter stage that is not yet stored in the verification record or note it rests on (name the record and what to add).
- MATRIX: an evidence-matrix row whose Strength or Status cell no longer matches the chapters. Check the current matrix first: a concurrent matrix pass may already have fixed it.
- DROP: length, line wrapping, style, cross-reference wording, or concerns already resolved in the current files (check with grep). Give the reason in resolution; every entry must be covered by some item, so nothing is silently dropped.${ROUND === 1 ? '' : ' Chapter length above the brief\'s target is a DROP: the pass does not cut honesty material, and the overrun is recorded as an accepted deviation. A source that stays unreadable after round 1 and is already flagged as such in the text is a DROP unless a new route to the text is named.'}

For each item list the chapters to patch (every chapter that states the matter, found by grep across ${ROOT}/review/*.md, not only the chapter that reported it) and the notes involved (the first note is where a new source is recorded: the note whose topic it belongs to).${ROUND === 1 ? '' : ' For a CONSISTENCY item, do not settle the common statement yourself: state the disagreement precisely (which chapters say what) and leave resolution as "to be settled by the verifier"; the verifier of its first note checks the sources and writes it.'}

Write the items as JSON to ${TRIAGE} (an object {"items": [...]}) and return the same object.`, { label: 'triage', phase: 'Triage', schema: TRIAGE_SCHEMA, effort: 'high' })

  if (!triage) return { error: 'triage failed' }
  const work = triage.items.filter(i => (ROUND === 1 ? ['SOURCE', 'CHECK', 'NOTES_FIX'] : ['SOURCE', 'CHECK', 'NOTES_FIX', 'CONSISTENCY']).includes(i.type))
  const byNote = {}
  for (const it of work) {
    const n = (it.notes && it.notes[0]) || 'misc'
    ;(byNote[n] = byNote[n] || []).push(it)
  }
  const groups = Object.entries(byNote).sort((a, b) => a[0].localeCompare(b[0]))
  log(`Triage: ${triage.items.length} items; ${work.length} to verify in ${groups.length} notes; ${triage.items.filter(i => i.type === 'DROP').length} dropped with reasons`)

  phase('Verify')
  const verified = await pipeline(groups, ([note, items]) => agent(`${CONTEXT}

TASK: you are the verifier for note ${note} in this honesty and verification pass. Handle these items (from ${TRIAGE}):
${JSON.stringify(items, null, 1)}

For each SOURCE item: find the exact work(s) with Crossref, OpenAlex or PubMed (curl), or the publisher's page; confirm authors, year, title, venue and DOI; read the abstract, and the full text where it is open. Record what the work shows, exactly and without inflation.
For each CHECK item: read the full text or the primary source (open-access copy, PubMed Central, arXiv or alphaXiv, publisher page) and confirm or correct the claim.
For each NOTES_FIX item: make the correction.${ROUND === 1 ? '' : `
For each CONSISTENCY item: read the notes, records and, where they are open, the primary texts; write the single statement every chapter should make (exact scope, sample, species, level and status, with keys), and give it in "finding" (up to 150 words for these) and in the note addendum. Say which chapters' current wording is wrong and how.`}

RECORDING (you are the only agent writing these files, so there are no edit conflicts):
1. Verification records for new works go in ${ROOT}/bibliography/verification/<note file stem>_${PFILE}.json (${PFILE} marks this ${PASS}; create it, or append if it exists). Use the existing record fields; status verified, corrected, unverifiable or not_found; claim_fidelity for the claim as you will state it in the note; a note field quoting the abstract or text that supports it. Keys follow the repository pattern (firstauthorYEARfirstword, lower case); check with grep that a new key does not already exist in references.bib for a different work.
2. Corrections to existing records (a CHECK that changes fidelity or detail): edit that record in place and say what changed in its note field.
3. ${ROUND === 1 ? `Append to the note "${NOTES}/${note}_*.md" a section "## Addendum: honesty and verification pass (${DATE})" (create it once, at the end of the file before "## Sources" if that section exists, otherwise at the end),` : `In the note "${NOTES}/${note}_*.md", add a sub-section "### Round 2" at the end of its "## Addendum: honesty and verification pass (${DATE})" section (create that section, before "## Sources" if it exists, if the note has none),`} with one entry per item: the finding stated as the notes state findings (claim, [Marr:X] tag, [@key] citations, and for a challenge the symbolic camp's response where one exists, cited), and for a CHECK the outcome. Add new works to the note's "## Sources" list if it has one.
Do not edit chapters, digests or the evidence matrix (a later stage does). Return the structured object.`, { label: `verify:${note}`, phase: 'Verify', schema: VERIFY_SCHEMA }))

  phase('Rebuild')
  const rebuild = await agent(`${CONTEXT}

TASK: rebuild the bibliography after a verification pass that wrote new records to ${ROOT}/bibliography/verification/*_${PFILE}.json and corrected some existing records.${ROUND === 1 ? '' : `
0. First apply the BIB items in ${TRIAGE}. For duplicate keys of one work: keep the canonical key's record, merge into it any check or note the duplicate record carries, delete the duplicate record, and replace every use of the duplicate key (grep ${ROOT}/review, ${ROOT}/reports, ${ROOT}/agenda, ${ROOT}/bibliography/evidence_matrix* and "${NOTES}/") with the canonical key, changing nothing else. For checks not yet stored: add them to the named record's note field (quote the text and say where it was read) or to the note's addendum. Then do steps 1 to 4.`}
1. Run python3 ${ROOT}/scripts/build_bib.py and fix every problem it reports in the JSON records (not in the generated .bib).
2. For every new key (compare the generated references.bib with git show HEAD:bibliography/references.bib), check the DOI and title against Crossref with curl, and fix mismatches in the JSON; then rebuild.
3. Run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR that concerns the bibliography or the notes.
4. ${ROUND === 1 ? `Add a short "## Honesty and verification pass (${DATE})" section to ${ROOT}/bibliography/README.md: what the p90 files are, how many records were added or corrected, and the updated counts by status.` : `Extend the "## Honesty and verification pass (${DATE})" section of ${ROOT}/bibliography/README.md with a round 2 paragraph: what the p91 files are, the duplicates merged, the records added or corrected, and the updated counts by status.`}
Return the structured object.`, { label: 'rebuild', phase: 'Rebuild', schema: REBUILD_SCHEMA })

  return { triage_counts: triage.items.reduce((m, i) => { m[i.type] = (m[i.type] || 0) + 1; return m }, {}), verified: verified.filter(Boolean), rebuild }
}

// ---------------------------------------------------------------------------------------
if (A.stage === 'patch') {
  const IDS = A.chapters || []
  const targets = IDS.map(id => ({ kind: 'chapter', id })).concat(A.matrix ? [{ kind: 'matrix', id: 'matrix' }] : [])

  const patchPrompt = t => `${CONTEXT}

TASK: apply the outcomes of the ${PASS} to ${t.kind === 'chapter'
    ? `chapter ${t.id} (the file named by "id": "${t.id}" in ${ROOT}/workflows/chapters.json) and its digest ${ROOT}/review/digests/${t.id}_digest.md`
    : `the evidence matrix: its domain sections in ${ROOT}/bibliography/evidence_matrix/ and the assembled ${ROOT}/bibliography/evidence_matrix.md`}.

Inputs: the triage in ${TRIAGE} (items whose "chapters" list ${t.kind === 'chapter' ? `contains "${t.id}"` : 'is non-empty and that bear on a matrix row, and every item of type MATRIX'}; skip any item whose "status" is "not_verified" and make no change for it); the verifiers' outcomes in ${OUTCOMES} (per item id: result, keys and finding; each verifier's "report" also lists points the chapters must act on, read those that name your items); the "## Addendum: honesty and verification pass (${DATE})" sections at the end of the notes in "${NOTES}/" (grep for them${ROUND === 1 ? '' : '; this round\'s entries are under "### Round 2"'}); the new and corrected records in ${ROOT}/bibliography/verification/*_${PFILE}.json and the rebuilt references.bib.

For each relevant item:
- SOURCE with result added: integrate the finding where the matter is discussed, as a challenge, failed replication, critique or reply, with the response where one exists, and adjust strength language (and, in the matrix, the Strength and Status cells) to match. Cite only keys now in references.bib with verification {verified} or {corrected}.
- SOURCE not found or unverifiable: leave the text, but make sure no claim relies on the missing work.
- CHECK: correct the claim if the check corrected it; remove hedges the check made unnecessary.
- CONSISTENCY: make the text state the resolution${ROUND === 1 ? '' : ' (in round 2, the verifier\'s finding for the item in the outcomes file)'}.
- MATRIX (matrix target only): align the Strength and Status cells and the row text with the chapters.
- RESTORE: restore the content in the permitted form (as a refutation target or as counter-evidence).
Keep the argument coherent: change the Summary, Open questions, tables and any thesis sentence that the new evidence affects. ${t.kind === 'chapter' ? `Update the digest to match the chapter (claims, strength labels, challenges). Add to the chapter's "## Review log" a sub-heading "### ${PASS[0].toUpperCase() + PASS.slice(1)}" with one line per change.` : 'Append to each changed domain section\'s "### Audit log" one line per change, and update the assembled matrix\'s affected rows, counts, strongest-counter-evidence and criteria-coverage sections.'} Do not add a relation section. Run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming your files. Return the structured object.`

  const checkPrompt = (t, p) => `${CONTEXT}

TASK: you are an independent adversarial checker of the patch made by the ${PASS} to ${t.kind === 'chapter' ? `chapter ${t.id} (see ${ROOT}/workflows/chapters.json) and ${ROOT}/review/digests/${t.id}_digest.md` : 'the evidence matrix (sections and assembled file)'}. The patcher reported: ${JSON.stringify(p || 'nothing')}

Check with git diff and by reading the changed passages:
1. Every new or changed claim matches the note addendum and the verification record it cites (no inflation of sample, effect, species, generality or level); every key is verified or corrected in references.bib.
2. Every item in ${TRIAGE} that lists ${t.kind === 'chapter' ? `chapter "${t.id}"` : 'a matrix row'} (CONSISTENCY and RESTORE items included) and every relevant outcome in ${OUTCOMES} has been applied, or the patcher said why not; apply any that were missed.
3. Honesty: challenges are stated with the response; nothing contested is stated as settled; strength language and Summary bullets follow the new evidence.
4. Nothing outside the pass's items was changed; the argument still reads coherently; Marr tags are correct.
Fix problems in place, then run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming the files. Return the structured object.`

  phase('Patch')
  const out = await pipeline(
    targets,
    t => agent(patchPrompt(t), { label: `patch:${t.id}`, phase: 'Patch', schema: PATCH_SCHEMA }),
    (p, t) => agent(checkPrompt(t, p), { label: `check:${t.id}`, phase: 'Check', schema: CHECK_SCHEMA }).then(c => ({ id: t.id, patch: p, check: c })),
  )
  return out.filter(Boolean)
}

// ---------------------------------------------------------------------------------------
if (A.stage === 'final') {
  const ITEMS = `${ROOT}/workflows/residuals3_items_${DATE}.json`
  const GROUPS = A.groups || ['A', 'B', 'C']
  const FINAL = `This is round 3, the FINAL round of the pass. Fix what the items name and anything wrong that you find while doing so; whatever you cannot settle, list in not_applied or residual_concerns: it will be recorded as a known limitation, not triaged again. Other groups edit other files at the same time: edit only the files your group names, and in git diff look only at those files.`
  const LOGS = `Record each change: in a note, a "### Round 3" sub-section at the end of its "## Addendum: honesty and verification pass (${DATE})" section (create the addendum before "## Sources" if the note has none); in a chapter, a "### Honesty and verification pass, round 3 (${DATE})" sub-heading in its "## Review log", one line per change, and update its digest to match; in a matrix domain section, one line per change in its "### Audit log". A corrected or extended verification record is edited in place (say what changed in its note field); a new work gets a record in ${ROOT}/bibliography/verification/<note file stem>_${PFILE}.json, and after any record change run python3 ${ROOT}/scripts/build_bib.py and check new DOIs against Crossref with curl. Cite only keys in references.bib with verification {verified} or {corrected}. Do not edit the assembled ${ROOT}/bibliography/evidence_matrix.md (the sync stage does): list every domain-row change in "matrix_rows".`
  const FIX_SCHEMA = {
    type: 'object',
    properties: {
      group: { type: 'string' },
      applied: { type: 'array', items: { type: 'string' }, description: 'one line per item id: what changed, in which files' },
      not_applied: { type: 'array', items: { type: 'string' }, description: 'item id and why; for a change in another group\'s file, the file, location and exact proposed wording' },
      matrix_rows: { type: 'array', items: { type: 'string' }, description: 'domain-section row ids changed, with the new Strength and Status cells' },
    },
    required: ['group', 'applied', 'not_applied', 'matrix_rows'],
  }
  const groupInfo = id => `group ${id} in ${ITEMS} (read the file: its "groups" entry with "id": "${id}" lists the files you may edit and the items)`

  phase('Fix')
  const fixed = await pipeline(
    GROUPS,
    g => agent(`${CONTEXT}

TASK: you are the fixer for ${groupInfo(g)}. ${FINAL}

For each item: read the chapters' current text, the notes (their addenda, including "### Round 2" entries), the verification records in ${ROOT}/bibliography/verification/ (grep the keys), round 2's triage ${ROOT}/workflows/residuals2_triage_${DATE}.json and outcomes ${ROOT}/workflows/residuals2_verify_outcomes_${DATE}.json where the item cites an S-number, and, where a record is thin and the text is open (PubMed Central, arXiv or alphaXiv, ACL Anthology, publisher page), the primary text. Then make the single correct statement, exact in scope, sample, species, level, Marr tag and status, with keys, and apply it to every place in your group's files that states the matter (find them with grep, not memory). Keep each chapter's Summary, tables, Open questions and digest coherent with the change. Report challenges with the response where one exists (charter 4.2); do not state anything contested as settled.

${LOGS}

Run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming your files. Return the structured object.`, { label: `fix:${g}`, phase: 'Fix', schema: FIX_SCHEMA }),
    (f, g) => agent(`${CONTEXT}

TASK: you are the independent adversarial checker of the round 3 fix to ${groupInfo(g)}. ${FINAL}
The fixer reported: ${JSON.stringify(f || 'nothing')}

Check with git diff on your group's files and by reading the changed passages:
1. Each item was handled: the new statement matches the records and the texts they quote (no inflation of sample, effect, species, generality or level; no deflation either), and it was applied at every place in the group's files that states the matter (grep).
2. Every key is verified or corrected in references.bib; Marr tags are right and any level crossing states its linking inference.
3. Honesty: challenges come with the response; nothing contested is stated as settled; Summary bullets, tables, Open questions and digests follow the change.
4. Nothing outside the items was changed, and the logs record each change.
Fix problems in place (within the group's files), add a line for each fix to the same logs under "Adversarial check, round 3", then run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming the files. Return the structured object (file: the group id).`, { label: `check:${g}`, phase: 'Check', schema: CHECK_SCHEMA }).then(c => ({ group: g, fix: f, check: c })),
  )

  phase('Sync')
  const sync = await agent(`${CONTEXT}

TASK: the round 3 groups (${ITEMS}) have been fixed and checked. Their results: ${JSON.stringify(fixed.filter(Boolean))}

1. Apply each proposal in a "not_applied" list that names another group's file with exact wording (for example chapter 00 or 10 sentences on lampinen2024can from group B): check the proposal against the records and the receiving chapter's current text, apply it if right (adjusting to fit the surrounding argument), update that chapter's digest to match, and log it under that chapter's "### Honesty and verification pass, round 3 (${DATE})" sub-heading.
2. Align the assembled ${ROOT}/bibliography/evidence_matrix.md with the domain sections in ${ROOT}/bibliography/evidence_matrix/: for every row in "matrix_rows" (and every domain row changed since the last commit: git diff -- bibliography/evidence_matrix/), copy the row's current cells into the assembled file, and update the assembled file's Strength and Status counts, strongest-counter-evidence and criteria-coverage sections where the change affects them. Log the sync in the assembled file's audit or change log in the same style as earlier rounds.
3. Run python3 ${ROOT}/scripts/build_bib.py (so references.bib reflects every record the groups changed), then python3 ${ROOT}/scripts/validate_repo.py --require-pandoc, and fix every ERROR. Return the structured object (file: "sync"; issues: one line per change; residual_concerns: what is still open).`, { label: 'sync', phase: 'Sync', schema: CHECK_SCHEMA })

  return { fixed: fixed.filter(Boolean), sync }
}

return { error: 'args.stage must be "verify", "patch" or "final"' }
