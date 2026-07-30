# V3 Figure Purpose and Storytelling Reassessment — Agent 3

Independent figure-purpose, visual-storytelling, and professional-design review.
This pass challenges whether each figure deserves to exist and whether it earns
the page area it consumes. It does not edit figures or paper source.

- BASE: `origin/paper/v2-release-candidate` = `e1fbd33e898bc6ca538fd19febccd9cdceab896e`
- Worktree: `../wireguard-paper-v3-figure-review`, branch `paper/v3-figure-review`
- Build: `make -C paper` succeeds; `main.pdf`, 15 pages, 470 KiB.
- Inspection: every figure rendered at 300 dpi in color and grayscale; every
  built page rendered at 150 dpi; captions and surrounding body text read in
  full (`03-background-motivations.tex`, `05-evaluation.tex`).

Current figure inventory (all included as `figure*` full-width except Fig 2):

| # | File | Where | Content | Type |
|---|------|-------|---------|------|
| 1 | `v2_recv_inversion.pdf` | §2.1, full-width | (a) receive architecture + (b) P1/P2 inversion timeline | conceptual |
| 2 | `v2_investigation.pdf` | §2.5, column-width | five stacked text boxes | conceptual (prose) |
| 3 | `v2_stock_vs_steal.pdf` | §2.5, full-width | (a) stock steps + (b) stealing steps | conceptual (prose) |
| 4 | `v2_steering.pdf` | §4.2, full-width | (a) throughput bars + (b) softirq occupancy | measured data |
| 5 | `v2_wake_cost.pdf` | §4.3, full-width | (a) dose response + (b) per-poll cost + (c) aggregate cost | measured data |
| 6 | `v2_blocking.pdf` | §4.5, full-width | (a) episodes/window + (b) mean episode duration | measured data |
| 7 | `v2_gate_a.pdf` | §4.7, full-width | (a) throughput diff + (b) busy-CPU diff, 12 paired blocks | measured data |
| 8 | `v2_gate_b.pdf` | §4.8, full-width | (a) delivered-load check + (b) paired CPU diff | measured data |

---

## 1. Overall visual verdict

The **data figures (4–8) are fundamentally sound** and, in several ways, better
than typical: series are redundantly encoded by marker shape *and* fill *and*
color, they carry direct in-plot labels ("off", "both", "one core at 97.6%"),
and they survive grayscale cleanly. The confirmatory lollipop plots (7, 8) and
the steering pair (4) communicate their result inside five seconds. This is a
real strength and should be preserved.

The **conceptual figures (1–3) are the problem**, and they are the reason the
paper currently reads as "slides pasted into an ACM template" rather than a
systems paper:

- **Figure 2 is not a figure.** It is five sentences drawn inside rounded
  rectangles, and every one of those sentences appears verbatim in the adjacent
  body column and again in the caption. It communicates no structure, no
  quantity, no timing, no movement. Triple redundancy.
- **Figure 3 draws a spatial mechanism as English prose.** The stock-vs-stealing
  contrast is inherently visual (a per-peer queue with a blocked head, a device
  ring with pending jobs, one NAPI CPU pulling *k* of them), but it is rendered
  as two vertical lists of sentences with arrows. The reader learns nothing from
  the geometry.
- **Figure 1 is genuinely informative but overloaded.** It crams two different
  diagram genres — a static dataflow architecture and a time-axis execution
  trace — into one full-width float under a single ten-line caption.

Two cross-cutting habits make even the good figures look generated:

1. **A bordered "methodology box" sits inside every data figure (4–8).** It
   duplicates what belongs in the LaTeX `\caption`. Removing these boxes alone
   would move the whole paper toward a professional look.
2. **Captions re-narrate the mechanism.** Figures 1, 2, and 3 carry captions of
   8–11 bold lines that restate body text. A caption should give the takeaway,
   the panel mapping, and one qualification — not re-teach the section.

