# V2 visual acceptance audit

Acceptance record for the eight v2 figures, against the checklist in
`V2_FIGURE_STYLE.md` §7 and the defects catalogued in
`V2_VISUAL_BASELINE_AUDIT.md`.

Inspection method per figure: standalone PDF at 190–260 dpi; placement in an
untracked two-column `acmart[sigconf,10pt]` proof at the intended width; page
render at 140 dpi (fit page) and at 100 % zoom; grayscale render via
`pdftoppm -gray`; `pdfinfo` for geometry; `pdffonts` for embedding;
`pdfimages -list` for raster content.

The proof document was built in the session scratchpad and is **not tracked**.

---

## 1. Output contract

| Figure | File | Page size (pt) | Intended width | Scale | Fonts | Emb/sub | Raster |
|---|---|---|---|---|---|---|---|
| V2-1 | `conceptual/v2_recv_inversion.pdf` | 506 x 330 | `\textwidth` | **1.000** | Vera Sans Roman+Bold | yes/yes | 0 |
| V2-2 | `conceptual/v2_investigation.pdf` | 241 x 272 | `\columnwidth` | **1.000** | Vera Sans Roman+Bold | yes/yes | 0 |
| V2-3 | `conceptual/v2_stock_vs_steal.pdf` | 506 x 292 | `\textwidth` | **1.000** | Vera Sans Roman+Bold | yes/yes | 0 |
| V2-4 | `generated/v2_steering.pdf` | 506 x 244 | `\textwidth` | **1.000** | Vera Sans Roman+Bold | yes/yes | 0 |
| V2-5 | `generated/v2_wake_cost.pdf` | 506 x 272 | `\textwidth` | **1.000** | Vera Sans Roman+Bold | yes/yes | 0 |
| V2-6 | `generated/v2_blocking.pdf` | 506 x 236 | `\textwidth` | **1.000** | Vera Sans Roman+Bold | yes/yes | 0 |
| V2-7 | `generated/v2_gate_a.pdf` | 506 x 248 | `\textwidth` | **1.000** | Vera Sans Roman+Bold | yes/yes | 0 |
| V2-8 | `generated/v2_gate_b.pdf` | 506 x 252 | `\textwidth` | **1.000** | Vera Sans Roman+Bold | yes/yes | 0 |

`\columnwidth` = 241.15 pt, `\textwidth` = 506.295 pt. Authored widths are 241
and 506, so the residual scale is 1.0006 on full-width assets and 0.9994 on the
column asset — visually and typographically exact.

**One font family across all eight figures**, embedded and subset in every file.
paper-rc1 used eleven faces from four families across its conceptual half and a
second, unrelated family in its quantitative half.

## 2. Type size

Enumerated by instrumenting the drawing layer and recording every size actually
written:

```
distinct type sizes used across all 8 figures: [8.5, 9.0, 9.5]
minimum: 8.5  ->  floor is 8.5
```

Three sizes, nothing below the 8.5 pt floor, and — because every asset is placed
at scale 1.0 — these are the *printed* sizes. `Fig.save()` raises if any glyph
is smaller than the floor, so a regression fails the build.

paper-rc1 rendered at 4.9–6.2 pt in nine of ten figures.

## 3. Geometry and collision

Layout is measured, not eyeballed. Every box, chip, note, tick label, axis title
and panel label is registered with `Fig.claim()`, which raises `Collide` if the
region overlaps a previously claimed region or leaves the canvas. **A figure
with an overlap or a clipped label cannot be built.** Several such failures were
raised and fixed during development, including a y-axis title landing in a
neighbouring panel and a note running past the canvas edge.

`panel_boxes()` reserves each panel's left gutter from that panel's own share of
the width, computed from its measured tick-label widths. The paper-rc1 defect in
which a right panel's rotated y-axis title was drawn inside the left panel
(Figures 8, 9 and 10) is structurally impossible in v2.

| Check | Result |
|---|---|
| Clipping (glyph or mark crossing the bounding box) | none; guarded by `claim()` |
| Overlap between inked elements | none; guarded by `claim()` |
| Hidden or occluded observation | none; deterministic `dodge()` replaces random jitter, and summary bars are drawn under markers |
| Text crossing a connector | none; connector labels are white-backed chips placed off the line, and every connector is orthogonal with rounded corners |
| Legend covering data | none; every legend is a row above the plot rectangle |
| Axis-label collision | none; per-panel measured gutters |
| Panel heights equal within a figure | yes, in all five multi-panel figures |
| Panel labels `(a)`/`(b)`/`(c)` on a shared baseline | yes |
| In-plot titles or subtitles | none; the caption is the title |
| Uniform tick intervals | yes, including V2-8(a), which paper-rc1 had non-uniform |
| Data occupies ≥ 70 % of panel height | yes |

