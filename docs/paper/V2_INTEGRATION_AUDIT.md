# V2 integration audit

Integration of the v2 editorial revision and the redesigned figure set into one
coherent two-column paper, with verification that no scientific claim changed.

## Hashes

| Role | Ref | Hash |
|---|---|---|
| Immutable scientific baseline | `paper-rc1` | `609ac218b9d78884145c6ce9590ade0cc4121e4e` |
| Editorial branch | `paper/v2-editorial` | `4b0a5b71107a268d418f1e11b2d5f6853e73e810` |
| Figure branch | `paper/v2-figures` | `b33dd62a6ef4dfb96fc4e2ee49894892e044cf43` |
| Merge commit (editorial + figures) | `paper/v2-integration` | `7ae9ceb8e5cefa3e666ba265ce61f9331a96ded3` |

Both branches were verified to descend from the baseline. The `--no-ff` merge was
clean (no conflicts): the editorial branch owns the section `.tex` and front
matter; the figure branch owns the `v2_*` assets, scripts, and figure docs — the
two file sets are disjoint.

## Selected title

> **Diagnosing WireGuard Receive-Path Bottlenecks: From Receive Steering to
> Bounded Work Stealing**

Delivered by the editorial branch (`V2_TITLE_SCOPE_AUDIT.md`, candidate 1),
verified in the rendered PDF. It covers steering ("From Receive Steering"),
diagnosis ("Diagnosing"), and the final mechanism ("Bounded Work Stealing"); the
execution-order-inversion and wake-side stages fall under "Diagnosing ...
Bottlenecks". It does not imply that workqueue scheduling is the sole cause, that
`wg_steal` is the only contribution, a universal WireGuard bottleneck, or
production readiness.

## Final front matter

Rendered block (page 1), verified against the §6 requirement — exact match:

```
Anas Ait El Hadj
Inria, KrakOS team (LIG)
Grenoble, France
anas.ait-el-hadj@grenoble-inp.org
Supervised by: Alain Tchana and André Freyssinet
Inria, KrakOS team (LIG)
```

- No CNRS foreground affiliation (removed the old dual `Univ. Grenoble Alpes,
  CNRS, Grenoble INP, LIG`).
- Running header names only `Anas Ait El Hadj` (`\shortauthors` set); verified on
  pages 2–15.
- The supervision line is a visible, centered credit inside the title block (an
  `\@mkauthors` wrapper), not ACM author metadata; André and Alain are not
  `\author`s. Aligned and legible.
- No invented venue, DOI, ISBN, copyright, ORCID, or funding metadata.
- The document renders as a normal two-column acmart research paper.

## Figure mapping (paper-rc1 → v2)

Ten figures became eight (Figs 1+2 → V2-1; Figs 6+7 → V2-5). Every asset is
authored at final size and placed at scale 1.0 per `V2_FIGURE_STYLE.md`.

| v2 | File | Env / width | Old assets replaced | Renders as |
|---|---|---|---|---|
| V2-1 | `conceptual/v2_recv_inversion.pdf` | `figure*` / `\textwidth` | `c1_recv_overview`, `c2_eoi_timeline` | Fig. 1 |
| V2-2 | `conceptual/v2_investigation.pdf` | `figure` / `\columnwidth` | `c4_investigation` | Fig. 2 |
| V2-3 | `conceptual/v2_stock_vs_steal.pdf` | `figure*` / `\textwidth` | `c3_stock_vs_steal` | Fig. 3 |
| V2-4 | `generated/v2_steering.pdf` | `figure*` / `\textwidth` | `steering_baseline` | Fig. 4 |
| V2-5 | `generated/v2_wake_cost.pdf` | `figure*` / `\textwidth` | `wake_delay_response`, `empty_poll_cost` | Fig. 5 |
| V2-6 | `generated/v2_blocking.pdf` | `figure*` / `\textwidth` | `classified_blocking` | Fig. 6 |
| V2-7 | `generated/v2_gate_a.pdf` | `figure*` / `\textwidth` | `gate_a_paired` | Fig. 7 |
| V2-8 | `generated/v2_gate_b.pdf` | `figure*` / `\textwidth` | `gate_b_matched` | Fig. 8 |

