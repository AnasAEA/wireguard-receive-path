# V2 visual baseline audit of paper-rc1 figures

Baseline commit: `609ac218b9d78884145c6ce9590ade0cc4121e4e` (tag `paper-rc1`).
Build: `tectonic -X compile paper/main.tex`, 13 pages, letter (612 x 792 pt).
Inspection: page renders at 130 dpi (fit page), 320 dpi (100 % zoom and above),
plus standalone PDF inspection with `pdfinfo` / `pdffonts`.

This document records defects only. It proposes no prose, numerical, or
interpretive change. Every headline value in the baseline figures was verified
against the committed evidence and is correct; the problems below are
typographic, geometric, and compositional.

---

## 1. Measured layout constants

`acmart[sigconf,10pt]` was measured by compiling a probe document:

| Constant | Value |
|---|---|
| `\textwidth` | 506.295 pt = 7.032 in |
| `\columnwidth` (two-column body) | 241.15 pt = 3.349 in |
| `\columnsep` | 24.0 pt |
| `\baselineskip` | 12.0 pt |

## 2. Placement scale factors and *rendered* type sizes

This is the single most important table in the audit. Several figures are
authored at one size and placed at another, so the type size the reader sees is
not the size in the source.

| Figure | Asset | Native width | Placed at | Scale | Smallest authored type | **Rendered** |
|---|---|---|---|---|---|---|
| 1 | `c1_recv_overview.pdf` | 343.25 pt | `\columnwidth` | **0.703** | 7.0 pt (`\scriptsize`) | **4.9 pt** |
| 2 | `c2_eoi_timeline.pdf` | 305.38 pt | `\columnwidth` | **0.790** | 7.0 pt | **5.5 pt** |
| 3 | `c4_investigation.pdf` | 214.91 pt | `\columnwidth` | **1.122** | 8.0 pt | 9.0 pt |
| 4 | `c3_stock_vs_steal.pdf` | 542.63 pt | `0.95\textwidth` | **0.886** | 7.0 pt | **6.2 pt** |
| 5 | `steering_baseline.pdf` | 241.2 pt | `\columnwidth` | 1.000 | 6.2 pt | **6.2 pt** |
| 6 | `wake_delay_response.pdf` | 241.2 pt | `\columnwidth` | 1.000 | 6.2 pt | **6.2 pt** |
| 7 | `empty_poll_cost.pdf` | 241.2 pt | `\columnwidth` | 1.000 | 6.2 pt | **6.2 pt** |
| 8 | `classified_blocking.pdf` | 241.2 pt | `\columnwidth` | 1.000 | 6.2 pt | **6.2 pt** |
| 9 | `gate_a_paired.pdf` | 504 pt | `0.92\textwidth` | **0.924** | 6.2 pt | **5.7 pt** |
| 10 | `gate_b_matched.pdf` | 504 pt | `0.92\textwidth` | **0.924** | 6.2 pt | **5.7 pt** |

**Finding B0 (systemic, affects 9 of 10 figures).** Rendered label type ranges
from 4.9 pt to 6.2 pt. Nothing in the figure set except Figure 3 reaches a
readable minimum. The target is 8.5–9 pt rendered.

**Finding B1 (systemic).** Three different scale factors are in use (0.70,
0.79, 0.89, 0.92, 1.00, 1.12). Identical authored type therefore prints at
different sizes in adjacent figures, and stroke weights differ correspondingly.
Figure 3 is the only asset that is *up*scaled, so its rules are heavier than
every other figure's.

**Finding B2 (systemic).** Full-width assets are placed at `0.95\textwidth` and
`0.92\textwidth` rather than `\textwidth`, which both shrinks the type and
wastes 25–40 pt of usable column width on figures that are already cramped.

## 3. Font inventory

All fonts are embedded and subset in all ten assets — this is correct and must
be preserved.

| Asset group | Families |
|---|---|
| Conceptual (TikZ) | LMSans9, LMSans8, LMSans10-Bold, LMRoman7/8/10, LMRomanCaps10, LMMonoLt10-Bold, CMR8, CMR9, CMMI8, CMMI9, CMSY8 |
| Quantitative (ReportLab) | BitstreamVeraSans-Roman, BitstreamVeraSans-Bold |

