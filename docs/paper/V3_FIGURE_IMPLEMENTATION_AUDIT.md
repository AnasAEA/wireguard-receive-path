# V3 figure implementation audit

Implementation record for the eight v3 figures. Written by the Figure Agent on
`paper/v3-figures`.

- **Scaffold base:** `paper/v3-scaffold` = `da95f4a284875e2d77557179ca340978c0351ee6`
- **Worktree:** `../wireguard-paper-v3-figures`, branch `paper/v3-figures`
- **Base verified:** `git rev-parse origin/paper/v3-scaffold` matched the
  required hash before the branch was created; the new worktree's `HEAD`
  matched it and `git status --porcelain` was empty.
- **Scaffold build:** `make -C paper` succeeds on the unchanged scaffold via
  `tectonic`; `main.pdf`, 14 pages. The temporary placeholder boxes for
  Figures 1 and 2 are present as expected and were inspected in place.
- **Inspection:** every asset rendered standalone at 200 dpi in colour and at
  190 dpi in grayscale; an untracked two-column `acmart[sigconf,10pt]` proof
  built with all eight assets at their intended widths and read at fit-page,
  100%, 150% and approximate print size.

---

## 1. Final asset inventory

| # | Asset | Page size (pt) | Intended width | Placed with | Scale | SHA-256 (first 16) |
|---|---|---|---|---|---|---|
| 1 | `paper/figures/conceptual/v3_architecture.pdf` | 506 x 232 | full | `width=\textwidth` | 1.000 | `f49f5ee8ebf9cb6d` |
| 2 | `paper/figures/conceptual/v3_inversion.pdf` | 506 x 180 | full | `width=\textwidth` | 1.000 | `f6b39b9d4abc97c9` |
| 3 | `paper/figures/conceptual/v3_stock_vs_steal.pdf` | 506 x 262 | full | `width=\textwidth` | 1.000 | `55a23b73d9ee5afb` |
| 4 | `paper/figures/generated/v3_steering.pdf` | 506 x 218 | full | `width=\textwidth` | 1.000 | `b750f07e474c3f8a` |
| 5 | `paper/figures/generated/v3_wake_cost.pdf` | 506 x 312 | full | `width=\textwidth` | 1.000 | `9771d4774a728330` |
| 6 | `paper/figures/generated/v3_blocking.pdf` | **241 x 300** | **single column** | `width=\columnwidth` | 1.000 | `fb135faae0197788` |
| 7 | `paper/figures/generated/v3_saturated.pdf` | 506 x 220 | full | `width=\textwidth` | 1.000 | `d043da3daaa5672e` |
| 8 | `paper/figures/generated/v3_matched.pdf` | 506 x 220 | full | `width=\textwidth` | 1.000 | `8d04da5459e5f0fd` |

`\columnwidth` = 241.15 pt and `\textwidth` = 506.295 pt, so authoring at
exactly 241 or 506 leaves a residual scale of 0.9994 / 1.0006. **No asset is
placed at a fractional width**, so the authored point size is the printed point
size and the 8.5 pt floor holds on the page.

## 2. Source file inventory

| Source | Builds | SHA-256 (first 16) |
|---|---|---|
| `scripts/paper/v3_style.py` | shared drawing system for all eight | `ce3eefb75542a6a8` |
| `scripts/paper/make_conceptual_v3.py` | Figures 1, 2, 3 | `65088766765316c8` |
| `scripts/paper/make_figures_v3.py` | Figures 4–8 | `799976685f67acb1` |

```
python3 scripts/paper/make_conceptual_v3.py --all
python3 scripts/paper/make_figures_v3.py --all
python3 scripts/paper/make_figures_v3.py --column-proof DIR   # width proofs
```

The v2 modules (`v2_style.py`, `make_conceptual_v2.py`, `make_figures_v2.py`)
are **untouched**. v3 is a new entry point rather than a change of v2
behaviour, so v2 assets stay rebuildable byte-for-byte for rollback; this was
verified by rebuilding all eight v2 assets on this branch and confirming an
empty `git status`.

## 3. Intended figure width

| # | Recommendation | Basis |
|---|---|---|
| 1 | `figure*` full width | ten required objects and a four-box ingress row; at column width the asset would place at scale 0.476 and drive 9 pt type to 4.3 pt, far below the floor |
| 2 | `figure*` full width | four lanes plus a nine-unit time axis; see §6 for the measured column test |
| 3 | `figure*` full width | two panels of identical geometry, five shared structures each |
| 4 | `figure*` full width | column also viable; full width keeps (b)'s twelve ranks uncrowded |
| 5 | `figure*` full width | the two-row grid needs the width for (a)'s five doses |
| 6 | **`figure` single column** | measured; see §8 |
| 7 | `figure*` full width | twelve paired blocks per panel, two equal-weight panels |
| 8 | `figure*` full width | twelve-block-wide result panel plus a validity panel |

The Integration Agent owns the final placement decision.

## 4. Figure 1 — architecture design

