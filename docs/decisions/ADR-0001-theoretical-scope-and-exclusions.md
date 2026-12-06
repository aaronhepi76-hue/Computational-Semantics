---
title: "ADR-0001: Theoretical scope, framing exclusions and the honesty clause"
status: accepted
date: 2026-12-05
---

# ADR-0001: Theoretical scope, framing exclusions and the honesty clause

## Context

The project lead asked for a review grounded strictly in classical computational
cognitive science, biolinguistics and the Language of Thought tradition, excluding
Bayesian, predictive-processing, free-energy, connectionist pattern-matching and
next-token framings, and engaging statistical or associationist models only where
symbolic cognitive scientists refute them.

A review that silently omitted evidence against its own framework would be misleading,
and LLM agents asked to argue one side tend to overstate it.

## Decision

1. The exclusions are adopted as **framing** rules (charter §4.1): they govern which
   explanations the review offers and how non-symbolic models may appear.
2. An **honesty clause** (charter §4.2) is added: notable challenges and failed
   replications of symbolic-camp claims are reported, briefly, with the camp's response.
3. Symbolic–connectionist hybrids that implement variable binding are in scope as
   implementational theories; mixed sources (for example probabilistic-LoT work) are
   used only for their representational claims.
4. The downstream semantics project must not bias topic choice or emphasis.
   *(Clarified and superseded by [ADR-0005](ADR-0005-semantics-and-harness-mission.md):
   this requires methodological non-cherry-picking during the cognitive-science literature
   review, not isolating or excluding the semantics-strengthening and symbolic-harness
   mission.)*

## Consequences

- Reviewers check each chapter for both kinds of failure: framing violations and
  one-sidedness that hides counter-evidence.
- `scripts/validate_repo.py` lists every occurrence of excluded framing terms for human
  review instead of banning the words, since they legitimately appear in refutations.
- Per [ADR-0005](ADR-0005-semantics-and-harness-mission.md), `review/`, `reports/`,
  `agenda/`, and `semantics/` may freely cross-reference cognitive-science findings,
  candidate formal strengthenings to CFS, and harness engineering under evidential
  hygiene.
