# V3 Technical Prose Audit — Writer B

## Base and ownership

- Authoritative base:
  `da95f4a284875e2d77557179ca340978c0351ee6`
  (`paper/v3-scaffold`).
- Branch: `paper/v3-technical-prose`.
- Owned paper files:
  `paper/02-background.tex`, `paper/04-design.tex`,
  `paper/05-evaluation.tex`, and `paper/06-related.tex`.
- This audit is the only additional file.
- No float, figure, table, bibliography, script, front-matter, diagnosis,
  Introduction, Conclusion, or other paper source was edited.

## Background structure

`paper/02-background.tex` is now `WireGuard Receive Architecture` with exactly
three subsections:

1. `Two Receive Contexts`
2. `Shared Decryption and Ordered Delivery`
3. `Execution-Order Inversion`

It contains only the Figure 1 architecture and Figure 2 inversion inputs.

### Two NAPI contexts

The first subsection now says explicitly that the receive path contains two
different NAPI contexts. The NIC-driver NAPI drains a hardware RX queue and
hands encrypted UDP packets into the stack. WireGuard later uses a separate
per-peer NAPI object to advance that peer's ordered receive queue. Receive
steering selects the hardware RX queue and driver-side NAPI context; inversion,
ordered-head blocking, and `wg_steal` concern WireGuard's per-peer
ordered-delivery NAPI.

### First-use terminology

Background defines NAPI as Linux's batch polling mechanism used by network
drivers after an interrupt. It defines softirq as Linux's non-sleeping
software-interrupt context. It also defines the outer five-tuple, hardware RX
queue, device-wide decrypt ring, cryptographic workqueue and workers, per-peer
ordered queue, and ordered head before relying on them.

### P1/P2 implementation explanation

The final P1/P2 sequence is chronological: P1 arrives, P2 arrives, P2 completes
first, the poll stops at UNCRYPTED P1, P1 later completes, and a later poll
delivers P1 then P2. The implementation reason is explicit: packets are
appended to the per-peer queue in arrival order, its single consumer examines
only the front entry, and it stops on an UNCRYPTED front entry. It never
examines P2 while P1 remains incomplete. The text scopes this to the evaluated
WireGuard implementation and does not state a general UDP ordering guarantee.

### Material removed from Background

The rewrite removes receive-steering throughput, wake validation, the 0.02-CE
cost result, the 35--94-us blocking result, the budget sweep, and both
confirmation campaigns. Those results belong to Diagnosis or Evaluation.
Background now explains architecture and correctness without spending later
experimental results.

## Design revision

`paper/04-design.tex` now has five subsections:

1. `Stall Detection and Execution Model`
2. `Wake-Side Mechanisms`
3. `Bounded Receive-Side Work Stealing`
4. `Ownership and Order Preservation`
5. `Budget and Design Trade-Offs`

### Simplifications

The first subsection merges the old execution-model and detector material. It
keeps the empty-queue versus incomplete-head distinction and reduces the
instrumentation inventory to the counts, durations, pulls, and mechanism
events needed to interpret the paper. It says once that the lightweight
counters are descriptive, not statistically tested performance results.

The stealing subsection is now one direct sequence: detect an UNCRYPTED head,
consume from the shared ring if budget remains, decrypt synchronously, complete
through the stock path, recheck, and stop on a terminal or absent head, the
per-pass bound, or an empty ring. It also states in one place that a stolen job
may belong to another peer, need not be the head, and cannot bypass ordered
delivery.

### MISSED explanation and lost-wakeup protocol

MISSED is defined before either mechanism: work arriving while NAPI is already
scheduled records that the poll must run again. `wg_supp` clears a reschedule
that would immediately revisit the same incomplete head, crosses the required
barrier, and restores the reschedule if the head completed during the race.
`wg_headwake` publishes the blocked head and wakes only when that head becomes
terminal, with the empty-queue and DEAD cases preserved.

The two-sided protocol is explained as state publication, an ordering barrier,
and publish-then-recheck. If completion wins the race, the poll sees the
terminal state; if it happens later, the producer sees the published head and
wakes the poll.

### Correctness argument

The existing bottom-half-safe ring consume operation holds the consumer lock.
A successful consume removes one entry and gives it to exactly one caller, so
normal workers and the stealing path cannot own the same job. Enqueue publishes
the initial UNCRYPTED state and queue/ring references. Completion publishes
CRYPTED or DEAD with release semantics, and the ordered consumer observes that
state with acquire semantics. The stock completion path retains references,
replay checks, error handling, and stack delivery. `wg_steal` never removes a
per-peer queue entry and cannot pass the ordered head. The text identifies this
as an argument from the evaluated source, not formal verification.