**Structure.** One ingress row forks into two lanes of identical geometry. The
left lane is the per-peer *ordered* path and ends at the network stack; the
right lane is the device-wide *shared parallel* path and only publishes state
back. Reading either lane top-to-bottom answers "what happens next"; comparing
them answers "why are there two".

All required objects are present: NIC; hardware RX queue; NIC-driver NAPI;
UDP / WireGuard receive; per-peer ordered queue (P1/P2/P3, head marked, with an
ordering barrier); device-wide decrypt ring (six job tokens); three normal
per-CPU decrypt workers; WireGuard per-peer ordered-delivery NAPI; network
stack.

**Publication split.** A single trunk drops from `UDP / WireGuard receive` into
the empty gutter, then distributes to both lanes. The queue arm lands on **P3**,
the tail, because a packet is appended in arrival order; the ring arm lands on
the ring's left end, because a ring slot carries no order. One chip, `the same
packet`, labels the fork.

**Required lane labels.** `per-peer ordered release` and `shared parallel work`
are the two lane titles, each in a reserved header strip so a lane title can
never read as belonging to the structure beneath it. `receive steering acts
here` is braced over the hardware RX queue and the NIC-driver NAPI, which are
exactly the objects steering acts on.

**Two-NAPI visual distinction.** Both NAPI contexts are drawn as **chamfered**
boxes, a shape used by nothing else in the figure set, so they read as the same
*kind* of object. They then separate on three further channels:

| | NIC-driver NAPI | WireGuard ordered-delivery NAPI |
|---|---|---|
| shape | chamfered | chamfered |
| fill | neutral grey, `tint(MID, 14)` | blue, `tint(STEAL, 13)` |
| border | grey `#5A5A5A` | blue `#0072B2` |
| lane | ingress row | inside `per-peer ordered release` |
| label | "NIC-driver NAPI" | "WireGuard per-peer ordered-delivery NAPI" |

Grayscale keeps shape, luminance and the written labels, so the distinction
does not depend on hue.

**"Scheduling a worker does not reserve a packet."** Encoded structurally
rather than stated: **ring tokens are anonymous and identical; queue cells are
named P1/P2/P3 and carry states.** The ring records jobs, the queue records
order. The caption states the fact once in words; the graphic does not repeat
it, and the v2 free-floating box that said it is gone.

**Excluded by requirement:** no P1/P2 timeline, no memory barriers, no
acquire/release semantics, no consume-lock detail, no diagnostic results, no
large explanatory note.

## 5. Figure 2 — inversion timeline design

Four lanes on one schematic time axis: `arrival`, `decryption`,
`ordered-delivery poll`, `delivery`. All ten required events appear in order.

Three choices carry scientific weight:

- **Two discrete poll boxes with a visible gap.** One box spanning the interval
  would claim the poll stays blocked. It does not: it observes the incomplete
  head, delivers zero, and completes. A dotted inspection connector runs from
  poll #1 up to P1's still-running decrypt bar, labelled `head still
  UNCRYPTED`, and the poll box itself is labelled `0 delivered`.
- **No ring and no worker are drawn.** The figure must not imply that P1 is
  necessarily still queued in the device ring, or that worker scheduling is the
  only delay source. Only the four claimed lanes appear.
- **P2 is delivered, not dropped.** The closing interval reads `P1, then P2`.

**Blocked interval.** The amber `cannot advance` block spans exactly the two
completion instants, and the two dashed guides land on its edges, so the
five-second reading is "P2 finished here, delivery resumed only there". The gap
between the end of the blocked interval and the delivery block is deliberate:
delivery resumes when a later poll runs, not at the instant P1 completes.

**Lane order within `decryption`.** P2's bar is drawn above P1's so that P1's
bar borders the poll lane and the inspection connector reaches it without
passing behind P2's completion label. Arrival order is carried unambiguously by
the arrival ticks and by the bars' left edges, not by lane order.

This figure is substantially simpler than v2 Figure 1(b): 180 pt tall against
the 330 pt combined v2 asset, with no in-lane sentences.

## 6. Figure 2 column-width test

Authored full width. A column version was evaluated by measurement, not by eye:
at 241 pt the lane-label block alone is 70.6 pt, leaving 145 pt for a
nine-unit time axis. The `P1 decrypting` bar would fall to 81 pt (its label
needs 62 pt, leaving 9 pt of padding), the poll boxes to 10 pt, and the two
interval labels `cannot advance` (72 pt) and `P1, then P2` (57 pt) would no
longer fit inside blocks of 40 pt and 26 pt. Recommendation: **full width**.

## 7. Figure 3 — mechanism design

The v2 figure was two vertical lists of full sentences. v3 is a system diagram
built from the objects Figure 1 introduces.

**Identical geometry.** Both panels contain the same five structures at the
same coordinates: network stack (y=222), per-peer ordered queue with an
incomplete head and a ready follower (y=194), one WireGuard NAPI CPU (y=148),
device-wide ring with eight tokens (y=74), dashed worker lane (y=34). **Only
the arrows differ.** That is what makes the comparison instant, and it stops a
reader inferring that stealing adds structure when all it adds is an action.

**Panel (a), stock.** The NAPI CPU reaches the head; a chip reads `reaches the
head`; below the CPU, `0 delivered, poll returns`. Release is blocked by an
amber stub ending in a bar, short of the *same* network stack box panel (b)
reaches. The ring is annotated `jobs stay pending`.

**Panel (b), bounded stealing.** One pull arrow leaves the CPU's left side and
lands inside a bracket spanning exactly four tokens, labelled `≤ k jobs per
pass`. Below the CPU, `decrypts them in sequence`. A dashed teal arrow — the
same shape and colour the worker completions use in Figure 1 — carries each
finished job into the queue, labelled `normal completion path`. A recheck arrow
returns to the head, and a teal release arrow reaches the network stack
labelled `P1, then P2`.

**How each guardrail is encoded in geometry alone:**

| Guardrail | Visual encoding |
|---|---|
| `k` is not a CPU, thread or worker count | exactly **one** NAPI box and **one** pull arrow in the panel |
| `k` is a per-pass job bound | a bracket over exactly four individually countable tokens |
| a stolen job need not belong to the blocked peer | tokens are anonymous and identical; no token is drawn as "the head's job" |
| stealing does not drain the ring | both panels show the same eight pending tokens |
| ordered delivery is preserved | the ready follower P2 stays behind the head in both panels; the release arrow leaves **from the head** |
| normal workers do not stop | the worker lane is present and connected to the ring in **both** panels, labelled `keep running` |
| the outcome difference is one action | blocked stub in (a) against release arrow in (b), against the same stack box |

**Invariant footer.** Three short axis-style labels, not sentence boxes:
`one CPU · ≤ k per pass · head order unchanged`. The v2 three-sentence caveat
box below the panels is gone; those sentences are in the caption draft.

**Panel gutter:** 46 pt, wider than v2's 34 pt, with a full-height grey rule at
its centre.

## 8. Figure 6 width decision (master plan C4)

C4 required a column-width attempt, with a documented revert if anything clips
or collides. Three layouts were built and measured:

| Layout | Result |
|---|---|
| single column, two panels side by side | **fails.** Each plot rectangle collapses to 58.3 pt and the build raises: `Rect(text:(b) 160.2,171.1-175.7,179.0) overlaps Rect(text:Episodes per 30-s wind 45.2,171.5-162.3,179.0)` |
| **single column, two panels stacked** | **passes.** Every tick label, all nine repetitions, and all six median bars stay clear at print size; the panels share one x-axis title |
| full width, side by side | also passes; spends 104,236 pt² of page on three dose positions per panel |

**Shipped: the stacked single-column layout (241 x 300 pt).** It satisfies C4's
condition that nothing clips or collides, it is a layout the storyboard
explicitly permits ("two small panels stacked or side by side"), it removes the
unnecessary full-width whitespace the brief flags, and it converts a full-width
float into a column float — which is what the reassessment asked for to relieve
full-width pressure in the diagnosis section. It uses 72,300 pt² against the
full-width fallback's 104,236 pt².

The two rejected layouts are reproducible outside the repository:

```
python3 scripts/paper/make_figures_v3.py --column-proof /tmp/v3widths
```

If the Integration Agent prefers full width for page-flow reasons, that build
emits `v3_blocking_fullwidth_fallback.pdf`, which passes every check and can be
promoted by changing one default in `figure_blocking`.

## 9. Removed figure and removed furniture

**The text-only investigation figure is not reproduced.** No v3 replacement was
created: no research-journey diagram, no text-only evidence chain, no prose in
connected rectangles, no schematic quantitative strip repeating Figures 5 and
6. The historical asset `paper/figures/conceptual/v2_investigation.pdf` remains
in the repository and is not referenced by any v3 float.

**Bordered methodology strips removed** — one per figure, five in total:

| Figure | v2 in-figure text removed | New home |
|---|---|---|
| 4 steering | 3-line box: observed-range, rank truncation, fixed-flow | caption draft + `\Description` |
| 5 wake | 4-line box: exploratory/descriptive split, load-comparability, kretprobe, no-interval | caption draft |
| 6 blocking | 1-line box: descriptive, not latency | caption draft |
| 7 saturated | 2-line box: within-block difference definition | caption draft |
| 8 matched | 3-line box: target deviation, mismatch, non-equivalence | caption draft |

Also removed: Figure 4's on-bar scatter markers and their marker legend (the
x-axis already names the two bars); Figure 1's free-floating "A scheduled
worker takes the next available ring job" note; Figure 3's two columns of
full-sentence boxes and its bottom caveat box; Figure 6's in-plot "median"
label, which the legend already states.

## 10. Quantitative layout decisions

**Figure 4.** Two panels retained. Panel (a) keeps the observed-range whisker
and direct value labels; the redundant on-bar markers are gone and the legend
now serves only panel (b)'s two line series. Bar width was reduced from
`w/2.3` to `w/3.4` so the two bars no longer touch.

**Figure 5.** Two-row grid: (a) dose response full width on top; (b) measured
duration per empty poll and (c) aggregate empty-poll CPU cost side by side
beneath. All five repetitions per cell remain visible with median line and IQR
whiskers. The panel-(a) y range extends to 48 to make room for a `wasted polls
removed` row carrying 56 / 63 / 66 / 78 / 89%, each re-derived at build time
from the two plotted medians at that dose; data still occupy 76% of the panel
height.

(b) and (c) are made unmistakably different by y-axis title, unit, panel title
and scale: `mean duration (µs)` on 0–1.7 against `aggregate busy CE` on
0–0.026. **Both are zero-based deliberately.** Truncating either axis would
visually magnify a difference the paper's argument depends on being small; a
zero baseline is what carries the "very little CPU" reading. This is a
conscious departure from the v2 style rule that data should occupy ≥70% of
panel height, and it is recorded here rather than silently applied.

**No connector** is drawn between the 0 µs and 10 µs cost cells. They are two
categorical conditions, not a sampled continuous cost response
(`V2_COST_PROVENANCE_AUDIT.md`). The multi-window cell is tied to its own
summary by a vertical connector and labelled `n=2`; every other cell shows
exactly one observation, so its `n` is countable from the plot.

**Figure 7.** Equal panel widths and heights, because the endpoints are
co-primary and neither may look like the lead result.

**Figure 8.** Panel weights 0.78 / 1.22, giving 145.6 pt to the validity check
and 227.7 pt to the result. The marker legend is dropped — panel (a)'s x-axis
already names all four conditions — and the remaining favorable/unfavorable key
is positioned above panel (b) only, because panel (a) draws open markers for
all four conditions and a key above it would invite reading those as
unfavorable blocks. The 3.8000 Gb/s target line is not drawn: it lies below the
plotted range, and every window is within 0.071% of it, so a target line would
be indistinguishable from the axis. The caption carries the deviation.

## 11. Figure 5 provenance

The audited per-cell source policy is carried forward unchanged and is now
**enforced in code**:

| Delay | Treatment | Window | Role |
|---:|---|---|---|
| 0 µs | `off` | `costacct_20260706_0613/bpf_d0_off.txt` | plotted |
| 0 µs | `both` | `costacct_20260706_0539/bpf_d0_both.txt` | plotted |
| 0 µs | `both` | `costacct_20260706_0613/bpf_d0_both.txt` | plotted |
| 10 µs | `off` | `costacct_20260706_0613/bpf_d10000_off.txt` | plotted, **authoritative** |
| 10 µs | `both` | `costacct_20260706_0539/bpf_d10000_both.txt` | plotted |

`_0539`'s 10 µs / `off` window is **excluded** from both cost panels because its
delivered load was never re-established after a load-process failure, so it is
not a load-comparable replication. It remains admissible only as a non-cold
per-poll timing observation, which is what supports the paper-wide 1.14–1.36 µs
range. The generator asserts the exclusion directly:

```python
require(all(w != "0539" for _, _, _, w in cost[(10, "off")]),
        "the 10-us/off aggregate cell must come from _0613 only")