- Only V2-2 stays single-column; the other seven are full-width, each placed at
  `\textwidth` (the forbidden `0.92\textwidth` / `0.95\textwidth` fractions from
  paper-rc1 were removed).
- The two merges required updating in-text references to panel letters:
  `\ref{fig:recv-inversion}a` / `...b` (was two figures) and
  `\ref{fig:wake-cost}a` / `...(b,c)` (was two figures).
- All old asset filenames and old labels (`fig:recv-overview`, `fig:eoi-timeline`,
  `fig:wake-delay`, `fig:poll-cost`) are fully removed; no orphaned caption or
  dangling `\ref` remains. Labels ↔ references are 1:1 for all eight figures.
- The paper-rc1 assets and their generator scripts are retained in the tree (not
  deleted); the v2 assets sit alongside them, and `main.tex` now references only
  the v2 set.

## Caption decisions

Agent 2's drafts (`V2_CAPTION_DRAFTS.md`) were used as proposals and applied with
these integration rules:

- **Confirmation statistics stay in Table 3.** The V2-7 (Gate A) and V2-8
  (Gate B) captions state the takeaway and defer effect sizes, CIs, and p-values
  to `Table~\ref{tab:confirmation-results}` rather than restating them. Table 3
  remains the authoritative compact endpoint record.
- Each caption opens with the scientific takeaway, states the panel mapping once,
  and preserves the declared status (exploratory / descriptive / confirmatory)
  and every limitation qualifier.
- Numbers that already live in the body are not re-listed in the caption; where a
  figure carries an in-figure note (e.g. V2-3's per-pass bound, V2-8's
  non-detection wording), the caption complements rather than repeats it.
- Each `\Description` (screen-reader alt text) mirrors what a sighted reader sees
  in the figure, including in-figure quantities; this is accessibility parity,
  not caption duplication.
- Guardrail wording verified in every caption: "no favorable ... detected"
  (V2-8), "non-detection ... not equivalence" (V2-8), "co-primary" (V2-7),
  "descriptive mechanism evidence ... not packet or application latency" (V2-6),
  "cannot split one fixed outer five-tuple" (V2-4), per-pass `k` bound (V2-3),
  same-instantiation pairing is not replication (V2-7).

## Prose changes made during integration

- `03-background-motivations.tex`: rewired the two conceptual figures into V2-1
  (panels a/b) and V2-2/V2-3; updated the §2.1 and §2.3 references to the merged
  figure's panels; replaced captions/`\Description`s with the v2 wording. No body
  sentence outside a caption was changed; numeric-token multiset unchanged except
  caption quantities that already appear in the body.
- `05-evaluation.tex`: rewired the six evaluation figures to V2-4…V2-8, merging
  the wake-delay and empty-poll-cost figures into V2-5 and updating the §4.3/§4.4
  references to `\ref{fig:wake-cost}a` and `(b,c)`; replaced captions with the v2
  wording, moving confirmation statistics out of the Gate A/B captions to Table 3.