**Bottom line:** the science and the plotting are ready; the *storytelling
layer* is not. Remove one figure, split one, redesign one, and strip the
in-figure text boxes from the other five. No re-measurement is implied by any
recommendation here.

---

## 2. Current systemic problems

| # | Problem | Where it shows up | Fix class |
|---|---------|-------------------|-----------|
| S1 | Prose-in-rectangles used as a figure | Fig 2 (entirely), Fig 3 (entirely), Fig 1 explanatory boxes | Remove / redesign |
| S2 | In-figure bordered caption/methodology box | Fig 4, 5, 6, 7, 8 | Move text to `\caption` |
| S3 | Captions re-narrate the mechanism (8–11 lines) | Fig 1, 2, 3 | Shorten to ≤3 lines |
| S4 | Triple redundancy body + figure + caption | Fig 2 (exact), Fig 1 & 3 (partial) | Remove figure or trim caption |
| S5 | Full-width floats used for sparse content | Fig 5 (b,c), Fig 6 | Relayout / narrow to column |
| S6 | Two diagram genres in one float | Fig 1 (architecture + timeline) | Split |
| S7 | Redundant/decorative encoding | Fig 4 scatter marker on top of a bar; legend duplicates the two bars | Simplify |
| S8 | Leading-zero convention inconsistent | axis ticks `.025` vs means `-0.1757`, `-0.047` | Pick one house style |

None of these are data-integrity problems. They are all presentation.

---

## 3. Figure-by-figure decisions

Legend for decision: KEEP / KEEP-MINOR / REDESIGN / SPLIT / REMOVE.

### Figure 1 — receive architecture + P1/P2 inversion — **SPLIT**
- **Single purpose (attempted):** two — show the receive dataflow, *and* show the
  smallest execution-order inversion. That is one too many for one float.
- **Current success:** panel (a) is a legitimate architecture diagram with the
  right objects (NIC, RX queue, NAPI/UDP, enqueue fork, per-peer ordered queue,
  device-wide decrypt ring, workers, ordered-delivery NAPI, stack). Panel (b) is
  a legitimate four-lane timing trace. Both are legible at print scale.
