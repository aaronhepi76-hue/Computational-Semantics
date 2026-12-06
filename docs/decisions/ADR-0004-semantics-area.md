---
title: "ADR-0004: A firewalled semantics area"
status: superseded by ADR-0005
date: 2026-12-05
---

# ADR-0004: A firewalled semantics area

> [!NOTE]
> **Superseded by [ADR-0005](ADR-0005-semantics-and-harness-mission.md) (2026-12-05).**
> ADR-0005 corrects an earlier charter misinterpretation that treated the review as
> `"not for semantics"`, establishes the twin repository mission (strengthening/stress-testing
> CFS and building an LLM-driven symbolic harness), and replaces the gag firewall with
> evidential hygiene:
> - **What stays:** the top-level `semantics/` directory layout (expanded with
>   `semantics/spec/` and `semantics/research/verification/`), YAML front-matter provenance
>   (`title` plus `imported` or `created`, `"LLM-assisted"` without model names or
>   versions), `ADR-0002` bibliographic separation (unverified web URLs inside `semantics/`
>   do not merge into `bibliography/references.bib`), mechanical cleanup discipline for
>   imports, and keeping `semantics/claude_fable_semantics.md` as the versioned baseline
>   until author-approved revision.
> - **What is repealed:** point 2's cross-reference firewall ban (`FIREWALL_RE` forbidding
>   `review/`, `reports/`, or `agenda/` from referencing `semantics/`), point 3's
>   one-way-only reading restriction, and treating `semantics/claude_fable_semantics.md` as
>   untouchable rather than an active subject of formal stress-testing and explicit
>   strengthening proposals.

## Context

The charter says the review will feed a semantics project, and that this downstream use
must not bias topic choice, emphasis or conclusions (charter §1; ADR-0001, point 4).
The project lead has now supplied two documents that belong to that project:

1. the **Claude Fable Semantics**, a theory of explanation and explanatory creativity
   (a user-supplied revision); and
2. a research report, **Symbolic Languages for Fable Harness** (an owner-supplied Google
   Doc), proposing symbolic languages and harness stacks for implementing the semantics.

Both need a home in this repository, where they can be versioned and audited with the
same provenance discipline as the review. Neither is part of the literature review. The
research report also cites 126 web sources, none of them checked under ADR-0002, and
makes claims about what the semantics requires that had not been checked against it.

## Decision

1. A new top-level directory, `semantics/`, holds all material for the semantics
   project:
   - `semantics/claude_fable_semantics.md`: the semantics. Provenance front matter is
     prepended; the body is the supplied revision, byte-for-byte unchanged. It changes
     only through a new revision from its author.
   - `semantics/research/`: research about implementing the semantics, starting with
     the Google Doc export. Imports may receive only mechanical cleanup of export
     escaping, done by a committed script, and keep a link to the original document.
   - `semantics/audit/`: LLM-assisted audits of the research against the semantics
     (fidelity), against its sources (citations and tool claims), and against what this
     repository already holds (crosswalk), with a summary.
2. **The area is firewalled from the literature-review layers.** The review pipeline
   (`research_notes/` → `bibliography/` → `review/` → `reports/`, `agenda/`) does not
   read from `semantics/`:
   - nothing in `semantics/` may be cited, linked or listed in `sources:` from
     `review/`, `reports/` or `agenda/`; and
   - the semantics must not steer the review: no topic, brief, search, emphasis or
     conclusion in the review layers may be chosen because of the semantics. Changes to
     the review's scope still go through the charter and a decision record.
3. **Reading goes one way.** Work in `semantics/` may read and cite the review, with the
   review's verification status stated, because that is the downstream use the charter
   anticipates. Such reading never writes back into the review layers.
4. Every file in `semantics/` (other than its `README.md` and scripts) carries front
   matter with at least `title` and either `imported` (imported material) or
   `created` (new work). Provenance says "LLM-assisted" and does not record model
   names or versions.
5. Citations inside `semantics/` are not merged into `bibliography/references.bib`. If a
   source found there is wanted in the review, it enters the review the normal way: by a
   research brief judged on the charter's criteria alone, then verification under
   ADR-0002.

## Consequences

- `make validate` checks front matter in `semantics/` and fails if a file in `review/`,
  `reports/` or `agenda/` refers to `semantics/`.
- The firewall cannot be enforced mechanically for influence on emphasis or topic
  choice; it relies on agents following `CLAUDE.md` and on the independent review of
  chapters (README practice 7).
- The semantics project gets the repository's provenance and audit discipline without
  its sources being treated as verified for the review.
