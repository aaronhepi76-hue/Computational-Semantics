---
title: "Verification and correction log"
status: imported
source: "owner-supplied package \"The Social Embedding of Human Understanding\" (archive dated 2026-12-10)"
imported: 2026-12-10
provenance: >-
  Supplied by the repository owner. Produced by another LLM-assisted system outside this
  repository's pipeline. Everything after this front matter is the supplied file,
  unchanged. What was checked, and what was found, is recorded in
  semantics/audit/08_imported_packages_verification.md. Labels such as "verified" inside
  this file are the package's own and are not this repository's verification.
layer: semantics (imported package; see semantics/imports/README.md)
---

# Verification and correction log

## Search process

The review used scholarly searches on collaborative reasoning, common ground, distributed/situated cognition, linguistic relativity, interactional sociolinguistics, conversation analysis, cultural development, epistemic power, sociology of science, group failures, collective intelligence, and online contexts. Search-result CSVs are preserved under `searches/`.

A curated source list was then assembled to include canonical works that broad searches may not return and recent reviews through 2026. The current list is `curated_sources.txt`.

## Metadata route

1. An initial OpenAlex title-search attempt was rate-limited and returned no usable verification records. Those failures were not treated as missing works.
2. Crossref bibliographic-title search was used for the curated list. Raw candidate records are preserved under `verification/raw_sources/sources/crossref/`.
3. Ambiguous records were resolved by direct DOI lookup, publisher pages, PubMed, ACL Anthology, or the uploaded book’s title matter.
4. The bibliography was generated using canonical titles and original publication years. Reprint years are not silently substituted for originals.
5. Pandoc independently parsed all 156 BibTeX entries with no missing IDs.

## Specific corrections

- **Callaghan et al. (2011):** a chapter-level DOI candidate was replaced by the monograph record `10.1111/j.1540-5834.2011.00603.x`. The PubMed abstract was used for the cross-cultural findings.
- **Bohn and Köymen (2018):** corrected DOI to `10.1111/cdep.12269` after a title-search candidate resolved to an unrelated developmental article.
- **Schieffelin and Ochs (1986):** corrected DOI to `10.1146/annurev.an.15.100186.001115`.
- **Hardwig (1985):** corrected DOI to `10.2307/2026523`; an initial guessed DOI resolved to an unrelated work.
- **Longino (1990):** retained the original year and used the direct book DOI `10.1515/9780691209753`.
- **Longino (2002):** used `10.1515/9780691187013`, with publisher metadata confirming the work and its social-epistemological argument.
- **Menary (2007):** corrected *Cognitive Integration* from an initial 2010 review-year ambiguity to the original 2007 publication and publisher-linked DOI `10.1057/9780230592889`.
- **Regier et al. (2005):** canonical title is “Focal colors are universal after all.”
- **Medina (2011):** restored the subtitle concerning differential epistemic authority and the social imaginary.
- **Apicella et al. (2020):** restored the full title ending “the global laboratory of the future.”
- **Trust source:** an initially proposed but unverified `Trust` source was removed. The review uses Piotr Sztompka’s *Trust: A Sociological Theory* (1999). An unrelated DOI candidate was deleted and is not used in the bibliography.
- **Sacks et al. (1974), Goodwin and Heritage (1990), and several books:** title searches sometimes returned later reprints. Canonical original years were retained, with raw candidates preserved.

## Remaining manual/canonical records

Fifteen records were flagged `needs_review` by automated title similarity. Each was manually inspected. Some were correct works with longer titles; others were chapters, reviews, or unrelated candidates. In the latter cases the intended canonical work is used without treating the bad candidate as verification. Examples include Vygotsky, Luria, Garfinkel, Bruner, Hymes, Moscovici, and Pickering and Garrod’s book.

The final BibTeX `verification` field distinguishes `verified` and `corrected`. `corrected` means that original metadata or a database match required manual correction; it does not mean that every source was read cover to cover.

## Claim-level checks

Central quantitative and cross-cultural claims were checked against primary abstracts or text where available, especially Callaghan et al., Bang and Frith, Rubio-Fernandez and Harris, Lucy, Budak et al., and the current language-socialization review. Repository verification from the preceding CFS research was reused for Mercier and Sperber’s *Enigma of Reason*.

Canonical theoretical books are used for their arguments and case analyses. They are not represented as independent effect-size evidence.

## Packaging checks

The package validator checks:

- every citation key used in the report and notes resolves in the bibliography;
- every curated source has one bibliography entry;
- JSON files parse;
- required reports and notes are present;
- raw evidence and search files are retained;
- no unresolved incorrect trust source remains.

`package_validation.json` stores the final result. `manifest.json` and `SHA256SUMS` provide file-level integrity.
