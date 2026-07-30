# V2 caption drafts

Proposed captions for the v2 figure set. **These are drafts for the integration
agent**; no section file is edited on this branch. Wording follows
`SCIENTIFIC_GUARDRAILS.md` (required wording, prohibited inferences, forbidden
phrases) and `TERMINOLOGY.md`.

## Drafting rules applied

1. Open with the scientific takeaway, not with a restatement of the axes.
2. State the panel mapping explicitly, once.
3. Carry only methodology the reader needs *here*; the rest is in
   Section~\ref{sec:eval-method}.
4. Do not reproduce every number already in the prose or Table 3. Confirmatory
   effect sizes stay in Table 3, which remains the formal endpoint record.
5. Preserve declared status (exploratory / descriptive / confirmatory) and every
   limitation.
6. Do not let the caption become a paragraph-sized substitute for an unclear
   figure. Each v2 figure also carries a short in-figure note with the
   qualification that must travel with the graphic; the caption **complements**
   that note rather than repeating it verbatim.

Each `\Description` is written for screen readers and is not a second caption.

---

## V2-1 — Receive path and execution-order inversion

> **WireGuard's receive path for one tunnel, and the smallest case in which a
> poll runs without delivering.** (a) Enqueueing publishes the same packet to a
> per-peer ordered queue and to a device-wide decrypt ring; per-CPU workers
> consume the ring, and the queue's single ordered-delivery NAPI consumer
> advances from the head. Scheduling a per-CPU work item does not reserve a
> packet for that worker. (b) `P1` arrives first but completes second, so the
> poll woken by `P2`'s completion finds an `UNCRYPTED` head, delivers nothing,
> and completes; delivery resumes on a later poll once `P1` completes. Holding
> the ready `P2` behind `P1` is correct ordered delivery, not an error. Pending
> ring work during the blocked interval — possibly including `P1`'s own job —
> is the opportunity the mechanism targets. The measurements do not decompose
> this interval into queueing, worker scheduling, and cryptographic time.

`\Description`: A two-panel diagram. The upper panel is a pipeline: NIC, hardware
RX queue, NIC-driver NAPI and UDP receive, and WireGuard enqueue, which forks to
both a three-cell per-peer ordered queue and a device-wide decrypt ring. Three
per-CPU workers consume the ring and publish completion state back into the
queue. A separate per-peer ordered-delivery NAPI advances from the queue head and
delivers to the network stack. The lower panel is a timeline with four lanes:
arrival, decryption, receive poll, and delivery. P1 arrives before P2 but its
decrypt bar is longer. P2 completes first. A first short poll runs at that moment
and delivers nothing. The delivery lane shows one blocked interval until P1
completes, after which a second poll delivers P1 then P2.

---

## V2-2 — Investigation progression

> **Why the work moved from suppressing wakes to advancing pending decrypt
> work.** The wake-side changes do remove premature polls, and remove more of
> them as decryption is slowed, but the entire measured empty-poll population is
> worth about 0.02 CE over a window. Delivery blocked behind an incomplete head
> is the longer-lived phenomenon, with classified episode means of roughly
> 35--94~us. Bounded work stealing acts on that interval instead of on the wake.
> This is the reasoning, not a chronology.

`\Description`: A vertical flow of five boxes. Premature polls are observed.
Wake-side changes remove many of them, about 27 percent of polls down to 13 to 15
percent. But the whole population is cheap: every empty poll together is about
0.02 core-equivalents. Head blocking lasts far longer, with classified episodes
averaging about 35 to 94 microseconds. The final, highlighted box is bounded work
stealing, which services pending device-ring work while ordered delivery is
blocked.

---

## V2-3 — Stock versus bounded stealing

> **Stock behaviour and one bounded stealing pass, on the same RX/NAPI CPU.**
> (a) Stock reaches an incomplete ordered head, cannot deliver, and completes
> the poll while jobs may still be pending in the device-wide ring.
> (b) `wg_steal` lets that same CPU consume up to $k$ jobs from the ring,
> decrypt them sequentially, complete each through the normal per-peer path, and
> recheck the head; delivery resumes only once the head is terminal. Normal
> per-CPU workers keep running in parallel in both cases, so either path may make
> the head ready. $k$ bounds one *pass*, not one poll: a later blocked head in
> the same poll invocation starts a new pass, so a complete poll can consume more
> than $k$ jobs. Fewer than $k$ may be available, and a stolen job need not
> belong to the blocked peer. $k$ counts jobs; it is not a CPU count, a thread
> count, or a guaranteed batch size. Work stealing changes which context executes
> decryption, not the order in which packets become visible above WireGuard.

