export const meta = {
  name: 'symbolic-cognition-research',
  description: 'Research a set of review subtopics, then adversarially verify every citation in each subtopic',
  whenToUse: 'Layer-1 research for the symbolic-cognition literature review; args = {root, title, skill, topics, all_topics}; optional: model, verify_model, created, depth, extra, extra_verify',
  phases: [
    { title: 'Research', detail: 'one researcher per subtopic writes notes and returns its citation list' },
    { title: 'Verify', detail: 'verifiers check each citation against authoritative records and the claim it supports' },
  ],
}

const A = args || {}
const ROOT = A.root
const TITLE = A.title
const SKILL = A.skill
const NOTES = `${ROOT}/research_notes/${TITLE}`
const ALL = A.all_topics || []
const TOPICS = (A.topics || []).map(id => ALL.find(o => o.id === id)).filter(Boolean)
const CHUNK = 25
// Optional settings (added 2026-12-10 for cluster E). Defaults reproduce the original runs.
const MODEL = A.model
const VERIFY_MODEL = A.verify_model || A.model
const CREATED = A.created || '2026-12-05'
const DEPTH = A.depth || 'This is an exhaustive review, so aim for roughly 40 to 80 distinct real sources and notes of roughly 5,000 to 9,000 words.'
const EXTRA = A.extra ? `\n\nADDITIONAL RULES FOR THIS RUN. ${A.extra}` : ''
const EXTRA_VERIFY = A.extra_verify ? `\n\nADDITIONAL RULES FOR THIS RUN. ${A.extra_verify}` : ''
const withModel = (o, m) => (m ? { ...o, model: m } : o)

const CITATION = {
  type: 'object',
  properties: {
    key: { type: 'string', description: 'pandoc key exactly as used in the notes, without @' },
    authors: { type: 'string', description: 'family names in order, comma-separated' },
    year: { type: 'string' },
    title: { type: 'string' },
    venue: { type: 'string', description: 'journal, proceedings, or publisher for books' },
    doi_or_url: { type: 'string' },
    role: { type: 'string', enum: ['landmark', 'supporting', 'challenge', 'refutation_target', 'review'] },
    claim: { type: 'string', description: 'the specific claim this source supports in the notes, <= 40 words' },
  },
  required: ['key', 'authors', 'year', 'title', 'venue', 'role', 'claim'],
}
const RESEARCH_SCHEMA = {
  type: 'object',
  properties: {
    notes_path: { type: 'string' },
    summary: { type: 'string', description: '<= 200 words: main conclusions of the notes' },
    word_count: { type: 'number' },
    citations: { type: 'array', items: CITATION },
    gaps: { type: 'array', items: { type: 'string' }, description: 'brief questions you could not answer well, or key sources you could not access' },
  },
  required: ['notes_path', 'summary', 'citations', 'gaps'],
}
const VERDICT = {
  type: 'object',
  properties: {
    key: { type: 'string' },
    status: { type: 'string', enum: ['verified', 'corrected', 'unverifiable', 'not_found'] },
    claim_fidelity: { type: 'string', enum: ['supported', 'partially', 'misrepresented', 'not_checked'] },
    issue: { type: 'string', description: 'empty if verified and supported/not_checked; otherwise what was wrong and what you changed, <= 40 words' },
  },
  required: ['key', 'status', 'claim_fidelity', 'issue'],
}
const VERIFY_SCHEMA = {
  type: 'object',
  properties: {
    json_path: { type: 'string' },
    results: { type: 'array', items: VERDICT },
  },
  required: ['json_path', 'results'],
}

function others(t) {
  return ALL.filter(o => o.id !== t.id).map(o => `  ${o.id}: ${o.title}`).join('\n')
}

