# V3 Master Revision Plan — Agent 4

Authoritative reconciliation of the three independent v3 review branches into
one frozen implementation plan. This document decides; it does not rewrite the
article or redraw figures.

**Authority.** Every decision below is binding on Writer A, Writer B, the
Figure Agent, and the Integration Agent. Where a review recommendation was
overruled, the reason is recorded in §3. Where a review recommendation was
found factually wrong against committed evidence, the correction is recorded in
§8.

---

## 1. Input branches and full hashes

| Role | Branch | Full hash | Commit subject |
|---|---|---|---|
| Base | `origin/paper/v2-release-candidate` | `e1fbd33e898bc6ca538fd19febccd9cdceab896e` | `docs: record v2 release audit` |
| Story (Agent 1) | `origin/paper/v3-positioning-review` | `9876f90cecd91b225741af58ecd93b8b82a99d25` | `docs: review v3 positioning and research story` |
| Comprehension (Agent 2) | `origin/paper/v3-comprehension-review` | `34e62f96ea2d2beba094315a40ceea03c309ef72` | `docs: review v3 comprehension and section value` |
| Figures (Agent 3) | `origin/paper/v3-figure-review` | `00793ad95157b11ffc3a0a6fc0290af891da540f` | `docs: reassess v3 figure purpose and storytelling` |
| This plan | `paper/v3-plan` | (this commit) | `docs: freeze v3 paper revision plan` |

**Verification performed.**

- `BASE` equals the required `e1fbd33e898bc6ca538fd19febccd9cdceab896e`.
- `git merge-base --is-ancestor BASE X` succeeds for all three review branches;
  each is exactly one commit ahead of `BASE`.
- The three `--no-ff` merges changed **only** files under `docs/paper/`:
  `V3_POSITIONING_AND_STORY_REVIEW.md` (+682),
  `V3_READER_COMPREHENSION_REVIEW.md` (+1211),
  `V3_SECTION_VALUE_MATRIX.md` (+558),
  `V3_FIGURE_REASSESSMENT.md` (+518),
  `V3_VISUAL_STORYBOARD.md` (+366). Total +3335 lines, 0 deletions.
- No paper source, figure, script, table, bibliography, data, report, or
  experimental file was modified by the merges.
- `make -C paper` succeeds (`latexmk`/XeTeX). `main.pdf` is 15 pages, 481,718
  bytes. All 15 pages were rendered and read in two-column order.

---

## 2. Summary of the three reviews

### 2.1 Positioning and story (Agent 1)

The paper contains a strong systems story but presents it as an audit. Content
is complete; **hierarchy** is the defect. Specifically: the title names the
activity, not the conflict; the abstract ends on three exclusions; the
Introduction compresses hypothesis, rejection, pivot, mechanism, two regimes and
caveats into three paragraphs; the contribution list describes section contents
rather than findings; the Conclusion restates the audit.

Recommends the conflict-first title, a claim-strength ladder with a "stronger
safe wording" default column, a ten-beat narrative spine, and a stronger
five-item contribution list. Supplies a vocabulary of permitted strong verbs
(`uncover`, `rule out`, `reveal`, `design and integrate`, `demonstrate`,
`bound`) and a list of hedges that must survive (`may remain pending`,
`consistent with`, `no favorable effect was detected`, `research prototype`,
`not packet or application latency`).

### 2.2 Reader comprehension and section value (Agent 2)

Scored a first-read test 7 immediately clear / 3 clear after rereading / 4
partially clear / 1 unclear. Difficulty is **not** sentence length: the median
sentence is 16 words and only 11 sentences exceed 30 words. Four causes, in
descending damage:

1. **Undefined compound nouns.** 18 of 41 tracked terms are used before a usable
   definition; five of those are in the abstract.
2. **One unresolved referent.** The paper never states in prose that there are
   two NAPI instances, although Figure 1a draws both.
3. **Caveat saturation.** 37 statements of 7 distinct caveats — roughly one
   restatement every 215 body words.
4. **Results delivered before their experiments.** Background §2.4 and §2.5
   spend the findings of §4.2–§4.5, leaving those four subsections with nothing
   to reveal.

Also identified: three names for one poll (premature/wasted/empty), five names
for one ceiling, "Gate A/B" never defined while "gate" simultaneously means a
validity check, the missing absolute saturated throughput, and the unexplained
+4.15% vs +1.96% gap. Section-value matrix: 8 KEEP, 6 REWRITE, 6 CONDENSE,
1 MOVE, 4 MERGE, 0 whole-section REMOVE.

### 2.3 Figure purpose and visual storytelling (Agent 3)

The **quantitative** figures (4–8) are genuinely good: redundant encoding by
shape *and* fill *and* colour, direct in-plot labels, grayscale-safe, five-second
readable. Preserve this.

The **conceptual** figures are the problem and are why the paper reads as
"slides pasted into an ACM template": Figure 2 is five sentences in rounded
rectangles, each duplicated in the adjacent column and again in the caption;
Figure 3 draws an inherently spatial mechanism as two vertical lists of
sentences; Figure 1 combines a dataflow architecture and a time-axis trace under
one eleven-line caption.

Two cross-cutting habits: a bordered methodology box inside every data figure
(4–8), and captions that re-narrate the mechanism (792 caption words, 10% of
body text). Recommends SPLIT 1, REMOVE 1, REDESIGN 2, KEEP-MINOR 4, landing on
eight figures.

### 2.4 Where the three agree

All three independently reached the same four conclusions, which raises
confidence:

- The negative wake-cost result is the paper's strongest intellectual content
  and is currently under-weighted.
- The matched-load result is boundary evidence, not an apology.
- Repetition, not caution, is the language problem; no caveat should be deleted.
- The P1/P2 teaching sequence (Introduction ¶2 + Figure 1b) must survive intact.

---

## 3. Conflicts and decisions

| # | Conflict | Positions | Decision | Reason |
|---|---|---|---|---|
| C1 | **Size and role of the new diagnosis section** | Agent 2 proposes a short (~320-word) §3 "Why the obvious fix is not enough" that keeps diagnostic *numbers* in Evaluation. The fixed direction (brief §8) mandates a full §3 "Diagnosing the Bottleneck" with five subsections and three figures, absorbing current §4.2–§4.5. | **Fixed direction wins.** §3 is a full section; steering, wake, poll-cost and blocking experiments move there with their numbers and figures. Evaluation does not repeat them. | Agent 2's own diagnosis is that §4.2–§4.5 "are thin, because their findings were spent in Background". Moving the *shape* forward and the *numbers* back leaves the split intact. Moving the whole experiment fixes it once. |
| C2 | **Where diagnostic numbers live** | Agent 2 §5.3: numbers belong to Evaluation. Brief §8 §3: numbers belong to the diagnosis subsections. | **Numbers live in §3 with their experiment.** Background (§2) carries no experimental result beyond one motivating clause. | Single home per result; satisfies both agents' shared complaint about triple-stating. |
| C3 | **Figure 1 split** | Agent 3 Option A (split, 8 figures) vs Option B (keep combined, 7). | **Option A.** | Architecture and inversion are the two hardest ideas; removing the text-only figure pays for the split, so float count is unchanged. Matches brief §13. |
| C4 | **Figure 6 width** | Agent 3: narrow to column-width. Brief §13: "keep with minor changes; consider single-column width". | **Attempt column-width; revert to full-width if any tick label, marker, or median bar clips or if the 320k/94 µs axis labels collide.** The Figure Agent must record which was used and why in `V3_FIGURE_IMPLEMENTATION_AUDIT.md`. | Conditional, because panel (a) carries a 5-digit tick range (`320k`) that may not survive halving. Data integrity outranks layout preference. |
| C5 | **Abstract length** | Agent 1: 180–188 w. Agent 2: 190 w. Brief §15: 175–190 w. | **175–190 words, target 185.** | All three compatible. |
| C6 | **Abstract threshold denial** | Agent 2 (D3) drops "threshold" but flags it needs scientific sign-off. Brief §7.8 authorises a shorter ending. `SCIENTIFIC_GUARDRAILS.md` requires the denial to exist. | **Approved.** The abstract carries one compact boundary clause; the full three-part denial lives once, in §5.5. | The guardrail requires the denial *somewhere* and forbids the paper *implying* the claim. A shorter ending that neither states nor implies a threshold satisfies both. Recorded as a deliberate, audited relaxation. |
| C7 | **Where the core-equivalent unit is defined** | Agent 2: move to Background §2.1. Brief §8 §2: "Remove core-equivalent from this section unless naturally required." Brief §7.7: define before first use. | **CE is defined once, in one sentence, at its first numeric use in §3.3.** Abstract and Introduction use plain language ("about 2% of one CPU core over the measurement window"). §5.1 refers back and must not redefine. | Background carries no CPU results in v3, so CE is not naturally required there. §3.3 is the genuine first numeric use. This is a **cross-writer contract**: Writer A defines it, Writer B must not duplicate it. |
| C8 | **"≈91% of the uncapped throughput"** | Agent 2 ranks this its #2 priority and proposes printing it. | **Rejected as written; replaced with ≈87%.** See §8. | The 91% figure divides a wg0-byte rate by an iperf3 goodput mean — two different metrics. The like-for-like value is 87.0%. This is the single most consequential factual correction in this pass. |
| C9 | **Page budget** | Agent 2 targets 12 body pages. Brief §18 targets 13–15 pages including references. | **13–15 including references; 16 acceptable as an intermediate build.** | Brief is fixed direction. §3 gains material that §2 and §5 lose, so the net is near-flat. |
| C10 | **Retaining "wasted poll"** | The paper uses it 10 times; the harness counter is literally `@wasted`. | **Retire from narrative prose; permitted only when naming the counter or an artifact field.** | Brief §7.6. Preserves artifact traceability without a third synonym in the story. |
| C11 | **Contribution bullet 5** | Current paper lists prototype limitations as contribution 5. Agent 1 says limitations are not one of the five strongest contributions. | **Agent 1 wins.** Contribution 5 becomes the operating-boundary result; limitations stay prominent in §4.5 and §5.6. | Identifying limitations is good science, not a headline contribution. |
| C12 | **Figure 3 placement** | Currently floats to p.5, one page *before* §3.4 specifies the mechanism. | **Figure 3 moves into Design §4.3 and must float at or after its first reference.** | Both Agent 2 (§5.2) and Agent 3 flag this. Integration Agent owns float placement and must verify it in the final proof. |

### 3.1 Overruled review recommendations, recorded

- **Agent 2's short §3** — overruled by C1.
- **Agent 2's "91% of uncapped"** — overruled by C8 on evidence.
- **Agent 2's CE-in-Background** — overruled by C7.
- **Agent 3's optional "evidence-to-design strip"** (storyboard §Optional) — **not
  built.** Brief §13 forbids replacing the removed figure with another schematic,
  and the quantities it would draw are already plotted as real data in Figures 5
  and 6.

---

## 4. Final title

### Frozen

> **When Parallel Decryption Meets Ordered Delivery:
> Bounded Work Stealing for WireGuard's Receive Path**

**Short title / running head:** `Bounded Work Stealing for WireGuard's Receive Path`

**Accepted. No scientific contradiction was found.**

### Why this is preferred over the alternative

The rejected alternative was *Diagnosing WireGuard Receive-Path Bottlenecks:
From Receive Steering to Bounded Work Stealing* (the current v2 title).

