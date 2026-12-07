export const meta = {
  name: 'symbolic-cognition-chapters',
  description: 'Draft literature-review chapters from verified notes (blind to the semantics and harness, ADR-0006), then review and fix each one through two independent adversarial lenses',
  whenToUse: 'Layer-3 synthesis for the symbolic-cognition review; args = {root, title, chapters: [chapter ids from workflows/chapters.json]}',
  phases: [
    { title: 'Draft', detail: 'one writer per chapter, citing only verified bibliography keys' },
    { title: 'Review', detail: 'two fresh adversarial reviewers per chapter, in sequence: evidence and honesty, then argument, levels and coverage; each fixes in place' },
    { title: 'Digest', detail: 'a structured digest of each reviewed chapter for the report writer' },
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
const DIGEST_SCHEMA = {
  type: 'object',
  properties: { file: { type: 'string' }, word_count: { type: 'number' } },
  required: ['file', 'word_count'],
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
Notes live in "${NOTES}/" (the path has spaces; quote it). A note's file name starts with its two-digit id. Verification records are in ${ROOT}/bibliography/verification/ and the merged bibliography is ${ROOT}/bibliography/references.bib.

BLIND STAGE (ADR-0006, ${ROOT}/docs/decisions/ADR-0006-marked-relation-sections.md). This stage writes or reviews evidential content, so it is blind to the repository's semantics and harness projects: do not open, read or grep anything under ${ROOT}/semantics/ or ${ROOT}/src/fable_harness/, and do not let those projects influence what evidence you include, how you weigh it or how you phrase it. Never mention CFS, the Claude Fable Semantics, the harness, its modes or semantics/ paths; python3 ${ROOT}/scripts/validate_repo.py reports any such reference outside a marked relation section as an ERROR. Because CFS names the semantics, never abbreviate any other term as CFS (write "continuous flash suppression" in full). If a file you read has a section headed "## Relation to the semantics and harness (non-evidential)", skip that section and do not edit it; a later stage writes it.`
}

function draftPrompt(id) {
  return `You are writing ONE chapter of an exhaustive academic literature review and theoretical synthesis on symbolic representation across human reasoning, non-human cognition and non-reasoning artificial systems, in the git repository at ${ROOT}.

${common()}

YOUR CHAPTER is the entry with "id": "${id}" in ${ROOT}/workflows/chapters.json: it gives the output file, title, the ids of the notes to draw on ("notes": primary sources, read them in full before writing; "secondary_notes": list their headings with grep '^#' and read in full the sections relevant to your brief), the brief, and a target length. If "skim_all_notes" is true, also skim the relevant sections of every other notes file. Notes 14 to 21 come from a gap-research round and were written to fill gaps in notes 01 to 13: integrate their findings into the chapter's argument rather than appending them as a separate section, and where a gap note qualifies or corrects a claim in an earlier note, follow the gap note and say so.

CITATIONS. Use pandoc citations ([@key], several as [@key1; @key2]). Cite ONLY keys that exist in references.bib with verification = {verified} or {corrected}; check each key there (grep) before using it. If a finding in the notes rests only on a key that is missing, unverifiable or not_found, leave the finding out (and list it in dropped_findings) unless another verified key supports it. Respect every correction recorded in the verification records and every [corrected by verifier] note.

WRITING.
- Front matter: title; chapter: "${id}"; status: draft; date: 2026-12-07; sources: [list of note ids used]; method: LLM-assisted synthesis, see workflows/chapters.js.
- Argue, do not list. Each section states a thesis, gives the strongest evidence (paradigm, species or population, manipulation, result), names the Marr level, presents challenges and the symbolic camp's responses, and ends with the open problem.
- Tag substantive claims inline with [Marr:C], [Marr:A] or [Marr:I] (combined as [Marr:A/I] with the linking inference stated). Never infer a computational-level conclusion from implementational facts, or the reverse, without stating the linking argument.
- Framing (charter section 4.1): never frame any intelligence as Bayesian inference, predictive processing, free-energy minimisation, connectionist pattern matching or next-token prediction; no scaling narratives; no autocomplete deflationism. Associationist or statistical models appear only as targets of symbolic-camp refutations, briefly. Honesty clause (4.2): report notable challenges and failed replications with the response.
- Use tables where they help (paradigms, positions). Cross-reference other chapters as "Chapter NN".
- End with "## Summary" (5 to 8 bullets stating conclusions with their Marr level) and "## Open questions" (each phrased so an experiment or proof could settle it). Do not write a reference list; pandoc generates it.
- Precise academic English; define technical terms on first use. Meet the target length.

When the file is written, run: python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR line that names your file (warnings about framing terms: make sure each occurrence is a refutation or exclusion context).

Return the structured object.`
}

const LENSES = {
  evidence: `LENS: EVIDENCE AND HONESTY.
1. Citation fidelity. Every [@key] must exist in references.bib with verification {verified} or {corrected}. Every claim must match what the notes and the verification records say the source shows: no inflation of effect, species, sample, year, author, generality or level. Spot-check at least 12 landmark claims against the source's abstract or full text online (Crossref or OpenAlex with curl; WebSearch or WebFetch loaded via ToolSearch). Fix or remove misattributions; a claim whose only support is a partially-faithful or misrepresented record must be stated as the verification record corrected it.
2. Honesty (charter 4.2). Restore any notable challenge, failed replication, contested status or subsymbolic success that the notes report but the chapter omits or states as settled; check that each is followed by the symbolic camp's response. Check that no contested claim is stated as settled and that strength language ("shows", "demonstrates", "suggests") matches the evidence.
3. Framing (charter 4.1). Remove or recast any sentence that frames cognition as Bayesian inference, predictive processing, free-energy minimisation, pattern matching or next-token prediction other than as a refuted target, any scaling narrative and any autocomplete deflationism.`,
  argument: `LENS: ARGUMENT, LEVELS AND COVERAGE. (A previous reviewer has already checked citation fidelity and honesty; do not undo those fixes, but correct any you can show to be wrong.)
1. Marr discipline. Substantive claims carry a tag; tags are correct (behavioural evidence is not [Marr:I]; neural recordings are not [Marr:C]; an algorithmic claim needs evidence that identifies the representation or process); every cross-level inference states its linking argument.
2. Coverage. The chapter answers every part of its brief in chapters.json, including the material from gap notes 14 to 21 that the brief names; the primary notes' most important findings and landmark paradigms are present (add them, with verified keys, if missing). Compare the chapter's section list with the brief clause by clause.
3. Argument. Each section has a thesis and argues for it; the chapter's conclusions follow from the evidence presented; no repetition; no internal contradiction; cross-references to other chapters ("Chapter NN") match docs/03_search_plan.md; "## Summary" bullets state conclusions with Marr levels; "## Open questions" are each settleable by an experiment, proof or formal analysis.
4. Style. Precise academic English; technical terms defined on first use; tables where they help; length within the target.`,
}

function reviewPrompt(id, draft, lens, last) {
  return `You are an adversarial reviewer-editor for ONE chapter of an academic literature review in the git repository at ${ROOT}. You have fresh eyes: assume the chapter contains errors until you have checked. You fix what you find, directly in the file.

${common()}

The chapter is the entry with "id": "${id}" in ${ROOT}/workflows/chapters.json (read its brief, its "notes" and its "secondary_notes"). Read the chapter file in full, then its primary notes, and the sections of its secondary notes that the chapter draws on.
${draft ? `The writer reported: ${JSON.stringify({ summary: draft.summary, dropped_findings: draft.dropped_findings })}` : ''}

${LENSES[lens]}

Then add to the section "## Review log" at the end of the chapter (create it if absent) a sub-heading "### ${lens === 'evidence' ? 'Evidence and honesty review' : 'Argument, levels and coverage review'}" listing, one line each, the changes you made.${last ? ' Set front matter status: reviewed.' : ''} Run python3 ${ROOT}/scripts/validate_repo.py and fix every ERROR naming this file.

Return the structured object.`
}

function digestPrompt(id) {
  return `You are writing a structured digest of ONE reviewed chapter of an academic literature review in the git repository at ${ROOT}, for the author of the integrated report, who will read the fourteen digests instead of the full chapters.

The chapter is the entry with "id": "${id}" in ${ROOT}/workflows/chapters.json; read the chapter file in full (ignore its Review log).

BLIND STAGE (ADR-0006, ${ROOT}/docs/decisions/ADR-0006-marked-relation-sections.md). This stage writes or reviews evidential content, so it is blind to the repository's semantics and harness projects: do not open, read or grep anything under ${ROOT}/semantics/ or ${ROOT}/src/fable_harness/, and do not let those projects influence what evidence you include, how you weigh it or how you phrase it. Never mention CFS, the Claude Fable Semantics, the harness, its modes or semantics/ paths; python3 ${ROOT}/scripts/validate_repo.py reports any such reference outside a marked relation section as an ERROR. Because CFS names the semantics, never abbreviate any other term as CFS (write "continuous flash suppression" in full). If a file you read has a section headed "## Relation to the semantics and harness (non-evidential)", skip that section and do not edit it; a later stage writes it.

Write ${ROOT}/review/digests/${id}_digest.md (create the directory if needed) with YAML front matter (title: "Digest of Chapter ${id}", status: reviewed, date: 2026-12-07, sources: ["${id}"], method: LLM-assisted digest of a reviewed chapter, see workflows/chapters.js). Content, 1,200 to 2,000 words, using only claims and citation keys that appear in the chapter, with their Marr tags as in the chapter:
1. "## Thesis": the chapter's main conclusions in 3 to 6 sentences.
2. "## Key claims": numbered, one or two sentences each, with [@keys] and [Marr:X] tags, marking each claim's strength (established, replicated with caveats, single study, contested).
3. "## Strongest evidence": the 3 to 6 strongest paradigms (paradigm, population or system, manipulation, result, keys, Marr level).
4. "## Challenges and responses": each notable challenge, failed replication or counter-evidence, with the response and current status.
5. "## Debates touched": which internal debates of the symbolic camp the chapter bears on and how.
6. "## Verdicts on the criteria": for each criterion the chapter bears on (discreteness, operations over variables, role-filler binding, hierarchical recursion, systematic OOD generalisation, truth-preserving inference, addressable memory), the verdict for each population or system it discusses, with Marr level.
7. "## Open questions": copied in short form.
Do not add claims or keys that are not in the chapter. Return the structured object.`
}

log(`Chapters: ${IDS.join(', ')}`)

const out = await pipeline(
  IDS,
  id => agent(draftPrompt(id), { label: `draft:${id}`, phase: 'Draft', schema: DRAFT_SCHEMA }),
  (draft, id) => agent(reviewPrompt(id, draft, 'evidence', false), { label: `review-evidence:${id}`, phase: 'Review', schema: REVIEW_SCHEMA })
    .then(r1 => ({ draft, r1 })),
  ({ draft, r1 }, id) => agent(reviewPrompt(id, draft, 'argument', true), { label: `review-argument:${id}`, phase: 'Review', schema: REVIEW_SCHEMA })
    .then(r2 => {
      const issues = [...(r1 ? r1.issues : []), ...(r2 ? r2.issues : [])]
      return {
        id,
        file: draft ? draft.file : null,
        word_count: draft ? draft.word_count : null,
        n_citations: draft ? draft.n_citations : null,
        dropped_findings: draft ? draft.dropped_findings : [],
        n_issues: issues.length,
        issue_types: issues.reduce((m, x) => { m[x.type] = (m[x.type] || 0) + 1; return m }, {}),
        residual_concerns: [...(r1 ? r1.residual_concerns : ['evidence review returned nothing']), ...(r2 ? r2.residual_concerns : ['argument review returned nothing'])],
      }
    }),
  (res, id) => agent(digestPrompt(id), { label: `digest:${id}`, phase: 'Digest', schema: DIGEST_SCHEMA })
    .then(dg => ({ ...res, digest: dg ? dg.file : null }))
)

return out.filter(Boolean)
