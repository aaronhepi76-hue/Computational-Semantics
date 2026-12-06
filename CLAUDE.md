# Instructions for agents working in this repository

This repository holds an academic literature review and theoretical synthesis on symbolic
representation across human reasoning, non-human cognition and non-reasoning artificial
systems. It is built with LLM agents under human direction. These rules apply to every
agent session.

## Read first

1. `docs/00_research_charter.md`: questions, scope, framing exclusions, honesty clause,
   evidence standards. Binding.
2. `docs/01_protocol.md`: artifact layers, notes format, citation keys, Marr and
   evidence tags, verification statuses. Binding.
3. `docs/03_search_plan.md`: subtopics and chapter map.

## Core rules

- **Framing.** Do not frame human, animal or machine intelligence as Bayesian inference,
  predictive processing, free-energy minimisation, connectionist pattern matching or
  next-token prediction. Engage statistical or associationist models only as targets of
  symbolic-camp refutations (charter §4.1).
- **Honesty.** The framing rule never licenses hiding evidence. Report notable challenges
  and failed replications of symbolic-camp claims, with the camp's response (charter
  §4.2).
- **No invented citations.** Cite only works you have confirmed exist. Use pandoc keys
  (`[@marcus1999rule]`). In `review/` and `reports/`, cite only keys in
  `bibliography/references.bib` whose `verification` field is `verified` or `corrected`.
- **Marr levels.** Tag substantive claims `[Marr:C]`, `[Marr:A]` or `[Marr:I]`. When a
  claim crosses levels, state the linking inference.
- **Layers.** Notes (`research_notes/`) → verification (`bibliography/`) → chapters
  (`review/`) → report and agenda (`reports/`, `agenda/`). Write only in the layer your
  task names; do not edit another agent's notes file unless your task is to verify it.
- **Semantics firewall.** `semantics/` (the downstream semantics project) sits outside
  the layers. Never cite, link or list it as a source from `review/`, `reports/` or
  `agenda/`, and never let it steer the review (ADR-0004).
- **Provenance.** Front matter on every file you write (see protocol). Say
  "LLM-assisted"; do not record model names or versions.
- **Downstream bias.** The material will be used in a semantics project. Do not let that
  steer topic choice or emphasis.

## Tools that work here

- Web search; Consensus; PubMed; alphaXiv (arXiv full text).
- Crossref and OpenAlex APIs with `curl`, for example
  `curl -s "https://api.crossref.org/works?query.bibliographic=TITLE+AUTHOR&rows=3"` and
  `curl -s "https://api.openalex.org/works?search=TERMS&per-page=5"`.
  The Semantic Scholar API is rate-limited from this environment.
- Never put personal information about the user in a query.

## Checks

- `make validate` runs `scripts/validate_repo.py` (offline): front matter, citation keys,
  verification status, Marr tags, the `semantics/` front matter and firewall, and a
  framing-term report for human review.
- `make verify-bib` runs `scripts/verify_bib.py` (network): re-checks DOIs and titles in
  `bibliography/references.bib` against Crossref.
- `make pdf` builds the report and chapters with pandoc and citeproc.

## Paths

The research title contains spaces: quote paths in shell commands, for example
`"research_notes/Symbolic cognition across minds and machines/01_lot_ctm_foundations.md"`.
