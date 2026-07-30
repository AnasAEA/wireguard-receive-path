# V2 figure style guide

One frozen visual system for every figure in version 2 of the article. It is
binding on `paper/figures/conceptual/v2_*`, `paper/figures/generated/v2_*`, and
`scripts/paper/make_figures_v2.py`.

The governing rule: **a figure is sized for the place it will be printed, and
placed at scale 1.0.** Everything below follows from that.

---

## 1. Canvas and placement

Measured `acmart[sigconf,10pt]` constants:

| Constant | Value |
|---|---|
| `\columnwidth` | 241.15 pt |
| `\textwidth` | 506.295 pt |
| `\columnsep` | 24.0 pt |

| Class | Authored width | Placed with | Scale |
|---|---|---|---|
| Single column | **241 pt** | `\includegraphics[width=\columnwidth]` | 1.000 |
| Full width | **506 pt** | `\includegraphics[width=\textwidth]` | 1.000 |

**No figure is placed at a fractional width.** `0.92\textwidth` and
`0.95\textwidth` are forbidden: they shrink type below the minimum and waste
column width. Assets are authored at 241 pt or 506 pt exactly, so the scale
factor is 1.0 and the authored point size *is* the printed point size.

Height budget: single-column figures ≤ 200 pt; full-width figures ≤ 250 pt
unless the content genuinely needs more. Related figures use identical heights.

## 2. Typography

### Family

| Figure class | Family | Source | Loaded by |
|---|---|---|---|
| Conceptual (TikZ) | **DejaVu Sans** | TeX distribution (`dejavu`) | `fontspec` → `\setsansfont{DejaVuSans.ttf}` |
| Quantitative (ReportLab) | **Bitstream Vera Sans** | bundled with ReportLab | `pdfmetrics.registerFont(TTFont(...))` |

These are one typeface, not two. DejaVu Sans is a direct derivative of
Bitstream Vera Sans and inherits its Latin glyph outlines and metrics
unchanged, so the two halves of the figure set are visually identical in the
Latin range. Each half draws its font from a source that is already a hard
dependency of its own toolchain, so neither adds a new dependency and neither
depends on a machine-specific font path.

Rules:

- **One family per figure.** No serif fallback for italics, no Computer Modern
  math shift for inline numbers, no separate monospace family.
- Set `\renewcommand{\familydefault}{\sfdefault}` in every conceptual source so
  italic and bold resolve inside the sans family.
- Numbers, `$k$`, and units are set in the text font. If a symbol must be
  italic, use the font's own italic, not math mode.
- Identifiers (`wg_steal`, `wg_supp`, `wg_headwake`) are set in the text font at
  the same size as surrounding text, distinguished by weight, not by family.

### Size

Authored size equals rendered size (scale 1.0), so these are printed sizes:

| Role | Size | Weight |
|---|---|---|
| Panel label `(a)` `(b)` `(c)` | 9.5 pt | bold |
| Node text, series direct labels | 9.0 pt | regular |
| Axis title | 9.0 pt | regular |
| Tick label | 8.5 pt | regular |
| Secondary note, provenance annotation | 8.5 pt | regular |
| In-figure emphasis (state names, invariants) | 8.5 pt | bold |

**8.5 pt is the floor.** No glyph in any v2 figure is smaller. There is no
figure-level title type, because figures carry no in-plot titles (§5).

### Capitalization and notation

Sentence case for all labels and axis titles. Title Case only for panel titles
where a panel title is genuinely needed. No ALL-CAPS except packet states.

Frozen notation — these spellings are the only permitted ones:

| Concept | Written as |
|---|---|
| Stealing knob | `wg_steal` (never `wg-steal`, `wgsteal`, "steal budget knob") |
| Wake knobs | `wg_supp`, `wg_headwake` |
| Treatment labels | `off`, `both`, `steal4`, `bsteal4` (lower case, exactly as in the CSVs) |
| Core-equivalent | `CE`; one CE, 0.02 CE; never "core equivalents (CEs)" |
| Microsecond | `µs` (U+00B5) in all figures |
| Throughput | `Gb/s` (never `Gbps`, `Gbit/s`) |
| Confidence interval | `CI95` (never `95% CI`, `CI-95`) |
| Polling | `NAPI` |
| Receive softirq | `RX/softirq`; the execution context is `RX/NAPI` |
| Packet states | `UNCRYPTED`, `CRYPTED`, `DEAD` — small caps rendered as caps at 8.5 pt bold |
| Ring | `device-wide decrypt ring` |
| Queue | `per-peer ordered queue` |

