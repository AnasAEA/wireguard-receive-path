# V2 figure mapping for the integration agent

Handoff table from the paper-rc1 figure set to the v2 set. **No section file is
edited on this branch and no paper-rc1 asset is overwritten**; the v2 assets sit
alongside the old ones so the integration agent can switch references when
ready.

Ten figures become eight: Figures 1+2 merge into V2-1, and Figures 6+7 merge
into V2-5.

## Build

```sh
python3 scripts/paper/make_conceptual_v2.py --all     # V2-1, V2-2, V2-3
python3 scripts/paper/make_figures_v2.py   --all      # V2-4 .. V2-8
```

Both require only ReportLab (`scripts/paper/requirements.txt`), already the
generator's single non-standard dependency. No TeX toolchain is needed to build
a figure. The quantitative generator fails the build if any headline value
stops matching the committed evidence.

## Placement contract

Every asset is authored at its final printed size, so the integration agent must
place it at **scale 1.0**:

| Class | `\includegraphics` |
|---|---|
| single column | `[width=\columnwidth]` |
| full width | `[width=\textwidth]` |

`0.92\textwidth` / `0.95\textwidth` must not be reused. They were what pushed
paper-rc1's type to 5.7 pt.

## Mapping table

| Old | Old file | New | New file | Size (pt) | Width | Panels | Data source | Takeaway |
|---|---|---|---|---|---|---|---|---|
| Fig. 1 + Fig. 2 | `c1_recv_overview.pdf`, `c2_eoi_timeline.pdf` | **V2-1** | `conceptual/v2_recv_inversion.pdf` | 506 x 330 | full | (a) execution model, (b) P1/P2 inversion | conceptual | Two structures, one ordered consumer; a poll can run and still deliver nothing |
| Fig. 3 | `c4_investigation.pdf` | **V2-2** | `conceptual/v2_investigation.pdf` | 241 x 272 | column | single flow, 5 steps | conceptual | Premature polls are real but cheap; the blocked interval is what is worth attacking |
| Fig. 4 | `c3_stock_vs_steal.pdf` | **V2-3** | `conceptual/v2_stock_vs_steal.pdf` | 506 x 292 | full | (a) stock, (b) bounded stealing | conceptual | The blocked NAPI CPU services pending ring work, then rechecks the head |
| Fig. 5 | `steering_baseline.pdf` | **V2-4** | `generated/v2_steering.pdf` | 506 x 244 | full | (a) throughput, (b) ranked softirq | `cpu_sd_spread.csv`, `cpu_sdfn_spread.csv`, `CLOUDLAB_EXPERIMENTS_LOG_RAW.md` | Port-aware hashing spreads *tunnels*, not one tunnel |
| Fig. 6 + Fig. 7 | `wake_delay_response.pdf`, `empty_poll_cost.pdf` | **V2-5** | `generated/v2_wake_cost.pdf` | 506 x 272 | full | (a) dose response, (b) per-poll cost, (c) aggregate cost | `decsweep_20260706_0321.csv`, `costacct_*/bpf_*.txt` | The wake path responds to decrypt delay, but the work it removes is worth hundredths of a core |
| Fig. 8 | `classified_blocking.pdf` | **V2-6** | `generated/v2_blocking.pdf` | 506 x 236 | full | (a) episode count, (b) mean duration | `stallclass_20260710_0332.csv` | Head blocking lasts tens of µs, far longer than a 1.2-µs empty poll |
| Fig. 9 | `gate_a_paired.pdf` | **V2-7** | `generated/v2_gate_a.pdf` | 506 x 248 | full | (a) throughput, (b) total busy CPU | `confirm_20260716_090437.csv` + `.analysis.txt` | Both co-primary endpoints pass in the favourable direction |
| Fig. 10 | `gate_b_matched.pdf` | **V2-8** | `generated/v2_gate_b.pdf` | 506 x 252 | full | (a) delivered load, (b) paired CPU | `fixedload_cpu_20260718_024625.csv` + `.analysis.txt` | Load matched tightly; the CPU contrast is a non-detection with a wide interval |

Tables 1, 2 and 3 are unchanged and remain owned by their existing files.

## Per-figure detail

### V2-1 — receive path and execution-order inversion

- **Merges** the pipeline diagram and the timeline. They teach one idea, and the
  reader had to hold Figure 1 in mind while reading Figure 2.
- Panel (a) shows the fork explicitly (`the same packet is published to both`),
  the shared ring, the normal per-CPU workers, the single per-peer
  ordered-delivery NAPI, and a dotted `schedules a per-CPU work item` path with
  an in-figure note that a scheduled worker takes the *next available* job.