**Finding B3 (systemic).** The conceptual figures draw on **eleven** font
faces across four families (Latin Modern Sans, Latin Modern Roman, Computer
Modern, Latin Modern Mono). Within a single figure, `c3_stock_vs_steal.pdf`
mixes LMSans9 for node text, LMRoman8-Italic for notes, LMRomanCaps10 for state
names, CMMI8 for `$k$`, and LMMonoLt10-Bold for `wg_steal`. The conceptual and
quantitative halves of the paper share no typeface at all.

**Finding B4.** `c1`, `c2`, `c3` set body text with `\sffamily` but italic
notes fall back to LMRoman-Italic (a serif), because Latin Modern Sans Italic is
not loaded. Notes therefore render in a different family from the boxes they
annotate.

## 4. Per-figure defects

### Figure 1 — `c1_recv_overview.pdf` (page 3, receive overview)

| # | Defect | Class |
|---|---|---|
| 1.1 | The word `deliver` sits **on** the poll→stack arrow and overlaps the `network stack` box corner. | text crossing an arrow |
| 1.2 | Teal dashed completion arrows (`worker`→`P1`, `worker`→`P3`) cross the amber `ring`→`worker` arrows at near-tangent angles, producing an unreadable tangle under the queue. | connector crossing |
| 1.3 | The black curved `enqueue`→`P3` connector is an uncontrolled Bézier (`out=-125,in=45`) that grazes the decrypt-ring box. | uncontrolled curved arrow |
| 1.4 | `head` (4.9 pt) is 1.5 mm below `per-peer ordered queue` (5.6 pt); the two labels read as one broken line. | cramped label |
| 1.5 | `publish` floats in whitespace to the right of its arrow rather than on it. | unexplained floating label |
| 1.6 | `single consumer` italic serif label is orphaned below the poll box with no rule connecting it. | floating label |
| 1.7 | Aspect ratio 343 x 135 pt (2.54:1) forces the 0.703 downscale of B0. | poor use of column width |
| 1.8 | Workers are labelled only `worker`; nothing distinguishes them as the *normal* decrypt workers that V2-1 must contrast with the stealing CPU. | missing semantics |
| 1.9 | No panel label. | inconsistent labelling |

### Figure 2 — `c2_eoi_timeline.pdf` (page 3, inversion timeline)

| # | Defect | Class |
|---|---|---|
| 2.1 | `P2 arrives` collides with the lower border of the `P1 decrypting` bar. | overlap |
| 2.2 | `delivery blocked` italic text is set **on top of** a 45° hatch fill; the hatch strokes run through the glyphs. | illegible label |
| 2.3 | The blue two-line note `poll runs: head still / incomplete, 0 delivered` is unconnected to its event dot and its second line nearly touches the time axis. | floating label |
| 2.4 | Lanes are `P1 (head)` / `P2` / `delivery`. There is no explicit *arrival*, *decryption*, or *receive poll* lane, so arrival ticks, decrypt bars, and the poll event share lanes with different meanings. | inconsistent baseline |
| 2.5 | The teal "completion cap" is a 0.35-unit strip at the right end of each amber bar; at 0.79 scale it is ~2 pt wide and effectively invisible. | hidden marker |
| 2.6 | The time-axis arrow floats 1.25 units below the delivery lane, detached from the lane structure, and its `time` label sits at the extreme right edge. | misalignment |
| 2.7 | The `deliver P1, then P2` box abuts the hatched interval with no gap. | cramped |
| 2.8 | No panel label. | inconsistent labelling |

### Figure 3 — `c4_investigation.pdf` (page 4, investigation logic)

| # | Defect | Class |
|---|---|---|
| 3.1 | Three floating side annotations — `real,` (teal), `but cheap` (amber), `longer-lived` (blue) — hang outside the boxes in three different colours, at three different vertical offsets, with a stranded trailing comma on `real,`. They are exactly the "unexplained floating label" pattern. | floating labels |
| 3.2 | `longer-lived` wraps onto two lines and drops below its box's vertical centre. | misalignment |
| 3.3 | The annotations extend the figure's bounding box to the right, so the boxes are left-of-centre in the column while the labels create a ragged right edge. | misalignment |
| 3.4 | Box heights vary (2-line, 2-line, 2-line, 3-line, 3-line) with a fixed 5 mm gap, so vertical rhythm is irregular. | panel-size mismatch |
| 3.5 | `$0.02$~CE` sets the number in CMMI/CMR math while the surrounding text is LMSans — a visible family shift mid-sentence. | inconsistent font |
| 3.6 | The asset is *up*scaled 1.122x, making its rules heavier than every neighbouring figure. | inconsistent weight |