```

Also excluded: `_0539/d0/off` (80-poll cold window), `_0613/d10000/both`
(74-poll cold window), and all `perf` artifacts.

The plotted load-comparable durations span 1.1558–1.3593 µs. The broader
1.14–1.36 µs range is a caption/body statement, not a plotted extent.

## 12. Source-data map

| Figure | Committed source | SHA-256 |
|---|---|---|
| 4 | `data/cloudlab/cpu_sd_spread.csv` | `191e63593eb95c3d1a133117332aaad51c06bfe73d44402aa50b6fa35deb30c2` |
| 4 | `data/cloudlab/cpu_sdfn_spread.csv` | `d9c3cf88e4bfa5281f12480feefa8acd5da6b99b41e125531dc2c70edc355ec8` |
| 4 | `docs/cloudlab/CLOUDLAB_EXPERIMENTS_LOG_RAW.md` (throughput ranges) | parsed at build time |
| 5a | `data/cloudlab/decsweep_20260706_0321.csv` | `f8152062ae309878b774b701834943e92fbb0d33b0a03baa8d38f5a810918ebc` |
| 5b,c | five BPF windows listed in §11 | hashes in `V2_COST_PROVENANCE_AUDIT.md` |
| 6 | `data/cloudlab/stallclass_20260710_0332.csv` | `1089c65b7619d8fa86b3ec4346723e3829747321ed5100d4b4178b59a9a9a688` |
| 7 | `data/cloudlab/confirm_20260716_090437.csv` | `b08287815cb146683c72e45573f299bb4f430e08041bfba6d8342821d8cf97b0` |
| 7 | `data/cloudlab/confirm_20260716_090437.analysis.txt` | `7894161281248b2e235a6e1e1ff5e2cef3d29f66eb01fe59d3870c941dc85634` |
| 8 | `data/cloudlab/fixedload_cpu_20260718_024625.csv` | `8c7138d61fe90f27bdc33080f361530331f78635240863d3e0b6865eef7cde4c` |
| 8 | `data/cloudlab/fixedload_cpu_20260718_024625.analysis.txt` | `2cc478af297a3d2db9e37c56c1420ab0b4a5a8ced715ec0f943c0c8b91104ced` |

All ten hashes match the values recorded in `V2_FINAL_FIGURE_DATA_AUDIT.md` and
`V2_COST_PROVENANCE_AUDIT.md`. **No raw data, analyzer output, or `report/`
file was modified.**

### Included and excluded rows

| Figure | Included | Excluded, and why |
|---|---|---|
| 4 | all 40 CPU rows per condition; top 12 ranks displayed | ranks 13–40 not displayed; asserted ≤0.1% and disclosed in the caption/description |
| 5a | all 50 `status=ok` rows (5 doses x 2 conditions x 5 reps) | none |
| 5b,c | the five windows in §11 | `_0539/d10000/off` (load validity), two cold windows, all `perf` artifacts |
| 6 | all 9 `class=uncrypt` rows | `class` values other than `uncrypt`; the superseded `stallclass_20260709_0727.csv` rerun |
| 7 | all 12 blocks x 4 conditions; all 12 paired differences per endpoint | none |
| 8 | all 32 load windows; all 8 paired CPU differences | none |

No observation is dropped, smoothed, binned, resampled, duplicated, or hidden.
No unfavourable paired point is omitted: Figure 7 shows 3 unfavourable
throughput blocks and Figure 8 shows 5 unfavourable CPU blocks.

## 13. Numerical assertions

The build re-derives every headline value from the committed evidence and
aborts on mismatch. Values asserted:

| Figure | Assertions |
|---|---|
| 4 | 40 rows per CSV; default 4.08–4.13 Gb/s; port-aware 8.99 Gb/s; hottest default core 97.6% softirq and 100% busy; exactly 8 port-aware cores above 10%; ranks 13–40 ≤0.1%; **per-core softirq totals 105.0 and 238.0** |
| 5a | 50 valid rows; 5 reps in every cell; medians 34.4 / 15.2 at 0 µs and 34.6 / 3.8 at 10 µs; **removed shares 56/63/66/78/89% re-derived from those medians**; **condition totals 857.13 and 260.86** |
| 5b,c | `_0613`-only rule for the 10 µs/`off` aggregate; native stock 483,116 polls, 1.3593 µs, 0.0218907747 CE; 10 µs stock 0.023144 CE; plotted range 1.1558–1.3593 µs |
| 6 | 9 `uncrypt` rows; 3 reps per delay; episodes 150,175–297,735; means 34.6–93.9 µs; worst >1 ms share ≤1.1%; **per-delay medians 163,360 / 211,617 / 226,552 and 71.0 / 54.9 / 67.6 µs**; **totals 1,902,615 episodes and 533.1 µs** |
| 7 | 12 complete blocks x 4 conditions; recomputed means match the analyzer to 6e-5; means +0.0818 and −0.1757; +1.96% and −3.66%; CI95 [+0.0343,+0.1297] and [−0.2038,−0.1459]; 9/12 and 12/12 favourable; p = 0.0103 and p = 0.000488 |
| 8 | 8 complete blocks; mean −0.047 CE, −1.17%; CI95 [−0.245,+0.134]; **an explicit check that the interval crosses zero**; 3/8 favourable; p = 0.6562; 32 loads spanning 3.8012–3.8027 Gb/s; max target deviation 0.071%; worst required paired mismatch 0.0316% |

`p = 0.000488` is derived from the analyzer's printed resolution floor
(`2/4096`), not typed in.

### Negative tests

Two classes were run and both are required to fail the build.

**Tampered expectation** — the saturated CPU effect changed from −3.66% to
−3.99% in the script:

```
evidence check failed: saturated CPU percent: expected -3.99, observed -3.66
exit=1
```

**Perturbed source data** — one *interior* observation multiplied by 1.02 in
each dataset, never a first or last row, then the affected figure rebuilt:

| Dataset | Result |
|---|---|
| `stallclass_20260710_0332.csv` | fails: `duration median at 5 us: expected 54.9, observed 55.998…` |
| `cpu_sd_spread.csv` (plotted rank) | fails: `default per-core softirq total: expected 105.0, observed 106.0` |
| `cpu_sdfn_spread.csv` (plotted rank) | fails: `port-aware per-core softirq total: expected 238.0, observed 239.0` |
| `decsweep_20260706_0321.csv` | fails: `total plotted off repetitions: expected 857.13, observed 857.897` |
| `confirm_20260716_090437.csv` | fails: `saturated throughput mean: expected 0.0818, observed 0.0891…` |
| `fixedload_cpu_20260718_024625.csv` | fails: `matched CPU mean: expected -0.047, observed -0.0377…` |

The first run of this test exposed a real gap: the blocking, steering and dose
assertions originally pinned only extremes and four medians, so a perturbed
*interior* observation built cleanly. Per-cell medians and per-series totals
were added, which makes all 9 blocking observations, all 80 per-core rows and
all 50 dose repetitions load-bearing. Every dataset is restored after each
test; `git status --porcelain data/` is empty.

One perturbation is deliberately tolerated: adding 0.001 to a core whose
softirq occupancy is 0.0 does not fail, because it is below both the figure's
drawing resolution and the disclosed ≤0.1% tail bound. Any change to a rank the
figure actually plots does fail.

## 14. Annotation-clearance assertions

The previous integration shipped a mean annotation touching a marker that
earlier reviews missed. v3 makes that a build failure.

`Fig.protect()` registers every mark an annotation may never approach:
each plotted observation, the zero line, the mean line, **the whole CI95 band**
(not merely its edges), the panel frame and the panel baseline.
`Fig.assert_clear(rect, min_gap, what)` re-measures a chosen rectangle against
that set and raises `Collide` on violation.

The mean-label placement in `paired_panel` searches **the same rectangle the
assertion will later measure, against the same protected set**, over a 0.5 pt
pad ladder in both directions from the mean line (away from zero first), and
201 horizontal positions per height. Searching one box and checking another is
how a near-miss survives review; here a position that passes the search cannot
fail the assertion. Minimum clearance: **2.5 pt**.

This fired twice in development and both were real defects:

```
annotation clearance failed for throughput difference (Gb/s) mean label:
Rect(annot:mean +0.0818 67.5,119.4-131.2,126.5) is -0.02 pt from
Rect(observation 125.7,126.5-133.3,134.0), minimum is 2.00 pt
```

and, after the band was protected as a whole rather than only at its edges, a
second failure that moved both saturated labels and the matched label out of
their CI bands entirely. Final placements: Figure 7(a) above the band,
Figure 7(b) below it, Figure 8(b) below it — each at the smallest pad that
clears, so the label still reads as belonging to its band.

The same collision system guards every figure: `Fig.claim()` raises if any box,
chip, label or tick region overlaps another or leaves the canvas. Nine such
failures were raised and fixed during development, including a lane title
running through a structure name and a chip leaving the canvas.

**Known limitation.** `claim()` tracks inked *regions*; it does not track
connector paths. Text-over-connector defects were therefore found by rendering
and reading, not by assertion, and four were fixed this way: the fork arm
through `per-peer ordered queue` and through `device-wide decrypt ring` in
Figure 1, the inspection connector through `P2 CRYPTED first` in Figure 2, and
the pull arrow through both `≤ k jobs per pass` and `decrypts them in sequence`
in Figure 3. A connector-aware guard is the main remaining automation gap
(§20).

## 15. Gutter measurements

Ink-to-ink clearance from the left panel's right frame to the leftmost glyph
the right panel draws:

| Figure | Panel widths (pt) | Ink-to-ink gutter | Widest y tick in the right panel |
|---|---|---:|---:|
| 4 steering | 198.3 / 198.3 | **42.0** | 16.2 |
| 5 (b),(c) | 192.9 / 192.9 | **42.0** | 24.3 |
| 7 saturated | 185.8 / 185.8 | **42.0** | 26.0 |
| 8 matched | 145.6 / 227.7 | **42.0** | 20.6 |
| 3 mechanism | 224.0 / 224.0 | **46.0** + centre rule | n/a |
| 1 architecture | 230.0 / 230.0 | **30.0** | n/a |

v2 used 28–34 pt. Every gutter exceeds the widest y tick label in the
neighbouring panel by at least 15.7 pt, and each panel's gutter is reserved
from **its own** share of the width, so a rotated y title cannot physically
reach the previous panel. Figure 6 is stacked and has a vertical separation of
46 pt between panel (a)'s x tick labels and panel (b)'s title.

## 16. Font sizes and typography

One family across all eight assets: **Bitstream Vera Sans**, ReportLab's
bundled face and the direct ancestor of DejaVu Sans, so the figure set is one
typeface in the Latin range and matches the v2 assets during coexistence.

| Role | Size | Weight |
|---|---|---|
| Panel label `(a)` `(b)` `(c)` | 9.5 pt | bold |
| Node text, axis titles, direct labels | 9.0 pt | regular |
| Tick labels, chips, notes, state names | 8.5 pt | regular / bold |

Three distinct sizes; **8.5 pt is the floor and is enforced** — `Fig.save()`
raises if any glyph is smaller, and it fired once during development when the
queue-cell state name was set at 8.0 pt to buy cell width. The fix widened the
cells rather than shrinking the type, because the written state name is the
channel that keeps `UNCRYPTED` and `CRYPTED` apart in grayscale.

Because every asset is placed at scale 1.0, these are the *printed* sizes.

**Notation.** All numbers reach the page through one formatter, `v3_style.num`,
which emits a leading zero and a true minus (U+2212). There is no second code
path, so the v2 defect of `.25` on the axis against `-0.1757` in an annotation
cannot recur. `ENDASH` (U+2013) is used between the ends of a value range
(`4.08–4.13 Gb/s`, `14.9–38.5%`), because a minus sign there would read as
subtraction. `µ` is U+00B5 throughout; `Gb/s`, `CE`, `CI95`, `wg_steal`, `off`,
`both`, `steal4`, `bsteal4` follow the frozen spellings.

## 17. Colour and grayscale encoding

Okabe–Ito, one meaning per hue across the whole set:

| Role | Hex | Used for |
|---|---|---|
| stock / off | `#D55E00` | `off`, stock behaviour, panel (a) of Figure 3 |
| wake treatment / ready | `#009E73` | `both`, `CRYPTED`, completion paths, delivery |
| stealing / WireGuard NAPI | `#0072B2` | `steal4`, `wg_steal`, the NAPI context, paired differences |
| incomplete / blocked / pending | `#E69F00` | `UNCRYPTED`, ring tokens, blocked intervals |
| `bsteal4` | `#7B3294` | the fourth treatment level |
| ink / mid / grid | `#1A1A1A` / `#5A5A5A` / `#DCDCDC` | rules, secondary text, gridlines |