| Criterion | Frozen title | Current title |
|---|---|---|
| Foregrounds the systems conflict | Yes — the conflict *is* the first clause | No — leads with the research activity ("Diagnosing") |
| Memorable | Yes — "When X Meets Y" states a tension a reader can hold | Moderate — reads as a report title |
| Identifies bounded work stealing | Yes, in the subtitle | Yes, at the end of a route description |
| Avoids claiming a universal bottleneck | Yes — no "bottleneck" noun at all | "Bottlenecks" is plural and unscoped; it survived the v2 audit only because the audit read it as investigative scope |
| Avoids claiming scheduling is the only cause | Yes — names a structural conflict, not a cause | Yes |
| Broad enough to include steering and diagnosis | Yes — "Receive Path" is the whole subsystem; the paper still contains §3 Diagnosis and the steering result | Yes, explicitly, but at the cost of spending the whole title on the route |

The frozen title is also safer than the discovery-forward alternatives Agent 1
scored: it does not declare a hidden bottleneck (which would escape the tested
single-tunnel scope), and it does not say "breaking" stalls (which would imply
both a completeness the data does not show and an ordering bypass the mechanism
does not perform).

### Mandatory rendered-layout requirement (verified)

Set naturally, the frozen title breaks over **three lines with a single-word
orphan** ("Path" alone). This was verified by building a scratch copy of
`paper/` with the new title: `acmart` `sigconf` at 10pt, XeTeX, letter paper.
Inserting `\\` after the colon does **not** fix it, because the subtitle alone
overflows one title line.

The title **must** therefore be set with explicit breaks:

```latex
\title[Bounded Work Stealing for WireGuard's Receive Path]{%
  When Parallel Decryption Meets Ordered Delivery:\\
  Bounded Work Stealing\\
  for WireGuard's Receive Path}
```

This renders as three balanced lines with no orphan and no change in page count
(15 pages before compression). Verified by render inspection at 130 dpi. Writer
A owns this change; the Integration Agent must re-verify it in the final proof
because `\title` interacts with the supervision block in `main.tex`.

---

## 5. Strongest defensible headline

### 5.1 Twenty-five words

> Parallel decryption can leave WireGuard's ordered delivery blocked behind an
> incomplete head; premature polls proved cheap; bounded work stealing raised
> saturated throughput while cutting CPU.

(25 words exactly.)

### 5.2 Fifty to seventy words

> WireGuard decrypts a peer's packets on many CPUs but releases them in arrival
> order, so a poll can reach an unfinished head and deliver nothing while
> decrypt jobs wait. We first blamed premature polls; two wake mechanisms
> removed many, yet all measured empty polls together cost about 2% of one core.
> Bounded work stealing instead raised saturated throughput 1.96% and cut total
> busy CPU 3.66%.

(65 words.)

### 5.3 One-paragraph significance statement

> Parallel pipelines often stall not where the work is done but where results
> must be released in order. WireGuard makes that concrete: per-CPU workers
> decrypt a peer's packets concurrently, while a single consumer may release
> them only from an arrival-order head, so a completed follower can sit ready
> behind a head that is still decrypting. We took the obvious explanation
> seriously — that the polls woken by those non-head completions were burning
> the missing CPU — implemented two kernel mechanisms that removed many of them,
> and then measured what they cost. The entire measured population came to about
> 2% of one core, which ruled it out as the dominant measured cost on this
> receiver and redirected the work from *when the consumer wakes* to *which
> context may service pending decrypt work*. `wg_steal` lets the blocked
> ordered-delivery context consume a bounded number of shared decrypt jobs
> without bypassing ordered release. In a randomized paired confirmation at
> saturation it raised throughput and lowered total busy CPU at the same time; at
> a matched load it activated strongly but produced no detected CPU benefit,
> which marks the boundary of what has been demonstrated and shows why internal
> mechanism counters cannot stand in for user-relevant endpoints.

### 5.4 Claim partition (binding)

**Established — state directly, in the indicative.**

| Claim | Evidence |
|---|---|
| Parallel decryption and per-peer ordered delivery can together produce the observed stall. | Source: `wg_packet_rx_poll` loop; `ABSTRACT_FACTS.md` A1–A2 |
| Premature polls were numerous but cheap on the tested receiver. | C6, C7: ≈1.14–1.36 µs each; ≈0.0219 CE aggregate |
| Bounded stealing increased saturated throughput. | C11: +1.96%, p=0.0103, 9/12 |
| Bounded stealing reduced saturated total busy CPU. | C12: −3.66%, p=0.000488, 12/12 |

**Interpretive — state with "consistent with" or equivalent.**

| Claim | Required framing |
|---|---|
| The benefit appears related to low remaining headroom on the pinned receive path. | "consistent with"; never "because"; never "when and only when" |

**Forbidden — must not appear, and must not be implied.**

- The receive core was formally proven to be the universal bottleneck.
- Scheduling alone caused the incomplete-head interval.
- Stealing always improves WireGuard.
- Saturation caused the treatment effect.
- The work is production-ready.

---

## 6. Narrative spine (source of truth for all implementation agents)

> WireGuard decrypts a peer's packets in parallel across per-CPU workers, but it
> still delivers that peer's packets through a queue that releases them in
> arrival order, so a packet that arrives later can finish decrypting before the
> ordered head and wait, ready, behind a head that is not. Receive steering does
> not remove this: adding UDP ports to the NIC hash spreads *distinct* tunnel
> flows across queues and cores and nearly doubles aggregate multi-tunnel
> throughput, but it cannot split the tested tunnel's single fixed outer flow,
> which stays on one hardware queue with one ordered-delivery consumer. Our first
> suspect was the visible symptom — receive polls scheduled before the ordered
> head can advance — and we implemented two wake-side mechanisms, `wg_supp` and
> `wg_headwake`, which together removed roughly half of them. Direct accounting
> then measured what that removed population was worth, and the answer redirected
> the project: the complete measured population of empty polls consumed only
> about 0.02 core-equivalents over the window, far too little to explain the
> limit we were chasing. That negative result moved the target from *when the
> consumer wakes* to the much longer interval during which delivery sits behind
> an incomplete head, which classified episodes put at roughly 35–94 µs on
> average — tens of times the cost of one empty poll. `wg_steal` acts inside that
> interval: it lets the blocked receive context consume a bounded number of jobs
> from the shared decrypt ring, decrypt them itself, and complete them through
> WireGuard's normal per-peer path, so ordered delivery is never bypassed and
> normal workers keep running. In the saturated confirmation this raised
> throughput while total busy CPU fell — both prespecified co-primary endpoints
> moving favourably at once. At a matched load the mechanism remained strongly
> active, pulling millions of jobs and almost eliminating classified blocking,
> yet no favourable CPU effect was detected. Read together the two campaigns
> identify an observed operating boundary for the demonstrated benefit; they do
> not prove a saturation threshold, and they are not a test of any interaction
> between load and treatment.

**Binding notes on the spine.**

- Step 4 (steering) must keep "distinct" and "the tested tunnel".
- Step 7 must keep "the complete measured population" — the scope qualifier is
  what makes "0.02 CE" honest.
- Step 9 must not attribute the 35–94 µs to any single cause and must never be
  called latency.
- Step 12 must say "no favourable CPU effect was detected", never "no effect".
- Step 13 must not use "because" for the two-regime comparison.

---

## 7. Resolved comprehension questions

### 7.1 The two NAPI contexts — RESOLVED

**Status.** Confirmed as a genuine prose gap. Figure 1a already draws both
("NIC-driver NAPI / UDP receive" and "per-peer ordered-delivery NAPI"), and the
v2 scientific audit records that they "are distinguished" — but that
distinction exists only in the graphic. `03-background-motivations.tex:70` then
writes "the tunnel's RX/NAPI poll" as though one object had already been
introduced.

**Frozen explanation (meaning, not final prose). Placement: §2.1, early, before
any use of "receive poll".**

> Two different NAPI instances run on this path, and the paper is about the
> second one. The NIC driver registers a NAPI instance that drains the hardware
> receive queue and hands packets into the networking stack; that is the context
> receive steering places on a core. WireGuard registers a *separate* NAPI
> instance for each peer, and that is the one that advances the peer's ordered
> receive queue and delivers decrypted packets upward. Ordered-head blocking and
> `wg_steal` concern only the second. They are not the same poll instance, and
> the first is never blocked by the second.

**Consequence if omitted.** A reader who fuses the two concludes that WireGuard
decryption blocks the NIC driver's poll, which is wrong, and which makes the
steering section look as though it should have solved the problem. Agent 2 rates
this the highest value-per-word fix in the review; this plan agrees.

**Owner.** Writer B (§2.1).

---

### 7.2 Why P2 cannot pass P1 — RESOLVED BY SOURCE AUDIT

**Status.** The current wording at `03-background-motivations.tex:73-75` is
circular: order is preserved "because doing so would violate the delivery order
maintained by this WireGuard receive path". The source supplies a concrete,
non-circular answer.

**Source audit performed.**

`linux-source/drivers/net/wireguard/receive.c` — `wg_packet_rx_poll()`:

```c
while ((skb = wg_prev_queue_peek(&peer->rx_queue)) != NULL &&
       (state = atomic_read_acquire(&PACKET_CB(skb)->state)) !=
               PACKET_STATE_UNCRYPTED) {
        wg_prev_queue_drop_peeked(&peer->rx_queue);
        ...
}
```

`linux-source/drivers/net/wireguard/queueing.h` — the queue primitives are
annotated by upstream itself:

```c
/* Multi producer */  bool wg_prev_queue_enqueue(struct prev_queue *, struct sk_buff *);
/* Single consumer */ struct sk_buff *wg_prev_queue_dequeue(struct prev_queue *);
/* Single consumer */ static inline struct sk_buff *wg_prev_queue_peek(struct prev_queue *);
/* Single consumer */ static inline void wg_prev_queue_drop_peeked(struct prev_queue *);
```

`wg_queue_enqueue_per_device_and_peer()` carries the upstream comment: *"We
first queue this up for the peer ingestion, but the consumer will wait for the
state to change to CRYPTED or DEAD before."*

Four facts follow, all directly from the code:

1. Packets are appended to the per-peer `prev_queue` in arrival order.
2. The queue has exactly one consumer, and `peek` returns only the front entry.
3. The loop terminates as soon as the front entry's state is `UNCRYPTED`.
4. `drop_peeked` removes only the peeked front entry; no code path inspects or
   removes any entry behind it.

So P2 is not held back by a rule that forbids overtaking — P2 is never *looked
at* while P1 is at the head and unfinished.

**Frozen wording (meaning). Placement: §2.3.**

> WireGuard's receive implementation appends each packet to its peer's queue in
> arrival order, and a single consumer removes entries only from the queue head,
> and only once that head has reached a terminal state. A completed follower is
> therefore never exposed above WireGuard before the earlier entry ahead of it
> resolves — not because overtaking is forbidden, but because nothing in this
> path ever examines a packet behind an unfinished head.

**Explicitly not claimed.**

- No general UDP ordering guarantee.
- No protocol-wide Internet ordering requirement.
- No formal external requirement.

This is a **correctness property of the evaluated WireGuard receive
implementation**, and must be described as such.

**Owner.** Writer B (§2.3).

---

### 7.3 Saturated absolute throughput — RESOLVED, WITH A CORRECTION TO THE REVIEW

This is the paper's most-requested missing number and the review's proposed
answer is wrong. Full evidence is in §8. Summary:

| Quantity | Value | Source |
|---|---|---|
| Saturated `off` mean throughput (iperf3 goodput, the primary endpoint) | **4.1650 Gb/s** | `confirm_20260716_090437.analysis.txt`, condition-mean table |
| Saturated `steal4` mean throughput | **4.2469 Gb/s** | same |
| Paired effect | +0.0818 Gb/s (+1.96%) | same, PRIMARY row |
| Relative to the 10-GbE link | **about 42% of nominal line rate** | 4.1650 / 10 |
| Matched load as a fraction of the saturated delivered rate | **about 87%** | see §8 |

