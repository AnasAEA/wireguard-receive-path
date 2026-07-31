# V3 caption drafts

Proposed caption text for the eight v3 figures. These are **drafts for the
Integration Agent**, who owns the final captions and every float file. Nothing
here edits `paper/floats/*` or any article source.

Each caption carries exactly three things, in this order:

1. the main takeaway;
2. the panel or lane mapping;
3. at most one qualification the reader needs in order not to over-read the
   figure.

Captions deliberately do **not** repeat every plotted number, re-teach the
mechanism, restate the full statistical methodology, or list every limitation.
Those live in the body, in Table 3, and in the limitations section.

Word-count targets come from `V3_MASTER_REVISION_PLAN.md` §15. Counts below are
whitespace-delimited tokens of the caption text, panel markers `(a)`/`(b)`/`(c)`
included, `\texttt{}` and other markup excluded.

| # | Figure | Target | Draft | Status |
|---|---|---:|---:|---|
| 1 | Architecture | 45–70 | 61 | within |
| 2 | Inversion | 40–60 | 51 | within |
| 3 | Mechanism | 60–85 | 78 | within |
| 4 | Steering | 50–75 | 63 | within |
| 5 | Wake response and cost | 70–100 | 84 | within |
| 6 | Incomplete-head blocking | 50–75 | 61 | within |
| 7 | Saturated confirmation | 60–85 | 68 | within |
| 8 | Matched-load confirmation | 60–85 | 80 | within |
| — | **Total** | **450–550** | **546** | within |

**Note on the total.** The eight drafts sum to 546 words against the 450–550
target, and every caption is inside its own per-figure band. Getting there cost
three deletions, each of which has another home: Figure 4's whisker sentence
(the observed-range-not-a-CI point, which belongs in the `\Description` beside
the rank-truncation disclosure), Figure 5's closing “no inferential interval is
implied” (already carried by the word *descriptive* in the preceding clause),
and Figure 3's “fewer than $k$ may be available” (retained in §4.3, where the
budget is specified). Nothing else was cut: the remaining qualifications are
required by `SCIENTIFIC_GUARDRAILS.md` and must survive review.

---

## Duplication resolutions applied

`V3_MASTER_REVISION_PLAN.md` §15 lists five caption/body duplications that must
each be given a single home. The drafts below implement those decisions:

| Duplication | Decision | Applied here |
|---|---|---|
| "changes which context executes decryption…" | keep in body §4.3 | **absent** from the Figure 3 draft |
| Gate A replication caveat | keep in body §5.6 | **absent** from the Figure 7 draft |
| "consistent with the absence of a clear payoff…" | keep in body §3.3 | **absent** from the Figure 5 draft |
| "we do not decompose this interval…" | keep in body §2.3 | **absent** from the Figure 2 draft |
| "spans both a moderate saving and a small cost…" | keep in **caption** | **present** in the Figure 8 draft |

---

## Figure 1 — Receive architecture (`fig:architecture`)

> A received packet reaches two structures: the per-peer ordered queue,
> which fixes delivery order, and the device-wide decrypt ring, which any
> worker may draw from. Two NAPI contexts act on it. Receive steering applies
> to the NIC driver's; blocking and stealing concern WireGuard's
> ordered-delivery poll. Scheduling a worker does not reserve a packet: the
> ring records jobs, the queue records order.

**61 words.** Takeaway is the two-structure split; the mapping is the two
labelled lanes; the qualification is the non-reservation fact, which the
graphic encodes only implicitly (anonymous ring tokens against named queue
cells) and therefore states once here.

---

## Figure 2 — Execution-order inversion (`fig:inversion`)

> Four lanes share one schematic time axis: arrival, decryption, the
> ordered-delivery poll, and delivery. P1 arrives first but decrypts for
> longer, so P2 reaches \textsc{crypted} first. The poll then finds the head
> still \textsc{uncrypted}, delivers nothing, and completes; a later poll
> releases P1 and then P2. Durations are illustrative, not measured.

**51 words.** Holding the ready follower behind the incomplete head is correct
ordered delivery, not an error; §2.3 makes that point in prose, so the caption
does not repeat it.

---

## Figure 3 — Stock versus bounded stealing (`fig:stealing`)

> Both panels draw the same structures. (a) Stock: the WireGuard NAPI CPU
> reaches an \textsc{uncrypted} head, releases nothing, and returns while ring
> jobs stay pending. (b) With \texttt{wg\_steal} the same CPU consumes at most
> $k$ ring jobs, decrypts them in sequence, completes each through the normal
> per-peer path, and rechecks the head; release still leaves from the head, in
> order. $k$ bounds one pass, not one poll, and a stolen job need not belong to
> the blocked peer.

**78 words.** The two guardrail facts about $k$ that the geometry cannot carry
on its own are grouped into the closing sentence. “Fewer than $k$ may be
available” is cut here and kept in §4.3; the sentence about which context
executes decryption also stays in §4.3.

---

## Figure 4 — Receive steering (`fig:steering`)

