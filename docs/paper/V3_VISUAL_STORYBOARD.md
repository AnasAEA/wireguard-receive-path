# V3 Visual Storyboard — Agent 3

Concrete, drawable storyboards for the recommended v3 figure inventory
(**Option A**, eight figures). Each entry specifies what should actually be
drawn — objects, arrows, data, layout — not vague advice. This document does not
edit figures; it is the build spec for whoever implements v3.

Conventions used below:
- `[BOX]` = solid-outline object, `(dim)` = dimmed/background object,
  `-->` = directed arrow, `====` = time axis, `|k|` = bracket annotation.
- Palette follows the existing figures: neutral gray for infrastructure, amber
  for the ordered queue / blocked state, teal/green for completed/normal-worker,
  blue for the poll/NAPI consumer. Keep shape+fill redundancy; keep grayscale-safe.
- "Caption scope" lists only what the LaTeX `\caption` should contain.

Recommended inventory:

1. Receive architecture
2. P1/P2 execution-order inversion timeline
3. Stock vs bounded stealing (mechanism)
4. Receive steering
5. Wake response and cost
6. Classified blocking
7. Saturated confirmation (Gate A)
8. Matched-load confirmation (Gate B)

---

## Figure 1 — Receive architecture

**Purpose:**
Show the two structures a received packet passes through — the per-peer *ordered
queue* and the device-wide *decrypt ring* — and that they have different jobs.

**Layout:**
Single full-width panel, left-to-right dataflow with one downward fork. No panel
letters (one panel). One shared caption below.

**Objects (in order):**
```
[NIC] --> [hardware RX queue] --> [NIC-driver NAPI / UDP receive] --> [WireGuard enqueue]
                                                                          |
                                        (fork: same packet) ----+---------+---------+
                                                                |                   |
                                              [per-peer ordered queue]      [device-wide decrypt ring]
                                              | head | P1 | P2 | P3 |        | job | job | job |
                                                                |                   |
                                              [ordered-delivery NAPI]        [worker][worker][worker]
                                              (advances from head)            (per-CPU decrypt)
                                                                |                   |
                                                        [network stack]     completion: CRYPTED/DEAD
                                                                                    |
                                              <--- publishes CRYPTED/DEAD back to the queue cell ---
```

**Objects:** NIC; hardware RX queue; NIC-driver NAPI / UDP receive; WireGuard
enqueue (the fork point); per-peer ordered queue (cells, head marked); device-wide
decrypt ring (job tokens); three per-CPU workers; ordered-delivery NAPI; network
stack. One completion arrow (dashed, green) from workers back to the queue cells
labeled "CRYPTED / DEAD".

**Data:** none (structural).

**Five-second takeaway:**
"One packet goes two places — an ordered queue that fixes delivery order and a
ring that gets decrypted in parallel."

**Text to remove from the current graphic:** the free-floating box "A scheduled
worker takes the next available ring job…" (→ caption); reduce "the same packet
is published to both" to a small fork label "same packet".

**Caption scope (≤3 lines):** takeaway; one non-obvious fact — "scheduling a
per-CPU work item does not reserve a packet for that worker; the ring records
jobs, the queue records order."

---

## Figure 2 — P1/P2 execution-order inversion timeline

**Purpose:**
Show the smallest case in which a poll runs but delivers nothing: P1 arrives
first but finishes second, so the poll on the head sees UNCRYPTED and delivers 0.

**Layout:**
Full-width, four horizontal lanes sharing one left-to-right time axis. Lane
labels down the left edge; a single `time -->` arrow at bottom right.

**Lanes (top to bottom):**
```
arrival     :   P1|            P2|
decryption  :      [==== P1 decrypting ====]  P1 CRYPTED
                       [= P2 decrypting =] P2 CRYPTED first
receive poll:                    [poll#1]                 [poll#2]
                                 ^ head UNCRYPTED: 0 delivered, completes
delivery    :                    [==== delivery blocked ====][deliver P1, then P2]  time -->
```