**Approved sentence for §5.3:**

> In absolute terms the receiver delivered a mean of 4.17 Gb/s under `off` and
> 4.25 Gb/s under `steal4` — about 42% of the 10-GbE link, with the pinned
> receive core at 0.99 CE of softirq throughout, so the limit here is that core,
> not the wire.

**Approved sentence for §5.4:**

> The matched load of 3.80 Gb/s is about 87% of the delivered rate the same
> tunnel reaches uncapped, measured the same way from `wg0` receive bytes.

**The review's "approximately 91%" is not approved.** It is a mixed-metric
comparison and is misleading in the direction that matters — it makes the
matched load look closer to saturation than it is, which flatters the very
cross-regime argument the number exists to support.

---

### 7.4 Exploratory +4.15% versus confirmatory +1.96% — RESOLVED

**Evidence** (`data/cloudlab/single_20260715_0516.csv`, recomputed
independently for this plan; every value reproduces the committed analysis):

| Budget | Mean throughput | vs `off` |
|---:|---:|---:|
| 0 (`off`) | 4.1932 Gb/s | — |
| 1 | 4.1933 | +0.00% |
| 2 | 4.2664 | +1.74% |
| **4** | **4.3674** | **+4.15%** |
| 8 | 4.3110 | +2.81% |
| 16 | 4.2685 | +1.80% |

The exact two-sided permutation test recomputes to `2/252 = 0.0079`, matching
the paper. Budget four has the **largest observed mean of the five tested
values**, and the paper states that this is part of why it was chosen.

**Design differences between the two estimates:**

| | Sweep (§5.2) | Confirmation (§5.3) |
|---|---|---|
| Design | unpaired, between-value | randomized paired blocks |
| Sample | 5 repetitions per value | 12 blocks × 4 treatments |
| Window | 20 s | 30 s |
| Campaign | 2026-07-15 | 2026-07-16, after a controlled reset |
| Role | choose a parameter | estimate the effect |

**Frozen explanation (meaning). Placement: §5.2, in plain language.**

> The sweep and the confirmation do not disagree. The sweep's job was to pick a
> budget, and we picked the value with the largest observed throughput mean.
> Picking the winner from a small exploratory set tends to flatter whichever
> value happens to look best, because part of what made it look best is noise
> that will not repeat. The +1.96% from the later paired campaign is the effect
> estimate, because that campaign was designed and declared for exactly that
> purpose and did not choose its own winner. We report both because hiding the
> selection step would misrepresent how the budget was chosen.

**Permitted additional fact, optional:** the confirmation's CI95 for throughput,
[+0.0343, +0.1297] Gb/s, corresponds to roughly [+0.8%, +3.1%] of the `off`
mean, so the sweep's point estimate sits above the confirmed interval. State
this only as an observation. **Do not** introduce a formal winner's-curse
correction, a shrinkage estimate, or any claim that the sweep estimate is
"biased by X%".

**Owner.** Writer B (§5.2).

---

### 7.5 Gate terminology — RESOLVED

**Retired from all reader-facing prose:** "Gate A", "Gate B".

**Replacements:** *saturated confirmation* (or *saturated campaign*) and
*matched-load confirmation* (or *matched-load campaign*). Both names are already
used in the current §4.1 and need no glossary.

**Permitted survivals:**

- Scripts, filenames, evidence paths, analyzer output, and `docs/paper/*`
  audit documents — unchanged.
- At most **one** parenthetical per campaign, in §5.1 only, for artifact
  traceability, of the form: *(the artifact set labels these campaigns
  `gate A` and `gate B`)*. This parenthetical is optional; if the Integration
  Agent finds it adds nothing, drop it.

**Hard constraint:** the word "gate" must not appear in the sense of *validity
check* within two sentences of a campaign name. Where both are needed, use
"validity check" for the check. The current §4.8 failure mode — "The matched-load
confirmation (Gate B)… All validity gates passed" three sentences later — must
not recur.

**Owner.** Writer B; Integration Agent verifies with a full-text search of the
final PDF.

---

### 7.6 Poll terminology — RESOLVED

**Frozen definitions.**

| Term | Definition | Nature |
|---|---|---|
| **premature poll** | A receive poll scheduled before the ordered head can advance. | Conceptual — the thing the wake mechanisms target |
| **empty poll** | A measured poll invocation that returns zero delivered packets. | Operational — the thing the probe counts |

**The relationship must be stated once, where the measurement is introduced
(§3.3):** empty polls are the measured subset used for the direct cost
accounting, and they are a **superset** of premature polls, because a poll that
finds an *empty queue* also returns zero. Verified against the harness: the BPF
program in `scripts/cloudlab/measure_cost_accounting.sh` accumulates
`@wasted`/`@wasted_ns` on `retval == 0` of `wg_packet_rx_poll` — a
return-value test, not a head-state test.

This matters scientifically and in the right direction: because the measured
population is a superset, ≈0.02 CE is an **upper bound** on the premature-poll
cost, which makes the negative result stronger, not weaker. Say so, once.

**"Wasted poll"** is retired from narrative prose per C10. It may appear only
when naming the counter or an artifact field.

**Owner.** Writer A (§3.3 narrative), Writer B (§5.1 metrics glossary if needed).

---

### 7.7 Core-equivalent — RESOLVED

**Frozen first-use definition, at the first numeric use, in §3.3:**

> One core-equivalent (CE) is the amount of CPU time one fully busy core
> produces over the measurement window; 4 CE means four saturated cores, or the
> same total spread across more.

**In the abstract**, use plain language instead: *"about 2% of one CPU core over
the measurement window"*. The abstract must contain no unexplained acronym.

**In the Introduction**, prefer plain language as well; the Introduction's
quantitative load is +1.96% / −3.66%, which needs no unit.

**Later quantitative reporting keeps CE** (−0.1757 CE, −0.047 CE,
CI95 [−0.245, +0.134] CE, 0.99 CE softirq).

**Both current definitions are deleted:** the standalone §2.6 subsection and the
near-verbatim duplicate in §4.1 "Metrics". Exactly one definition survives.

**Cross-writer contract.** Writer A writes the definition in §3.3. Writer B must
*not* define CE in §5.1 and must instead write "we report CPU cost in
core-equivalents (§3.3)". The Integration Agent verifies exactly one definition
exists.

---

### 7.8 Threshold denial in the abstract — RESOLVED

**Current ending** (32 words, five abstract nouns, three denials):

> "Their cross-regime pattern is consistent with a detectable payoff as the
> pinned receive path approaches its processing limit, but it establishes
> neither a threshold, a causal saturation effect, nor a formal interaction."

**Frozen replacement (meaning, ≈22 words):**

> The two results fit a simple reading — stealing pays off when the receive core
> has little room left — but the campaigns differ in more than load, so we did
> not test that.

**Why this is safe.** It states the interpretation, states the confound, and
states that the test was not performed. It therefore implies no threshold, no
causal saturation effect, and no formal interaction. The complete three-part
qualification is retained verbatim in substance in §5.5, which is its assigned
home.

**Verification requirement.** The Integration Agent must confirm that the final
abstract contains no sentence that a reader could read as asserting a threshold,
a causal saturation effect, or an interaction, and must record that check in the
integration audit.

---

## 8. Saturated absolute-throughput evidence

This section exists because the review's proposed number is wrong and the
correction is load-bearing for §5.4 and §5.5.

### 8.1 Sources

| Path | Role |
|---|---|
| `data/cloudlab/confirm_20260716_090437.analysis.txt` | Committed analyzer output; condition-mean table and PRIMARY rows |
| `data/cloudlab/confirm_20260716_090437.csv` | 48 rows = 12 blocks × 4 treatments |
| `data/cloudlab/fixedload_cpu_20260718_024625.csv` | 32 rows = 8 blocks × 4 treatments |
| `scripts/cloudlab/measure_confirm.sh` | Defines `gbps` and `rx_window_gbps` |
| `scripts/cloudlab/measure_fixedload.sh` | Defines `load_window_gbps` |

Raw commit `fc9fd60`, analysis commit `87fb8d4` (saturated); raw commit
`63b125a`, analysis commit `f50dd08` (matched load).

### 8.2 Exact values

Recomputed from the committed CSV for this plan; the throughput and CPU means
reproduce the committed analyzer output to four decimal places.

**Saturated campaign** (12 blocks, 30-s windows, `diag=0`):

| Condition | iperf3 goodput (`gbps`) | `wg0` rx-window rate (`rx_window_gbps`) | softirq CE | total busy CE |
|---|---:|---:|---:|---:|
| `off` | 4.1650 | 4.3716 | 0.9941 | 4.7973 |
| `both` | 4.1598 | 4.3659 | 0.9923 | 4.7677 |
| `steal4` | 4.2469 | 4.4573 | 0.9902 | 4.6216 |
| `bsteal4` | 4.2284 | 4.4374 | 0.9904 | 4.6143 |

**Matched-load campaign** (8 blocks, 60-s windows, `diag=1`):

| Quantity | Value |
|---|---:|
| `load_window_gbps` mean (the controlled quantity) | 3.8017 Gb/s (range 3.8012–3.8027) |
| `load_iperf_gbps` mean (**not** controlled) | 3.1437 Gb/s (range 2.5555–3.5782) |

### 8.3 The metric trap

`measure_confirm.sh` states plainly that *"iperf sum_received over its own 30 s
test remains the primary throughput"* and that the `wg0` rate is recorded
alongside it. `measure_fixedload.sh` controls and reports **only** the `wg0`
rate. Both harnesses compute the `wg0` rate identically:
`delta(wg0 rx_bytes) * 8 / (T1 − T0) / 1e9`, read at the exact CPU-snapshot
timestamps, counting inner plaintext bytes delivered post-decryption.

So the two campaigns report throughput in **two different units**:

- saturated primary endpoint = iperf3 goodput = 4.1650 Gb/s;
- matched-load controlled quantity = `wg0` byte rate = 3.8017 Gb/s.

Dividing 3.8017 by 4.1650 gives 91.3% — which is the review's number — but that
divides a `wg0` byte rate by an iperf3 goodput mean. The matched campaign's own
iperf3 goodput averaged 3.1437 Gb/s and varied from 2.56 to 3.58, precisely
because it was not the controlled quantity; it cannot be used either.

### 8.4 The correct comparison

Use the `wg0` rate on **both** sides, since it is defined and computed
identically in both harnesses:

```
3.8017 / 4.3716 = 0.8697  ->  about 87%
```

**Rounding decision.** Report the operating point as **"about 87%"**. Do not
print a decimal place: the two campaigns differ in window length (60 s vs 30 s)
and in diagnostic instrumentation (`diag=1` vs `diag=0`), so a figure like
"86.97%" would imply a precision the comparison does not carry.

**Absolute throughput rounding.** Print **4.17 Gb/s** and **4.25 Gb/s** (two
decimals). The underlying means are 4.1650 and 4.2469; two decimals preserve the
+0.08 Gb/s difference and match the paper's existing precision for
`+0.0818 Gb/s`.

### 8.5 Corroboration

The paired `steal4 − off` difference on the `wg0` rate is +0.0857 Gb/s
(**+1.96%**, favourable in 9/12 blocks) — the same relative effect and the same
favourable-block count as the declared iperf3 primary endpoint (+0.0818 Gb/s,
+1.96%, 9/12). The choice of metric therefore does not change the reported
effect; it changes only the operating-point ratio. This should be stated in
`V3_TECHNICAL_PROSE_AUDIT.md` but does **not** need to appear in the paper.

### 8.6 Approved sentences and required qualification

Approved for §5.3 and §5.4 as written in §7.3 above. The `wg0`-versus-goodput
basis must be named in §5.4 ("measured the same way from `wg0` receive bytes"),
because it is the only thing that makes the ratio legitimate.

