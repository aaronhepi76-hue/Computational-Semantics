---
title: "Fable Harness adversarial test report (imported package)"
status: imported
source: "owner-supplied archive \"Fable-Harness-Audit-84e1880\" (dated 2026-12-14)"
imported: 2026-12-14
provenance: >-
  Supplied by the repository owner. Produced by another LLM-assisted system outside this
  repository's pipeline. The files beside this one are the supplied files, unchanged. Nothing
  in the package has yet been verified by this repository: its failure cases have not been
  replayed here, and its sorting of causes has not been checked.
layer: semantics (imported package; see semantics/imports/README.md)
---

# Fable Harness adversarial test report: how to read this import

The package reports 45 failure scenarios of the harness (`src/fable_harness/`) and of an
attached checker, tested at commit `84e1880` of this repository. Its own summary is
[`README.md`](README.md); the cases are in [`CASES.md`](CASES.md) and [`cases/`](cases/), the
recorded outputs in [`results/`](results/), and the test code in [`audit/`](audit/).

## What was left out of the import

- `source/`: the package's copy of all 970 tracked files of this repository at commit
  `84e1880` (tree `afec10a563a0a38d4371cb25f9599885e73fa220`). It duplicates the repository;
  check out that commit to get the same files.
- `hard-to-vary/`: the unpacked copy of the attached checker (27 files). The same files are
  inside [`original/`](original/), which holds the attachment as the package received it.

Because of these two omissions, the package's `python run.py --check-files` and its replay
commands do not run from this folder as it stands: restore `source/` from the commit and
unpack the attachment into `hard-to-vary/` first. [`SHA256SUMS`](SHA256SUMS) still lists the
omitted files. On import, every file of the full archive matched its entry in that list.

## Status

Unverified. Labels and counts inside the package are the package's own. No fix has been
applied to the harness on the strength of it.
