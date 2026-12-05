export const meta = {
  name: 'symbolic-cognition-chapters',
  description: 'Draft literature-review chapters from verified notes, then adversarially review and fix each one',
  whenToUse: 'Layer-3 synthesis for the symbolic-cognition review; args = {root, title, chapters: [chapter ids from workflows/chapters.json]}',
  phases: [
    { title: 'Draft', detail: 'one writer per chapter, citing only verified bibliography keys' },
    { title: 'Review', detail: 'a fresh adversarial reviewer per chapter checks framing, citation fidelity and Marr levels, and fixes in place' },
  ],
}

const A = args || {}
const ROOT = A.root
const TITLE = A.title
const NOTES = `${ROOT}/research_notes/${TITLE}`
const IDS = A.chapters || []

const DRAFT_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    word_count: { type: 'number' },
    n_citations: { type: 'number' },
    summary: { type: 'string', description: '<= 120 words' },
    dropped_findings: { type: 'array', items: { type: 'string' }, description: 'important findings from the notes left out for lack of a verified citation' },
  },
  required: ['file', 'word_count', 'n_citations', 'summary', 'dropped_findings'],
}
const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    issues: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          type: { type: 'string', enum: ['framing', 'honesty', 'citation', 'claim_fidelity', 'marr', 'coverage', 'argument', 'style', 'validation'] },
          description: { type: 'string', description: '<= 40 words, including the fix applied' },
        },
        required: ['type', 'description'],
      },
    },
    residual_concerns: { type: 'array', items: { type: 'string' } },
  },
  required: ['file', 'issues', 'residual_concerns'],
}

function common() {
  return `Read first, and follow: ${ROOT}/CLAUDE.md; ${ROOT}/docs/00_research_charter.md; ${ROOT}/docs/01_protocol.md (sections 1, 3.1, 3.2 and 5); ${ROOT}/docs/03_search_plan.md.
Notes live in "${NOTES}/" (the path has spaces; quote it). A note's file name starts with its two-digit id. Verification records are in ${ROOT}/bibliography/verification/ and the merged bibliography is ${ROOT}/bibliography/references.bib.`
}

function draftPrompt(id) {
  return `You are writing ONE chapter of an exhaustive academic literature review and theoretical synthesis on symbolic representation across human reasoning, non-human cognition and non-reasoning artificial systems, in the git repository at ${ROOT}.

${common()}

YOUR CHAPTER is the entry with "id": "${id}" in ${ROOT}/workflows/chapters.json: it gives the output file, title, the ids of the notes to draw on ("notes": primary sources, read them in full before writing; "secondary_notes": list their headings with grep '^#' and read in full the sections relevant to your brief), the brief, and a target length. If "skim_all_notes" is true, also skim the relevant sections of every other notes file. Notes 14 to 21 come from a gap-research round and were written to fill gaps in notes 01 to 13: integrate their findings into the chapter's argument rather than appending them as a separate section, and where a gap note qualifies or corrects a claim in an earlier note, follow the gap note and say so.

CITATIONS. Use pandoc citations ([@key], several as [@key1; @key2]). Cite ONLY keys that exist in references.bib with verification = {verified} or {corrected}; check each key there (grep) before using it. If a finding in the notes rests only on a key that is missing, unverifiable or not_found, leave the finding out (and list it in dropped_findings) unless another verified key supports it. Respect every correction recorded in the verification records and every [corrected by verifier] note.

WRITING.
- Front matter: title; chapter: "${id}"; status: draft; date: 2026-12-05; sources: [list of note ids used]; method: LLM-assisted synthesis, see workflows/chapters.js.
- Argue, do not list. Each section states a thesis, gives the strongest evidence (paradigm, species or population, manipulation, result), names the Marr level, presents challenges and the symbolic camp's responses, and ends with the open problem.
- Tag substantive claims inline with [Marr:C], [Marr:A] or [Marr:I] (combined as [Marr:A/I] with the linking inference stated). Never infer a computational-level conclusion from implementational facts, or the reverse, without stating the linking argument.
- Framing (charter section 4.1): never frame any intelligence as Bayesian inference, predictive processing, free-energy minimisation, connectionist pattern matching or next-token prediction; no scaling narratives; no autocomplete deflationism. Associationist or statistical models appear only as targets of symbolic-camp refutations, briefly. Honesty clause (4.2): report notable challenges and failed replications with the response.
- Use tables where they help (paradigms, positions). Cross-reference other chapters as "Chapter NN".
- End with "## Summary" (5 to 8 bullets stating conclusions with their Marr level) and "## Open questions" (each phrased so an experiment or proof could settle it). Do not write a reference list; pandoc generates it.
- Precise academic English; define technical terms on first use. Meet the target length.

When the file is written, run: python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR line that names your file (warnings about framing terms: make sure each occurrence is a refutation or exclusion context).

Return the structured object.`
}

