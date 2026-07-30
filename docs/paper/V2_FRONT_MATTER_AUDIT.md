# V2 front-matter audit

**Immutable base:** `paper-rc1` at
`609ac218b9d78884145c6ce9590ade0cc4121e4e`

## Previous visible metadata

- Title: *Breaking Ordered-Delivery Stalls in WireGuard with Bounded Work
  Stealing*
- Authors, in order: Anas Ait El Hadj; Alain Tchana
- Affiliation for both names: Univ. Grenoble Alpes, CNRS, Grenoble INP, LIG,
  Grenoble, France
- Email addresses: none

## V2 visible metadata

- Author: Anas Ait El Hadj
- Affiliation: Inria, KrakOS team (LIG), Grenoble, France
- Email: `anas.ait-el-hadj@grenoble-inp.org`
- Credit line: **Supervised by:** Alain Tchana and André Freyssinet
- Credit affiliation: Inria, KrakOS team (LIG)

The author line and supervision line intentionally serve different purposes.
Only Anas is declared with `\author`; Alain and André are visible supervisory
credits and are not included in ACM's author metadata.

## Implementation

The document remains `\documentclass[nonacm,sigconf,10pt]{acmart}`. The normal
ACM author, affiliation, and email commands render Anas's information.
`\shortauthors` is explicitly set to `Anas Ait El Hadj`. A narrow wrapper
around acmart's title-box construction appends the two-line supervision credit
inside the title area, below the email and before the abstract. It is therefore
visually part of the front matter rather than an accidental body paragraph.

The rendered running header names only `Anas Ait El Hadj`.

## Fields intentionally left blank

No venue, conference dates, DOI, ISBN, price, copyright statement, ORCID,
funding acknowledgment, corresponding-author field, or email address for a
supervisor was added.

## Publication-authorship caveat

This front matter implements the requested research-preprint presentation. It
does not decide the author list of a later venue submission. Any publication
authorship change requires an explicit decision by the contributors; no
provisional warning is rendered in this version.
