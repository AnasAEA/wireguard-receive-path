# Release front-matter checklist

This checklist records the front matter at approved scientific source
`b31da77f2bd3b3952e6bfb80d2305b9f692d5b31`. It does not authorize invented
metadata or changes to the scientific content.

## A. Verified values already in the source

- **Title:** Breaking Ordered-Delivery Stalls in WireGuard with Bounded Work
  Stealing
- **Author order:**
  1. Anas Ait El Hadj
  2. Alain Tchana
- **Affiliation for each author:** Univ. Grenoble Alpes, CNRS, Grenoble INP,
  LIG; Grenoble, France
- **Email fields:** absent
- **Document class:** `acmart`
- **Document-class options:** `nonacm,sigconf,10pt`
- **ACM reference block:** disabled with `printacmref=false`
- **Page style:** plain
- **Bibliography style:** `ACM-Reference-Format`
- **Conference metadata:** absent
- **DOI, ISBN, price, and copyright fields:** absent
- **Keywords:** WireGuard; Linux networking; NAPI; work stealing; ordered
  delivery; kernel scheduling; receive-side processing
- **CCS concepts:** operating systems; network protocols; network performance
  evaluation; concurrency
- **Abstract placement:** before `\maketitle`
- **Provisional source comment:** “The author order and contact details are
  provisional and may be adjusted later.”

## B. Optional details that Anas and Alain may still decide

- Confirm or revise the provisional author order.
- Decide whether to provide author email addresses or other contact details.
- Identify a corresponding author if required by the eventual submission
  system.
- Confirm whether the shared affiliation wording is final.
- Supply venue-specific front matter if and when a target venue is selected.
- Supply a funding acknowledgment only if one is factually required.

These decisions must come from Anas and Alain or from authoritative
venue/institutional instructions.

## C. Fields that must remain blank unless supplied

- Email addresses and corresponding-author designation
- ORCID identifiers
- Conference name, date, and location
- DOI, ISBN, ACM price, and copyright/permission text
- Submission or paper-identification numbers
- Funding agencies, grant numbers, and acknowledgments
- Additional institutional units or alternative affiliation spellings

No placeholder or guessed value should be introduced for these fields.

## D. Changes requiring another build but not another scientific audit

The following front-matter-only changes require a clean rebuild and visual
inspection because they can alter the first-page layout, but do not require a
new scientific audit if they leave the article title, abstract, body, figures,
tables, citations, and results unchanged:

- Confirming or changing author order
- Adding author-supplied email/contact information
- Applying an author-approved affiliation spelling or line break
- Adding authoritative venue metadata, DOI/ISBN/copyright fields, or a
  submission identifier
- Adding an author-supplied funding acknowledgment

Any change to the title, abstract, scientific prose, mechanism description,
result, numerical value, citation, figure, or table falls outside this
front-matter-only category and requires renewed scientific review.