`\Description`: Two panels of stacked step boxes with a dashed parallel lane on
the right of each showing that normal decrypt workers keep running. The stock
panel has four steps: the ordered head is incomplete, the receive poll cannot
deliver, the poll completes, and pending ring work may remain. The bounded
stealing panel has five steps: the ordered head is incomplete, the current NAPI
CPU consumes up to k jobs from the device ring, it decrypts them sequentially,
each finishes through the normal per-peer completion path, and it rechecks the
ordered head so that delivery resumes only if ready. A strip below both panels
states three invariants: one current NAPI CPU, a per-pass bound, and ordered
delivery preserved.

---

## V2-4 — Receive steering

> **Port-aware hashing removes a multi-tunnel placement bottleneck, not the
> single-tunnel one.** (a) With the tested NIC's default address-only UDP hash
> (`sd`), eight tunnels between the same two hosts delivered 4.08--4.13~Gb/s;
> adding the UDP ports (`sdfn`) delivered 8.99~Gb/s. (b) The default hash
> concentrated receive work on a single core at approximately 97.6\% softirq
> occupancy, while the port-aware hash spread it across roughly eight cores.
> Only the top 12 CPU ranks are shown; the remaining ranks stay at or below
> 0.1\% in both settings. Port-aware hashing distributes *distinct tunnel
> flows*; it cannot split one fixed outer five-tuple, which is why the
> single-tunnel receive path remains pinned. Throughput ranges come from the
> committed harness summary and the per-core distribution from committed CSV
> evidence; the panel (a) whisker is an observed range across runs, not a
> confidence interval. Background observation.

`\Description`: Two panels. The left panel is a bar chart of aggregate
throughput for eight tunnels: the default address-only hash reaches 4.08 to 4.13
gigabits per second and the port-aware hash reaches 8.99. The right panel plots
per-core softirq occupancy against CPU rank for the top twelve ranks. The default
hash has one core at 97.6 percent and the rest near zero. The port-aware hash has
eight cores between about 15 and 39 percent before falling to zero.

---

## V2-5 — Wake response and empty-poll cost

> **The wake-side changes act on premature polls, but the work they remove is
> cheap in aggregate.** (a) Wasted-poll fraction against injected decrypt delay,
> all five repetitions per cell with the median and interquartile range: the
> `off` fraction stays near 33--35\% while `both` falls from about 15\% to about
> 4\%, so the removed share grows with the delay. This dose-response experiment
> is exploratory. (b) Mean measured duration of one wasted poll and (c) the
> aggregate core-equivalents that the whole wasted-poll population occupied over
> a 30-s window, for `off` and `both` at 0 and 10~us. A measured wasted poll
> occupied approximately 1.14--1.36~us, and the complete stock population
> occupied about 0.022~CE. Panels (b) and (c) are descriptive single-window
> measurements: each cell holds one or two valid windows and every window is
> plotted, bars mark cell means, and durations include kretprobe overhead so they
> are upper-bound estimates of the uninstrumented function. No inferential
> confidence interval is implied in any panel. This scale is consistent with the
> absence of a clear throughput or aggregate-CPU payoff from the wake mechanisms,
> but it does not prove that the wake changes are redundant.

`\Description`: Three panels. The left panel plots wasted polls as a percentage
against injected decrypt delay at zero, one, two, five and ten microseconds, with
five repetitions per cell, a median line and interquartile whiskers. The off
series stays near thirty-four percent across all delays while the both series
falls from about fifteen percent to about four percent. The middle panel shows
mean wasted-poll duration between about 1.14 and 1.36 microseconds for both
conditions at zero and ten microseconds. The right panel shows aggregate busy
core-equivalents, where the off condition reaches about 0.022 and the both
condition stays below 0.005.

---

## V2-6 — Classified incomplete-head episodes

> **Delivery blocked behind an `UNCRYPTED` head lasts tens of microseconds, tens
> of times longer than an empty poll costs.** (a) Classified episode count and
> (b) mean episode duration per 30-s window, for three repetitions at each of 0,
> 5 and 10~us injected decrypt delay in the spread-guaranteed rerun. Each marker
> is one repetition and the bar is the median of the three. Repetition means
> ranged from roughly 35 to 94~us, against the approximately 1.2-us cost of one
> premature poll. The in-module classifier separates empty-queue episodes from
> episodes opened on an `UNCRYPTED` head; only the latter are shown. These are
> classified blocked-delivery intervals measured by lightweight racy counters:
> they delimit a service opportunity and are descriptive mechanism evidence, not
> packet or application latency, and not a tested endpoint.