> Port-aware hashing removes a multi-tunnel placement bottleneck, not the
> single-tunnel one. (a) Aggregate throughput for eight tunnels: 4.08–4.13
> Gb/s under the default address-only hash against 8.99 Gb/s once UDP ports
> enter the hash. (b) Ranked per-core softirq occupancy, top 12 ranks: one core
> at 97.6% becomes eight cores sharing the work. Hashing separates distinct
> tunnel flows; it cannot split one fixed outer five-tuple.

**63 words.** The fixed-flow limitation is the qualification the takeaway
depends on, so it stays. Two disclosures move to the `\Description`, where the
Integration Agent already carries per-panel detail: that ranks 13–40 stay at or
below 0.1%, and that the panel (a) whisker is an observed range across runs
rather than a confidence interval.

---

## Figure 5 — Wake response and empty-poll cost (`fig:wake-cost`)

> The wake changes act on premature polls, but the work they remove is cheap.
> (a) Wasted-poll fraction against injected decrypt delay, all five repetitions
> per cell with median and interquartile range; the removed share grows from
> 56% to 89% across the tested doses. (b) Mean measured duration of one empty
> poll and (c) the core-equivalents the whole empty-poll population occupied
> over a 30-s window. Panel (a) is exploratory; (b) and (c) are descriptive
> single-window measurements whose durations include kretprobe overhead and are
> upper bounds.

**84 words.** This is the one caption that needs two status statements, because
the panels differ in experimental status: (a) is exploratory, (b) and (c) are
descriptive. Calling (b) and (c) descriptive already excludes an inferential
reading, so the explicit "no inferential interval is implied" sentence is cut.
The "consistent with the absence of a clear payoff" reading stays in §3.3.

---

## Figure 6 — Incomplete-head blocking (`fig:blocking`)

> Delivery blocked behind an \textsc{uncrypted} head lasts tens of
> microseconds, far longer than an empty poll costs. (a) Classified episode
> count and (b) mean episode duration per 30-s window, at 0, 5 and 10~µs
> injected decrypt delay; each marker is one of three repetitions and the bar
> is their median. These are descriptive mechanism counters, not packet or
> application latency.

**61 words.** "Descriptive, not latency" appears once, here, because it is the
misreading the figure most invites. The classifier's separation of empty-queue
from \textsc{uncrypted}-head episodes moves to the `\Description`.

---

## Figure 7 — Saturated confirmation (`fig:saturated`)

> Saturated paired confirmation: both declared co-primary endpoints move
> favorably, and both bands exclude zero. Each point is one within-block
> \texttt{steal4}-minus-\texttt{off} difference across the 12 randomized
> blocks, for (a) throughput and (b) total busy CPU. Filled markers are
> favorable blocks, open markers unfavorable; the dashed line is zero, the
> solid line the mean, the band the paired-bootstrap CI95.
> Table~\ref{tab:confirmation} carries the effect sizes, intervals and exact
> $p$ values.

**68 words.** Detailed statistics are deferred to Table 3 rather than restated.
The same-instantiation replication caveat stays in §5.6.

---

## Figure 8 — Matched-load confirmation (`fig:matched`)

> Matched-load confirmation: no favorable total-CPU effect was detected. (a)
> All 32 exact-window delivered loads by condition, spanning 3.8012–3.8027
> Gb/s, within 0.071% of the 3.8000-Gb/s target. (b) The eight paired
> \texttt{steal4}-minus-\texttt{off} total-CPU differences, the primary
> endpoint, with the mean and a paired-bootstrap CI95 that visibly crosses
> zero; three of the eight blocks favor \texttt{steal4}. The interval spans a
> moderate saving and a small cost, so this is a non-detection at the tested
> matched load, not equivalence or absence of an effect.

**80 words.** The non-equivalence sentence is the one duplication the master
plan assigns to the caption rather than the body, because it is what stops a
reader over-reading the plot; §5.4's version is compressed accordingly.

---

## Terminology and notation check

Every draft was checked against `TERMINOLOGY.md`, `SCIENTIFIC_GUARDRAILS.md`
and `V2_FIGURE_STYLE.md` §2:

- `wg_steal`, `off`, `both`, `steal4`, `bsteal4` spelled exactly as in the CSVs;
- `Gb/s`, `CE`, `CI95`, `µs` (U+00B5), en dashes in value ranges;
- `UNCRYPTED` / `CRYPTED` set as small caps;
- "non-detection", never "equivalent", "no effect exists", or "proved null";
- "descriptive mechanism counters", never an endpoint claim;
- steal budget described as a per-pass job bound, never a CPU, thread or
  worker count, and never "four jobs per complete poll";
- no user-visible latency claim anywhere;
- no forbidden phrase from `SCIENTIFIC_GUARDRAILS.md` appears in any draft.

## What the Integration Agent still owns

- final caption wording after scientific review;
- every `\Description` accessibility string;
- float type, placement, and the `figure` versus `figure*` decision;
- the label bindings in `paper/floats/*`.

The Figure Agent's width recommendations are in
`V3_FIGURE_IMPLEMENTATION_AUDIT.md` §"Intended figure width".
