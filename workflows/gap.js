export const meta = {
  name: 'symbolic-cognition-gaps',
  description: 'Critique the verified notes for coverage gaps through three lenses, then merge into at most six gap-research briefs',
  whenToUse: 'Completeness critique after the first research pass; args = {root, title, max_briefs}; reads workflows/research_gaps.json',
  phases: [
    { title: 'Critique', detail: 'four domain critics (coverage, landmarks, balance) and one cross-cutting critic' },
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

const READ = `Read first: ${ROOT}/docs/00_research_charter.md, ${ROOT}/docs/04_original_brief.md (the project lead's verbatim request), ${ROOT}/docs/03_search_plan.md and ${ROOT}/workflows/topics.json. Do NOT edit any file. The notes are in "${NOTES}/" (quote the path); each is long (about 100 KB), so read them section by section.`

const LENS_TEXT = `Apply three lenses. (1) COVERAGE: compare the notes with every element of the original request and every key question in their briefs in topics.json; what is missing or thin? (2) LANDMARKS: as a specialist reviewer, which landmark papers, authors and experimental paradigms would you expect in an exhaustive review of this scope that are absent? Only list items you are confident exist, and prioritise those that would change a conclusion or are the strongest evidence for or against a symbolic claim. (3) BALANCE: where do the notes under-report notable challenges, failed replications or symbolic-camp responses (charter honesty clause), miss key exchanges in an internal debate, or confuse Marr levels? The researchers' own reported gaps for these notes: `

const CRITICS = [
  { key: 'theory', notes: ['01', '02', '13'] },
  { key: 'animal', notes: ['03', '04', '07'] },
  { key: 'human', notes: ['05', '06', '08'] },
  { key: 'machine', notes: ['09', '10', '11', '12'] },
]

phase('Critique')
const critiques = await parallel([
  ...CRITICS.map(C => () => agent(`You are a completeness critic for an exhaustive academic literature review on symbolic representation across human, animal and artificial systems, in the git repository at ${ROOT}.

${READ}

Read notes ${C.notes.join(', ')} in full (file names start with the id). ${LENS_TEXT}the entries for ids ${C.notes.join(', ')} in ${ROOT}/workflows/research_gaps.json (gaps the researchers reported themselves after the first pass).

Return gaps with lens "${C.key}". Be concrete: name papers, authors and paradigms in seeds. Do not list gaps that any note already covers adequately (grep the other notes before proposing).`, { label: `critic:${C.key}`, phase: 'Critique', schema: GAPS_SCHEMA })),
  () => agent(`You are the cross-cutting completeness critic for an exhaustive academic literature review on symbolic representation across human, animal and artificial systems, in the git repository at ${ROOT}.

${READ}

Do not read the notes in full. For every note (01 to 13), read the front matter, the section headings (grep '^#'), the "Landmark papers and paradigms" table and the "Open questions" section. Then check, element by element, that the original request is covered somewhere: each named theorist's framework (Chomsky, Pinker, Fodor, Quilty-Dunn, Marcus, Gallistel, Spelke, Carey, Dehaene, Marr, Mahowald, Fedorenko, Moro, Kambhampati); dead-reckoning path integration in insects AND birds; geometric sensitivity; core number and object systems; recursive syntax; conceptual bootstrapping; unbounded abstraction; counterfactual inference; recursive mentalising; discrete variable binding; truth-preserving inference over structured world models; systematic out-of-distribution generalisation; formal vs functional competence; impossible languages; LLM-Modulo; surface-string manipulation vs algorithmic implementation; causal abstraction; strongest empirical proofs for discrete symbols; massive modularity vs domain-general algebraic workspace; molecular addressable memory vs neural circuit abstraction; Marr levels throughout. Use grep across the notes to confirm coverage before reporting a gap.

Return gaps with lens "cross-cutting".`, { label: 'critic:cross-cutting', phase: 'Critique', schema: GAPS_SCHEMA }),
])

phase('Plan')
const all = critiques.filter(Boolean).flatMap(c => c.gaps.map(g => ({ lens: c.lens, ...g })))
log(`${all.length} gaps proposed (${all.filter(g => g.priority === 'critical').length} critical)`)
const plan = await agent(`You are the research editor of an exhaustive academic literature review in the git repository at ${ROOT}.

${READ}

Five critics (four domain critics and one cross-cutting critic) proposed these gaps:
${JSON.stringify(all, null, 1)}

Merge duplicates and decide which gaps genuinely need one more round of research. Produce at most ${MAX} research briefs, each a coherent subtopic that one researcher can cover in one notes file, in the same shape as the entries of workflows/topics.json (id: "14", "15", ... in priority order; slug in snake_case; cluster "D"; title; objective; key_questions; seeds; plus chapters: the chapter ids in workflows/chapters.json this note should feed). Seeds are unverified pointers. Put everything you leave out in deferred, with a reason. Prefer critical gaps, then gaps that bear on the strongest evidence or on a requested element of the original brief. Respect the charter's framing exclusions.`, { label: 'gap-editor', phase: 'Plan', schema: PLAN_SCHEMA })

return { n_gaps: all.length, critical: all.filter(g => g.priority === 'critical').map(g => `${g.lens}: ${g.title}`), plan }