### Figure 4 — `c3_stock_vs_steal.pdf` (page 5, stock vs stealing)

| # | Defect | Class |
|---|---|---|
| 4.1 | `recheck ordered head` is drawn **across** the thick blue steal arrow; the arrow passes through the words. | text crossing an arrow |
| 4.2 | `poll stops: nothing to deliver` right-aligns into and touches the `P1 UNCRYPTED` box border. | overlap |
| 4.3 | The panels are not symmetric. Panel (a) has a 3-cell `pending jobs` stack with no counterpart in (b); (b) has `resume ordered delivery` with no counterpart in (a). Node positions do not correspond. | panel mismatch |
| 4.4 | The two bottom notes sit at different baselines: `poll completes; jobs may remain` at y = −3.65, the invariants strip at y = −4.35. | inconsistent baseline |
| 4.5 | The invariants strip (`k=4 bounds one pass · one CPU, sequential · order preserved`) is centred on **panel (b)**, not on the figure, so a figure-wide statement reads as a panel-(b) caption. | misalignment |
| 4.6 | `consume + decrypt sequentially` floats at top-right, detached from the arrow midpoint it describes. | floating label |
| 4.7 | Panel titles `Stock` and `wg_steal (bounded pass)` are centred at x = 2.3 and x = 10.9, which are not the visual centres of their panels. | misalignment |
| 4.8 | Neither panel shows the ordered *sequence* the mechanism requires; both are static scatters of boxes, so the reader cannot see "consume up to k → decrypt → complete → recheck head". | missing semantics |
| 4.9 | The three amber `pending jobs` cells are undifferentiated squares that read as a queue with defined order, which the device ring is not. | misleading geometry |
| 4.10 | No `(a)` / `(b)` panel labels. | inconsistent labelling |
| 4.11 | The caption is eight lines of bold text carrying five separate caveats — a paragraph-sized substitute for an unclear figure. | caption overload |

### Figure 5 — `steering_baseline.pdf` (page 8, steering)

| # | Defect | Class |
|---|---|---|
| 5.1 | **Ranks 9–40 carry no information.** Measured: `sd` ranks 9–40 are ≤ 0.1 % and ranks 17–40 are exactly 0.0 %; `sdfn` ranks 11–40 are exactly 0.0 %. About 80 % of the horizontal space plots zeros. | poor use of column width |
| 5.2 | There is **no throughput panel**. The two headline numbers (4.08–4.13 and 8.99 Gb/s) appear only as text inside the legend. | data smuggled into legend |
| 5.3 | The legend block sits inside the axes at top-right and carries data values, not just series keys. | legend covering data |
| 5.4 | The `sd` rank-1 marker is at 97.6 % with `ylim` max 100; the marker and its line cap are clipped by the top frame. | clipped / hidden marker |
| 5.5 | In-plot bold title (9.4 pt) + grey subtitle (6.6 pt) + caption all state the same conclusion. The in-plot title is *larger* than the caption's type and competes with it. | redundant title |
| 5.6 | Markers are drawn only at ranks 1,2,3,4,5,8,16,24,32,40 — a hand-picked subset that hides the shape between ranks 5 and 8, exactly where `sdfn` decays. | hidden markers |
| 5.7 | Axis labels 6.5 pt, ticks 6.2 pt. | minimum type |

### Figure 6 — `wake_delay_response.pdf` (page 9, wake dose-response)

| # | Defect | Class |
|---|---|---|
| 6.1 | The legend is drawn at y = height − 35 while the plot box top is at height − 36; the legend sits **on** the top frame, inside the data area, one gridline above the `off` series at 36.8 %. | legend covering data |
| 6.2 | The delay axis is linear over {0,1,2,5,10}, so the three lowest doses are compressed into the left 20 % of the axis while 40 % of the axis is the empty 5→10 gap. Points, IQR whiskers, and caps overlap at 0, 1, 2. | hidden markers |
| 6.3 | Open 1.6-pt markers with ±0.035 jitter overlap heavily; at delay 2 the five `both` values span 11.31–12.10 % and are visually one blob. | hidden markers |
| 6.4 | In-plot title + subtitle + caption repeat the same statement three times. | redundant title |
| 6.5 | Ticks 6.2 pt, axis labels 6.5 pt. | minimum type |