- Panel (b) uses four aligned lanes: arrival, decryption, receive poll, delivery.
- **Two discrete poll boxes**, not one. This is deliberate: a single box spanning
  the blocked interval would imply the poll stays blocked, which
  `03-background-motivations.tex:110` denies ("The poll has observed the stall
  and will complete unless the head becomes ready").
- Moved to the caption: that the ring may still hold P1's own job, and that
  the interval is not decomposed into queueing, scheduling and crypto time.

### V2-2 — investigation progression

- The three floating side annotations (`real,`, `but cheap`, `longer-lived`) are
  gone. Each step now carries its own quantity on its own second line.
- Step 5 is visually distinguished as the target, not as a fifth observation.
- Moved from caption to figure: the 27 % → 13–15 %, 0.02 CE and 35–94 µs
  quantities, so the logic is readable without the caption.

### V2-3 — stock versus bounded stealing

- Two panels, one grammar: same step width, same baselines, same parallel-worker
  lane on the right of each.
- Panel (a) has four steps, panel (b) five, because the mechanism has five.
  Symmetry is carried by shared geometry, not by padding the shorter panel.
- The invariant strip is centred on the **figure**, not on panel (b).
- Moved to the in-figure note (and repeated in short form in the caption):
  a pass is not a poll; fewer than *k* may be available; a stolen job need not
  belong to the blocked peer; *k* is a job count, not CPUs or threads.
- The old figure's three undifferentiated "pending jobs" cells are gone; they
  implied the device ring has a defined order for one peer.

### V2-4 — receive steering

- **New panel (a).** paper-rc1 had no throughput panel; both headline values
  lived inside the legend text. Bars now carry 4.08–4.13 and 8.99 Gb/s, with the
  default's observed range drawn as a capped whisker and labelled as a range,
  not an interval.
- Panel (b) plots ranks 1–12 instead of 1–40. Measured justification: ranks
  13–40 are ≤ 0.1 % in both settings, asserted in the generator. The figure
  states this.
- Direct labels replace the data-bearing legend: `one core at 97.6%` and
  `eight cores at 14.9-38.5%`.
- The five-tuple boundary is stated in the figure note and the caption.

### V2-5 — wake response and empty-poll cost

- Merges Figures 6 and 7 into one three-panel float, freeing a float slot and
  putting the dose response next to the cost that undercuts it.
- Panel (a) uses **ordinal** dose positions with true labels (0, 1, 2, 5, 10).
  The old linear axis crushed three of five doses into the left fifth.
- All five repetitions per cell, deterministic dodge, median line, IQR whisker.
- **The one display change with interpretive weight:** paper-rc1 drew a straight
  line between the 0 µs and 10 µs *cell means* in the cost panels. Where a cell
  holds two windows with very different values, that line reaches a value no
  window ever had. V2-5 keeps the identical points and the identical cell means
  (drawn as a horizontal tick) but **draws no connector between doses**, so no
  trend is implied across two-point cells. No value changed; an affordance was
  removed.
- See §"Open item" below for a provenance question this exposed.

### V2-6 — classified incomplete-head episodes

- The clipped in-plot title is gone (paper-rc1's ran off both edges of the
  canvas).
- Each panel's y-axis title now sits in its own measured gutter, so
  `mean duration (µs)` can no longer land inside panel (a).
- One shared x-axis title, centred under the figure, instead of two.
- Median bar drawn under the markers so it cannot occlude a repetition.

### V2-7 — saturated paired confirmation

- Identical panel dimensions; `(a)`/`(b)` labels on a shared baseline.
- Sign is encoded by **marker fill** (filled = favourable), not hue. paper-rc1
  used orange squares for unfavourable blocks, and orange is the `off`
  treatment's colour in four other figures.
- Zero line dashed under the data; mean line solid; CI95 band tinted; the mean
  is directly labelled on the side away from zero.
- Four layers of stacked heading text removed. Effect sizes, p-values and
  favourable counts belong to the caption and Table 3, which remains the formal
  endpoint record.
- `p = 0.000488` is now derived from the analyzer's printed resolution floor
  (`2/4096 = 0.000488281`) rather than typed into the plot as a string.

### V2-8 — matched-load confirmation

- Panel (a)'s load axis is 3.8010–3.8030 with **uniform** 0.0005 ticks.
  paper-rc1 used 3.7999–3.8030 with a first interval twice the others, and left
  ~45 % of the panel empty below the data.
- The 3.8000 target is stated numerically in the figure note rather than drawn
  as a line far below the data, so the panel can show the match at a resolution
  where it is visible.
- Deterministic dodge makes all 32 windows countable; paper-rc1's jitter merged
  several.
- Panel (b): the mean line (−0.047 CE) is labelled below the line so it cannot
  merge with the zero line, which is the figure's whole point — the mean is
  near zero *and* the interval is wide.

## Terminology normalised across the set

`µs` (was `us` in every generated figure) · `wg_steal` · `CE` · `Gb/s` ·
`CI95` · `NAPI` · `RX/softirq` · `off` / `both` / `steal4` / `bsteal4` ·
`UNCRYPTED` / `CRYPTED` / `DEAD`.

## Open item for the science / integration owner

Not a figure decision, found while tracing plotted values.

`docs/paper/FIGURE_DATA_SOURCES.md` ("Figure C") declares the valid provenance
for the (10 µs, off) cost cell as `_0613` only. `make_figures.py:370-371`
includes both `_0539` (0.003857 CE, 101 312 polls) and `_0613` (0.023144 CE,
513 524 polls). `05-evaluation.tex:155` cites the singular `_0613` value.

**V2-5 plots exactly the same six cells as paper-rc1**, so the displayed
evidence is unchanged and this branch takes no position. If the science owner
rules that `_0539` does not belong in that cell, remove the corresponding entry
from the `cells` list in `make_figures_v2.py:figure_wake_cost` and the figure
regenerates with no other edit.