function reviewPrompt(id, draft) {
  return `You are an adversarial reviewer-editor for ONE chapter of an academic literature review in the git repository at ${ROOT}. You have fresh eyes: assume the chapter contains errors until you have checked. You fix what you find, directly in the file.

${common()}

The chapter is the entry with "id": "${id}" in ${ROOT}/workflows/chapters.json (read its brief, its "notes" and its "secondary_notes"). Read the chapter file in full, then its primary notes, and the sections of its secondary notes that the chapter draws on.
${draft ? `The writer reported: ${JSON.stringify({ summary: draft.summary, dropped_findings: draft.dropped_findings })}` : ''}

CHECK AND FIX:
1. Framing and honesty. Remove or recast any sentence that frames cognition as Bayesian inference, predictive processing, free-energy minimisation, pattern matching or next-token prediction other than as a refuted target, and any scaling narrative or autocomplete deflationism. Conversely, restore any notable challenge, failed replication or contested status that the notes report but the chapter omits or states as settled.
2. Citation fidelity. Every [@key] must exist in references.bib with verification {verified} or {corrected}. Every claim must match what the notes and the verification records say the source shows: no inflation of effect, species, sample, year, author or level. Spot-check at least 8 landmark claims against the source's abstract online (Crossref or OpenAlex with curl, or WebSearch loaded via ToolSearch). Fix or remove misattributions.
3. Marr discipline. Substantive claims carry a tag; tags are correct (behavioural evidence is not [Marr:I]; neural recordings are not [Marr:C]); cross-level inferences state their linking argument.
4. Coverage and argument. The chapter answers every part of its brief; the notes' most important findings and landmark paradigms are present (add them, with verified keys, if missing); sections argue rather than list; no repetition; cross-references to other chapters are correct.
5. Style. Precise academic English; terms defined on first use.

Then append a section "## Review log" listing, one line each, the changes you made; set front matter status: reviewed; run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming this file.

Return the structured object.`
}

log(`Chapters: ${IDS.join(', ')}`)

const out = await pipeline(
  IDS,
  id => agent(draftPrompt(id), { label: `draft:${id}`, phase: 'Draft', schema: DRAFT_SCHEMA }),
  (draft, id) => agent(reviewPrompt(id, draft), { label: `review:${id}`, phase: 'Review', schema: REVIEW_SCHEMA })
    .then(rev => ({
      id,
      file: draft ? draft.file : null,
      word_count: draft ? draft.word_count : null,
      n_citations: draft ? draft.n_citations : null,
      dropped_findings: draft ? draft.dropped_findings : [],
      n_issues: rev ? rev.issues.length : null,
      issue_types: rev ? rev.issues.reduce((m, x) => { m[x.type] = (m[x.type] || 0) + 1; return m }, {}) : null,
      residual_concerns: rev ? rev.residual_concerns : ['review agent returned nothing'],
    }))
)

return out.filter(Boolean)