`#C0392B` is reserved for `DEAD` and is used nowhere. **Sign is never encoded
by hue**: paired points use the treatment colour and sign is read from the zero
line and marker fill.

Colour is never the only channel. Every figure was rendered with
`pdftoppm -gray` at 190 dpi and read:

| Figure | Non-colour channels carrying the encoding |
|---|---|
| 1 | chamfer shape for NAPI contexts; written state names; solid vs dashed connectors; anonymous tokens vs named cells; lane titles |
| 2 | bar length and position; written state names; two discrete poll boxes; dashed guides |
| 3 | identical geometry; written state names; bracket extent; blocked stub vs release arrow; dashed worker lane |
| 4 | circle vs triangle; direct labels `one core at 97.6%` and `eight cores at 14.9–38.5%`; value labels on the bars |
| 5 | circle (`off`) vs triangle (`both`); direct series labels; the removed-share row |
| 6 | one series; median bar offset from the marker column |
| 7 | filled = favorable vs open = unfavorable; dashed zero vs solid mean; direct mean label |
| 8 | four fixed shapes for four conditions; fill for sign; dashed zero vs solid mean |

No figure identifies a series by hue alone. The palette is colourblind-safe
(Okabe–Ito) and adjacent series differ in luminance.

## 18. Reproducibility