`µs` must be an actual `µ`. paper-rc1 wrote `us` in every generated figure;
v2 does not.

## 3. Colour

Okabe–Ito, restrained to five roles. **A hue means one thing across the whole
figure set.**

| Role | Hex | Name | Used for |
|---|---|---|---|
| stock / off | `#D55E00` | vermillion | the `off` treatment, stock behaviour, the stock panel |
| wake-side treatment | `#009E73` | teal | `both`, `wg_supp`, `wg_headwake` |
| stealing treatment | `#0072B2` | blue | `steal4`, `wg_steal`, the stealing action, the NAPI context |
| incomplete / blocked | `#E69F00` | amber | `UNCRYPTED` state, pending ring work, blocked intervals |
| ready / delivered | `#009E73` | teal | `CRYPTED` state, successful delivery |
| failure | `#C0392B` | red | `DEAD` state **only**; used nowhere else |
| ink | `#1A1A1A` | near-black | rules, text, ordering barrier, zero lines |
| mid | `#5A5A5A` | grey | secondary text, stems, provenance notes |
| grid | `#DCDCDC` | pale grey | gridlines |

Tints for fills: 12 % of the hue over white for box fills, 22 % for state
chips, 18 % for confidence bands.

Two deliberate consequences:

- Teal carries both "wake-side treatment" and "ready state". These never
  co-occur in one panel, and both readings are "the good/settled thing", so the
  overload is safe. It is recorded here so it stays deliberate.
- **Sign of a paired difference is never encoded by colour.** paper-rc1 used
  orange for unfavourable blocks, which collided with orange = `off`. In v2 all
  paired points use the treatment colour, and sign is read from the zero line
  and from marker fill (filled = favourable, open = unfavourable). This frees
  orange to keep its single meaning.
- Red is reserved. No v2 figure currently needs it; it exists so that `DEAD`
  has a colour if a future figure shows the error path.

### Grayscale

Every plot must survive `pdftoppm -gray`. Colour is never the only channel:

| Channel | Rule |
|---|---|
| Marker shape | circle = `off`, square = `steal4`, triangle = `both`, diamond = `bsteal4`. Fixed across all figures. |
| Line style | solid = measured series; dashed = zero / target reference; dotted = guide |
| Fill | filled marker = favourable / terminal; open marker = unfavourable / pending |
| Direct labels | every series is labelled at its own line or has a shape key; no series is identified by colour alone |
| Pattern | conceptual fills carry a text label (`UNCRYPTED`, `CRYPTED`) in every case |

Luminance separation between adjacent series is ≥ 25 % so the grey renders
differ.

## 4. Geometry

| Property | Value |
|---|---|
| Box corner radius | 2 pt, every box, every figure |
| Box border weight | 0.6 pt |
| Panel frame / axis weight | 0.6 pt |
| Gridline weight | 0.4 pt |
| Connector weight | 0.9 pt (flow), 1.4 pt (emphasised action) |
| Arrowhead | `Latex[length=1.8mm]`, one style only |
| Node inner padding | 4 pt |
| Minimum gap between any two inked elements | 3 pt |
| Panel gutter (full-width, two panels) | 34 pt |
| Panel gutter (full-width, three panels) | 30 pt |

Rules:

- **Orthogonal connectors.** Horizontal and vertical segments with a single
  right-angle corner. Curved connectors are permitted only where two lanes must
  be joined across a gap, and then only as a symmetric rounded corner — never a
  free Bézier with `out=`/`in=` angles.
- **No text on a connector.** A connector label is placed in a white-filled
  chip offset perpendicular to the line, or the connector is broken to admit
  it. If neither fits, the statement moves to the caption.
- **No floating annotations.** Every piece of text is inside a box, inside a
  labelled chip, or is an axis/panel label. Text that annotates a step goes in
  that step's box.
- Nodes on the same conceptual row share a y-centre; nodes in the same column
  share an x-centre. Lane baselines are on a fixed pitch.
- Panels in a figure have **identical heights** and, unless the content demands
  otherwise, identical widths.
