# Version 3 Figure 2 Visual Correction

Scope: the execution-order-inversion diagram only. No experimental result,
other figure, table, data file, analyzer, or body paragraph was touched.

## 1. Input hash verification

`git fetch origin --tags` was run first. Both required inputs matched exactly.

| Input | Required and observed head |
|---|---|
| Reviewed branch, `origin/paper/v3-final-recheck` | `b9efc50ddc38e6f410f93b2eea4fd73a0116836a` |
| Article source, `origin/paper/v3-final-corrections` | `fbae8e771a067a8612e0973f2a0d6f005fdf5385` |

Worktree `../wireguard-paper-v3-figure2-fix` and branch `paper/v3-figure2-fix`
were created from `b9efc50`. The tree was clean before any edit.

The generator producing `paper/figures/conceptual/v3_inversion.pdf` is
`scripts/paper/make_conceptual_v3.py`, function `figure_inversion`, drawing
through the shared system in `scripts/paper/v3_style.py`. There is no
`.tex` sibling for this asset. **The generated PDF was never edited by hand.**

| Asset | Before | After |
|---|---|---|
| `conceptual/v3_inversion.pdf` | `f6b39b9d4abc97c9f5a911a270b27c6997e04ea789500565b217d96c8ec0e4d0` | `2edd7d119988eddb3e33fc44e4942be8edb8d8df2f81fd6901df0017b704b3c1` |
| `make_conceptual_v3.py` (first 16) | `6508876676531c8b` | `f229c5da75153342` |

The before hash matches the value recorded in `V3_FINAL_RECHECK.md` §12, so
the corrected figure descends from the audited asset and not from a stale one.

Two consecutive regenerations produce byte-identical output
(`2edd7d11…` twice), so the asset is reproducible. Running the generator with
`--all` leaves `v3_architecture.pdf` and `v3_stock_vs_steal.pdf`
byte-unchanged, which confirms the edit is confined to Figure 2.

## 2. Diagnosis of the original visual failure

The old figure rendered cleanly and had no collision, but its geometry did not
carry the sequence. Seven concrete defects, all confirmed on the rendered
asset and at print size on page 4:

| # | Defect | Cause in the old geometry |
|---|---|---|
| 1 | Arrival arrows floated free of the decrypt intervals | arrival ticks sat at axis units 0.35 and 1.35 while the bars they open began at 0.85 and 1.85 — a half-unit gap, so arrival and decrypt-start read as two unrelated events |
| 2 | State transitions were not tied to event times | only two guides existed (at the two completion instants) and both stopped *below* the decryption lane, so no transition was anchored to the axis |
| 3 | The `head still UNCRYPTED` note pointed backward into the P1 bar | a dotted connector rose from the poll box into the middle of P1's bar, and its label sat to the upper right, so the eye travelled right-to-left against the direction of time |
| 4 | The `cannot advance` bar resembled an active operation | it was drawn at `tint(PEND, 32)` with a 0.9 pt amber border — heavier than the `tint(PEND, 26)` P1 *decrypting* bar — so the blocked state looked like more work in progress |
| 5 | The four key events were weakly connected | the first poll, P1's completion, the later poll and delivery were four separate objects with no shared vertical structure |
| 6 | Time direction was not dominant | the only time cue was a 13 pt stub arrow beside the last block, in the bottom-right corner |
| 7 | The caption had to reconstruct the sequence | items 1–6 together meant the order of events was recoverable from the prose, not from the drawing |

Compounding all of these, the left third of the canvas was empty: the drawing
began at axis unit 0.35 of 9 but nothing of substance appeared before unit
1.85, so a full-width float spent its width on whitespace.

## 3. Final lane structure

Four lanes on one shared left-to-right axis, top to bottom:

| Lane | Contents |
|---|---|
| `P1 state` | arrival wedge, `decrypting · UNCRYPTED` interval, `CRYPTED` transition, `ready` interval |
| `P2 state` | arrival wedge, shorter `decrypting` interval, `CRYPTED` transition, `ready, held behind P1` interval |
| `WireGuard ordered-delivery NAPI` | two compact, separated poll events; a ruled callout on the first |
| `delivered packets` | a delivery track, an open marker at t4, the shaded blocked region, `P1 → P2` at t6 |

The first two lanes are *packet state tracks* rather than the old
`arrival` / `decryption` split. That is the structural change: a packet's
arrival, its decrypt interval and its completion are now one continuous object
in one row, so defect 1 cannot recur by construction.

A full-width time arrow spans the whole canvas at the foot, with six ticks
labelled `t1`–`t6` and the word `time` at the left.

## 4. Final event sequence

Six aligned dashed guides, drawn *behind* the lanes so an interval covering an
instant occludes its guide:

| Event | Axis unit | What the geometry shows |
|---|---|---|
| t1 | 0.50 | P1 arrival wedge, tip touching the left edge of P1's decrypt interval |
| t2 | 1.60 | P2 arrival wedge, tip touching the left edge of P2's decrypt interval |
| t3 | 3.60 | P2's heavy `CRYPTED` transition tick; its `ready, held behind P1` interval begins |
| t4 | 4.40 | first poll; ruled callout `head = P1 / state = UNCRYPTED / return 0`; open marker on the delivery track; the shaded region begins |
| t5 | 7.40 | P1's heavy `CRYPTED` transition tick; its `ready` interval begins; the shaded region ends |
| t6 | 8.35 | second poll, with an arrow down to the delivery track reaching `P1 → P2` |

P1's decrypt interval spans 6.9 axis units against P2's 2.0, so "P1 arrives
first but takes longer" is a ratio of about 3.5:1 — legible at a glance and at
print size.

The guide at t4 is the load-bearing one. It passes behind P1's decrypt
interval, so it visibly *enters* that interval and does not re-emerge: at the
instant the poll runs, P1 is still mid-decrypt. That single alignment replaces
the old backward-pointing connector (defect 3), and it is why the callout no
longer needs an arrow into P1's bar.

## 5. Semantic guardrail review

Every constraint in the brief, checked against the drawn geometry rather than
against intent:

| Required | How the geometry satisfies it |
|---|---|
| P1 arrives before P2 | P1's wedge and interval start at t1, P2's at t2, on one axis |
| P2 completes decryption first | P2's transition tick is at t3, P1's at t5; t3 < t5 on the shared axis |
| The first poll examines only P1 | the callout names one head, `head = P1`; no connector reaches P2 |
| The poll returns after delivering zero | `return 0` in the callout; an open (unfilled) marker labelled `none` on the delivery track at t4 |
| The poll does not remain active for the blocked interval | two compact poll events of *identical* width with a 3.95-unit gap; neither spans t4→t5. The callout is deliberately **not** a box: a second rectangle in that lane reaching toward t5 would read as duration, so it is ragged left-aligned text under a vertical rule |
| P2 remains completed but cannot pass P1 | P2's `ready, held behind P1` interval runs from t3 to t6 without interruption |
| P1 later completes | P1's transition tick at t5, then its own `ready` interval |
| A later poll delivers P1 and then P2 | the t6 poll's arrow lands on the track, then `P1 → P2` in that order |
| Ordered delivery remains correct | both packets are delivered, in arrival order, and P2's holding interval is labelled `ready`, not lost or dropped |
| Durations are illustrative | the axis carries `t1`–`t6` only; no number, unit, or scale appears anywhere |
| No claim that P1 stays in the decrypt ring | no ring and no ring token is drawn |
| No claim that worker scheduling is the sole cause | no worker, no scheduler, and no queue is drawn |
| No generic UDP ordering claim | nothing outside the per-peer WireGuard path appears; the lane is named `WireGuard ordered-delivery NAPI` |
| No stealing mechanism | no pull arrow, no bracket, no `k` |

Nothing in `SCIENTIFIC_GUARDRAILS.md` is contradicted: the figure carries no
measured quantity, no endpoint, no effect size, and none of the forbidden
phrases.

## 6. Caption decision

**Edited, minimally, because the old caption became factually wrong.** Its
first sentence enumerated the lanes as "arrival, decryption, the
ordered-delivery poll, and delivery" — three of those four lanes no longer
exist. Only that clause was rewritten; the four scientific sentences that
follow were kept, with `The poll then` changed to `The first poll then` so the
two poll events read unambiguously.

> Four lanes share one schematic time axis: the states of `P1` and `P2`, the
> ordered-delivery NAPI, and delivered packets. `P1` arrives first but decrypts
> for longer, so `P2` reaches CRYPTED first. The first poll then finds the head
> still UNCRYPTED, delivers nothing, and completes; a later poll releases `P1`
> and then `P2`. Durations are illustrative, not measured.

59 words, inside the 40–60 band. It preserves all five required meanings and
adds no event that the figure does not already show.

The `\Description` alternative text was rewritten in full. It described the old
geometry in detail — arrival lane, dotted connector, `cannot advance` block —
and would have been actively misleading to a screen-reader user.

## 7. Before-and-after visual audit

| Aspect | Before | After |
|---|---|---|
| Canvas | 506 × 180 pt | 506 × 184 pt |
| Lanes | arrival / decryption / poll / delivery | P1 state / P2 state / ordered-delivery NAPI / delivered packets |
| Event guides | 2, stopping below the decryption lane | 6, spanning all four lanes, labelled t1–t6 on the axis |
| Arrival | free-floating tick, half a unit from its bar | wedge whose tip touches the interval it opens |
| State names | in free annotations beside the bars | inside the intervals, plus a heavy transition tick at each completion instant |
| Poll observation | dotted connector pointing backward into P1's bar | ruled callout attached to the poll box; the t4 guide carries the alignment |
| Blocked interval | amber block, heavier than the decrypt bar | light shaded region behind the lane, `tint(PEND, 12)` against the bar's `tint(PEND, 26)` |
| Time direction | 13 pt stub arrow, bottom right | full-width arrow across the whole canvas |
| Empty width | left third essentially unused | drawing starts at t1 and runs to the right margin |