### Figure 7 — `empty_poll_cost.pdf` (page 9, poll cost)

| # | Defect | Class |
|---|---|---|
| 7.1 | The right panel has **no y-axis label**. Instead a bold `aggregate busy CE` string is drawn inside the top of its plot area, where it collides with the 0.025 gridline and sits directly above the 0.0231 data point. | axis-label collision |
| 7.2 | The left panel has a rotated y-axis label; the right panel does not. The two panels are formatted differently for no reason. | inconsistent formatting |
| 7.3 | The `off`/`both` legend is inside the left panel's plot area on its top frame. | legend covering data |
| 7.4 | Cell sizes are unequal and undeclared: (0, off) n=1, (0, both) n=2, (10, off) n=2, (10, both) n=1. A straight line is drawn between the two cell means, so a segment between an n=1 and an n=2 mean reads as a trend. | misleading aggregation |
| 7.5 | The `off` cell at 10 µs contains 0.0231 CE (`_0613`) **and** 0.0039 CE (`_0539`). Their mean, 0.0135, is what the line reaches — a value that corresponds to no measured window and that no reader can reconstruct from the plot. See §5. | misleading aggregation |
| 7.6 | No `(a)` / `(b)` panel labels; the panels are told apart only by their tick formats. | inconsistent labelling |
| 7.7 | Figures 6 and 7 are two half-height single-column floats that answer one question, consuming two float slots and two captions. | poor use of column width |

### Figure 8 — `classified_blocking.pdf` (page 9, classified blocking)

| # | Defect | Class |
|---|---|---|
| 8.1 | **The in-plot title is clipped at both edges.** `Ordered-head stalls last tens of microseconds` at 9.4 pt bold is wider than the 241.2 pt canvas; the leading `O` and the trailing `s` are cut by the page box. | clipping |
| 8.2 | **The right panel's y-axis label is drawn inside the left panel.** The right box starts at x = 137.1 pt and its rotated label is placed at x = 108.1 pt, while the left panel spans x = 36–120.1 pt. `mean duration (us)` therefore runs vertically through the left panel's plot area and gridlines. | axis-label collision |
| 8.3 | The filled median diamond is drawn over the open repetition circles at the same x; at delay 10 (left panel) the median 226 552 and the observation 213 154 nearly coincide and the diamond occludes the circle. | hidden marker |
| 8.4 | `injected delay (us)` is repeated as an x-axis label under both panels. | redundancy |
| 8.5 | No `(a)` / `(b)` panel labels. | inconsistent labelling |
| 8.6 | The seam between panels is 17 pt wide and must carry the right panel's tick labels *and* axis label; it cannot. | panel spacing |

### Figure 9 — `gate_a_paired.pdf` (page 11, Gate A)

| # | Defect | Class |
|---|---|---|
| 9.1 | **The right panel's y-axis label overlaps left-panel data.** Right box x₀ = 266 pt, label at x = 237 pt; the left panel spans x = 43–247 pt. `total busy CPU difference (CE)` runs through the left panel and **partially occludes the block-12 marker (−0.0397) and its stem**. | axis-label collision, hidden marker |
| 9.2 | Four layers of text sit above the panels (figure title 9.4 pt bold, figure subtitle 6.6 pt, two panel titles 7.6 pt bold, two panel subtitles 6.2 pt) and a fifth below (caption). The panel subtitles restate Table 3 verbatim. | redundant title |
| 9.3 | Unfavourable blocks switch to an **orange square** while favourable blocks are **blue circles**. Orange is the `off`/stock treatment colour in Figures 5, 6, 7 and 10-left. The same hue means "stock treatment" in four figures and "unfavourable block" here. | inconsistent colour semantics |
| 9.4 | Block 4's throughput delta is +0.0049 Gb/s; its marker is centred on the dashed zero line and is partly hidden by it. | hidden marker |
| 9.5 | Placed at `0.92\textwidth`, so 6.2 pt ticks render at 5.7 pt — the smallest type in the paper other than Figure 1. | minimum type |
| 9.6 | No `(a)` / `(b)` panel labels. | inconsistent labelling |
| 9.7 | `p=0.000488` is a hard-coded string in the subtitle even though the analyzer prints the resolution floor (`2/4096 = 0.000488281`) on line 3 of the analysis file. | reproducibility gap |

