# Main merge audit

## Release inputs

- Approved release-candidate hash:
  `d3f07a88934f698b8a330504680b2f18baf7859e`
- Approved scientific-audit ancestor:
  `b31da77f2bd3b3952e6bfb80d2305b9f692d5b31`
- Previous `origin/main` hash:
  `9afc149b787b325a93c4347e6ab516d5e6ceaf70`
- Front-matter freeze commit:
  `c18a1f19250ba2f8f0205edfe6c68268c307938d`
- Final merge hash: the commit peeled from the annotated `paper-rc1` tag after
  the merge and remote verification.

The exact merge hash cannot be embedded in a file that is an ancestor of that
merge: changing the file would change its commit, and therefore change the
merge hash. The release handoff records the resulting 40-character hash and
verifies that `origin/main`, `origin/paper/main-merge`, and `paper-rc1^{}` all
resolve to it.

## Front-matter freeze

The only source change after RC1 packaging removes this non-rendered comment
from `paper/main.tex`:

> The author order and contact details are provisional and may be adjusted
> later.

The visible title, author order, affiliations, empty email fields, document
class, keywords, and publication-metadata state are unchanged. No abstract,
article prose, bibliography, figure, table, result, or layout source changed.

## Pre-merge validation

- Build command: `make -C paper clean`, then `make -C paper`
- Compiler: Tectonic 0.16.9
- Exit status: 0
- Pages: 13
- Abstract: 220 rendered words
- Conceptual figures: 4
- Quantitative figures: 6
- Tables: 3
- Undefined citations, undefined references, and duplicate labels: 0
- Fonts: all embedded
- Visual defects: no clipping, overlap, missing content, visible placeholder,
  or unresolved review comment

Warnings match the approved RC1 baseline:

- 32 overfull hboxes; maximum overflow 9.79837 pt
- 0 overfull vboxes
- 28 underfull hboxes
- 12 underfull vboxes
- 12 optional-metadata BibTeX warnings
- One Inconsolata italic-shape substitution, reported in two log lines

The rebuilt PDF has SHA-256
`8cf2838dcd1ec8bb8c4fc31cb8182dbea402aeb51f7d70a0ef6df806b039fd12`,
which differs from the approved RC1 PDF SHA-256
`2764c9a5f679475845e4a979fa2aa82526e8697c52acdbb342c584fabdd5df36`.
Extracted text is byte-identical, and Poppler renders of all 13 pages at
130 dpi are byte-identical. The difference is confined to regenerated PDF
container metadata; RC1 remains the approved artifact and no RC2 is needed.

## Protected-content verification

The `report/` tree at the previous main and at the finalized paper parent has
the identical Git tree object
`a45ccbc1cde5bc442b668fd51ddd42e6ab095008`. The diff from the previous main
contains only `.gitignore`, `paper/`, `docs/paper/`, and `scripts/paper/`.
Consequently, the historical report, experimental implementation, experiment
scripts outside `scripts/paper/`, committed datasets, and raw evidence are
unchanged. The previous main and approved scientific-audit commits remain
ancestors of the final merge.

## Merge and remote verification procedure

The finalized paper parent is merged into a branch created directly from the
previous `origin/main` using a non-fast-forward merge with message
`paper: merge final WireGuard article`. After a successful merged-tree build:

1. `paper/main-merge` is pushed without force.
2. `paper/main-merge` is pushed to `main` without force.
3. `origin/main` and `origin/paper/main-merge` are verified against the local
   merge commit.
4. Annotated tag `paper-rc1`, with message
   `WireGuard paper release candidate 1`, is created at that merge commit and
   pushed.
5. The peeled tag target is verified to equal the final `origin/main`.

The authoritative exact hashes and the post-merge build result are recorded in
the final release handoff because those objects and remote references do not
exist until after this pre-merge audit enters the finalized paper history.

## Known non-blocking warnings

The warning baseline listed above is unchanged and has no visible rendering
impact. There are no unresolved release blockers.