## 4. Grayscale

Rendered with `pdftoppm -gray` and read at 190 dpi. Every figure remains
interpretable.

| Figure | Non-colour channels carrying the encoding |
|---|---|
| V2-1 | state names in text (`UNCRYPTED`, `CRYPTED`, `DEAD`); solid / dashed / dotted connector styles; `delivery blocked` labelled in place |
| V2-2 | one series; step order and in-box text |
| V2-3 | panel titles, step text, dashed worker lane, invariant strip |
| V2-4 | circle vs triangle; direct labels `one core at 97.6%` and `eight cores at 14.9-38.5%`; value labels on the bars |
| V2-5 | circle (`off`) vs triangle (`both`); direct labels `off` and `both` at the series |
| V2-6 | one series; median bar distinct from open markers |
| V2-7 | filled = favourable vs open = unfavourable; dashed zero vs solid mean; direct mean label |
| V2-8 | four fixed shapes for the four conditions; filled vs open for sign; dashed zero vs solid mean |

No figure identifies a series by hue alone.

## 5. Reproducible rebuild

Full rebuild of all eight assets, then SHA-256 comparison against the committed
files:

```
conceptual/v2_investigation.pdf:   OK
conceptual/v2_recv_inversion.pdf:  OK
conceptual/v2_stock_vs_steal.pdf:  OK
generated/v2_blocking.pdf:         OK
generated/v2_gate_a.pdf:           OK
generated/v2_gate_b.pdf:           OK
generated/v2_steering.pdf:         OK
generated/v2_wake_cost.pdf:        OK
```

Byte-identical. `pageCompression=1, invariant=1` and no timestamps in the output.

## 6. Evidence assertions

Each quantitative figure re-derives its headline values from committed data and
aborts on mismatch. Verified negative test — expected Gate A CPU effect
tampered from −3.66 % to −3.99 %:

```
evidence check failed: Gate A CPU percent: expected -3.99, observed -3.66
exit=1
```

Values asserted at build time:

| Figure | Assertions |
|---|---|
| V2-4 | default 4.08–4.13 Gb/s; port-aware 8.99 Gb/s; hottest default core 97.6 % softirq and 100 % busy; exactly 8 port-aware cores above 10 %; ranks 13–40 ≤ 0.1 %; 40 CPU rows per CSV |
| V2-5 | 50 valid dose-sweep rows; 5 reps in every cell; medians 34.4 / 15.2 at 0 µs and 34.6 / 3.8 at 10 µs; native stock 483 116 polls, 1.3593 µs, 0.0218907747 CE; 10-µs stock 0.023144 CE; per-poll range 1.1421–1.3593 µs |
| V2-6 | 9 UNCRYPTED rows; 3 reps per delay; episodes 150 175–297 735; means 34.6–93.9 µs; worst >1 ms share ≤ 1.1 % |
| V2-7 | 12 complete blocks x 4 conditions; recomputed means match the analyzer to 6e-5; +1.96 % and −3.66 %; CI95 [+0.0343,+0.1297] and [−0.2038,−0.1459]; 9/12 and 12/12 favourable; p = 0.0103 and p = 0.000488 |
| V2-8 | 8 complete blocks; mean −0.047 CE, −1.17 %; CI95 [−0.245,+0.134]; **3/8 favourable**; p = 0.6562; 32 loads spanning 3.8012–3.8027 Gb/s; max target deviation 0.071 % |

`p = 0.000488` is derived from the analyzer's printed resolution floor
(`2/4096 = 0.000488281`), not typed in as a string as it was in paper-rc1.

## 7. Baseline defects and their disposition

All 72 defects recorded in `V2_VISUAL_BASELINE_AUDIT.md` §6 are addressed.

