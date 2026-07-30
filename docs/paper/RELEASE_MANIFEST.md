# WireGuard paper release manifest

## Release identity

- **Approved scientific source:**
  `b31da77f2bd3b3952e6bfb80d2305b9f692d5b31`
- **Release-candidate branch:** `paper/release-candidate`
- **Release label:** RC1
- **Title:** Breaking Ordered-Delivery Stalls in WireGuard with Bounded Work
  Stealing
- **Authors, in source order:**
  1. Anas Ait El Hadj
  2. Alain Tchana

The release-candidate branch was created directly from the approved scientific
source. Packaging did not change the title, abstract, article prose, results,
mechanism descriptions, citations, bibliography, figures, or tables.

## Article source files

- `paper/main.tex`
- `paper/abstract.tex`
- `paper/02-introduction.tex`
- `paper/03-background-motivations.tex`
- `paper/04-contributions.tex`
- `paper/05-evaluation.tex`
- `paper/06-related.tex`
- `paper/07-conclusion.tex`
- `paper/reference.bib`
- `paper/Makefile`
- `paper/README.md`

## Conceptual figures

- `paper/figures/conceptual/c1_recv_overview.pdf`
- `paper/figures/conceptual/c1_recv_overview.tex`
- `paper/figures/conceptual/c2_eoi_timeline.pdf`
- `paper/figures/conceptual/c2_eoi_timeline.tex`
- `paper/figures/conceptual/c3_stock_vs_steal.pdf`
- `paper/figures/conceptual/c3_stock_vs_steal.tex`
- `paper/figures/conceptual/c4_investigation.pdf`
- `paper/figures/conceptual/c4_investigation.tex`

## Quantitative figures

- `paper/figures/generated/steering_baseline.pdf`
- `paper/figures/generated/wake_delay_response.pdf`
- `paper/figures/generated/empty_poll_cost.pdf`
- `paper/figures/generated/classified_blocking.pdf`
- `paper/figures/generated/gate_a_paired.pdf`
- `paper/figures/generated/gate_b_matched.pdf`

## Tables

- `paper/tables/design_knobs.tex`
- `paper/tables/steal_sweep.tex`
- `paper/tables/confirmation_results.tex`

## Bibliography

- **Database:** `paper/reference.bib`
- **Style:** `ACM-Reference-Format`
- **Class:** standard `acmart` supplied by the TeX/Overleaf toolchain; the
  project does not depend on a modified local class or bibliography style.

## Clean repository build

- **Command:** `make -C paper distclean`, then `make -C paper`
- **Compiler:** Tectonic 0.16.9 through the documented Makefile fallback
- **Exit status:** 0
- **Page count:** 13
- **Abstract word count:** 220 rendered words
- **Conceptual figures:** 4
- **Quantitative figures:** 6
- **Tables:** 3
- **Fonts:** all embedded
- **Undefined citations:** 0
- **Undefined references:** 0
- **Duplicate labels:** 0

### Warning summary

- 32 overfull hboxes
- Maximum overflow: 9.79837 pt
- 0 overfull vboxes
- 28 underfull hboxes
- 12 underfull vboxes
- 12 existing BibTeX optional-metadata warnings
- One Inconsolata italic-shape substitution, reported in two log lines

These values exactly match the approved final-scientific-audit baseline. Visual
inspection found no clipping, overlap, malformed bibliography entry, broken
URL, missing asset, visible TODO/TBD, or unresolved review comment.

## Release PDF

- **Filename:** `wireguard-ordered-delivery-stalls-rc1.pdf`
- **External path:**
  `../wireguard-paper-release-artifacts/wireguard-ordered-delivery-stalls-rc1.pdf`
- **SHA-256:**
  `2764c9a5f679475845e4a979fa2aa82526e8697c52acdbb342c584fabdd5df36`

The PDF is intentionally outside Git and is not force-added.

## Overleaf source package

- **Filename:** `wireguard-ordered-delivery-stalls-overleaf-rc1.zip`
- **External path:**
  `../wireguard-paper-release-artifacts/wireguard-ordered-delivery-stalls-overleaf-rc1.zip`
- **SHA-256:**
  `583342129a61321cd065537354c84efd55ac848aeef004ecec31043e96a17c74`
- **Manifest:** 28 files rooted at the article source, comprising 11 root
  source/build files, 8 conceptual-figure files, 6 quantitative PDFs, and 3
  table files.

The ZIP excludes `main.pdf`, TeX auxiliaries and logs, Git metadata, review
documents, evidence and raw data, plotting scripts, Python caches, `report/`,
macOS metadata, and editor files.

### Clean extracted-package verification

- Extracted into a newly created temporary directory.
- Built with `make` using Tectonic 0.16.9.
- Exit status: 0.
- Page count: 13.
- No file from the repository or evidence tree was needed for article
  compilation; standard TeX class/package files came from the toolchain.
- Extracted-build PDF text has the same SHA-256 as the repository-build PDF
  text.
- Poppler renders for all 13 extracted-build pages are byte-identical to the
  corresponding repository-build page renders.

## Provisional front matter

- The author order remains provisional.
- Contact details remain provisional and email fields are absent.
- No conference, DOI, ISBN, price, copyright, submission identifier, ORCID, or
  funding metadata is supplied.
- The current shared affiliation is Univ. Grenoble Alpes, CNRS, Grenoble INP,
  LIG; Grenoble, France.

Authoritative decisions for these fields must come from Anas and Alain. See
`docs/paper/RELEASE_FRONT_MATTER_CHECKLIST.md`.
