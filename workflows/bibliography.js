export const meta = {
  name: 'symbolic-cognition-bibliography',
  description: 'Merge verification records into a verified BibTeX bibliography, re-check it against Crossref, then build the evidence matrix',
  whenToUse: 'Layer-2 assembly for the symbolic-cognition review; args = {root, title}',
  phases: [
    { title: 'Bibliography', detail: 'merge verification JSON into references.bib and re-check DOIs' },
    { title: 'Evidence matrix', detail: 'one table of landmark paradigms with strength ratings' },
  ],
}

const A = args || {}
const ROOT = A.root
const TITLE = A.title
const NOTES = `${ROOT}/research_notes/${TITLE}`

const BIB_SCHEMA = {
  type: 'object',
  properties: {
    n_entries: { type: 'number' },
    by_status: { type: 'object', additionalProperties: { type: 'number' } },
    key_collisions_fixed: { type: 'array', items: { type: 'string' } },
    crossref_mismatches_fixed: { type: 'array', items: { type: 'string' } },
    excluded_not_found: { type: 'array', items: { type: 'string' } },
    notes: { type: 'string' },
  },
  required: ['n_entries', 'by_status', 'key_collisions_fixed', 'crossref_mismatches_fixed', 'excluded_not_found', 'notes'],
}
const MATRIX_SCHEMA = {
  type: 'object',
  properties: {
    n_rows: { type: 'number' },
    by_strength: { type: 'object', additionalProperties: { type: 'number' } },
    strongest: { type: 'array', items: { type: 'string' }, description: 'the 10 strongest rows, one line each' },
  },
  required: ['n_rows', 'by_strength', 'strongest'],
}

phase('Bibliography')
const bib = await agent(`You are assembling the verified bibliography of an academic literature review in the git repository at ${ROOT}.

Read ${ROOT}/CLAUDE.md and ${ROOT}/docs/01_protocol.md (sections 3.2 and 4) first.

INPUT. Every JSON file in ${ROOT}/bibliography/verification/ is an array of per-citation verification records produced by verifier agents (fields: key, entry_type, authors, year, title, venue, volume, issue, pages, publisher, doi, url, peer_reviewed, status, claim_fidelity, evidence_url, note). The notes they verified are in "${NOTES}/" (quote the path).

TASK.
1. Merge all records by key. If one key appears in several files for the SAME work, merge into one entry, preferring the record with status verified or corrected and with a DOI. If one key is used for DIFFERENT works (different titles), give the later one a suffixed key (a, b, ...) and update that key in the notes file that uses it for that work; this is the only edit you may make to notes files. If one work appears under different keys, keep the protocol-conformant key and leave the others as entries too, unless you can safely update the notes; record what you did.
2. Write ${ROOT}/bibliography/references.bib in BibTeX. One field per line, each value on a single line in braces. Map entry types: article (journal), inproceedings (booktitle), incollection (booktitle, editor if known, publisher), book (publisher), misc (preprints, reports, op-eds; put the archive or outlet in howpublished). Include author (as "Family, Given and Family, Given"), title (protect acronyms and proper nouns with braces), year, venue fields, volume, number, pages, doi (bare, no https prefix), url. Add custom fields: verification = {verified|corrected|unverifiable}, fidelity = {supported|partially|misrepresented|not_checked}, and note = {preprint} or {non-peer-reviewed} where applicable. EXCLUDE records with status not_found. Escape LaTeX special characters (&, %, _ outside URLs/DOIs).
3. Run: python3 ${ROOT}/scripts/validate_repo.py (checks the bib parses and has no duplicate keys) and python3 ${ROOT}/scripts/verify_bib.py (re-checks every DOI and title against Crossref; writes bibliography/verify_bib_report.md). For every 'mismatch' or 'doi-not-found' row, investigate with curl against Crossref or OpenAlex and fix the entry (wrong DOI, wrong year, title variant); if the DOI cannot be confirmed, remove the DOI and keep the entry's status only if the work itself is confirmed. Re-run until no mismatch or doi-not-found rows remain that you can fix. 'no-record' is normal for books and chapters.
4. Write ${ROOT}/bibliography/README.md: what the files are, counts by verification status and by fidelity, the list of excluded not_found citations (key, what was claimed, which notes), the list of unverifiable entries, and how to re-run the checks.

Return the structured object.`, { label: 'bibliography', phase: 'Bibliography', schema: BIB_SCHEMA })

phase('Evidence matrix')
const matrix = await agent(`You are building the evidence matrix for an academic literature review on symbolic representation across human reasoning, non-human cognition and artificial systems, in the git repository at ${ROOT}.

Read ${ROOT}/CLAUDE.md, ${ROOT}/docs/00_research_charter.md and ${ROOT}/docs/01_protocol.md first. Then read the "Landmark papers and paradigms" tables and key findings of every notes file in "${NOTES}/" (quote the path), and use ${ROOT}/bibliography/references.bib.

Write ${ROOT}/bibliography/evidence_matrix.md with YAML front matter (title, status: draft, date: 2026-12-05, sources: [all note ids], method: LLM-assisted, see workflows/bibliography.js).

Content:
1. A short rubric. Criterion columns: which property of symbolic representation each paradigm bears on (D discreteness, V operations over variables / algebraic rules, RF role-filler independence or binding, H hierarchical compositionality or recursion, S systematicity or out-of-distribution generalisation, I truth-preserving inference, M addressable memory). Strength rating: A = replicated across labs or species with a decisive manipulation; B = strong single study, or replicated with caveats; C = contested, failed replication, or open to a well-supported alternative reading.
2. One table per domain: animal navigation and timing; animal number, relations and logic; comparative sequence and syntax; infant core knowledge; human language and its neurobiology; human singularity (bootstrapping, language-thought, recursion, mentalising, counterfactuals); neural implementation and memory; reasoning boundary and failures of subsymbolic systems; formal versus functional competence and impossible languages; neurosymbolic and planning; mechanistic tests. Columns: Paradigm | Citation(s) | Population or system | Manipulation | Result | What it shows about symbols | Criteria | Marr | Strength | Status.
3. Cite with pandoc keys and ONLY keys present in references.bib with verification {verified} or {corrected}; drop rows that lack such a key.
4. Close with "## Strongest evidence by Marr level": for each level, the five strongest rows and one sentence each on why.
Keep the framing rules of charter section 4: associationist or statistical alternatives appear only as targets of refutation; but the Strength and Status columns must honestly record contested and failed-replication cases.

Return the structured object.`, { label: 'evidence-matrix', phase: 'Evidence matrix', schema: MATRIX_SCHEMA })

return { bib, matrix }
