export const meta = {
  name: 'symbolic-cognition-bibliography',
  description: 'Merge verification records into a verified BibTeX bibliography with a reproducible script, re-check it against Crossref, then audit the result independently',
  whenToUse: 'Layer-2 assembly for the symbolic-cognition review; args = {root, title}. Run before workflows/evidence.js and workflows/chapters.js.',
  phases: [
    { title: 'Bibliography', detail: 'scripts/build_bib.py merges verification JSON into references.bib; verify_bib.py re-checks DOIs' },
    { title: 'Audit', detail: 'independent check of merged entries, key collisions and Crossref mismatches' },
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
const AUDIT_SCHEMA = {
  type: 'object',
  properties: {
    checked: { type: 'number' },
    fixed: { type: 'array', items: { type: 'string' }, description: 'one line per fix' },
    remaining_problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['checked', 'fixed', 'remaining_problems'],
}

phase('Bibliography')
const bib = await agent(`You are assembling the verified bibliography of an academic literature review in the git repository at ${ROOT}.

Read ${ROOT}/docs/01_protocol.md (sections 3.2 and 4) first.

INPUT. Every JSON file in ${ROOT}/bibliography/verification/ is an array of per-citation verification records produced by verifier agents (fields: key, entry_type, authors, year, title, venue, volume, issue, pages, publisher, doi, url, peer_reviewed, status, claim_fidelity, evidence_url, note). There are about 2,600 records for about 2,100 distinct keys from 21 notes files in "${NOTES}/" (quote the path); about 300 keys occur in more than one file.

TASK.
1. Write a reproducible Python 3 script ${ROOT}/scripts/build_bib.py (standard library only, with a module docstring and front-matter-style header comment saying it is LLM-assisted) that reads all verification JSON, merges records by key and writes ${ROOT}/bibliography/references.bib. Merge rules: if one key appears in several files for the SAME work (compare normalised titles), merge into one entry, preferring a record with status verified or corrected, then one with a DOI, then the most complete; take the most conservative claim fidelity (misrepresented > partially > supported > not_checked) for the fidelity field. If one key names DIFFERENT works, the script must report the collision; resolve each by giving the later work a suffixed key (a, b, ...) and update that key in the notes file that uses it for that work (the only edit you may make to notes files; also update the key in that note's verification JSON so the script stays reproducible). If one work appears under different keys, keep all keys as entries (chapters may cite either) and list them in bibliography/README.md.
2. BibTeX format: one field per line, each value on a single line in braces (scripts/validate_repo.py parses field = {value}, per line). Entry types: article (journal), inproceedings (booktitle), incollection (booktitle, editor if known, publisher), book (publisher), phdthesis (school), misc (preprints, reports, op-eds; put the archive or outlet in howpublished). Fields: author ("Family, Given and Family, Given"; use "and others" only if the record does), title (protect acronyms and proper nouns with braces), year, venue fields, volume, number, pages, doi (bare), url. Custom fields: verification = {verified|corrected|unverifiable}, fidelity = {supported|partially|misrepresented|not_checked}, and note = {preprint} or {non-peer-reviewed} where applicable. EXCLUDE records with status not_found. Escape LaTeX special characters (&, %, #, _ outside url and doi fields). Sort entries by key.
3. Run the script, then: python3 ${ROOT}/scripts/validate_repo.py (checks the bib parses and has no duplicate keys; fix every bibliography ERROR) and python3 ${ROOT}/scripts/verify_bib.py (re-checks every DOI and title against Crossref and writes bibliography/verify_bib_report.md; this takes a while, run it in the background or with a long timeout). For every 'mismatch' or 'doi-not-found' row, investigate with curl against Crossref or OpenAlex and fix the underlying verification JSON record (wrong DOI, wrong year, title variant), then re-run build_bib.py; if a DOI cannot be confirmed, remove it and keep the entry only if the work itself is confirmed. Re-run until no fixable mismatch or doi-not-found rows remain. 'no-record' is normal for books and chapters.
4. Write ${ROOT}/bibliography/README.md: what the files are; counts by verification status and by fidelity; the excluded not_found citations (key, what was claimed, which notes); the unverifiable entries; works that appear under more than one key; key collisions resolved; and how to rebuild and re-check (python3 scripts/build_bib.py; make validate; make verify-bib).

Return the structured object.`, { label: 'bibliography', phase: 'Bibliography', schema: BIB_SCHEMA })

phase('Audit')
const audit = await agent(`You are independently auditing the bibliography of an academic literature review in the git repository at ${ROOT}. A previous agent built ${ROOT}/bibliography/references.bib from the verification records in ${ROOT}/bibliography/verification/ with ${ROOT}/scripts/build_bib.py, and re-checked it against Crossref (report: ${ROOT}/bibliography/verify_bib_report.md). It reported: ${JSON.stringify(bib)}

Check, and fix what is wrong (fix the verification JSON and re-run python3 ${ROOT}/scripts/build_bib.py, so the build stays reproducible):
1. Every key cited anywhere in the notes ("${NOTES}/", quote the path) as [@key] or @key that is not in references.bib: is it a not_found exclusion, a renamed collision key that the notes were not updated for, or a verification record that was never written? List them all (grep -o '@[A-Za-z0-9_:-]*' across the notes).
2. A random sample of 40 entries (use python random with seed 7 over the sorted keys): authors, year, title and venue match Crossref or OpenAlex (curl). Report and fix mismatches.
3. Remaining 'mismatch' or 'doi-not-found' rows in verify_bib_report.md: confirm each is a genuine variant (for example a translated or subtitled title) or fix it.
4. BibTeX hygiene: braces balanced, no unescaped & or % outside url/doi, entry types sensible, no empty required fields. Run python3 ${ROOT}/scripts/validate_repo.py and fix every bibliography ERROR.
Update ${ROOT}/bibliography/README.md with an "Audit" section (date 2026-12-05, what was checked, what was fixed). Return the structured object.`, { label: 'bib-audit', phase: 'Audit', schema: AUDIT_SCHEMA })

return { bib, audit }