**Endpoint status.** `rx_window_gbps` was **not** a declared endpoint of the
saturated campaign. Using it for a descriptive operating-point ratio does not
change the endpoint hierarchy, and the paper must not present it as an
alternative result. The Integration Agent must confirm that the declared
co-primary endpoints in §5.3 and Table 3 remain iperf3 goodput and total busy CPU.

---

## 9. Exploratory-versus-confirmatory explanation

Frozen in §7.4. Restated here as the one-line rule for all agents:

> The sweep chose the parameter. The confirmation measured the effect. The
> selected value looks larger partly because it was selected.

Forbidden: any claim that the sweep was "wrong", that +4.15% was "an error",
that the difference has been formally corrected, or that either value
invalidates the other.

---

## 10. Approved claim-strength table

Default voice is the **Approved wording** column. The **Ceiling** column is the
maximum defensible statement, not the default.

| Topic | Approved wording | Required qualification | Ceiling | Forbidden |
|---|---|---|---|---|
| Receive steering | Port-aware receive steering removes the tested multi-tunnel placement bottleneck but leaves one fixed outer flow unsplit. | "tested"; eight-tunnel topology | Adding UDP ports to the hash spread the tested eight tunnels from one hot core across roughly eight and raised aggregate throughput from about 4.1 to 8.99 Gb/s. | Steering solves WireGuard scaling; port-aware hashing universally doubles throughput. |
| Single-tunnel limitation | We uncover a tested single-tunnel receive limitation that aggregate multi-tunnel scaling can hide. | "tested"; one outer five-tuple; one hashing configuration | One fixed five-tuple maps to one hardware RX queue, its per-peer queue has one NAPI consumer, and saturated softirq occupancy stays near 0.99 CE. | Every WireGuard tunnel is limited to one CPU; this is *the* WireGuard bottleneck. |
| Execution-order inversion | We expose the progress conflict created when parallel decrypt completion diverges from the order the single delivery consumer enforces. | Holding the follower is correct, not a bug | Source inspection establishes that the consumer only ever peeks and removes the head, and stops on an `UNCRYPTED` head, while ring work may remain. | We first discovered execution-order inversion; scheduling is proven to be the sole cause. |
| Wake mechanisms | We design and validate two composable wake-side mechanisms that roughly halve the premature-poll fraction in the tested peer sweep. | Descriptive mechanism validation only | 27% → 13–15%; the removed share rises monotonically across the five tested decrypt-delay doses. | The wake changes improve throughput or latency; lost wakeups are formally eliminated; they are production-safe. |
| Empty-poll cost | Direct accounting rules out premature polling as the dominant measured CPU cost on this receiver. | "measured"; "on this receiver"; probe-inclusive upper bound; measured population is a superset | The entire measured empty-poll population occupies about 0.0219 CE over the selected 30-s window. | Premature polls never matter; the wake fixes are redundant; any workload can recover 0.02 CE. |
| Incomplete-head intervals | The rejected poll-cost hypothesis redirects the investigation to intervals tens of times longer than an empty poll. | Descriptive classifier; **not latency**; not causally decomposed | Classified episodes average about 35–94 µs in the tested rerun, with at most about 1% above 1 ms. | These are packet latency; the time is all worker queueing; every interval contains the blocked head's own job. |
| `wg_steal` design | We design and integrate bounded receive-side work stealing so the blocked delivery context can service the shared decrypt ring without relaxing ordered release. | per-pass bound; device-wide ring; workers continue | The current NAPI/softirq CPU consumes up to four available jobs per pass with the same locked ring primitive as a worker, decrypts synchronously, reuses normal completion, and never removes an entry from the ordered queue. | Four workers; four jobs per poll; the stolen job is the blocked head; ordering is bypassed; a general-purpose scheduler. |
| Saturated throughput | At saturation, bounded stealing raises the tested single-tunnel throughput ceiling by 1.96%. | 12 paired blocks; uncapped saturated single tunnel | +0.0818 Gb/s (+1.96%), CI95 [+0.0343, +0.1297] Gb/s, exact p=0.0103, favourable 9/12; 4.17 → 4.25 Gb/s absolute. | Improves throughput at all loads or all deployments; the exploratory +4.15% is the effect. |
| Saturated CPU | At the same operating point, bounded stealing reduces total busy CPU by 3.66%. | co-primary; same campaign | −0.1757 CE (−3.66%), CI95 [−0.2038, −0.1459] CE, exact p=0.000488, favourable 12/12. | CPU universally falls 3.66%; the reduction proves a particular internal pathway. |
| Combined saturated meaning | At saturation, `wg_steal` increases delivered throughput and lowers total busy CPU at the same time. | both prespecified co-primary; efficiency secondary | Both co-primaries move favourably; secondary derived efficiency +5.83%, 12/12. | Universally faster and more efficient; efficiency is a third primary endpoint. |
| Matched-load result | At an exactly matched load near 3.8 Gb/s, the experiment does not detect the CPU payoff seen at saturation. | non-detection, never equivalence | −0.047 CE (−1.17%), CI95 [−0.245, +0.134] CE, exact p=0.6562, favourable 3/8; the interval spans benefit and cost. | No effect exists; the treatments are equivalent; the null is proved; the mechanism failed. |
| Mechanism activation | The matched-load campaign demonstrates strong internal activation even though no favourable aggregate-CPU effect is detected. | descriptive counters, not endpoints | `steal4` pulls about 2.32 M jobs per window and lowers the mean classified blocked-head count by about 98.7%. | A 98.7% latency reduction; proof of user-visible benefit; blocked time eliminated. |
| Operating point | The matched load is about 87% of the delivered rate the same tunnel reaches uncapped, measured the same way. | same `wg0` metric on both sides; campaigns differ in window length and instrumentation | 3.8017 / 4.3716 = 87.0%. | "about 91%"; any comparison of the `wg0` rate against iperf3 goodput. |
| Cross-regime reading | The pattern is consistent with a detectable payoff as the pinned receive path approaches its processing limit. | "consistent with"; list the confounds once | Saturated ≈0.99 softirq CE with both effects detected; matched load ≈0.81–0.86 softirq CE with no favourable CPU effect detected. | Saturation causes the benefit; a threshold exists; benefit only at saturation; a proven interaction. |
| Novelty | The paper contributes a WireGuard-specific cooperative mechanism in which a blocked ordered-delivery context services an existing shared decrypt ring. | relative to cited work only | Distinct from the closest cited work in execution context, queue structure, purpose, and preserved ordering path. | First-ever work stealing in Linux networking; first discovery of the inversion. |
| Production relevance | The prototype identifies concrete requirements for a production design. | research prototype | Source-level reasoning supports exclusive ownership and order preservation; no relevant failure appeared in the tested campaigns and soaks. | Production-safe; formally verified; deployment-ready. |

---

## 11. Final section structure

Seven sections. Frozen.

| § | Title | Subsections | Figures | Tables | Target words |
|---|---|---|---|---|---|
| — | Abstract | — | — | — | 175–190 |
| 1 | Introduction | (no subsections) + contribution list | — | — | 600 |
| 2 | WireGuard Receive Architecture | 2.1 Two receive contexts · 2.2 Shared decryption and ordered delivery · 2.3 Execution-order inversion | 1, 2 | — | 650 |
| 3 | Diagnosing the Bottleneck | 3.1 Receive steering: what it solves and what it leaves · 3.2 First hypothesis: premature polls · 3.3 Direct accounting rules out empty polls · 3.4 Longer incomplete-head intervals · 3.5 Design implication | 4, 5, 6 | — | 1,000 |
| 4 | Design and Implementation | 4.1 Stall detection and execution model · 4.2 Wake-side mechanisms · 4.3 Bounded work stealing · 4.4 Ownership and order preservation · 4.5 Budget and design trade-offs | 3 | 1 | 1,150 |
| 5 | Evaluation | 5.1 Experimental setup and methodology · 5.2 Selecting the steal budget · 5.3 Saturated confirmation · 5.4 Matched-load confirmation · 5.5 Interpreting the two operating points · 5.6 Scope and remaining validation | 7, 8 | 2, 3 | 1,550 |
| 6 | Related Work | four paragraphs | — | — | 320 |
| 7 | Conclusion | five beats | — | — | 220 |

Target body total ≈ 5,500 words + ~500 caption words, down from ~7,950 + 792.

### Per-section content contracts

**§1 Introduction.** Required: the parallel-decryption/ordered-delivery conflict;
the steering boundary; the first wake-side hypothesis; that the mechanisms
worked but the removed work was cheap; the pivot; bounded stealing; the
simultaneous saturated throughput and CPU result; the matched-load boundary; the
contribution list. Excluded: memory-ordering semantics; the statistical
procedure; the full limitation set; more than four headline numbers.

**§2 Architecture.** Must define NAPI, softirq, ordered head, and outer
five-tuple, all plainly. Must contain the two-NAPI explanation (§7.1) and the
P1-cannot-be-passed explanation (§7.2). Must **not** contain experimental results
beyond one motivating clause, and must **not** define core-equivalent.

**§3 Diagnosis.** New section; the paper's own investigative work. Carries
steering (Figure 4), the wake mechanisms at a high level and their observed
reduction, the direct cost accounting (≈1.14–1.36 µs per measured empty poll,
≈0.02 CE aggregate, no detected wake-side performance benefit) with Figure 5, the
incomplete-head intervals (≈35–94 µs, descriptive classifier, not latency) with
Figure 6, and the design implication that the intervention should *service*
pending work rather than merely suppress scheduling. Defines CE at first numeric
use.

**§4 Design.** Merges the current execution-model and stall-detection material.
Explains the NAPI `MISSED` flag **before** either wake mechanism uses it.
Specifies `wg_steal` and places Figure 3 at or after its first reference.
Condenses instrumentation detail not needed to understand the mechanism. Retains
the full ownership and ordering argument.

**§5 Evaluation.** Explains paired blocks in plain English before naming the
formal tests. Prints the absolute saturated means (§7.3). Reconciles +4.15% with
+1.96% (§7.4). Must **not** re-run the diagnostic experiments already presented
in §3.

**§6 Related Work.** Condense by 20–30%. Keep the four comparisons: WireGuard
receive processing (including Mounah et al.), receive steering / XDP, ordered
parallel processing / `padata`, classic work stealing / Cilk. Remove the
restatement of the paper's own steering result and the repeated "unlike our
work" framing.

**§7 Conclusion.** Five beats: the hidden execution-order stall; the first
hypothesis rejected by direct measurement; the mechanism; the saturated benefit
and matched-load boundary; the production-oriented next step.

---

## 12. Complete section-value matrix

Every current subsection. Verdicts: KEEP / REWRITE / CONDENSE / MOVE / MERGE /
REMOVE.