`\Description`: Two panels sharing an injected decrypt delay axis at zero, five
and ten microseconds. The left panel shows episodes per thirty-second window,
with three repetitions per delay spanning roughly 150 thousand to 298 thousand
and a median bar. The right panel shows mean episode duration in microseconds,
with three repetitions per delay spanning roughly 35 to 94 and a median bar.

---

## V2-7 — Saturated paired confirmation

> **In the uncapped saturated regime, both declared co-primary endpoints move in
> the favourable direction.** Each point is one within-block `steal4`-minus-`off`
> difference across the 12 randomized blocks; (a) is throughput and (b) is total
> busy CPU, and the two are co-primary. Filled markers are favourable blocks and
> open markers unfavourable; the dashed line is zero, the solid line the mean,
> and the band the paired-bootstrap CI95. Throughput rose by 1.96\%
> (9/12 blocks favourable) and total busy CPU fell by 3.66\% (12/12 favourable);
> Table~\ref{tab:confirmation-results} carries the effect sizes, intervals and
> exact sign-flip $p$ values, including the secondary derived efficiency
> endpoint. Gate A and Gate B ran on the same CloudLab instantiation after
> controlled resets, so these are paired confirmations rather than independent
> fresh-node replications.

`\Description`: Two paired-difference panels, each with twelve blocks on the
horizontal axis and a dashed zero line. The left panel shows throughput
differences in gigabits per second: nine blocks are above zero and three below,
with a mean of about plus 0.08 and a confidence band that excludes zero. The
right panel shows total busy CPU differences in core-equivalents: all twelve
blocks are below zero, with a mean of about minus 0.18 and a confidence band that
excludes zero.

---

## V2-8 — Matched-load CPU confirmation

> **At an exactly matched delivered load, no favourable total-CPU effect was
> detected.** (a) All 32 exact-window delivered loads by condition, spanning
> 3.8012--3.8027~Gb/s against a 3.8000-Gb/s target; the worst target deviation is
> approximately 0.071\% and the worst required within-block paired mismatch
> 0.0316\%, both far inside the predeclared gates. (b) The eight paired
> `steal4`-minus-`off` total-CPU differences, the primary endpoint: the mean is
> $-0.047$~CE ($-1.17\%$) with CI95 $[-0.245,+0.134]$~CE, three of eight blocks
> favour `steal4`, and the exact two-sided sign-flip test gives $p=0.6562$. The
> interval spans both a moderate saving and a small cost, so this is a
> non-detection at the tested matched load: it does not establish equivalence,
> absence of an effect, or a proved null. Descriptive counters show the mechanism
> remained active in this regime.

`\Description`: Two panels. The left panel plots all thirty-two delivered loads
for the off, both, steal4 and bsteal4 conditions on a narrow axis from 3.8010 to
3.8030 gigabits per second; every point falls between 3.8012 and 3.8027. The
right panel shows eight paired total-CPU differences in core-equivalents with a
dashed zero line: five blocks are above zero and three below, the mean line sits
just below zero at minus 0.047, and the confidence band crosses zero, extending
from about minus 0.245 to plus 0.134.

---

## Cross-checks against the guardrails

| Guardrail | Where honoured |
|---|---|
| Gate A throughput and CPU are co-primary | V2-7 caption says "co-primary", both panels labelled |
| Efficiency is secondary and derived | Absent from V2-7; deferred to Table 3 |
| "No favourable effect was detected at the tested matched load" | V2-8 opening sentence |
| Gate B favourable in **3/8** | V2-8 caption; asserted in the generator |
| Gate B CI95 spans benefit and cost | V2-8 caption and in-figure note |
| Non-detection is not equivalence | V2-8 caption, explicit |
| Module counters are not inferential endpoints | V2-6 and V2-8 captions |
| Classified duration is not packet latency | V2-6 caption and in-figure note |
| No user-visible latency claim | No caption mentions latency as an outcome |
| Wake fixes not proven redundant | V2-5 closing sentence |
| Steering does not split one five-tuple | V2-4 caption and in-figure note |
| *k* is a per-pass job bound, not CPUs | V2-3 caption and in-figure note |
| Same-instantiation pairing is not replication | V2-7 closing sentence |
| Forbidden phrases | None of "proved null", "no effect exists", "equivalent", "wake fixes are redundant", "saturation caused the benefit", "benefit exists only at saturation", "latency improved", "production-safe", "four jobs per complete poll", "four decryption cores" appears in any draft |
