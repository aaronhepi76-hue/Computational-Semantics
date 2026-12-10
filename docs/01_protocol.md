---
title: Research protocol
project: Symbolic cognition across minds and machines
version: 1.0
date: 2026-12-05
status: active
---

# Research protocol

How research is done, recorded, verified and synthesised in this repository. Read
`docs/00_research_charter.md` first; this file operationalises it.

## 1. Pipeline and artifact layers

Work moves through four layers. Each layer reads only from the layers above it, so any
claim in a report can be traced back to a note and a verified source.

```
research_notes/<title>/NN_slug.md      layer 1  raw, per-subtopic notes (one agent per file)
bibliography/verification/*.json       layer 2  per-citation verification records
bibliography/references.bib            layer 2  merged, verified bibliography
bibliography/evidence_matrix.md        layer 2  landmark paradigms, one row each
review/NN_slug.md                      layer 3  literature-review chapters
reports/<title>.md                     layer 4  integrated theoretical synthesis
agenda/research_agenda.md              layer 4  open questions, linked to evidence
```

Rules:

- Layer 1 files are written by one agent each and then corrected in place by the
  citation verifier. Nothing else edits them.
- Layer 3 and 4 may cite only keys present in `bibliography/references.bib` with
  `verification = {verified}` or `{corrected}`.
- Every layer-3 and layer-4 file names the notes it draws on (front matter `sources:`).
- The orchestration scripts that produced each layer are kept in `workflows/`, so the
  run can be inspected and repeated.

## 2. Search strategy

For each subtopic (see `docs/03_search_plan.md`):

1. Start from the seed landmarks in the topic brief. Seeds come from the project lead's
   memory and are **unverified**: confirm each one before using it.
2. Search outward: forward and backward citation chasing from landmarks; the key
   reviews; the authors named in the charter; replies and commentaries (BBS
   commentaries are especially useful for mapping debates).
3. Tools: web search; Consensus; PubMed; alphaXiv (arXiv papers); Crossref and OpenAlex
   REST APIs (reachable with `curl`) for metadata. Record the main queries in the notes'
   front matter.
4. Stop when new searches return only sources already recorded, or when the topic brief's
   key questions are answered with primary evidence.

## 3. Notes file format (layer 1)

File: `research_notes/Symbolic cognition across minds and machines/NN_slug.md`.

```markdown
---
id: "NN"
slug: slug
title: Full subtopic title
cluster: A | B | C | D | E | F
status: draft            # draft -> verified (set by the verifier)
created: YYYY-MM-DD
method: LLM-assisted literature search; see workflows/
tools: [web search, Consensus, PubMed, alphaXiv, Crossref, OpenAlex]
queries: ["...", "..."]
related_topics: ["NN", "NN"]
---

# Title

## Scope
What this note covers and what it leaves to other subtopics.

## Key findings
Numbered claims. Each claim: one or two sentences, a Marr tag, an evidence-type tag, and
citation keys. Example:

1. Desert ants measure homeward distance by integrating stride number; ants on stilts
   overshoot the nest and ants on stumps undershoot. [Marr:A] [Evidence:behavioural]
   [@wittlinger2006ant]

## Landmark papers and paradigms
| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |

Status values: `replicated`, `single study`, `contested`, `failed replication`.

## Challenges and responses
Each challenge to a symbolic claim, its citation, and the symbolic camp's response
(honesty clause, charter §4.2). Associationist or statistical models appear here only
as targets of refutation (charter §4.1).

## Internal debates
Positions inside the symbolic camp relevant to this subtopic, with citations.

## Open questions
Bulleted, each phrased so that an experiment or proof could settle it.

## Sources
One line per source: `[@key]` full reference, DOI or URL, verification status
(`unverified` until the verifier runs).
```

### 3.1 Tags

- Marr level: `[Marr:C]`, `[Marr:A]`, `[Marr:I]`; combine as `[Marr:A/I]` when a claim
  links levels, and say what links them.
- Evidence type: `[Evidence:behavioural]`, `[Evidence:neurophysiological]`,
  `[Evidence:neuroimaging]`, `[Evidence:lesion]`, `[Evidence:comparative]`,
  `[Evidence:developmental]`, `[Evidence:formal]` (proof or theorem),
  `[Evidence:computational]` (model or benchmark experiment), `[Evidence:theoretical]`
  (argument), `[Evidence:review]`.

### 3.2 Citation keys

Pandoc style: `[@key]`, several as `[@key1; @key2]`.
Key = first author's family name in lower case, ASCII only, no spaces or hyphens
+ four-digit year + first content word of the title in lower case.
Examples: `marcus1999rule`, `fodor1988connectionism`, `quiltydunn2023best`,
`hauser2002faculty`. Add `a`, `b` for collisions (`chomsky1995minimalista`).

## 4. Citation verification (layer 2)

A verifier agent checks every citation in a notes file. Default stance: a citation is
**not verified** until an authoritative record is found.

| Status | Meaning | Action in the notes file |
|--------|---------|--------------------------|
| `verified` | Authors, year, title and venue match an authoritative record. | Mark `verified` in Sources. |
| `corrected` | The work exists but one or more fields were wrong. | Fix the fields in place; mark `corrected`. |
| `unverifiable` | Plausibly real, but no authoritative record was found. | Append `[UNVERIFIED]` after each use; keep out of synthesis. |
| `not_found` | No evidence the work exists, or it conflates two works. | Replace the claim's citation with `[REMOVED: citation not found]` and rewrite or drop the claim. |

Claim fidelity, checked against the abstract or text for every landmark or challenge
source and for any specific or quantitative claim:

| Fidelity | Meaning | Action |
|----------|---------|--------|
| `supported` | The source says this. | none |
| `partially` | Overstated, or missing a qualification. | Rewrite the claim; add `[corrected by verifier]`. |
| `misrepresented` | The source does not say this. | Rewrite to what the source says or drop; add `[corrected by verifier]`. |
| `not_checked` | Routine background citation. | none |

Each verifier writes `bibliography/verification/NN_slug_pK.json`: a JSON array of
records

```json
{"key": "", "entry_type": "article|book|incollection|inproceedings|misc",
 "authors": ["Family, Given"], "year": 0, "title": "", "venue": "",
 "volume": "", "issue": "", "pages": "", "publisher": "", "doi": "", "url": "",
 "peer_reviewed": true, "status": "verified|corrected|unverifiable|not_found",
 "claim_fidelity": "supported|partially|misrepresented|not_checked",
 "evidence_url": "", "note": ""}
```

## 5. Synthesis (layers 3–4)

- One chapter per theme (see `docs/03_search_plan.md`). Chapters argue, not list: each
  section states a thesis, gives the strongest evidence, the Marr level, the challenges
  and the open problem.
- Each chapter goes through an adversarial review with three checks: framing and
  exclusions (charter §4), citation fidelity against the notes and verification records,
  and Marr-level discipline. The reviewer fixes what it finds and logs the fixes at the
  end of the chapter under `## Review log`.
- The integrated report synthesises across chapters; it does not repeat them.

## 6. Provenance and reproducibility

- Front matter on every note and chapter records date, method, tools and sources.
- Provenance records say "LLM-assisted" and name the workflow script; they do not record
  model names or versions.
- Corrections to a published layer are made by commit, with the reason in the message.
- Run `make validate` before every commit. It checks front matter, citation keys against
  the bibliography and verification status, and lists framing-term occurrences for human
  review.
