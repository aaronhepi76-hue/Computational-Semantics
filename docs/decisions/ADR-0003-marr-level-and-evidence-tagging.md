---
title: "ADR-0003: Marr-level and evidence-type tagging"
status: accepted
date: 2026-12-05
---

# ADR-0003: Marr-level and evidence-type tagging

## Context

Debates about symbolic cognition often stall because claims at different levels of
analysis are run together: a behavioural result about what is computed is taken to
settle how it is implemented, or a finding about neural codes is taken to refute a
computational-level theory. The project lead asked that Marr's computational,
algorithmic and implementational levels be distinguished throughout.

## Decision

- Every substantive claim in notes and chapters carries `[Marr:C]`, `[Marr:A]` or
  `[Marr:I]`; a claim that links levels is tagged `[Marr:A/I]` (for example) and must
  state the linking inference.
- Every numbered finding in the notes carries an evidence-type tag
  (`[Evidence:behavioural]`, `[Evidence:formal]`, and so on; protocol §3.1).
- Chapters keep the tags inline so readers can see the level of each claim; the
  integrated report organises its assessment of evidence by level.

## Consequences

- `make validate` fails a chapter with no Marr tags and warns on notes without them.
- Tags add visual noise; the HTML/PDF builds keep them because they carry information.