- **Current failure:** the two genres compete; three floating explanatory
  sentences ("the same packet is published to both", "consumes the next available
  job", plus a full-width box "A scheduled worker takes the next available ring
  job…") clutter (a); the caption is ~11 bold lines serving both panels.
- **Five-second takeaway now:** unclear which panel to read first.
- **Decision:** **SPLIT** into Fig 1 (architecture) and Fig 2 (inversion timeline).
  See §4.
- **Recommended width:** architecture full-width; timeline column-width or
  full-width (see §4).
- **Text to remove from graphic:** the "A scheduled worker takes…" box (→ body,
  already stated in §2.2); "the same packet is published to both" can become a
  short edge label "same packet".
- **Text to caption:** panel mapping + the one non-obvious fact ("scheduling a
  work item does not reserve a packet").
- **Scientific risk:** none; splitting preserves all content.
- **Page-flow effect:** +1 float, offset by removing Fig 2 (§3, Fig 2).

### Figure 2 — investigation progression — **REMOVE**
- **Single purpose:** narrate the pivot from suppressing wakes to advancing
  pending decrypt work.
- **Current success:** none that prose does not already achieve.
- **Current failure:** five sentences in boxes; each restates a body sentence on
  the *same page* ("cut the wasted-poll fraction from about 27% to 13–15%",
  "occupy only about 0.02 core-equivalents", "means of roughly 35–94 us"). The
  caption restates them a third time. No quantity is drawn as a quantity.
- **Five-second takeaway:** a list you must read like text.
- **Decision:** **REMOVE.** The pivot is a two-sentence argument; it belongs in
  prose (it is *already* in prose at §2.5). Fallback if a visual pivot is wanted:
  a compact evidence-to-design bar strip (Option B, §5) — but the numbers it would
  show already appear as real data in Figs 5 and 6, so a second, schematic copy
  is redundant.
- **Page-flow effect:** frees a column-width slot on p.4; tightens §2.5.

### Figure 3 — stock vs bounded stealing — **REDESIGN**
- **Single purpose:** show what one bounded stealing pass does that the stock
  poll does not, and that order is preserved.
- **Current success:** the invariants strip ("one current NAPI CPU / a per-pass
  bound / ordered delivery preserved") is a good idea.
- **Current failure:** both panels are vertical lists of full sentences. The
  mechanism is spatial and is drawn as text. The `k`-bound caveat box at the
  bottom is three more sentences.
- **Five-second takeaway:** none; must be read.
- **Decision:** **REDESIGN** as a genuine before/after system diagram reusing the
  objects from the new architecture figure. See §6 and the storyboard.
- **Recommended width:** full-width, two panels sharing identical geometry.
- **Text to caption:** the `k` qualification ("`k` bounds one pass, not one poll;
  a stolen job need not belong to the blocked peer").
- **Scientific risk:** the redesign must keep the three invariants visible so it
  does not overclaim (it must not imply peer-local stealing or a CPU count).
- **Page-flow effect:** same slot, no float added.

### Figure 4 — receive steering — **KEEP-MINOR**
- **Single purpose:** port-aware hashing fixes a *multi-tunnel placement*
  bottleneck, not the single-tunnel one. Achieved.
- **Success:** the 4.1 → 9.0 Gb/s jump and the one-hot vs eight-warm occupancy
  curve land immediately; grayscale-safe.
- **Failure:** the in-figure caption box (S2); a scatter marker sits on top of
  each bar and the legend maps marker→condition, which double-encodes the two
  bars that are already labeled on the x-axis (S7).
- **Decision:** **KEEP-MINOR** — remove the in-figure box; drop the redundant
  on-bar markers and marker legend (label bars directly, or keep the markers only
  in panel (b) where the line series need them).
- **Recommended width:** full-width is fine; column-width also viable.
- **Caption target:** 2–3 lines.

### Figure 5 — wake response and cost — **REDESIGN (layout)**
- **Single purpose:** the wake changes remove premature polls (dose response),
  but that population is cheap (per-poll and aggregate cost).
- **Success:** panel (a) is data-rich and convincing.
- **Failure:** three equal-width panels give the sparse (b) and (c) — two
  x-positions, a handful of points each — the same footprint as the rich (a),
  producing large empty regions; the in-figure methodology box is the largest of
  all (S2, S5).
- **Decision:** **REDESIGN** the layout: top row = full-width (a) dose response;
  bottom row = (b) per-poll cost and (c) aggregate cost side by side. Remove the
  methodology box (→ caption). This is clearer than three equal columns.
- **Recommended width:** full-width, 2-row grid.
- **Caption target:** 3–4 lines (needs the exploratory/descriptive split).

### Figure 6 — classified blocking — **KEEP-MINOR (narrow)**
- **Single purpose:** blocked-delivery episodes behind an UNCRYPTED head last
  tens of µs, far longer than an empty poll.
- **Success:** honest — three repetitions shown as points with a median bar.
- **Failure:** very sparse (3 points × 3 delays) but occupies a full-width float
  with wide empty panels; in-figure caption box (S2, S5).
- **Decision:** **KEEP-MINOR** — narrow to column-width, remove the in-figure box,
  keep both panels (units differ: count vs µs).
- **Recommended width:** column-width.
- **Caption target:** 2–3 lines.

### Figure 7 — saturated confirmation (Gate A) — **KEEP-MINOR**
- **Single purpose:** both co-primary endpoints move favorably in the saturated
  regime. Achieved crisply.
- **Success:** paired-difference stem plots with mean line, CI band, and
  filled/open favorable/unfavorable coding — this is exactly right.
- **Failure:** only the in-figure caption box (S2).
- **Decision:** **KEEP-MINOR** — move the box text to `\caption`.
- **Recommended width:** full-width.
- **Caption target:** 3 lines.

### Figure 8 — matched-load confirmation (Gate B) — **KEEP-MINOR**
- **Single purpose:** at matched load, no favorable total-CPU effect is detected
  (a non-detection, not equivalence).
- **Success:** panel (b) stem plot with a CI band that visibly crosses zero makes
  the non-detection honest and immediate.
- **Failure:** in-figure caption box (S2); panel (a) is a validity check
  (all points inside gates) and could be the smaller of the two.
- **Decision:** **KEEP-MINOR** — move the box to `\caption`; optionally make (a)
  the narrower panel.
- **Recommended width:** full-width.
- **Caption target:** 3 lines.

**Summary of decisions:** SPLIT 1, REMOVE 1, REDESIGN 2 (one full, one layout),
KEEP-MINOR 4.

---

## 4. Figure 1 split decision

**Recommendation: SPLIT.**

Combining a static dataflow architecture with a time-axis execution trace under
one caption forces the reader to switch mental models mid-figure and forces one
caption to explain two things. Splitting improves five properties:

- **Reading size:** each diagram gets the room it needs. The architecture is
  horizontally wide (NIC → RX → NAPI → enqueue → fork → queue/ring → workers →
  ordered NAPI → stack); the timeline is a four-lane time axis. Neither has to
  shrink to fit the other.
- **Conceptual focus:** (a) answers "what are the two structures?"; the timeline
  answers "how do they produce a poll that delivers nothing?". These are §2.1 and
  §2.3 respectively — the split matches section structure.
- **Caption length:** two ~2–3 line captions instead of one ~11-line caption.
- **Visual balance:** the current figure is top-heavy with the architecture and
  the timeline squeezed beneath a mid-figure explanatory box.
- **Page flow:** the freed float from removing the investigation figure absorbs
  the added float, so page count is stable.

**Proposed Figure 1 — receive architecture** should show, left to right / top to
bottom: NIC → hardware RX queue → NIC-driver NAPI / UDP receive → WireGuard
enqueue, then a fork to (i) the per-peer ordered queue (P1/P2/P3, head marked)
and (ii) the device-wide decrypt ring; per-CPU workers consume the ring and
publish completion state (CRYPTED/DEAD) back to the queue; the per-peer
ordered-delivery NAPI advances from the head to the network stack. One short
edge label ("same packet") replaces the floating sentence. The "scheduled worker
takes the next available ring job" fact moves to the caption as the single
non-obvious point.

**Proposed Figure 2 — P1/P2 execution-order inversion timeline** should show four
lanes on a shared time axis: arrival (P1 then P2), decryption (P1 bar longer, so
P2 completes first), receive poll (a first poll that finds an UNCRYPTED head and
delivers zero, then a later poll), delivery (one blocked interval, then P1 then
P2). Annotate the blocked interval as "decrypt work may still be pending".

Both new figures should carry captions of the takeaway + panel/lane mapping + at
most one qualification.

---

## 5. Text-only Figure 2 decision

The current investigation figure is evaluated against the three options in the
brief:

- **Option A — remove, explain the pivot in prose.** The pivot is already in
  prose in §2.5 ("An inversion affects receive processing in two ways…"). The
  figure adds nothing the prose lacks and duplicates it word-for-word.
- **Option B — replace with an evidence-to-design quantitative strip** (27% →
  13–15%; ≈0.02 CE; ≈35–94 µs; → bounded stealing). This would at least draw
  quantities as quantities, but every one of those quantities is already plotted
  as *real measured data* in Figures 5 and 6. A schematic second copy competes
  with the real figures and risks reading as a summary slide.
- **Option C — a compact graphical "research pivot" overview in the
  Introduction.** Attractive in principle, but the Introduction does not
  currently carry a figure and one schematic there would set a slide-like tone
  for the whole paper.

**Recommendation: Option A (REMOVE).** Do not preserve the figure merely because
it is implemented. If the authors feel the pivot needs a visual beat, the
*lowest-risk* substitute is not a new figure at all but a single sentence in
§2.5 that forward-references Fig 5 (cost) and Fig 6 (blocking): "the wake changes
work (Fig 5a) but the polls they remove are cheap (Fig 5b,c), while the blocked
interval is far longer (Fig 6)." That converts the flowchart's job into two
cross-references to figures that already exist.

If Option B is nonetheless chosen, it must be visibly schematic (no axes, no
implied measurement) so it is not mistaken for a result — see the storyboard.

---

## 6. Mechanism Figure 3 redesign

The redesign replaces two lists of sentences with one before/after **system
diagram** that reuses the exact objects introduced in the new architecture
figure, so the reader recognizes them instantly.

**Shared geometry (both panels identical):**
- a per-peer ordered queue drawn as cells with the head cell marked INCOMPLETE
  (UNCRYPTED) and a ready follower behind it;
- the device-wide decrypt ring drawn as a row of pending job tokens;
- one NAPI/RX CPU box (the single consumer);
- the normal per-CPU decrypt workers drawn as a dimmed parallel lane present in
  both panels (they never stop).

**Stock panel (a):** the NAPI CPU reaches the incomplete head, an arrow shows the
poll returning with **0 delivered**, and pending job tokens remain in the ring.
Nothing pulls from the ring except the background workers.

**Stealing panel (b):** an arrow from the NAPI CPU into the ring pulls **≤ k**
job tokens (draw exactly k with a small bracket labeled "≤ k jobs/pass"); a
"decrypt sequentially" mini-step; each completed job publishes back through the
normal per-peer completion path (same arrow shape as the workers use); then a
**recheck head** arrow; delivery resumes only if the head is now terminal.

**Facts the geometry must make obvious without reading:**
- exactly **one** current NAPI CPU acts (single box, single pull arrow);
- **at most k** jobs per pass (draw k tokens + bracket, not a stream);
- **order preserved** (delivery still leaves from the head; the ready follower
  never overtakes).

**Separation between panels:** a full-height thin rule or a clear gutter (≥ one
token width) between (a) and (b), with the shared-object legend placed once,
centered, above both — not repeated per panel. Titles "(a) Stock" / "(b) Bounded
stealing (`wg_steal`)" in the same style as the data figures.

**Secondary caveats → caption:** "`k` bounds one pass, not one poll; fewer than
`k` may be available; a stolen job need not belong to the blocked peer; stealing
changes which context decrypts, not the delivery order." These are three
sentences that belong in the caption, not in an in-figure box.

See the storyboard for the object-by-object layout.

---

## 7. Multi-panel spacing review

Estimates read off the 300-dpi renders (relative, not absolute typographic
measurements).

| Fig | Panels | Gutter | Panel-importance balance | Verdict |
|-----|--------|--------|--------------------------|---------|
| 4 | (a) bar, (b) line | adequate | balanced | keep spacing; drop in-figure box |
| 5 | (a),(b),(c) equal thirds | adequate | **unbalanced** — (a) rich, (b)(c) sparse | **relayout** |
| 6 | (a),(b) halves | wide, empty | balanced but both sparse | **narrow to column** |
| 7 | (a),(b) halves | adequate | balanced | keep |
| 8 | (a),(b) halves | adequate | (a) is a check, (b) is the result | consider (a) narrower |

**Figure 5 (special attention).** Three equal columns is the wrong layout: panel
(a) is a five-dose scatter with medians and IQR whiskers, while (b) and (c) each
have only two x-positions with a few points. Equal width forces (b) and (c) to
float in whitespace and steals width from (a).

Recommended layout:

```
+--------------------------------------------------+
|              (a) Dose response  [full width]     |
+---------------------------+----------------------+
|   (b) Per-poll cost       |  (c) Aggregate cost  |
+---------------------------+----------------------+
```

This gives (a) the horizontal room its five doses need and lets (b)/(c) be the
compact two-condition comparisons they actually are. The large in-figure
methodology box is removed and its content moved to the caption.

**General multi-panel rules for this paper:**
- shared legend once, above the panel row, never repeated per panel (already
  done in 4/5/6/7/8 — keep);
- panel titles in `(a) Title` sentence case (already consistent — keep);
- no bordered text box inside any panel;
- gutter ≥ the widest y-tick label so axis labels never touch the neighbor.

---

## 8. Caption-value review

For each figure: does the caption duplicate the graphic and/or the body?

| Fig | Caption lines now | Duplicates | Target |
|-----|-------------------|------------|--------|
| 1 (recv+inv) | ~11 bold | re-narrates §2.1 + §2.3 mechanism; repeats in-figure "does not reserve a packet" | split → 2×(2–3) |
| 2 (investigation) | ~10 bold | exact restatement of §2.5 body + in-figure boxes | figure removed |
| 3 (stock/steal) | ~8 bold | re-narrates §3.1/§3.5/§3.6 + in-figure box | 3 lines |
| 4 (steering) | ~9 | restates in-figure box; some §4.2 overlap | 2–3 lines |
| 5 (wake) | ~11 | restates in-figure methodology box + §4.3 | 3–4 lines |
| 6 (blocking) | ~9 | restates in-figure box + §4.5 | 2–3 lines |
| 7 (gate A) | ~10 | restates in-figure box; some §4.7 | 3 lines |
| 8 (gate B) | ~8 | restates in-figure box; some §4.8 | 3 lines |

**Rule applied:** a caption should carry (1) the one-line takeaway, (2) the panel
mapping, (3) at most one methodological qualification that the reader needs to
avoid over-reading the figure. It should not re-plot every number, re-teach the
mechanism, or list every statistical caveat — those live in the body and the
methods.

The single highest-value edit across the whole paper: **delete the in-figure text
box from Figures 4–8 and let the (shortened) `\caption` carry that one
qualification.** This removes S2 and half of S3 at once.

---

## 9. Recommended final inventory

Two inventories were required; both are given, then one is recommended.

### Option A — eight figures (recommended)
1. Receive architecture (from Fig 1a, cleaned)
2. P1/P2 inversion timeline (from Fig 1b, cleaned)
3. Stock vs bounded stealing (redesigned system diagram)
4. Receive steering (KEEP-MINOR)
5. Wake response and cost (relayout: full-width top + two-panel bottom)
6. Classified blocking (KEEP-MINOR, column-width)
7. Saturated confirmation / Gate A (KEEP-MINOR)
8. Matched-load confirmation / Gate B (KEEP-MINOR)

Net change vs current: **remove** the text-only investigation figure (−1),
**split** receive/inversion (+1) → count unchanged at 8, but every
prose-in-rectangles figure is gone.

### Option B — seven figures
1. Receive architecture + compact inversion (Fig 1 kept combined, boxes removed,
   caption halved)
2. Stock vs bounded stealing (redesigned)
3. Receive steering
4. Wake response and cost (relayout)
5. Classified blocking
6. Saturated confirmation / Gate A
7. Matched-load confirmation / Gate B

| Criterion | Option A (8) | Option B (7) |
|-----------|--------------|--------------|
| Comprehension | best — each concept isolated | good — Fig 1 still double-duty |
| Page count | ~stable (removal offsets split) | slightly lower |
| Redundancy | eliminated | eliminated |
| Figure size | each gets full room | Fig 1 stays dense |
| Story flow | matches §2.1/§2.3 boundary | one figure spans two subsections |
| Implementation effort | higher (split + redesign) | lower (clean + redesign) |

**Recommendation: Option A.** The architecture and the inversion timeline are the
two hardest ideas in the paper and each earns a focused figure; the removal of
the investigation figure pays for the split, so page count barely moves. Choose
Option B only if the page budget is hard-capped and the split cannot be absorbed
— in that case keep Fig 1 combined but strip its explanatory boxes and halve its
caption.

---

## 10. Page-flow implications

- **§2 (Background) currently carries three floats** (recv-inversion full-width,
  investigation column, stock-vs-steal full-width) across pp.3–5. Removing the
  investigation figure and splitting recv-inversion keeps three floats but
  replaces the weakest (text-only) one with the inversion timeline, which the
  §2.3 text actively needs.
- **Removing the investigation figure** relieves the right column of p.4, where
  the flowchart currently sits directly beside body text that says the same
  thing.
- **Redesigning Fig 3** does not change its footprint (same full-width slot).
- **Relaying out Fig 5** as top-full + bottom-two keeps one full-width float but
  removes the tall methodology box, so vertical height drops.
- **Narrowing Fig 6** to column-width converts a full-width float into a
  column float, which the two-column layout places more flexibly and reduces
  full-width-float pressure in §4.
- **Net:** the paper does not grow; it redistributes area from duplicated prose
  and empty panels into the two diagrams that carry the argument.

---

## 11. Professional visual rules

Adopt these as house rules for v3; they move the paper from "generated slides"
toward a systems-paper look.

1. **No text box inside a figure.** If a sentence is needed, it is a caption
   sentence. (Removes S2.)
2. **Captions ≤ 3 lines** except the two confirmations and Fig 5, which may reach
   4 to carry the exploratory/descriptive qualification. (Removes S3.)
3. **A figure earns its float by showing structure, movement, timing, quantity,
   or a result** — not by placing prose in rectangles. (Removes S1.)
4. **One shared legend per figure,** above the panel row; never per-panel.
5. **Draw a mechanism with its objects,** not with sentences: queue cells, ring
   tokens, one CPU box, worker lane. (Fig 3.)
6. **Encode series redundantly** (shape + fill + color) and **label directly** in
   the plot — already done in 4–8; make it the standard, keep grayscale-safe.
7. **No decorative double-encoding:** if the x-axis already names the two bars,
   do not also put a marker on each bar and a marker legend. (Fig 4, S7.)
8. **One leading-zero convention.** Pick house style (ACM commonly uses `0.025`,
   `+0.082`); apply it to ticks *and* annotations consistently. (S8.)
9. **Use a true minus** (−) in annotations and tick labels, not a hyphen.
10. **Match panel width to information density;** do not give a two-point panel
    the same width as a five-dose panel. (Fig 5, 6.)
11. **Panel titles in `(a) Sentence case`**, bold letter only — already
    consistent, keep.
12. **Units once, on the axis;** `Gb/s`, `µs`, `%`, `CE` — already consistent.

---

## 12. Priority order and implementation cost

Ordered by value-to-effort. Effort is relative (S/M/L).

| Rank | Action | Figures | Effort | Value |
|------|--------|---------|--------|-------|
| 1 | Delete in-figure text/methodology boxes; move to `\caption` | 4,5,6,7,8 | S | very high |
| 2 | Shorten captions to targets in §8 | all | S | high |
| 3 | Remove the investigation figure; add one cross-referencing sentence | 2 | S | high |
| 4 | Relayout wake figure (full-width top + two-panel bottom) | 5 | M | high |
| 5 | Redesign stock-vs-steal as a system diagram | 3 | L | high |
| 6 | Split receive/inversion into architecture + timeline | 1 | M–L | high |
| 7 | Narrow classified-blocking to column-width | 6 | S–M | medium |
| 8 | Drop redundant on-bar markers / marker legend | 4 | S | medium |
| 9 | Normalize leading-zero and minus-sign conventions | 4–8 | S | medium |

Ranks 1–3 are near-free and remove most of the "slide" character of the paper.
Ranks 4–6 are the real design work and carry the storytelling improvement.
Ranks 7–9 are polish.

**No recommendation in this document requires new measurement or changes any
plotted value.**