- Panel labels are `(a)`, `(b)`, `(c)`, bold 9.5 pt, top-left of each panel's
  content box, on a shared baseline across panels.
- Every asset is authored so its bounding box has ≥ 2 pt of clearance on all
  sides. Nothing may touch or cross the bounding box.

## 5. Plots

- **No in-plot figure title, no in-plot subtitle.** The LaTeX caption is the
  title. paper-rc1 had up to five stacked layers of heading text per figure;
  v2 has zero.
- **No result restated in the plot furniture.** Effect sizes, p-values, and
  favourable counts live in the caption and Table 3, not in panel subtitles.
- Panels carry a short **panel title** (≤ 5 words) only where the panel's
  subject is not obvious from its axis labels.
- Legends: placed **outside the data rectangle** — above the panel or in a
  reserved margin strip. A legend never overlaps the plot area. Where two or
  three series are separable, prefer **direct labels** at the series' own
  position and drop the legend entirely.
- Axes:
  - uniform tick intervals on linear axes, always;
  - the axis range is set from the data, with 6–10 % headroom, so data occupy
    ≥ 70 % of the panel height;
  - a data limit is never placed exactly on the frame (no clipped markers);
  - categorical or dose axes with unevenly spaced levels use **ordinal
    positions with the true value as the tick label**, so no level is
    compressed into a corner;
  - shared x-semantics across panels use one x-axis title, not one per panel.
- Points and summaries:
  - all observations are plotted; nothing is dropped, smoothed, or binned away;
  - overlapping observations are separated by deterministic offset, never by
    random jitter, and the offset is large enough that every point is countable;
  - a summary marker (mean/median) never occludes an observation — it is drawn
    as an open horizontal tick or an outlined marker offset from the column.
- Reference lines:
  - **zero line**: dashed, ink, 0.7 pt, drawn *under* the data;
  - **target line**: dotted, mid grey, 0.7 pt;
  - **mean line**: solid, treatment colour, 1.2 pt;
  - if a mean line falls within 3 pt of the zero line, the mean is additionally
    marked with a labelled tick in the margin so the two do not merge.
- Uncertainty:
  - a shaded band is a **paired-bootstrap CI95** and nothing else;
  - IQR is drawn as a whisker with end caps, never as a shaded band, so it is
    never mistaken for a CI;
  - **no inferential interval is drawn for descriptive or exploratory data.**
    Where a cell has no tested interval, the figure shows the observations and
    a mean tick, and the caption says the status.
- Cell sizes: where cells have unequal `n`, the plot states `n` per cell.

## 6. Output

| Requirement | Rule |
|---|---|
| Format | vector PDF, one page |
| Fonts | embedded and subset; verified with `pdffonts` (`emb=yes`, `sub=yes`) |
| Bounding box | authored width exactly 241 pt or 506 pt; ≥ 2 pt internal clearance |
| Raster content | none |
| Transparency | none (flat tints only), so grayscale and print behaviour are predictable |
| Determinism | conceptual figures compile from committed `.tex`; quantitative figures regenerate from committed data with `pageCompression=1, invariant=1` |
| Manual editing | **forbidden.** No numerical value is ever typed into an exported PDF. Every plotted number is read from committed evidence at generation time. |
| Assertions | each quantitative figure re-derives its headline values and fails the build on mismatch |

Naming: `v2_<slug>.tex` / `v2_<slug>.pdf`. v2 assets are created alongside the
paper-rc1 assets; **no paper-rc1 asset is overwritten or deleted on this
branch.** The integration agent chooses when to switch the references.

## 7. Compliance checklist

Applied to every figure in `docs/paper/V2_VISUAL_AUDIT.md`:

1. authored at 241 pt or 506 pt, placed at scale 1.0;
2. no glyph below 8.5 pt;
3. one font family; embedded and subset;
4. colours drawn only from §3, with each hue's single meaning honoured;
5. legible in grayscale through shape, style, fill, or direct label;
6. no text crossing a connector;
7. no legend inside the data rectangle;
8. no clipped, hidden, or occluded observation;
9. panels of equal height, with `(a)`/`(b)`/`(c)` on a shared baseline;
10. no in-plot title or subtitle, and no result restated in plot furniture;
11. uniform tick intervals; data ≥ 70 % of panel height;
12. every plotted value re-derived from committed evidence and asserted.