### Budget semantics and trade-offs

`wg_steal=4` means at most four successful consumes in one pass. It is not a
worker count, CPU count, guaranteed batch size, or whole-poll limit. A complete
poll can enter several passes, and synchronous decrypt time is not charged to
NAPI's `work_done`. The final subsection consolidates any-peer work, softirq
duration, accounting, and fairness, then states the production-validation
boundary once.

## Evaluation revision

`paper/05-evaluation.tex` now has six subsections:

1. `Experimental Setup and Methodology`
2. `Selecting the Steal Budget`
3. `Saturated Confirmation`
4. `Matched-Load Confirmation`
5. `Interpreting the Two Operating Points`
6. `Scope and Remaining Validation`

### Methodology simplification

The setup retains the two c220g2 nodes, E5-2660 v3 processors, 40 hardware
threads, X520 10-GbE NICs, `ixgbe`, Ubuntu 22.04, Linux 5.15.0-177, audited
out-of-tree WireGuard module, physical-link traffic, multi-tunnel UDP ports,
and the four-inner-stream fixed-outer-flow confirmation workload. Treatments
are defined once as `off`, `both`, `steal4`, and `bsteal4`.

The methodology explains paired blocks before the formal tests: all four
treatments run close together in a new random order so shared bare-metal drift
largely cancels in within-block comparisons. It then retains within-block
contrasts, exact two-sided sign-flip tests, 10,000-resample paired-bootstrap
intervals, the fixed analyzer seed, and Holm adjustment. It keeps the source,
configuration, completeness, workload, exact-window, CPU-snapshot, and
kernel-warning checks without reproducing the artifact inventory.

The endpoint hierarchy is unchanged. Saturated throughput and total busy CPU
are the two primary outcomes; efficiency is secondary and derived. Matched-load
total busy CPU is the single primary outcome. Evaluation refers to the CE
definition owned by Diagnosis and does not define CE again.

### Diagnostic material removed from Evaluation

The old full subsections on receive steering, wake validation, empty-poll cost,
and incomplete-head blocking are gone. Evaluation refers to Diagnosis for
those findings and begins its own experiments with budget selection.

### Exploratory versus confirmatory estimate

The final explanation is:

> The exploratory sweep observed +4.15% for budget four and used that result
> partly to select the budget. The later randomized paired campaign was a
> separate confirmation and produced the main estimate of +1.96%. Selecting the
> best observed budget can make the exploratory estimate look larger; the two
> values are not contradictory.

The sweep selects the parameter; it does not supply the final treatment effect
or establish global optimality.

### Saturated absolute-throughput evidence

The source-backed condition means are printed at full precision:

- `off`: 4.1650 Gb/s
- `steal4`: 4.2469 Gb/s

The paper rounds these for the reader as 4.17 Gb/s off and 4.25 Gb/s with
`steal4`. These are the saturated campaign's declared `iperf3` goodput metric,
not a claim about proximity to the 10-GbE wire limit.

### Matched-load framing

The matched-load result remains a primary non-detection:
`-0.047 CE (-1.17%)`, CI95 `[-0.245,+0.134] CE`, `p=0.6562`, and 3/8 favorable
blocks. The prose says that the interval contains both a possible CPU saving
and a possible CPU cost, so the experiment does not show equivalence or absence
of an effect. The 98.7% classified-count change and approximately 2.32 million
pulls per window show internal activation only; they are not performance or
latency outcomes.

### Operating-point comparison

The optional 87% comparison is included. It compares matched and saturated
`off` delivered rates using `wg0` receive bytes on both sides. The text
explicitly distinguishes that descriptive ratio from saturated `iperf3`
goodput. The interpretation uses “consistent with” and states once that the
campaigns were not a formal interaction test and cannot prove saturation
caused the different estimates.

### Caveat consolidation

The design trade-offs live once in Design. Evaluation gives mechanism counters
one descriptive boundary in Methodology, matched-load non-equivalence once in
the matched result, the cross-campaign qualification once in the comparison,
and the platform, latency, replication, and production boundaries in Scope.
The owned prose contains no reader-facing `Gate A` or `Gate B`, no repeated CE
definition, and no full diagnostic experiment sequence.

## Related Work

Related Work retains four comparison groups and every existing citation:

1. WireGuard receive processing and parallel cryptography
2. receive steering, XDP, and Mounah et al.'s execution-context changes
3. ordered parallel processing through `padata`
4. classic work stealing and Cilk

The source fell from 423 to 300 words, a 29.1% reduction. The comparison now
states the distinctions directly instead of repeating the paper's steering
result or using “unlike our work” in each paragraph.

## Numerical invariance

The Writer-B-owned results retain the audited values:

- budget sweep: +4.15% throughput (`p=0.0079`), -3.20% CPU
  (`p=0.0159`), +7.60% efficiency (`p=0.0079`);
- saturated absolute means: 4.1650 and 4.2469 Gb/s;
- saturated throughput: +0.0818 Gb/s, +1.96%,
  CI95 `[+0.0343,+0.1297]`, `p=0.0103`, 9/12;
- saturated CPU: -0.1757 CE, -3.66%,
  CI95 `[-0.2038,-0.1459]`, `p=0.000488`, 12/12;
- saturated efficiency: +0.0506 Gb/s/CE, +5.83%,
  CI95 `[+0.0427,+0.0582]`, `p=0.000488`, 12/12;
- matched load: 3.8012--3.8027 Gb/s, 0.071% maximum target deviation,
  and 0.0316% worst required paired mismatch;
- matched CPU: -0.047 CE, -1.17%, CI95 `[-0.245,+0.134] CE`,
  `p=0.6562`, 3/8;
- descriptive matched counters: approximately 743,942 to 10,021,
  98.7%, and approximately 2.32 million pulls;
- operating context: 0.98--0.99 CE saturated, 0.81--0.86 CE matched,
  and about 87% using the like-for-like `wg0` metric.

Steering, wake, empty-poll, and incomplete-head numbers remain owned by
Diagnosis and its floats and are not duplicated in Writer B's Evaluation.
Their audited figure sources and values were not changed.

## Scientific guardrails

- The two driver/WireGuard NAPI contexts remain distinct.
- Scheduling a work item does not reserve a packet; workers consume a shared
  device ring.
- Locked consumption transfers exclusive ownership.
- A stolen job may belong to another peer and need not be the blocked head.
- Normal workers continue.
- Completion and ordered delivery remain on the stock per-peer path.
- Budget four is a per-pass successful-consume bound; several passes may occur
  in one poll.
- Stolen crypto time is outside `work_done`.
- Fairness and softirq-duration risks remain.
- Budget selection is exploratory and separate from confirmation.
- Saturated throughput and CPU remain primary; efficiency remains secondary.
- Matched-load CPU remains a non-detection, not equivalence.
- Counters remain descriptive.
- No packet-latency, production-safety, causal-saturation, formal-interaction,
  or independent fresh-node replication claim was added.

## Build and rendered-page audit

`make -C paper clean && make -C paper` exits 0 on the rewritten branch. The
scaffold renders 12 pages because Writer A's Diagnosis is still the expected
placeholder. All 12 pages were rendered at 150 dpi and read in two-column
order. No clipping, overlap, missing table, missing quantitative figure, or
unreadable text was found. The temporary architecture, inversion, and
diagnosis placeholders are expected at this branch stage.

The build reports no undefined citation or reference and no duplicate label.
The remaining TeX box and font warnings are non-blocking; rendered inspection
found no associated visible defect.

## Changed files

- `paper/02-background.tex`
- `paper/04-design.tex`
- `paper/05-evaluation.tex`
- `paper/06-related.tex`
- `docs/paper/V3_TECHNICAL_PROSE_AUDIT.md`

## Integration notes

1. Writer A must replace the scaffold Diagnosis and provide the single CE
   definition there. That merge also carries the audited steering, wake,
   empty-poll, and incomplete-head values that this Writer-B branch
   deliberately does not repeat.
2. The scaffold Introduction still points to retired diagnostic subsection
   labels and the old Design-limitations label. Writer B keeps temporary alias
   labels so this isolated branch builds without undefined references.
   Integration must remove those aliases after merging Writer A's rewritten
   Introduction.
3. Reader-facing `Gate A`/`Gate B` survives only in the unchanged
   Integration-owned Table 3 caption and Figure 7 caption. The Writer-B-owned
   prose uses `saturated confirmation` and `matched-load confirmation`
   throughout. Integration must update those two captions; Writer B did not
   edit protected table or float files.
4. Final float placement remains an Integration task. This branch keeps only
   the permitted float inputs and does not edit captions or assets.