Full rebuild from scratch, then SHA-256 comparison against the committed files:

```
conceptual/v3_architecture.pdf     OK
conceptual/v3_inversion.pdf        OK
conceptual/v3_stock_vs_steal.pdf   OK
generated/v3_blocking.pdf          OK
generated/v3_matched.pdf           OK
generated/v3_saturated.pdf         OK
generated/v3_steering.pdf          OK
generated/v3_wake_cost.pdf         OK
```

**Byte-identical.** `pageCompression=1, invariant=1`, no timestamps in the
output. The v2 assets were also rebuilt on this branch and are byte-identical
to their committed versions, confirming the rollback path.

Output contract, verified with `pdfinfo`, `pdffonts`, `pdfimages`:

- vector PDF, one page each;
- page size exactly 506 or 241 pt wide;
- fonts embedded **and** subset (`emb=yes`, `sub=yes`) in all eight;
- one font family per figure;
- **zero raster objects** in all eight;
- no transparency (flat tints only).

## 19. Caption word counts and visual proof

| # | Figure | Target | Draft |
|---|---|---:|---:|
| 1 | Architecture | 45–70 | 61 |
| 2 | Inversion | 40–60 | 51 |
| 3 | Mechanism | 60–85 | 78 |
| 4 | Steering | 50–75 | 63 |
| 5 | Wake response and cost | 70–100 | 84 |
| 6 | Incomplete-head blocking | 50–75 | 61 |
| 7 | Saturated confirmation | 60–85 | 68 |
| 8 | Matched-load confirmation | 60–85 | 80 |
| — | **Total** | **450–550** | **546** |