| Current unit | Verdict | Destination in v3 | Rationale | Value added by the retained version |
|---|---|---|---|---|
| Abstract | **REWRITE** | Abstract | Ends on three exclusions; five unglossed terms; "the wake mechanisms" has no antecedent | Interpretation |
| §1 Introduction ¶1–¶6 | **REWRITE** | §1 | Structure right, density wrong; ten beats in three paragraphs | Concept + result |
| §1 contribution bullets | **REWRITE** | §1 | Bullets describe section contents; bullet 4 uses an undefined term; bullet 5 lists limitations | Result |
| §2.1 WireGuard Receive Processing | **REWRITE + MERGE** | §2.1, §2.2 | Reorganised around the two NAPI contexts and the two queue structures; absorbs §2.2 and the two-NAPI sentence | Concept + mechanism |
| §2.2 Parallel Decryption and Ordered Delivery | **MERGE into §2.1/§2.2** | §2.2 | One idea currently split across two headings; closing sentence is circular (fixed by §7.2) | Mechanism |
| §2.3 Execution-Order Inversion | **KEEP** (light rewrite) | §2.3 | Clearest subsection in the paper; becomes the single home for the "we do not decompose the interval" caveat | Concept |
| §2.4 Receive Steering | **MOVE + CONDENSE** | §3.1 | It is a result, not background; merges with current §4.2 so the steering result is told once | Result |
| §2.5 From Premature Wakes to Pending Decrypt Work | **MOVE + REWRITE** | §3.2–§3.5 | A results section wearing a background heading; becomes the spine of the new §3 | Result + interpretation |
| §2.6 Measuring Receive-Side CPU | **MOVE** | one sentence in §3.3 | Defines the paper's primary unit *after* eight uses and is duplicated in §4.1 | Concept |
| §3.1 Receive-Path Execution Model | **MERGE + CONDENSE** | §4.1 | ¶1–¶2 restate §2; ¶3 announces itself as a restatement and is the paper's longest sentence | Mechanism |
| §3.1 ¶3 (restatement paragraph) | **REMOVE** | — | Fourth statement of the same content; 48 words | — |
| §3.2 Detecting an Ordered-Head Stall | **MERGE + CONDENSE** | §4.1 | ¶1's empty-queue/`UNCRYPTED` distinction is necessary; ¶2 is an instrumentation inventory naming counters used nowhere | Mechanism |
| §3.3 Wake-Side Mechanisms | **REWRITE** | §4.2 | The hardest passage in the paper; `MISSED` is used a page before it is introduced and never explained as a concept | Mechanism |
| §3.4 Bounded Receive-Side Work Stealing | **KEEP** (rewrite for clarity) | §4.3 | The headline mechanism; best-written Design subsection; drop the sentence duplicated in Figure 3's caption | Mechanism |
| §3.5 Ownership and Ordering Preservation | **KEEP** (rewrite for clarity) | §4.4 | Protected correctness argument; only wording changes permitted | Mechanism + necessary limitation |
| §3.6 Selecting and Bounding the Steal Budget | **CONDENSE + partial MERGE** | §4.5 | The *k* bound is stated three times within two pages and the paragraph order rewrites itself; state pass and poll level together, once | Mechanism + limitation |
| §3.7 Implementation Limitations | **CONDENSE + partial MERGE** | §4.5 | Three real limitations kept; the cross-regime opening is deleted (it precedes both campaigns and is the third of six statements) | Necessary limitation |
| §3.7 ¶1 first three sentences | **REMOVE** | — | Cross-regime claim stated before any evidence; §5.5 owns it | — |
| §4.1 Experimental Setup and Methodology | **REWRITE + resequence** | §5.1 | Largest subsection; apparatus before the reader knows which comparisons matter; contains four dangling terms; CE duplicate deleted | Concept + necessary limitation |
| §4.2 Receive Steering | **MOVE + MERGE** | §3.1 | Merges with §2.4 so the result appears once, with its numbers | Result |
| §4.3 Wake-Side Mechanism Validation | **MOVE + MERGE** | §3.2 | Merges with §4.4: "did the changes remove the polls?" and "were the polls expensive?" are halves of one argument | Result |
| §4.4 Why Premature Polls Are Too Cheap | **MOVE + MERGE** | §3.3 | The paper's most important negative result; keep verbatim in substance, move to where it drives the design | Result |
| §4.5 Characterizing Ordered-Head Blocking | **MOVE** (light condense) | §3.4 | Motivates `wg_steal`; belongs before Design, not after it | Result |
| §4.6 Selecting the Steal Budget | **KEEP + CONDENSE** | §5.2 | Exploratory selection must stay separate from confirmation; add the +4.15%/+1.96% reconciliation | Result + necessary limitation |
| §4.7 Saturated Paired Confirmation | **KEEP + rewrite** | §5.3 | Primary positive result; add the absolute means; replace "resolution floor"; retire "Gate A" | Result |
| §4.8 Matched-Load CPU Confirmation | **KEEP + rewrite** | §5.4 | Primary non-detection; open with *why* matched load exists; add the ≈87% operating point; compress the artifact manifest | Result + interpretation |
| §4.9 Cross-Regime Interpretation | **REWRITE** | §5.5 | Becomes the single home for the cross-regime claim and all three denials; should get slightly longer | Interpretation |
| §4.10 Limitations and Threats to Validity | **KEEP + consolidate** | §5.6 | Densest protected content in the paper; remove only the sentence §5.5 owns and the half duplicated in Figure 7's caption | Necessary limitation |
| §5 Related Work | **CONDENSE** | §6 | Cut ~20–30%; the steering paragraph restates the paper's own result for the fourth time | Necessary prior-work comparison |
| §6 Conclusion | **REWRITE** | §7 | Restates the abstract beat for beat and ends on a limitation | Interpretation |

**Totals:** KEEP 5, KEEP+rewrite/condense 4, REWRITE 7, CONDENSE 3, MOVE 6,
MERGE 5, REMOVE 2 paragraphs. No whole section is removed; every retained
subsection adds at least one of the seven required kinds of value.

### Paragraph-level removals (exhaustive)

| Location | What | Why |
|---|---|---|
| `04-contributions.tex:34-39` | §3.1 ¶3, "This is the execution-order inversion of Section 2.3, seen from the implementation side…" | Self-declared restatement; fourth statement; 48-word sentence |
| `04-contributions.tex:186-189` | §3.7 ¶1, first three sentences | Cross-regime interpretation stated before either campaign exists |
| `05-evaluation.tex:385-387` | §4.10 Replication, final sentence | Restates §4.9's own conclusion one page later |
| Figure 7 caption, final sentence | The replication caveat | Verbatim duplicate of §4.10 Replication; keep the body version |

---

## 13. Final contribution list

Five items. For each: approved wording, required qualification, forbidden
stronger wording.

**1. Mechanism-level diagnosis.**

> *Approved:* We uncover how parallel decryption and per-peer ordered delivery
> can leave the tested single-tunnel receive path unable to advance while
> decrypt work remains available in a shared ring.
>
> *Required qualification:* "tested"; the tested outer-flow hashing
> configuration; holding the ready follower is correct behaviour.
>
> *Forbidden:* the fundamental WireGuard bottleneck; first discovery of
> execution-order inversion; every tunnel is limited to one CPU.

**2. Measurement that rejects the first explanation.**

> *Approved:* We implement two wake-side mechanisms, show that they remove the
> polls they target, and then show by direct CPU accounting that those polls are
> far too cheap to explain the limit — which is what redirected the work.
>
> *Required qualification:* "on the tested receiver"; probe-inclusive upper
> bound; the measured population is a superset of the conceptual one.
>
> *Forbidden:* the wake mechanisms failed or are redundant; premature polling
> never matters; any workload can recover 0.02 CE.

**3. New receive-path mechanism.**

> *Approved:* We design and integrate bounded work stealing into WireGuard's
> receive path, letting the blocked ordered-delivery context service shared
> decrypt work without bypassing ordered completion.
>
> *Required qualification:* per-pass bound; the ring is device-wide so a stolen
> job need not belong to the blocked peer; normal workers continue; research
> prototype.
>
> *Forbidden:* four workers or four cores; four jobs per complete poll; the
> stolen job is the blocked head; ordering is bypassed; production-ready.

**4. Saturated experimental result.**

> *Approved:* In a randomized paired confirmation, the mechanism increases
> throughput by 1.96% and reduces total busy CPU by 3.66% at the same time —
> both prespecified co-primary endpoints.
>
> *Required qualification:* uncapped saturated single-tunnel regime; 12 paired
> blocks; one platform, kernel, NIC family and budget; efficiency is secondary
> and derived.
>
> *Forbidden:* improves throughput at all loads; universally more efficient;
> efficiency is a third primary endpoint; the exploratory +4.15% is the effect.

**5. Operating-boundary evidence.**

> *Approved:* A matched-load confirmation shows strong mechanism activation but
> no detected favourable CPU effect, separating internal activity from measured
> system benefit and bounding what has been demonstrated.
>
> *Required qualification:* non-detection, not equivalence; the CI spans benefit
> and cost; counters are descriptive; the two campaigns differ in more than load.
>
> *Forbidden:* no effect exists; the treatments are equivalent; benefit exists
> only at saturation; a saturation threshold or interaction was established.

---

## 14. Final figure inventory

Eight figures. Frozen.

| # | Figure | Decision | Section | Width | Five-second takeaway |
|---|---|---|---|---|---|
| 1 | Receive architecture | **SPLIT** from current Fig 1a | §2.1 | full, or large single-column only if readable at print size | Packets enter a shared parallel decrypt path but leave through a per-peer ordered path. |
| 2 | Execution-order inversion | **SPLIT** from current Fig 1b | §2.3 | full | Parallel completion order can conflict with ordered delivery. |
| — | Investigation flowchart | **REMOVE** | — | — | — |
| 3 | Stock versus bounded stealing | **REDESIGN** as a system-object diagram | §4.3 | full, two panels of identical geometry | When the head is stuck, the same NAPI CPU decrypts up to *k* pending ring jobs itself, then rechecks — order never changes. |
| 4 | Receive steering | **KEEP-MINOR** | §3.1 | full (column also viable) | The default hash pins eight tunnels on one hot core; port-aware spreads them across eight and doubles throughput. |
| 5 | Wake response and cost | **REDESIGN layout** | §3.3 | full, 2-row grid | The wake changes cut premature polls sharply, but the entire population costs about two hundredths of a core. |
| 6 | Incomplete-head blocking | **KEEP-MINOR** | §3.4 | column-width if it survives the clipping test (C4), else full | Blocked-head episodes last tens of microseconds — tens of times the cost of an empty poll. |
| 7 | Saturated confirmation | **KEEP-MINOR** | §5.3 | full | Across 12 blocks, throughput goes up and busy CPU goes down; both bands clear zero. |
| 8 | Matched-load confirmation | **KEEP-MINOR** | §5.4 | full | Load is matched to a hair, and the CPU-difference band straddles zero. |

### Per-figure requirements

**Figure 1 — architecture.** Required objects: NIC; hardware RX queue;
NIC-driver NAPI; UDP/WireGuard enqueue; device-wide decrypt ring; normal
workers; per-peer ordered queue; WireGuard ordered-delivery NAPI; network stack.
Remove the free-floating box "A scheduled worker takes the next available ring
job…" (→ caption). Reduce "the same packet is published to both" to a short fork
label. Both NAPI boxes must remain distinctly labelled — the figure is the
visual half of the §7.1 fix.

**Figure 2 — inversion.** Required lanes: arrival, decryption,
ordered-delivery poll, delivery. Required events: P1 arrives; P2 arrives; P2
completes first; poll finds P1 incomplete; zero packets delivered; P1 completes;
P1 then P2 deliver. Schematic durations only; no numeric axis. Keep the
annotation "decrypt work may still be pending" on the blocked interval — it is
the hook into Figure 3.

**Figure 3 — mechanism.** Must be a system diagram, not prose boxes. Shared
geometry in both panels: per-peer ordered queue with an incomplete head and a
ready follower; device-wide ring drawn as pending job tokens; one NAPI/RX CPU
box; dimmed worker lane present in **both** panels. Stock panel: the poll
returns with 0 delivered, tokens remain. Stealing panel: one pull arrow taking
exactly *k* tokens under a bracket labelled "≤ k jobs/pass"; a synchronous
decrypt step; completion through the same arrow shape the workers use; a recheck
arrow; delivery only if the head is terminal. The geometry alone must establish
one NAPI CPU, at most *k* jobs per pass, and ordered delivery preserved. Replace
the invariant sentence-strip with three short labels: "one NAPI CPU · ≤ k
jobs/pass · order preserved".