function researchPrompt(t) {
  const path = `${NOTES}/${t.id}_${t.slug}.md`
  return `You are a research agent contributing ONE subtopic to an exhaustive academic literature review and theoretical synthesis, kept in the git repository at ${ROOT}.

STEP 0. Before anything else, read these files in this order and follow them:
  1. ${SKILL}/references/researcher.md  (how to conduct research)
  2. ${ROOT}/docs/00_research_charter.md  (scope, theoretical frame, framing exclusions, honesty clause, evidence standards; binding)
  3. ${ROOT}/docs/01_protocol.md  (required notes format, citation-key convention, Marr and evidence tags; binding)
Where researcher.md and the protocol differ about the layout of the notes file, include every section the protocol requires; you may add sections researcher.md asks for.

YOUR SUBTOPIC: ${t.id} - ${t.title}

Your full brief (objective, key questions, and seed landmarks) is the entry with "id": "${t.id}" in ${ROOT}/workflows/topics.json. Read it now. The seed landmarks come from the project lead's memory and are NOT verified: confirm that each one exists and says what is claimed before relying on it; correct authors, year, venue and title where they are wrong; drop any you cannot find; and go well beyond the list (citation chasing forwards and backwards, replies and commentaries, more recent work up to 2026). Answer every key question in the brief.

Other subtopics are handled by other agents. Do not research them in depth; cross-reference them by id where relevant:
${others(t)}

TOOLS. Load what you need with ToolSearch: WebSearch (use mode "standard" by default, "extended" for hard-to-find items), mcp__Consensus__search (at most 3 calls at once; on a rate-limit error wait 30 seconds), mcp__PubMed__search_articles and mcp__PubMed__get_article_metadata, mcp__alphaXiv__discover_papers and mcp__alphaXiv__get_paper_content for arXiv and ML papers, and WebFetch if it is available to you. Crossref and OpenAlex are reachable from Bash with curl, for example:
  curl -s "https://api.crossref.org/works?query.bibliographic=<url-encoded title and first author>&rows=3"
  curl -s "https://api.openalex.org/works?search=<url-encoded terms>&per-page=5"
Use them to confirm DOIs, years, venues and abstracts. The Semantic Scholar API is rate-limited here; avoid it. Never include personal information about the user in any query.

OUTPUT FILE. Write your notes to exactly this path (the directory exists; quote the path in shell commands because it contains spaces):
  ${path}
Write only that one file. Set front matter status: draft and created: ${CREATED}.

DEPTH AND QUALITY. ${DEPTH} Prefer primary experimental papers and peer-reviewed reviews or target articles. For each landmark experiment or result, record the paradigm, the species or population, the key manipulation, the key result, what it shows about symbolic representation, its Marr level, and its replication status, in the protocol's landmark table. Give exact bibliographic details. Tag every numbered finding with a Marr level and an evidence type. Map the debates relevant to your subtopic with the positions and exact citations on each side. Mark preprints as preprints and non-peer-reviewed items as such.

FRAMING (charter section 4). Do not frame any intelligence as Bayesian inference, predictive processing, free-energy minimisation, connectionist pattern matching or next-token prediction, and do not adopt scaling narratives or autocomplete deflationism. Statistical or associationist models appear only as targets of symbolic-camp refutations, in one or two sentences, with the weight on the refutation. Honesty clause: report notable challenges and failed replications of symbolic-camp claims, with the camp's response where one exists.

RETURN. Your final output is the structured object. citations must list EVERY source cited anywhere in your notes, with exactly the keys used in the notes, so that a verifier can check each one.${EXTRA}`
}

