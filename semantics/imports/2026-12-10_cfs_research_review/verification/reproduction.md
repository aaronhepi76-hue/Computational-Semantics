---
title: "Reproduction and verification guide"
status: imported
source: "owner-supplied package \"CFS attachment and repository research review\" (archive dated 2026-12-10)"
imported: 2026-12-10
provenance: >-
  Supplied by the repository owner. Produced by another LLM-assisted system outside this
  repository's pipeline. Everything after this front matter is the supplied file,
  unchanged. What was checked, and what was found, is recorded in
  semantics/audit/08_imported_packages_verification.md. Labels such as "verified" inside
  this file are the package's own and are not this repository's verification.
layer: semantics (imported package; see semantics/imports/README.md)
---

# Reproduction and verification guide

## Fixed inputs

- Repository: `https://github.com/aaronhepi76-hue/Computational-Semantics`
- Branch: `claude/symbolic-cognition-literature-review-a8q2bq`
- Commit: `d23ea42381f9b915930af9e73844f6108be15762`
- Git tree: `ea986322dd28e9896da84fe08ebbba130c72d23a`
- Attachment SHA-256: `5c63ab95e0e768b4905e0f213f95896aa731a6e5c7be78c06f72f64e1378fa85`
- Repository baseline whole-file SHA-256: `5a5bb9878bc4e2eb152ad949fff6b0e9f7f94ab90943d176e4401394313d74a3`
- Repository baseline body after removing YAML front matter: the same SHA-256 as the attachment, `5c63ab95e0e768b4905e0f213f95896aa731a6e5c7be78c06f72f64e1378fa85`.

The body comparison is byte-for-byte. The source snapshot was created with `git archive HEAD`, so test caches, editable-install metadata, and later working-tree changes are excluded.

## Repository validator

From a checkout of the fixed commit:

```bash
python3 scripts/validate_repo.py
```

Observed result:

```text
2204 bib entries (2203 verified/corrected); 0 errors; 12 warnings
```

The full warning list is in `repository_validation.txt`. The warnings identify framing terms for human context review; they are not automatically errors.

## Full harness tests

The pinned dependencies were installed from the repository’s constraints into a temporary virtual environment. From the fixed checkout:

```bash
HARNESS_PYTHON=/tmp/cfs-review/venv/bin/python make test-harness
```

Observed result:

```text
461 collected
459 passed, 2 failed in 105.56s
39/39 SLA checks passed in this environment
```

Failures:

```text
tests/fable_harness/test_validate_repo.py::test_current_repo_passes_default_and_strict_notes
tests/fable_harness/test_validate_repo.py::test_cli_require_bib_and_require_synthesis_flags
```

These are the live-repository assertion failures documented by the source branch. The complete output is in `harness_tests.txt`. The two failures should not be interpreted as counterexamples to CFS. The passing tests likewise are not a proof of CFS.

## Audit 06 rerun

With the same environment, from the fixed checkout:

```bash
for s in e1_reproduce e2_contrast e3_probe_stated e4_missing_input e5_query_sweep; do
  python3 "semantics/audit/06_repro/${s}.py"
done
```

All five scripts exited successfully. Their generated JSON outputs were compared with the committed outputs after recursively removing timing fields. All five matched:

- `e1_reproduce.json`
- `e2_contrast.json`
- `e3_probe_stated.json`
- `e4_missing_input.json`
- `e5_query_sweep.json`

See `audit06_output_comparison.json` and `audit06_rerun/`. Timing differences are expected and were not treated as evidence.

## New independent checks

Run:

```bash
python3 independent_checks.py > independent_checks.log
```

The script uses only the Python standard library and writes `independent_checks.json` beside the script. Run the command from this `verification/` directory after extraction. The source, output, and log are stored together here.

Final results include:

- non-bijective kind correspondence: `(F1)`-style image equality holds, the literal equivalence claim fails;
- background-sensitive composition: both factor checks hold under the stated reading, composite pair `(F1)` fails;
- `(I2)`: the total-function reading fails on the empty-domain edge case;
- `S07`-style question gate: padding is not rejected;
- `(CT2)` control: the stated empty-domain equivalence survives;
- `(FS)`: an uncovered failure survives a zero-error verdict on listed contrast classes;
- non-circularity control: block removal alone passes, the attachment’s full structural clause rejects;
- Derivation 3 controls: differing-survivor and aspect-restriction roles behave as stated;
- finite support identities: all enumerated cases for cardinalities one through four pass.

### Test-rig correction recorded

The first support enumerator incorrectly accepted a family when *some* superset of each support was present rather than requiring *all* supersets. Its final assertion failed. The upward-closure predicate was corrected, every case was rerun, and the final assertions passed. This was a defect in the new test rig. It is recorded because a failed test can incriminate the claim, the case reading, or the rig; the failure alone did not localize which.

## Supplementary source verification

The added bibliography was generated from:

1. direct Crossref DOI records or bibliographic-title searches;
2. OpenAlex abstract and location records where available;
3. PubMed for the robot-scientist paper;
4. ACL Anthology and arXiv text for FOLIO and Stevenson et al.;
5. existing repository verification records for reused sources.

The raw evidence is under `../supplementary/verification/`. The source register marks metadata-only and secondary-review limitations. The Crossref deposit for Benzmüller and Woltzenlogel Paleo required a documented author/title normalization; the raw response is preserved.

## Package integrity

`manifest.json` records paths, sizes, and hashes. `SHA256SUMS` provides a standard checksum list. To check after extracting:

```bash
sha256sum -c verification/SHA256SUMS
```

Run from the package root. The manifest and checksum list exclude themselves and the ZIP container.

## Limits

- No tests were run against a moving branch head; the commit above is the only reviewed source state.
- No external solver result was treated as a proof of intended-target fidelity.
- The new independent checks are finite examples and controls, not general proofs.
- Book readings were targeted, not exhaustive.
- The supplementary notes are bounded drafts, not full replacements for planned topics 24–26.
- Sub-agent execution was unavailable; no independent sub-agent verdict is claimed.