| Class | Baseline | v2 | How |
|---|---|---|---|
| Text crossing an arrow | 2 | 0 | white-backed chips offset from orthogonal connectors |
| Axis-label collision | 3 | 0 | per-panel measured gutters (`panel_boxes`) |
| Legend covering / carrying data | 4 | 0 | legends are rows above the plot; V2-4 gained a real throughput panel |
| Hidden or clipped markers | 8 | 0 | deterministic `dodge()`; summary bars under markers; axis headroom |
| Clipped text | 1 | 0 | measured layout; `claim()` guards the canvas |
| Floating / unexplained labels | 7 | 0 | text lives in a box, a chip, a note, or an axis label |
| Inconsistent baseline or alignment | 7 | 0 | shared slots and baselines; figure-centred invariant strip |
| Panel-size / symmetry mismatch | 3 | 0 | equal panel heights and widths; one shared grammar in V2-3 |
| Redundant in-plot title vs caption | 5 | 0 | no in-plot titles; results live in the caption and Table 3 |
| Inconsistent font family or weight | 4 | 0 | one family, three sizes, scale 1.0 everywhere |
| Inconsistent colour semantics | 3 | 0 | one meaning per hue; sign encoded by fill, not colour |
| Below-minimum rendered type | 9 | 0 | 8.5 pt floor, enforced at build |
| Poor use of column width | 4 | 0 | rank axis truncated on evidence; two merges; full width used |
| Misleading axis or aggregation | 4 | 0 | ordinal dose axis; uniform ticks; no connector across heterogeneous cells |
| Missing panel labels | 8 | 0 | `(a)`/`(b)`/`(c)` on every multi-panel figure |

## 8. Scientific invariance

The redesigned figures display the same scientific evidence as paper-rc1.

- Same source files, same filters, same grouping, same aggregation, same
  confidence intervals, same treatment labels, same declared status.
- No value was typed into a figure; no data was smoothed, resampled, binned, or
  removed; no outlier was dropped; no repetition was hidden. Every observation
  paper-rc1 plotted is still plotted.
- One display change carries interpretive weight and is recorded in
  `V2_FIGURE_MAPPING.md` §V2-5: the straight line paper-rc1 drew between the
  0 µs and 10 µs cost cell means is removed. The points and the cell means are
  unchanged; only the between-dose connector is gone, because in a cell holding
  two windows with very different values that connector reached a value no
  window ever had. Nothing was added or removed from the data.
- One provenance discrepancy was found while tracing values and is **left
  unresolved by design**, since it is a scientific decision rather than a figure
  decision: `FIGURE_DATA_SOURCES.md` declares `_0613` as the only valid source
  for the (10 µs, `off`) cost cell, while the generator includes `_0539` as
  well. V2-5 plots exactly the same six cells as paper-rc1 so the displayed
  evidence is unchanged. See `V2_FIGURE_MAPPING.md` §"Open item".

## 9. Ownership

Files created on this branch:

```
docs/paper/V2_VISUAL_BASELINE_AUDIT.md
docs/paper/V2_FIGURE_STYLE.md
docs/paper/V2_FIGURE_MAPPING.md
docs/paper/V2_CAPTION_DRAFTS.md
docs/paper/V2_VISUAL_AUDIT.md
paper/figures/conceptual/v2_recv_inversion.pdf
paper/figures/conceptual/v2_investigation.pdf
paper/figures/conceptual/v2_stock_vs_steal.pdf
paper/figures/generated/v2_steering.pdf
paper/figures/generated/v2_wake_cost.pdf
paper/figures/generated/v2_blocking.pdf
paper/figures/generated/v2_gate_a.pdf
paper/figures/generated/v2_gate_b.pdf
scripts/paper/v2_style.py
scripts/paper/make_conceptual_v2.py
scripts/paper/make_figures_v2.py
scripts/paper/.gitignore
```

Verified untouched against `paper-rc1` (`git diff --stat` empty):
`paper/main.tex`, `paper/abstract.tex`, `paper/02`–`paper/07`, `paper/tables/*`,
`paper/reference.bib`. No paper-rc1 figure asset was modified or deleted; the v2
assets sit alongside them until integration accepts them. No experimental data,
analyzer output, or `report/` file was touched.

## 10. Known limitations

- The paper still references the paper-rc1 assets, so `paper/main.pdf` builds
  unchanged. Switching the references is the integration agent's step.
- V2-1 (330 pt) and V2-3 (292 pt) are tall for full-width floats, because each
  replaces content that previously occupied two column figures or a figure plus
  an eight-line caption. If page budget becomes tight, V2-1 panel (b) is the
  natural candidate to split back out.
- The in-figure notes intentionally duplicate a little of the caption's
  qualifying language so that a figure lifted into a talk still carries its
  scientific boundary. The caption drafts are written to complement rather than
  repeat them, but the integration agent should re-read the pairs together.