### Figure 10 — `gate_b_matched.pdf` (page 11, Gate B)

| # | Defect | Class |
|---|---|---|
| 10.1 | **The right panel's y-axis label overlaps the left panel.** Same construction as 9.1: the rotated `total busy CPU difference (CE)` crosses the left panel's right frame beside the `bsteal4` cluster. | axis-label collision |
| 10.2 | **The load axis has non-uniform tick spacing**: 3.8000, 3.8010, 3.8015, 3.8020, 3.8025, 3.8030. The first interval is twice the others on a linear axis. | misleading axis |
| 10.3 | The axis runs 3.7999–3.8030 while the data span 3.8012–3.8027, so ~45 % of the panel height is empty and the "exact match" the panel exists to show is visually compressed. | poor use of space |
| 10.4 | The `off` cluster (8 points in 3.8016–3.8018) and the `both` cluster (8 points in 3.8015–3.8017) are jittered by only ±0.12 x-units; several markers coincide exactly and cannot be counted. | hidden markers |
| 10.5 | The mean line (−0.047 CE) and the dashed zero line are 0.047 CE apart, which at this scale is ≈ 1 pt after the 0.92 downscale. They visually merge, destroying the figure's main message that the mean is near zero **but the interval is wide**. | overlap |
| 10.6 | Same orange-square / blue-circle sign encoding as 9.3, with the same collision against the `off` treatment colour used in the left panel of the same figure. Orange means `off` on the left and "unfavourable" on the right — **within one figure**. | inconsistent colour semantics |
| 10.7 | Five layers of redundant heading text, as 9.2. | redundant title |
| 10.8 | No `(a)` / `(b)` panel labels. | inconsistent labelling |

## 5. Data-provenance discrepancy found during the audit

Not a visual defect; recorded because it was found while tracing plotted values
and it is **out of this agent's ownership** to resolve.

`docs/paper/FIGURE_DATA_SOURCES.md` §"Figure C" states the valid provenance as:

> 10-us/off from `_0613` for comparable load

`scripts/paper/make_figures.py:370-371` includes **both** `_0539` and `_0613`
for the (10 µs, off) cell:

```
(10, "off", DATA / "costacct_20260706_0539/bpf_d10000_off.txt"),
(10, "off", DATA / "costacct_20260706_0613/bpf_d10000_off.txt"),
```

Measured values for that cell: `_0613` = 0.023144 CE (513 524 polls),
`_0539` = 0.003857 CE (101 312 polls). `paper/05-evaluation.tex:155` cites
the singular "a comparable stock window consumed 0.0231 CE", i.e. `_0613`.

**Action taken in v2:** none. Figure V2-5 plots exactly the same six cells as
paper-rc1 so the displayed evidence is unchanged. The v2 figure additionally
labels each point with its window provenance and cell `n`, which makes the
discrepancy visible instead of averaging it away. **Resolving whether `_0539`
belongs in the (10 µs, off) cell is a scientific decision for the science /
integration owner, not a figure decision.**

## 6. Defect totals

| Class | Count |
|---|---|
| Text crossing an arrow | 2 |
| Axis-label collision (label inside neighbouring panel) | 3 |
| Legend covering data / carrying data | 4 |
| Hidden or clipped markers | 8 |
| Clipped text | 1 |
| Floating / unexplained labels | 7 |
| Inconsistent baseline or alignment | 7 |
| Panel-size or panel-symmetry mismatch | 3 |
| Redundant in-plot title vs caption | 5 |
| Inconsistent font family or weight | 4 |
| Inconsistent colour semantics | 3 |
| Below-minimum rendered type | 9 |
| Poor use of column width | 4 |
| Misleading axis or aggregation | 4 |
| Missing panel labels | 8 |
| **Total** | **72** |
