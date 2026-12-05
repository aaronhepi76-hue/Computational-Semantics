export const meta = {
  name: 'symbolic-cognition-gaps',
  description: 'Critique the verified notes for coverage gaps through three lenses, then merge into at most six gap-research briefs',
  whenToUse: 'Completeness critique after the first research pass; args = {root, title, max_briefs}',
  phases: [
    { title: 'Critique', detail: 'coverage, landmark evidence, and balance/debates lenses' },
    { title: 'Plan', detail: 'merge and prioritise into gap-research briefs' },
  ],
}

const A = args || {}
const ROOT = A.root
const TITLE = A.title
const NOTES = `${ROOT}/research_notes/${TITLE}`
const MAX = A.max_briefs || 6

const GAPS_SCHEMA = {
  type: 'object',
  properties: {
    lens: { type: 'string' },
    gaps: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          title: { type: 'string' },
          why: { type: 'string', description: 'what is missing and why it matters for the charter or the original brief' },
          research_question: { type: 'string', description: 'RQ1-RQ6' },
          chapters: { type: 'array', items: { type: 'string' } },
          seeds: { type: 'array', items: { type: 'string' }, description: 'specific papers, authors or paradigms to look for (unverified)' },
          priority: { type: 'string', enum: ['critical', 'important', 'minor'] },
        },
        required: ['title', 'why', 'research_question', 'chapters', 'seeds', 'priority'],
      },
    },
  },
  required: ['lens', 'gaps'],
}
const PLAN_SCHEMA = {
  type: 'object',
  properties: {
    briefs: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string' },
          slug: { type: 'string' },
          cluster: { type: 'string' },
          title: { type: 'string' },
          objective: { type: 'string' },
          key_questions: { type: 'array', items: { type: 'string' } },
          seeds: { type: 'array', items: { type: 'string' } },
          chapters: { type: 'array', items: { type: 'string' }, description: 'chapter ids this note feeds' },
        },
        required: ['id', 'slug', 'cluster', 'title', 'objective', 'key_questions', 'seeds', 'chapters'],
      },
    },
    deferred: { type: 'array', items: { type: 'string' }, description: 'gaps judged minor or out of scope, with reason' },
  },
  required: ['briefs', 'deferred'],
}

const READ = `Read first: ${ROOT}/docs/00_research_charter.md, ${ROOT}/docs/04_original_brief.md (the project lead's verbatim request), ${ROOT}/docs/03_search_plan.md and ${ROOT}/workflows/topics.json. Then read the verified notes in "${NOTES}/" (quote the path; files 01 to 13). For each note read at least the Scope, Key findings, Landmark papers table, Internal debates, Open questions and Sources sections; read more where your lens requires. Do NOT edit any file.`

const LENSES = [
  { key: 'coverage', text: 'COVERAGE. Compare the notes against every element of the original request and every research question and key question in the briefs. Which requested elements are missing or thin? (For example: path integration in BIRDS as well as insects; geometric sensitivity across species; recursive mentalising; counterfactual inference; each named theorist\'s framework; Marr levels for each domain.) Which key questions in topics.json went unanswered (the notes\' own gap lists are a good start)?' },
  { key: 'landmarks', text: 'LANDMARK EVIDENCE. As an expert in comparative cognition, developmental psychology, biolinguistics, cognitive neuroscience and AI evaluation, list landmark papers, authors and experimental paradigms that a specialist reviewer would expect in an exhaustive review of this scope and that are absent from all notes. Only list items you are confident exist; mark each as needing verification. Prioritise those that would change a conclusion or are the strongest evidence for or against a symbolic claim.' },
  { key: 'balance', text: 'BALANCE, DEBATES AND HONESTY. Within the charter\'s framing rules, where do the notes under-report notable challenges, failed replications or symbolic-camp responses (honesty clause)? Which internal debates of the symbolic camp are missing or mapped without the key exchanges? Where are Marr levels confused? Where would the synthesis be one-sided in a way a critical reviewer would catch?' },
]

phase('Critique')
const critiques = await parallel(LENSES.map(L => () => agent(`You are a completeness critic for an exhaustive academic literature review on symbolic representation across human, animal and artificial systems, in the git repository at ${ROOT}.

${READ}

Your lens: ${L.text}

Return gaps with lens "${L.key}". Be concrete: name papers, authors and paradigms in seeds. Do not list gaps that the notes already cover adequately.`, { label: `critic:${L.key}`, phase: 'Critique', schema: GAPS_SCHEMA })))

phase('Plan')
const all = critiques.filter(Boolean).flatMap(c => c.gaps.map(g => ({ lens: c.lens, ...g })))
log(`${all.length} gaps proposed (${all.filter(g => g.priority === 'critical').length} critical)`)
const plan = await agent(`You are the research editor of an exhaustive academic literature review in the git repository at ${ROOT}.

${READ}

Three critics proposed these gaps:
${JSON.stringify(all, null, 1)}

Merge duplicates and decide which gaps genuinely need one more round of research. Produce at most ${MAX} research briefs, each a coherent subtopic that one researcher can cover in one notes file, in the same shape as the entries of workflows/topics.json (id: "14", "15", ... in priority order; slug in snake_case; cluster "D"; title; objective; key_questions; seeds; plus chapters: the chapter ids in workflows/chapters.json this note should feed). Seeds are unverified pointers. Put everything you leave out in deferred, with a reason. Prefer critical gaps, then gaps that bear on the strongest evidence or on a requested element of the original brief. Respect the charter's framing exclusions.`, { label: 'gap-editor', phase: 'Plan', schema: PLAN_SCHEMA })

return { n_gaps: all.length, critical: all.filter(g => g.priority === 'critical').map(g => `${g.lens}: ${g.title}`), plan }