Every caption is inside its per-figure band and the total is inside the
paper-level band. Drafts and the duplication resolutions are in
`V3_CAPTION_DRAFTS.md`.

**Visual proof.** An untracked two-column `acmart[sigconf,10pt]` document was
built in the session scratchpad with all eight assets at their intended widths,
each captioned with its authored width, placement command, scale and caption
word count. It was read at fit-page, 100%, 150% and approximate print size, and
re-rendered in grayscale. The proof PDF and all raster renders are **not
committed**.

### Visual acceptance results

| Check | Result |
|---|---|
| Main purpose visible within five seconds | pass, all eight |
| Clipping (glyph or mark crossing the bounding box) | none; guarded by `claim()` |
| Overlap between inked regions | none; guarded by `claim()` |
| Hidden or occluded observation | none; deterministic `dodge()`, median bars offset from marker columns |
| Legend over data | none; every legend is a row above the plot rectangle |
| Text crossing a connector | none; four found by inspection and fixed (§14) |
| Detached notes | none |
| Bordered methodology box | none; five removed |
| Prose-heavy panel | none; the two v2 prose figures are redesigned or dropped |
| Visible panel gutter | 42–46 pt on side-by-side figures (§15) |
| Equal related-panel baselines | yes; panel labels share a baseline in every multi-panel figure |
| Font-size floor | 8.5 pt, enforced at build |
| Embedded and subset fonts | yes, all eight |
| Grayscale readability | pass, all eight |
| Colourblind-safe encoding | Okabe–Ito plus shape, fill, line style, direct labels |
| Correct bounding box | 506 or 241 pt exactly |
| Deterministic rebuild | byte-identical |
| Unauthorised source-data change | none |