**Figure 4 — steering.** Remove the bordered methodology box and the redundant
on-bar scatter markers plus their marker legend (the x-axis already names the two
bars). Keep the throughput panel, the per-core occupancy panel, the direct
in-plot labels, and the rank-truncation note — in the caption.

**Figure 5 — wake.** Relayout: full-width (a) dose response on top; (b) per-poll
cost and (c) aggregate cost side by side beneath. Remove the large bordered
methodology box. Every one of the five repetitions per cell must remain visible.
Keep the missing connector between the two categorical cost cells — it is a
deliberate, audited choice recorded in `V2_COST_PROVENANCE_AUDIT.md`.

**Figure 6 — blocking.** Remove the bordered explanatory box. Keep both panels
(units differ), all three repetitions per delay, and the median bars. Width per
C4.

**Figure 7 — saturated.** Remove the in-figure explanatory box. Keep all 12
paired blocks, the mean line, the CI band, filled/open favourable coding, and
equal visual weight for both co-primary panels. Detailed statistics belong in
Table 3.

**Figure 8 — matched load.** Remove the in-figure explanatory box. Consider a
narrower validity panel (a) and a wider CPU-difference panel (b). The CI crossing
zero must be unmistakable.

### General figure rules (house style)

1. No figure may consist mainly of prose inside boxes.
2. No bordered methodology strip inside any figure.
3. Visible gutters between panels; gutter ≥ the widest y-tick label.
4. No text crossing a connector.
5. Concept figures use actual packets, queues, workers, ring jobs, and timing
   lanes.
6. Quantitative figures retain **every** observation. No point may be dropped,
   summarised away, or hidden behind another.
7. One shared legend per figure, above the panel row.
8. Redundant encoding (shape + fill + colour); direct in-plot labels.
9. One leading-zero convention throughout ticks *and* annotations.
10. True minus sign (−), not a hyphen, in annotations and tick labels.
11. Panel titles as `(a) Sentence case`.
12. Units once, on the axis.
13. Vector output, embedded fonts, grayscale-readable, build assertions
    preserved.

---

## 15. Caption targets

| Figure | Target words |
|---|---|
| 1 Architecture | 45–70 |
| 2 Inversion | 40–60 |
| 3 Mechanism | 60–85 |
| 4 Steering | 50–75 |
| 5 Wake | 70–100 |
| 6 Blocking | 50–75 |
| 7 Saturated | 60–85 |
| 8 Matched load | 60–85 |

**Total target: 450–550 words**, down from ≈792. Midpoints sum to ≈535.

Every caption must contain: the takeaway; the panel (or lane) mapping; at most
one necessary qualification. No caption may repeat a complete body paragraph. A
caption may exceed its target only for a stated scientific reason, recorded in
`V3_FIGURE_IMPLEMENTATION_AUDIT.md`.

**Caption/body duplication rule.** For each caveat and each figure, pick **one**
home — the in-figure note is gone, so the choice is caption or body. The five
known verbatim or near-verbatim duplications must all be resolved:

| Duplication | Resolution |
|---|---|
| Fig 3 caption "changes which context executes decryption…" ≡ §3.4 closing sentence | Keep in body (§4.3); drop from caption |
| Fig 7 caption replication caveat ≡ §4.10 Replication | Keep in body (§5.6); drop from caption |
| Fig 5 caption "consistent with the absence of a clear payoff…" ≈ §4.4 | Keep in body (§3.3); drop from caption |
| Fig 1 caption "do not decompose this interval…" ≈ §2.3 | Keep in body (§2.3); drop from caption |
| Fig 8 caption "spans both a moderate saving and a small cost…" ≈ §4.8 | Keep in **caption** (it is what stops a reader over-reading the plot); compress the body statement |

---

## 16. Language and terminology rules

### Target voice

Strong B2/C1 technical English: direct, natural, confident, explanatory,
scientifically precise. Consistent research-paper "we". No first-person
singular. Most narrative sentences carry one primary idea.

### Preferred paragraph rhythm

> question or observation → concrete experiment or implementation → result →
> consequence

**Avoid:** result → caveat → non-claim → second caveat → third caveat. Agent 2
counted nine instances of that template and observed that by §4.5 a reader
begins skipping the last sentence of every paragraph — which is exactly where
the paper puts its most careful thinking.

**Keep:** the "We first isolate… / We next test whether… / Direct accounting
then tests whether…" subsection openers. They are the paper's clearest
structural signal.

### Difficult phrases to replace

| Replace | With |
|---|---|
| descriptive mechanism evidence | these counters show what the mechanism did; we do not test them |
| cross-regime pattern | the two campaigns together |
| treatment-by-saturation interaction | a test of load against treatment |
| load-comparable aggregate | windows carrying comparable load |
| source-level safety argument | this argument comes from reading the code, not from a proof |
| per-cell provenance | the rule we fixed in advance for which window each cell uses |
| endpoint hierarchy | which numbers we decided in advance would count as the result |
| inferential endpoint | a result we test statistically |
| resolution floor | the smallest p value 12 paired blocks can produce |
| service ceiling / throughput ceiling / uncapped ceiling / headroom | **processing limit** (one name only) |
| cold window | a window recorded before the receiver reached steady state |
| spread-guaranteed rerun | the rerun in which every delay setting got three separate repetitions |
| weakens the budget's relationship to CPU time | the budget no longer bounds CPU time in softirq |
| raw-result identity | (move to artifact appendix) |
| the five-file implementation overlay | (drop the file count; keep the per-run source version) |
| the earlier timer-based trigger | (drop from §5.1; note in the artifact appendix that the knob was zero throughout) |
| 1,280 unique block/position/CPU tuples | per-CPU snapshots are complete for all 32 runs (exact counts → appendix) |

### Accepted technical terms to preserve

NAPI · softirq · `ptr_ring` / device-wide decrypt ring · per-peer ordered queue ·
ordered head · `UNCRYPTED` / `CRYPTED` / `DEAD` · outer five-tuple · execution-order
inversion · core-equivalent (CE) · paired block · exact two-sided sign-flip test ·
paired bootstrap confidence interval · Holm adjustment · co-primary endpoint ·
matched load · saturated · non-detection · research prototype.

Every formal statistical term stays, each with a one-clause plain gloss. The
existing Holm gloss — *"which controls the chance that any one of several
secondary comparisons is a false positive"* — is exactly the right register and
is the model for the sign-flip, bootstrap, and co-primary glosses.

### Required first-use definitions

| Term | Defined in | Owner |
|---|---|---|
| the two NAPI contexts | §2.1 | Writer B |
| NAPI | §2.1 | Writer B |
| softirq | §2.1 | Writer B |
| device ring vs per-peer ordered queue | §2.2 | Writer B |
| ordered head | §2.2 | Writer B |
| outer five-tuple | §2.1 or §3.1, whichever comes first in reading order | Writer B |
| WireGuard device (one `wg0` interface, many peers, one shared ring) | §2.2 | Writer B |
| premature poll | §3.2 | Writer A |
| empty poll, and its superset relationship | §3.3 | Writer A |
| core-equivalent (CE) | §3.3 | Writer A |
| `MISSED` flag | §4.2, before either mechanism | Writer B |
| saturated (against a number) | §5.1 | Writer B |
| paired block | §5.1 | Writer B |
| sign-flip test | §5.1 | Writer B |
| bootstrap CI | §5.1 | Writer B |
| co-primary endpoint | §5.1 | Writer B |
| matched load, and *why* it exists | §5.1 | Writer B |

### Banned filler and marketing expressions

breakthrough · groundbreaking · revolutionary · definitive · game-changing ·
universally solves · fundamental bottleneck · eliminates the bottleneck · fixes
WireGuard ordering · production-ready · formally safe · first-ever · optimal
budget · zero effect · equivalent treatments · latency improvement · proves
saturation · solves WireGuard.