- `abstract.tex`: one minimal, meaning-preserving split of the mechanism sentence
  ("... which lets the current NAPI/softirq CPU ..." → "We introduce
  `wg_steal`. The current NAPI/softirq CPU ...") to relieve the paper's single
  largest overfull hbox (9.29 pt, first page). No number, fact, or endpoint
  changed; the abstract remains fact-mapped and within range (201 rendered
  words). This was the only body-prose edit.

## Scientific invariance result

Audited against `paper-rc1`, `paper/tables/*`, and `CLAIM_EVIDENCE_MATRIX.md`:

- Endpoint hierarchy unchanged: Gate A throughput and total busy CPU co-primary;
  efficiency secondary/derived; Gate B total busy CPU the single primary.
- Every effect estimate, CI, p-value, and favorable count is present and
  unchanged in the built PDF: Gate A +1.96% (p=0.0103, 9/12), −3.66%
  (p=0.000488, 12/12), +5.83% secondary; Gate B −0.047 CE (−1.17%),
  CI95 [−0.245,+0.134], p=0.6562, 3/8; descriptive 743,942→10,021 (98.7%),
  2.32 million pulls; steering 4.08–4.13 / 8.99 Gb/s, 97.6%; wake 27%→13–15%,
  56–89%; cost 1.14–1.36 µs, 0.0219/0.0231 CE; blocking 35–94 µs.
- Guardrail strings present: "no favorable" (5), "non-detection" (3), "does not
  establish equivalence" (1), "no user-visible latency" (1), "research
  prototype" (2), "co-primary" (10). Forbidden phrases appear **only** as
  guardrail-compliant negations ("not ... a proved null"; "not proof of
  production safety"); no forbidden claim is asserted.
- Figures agree with evidence: the quantitative generator re-derives every
  headline value from committed data and aborts on mismatch. A full rebuild of
  all eight assets was byte-identical (SHA) to the committed files, so the
  committed figures are exactly the evidence-asserted ones. No figure visually
  implies stronger evidence than the text (Gate B's band visibly crosses zero;
  Gate A's fill-encoded favorable/unfavorable blocks are shown honestly).

## Numerical invariance result

Sorted numeric-token multisets vs `paper-rc1`:

- `04-contributions.tex`, `06-related.tex`: identical.
- `03`, `05`, `02`, `07`, `abstract`: differ only by (a) removed float-width
  fractions (`0.92`, `0.95`) and (b) caption / `\Description` quantities that
  already appear in the body or in the committed figure. Every difference was
  inspected; none changes an effect estimate, CI, p-value, favorable count, or
  endpoint. Isolating my integration edits against the editorial head confirms my
  changes altered only caption/alt-text/width tokens; the abstract edit changed
  no number (identical multiset).

## Visual audit

All 15 pages inspected at 130–150 dpi (fit and 100%) plus a grayscale render of
the results page.

- Fonts: `pdffonts` reports every font in `main.pdf` embedded; all eight figure
  PDFs are embedded and subset, one family (Vera/DejaVu Sans), three sizes
  (8.5/9.0/9.5 pt), no glyph below the 8.5 pt floor.
- No clipped text, overlapping label, legend/data collision, text crossing a
  connector, misaligned panel, detached annotation, or unreadable axis in any
  figure. Panels within a figure share height and baseline; `(a)/(b)/(c)` labels
  aligned.
- Grayscale (page 12): Gate A's favorable/unfavorable markers separate by fill,
  the mean/zero lines by style — no hue-only encoding. Consistent with the whole
  set (shape + fill + direct labels carry every distinction).
- V2-1 (330 pt) and V2-3 (292 pt) are tall full-width floats but each replaces
  two former figures; both render within the top float area without pushing text
  awkwardly.

## Page flow

- 15 pages including references (within the 13–15 preferred range).
- Every figure is introduced in text before it appears (Fig 1 §2.1/§2.3 → p3;
  Fig 2 §2.5 → p4; Fig 3 §2.5 → p5; Fig 4 §4.2 → p9; Fig 5 §4.3/§4.4 → p10;
  Fig 6 §4.5 → p11; Fig 7 §4.7 → p12; Fig 8 §4.8 → p13).
- Distinct hierarchy for the confirmations: Gate A (Fig 7) and Table 3 share
  page 12 — the figure's caption explicitly defers to the table, so they read as
  complementary rather than competing — and Gate B (Fig 8) is on page 13. No page
  carries multiple major figures together with the primary results table.
- Table 2 (exploratory steal-budget sweep) shares page 10 with Fig 5, but it is a
  minor exploratory table, not the primary results table (Table 3).
- No section heading is stranded; captions sit with their figures; no full-width
  float interrupts a sentence awkwardly; the title and supervision line fit
  cleanly.

## External-reader test

Answerable from the final paper alone:

1. **Execution-order inversion** — decrypt completion order diverges from arrival
   order, so a later packet completes before the ordered head and the poll can
   run yet deliver nothing (§2.3, Fig 1b).
2. **Receive steering** — hashing spreads distinct flows across cores; port-aware
   hashing spreads many tunnels but cannot split one fixed outer five-tuple, so a
   single tunnel stays pinned to one core (§2.4, Fig 4).
3. **Why wake suppression showed no detected benefit** — it removed premature
   polls, but the entire measured empty-poll population was only ~0.02 CE, too
   cheap to move throughput or aggregate CPU on the tested receiver (§2.5, §4.4,
   Fig 5).
4. **What `wg_steal` does** — when ordered delivery blocks on an incomplete head,
   the current NAPI/softirq CPU synchronously consumes and decrypts pending jobs
   from the device-wide ring through the normal per-peer completion path, order
   preserved (§3.4, Fig 3).
5. **What `wg_steal=4` bounds** — at most four successful device-ring consumes per
   stealing pass; not CPUs, threads, or a whole-poll bound (§3.6, Fig 3 note).
6. **Saturated confirmation** — +1.96% throughput and −3.66% total busy CPU, the
   two co-primary endpoints, both favorable (§4.7, Fig 7, Table 3).
7. **Matched-load confirmation** — no favorable total-CPU effect detected;
   −1.17%, CI95 [−0.245,+0.134] CE, 3/8 favorable (§4.8, Fig 8, Table 3).
8. **Why cross-regime is not causal** — the campaigns differ in load control,
   block count, duration, and instrumentation, so the comparison is descriptive,
   not a formal interaction test (§4.9).
9. **What remains before production** — CPU-time accounting for stolen crypto,
   per-peer fairness measurement, cross-platform validation, and a valid
   loss-tolerant/open-loop latency study (§4.10, Conclusion).

No point required revision; each has a clear primary home.

## Build and warnings

- Tectonic 0.16.9, `make -C paper` exit 0.
- 15 pages; abstract 201 rendered words.
- No undefined citation or reference; no duplicate label; no missing asset; no
  visible TODO/TBD or review comment; bibliography (13 entries) renders with no
  malformed or spilled entry.
- Overfull hboxes: 28 (max 8.83 pt, in mid-body editorial prose; the first-page
  9.29 pt box was fixed). Overfull vboxes: 1 (1.872 pt, output-routine). Underfull
  hboxes: 22; underfull vboxes: 16 (whitespace only, no protrusion).
- Bibliography warnings: 12 pre-existing optional-metadata (empty
  publisher/address) notes, unchanged from baseline. Font warnings: the one
  pre-existing Inconsolata-italic substitution note.
- No layout hack was used (no `\sloppy`, global `\emergencystretch`, negative
  spacing, font reduction, or margin change).

## Remaining non-blocking issues

1. **Sub-9 pt overfull hboxes (max 8.83 pt).** Three remain in editorial body
   prose (conclusion sentence; two contribution-list items where a long compound
   hyphenates in the narrow itemize measure). None visibly protrudes in the
   render; they are the editorial branch's accepted baseline. Left unchanged to
   avoid churning owned prose for sub-millimetre gains.
2. **"consistent with" appears 13 times.** Each instance qualifies a distinct
   claim and is previewed in the Introduction, detailed in the body, and
   summarized in the Conclusion — appropriate scientific caution, not filler. The
   editorial branch already ran the tone consolidation; not changed.
3. **(10 µs, `off`) cost-cell provenance** (from `V2_FIGURE_MAPPING.md` open
   item): `FIGURE_DATA_SOURCES.md` declares `_0613` as the sole valid source
   while the generator includes `_0539` as well. V2-5 plots exactly the same six
   cells as paper-rc1, so the displayed evidence is unchanged; this is a science
   decision for Agent 1, not a figure or integration defect. Carried forward
   unresolved by design.
4. **Author-list caveat** (from `V2_FRONT_MATTER_AUDIT.md`): the front matter
   implements the requested preprint presentation and does not decide the author
   list of any later venue submission.

## Commit structure note

The figure integration and the layout reflow are the same edits: switching each
merged/redesigned figure to `figure*` at `\textwidth` is simultaneously the
integration and the reflow, with no separable layout-only change (no float
specifier, `\clearpage`, or spacing edit was needed or added). To avoid an empty
commit, the reflow is folded into the figure-integration commit rather than
committed separately.