Conceptual-figure semantic checks: every arrow direction was traced against the
mechanism (ingress → fork → both structures; ring → workers; workers →
completion → queue cell; head → NAPI → stack); the queue/ring distinction is
carried by named cells against anonymous tokens; the two NAPI contexts are
distinct in shape context, fill, border and label; no drawn relation implies a
claim the guardrails forbid.

Quantitative-figure checks: every required observation is visible and
countable; zero lines are at zero; sign encoding is by fill and position, never
hue; means and CIs come from the committed analyzer; descriptive and
inferential status are not mixed — Figure 5 draws no interval at all, and the
only bands in the set are the two paired-bootstrap CI95s.

## 20. Unauthorised-file audit

Files created or modified on this branch:

```
paper/figures/conceptual/v3_architecture.pdf
paper/figures/conceptual/v3_inversion.pdf
paper/figures/conceptual/v3_stock_vs_steal.pdf
paper/figures/generated/v3_blocking.pdf
paper/figures/generated/v3_matched.pdf
paper/figures/generated/v3_saturated.pdf
paper/figures/generated/v3_steering.pdf
paper/figures/generated/v3_wake_cost.pdf
scripts/paper/v3_style.py
scripts/paper/make_conceptual_v3.py
scripts/paper/make_figures_v3.py
docs/paper/V3_FIGURE_IMPLEMENTATION_AUDIT.md
docs/paper/V3_CAPTION_DRAFTS.md
```

Every path is inside the Figure Agent's ownership. **Not touched:**
`paper/main.tex`, `paper/abstract.tex`, `paper/01`–`paper/07`,
`paper/floats/*`, `paper/tables/*`, `paper/reference.bib`, every v2 and
paper-rc1 figure asset, every v2 plotting script, `data/`, `report/`, and the
experimental implementation. No historical figure was overwritten or deleted.

## 21. Integration instructions

1. Bind the eight `v3_*` assets to the eight float files, replacing the two
   scaffold placeholder boxes and the six temporary v2 bindings **in one
   commit** (risk R12 in the master plan).
2. Use `width=\textwidth` inside `figure*` for Figures 1–5, 7 and 8, and
   `width=\columnwidth` inside `figure` for Figure 6. Do not scale any asset to
   a fractional width; that breaks the 8.5 pt floor.
3. Take caption text from `V3_CAPTION_DRAFTS.md` after scientific review. The
   drafts already implement the five caption/body duplication resolutions from
   master plan §15.
4. Write each `\Description` yourself. Three disclosures were moved out of the
   captions and belong there: Figure 4's rank truncation and its
   observed-range whisker, and Figure 6's empty-queue/`UNCRYPTED`-head
   classifier split.
5. Keep the frozen labels: `fig:architecture`, `fig:inversion`, `fig:stealing`,
   `fig:steering`, `fig:wake-cost`, `fig:blocking`, `fig:saturated`,
   `fig:matched`.
6. Figure 3 must float at or after its first reference in Design §4.3 (C12).
7. If page flow forces Figure 6 to full width, rebuild it with
   `figure_blocking(width=FULL, stacked=False)` and record the change; the
   fallback passes every check.
8. After binding, rerun both generators and confirm the assets are still
   byte-identical before the final build.

## 22. Remaining visual questions

1. **Figure 6 width is the one open layout call.** The column-stacked asset
   ships because it passes every measurement and relieves full-width pressure,
   but only the Integration Agent sees the final page flow. The full-width
   fallback is one flag away.
2. **Figure 5 panels (b) and (c) keep zero-based axes** and therefore break the
   v2 "data ≥70% of panel height" rule. This is deliberate (§10) and is the one
   place where a style rule was consciously overridden for a scientific reason;
   it deserves a second opinion.
3. **`claim()` does not track connectors.** Four text-over-connector defects
   were caught by reading renders rather than by assertion. A connector-aware
   guard would close the last gap between "the build passes" and "the figure is
   correct".
4. **Figure 1's height (232 pt) leaves whitespace at the foot of both lanes.**
   It is within budget and the lanes must stay the same height for the
   comparison to work, but a tighter variant is possible if page pressure
   demands it.
5. **The `wasted polls removed` row in Figure 5(a)** adds five numbers to a
   panel that already carries 50 observations. It is the panel's actual
   message and is re-derived at build time, but if the Integration Agent finds
   it crowded at print size, deleting that one row costs no evidence — the two
   plotted medians it is derived from stay on the page.