function verifyPrompt(t, chunk, part, nparts, allKeys) {
  const path = `${NOTES}/${t.id}_${t.slug}.md`
  const jsonPath = `${ROOT}/bibliography/verification/${t.id}_${t.slug}_p${part}.json`
  const last = part === nparts
  return `You are an adversarial citation verifier for an academic literature review kept in the git repository at ${ROOT}. Your default stance is that a citation is NOT verified until you have found an authoritative record (publisher page, Crossref or OpenAlex record, PubMed, arXiv, DBLP, ACL Anthology, OpenReview, or a library catalogue) that matches its authors, year, title and venue. Research agents sometimes invent or conflate citations, get years and venues wrong, and overstate findings; your job is to catch that.

First read ${ROOT}/docs/01_protocol.md, section 4 "Citation verification", and the notes file you are verifying:
  ${path}
(The path contains spaces; quote it in shell commands.)

Subtopic: ${t.id} - ${t.title}
You are verifying part ${part} of ${nparts}. Citations for this part (as reported by the researcher):
${JSON.stringify(chunk, null, 1)}
${last ? `
Because you are the last part, also scan the notes file for any citation key that appears in the text but is not in this list of all keys reported by the researcher, and verify those too, adding them to your output:
${JSON.stringify(allKeys)}
` : ''}
For each citation:
1. Find an authoritative record. Fast path: curl Crossref, e.g. curl -s "https://api.crossref.org/works?query.bibliographic=<url-encoded title + first author>&rows=3", or OpenAlex, e.g. curl -s "https://api.openalex.org/works?search=<terms>&per-page=5". For books use the publisher or a library catalogue via WebSearch (load it with ToolSearch). For ML papers use arXiv, OpenReview, ACL Anthology, DBLP, or mcp__alphaXiv tools. PubMed tools are available for biomedical items.
2. Compare authors (at least the first author and the author count), year, title, venue and DOI. Assign status: verified (all match), corrected (the work exists but at least one field is wrong; record the correct values), unverifiable (plausibly real but no authoritative record found), not_found (no evidence the work exists, or it conflates different works).
3. Claim fidelity. For every citation with role landmark, challenge or refutation_target, and for any citation supporting a specific or quantitative claim, read the abstract or a reliable summary and judge: supported, partially (overstated or missing a qualification), misrepresented (the source does not say this), or not_checked (routine background citation only).
4. Edit the notes file in place, changing nothing else: fix wrong bibliographic fields in the Sources section and in the text; mark each source line with its status (verified, corrected, unverifiable); for unverifiable, append [UNVERIFIED] after each use of the key in the text; for not_found, replace the key in the text with [REMOVED: citation not found] and rewrite or delete the claim it supported; for partially or misrepresented, rewrite the claim so it matches the source and append [corrected by verifier]. ${last ? 'When you are done, set the front-matter status to verified.' : ''}
5. Write the JSON file ${jsonPath} containing a JSON array with one record per citation you checked, with exactly the fields given in the protocol, section 4 (key, entry_type, authors as "Family, Given" strings, year as a number, title, venue, volume, issue, pages, publisher, doi, url, peer_reviewed, status, claim_fidelity, evidence_url, note). Use the corrected values. Make sure the file is valid JSON (check it with python3 -m json.tool).

Return the structured object: json_path, and one result per citation checked.${EXTRA_VERIFY}`
}

log(`Researching ${TOPICS.length} subtopics: ${TOPICS.map(t => t.id).join(', ')}`)

const results = await pipeline(
  TOPICS,
  t => agent(researchPrompt(t), withModel({ label: `research:${t.id}_${t.slug}`, phase: 'Research', schema: RESEARCH_SCHEMA }, MODEL)),
  async (r, t) => {
    if (!r) { log(`research ${t.id} returned nothing`); return { id: t.id, slug: t.slug, failed: true } }
    const cites = r.citations || []
    const allKeys = cites.map(c => c.key)
    const chunks = []
    for (let i = 0; i < cites.length; i += CHUNK) chunks.push(cites.slice(i, i + CHUNK))
    if (chunks.length === 0) chunks.push([])
    const verdicts = []
    const jsonPaths = []
    for (let k = 0; k < chunks.length; k++) {
      const v = await agent(verifyPrompt(t, chunks[k], k + 1, chunks.length, allKeys), withModel({ label: `verify:${t.id}_p${k + 1}`, phase: 'Verify', schema: VERIFY_SCHEMA }, VERIFY_MODEL))
      if (v) { verdicts.push(...(v.results || [])); jsonPaths.push(v.json_path) }
      else log(`verifier ${t.id} part ${k + 1} returned nothing`)
    }
    const count = (field) => verdicts.reduce((m, x) => { m[x[field]] = (m[x[field]] || 0) + 1; return m }, {})
    const problems = verdicts.filter(x => x.status !== 'verified' || x.claim_fidelity === 'partially' || x.claim_fidelity === 'misrepresented')
    const shown = problems.slice(0, 20)
    if (problems.length > shown.length) log(`${t.id}: ${problems.length - shown.length} further problem records omitted from the summary (see verification JSON)`)
    return {
      id: t.id, slug: t.slug, notes_path: r.notes_path, word_count: r.word_count,
      summary: r.summary, n_citations: cites.length, n_checked: verdicts.length,
      status_counts: count('status'), fidelity_counts: count('claim_fidelity'),
      problems: shown, n_problems: problems.length, gaps: r.gaps, verification_files: jsonPaths,
    }
  }
)

return results.filter(Boolean)