**Objects:** two arrival ticks (P1, P2); two decrypt bars (P1 bar longer,
starts earlier; P2 bar shorter, completes first); two poll boxes (poll#1 empty,
poll#2 delivering); one blocked-delivery interval + one delivery interval. Two
dashed vertical guide lines: one at "P2 CRYPTED first", one at "P1 CRYPTED".

**Data:** schematic durations only (P1 bar visibly longer than P2 bar). No
numeric axis; label it a schematic, not a measurement.

**Five-second takeaway:**
"P2 finishes first but can't be delivered ahead of the still-decrypting P1, so
the poll delivers nothing and delivery is blocked until P1 completes."

**Annotation to keep:** on the blocked interval, "decrypt work may still be
pending" (this is the hook into Fig 3).

**Caption scope (≤3 lines):** takeaway; lane mapping; one qualification —
"holding the ready P2 behind P1 is correct ordered delivery, not an error; this
interval is not decomposed into queueing, scheduling, and crypto time."

---

## Figure 3 — Stock vs bounded stealing (mechanism redesign)

**Purpose:**
Show what one bounded stealing pass does that the stock poll does not, using the
*same system objects* as Fig 1, and show that order is preserved and the action
is bounded and single-CPU.

**Layout:**
Full-width, two panels with **identical geometry**, separated by a full-height
thin rule. One shared object legend centered above both panels. Panel titles
`(a) Stock` and `(b) Bounded stealing (wg_steal)`.

**Shared objects drawn in BOTH panels (same positions):**
```
per-peer ordered queue:   | HEAD: incomplete (UNCRYPTED) | ready follower | ... |
device-wide decrypt ring: | job | job | job | job |          <-- pending tokens
NAPI/RX CPU:              [ one NAPI CPU ]                    <-- the single consumer
(background workers):     (worker)(worker)(worker)           <-- dimmed, present in both, never stop
```

**Top / left panel — (a) Stock:**
- `[NAPI CPU] --> HEAD` reaches the incomplete head.
- annotate the return arrow "0 delivered; poll completes".
- ring still shows all pending job tokens (nothing pulled except by dim workers).
- amber = blocked head; ring tokens stay solid/pending.

**Bottom / right panel — (b) Bounded stealing:**
- `[NAPI CPU] --> ring` pull arrow taking exactly **k** tokens; draw k tokens
  inside a bracket `|k|` labeled "≤ k jobs / pass".
- small inline step "decrypt sequentially".
- each stolen job `--> ` normal per-peer completion path (same green arrow shape
  the background workers use) so it visibly rejoins the standard flow.
- `recheck head` arrow back to the queue; head turns terminal only if ready;
  "delivery resumes only if head terminal".
- the ready follower still never overtakes the head.

**Objects the geometry must make obvious (no reading required):**
- exactly one NAPI CPU acts — one box, one pull arrow;
- at most k jobs — k tokens + bracket, not a stream/arrowhead-cloud;
- order preserved — delivery still leaves from the head; follower stays put.

**Data:** none (mechanism). Keep the invariant strip idea but as three short
axis-style labels beneath, not sentence boxes: "one NAPI CPU · ≤ k jobs/pass ·
order preserved".

**Five-second takeaway:**
"When the head is stuck, the same NAPI CPU decrypts up to k pending ring jobs
itself, then rechecks — order never changes."

**Text to remove from the current graphic:** both columns of full-sentence boxes
and the bottom caveat box.

**Caption scope (3 lines):** takeaway; panel mapping; the k qualification —
"k bounds one pass, not one poll; fewer than k may be available; a stolen job
need not belong to the blocked peer; stealing changes which context decrypts,
not delivery order."

---

## Figure 4 — Receive steering

**Purpose:**
Port-aware hashing fixes a *multi-tunnel placement* bottleneck (4.1 → 9.0 Gb/s),
not the single-tunnel one.

**Layout:**
Two panels side by side. `(a)` bar chart, `(b)` line chart. Shared legend above
only if panel (b) needs it (see below). No in-figure text box.

**Left panel — (a) Aggregate throughput, eight tunnels:**
- two bars: default hash (≈4.08–4.13 Gb/s) and port-aware hash (8.99 Gb/s);
- value labels above each bar; x-axis names the two conditions directly.
- **Remove** the scatter marker sitting on each bar and the marker legend — the
  bars are already labeled; that double-encoding is the "slide" tell.

**Right panel — (b) Per-core softirq occupancy, top 12 ranks:**
- two series vs CPU rank 1..12: default hash (one core ≈97.6%, rest ≈0) and
  port-aware (eight cores ≈15–39%, then ≈0);
- keep the direct in-plot labels "one core at 97.6%" / "eight cores at 14.9–38.5%";
- markers here (circle vs triangle) are legitimate — series need them.

**Data:** committed harness summary (throughput range) + committed per-core CSV
(occupancy). Whisker in (a) is an observed range, not a CI.

**Five-second takeaway:**
"Default hash pins eight tunnels on one hot core; port-aware spreads them across
eight and doubles throughput."

**Caption scope (2–3 lines):** takeaway; panel mapping; one qualification —
"the (a) whisker is an observed range, not a CI; only the top 12 ranks shown."

---

## Figure 5 — Wake response and cost

**Purpose:**
The wake changes remove premature polls (dose response), but that whole
population is cheap (per-poll and aggregate cost).

**Layout (relayout — the key change):**
```
+--------------------------------------------------+
|          (a) Dose response  [FULL WIDTH]         |
+-----------------------------+--------------------+
|   (b) Per-poll cost         |  (c) Aggregate cost|
+-----------------------------+--------------------+
```
Shared legend ("off" ○ / "both wake changes" △) once, top-left above (a). No
in-figure methodology box.

**Top panel — (a) Dose response, 5 reps/cell:**
- x = injected decrypt delay {0,1,2,5,10} µs; y = wasted polls (%);
- two series with all five reps shown, median line + IQR whiskers;
- "off" flat ≈34%; "both" falls ≈15% → ≈4%; direct labels "off"/"both" in plot.

**Bottom-left — (b) Per-poll cost:**
- x = {0 µs, 10 µs}; y = mean duration (µs); two conditions;
- points + cell-mean bar; values ≈1.16–1.36 µs.

**Bottom-right — (c) Aggregate cost:**
- x = {0 µs, 10 µs}; y = aggregate busy CE; two conditions;
- off ≈0.022, both <0.005; points + cell-mean bar.

**Data:** exploratory dose response (a); descriptive single-window measurements
(b, c) following the per-cell load-comparability rule; durations include kretprobe
overhead (upper bounds).

**Five-second takeaway:**
"The wake changes cut wasted polls sharply, but the entire wasted-poll population
costs about two hundredths of a core."

**Text to remove from the current graphic:** the full-width methodology box.

**Caption scope (3–4 lines):** takeaway; panel mapping; the two qualifications
that must not be over-read — "(a) is exploratory; (b,c) are descriptive
single-window upper bounds, no inferential interval implied."

---

## Figure 6 — Classified blocking

**Purpose:**
Delivery blocked behind an UNCRYPTED head lasts tens of µs — far longer than an
empty poll.

**Layout:**
Narrow to **column-width**, two small panels stacked or side by side. `(a)`
episodes/window, `(b)` mean episode duration. Shared x (injected delay
{0,5,10} µs). No in-figure text box.

**Panel (a) — Episodes per 30-s window:**
- three repetitions per delay as points + median bar; range ≈150k–298k.

**Panel (b) — Mean episode duration:**
- three repetitions per delay as points + median bar; range ≈35–94 µs.

**Data:** spread-guaranteed rerun; classifier separates empty-queue from
UNCRYPTED-head episodes; only the latter shown; racy lightweight counters.

**Five-second takeaway:**
"Blocked-head episodes last tens of microseconds — tens of times the ≈1.2 µs cost
of an empty poll."

**Caption scope (2–3 lines):** takeaway; panel mapping; one qualification —
"descriptive counters, not packet/application latency, not a tested endpoint."

---

## Figure 7 — Saturated confirmation (Gate A)

**Purpose:**
Both declared co-primary endpoints move favorably in the saturated regime.

**Layout:**
Two panels side by side, paired-difference stem/lollipop plots over 12 blocks.
Shared legend above (favorable ● / unfavorable ○; line = mean; band = CI95). No
in-figure text box.

**Panel (a) — Throughput (co-primary):**
- 12 stems, dashed zero line, mean +0.0818 Gb/s line, CI95 band [+0.034,+0.130];
- 9/12 favorable (filled), 3 unfavorable (open).

**Panel (b) — Total busy CPU (co-primary):**
- 12 stems, dashed zero, mean −0.1757 CE line, CI95 band [−0.204,−0.146];
- all 12 favorable.

**Data:** 12 randomized paired blocks, within-block steal4−off differences; exact
sign-flip p-values; paired-bootstrap CI95.

**Five-second takeaway:**
"Across 12 blocks, throughput goes up and busy CPU goes down — both bands clear
zero."

**Caption scope (3 lines):** takeaway; panel mapping + marker meaning; one
qualification — "Gate A and B ran on the same instantiation after resets: paired
confirmations, not independent replications. Effect sizes / p in Table."

---

## Figure 8 — Matched-load confirmation (Gate B)

**Purpose:**
At exactly matched load, no favorable total-CPU effect is detected — a
non-detection, not equivalence.

**Layout:**
Two panels. `(a)` delivered-load validity check (narrower), `(b)` paired
CPU-difference stem plot (the result, wider). Shared/adjacent legends. No
in-figure text box.

**Panel (a) — Delivered load, all 32 windows:**
- four conditions (off ○, both △, steal4 □, bsteal4 ◇) on a narrow y-axis
  3.8010–3.8030 Gb/s; all points 3.8012–3.8027, inside gates.

**Panel (b) — Paired steal4 − off total CPU (primary):**
- 8 stems, dashed zero, mean −0.047 CE line, CI95 band [−0.245,+0.134] that
  **visibly crosses zero**; 3/8 favor steal4.

**Data:** 8 randomized blocks, 32 exact-window measurements; exact test
p=0.6562; CPU-only mode (invalid latency probe removed).

**Five-second takeaway:**
"Load is matched to a hair, and the CPU-difference band straddles zero — no
detected effect here."

**Caption scope (3 lines):** takeaway; panel mapping; one qualification — "the
interval spans a moderate saving and a small cost, so this is a non-detection,
not equivalence or a proved null."

---

## Optional (only if the pivot needs a visual) — schematic evidence-to-design strip

Not recommended (see reassessment §5), but if a visual pivot is mandated instead
of removing the investigation figure, draw a **schematic** strip — explicitly not
a measurement:

```
premature polls   -->  wake changes    -->  but cheap        -->  blocked head    ==>  bounded
27% [bar]              13–15% [bar]         ~0.02 CE [tiny]        35–94 µs [bar]        stealing
```
- proportional bar heights for 27%→13–15% and for 0.02 CE (tiny) vs 35–94 µs
  (large), so the *relative magnitudes* are the message;
- no axes, muted colors, a "schematic" tag so it is never mistaken for Fig 5/6;
- one caption line: "schematic of the argument, not a measurement".

This exists only to satisfy Option B; the primary recommendation remains to
remove the figure and add one cross-referencing sentence to §2.5.