Page 4 renders were compared directly before and after. Figure 1 is
byte-identical and its position on the page is unchanged. The two body
paragraphs at the foot of page 4 are the same paragraphs, with the same line
breaks, in both renders.

### Five-second comprehension test, caption covered

Reading the figure alone: P2's interval visibly ends at t3 while P1's runs on to
t5; the poll at t4 carries `state = UNCRYPTED` and `return 0` with `none` on
the delivery track beneath it; the poll at t6 has an arrow into `P1 → P2`.
All three required statements are recoverable without the caption. **Pass.**

## 8. Print-size and grayscale inspection

Page 4 was inspected at fit-page, 100%, 150%, approximate print size (72 dpi,
1 pt = 1 px) and in grayscale. The standalone asset was inspected at 300 dpi
and at final paper width.

- **Print size.** All type is legible; the smallest type in the figure is
  8.5 pt, and the asset is authored at 506 pt against `\textwidth` = 506.295 pt,
  a residual scale of 1.0006, so the authored point size is the printed point
  size and the 8.5 pt floor holds on the page.
- **Grayscale.** Every distinction survives, because none of them is carried by
  hue alone: P1 and P2 are separated by lane name, interval length and
  position; running work is a tall solid interval while a held packet is a
  short dashed one; a poll is the chamfered shape reserved for a NAPI context
  across the whole figure set; the blocked region is the lightest fill on the
  canvas; and `UNCRYPTED`, `CRYPTED`, `ready` and `held behind P1` are written
  out.
- **Colour is secondary throughout**: amber for P1 and the blocked state, teal
  for P2 and for completion, blue for the two NAPI events — the roles already
  fixed by `v3_style.py` and used identically in Figures 1 and 3.
- No clipped element, no overlapping label, no detached note, no text crossing
  an arrow, and no text-heavy box. The layout is machine-checked: every box,
  chip and label is registered with `Fig.claim()`, which raises on overlap or
  on leaving the canvas, so the build fails rather than shipping a collision.

## 9. Font, vector and build status

| Fact | Result |
|---|---|
| Compiler | Tectonic, exit status 0 |
| Pages | 13, unchanged |
| Figures / tables | 8 / 3, unchanged |
| Float pages | 1 p4, 2 p4, 3 p5, 4 p6, 5 p7, 6 p9, 7 p11, 8 p12; Tables 1 p7, 2 p10, 3 p11 — identical to the `V3_FINAL_RECHECK.md` baseline |
| Undefined references | none |
| Duplicate labels | none |
| Missing assets | none |
| Overfull hboxes | 2, at 2.31506 pt and 3.23753 pt — the same two boxes as the baseline, unchanged |
| Overfull vboxes | 0, as in the baseline |
| Fonts embedded | all; 0 non-embedded in `main.pdf`. The asset carries one subset face, `BitstreamVeraSans-Roman` |
| Raster objects | 0 in the asset and 0 on page 4 |

### Height and the float queue

The redesign was first drawn at 216 pt. That built to 13 pages, but it pushed
Table 1 from page 7 to page 8 and introduced two overfull vboxes (7.2791 pt and
1.98 pt) that the baseline did not have. Float placement is sensitive here
because Figures 1 and 2 share page 4 as full-width floats. The vertical budget
was therefore tightened — interval heights 18→16 pt, label rows 21→17 pt above
each track, and a lower axis strip — to 184 pt. At 184 pt the float queue,
the page count and the box counts all return to the baseline exactly. The
4 pt residual over the old 180 pt produces no reflow.

## 10. Changed files

| File | Change |
|---|---|
| `scripts/paper/make_conceptual_v3.py` | `figure_inversion` redrawn; the orphaned `DOT` dash constant removed, its only consumer having been the deleted backward inspection connector |
| `paper/figures/conceptual/v3_inversion.pdf` | regenerated from that source |
| `paper/floats/fig02-inversion.tex` | caption lane clause corrected; `\Description` rewritten |
| `docs/paper/V3_FIGURE2_FIX_AUDIT.md` | this record |

Nothing else is modified. `git status` reports exactly these paths.

## 11. Remaining issues

| ID | Severity | Item | Recommendation |
|---|---|---|---|
| F2-1 | COSMETIC | The two pre-existing overfull hboxes (2.31506 pt, 3.23753 pt) remain in the CCS block and Related Work. Carried forward from the baseline; unrelated to this figure and not visibly clipped | Leave; adjust only during publication typesetting |
| F2-2 | INFORMATIONAL | The collision guard checks claimed rectangles, not connectors. Two short leader lines in the NAPI lane and the drop arrow from the t6 poll were verified by eye, not by the guard | Unchanged gap from `V3_FIGURE_IMPLEMENTATION_AUDIT.md` §20; a connector-aware guard remains the open automation item |
| F2-3 | INFORMATIONAL | The asset is 4 pt taller than the version it replaces | No effect on page count, float order, or box counts, all verified above |

No blocking issue. The figure is ready for review.