Also banned: generic AI-style section closings ("In summary, this section has
shown…"), and beginning consecutive paragraphs with "We".

### Hedging that must survive

*may remain pending* · *consistent with* · *no favourable effect was detected* ·
*approximately / about / roughly* for descriptive or racy counters · *suggests*
where a trade is interpreted rather than tested · *research prototype* · *not
packet or application latency* · *tested receiver / tested configuration /
saturated single-tunnel regime*.

"Only about 0.02 CE" is **not** harmful hedging — it is a quantitative contrast
and should be kept, scoped to the measured population and the tested receiver.

---

## 17. Caveat-consolidation map

Each boundary gets exactly one primary home. Every other statement of it is
deleted or replaced by a cross-reference.

| Boundary | Primary home | Currently stated | Target |
|---|---|---|---|
| Ordered-delivery correctness (holding the follower is correct) | §2.3, with an echo in §4.4 | 4× | 2 |
| Scheduling not isolated as sole cause / interval not decomposed | §3.4 | 5× | 1 |
| Exploratory status of the sweep | §5.2 + Figure 5 caption | 5× | 2 |
| Co-primary hierarchy and prespecification | §5.1 + Table 3 | 4× | 2 |
| Matched-load non-equivalence | §5.4 + Figure 8 caption | 7× | 2 |
| No formal interaction / no threshold / no causal saturation | §5.5 | 6× | 1 (+ one compact clause in the abstract and one in §7) |
| Not packet or application latency | §3.4 + §5.6 | 7× | 2 |
| Production safety not established | §4.5 + §5.6 | 3× | 2 |
| Counters are racy and descriptive | §5.1 | 5× | 1 |
| Wake mechanisms not proven redundant | §3.3 | 4× | 1 |

**Target: 37 caveat statements → 14.** Roughly 550–750 body words recovered,
with **no caveat removed** — each survives at full strength in one place.

The abstract and the Conclusion may each summarise a boundary once, in compact
form, but must not carry the full formal wording.

**Verification.** The Integration Agent must count occurrences of each boundary
in the final PDF and record the counts in the integration audit. If any boundary
exceeds its target count, the surplus statements are removed, not the primary
one.

---

## 18. Exact file-ownership plan

### 18.1 Future file layout

| New path | Origin | Owner |
|---|---|---|
| `paper/abstract.tex` | unchanged path | **Writer A** |
| `paper/01-introduction.tex` | `git mv` from `02-introduction.tex` | **Writer A** |
| `paper/02-background.tex` | `git mv` from `03-background-motivations.tex` | **Writer B** |
| `paper/03-diagnosis.tex` | **new file** | **Writer A** |
| `paper/04-design.tex` | `git mv` from `04-contributions.tex` | **Writer B** |
| `paper/05-evaluation.tex` | unchanged path | **Writer B** |
| `paper/06-related.tex` | unchanged path | **Writer B** |
| `paper/07-conclusion.tex` | unchanged path | **Writer A** |
| `paper/main.tex` — title/front matter only | unchanged path | **Writer A** (title block only) |
| `paper/main.tex` — `\input` order, packages, everything else | unchanged path | **Integration Agent** |
| `paper/floats/fig*.tex` | **new files** | **Integration Agent** |
| `paper/tables/*.tex` | unchanged | **Integration Agent** |
| `paper/reference.bib` | unchanged | **Integration Agent** |
| `paper/Makefile` | unchanged | **Integration Agent** |
| `paper/figures/**` | unchanged | **Figure Agent** |
| `scripts/paper/**` | unchanged | **Figure Agent** |

**Writer A and Writer B never edit the same `.tex` file.** The only shared file
is `main.tex`, and it is split by region: Writer A owns the `\title[...]{...}`
block and nothing else; the Integration Agent owns the rest. Writer A's change
to `main.tex` is a single three-line replacement (§4), which cannot conflict
with an `\input` reordering.

### 18.2 The float-indirection contract

The section files and the figures are owned by different agents, but LaTeX
floats must sit inside the section files for correct placement. Resolve this by
**indirection**:

- Each section file contains a one-line `\input{floats/figNN-<name>}` at the
  intended float point. Writers own that line's *position*, nothing else.
- Each `paper/floats/figNN-<name>.tex` contains the complete float:
  `\begin{figure*}` / `\includegraphics` / `\Description` / `\caption` /
  `\label` / `\end{figure*}`.
- **The Integration Agent owns every file under `paper/floats/`.**
- The Figure Agent proposes caption text in `docs/paper/V3_CAPTION_DRAFTS.md`
  only; the Integration Agent transcribes it into the float files.

This satisfies the brief's ownership assignment exactly: Figure Agent → assets
and scripts; Integration Agent → captions, labels, references, float placement;
Writers → prose.

### 18.3 Label contract (frozen)

Labels are referenced across ownership boundaries, so they are frozen here and
may not be renamed by any implementation agent.

**Sections:** `sec:intro` · `sec:arch` · `sec:arch-contexts` ·
`sec:arch-queues` · `sec:arch-inversion` · `sec:diag` · `sec:diag-steering` ·
`sec:diag-wake` · `sec:diag-cost` · `sec:diag-blocking` ·
`sec:diag-implication` · `sec:design` · `sec:design-model` · `sec:design-wake` ·
`sec:design-steal` · `sec:design-safety` · `sec:design-budget` · `sec:eval` ·
`sec:eval-method` · `sec:eval-budget` · `sec:eval-saturated` ·
`sec:eval-matched` · `sec:eval-crossregime` · `sec:eval-scope` · `sec:related` ·
`sec:conclusion`

**Figures:** `fig:arch` · `fig:inversion` · `fig:mechanism` · `fig:steering` ·
`fig:wake` · `fig:blocking` · `fig:saturated` · `fig:matched`

**Tables:** `tab:design-knobs` · `tab:steal-sweep` · `tab:confirmation-results`
(unchanged).

`fig:investigation` is **retired** along with its figure.

### 18.4 Cross-writer contracts

These are the only places where one writer depends on another's text. Each is
listed so neither writer duplicates or contradicts the other.

| # | Contract | Owner | Other writer must |
|---|---|---|---|
| X1 | CE is defined once, in §3.3 | Writer A | Not define CE in §5.1; write "we report CPU cost in core-equivalents (§`sec:diag-cost`)" |
| X2 | "Premature poll" and "empty poll" are defined in §3.2/§3.3 | Writer A | Use both terms as defined; never use "wasted poll" in prose |
| X3 | The two-NAPI explanation lives in §2.1 | Writer B | Writer A may refer to "WireGuard's per-peer receive poll" without redefining |
| X4 | The P1/P2 implementation reason lives in §2.3 | Writer B | Writer A's Introduction may state the conflict but must not give a second reason |
| X5 | Diagnostic results (steering, wake, cost, blocking) live in §3 | Writer A | Writer B must not restate them with numbers in §5 |
| X6 | The absolute saturated means and the ≈87% operating point live in §5.3/§5.4 | Writer B | Writer A may state +1.96% / −3.66% in the abstract and Introduction without absolutes |
| X7 | The full three-part cross-regime denial lives in §5.5 | Writer B | Writer A uses the compact clause from §7.8 in the abstract and one sentence in §7 |
| X8 | The `MISSED` explanation precedes both wake mechanisms in §4.2 | Writer B | Writer A's §3.2 describes the wake mechanisms only at a high level, without `MISSED` |

---

## 19. Implementation branch plan

All four branches base on `paper/v3-scaffold` (§20 step 0), **not** on
`paper/v3-plan` directly.

### Writer A — impact and story (`paper/v3-story`)

**Owns:** `paper/abstract.tex`, `paper/01-introduction.tex`,
`paper/03-diagnosis.tex`, `paper/07-conclusion.tex`, the title block of
`paper/main.tex`.

**Responsibilities:** title; abstract; Introduction; contribution list; the
diagnosis narrative and its numbers; the research pivot; positioning; the
conclusion. Defines premature poll, empty poll, and core-equivalent.

**May create:** `docs/paper/V3_STORY_IMPLEMENTATION_AUDIT.md`.

**Must not edit:** Background, Design, Evaluation, Related Work, figures,
tables, bibliography, `paper/floats/`, `paper/Makefile`.

### Writer B — comprehension and technical prose (`paper/v3-technical-prose`)

**Owns:** `paper/02-background.tex`, `paper/04-design.tex`,
`paper/05-evaluation.tex`, `paper/06-related.tex`.

**Responsibilities:** the two-NAPI explanation; ring versus ordered queue; the
implementation reason P2 cannot pass P1; plain NAPI/softirq definitions; the
`MISSED` explanation; the paired-block explanation; methodology simplification;
the absolute saturated throughput context and the ≈87% operating point; the
+4.15%/+1.96% reconciliation; retirement of Gate A/B terminology; caveat
consolidation; Related Work shortening; scope and limitations.

**May create:** `docs/paper/V3_TECHNICAL_PROSE_AUDIT.md`.

**Must not edit:** abstract, Introduction, diagnosis, contribution list,
Conclusion, figures, tables, bibliography, `paper/floats/`, `paper/main.tex`.

**Structural note.** Writer B needs no `\input` reordering: the scaffold commit
already establishes the seven-file order. Any further structural request must be
written into `V3_TECHNICAL_PROSE_AUDIT.md` as a documented patch for the
Integration Agent, not applied to `main.tex`.

### Figure Agent — visual storytelling (`paper/v3-figures`)

**Owns:** conceptual figure sources under `paper/figures/conceptual/`, generated
v3 figure PDFs under `paper/figures/generated/`, and the plotting and conceptual
scripts under `scripts/paper/`.

**Responsibilities:** split architecture and inversion; drop the text-only
investigation figure from the inventory; redesign stock-versus-stealing as a
system-object diagram; relayout Figure 5; remove every in-figure methodology
box; increase panel gutters; preserve all data and all build assertions; produce
a proof PDF of all eight figures in colour and grayscale.

**May create:** `docs/paper/V3_FIGURE_IMPLEMENTATION_AUDIT.md`,
`docs/paper/V3_CAPTION_DRAFTS.md`.

**Must not edit:** any article section file, `paper/floats/`, `paper/main.tex`,
tables, bibliography.

**Naming.** New/regenerated PDFs use a `v3_` prefix
(`v3_arch.pdf`, `v3_inversion.pdf`, `v3_mechanism.pdf`, `v3_steering.pdf`,
`v3_wake.pdf`, `v3_blocking.pdf`, `v3_saturated.pdf`, `v3_matched.pdf`). The v2
PDFs remain in the tree until the Integration Agent has switched every
`\includegraphics` and verified the build; they are removed in the final
integration commit.

### Integration Agent (`paper/v3-integration`)

**Responsibilities:** create the scaffold; merge the three implementation
branches; own `main.tex` assembly and `paper/floats/`; apply captions from the
Figure Agent's drafts; resolve transitions between sections written by different
writers; remove any surviving duplicate result; reflow floats; verify page
hierarchy; run the numerical-invariance check; run the scientific audit; inspect
every page; produce integration documentation.

**Must not introduce new claims.** Any gap discovered during integration is
reported back to the owning writer, not filled in by the Integration Agent.

---

## 20. Commit sequence

**Step 0 — scaffold (`paper/v3-scaffold`, Integration Agent, from
`paper/v3-plan`).** This must be a single commit, and every writer branches from
it.

1. `git mv paper/02-introduction.tex paper/01-introduction.tex`
2. `git mv paper/03-background-motivations.tex paper/02-background.tex`
3. `git mv paper/04-contributions.tex paper/04-design.tex`
4. Create an empty-but-valid `paper/03-diagnosis.tex`
   (`\section{Diagnosing the Bottleneck}\label{sec:diag}` plus a placeholder
   sentence so the build succeeds).
5. Move every existing float out of the section files into
   `paper/floats/fig01-arch.tex` … `paper/floats/fig08-matched.tex`, replacing
   each with a one-line `\input{floats/…}`; retire the investigation float.
6. Rename the labels to the §18.3 contract and update every `\ref`.
7. Update `main.tex`'s `\input` list to the seven-file order.
8. Update `paper/Makefile`'s `main.pdf` prerequisite list to the new filenames —
   **this is easy to miss and silently breaks incremental rebuilds.**
9. Rebuild and confirm the PDF is unchanged in content: same 15 pages, same
   numbers, no new warnings, no undefined references.

Commit: `paper: scaffold v3 file layout and float indirection`

**Steps 1–3 — implementation, in parallel.**

| Branch | Commits |
|---|---|
| `paper/v3-story` | `paper: freeze v3 title and front matter` → `paper: rewrite abstract for v3` → `paper: rewrite introduction and contributions` → `paper: write diagnosis section` → `paper: rewrite conclusion` → `docs: record v3 story implementation audit` |
| `paper/v3-technical-prose` | `paper: restructure background around two receive contexts` → `paper: clarify design section and MISSED protocol` → `paper: simplify evaluation methodology` → `paper: add absolute saturated throughput context` → `paper: retire gate terminology and consolidate caveats` → `paper: condense related work` → `docs: record v3 technical prose audit` |
| `paper/v3-figures` | `figures: split architecture and inversion` → `figures: redesign stock versus bounded stealing` → `figures: relayout wake response and cost` → `figures: remove in-figure methodology boxes` → `figures: normalize house style` → `docs: record v3 figure implementation audit` + `docs: draft v3 captions` |

**Step 4 — integration (`paper/v3-integration`).**

1. `paper: merge v3 story branch`
2. `paper: merge v3 technical prose branch`
3. `paper: merge v3 figure branch`
4. `paper: switch to v3 figure assets and apply captions`
5. `paper: resolve cross-section transitions and duplicate results`
6. `paper: reflow floats and compress to page target`
7. `docs: record v3 integration audit`
8. `docs: record v3 scientific audit`

**Step 5 — release.** `paper/v3-release-candidate` from the integrated head.

---

## 21. Scientific audit requirements

The Integration Agent must run and record all of the following. Each is
pass/fail; a fail blocks the release candidate.

### 21.1 Numerical invariance

Every value below must appear in the final PDF exactly as listed, or not at all.
No value may be recomputed, re-rounded, or restated with different precision.

| Quantity | Value |
|---|---|
| Steering, default hash | 4.08–4.13 Gb/s, hottest core 97.6% softirq |
| Steering, port-aware | 8.99 Gb/s across roughly eight cores |
| Wake reduction, peer sweep | 27.0/27.3/26.8/27.5% → 14.8/13.8/13.1/14.4% |
| Wake dose response | removed share 56% → 89% across the five doses |
| Empty-poll duration | 1.14–1.36 µs (plotted load-comparable subset 1.16–1.36 µs) |
| Empty-poll aggregate | 483,116 polls, 656.7 ms, 0.0219 CE; 10-µs cell 0.0231 CE |
| Blocking episodes | 150,000–298,000 per window; means 35–94 µs; ≤ about 1% above 1 ms |
| Sweep, budget four | +4.15% throughput, p=0.0079; −3.20% CPU, p=0.0159; +7.60% efficiency, p=0.0079 |
| Saturated throughput | +0.0818 Gb/s, +1.96%, CI95 [+0.0343, +0.1297], p=0.0103, 9/12 |
| Saturated CPU | −0.1757 CE, −3.66%, CI95 [−0.2038, −0.1459], p=0.000488, 12/12 |
| Saturated efficiency | +0.0506 Gb/s/CE, +5.83%, CI95 [+0.0427, +0.0582], p=0.000488, 12/12 |
| Saturated composition | both−off throughput −0.13% raw p=0.6035; both−off CPU −0.62% Holm p=0.0322 |
| Saturated softirq | 0.990–0.994 CE |
| **Saturated absolute (new)** | **off 4.17 Gb/s, steal4 4.25 Gb/s** |
| Matched delivered load | 3.8012–3.8027 Gb/s; max deviation 0.071%; worst paired mismatch 0.0316% |
| Matched CPU | −0.047 CE, −1.17%, CI95 [−0.245, +0.134], p=0.6562, 3/8 |
| Matched counters | 743,942 → 10,021 episodes/window (98.7%); about 2.32 M jobs pulled |
| Matched softirq | 0.81–0.86 CE |
| **Operating point (new)** | **about 87%** |

The two values marked **(new)** are the only additions and both are evidenced in
§8. Their provenance must be appended to `CLAIM_EVIDENCE_MATRIX.md` as a new row
before the release candidate.

### 21.2 Guardrail conformance

Re-run every check in `SCIENTIFIC_GUARDRAILS.md`:

- Endpoint hierarchy unchanged: saturated throughput and total busy CPU
  co-primary; efficiency secondary and derived; matched-load total busy CPU the
  single primary.
- All fourteen prohibited inferences absent.
- All ten forbidden phrases absent.
- Mechanism wording conforms to all sixteen bullets, in particular: `wg_steal=4`
  bounds successful consumes in **one pass**; four is not a CPU or thread count;
  one poll may enter multiple passes; normal workers continue; ordered delivery
  is preserved; stolen crypto time is not charged to `work_done`.
- Matched-load result stated as a non-detection, never equivalence.
- Module counters described as descriptive, never as endpoints.
- No latency claim of any kind.
- No production-safety claim.
- Research-prototype status stated.

### 21.3 Figure-data integrity

- Every plotting input still resolves to the audited artifact and SHA-256 in
  `V2_FINAL_FIGURE_DATA_AUDIT.md` and `V2_COST_PROVENANCE_AUDIT.md`.
- `_0539/d10000/off` remains excluded from the aggregate cost cell.
- The missing connector between the two categorical cost cells is preserved.
- No unfavourable paired observation is hidden in Figures 7 or 8.
- Rank truncation in Figure 4 remains disclosed, with the ≤0.1% assertion intact.
- All generator assertions still execute and pass.

### 21.4 Build integrity

No undefined citation or reference; no duplicate label; no visible TODO/TBD; no
significant overflow; all fonts embedded; vector figure output; grayscale
render inspected for all eight figures.

---

## 22. Human-reader test

A technically competent systems reader unfamiliar with the project must be able
to answer each question from a single, identifiable location. The final paper is
not ready if several answers require searching across multiple sections.

| # | Question | Answer must be findable in |
|---|---|---|
| 1 | Why is the problem surprising? | Abstract + §1 ¶1–2 |
| 2 | What are the two NAPI contexts? | §2.1 |
| 3 | What does receive steering solve? | §3.1 |
| 4 | What does it leave unsolved? | §3.1 |
| 5 | Why can P2 not pass P1? | §2.3 |
| 6 | What was the first hypothesis? | §1 + §3.2 |
| 7 | What did the wake mechanisms change? | §3.2 + §4.2 |
| 8 | Why were those changes insufficient? | §3.3 |
| 9 | What does `wg_steal` do? | §4.3 + Figure 3 |
| 10 | What does four bound? | §4.5 |
| 11 | Why are +4.15% and +1.96% both present? | §5.2 |
| 12 | What was the saturated absolute operating point? | §5.3 |
| 13 | What did the saturated confirmation show? | §5.3 + Table 3 |
| 14 | What did the matched-load confirmation show? | §5.4 + Table 3 |
| 15 | Why do the results not prove a saturation threshold? | §5.5 |
| 16 | What remains before production use? | §5.6 + §7 |

The Integration Agent must run this test against the final PDF and record, for
each question, the page and section where the answer was found. Any question
requiring two or more sections is a defect and must be fixed before release.

---

## 23. Acceptance criteria

### Impact

- The first page states the non-obvious systems conflict.
- The rejected first hypothesis is visible in the abstract **and** the
  Introduction.
- The saturated result appears before the end of page 2.
- The contribution list uses strong, defensible verbs (uncover, rule out,
  design and integrate, demonstrate, bound).
- The simultaneous throughput increase and CPU reduction are stated together, in
  one sentence, in the abstract, the Introduction, §5.3, and the Conclusion.
- The matched-load result is framed as operating-boundary evidence, not as an
  apology.

### Language

- Abstract 175–190 words; no unexplained acronym.
- Strong B2/C1 technical English.
- Most narrative sentences carry one main idea.
- No repeated formal caveat chain in consecutive paragraphs.
- No artificial marketing language; no banned filler.
- No generic AI-style section closings.
- "We" is used naturally, not at the start of every paragraph.

### Comprehension

- The paper explicitly says there are two NAPI contexts.
- NAPI and softirq are defined plainly.
- Ring and ordered queue are distinguished visually **and** verbally.
- The implementation reason P2 cannot pass P1 is explicit and non-circular.
- Core-equivalent is defined before its first use, exactly once.
- Premature poll and empty poll are distinguished, with the superset
  relationship stated once.
- Paired blocks are explained in plain English before the formal tests.
- "Gate A" and "Gate B" are absent from reader-facing prose.
- The exploratory and confirmatory estimates are reconciled.
- Absolute saturated throughput is printed and evidence-backed.

### Structure and value

- Diagnosis is a separate section.
- Background contains no full experimental result sequence.
- Diagnostic experiments are not repeated in Evaluation.
- Every subsection adds a concept, mechanism, measurement, result,
  interpretation, necessary limitation, or necessary prior-work comparison.
- Pure transition and restatement paragraphs are removed.
- Related Work is shorter and focused.
- Conclusion is concise and decisive.

### Figures

- Exactly eight figures.
- Architecture and inversion are separate.
- The text-only investigation flowchart is gone and not replaced by another
  flowchart.
- The mechanism figure uses actual system objects.
- No large methodology box inside any figure.
- Figure 5 uses the top-plus-bottom layout.
- Visible gutters separate panels.
- No clipped labels, hidden observations, or annotation collisions.
- Grayscale-safe; fonts embedded.
- Captions total 450–550 words.
- Every figure communicates its main point within five seconds.

### Scientific

- Every result numerically invariant (§21.1).
- All plotting inputs preserve the audited provenance.
- Saturated throughput and CPU remain co-primary; efficiency secondary.
- Matched-load result remains a non-detection.
- Mechanism counters remain descriptive.
- No latency claim; no production-safety claim; no causal saturation or formal
  interaction claim.
- `wg_steal=4` remains a per-pass successful-consume bound.
- Normal workers continue; ordered delivery is preserved.

### Page and build

- 13–15 pages including references; a 16-page intermediate build is acceptable
  before final compression.
- No compression removes a necessary explanation, limitation, or result.
- No undefined citation or reference; no duplicate label; no visible TODO/TBD;
  no significant overflow; all fonts embedded.

---

## 24. Risks and rollback plan

| # | Risk | Likelihood | Impact | Mitigation | Rollback |
|---|---|---|---|---|---|
| R1 | **Writers duplicate the CE definition, the two-NAPI sentence, or a diagnostic result.** The ownership split makes each writer feel responsible for reader comprehension. | High | Medium | The eight cross-writer contracts in §18.4 are explicit; each writer must confirm each contract in their implementation audit. | Integration Agent deletes the copy in the non-owning file. |
| R2 | **The scaffold rename produces merge conflicts.** If any writer branches from `paper/v3-plan` instead of `paper/v3-scaffold`, git sees rename-vs-edit. | Medium | High | Step 0 is a single commit and is the mandatory base for all three branches. State the base hash in each branch's first commit message. | Rebase the offending branch onto the scaffold; renames replay cleanly because writers never `git mv`. |
| R3 | **`paper/Makefile` is not updated with the new filenames.** The prerequisite list is explicit, so a stale list silently skips rebuilds. | Medium | Medium | Step 0 item 8 calls this out. Integration Agent verifies by touching each section file and confirming a rebuild. | One-line fix; no content risk. |
| R4 | **Section 3 grows past its 1,000-word target** because it absorbs four experiments. | High | Medium | The word budgets in §11 are per-section, and §5 loses exactly what §3 gains. Measure at each integration merge. | Compress §3.1 (steering) first — it is the least load-bearing of the four; never compress §3.3, the negative result. |
| R5 | **Caveat consolidation removes a caveat rather than relocating it.** | Medium | **Critical** | §17 assigns one home per boundary and sets a target count, not a target of zero. The scientific audit counts occurrences and fails on zero. | Restore from `paper/v2-release-candidate`; every caveat exists there in full. |
| R6 | **Figure 3's redesign accidentally implies peer-local stealing or a CPU count.** The geometry does the explaining, so a wrong drawing is a wrong claim. | Medium | High | §14 requires the three invariants to be readable from the geometry alone, and the caption must carry the device-wide qualification. Figure Agent must state in their audit how each invariant is visually encoded. | Revert to the v2 `v2_stock_vs_steal.pdf`, which is scientifically correct if visually poor. |
| R7 | **The ≈87% operating point is challenged.** It compares two campaigns that differ in window length and instrumentation. | Low | Medium | §8 states the basis explicitly, reports one significant figure, and names the `wg0` metric in the sentence itself. §8.5 shows the effect size is metric-independent. | Drop the ratio and print only the two absolute means; §5.5 still works, less crisply. |
| R8 | **Retiring "Gate A/B" breaks traceability to the artifact set.** | Low | Low | §7.5 permits one parenthetical in §5.1 and leaves all scripts, paths, and audit documents unchanged. | Re-add the parenthetical. |
| R9 | **Page count overshoots 15.** §3 is new and §2 gains three definitions. | Medium | Medium | Budgets in §11 net to a reduction; caption words drop from 792 to ~500; 37 caveat statements drop to 14. A 16-page intermediate build is explicitly permitted. | Compress in this order: §5.1 methodology enumerations → appendix; §6 Related Work; §4.5 trade-offs. Never compress §3.3, §5.3, §5.4, §5.5, or §5.6. |
| R10 | **The title's three-line break interacts badly with the supervision block** in `main.tex`, which is injected by a `\@mkauthors` patch. | Low | Low | Verified once in a scratch build (15 pages, no overflow). Integration Agent re-verifies in the final proof. | Fall back to Agent 1's alternative 3, *When Parallel Decryption Meets Ordered Delivery: Diagnosing WireGuard's Receive Path*, which fits two lines — at the cost of dropping the mechanism from the title. |
| R11 | **Writer A writes the diagnosis section without access to Design detail**, since §4 is Writer B's. | Medium | Medium | §3.2 is explicitly high-level (contract X8): the `MISSED` protocol belongs to §4.2. Writer A describes what the mechanisms *do*, not how they synchronise. | Integration Agent moves any leaked implementation detail from §3.2 into §4.2. |
| R12 | **v2 and v3 figure assets coexist and the wrong one is included.** | Medium | High | `v3_` prefix; Integration Agent switches all eight `\includegraphics` in one commit and removes the v2 PDFs in the same commit. | `git revert` that single commit. |

### Global rollback

`paper/v2-release-candidate` at `e1fbd33e898bc6ca538fd19febccd9cdceab896e` is a
complete, audited, releasable paper. At any point, abandoning v3 costs nothing
scientific. No experiment is re-run, no datum is changed, and no analysis is
recomputed anywhere in this plan.

---

*Agent 4, v3 master revision planning pass. No article source, figure, table,
script, bibliography, data, or experimental file was modified.*
