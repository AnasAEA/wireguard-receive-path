# V3 Positioning and Story Review

**Authoritative base:** `e1fbd33e898bc6ca538fd19febccd9cdceab896e`

**Review branch:** `paper/v3-positioning-review`

**Scope:** Research positioning, novelty, impact, and story review only. This
document proposes review artifacts and blueprints; it does not rewrite or
authorize changes to the paper, figures, tables, experiments, code, or data.

## 1. Executive verdict

The paper contains a credible and technically meaningful systems story, but
version 2 presents it more like a careful audit than a confident research
argument. The evidence supports a stronger presentation.

The central result is not merely a 1.96% throughput increase. The work exposes
a conflict between parallel execution and serialized release, separates a
multi-flow placement solution from a tested single-flow receive limitation,
implements and validates the obvious wake-side remedies, measures why those
remedies do not recover meaningful CPU on this receiver, redirects the
investigation to longer incomplete-head service, and integrates a bounded
cooperative mechanism that moves both saturated co-primary endpoints in the
favorable direction. The matched-load non-detection then bounds the
demonstrated benefit and prevents mechanism activation from being mistaken for
user-visible value.

The current paper already contains every necessary story beat, and its
scientific boundaries are unusually explicit. The main positioning problem is
hierarchy:

- the current title names the topic and method but not the surprising conflict;
- the abstract ends on a list of exclusions instead of the systems lesson;
- the Introduction compresses hypothesis, rejection, pivot, mechanism, two
  regimes, and caveats into a few dense paragraphs;
- the contribution list describes section contents instead of claiming the
  strongest supported findings; and
- the Conclusion repeats the audit instead of leaving the reader with the
  discovery, the redesign, and the observed operating boundary.

The paper is ready for a stronger v3 story synthesis. Confidence should be
concentrated on source-level mechanism statements, the measured rejection of
premature polling as the dominant cost on this receiver, the design and
integration of `wg_steal`, and the saturated paired confirmation. Restraint
must remain on causal decomposition of incomplete-head time, cross-regime
causality, latency, generality, novelty priority, and production safety.

## 2. Strongest defensible headline

> WireGuard's parallel decrypt pipeline can leave ordered delivery waiting at
> an incomplete head; after ruling out frequent premature polls as the dominant
> measured cost on the tested receiver, bounded receive-side work stealing
> raises the saturated single-tunnel throughput ceiling while reducing total
> busy CPU.

This is the strongest defensible research headline because it joins four
independently supported claims:

1. a source-level conflict between parallel decrypt completion and ordered
   delivery;
2. a measured negative result that rejects the first cost hypothesis on the
   tested receiver;
3. a concrete kernel mechanism that changes which context can service shared
   work without bypassing delivery order; and
4. simultaneous favorable movement of both declared Gate A co-primary
   endpoints.

The headline must carry the words **tested**, **saturated**, and
**single-tunnel**, or equivalent scope. Gate B supplies the boundary sentence:
at the tested matched load, the mechanism activated strongly but no favorable
aggregate-CPU effect was detected. This bounds the demonstrated performance
claim without weakening the saturated result.

The following are not defensible headlines:

- "A 1.96% WireGuard optimization" is too small a description of the
  intellectual contribution.
- "The fundamental WireGuard bottleneck" universalizes one configuration and
  one receiver.
- "Workqueue scheduling causes WireGuard stalls" assigns a sole cause that the
  measurements do not isolate.
- "Work stealing makes WireGuard faster and more efficient" erases the
  operating regime and Gate B.
- "The first receive-side work stealing mechanism" asserts novelty priority
  that the present literature review does not establish.

## 3. Why the work matters

### Why a systems researcher should care

This work is a compact case study in a general systems problem: parallel
execution can increase compute capacity while a serialized commit or delivery
stage still determines progress. The interesting failure is not incorrect
ordering. It is that the context enforcing correct order may be idle with
respect to delivery while useful work remains available in a neighboring
stage.

Five deeper lessons make the paper valuable beyond WireGuard:

1. **Placement and progress are different problems.** Receive steering spreads
   distinct flows and nearly doubles the tested eight-tunnel throughput, but it
   does not divide one fixed outer five-tuple or remove the per-peer ordered
   consumer.
2. **Event frequency is not cost.** Premature polls account for roughly a
   quarter of poll invocations, and two mechanisms remove many of them, yet the
   whole measured stock population occupies only about 0.02 CE.
3. **A negative result can redirect mechanism design.** Measuring the rejected
   hypothesis shifts attention from when the consumer wakes to which context
   can service pending work during the longer incomplete-head interval.
4. **Cooperation can cross a pipeline boundary without relaxing correctness.**
   `wg_steal` lets the ordered-delivery context service the shared decrypt ring
   while exclusive consumption and the existing per-peer delivery order remain
   intact.
5. **Mechanism activation is not performance benefit.** Gate B shows large
   internal-state changes without a detected aggregate-CPU payoff at the tested
   matched load. The value of a mechanism depends on the operating regime, not
   just whether its code path runs.

### Why this matters

Parallel pipelines often fail at the boundary between abundant worker
parallelism and a serialized commit point. WireGuard makes that conflict
concrete: decryption may complete out of arrival order, while one consumer must
release packets from the ordered head. This paper matters because it does not
stop at naming head-of-line blocking or reporting a small speedup. It tests the
obvious wake-side explanation, shows with direct accounting that the visible
symptom is cheap on the tested receiver, and redesigns who may perform useful
work during the longer blocked interval. The simultaneous saturated throughput
gain and CPU reduction show that the intervention can improve capacity and
resource use together. The matched-load non-detection is equally useful: it
marks the boundary of what has been demonstrated and shows why internal
mechanism counters cannot substitute for user-relevant endpoints.

## 4. Audience-specific pitches

### A. Linux networking researcher

The paper shows how a single WireGuard flow can remain constrained after RSS
fixes multi-tunnel placement, then integrates bounded decrypt-ring service into
the blocked NAPI context without bypassing per-peer ordered delivery.

### B. Operating-systems researcher

This is a study of parallel workers meeting a serialized commit point: direct
cost accounting rejects the obvious scheduling symptom and motivates bounded
cross-context cooperation that improves saturated capacity and CPU use.

### C. WireGuard developer

Two wake fixes substantially reduce premature polls but recover little because
those polls are cheap; `wg_steal` instead lets the stalled RX/NAPI CPU consume
shared decrypt jobs through WireGuard's existing ownership and completion
paths.

### D. General systems researcher

The work demonstrates a reusable investigative pattern: separate placement
from progress, measure the cost of the obvious symptom, pivot on a negative
result, preserve correctness invariants, and test both saturation and matched
load.

### E. Technical internship evaluator

The project spans kernel source analysis, two implemented wake protocols, a
new bounded receive mechanism, instrumentation, randomized paired experiments,
statistical confirmation, and disciplined treatment of a negative result and
prototype limitations.

### 25-word pitch

WireGuard's parallel decrypt pipeline can strand ordered delivery; measuring
the obvious symptom led to bounded work stealing that simultaneously improves
saturated throughput and CPU efficiency.

### 60-word pitch

WireGuard decrypts packets in parallel but releases them through an ordered
per-peer queue, creating stalls when completion order diverges from arrival
order. Two wake-side fixes removed premature polls, yet accounting showed those
polls cost only 0.02 core-equivalents. That negative result redirected the work
to `wg_steal`, which improved saturated throughput while lowering total busy
CPU, with no detected matched-load CPU benefit.

### 150-word project summary

This project studies a tension inside WireGuard's receive path: packets are
decrypted across per-CPU workers but released through an ordered per-peer
queue. Receive steering distributes multiple tunnel flows, yet one tested
fixed outer five-tuple remained pinned to one hardware queue and a
near-one-core softirq path. The first hypothesis blamed premature polls
triggered by non-head completions. Two kernel mechanisms removed many such
polls, but direct accounting showed that the entire measured population
consumed only about 0.02 core-equivalents. That negative result redirected the
investigation toward longer incomplete-head intervals and produced `wg_steal`,
a bounded mechanism that lets the blocked NAPI/softirq context service shared
decrypt-ring work while retaining exclusive ownership and ordered delivery. In
randomized paired saturated trials, `wg_steal` increased throughput by 1.96%
and reduced total busy CPU by 3.66%. At a matched 3.8-Gb/s load, it activated
strongly but no favorable CPU effect was detected, bounding the demonstrated
benefit and motivating regime-aware follow-up experiments.

## 5. Claim-strength ladder

The target voice is the **stronger safe wording** column. The **maximum
defensible claim** column defines the ceiling, not the default prose.

| Topic | Current wording | Stronger safe wording | Maximum defensible claim | Forbidden overclaim |
|---|---|---|---|---|
| Receive steering | "Port-aware hashing therefore addresses a multi-tunnel placement bottleneck." | Port-aware receive steering removes the tested multi-tunnel placement bottleneck but leaves one fixed outer flow unsplit. | In the tested eight-tunnel setup, adding UDP ports to the hash spreads receive work from one hot core across roughly eight cores and raises aggregate throughput from about 4.1 to 8.99 Gb/s. | Receive steering solves WireGuard scaling, or port-aware hashing universally doubles throughput. |
| Single-tunnel limitation | "One tested tunnel ... mapped to one hardware receive queue, and its per-peer ordered queue had a single NAPI consumer." | We uncover a tested single-tunnel receive-path limitation that aggregate multi-tunnel scaling can hide. | Under the tested outer-flow hash, one fixed five-tuple maps to one hardware RX queue, its per-peer queue has one NAPI consumer, and saturated softirq occupancy stays near one CE. | Every WireGuard tunnel is limited to one CPU, or this is the fundamental WireGuard bottleneck. |
| Execution-order inversion | "We call this mismatch an execution-order inversion." | We expose the progress conflict created when parallel decrypt completion diverges from the order enforced by the single delivery consumer. | Source inspection establishes that a completed follower cannot pass an `UNCRYPTED` head and that a poll can make no delivery progress while device-ring work may remain. | We are the first to discover execution-order inversion, or worker scheduling is proven to be the sole cause. |
| Wake-side mechanisms | "We built consumer-side suppression ... and head-aware producer waking." | We design and validate two composable wake-side mechanisms that cut the premature-poll fraction roughly in half in the tested peer sweep. | The mechanisms reduce the fraction from about 27% to 13-15%, and the removed share rises monotonically across the tested decrypt-delay doses, consistent with the intended path. | The wake changes improve throughput or latency, eliminate lost wakes formally, or are production-safe. |
| Empty-poll cost | "Premature polls were numerous, but cheap." | Direct accounting rules out premature polling as the dominant measured CPU cost on this receiver. | The entire measured stock empty-poll population occupies about 0.022 CE over the selected 30-s window, with instrumented per-poll duration an upper bound. | Premature polls never matter, the wake fixes are redundant, or every workload can recover 0.022 CE. |
| Incomplete-head intervals | "Classified incomplete-head episodes lasted tens of microseconds." | The rejected poll-cost hypothesis redirects the investigation to incomplete-head intervals that are tens of times longer than an empty poll. | Descriptive classified episodes average about 35-94 us in the tested rerun and expose a longer service opportunity while decrypt work may remain pending. | These values are packet latency, all of the time is worker queueing, or every interval contains the blocked head's job in the ring. |
| `wg_steal` design | "It introduces `wg_steal`, a bounded mechanism that services pending device-ring work without bypassing ordered delivery." | We design and integrate bounded receive-side work stealing so the blocked delivery context can service the shared decrypt ring without relaxing ordered release. | The current NAPI/softirq CPU consumes up to four available jobs per pass using the locked ring primitive, decrypts synchronously, reuses normal completion, and preserves exclusive ownership and per-peer delivery order. | `wg_steal` creates four workers, steals four jobs per poll, necessarily steals the blocked head, bypasses ordering, or is a general-purpose scheduler. |
| Gate A throughput | "Stealing increased throughput by 1.96%." | At saturation, bounded stealing raises the tested single-tunnel throughput ceiling by 1.96%. | The 12-block paired confirmation estimates +0.0818 Gb/s (+1.96%), CI95 [+0.0343,+0.1297] Gb/s, exact `p=0.0103`, favorable in 9/12 blocks. | `wg_steal` improves throughput at all loads, on all WireGuard deployments, or by the exploratory 4.15% estimate. |
| Gate A CPU | "Stealing ... reduced total busy CPU by 3.66%." | At the same saturated operating point, bounded stealing reduces total busy CPU by 3.66%. | The co-primary paired contrast is -0.1757 CE (-3.66%), CI95 [-0.2038,-0.1459] CE, exact `p=0.000488`, favorable in 12/12 blocks. | CPU universally falls by 3.66%, or the reduction proves a particular internal causal pathway. |
| Gate A combined meaning | "Both declared co-primary endpoints therefore pass in the favorable direction." | At saturation, `wg_steal` simultaneously increases delivered throughput and lowers total busy CPU. | Both prespecified co-primary endpoints move favorably; secondary derived efficiency rises 5.83%, favorable in 12/12 blocks. | `wg_steal` universally makes WireGuard faster and more efficient, or efficiency is a third primary endpoint. |
| Gate B non-detection | "We therefore detect no favorable total-CPU effect at the tested matched load." | At an exactly matched load near 3.8 Gb/s, the experiment does not detect the CPU payoff observed in the saturated campaign. | The primary contrast is -0.047 CE (-1.17%), CI95 [-0.245,+0.134] CE, exact `p=0.6562`, favorable in 3/8 blocks; the interval spans benefit and cost. | No effect exists, the treatments are equivalent, Gate B disproves `wg_steal`, or the null is proved. |
| Mechanism activation | "Descriptive counters show that the mechanism still activated below the uncapped ceiling." | Gate B demonstrates strong internal mechanism activation even though no favorable aggregate-CPU effect is detected. | Steal4 pulls about 2.32 million jobs per window and lowers the mean classified blocked-head count by about 98.7%; these are descriptive mechanism counters, not performance or latency endpoints. | A 98.7% latency reduction, proof of user-visible benefit, or proof that blocked time is eliminated. |
| Cross-regime interpretation | "This pattern tracks the pinned RX/softirq core nearing its service ceiling." | The cross-regime pattern is consistent with a detectable payoff as the pinned receive path approaches its processing limit. | Gate A operates near 0.99 softirq CE and detects both co-primary effects; Gate B operates around 0.81-0.86 softirq CE and detects no favorable CPU effect despite activation. | Saturation causes the benefit, a saturation threshold is established, benefit exists only at saturation, or a treatment-by-saturation interaction is proven. |
| Novelty | Related work distinguishes the mechanism from NAPI relocation, `padata`, and classic work stealing but makes no priority claim. | The paper contributes a WireGuard-specific cooperative mechanism in which a blocked ordered-delivery context services an existing shared decrypt ring. | Relative to the cited closest work, the intervention is distinct in execution context, queue structure, purpose, and preserved ordering path. | First-ever work stealing in Linux networking, first discovery of the inversion, or a novel general scheduling theory. |
| Production relevance | "The mechanism remains a research prototype." | The prototype identifies concrete requirements for a production design: CPU-time accounting, fairness, scheduler-latency evaluation, and cross-platform validation. | Source-level reasoning supports exclusive ownership and order preservation, and no relevant failure appeared in the tested campaigns and soaks. | Production-safe, formally verified, deployment-ready, or validated across kernels, NICs, and workloads. |

## 6. Title review

Scores use a 1-5 scale, where 5 is strongest. Risk is assessed separately
because a high novelty signal can also create a high overclaim risk.

| Title | Excitement | Technical precision | Scope coverage | Novelty signal | Overclaim risk | Length | Memorability | Likely systems-paper impression |
|---|---:|---:|---:|---:|---|---|---:|---|
| **Current:** *Diagnosing WireGuard Receive-Path Bottlenecks: From Receive Steering to Bounded Work Stealing* | 3 | 5 | 5 | 3 | Low | 11 words; long | 3 | Serious and comprehensive, but closer to a report title than a sharp research thesis. |
| **1.** *Uncovering a Hidden Receive-Path Bottleneck in WireGuard: From Receive Steering to Bounded Work Stealing* | 4 | 4 | 5 | 4 | Medium-high | 14 words; very long | 4 | Discovery-forward, but "a hidden bottleneck in WireGuard" can escape the tested single-tunnel scope. |
| **2.** *Beyond Receive Steering: Uncovering and Breaking Ordered-Delivery Stalls in WireGuard* | 5 | 3 | 4 | 5 | High | 10 words; compact | 5 | Energetic mechanism paper, but "breaking" implies more complete removal than shown and can sound like ordering is bypassed. |
| **3.** *When Parallel Decryption Meets Ordered Delivery: Diagnosing WireGuard's Receive Path* | 5 | 5 | 3 | 4 | Low | 10 words; balanced | 5 | Strong conceptual systems title. It foregrounds the surprising conflict but omits the mechanism from the title. |
| **4.** *From Premature Polls to Bounded Work Stealing: Rethinking WireGuard's Receive Path* | 4 | 4 | 4 | 4 | Medium | 11 words; balanced | 4 | Tells the pivot clearly, but starts with the cheap symptom and "rethinking" is broader than the evidence. |
| **5.** *Execution-Order Inversion in WireGuard: Diagnosis, Measurement, and Bounded Work Stealing* | 4 | 4 | 4 | 5 | Medium | 10 words; compact | 4 | Reads as a focused mechanism paper, but may imply ownership of a term already used in the closest cited WireGuard work. |
| **Proposed:** *When Parallel Decryption Meets Ordered Delivery: Bounded Work Stealing for WireGuard's Receive Path* | 5 | 5 | 4 | 4 | Low | 13 words; long but rhythmic | 5 | A confident systems title: it names the general conflict, the concrete mechanism, and the evaluated subsystem without claiming universality. |

### Recommendation

Recommend:

> **When Parallel Decryption Meets Ordered Delivery: Bounded Work Stealing for
> WireGuard's Receive Path**

This title is stronger than the current title because it leads with the
non-obvious systems conflict rather than the research activity ("Diagnosing").
It is safer than alternatives 1 and 2 because it neither declares a universal
hidden bottleneck nor claims to break all stalls. It is more complete than
alternative 3 because it names the mechanism. "For WireGuard's Receive Path"
keeps the scope at the subsystem and avoids implying a protocol change or a
general scheduler.

If length must be reduced, alternative 3 is the best existing candidate. The
mechanism can then carry more weight in the abstract's first half.

## 7. Abstract blueprint

### Diagnosis of the current abstract

| Question | Verdict |
|---|---|
| Does it open with the surprising problem? | **Mostly yes.** The first two sentences state parallel decrypt, ordered delivery, and a no-progress poll. It could be sharper by naming the correctness/performance conflict before explaining the queue. |
| Does it make the rejected first hypothesis visible? | **Yes.** The wake mechanisms and their measured reduction appear in the first paragraph. |
| Does it clearly state that premature polls were real but cheap? | **Yes.** The 27% to 13-15% change and about 0.02 CE are explicit. "Real but cheap" should remain a memorable contrast. |
| Does it make the research pivot memorable? | **Partly.** "This shifted the investigation" is correct but understated. The pivot should be its own sentence and should contrast counting wakes with measuring blocked service time. |
| Does `wg_steal` sound like a significant kernel mechanism? | **Partly.** Its loop is described accurately, but its research purpose is not named strongly enough: it turns the blocked ordered-delivery context into a bounded cooperative consumer of shared decrypt work. |
| Is the strongest result prominent enough? | **Numerically yes, rhetorically no.** Both co-primary effects appear, but the simultaneous capacity-and-CPU result should be the abstract's payoff sentence. |
| Does the matched-load result strengthen or weaken the story? | **It strengthens the story when framed as a boundary.** It shows activation without detected aggregate payoff and prevents a universal claim. It weakens the ending only because the current abstract devotes its final two sentences almost entirely to exclusions. |
| Are too many statistical and methodological caveats included? | **Slightly.** The Gate B CI and one compact cross-regime boundary are necessary. Listing threshold, causal saturation, and formal interaction separately in the final clause makes the ending defensive. |
| Does the ending leave the reader interested? | **Not enough.** It ends with three things the campaigns do not establish. The last sentence should preserve that boundary while returning to the systems lesson: cooperative service has an operating regime, and activation alone is not benefit. |

### Sentence-level blueprint, target 180-188 words

This is a content and function blueprint, not final prose.

| Sentence | Target words | Purpose | Fact to include | Emotional / narrative function | Scientific boundary |
|---|---:|---|---|---|---|
| 1 | 22 | Open on the conflict. | WireGuard decrypts across parallel workers but releases from a per-peer ordered head; a later completion can leave the poll unable to deliver. | Surprise: more parallelism does not guarantee forward progress at the serialized boundary. | Do not imply that ordered delivery is incorrect or that every such poll has the head job waiting in the ring. |
| 2 | 18 | Locate the tested limitation. | Port-aware steering spreads multiple tunnel flows, while one tested fixed outer five-tuple remains on one hardware queue and one ordered consumer. | Establish why the normal scaling answer is insufficient for this case. | Keep "tested" and do not claim all configurations pin every tunnel. |
| 3 | 21 | State the first hypothesis and intervention. | Premature non-head completions motivate `wg_supp` and `wg_headwake`; together they reduce the wasted-poll fraction from about 27% to 13-15%. | Show real kernel engineering and a plausible initial theory. | This is descriptive mechanism validation, not a throughput or latency result. |
| 4 | 16 | Reject the cost hypothesis. | Direct accounting puts the whole measured stock empty-poll population near 0.02 CE. | Memorable reversal: the obvious symptom is frequent but cheap. | Scope to the tested receiver and measured windows; probe duration is an upper bound. |
| 5 | 17 | Make the pivot explicit. | Classified incomplete-head intervals average about 35-94 us, far longer than an empty poll. | Redirect attention from avoiding wakeups to servicing useful work. | These intervals are not packet latency and are not causally decomposed. |
| 6 | 28 | Present the mechanism as the answer. | `wg_steal` lets the current NAPI/softirq CPU synchronously consume up to four available device-ring jobs per pass; normal workers continue and ordered completion remains unchanged. | Deliver the technical idea and preserved invariant. | A stolen job may belong to another peer; four is a per-pass consume bound, not a CPU or whole-poll count. |
| 7 | 26 | Deliver the strongest result. | On two 10-GbE CloudLab servers with 12 randomized paired blocks, saturated steal4 raises throughput 1.96% and lowers total busy CPU 3.66%, the co-primary endpoints. | Payoff: capacity and resource use improve together. | Limit the claim to the uncapped saturated single-tunnel campaign; efficiency is secondary. |
| 8 | 22 | Use Gate B as boundary evidence. | At matched 3.8 Gb/s, stealing pulls about 2.32 million jobs and reduces the classified count about 98.7%, but no favorable total-CPU effect is detected. | Reveal that activation is not benefit. | Counters are descriptive; the CPU CI spans benefit and cost; no equivalence claim. |
| 9 | 14 | End on the research lesson. | The two regimes are consistent with payoff becoming detectable as the pinned path approaches its processing limit. | Leave a testable systems hypothesis and a reason for follow-up. | State that the comparison does not establish causality, a threshold, or an interaction; compress these into one boundary clause. |

The abstract should spend fewer words on platform detail than on the
hypothesis-rejection-pivot sequence. It should keep the Gate B estimate or CI
if space permits, but should not let three separate negative clauses occupy the
last rhetorical position.

## 8. Introduction narrative map

### Current paragraph-by-paragraph map

| Paragraph | Current purpose | Advances the story? | Strongest sentence | Weakest sentence | Missing emphasis | Recommended action |
|---|---|---|---|---|---|---|
| P1, lines 4-10 | Introduce parallel decryption and ordered release. | Yes, but calmly. | "The packet due next can therefore be one of the last to finish decrypting." | "WireGuard's receive path combines two orderings." | The opening should announce a correctness-preserving progress conflict, not merely two structures. | **REWRITE** |
| P2, lines 11-19 | Give the P1/P2 example and name execution-order inversion. | Yes; it makes the conflict concrete. | "Holding P2 is correct; the inefficiency lies in leaving the delivery context unable to advance while useful work may remain available elsewhere." | "Suppose P1 arrives before P2, but P2 completes first." | The broader serialized-commit lesson and the possibility of shared work remain implicit. | **CONDENSE** and **MERGE** with a sharper opening transition |
| P3, lines 20-29 | Separate multi-tunnel receive placement from the tested single-tunnel path. | Yes; this is essential scope and motivation. | "One tested tunnel, however, retained a fixed outer five-tuple that mapped to one hardware receive queue, and its per-peer ordered queue had a single NAPI consumer." | "Receive placement determines where this problem appears." | Say explicitly that aggregate scaling can hide a per-flow limit, while keeping the configuration scope. | **REWRITE** |
| P4, lines 30-40 | State the first hypothesis, two wake mechanisms, validation, non-detection, and direct cost explanation. | Yes, but too many turns occur in one paragraph. | "Premature polls were numerous, but cheap." | "Our first hypothesis was that premature receive polls accounted for the missing performance." | The implemented mechanisms deserve one beat; the rejected cost hypothesis deserves a separate turning-point beat. | **REWRITE** as two paragraphs |
| P5, lines 41-51 | Pivot to incomplete-head intervals and introduce `wg_steal`. | Yes, but the measurement boundary dilutes the pivot. | "We therefore changed the context that can service shared work." | "The measurements are consistent with pending decrypt work waiting for service, but they do not separate queueing, worker scheduling, and cryptographic execution time." | Name the pivot as the intellectual contribution, then present `wg_steal` as a bounded cooperative mechanism with one preserved invariant. | **REWRITE** as two paragraphs |
| P6, lines 52-68 | Summarize Gate A, Gate B, mechanism counters, cross-regime interpretation, and all caveats. | Yes, but it is overloaded and ends defensively. | "Stealing increased throughput by 1.96% and reduced total busy CPU by 3.66%, the two co-primary endpoints." | "They do not establish a saturation threshold, a causal saturation effect, or a treatment-by-saturation interaction, and they support no user-visible latency claim." | Gate A needs its own payoff paragraph; Gate B needs its own activation-versus-benefit boundary paragraph. Latency need not be in the Introduction result summary. | **REWRITE** as two paragraphs |
| P7 and five bullets, lines 69-84 | Enumerate contributions. | Weakly. The list reports topics and section locations rather than findings and impact. | "`wg_steal`, a bounded mechanism that services pending device-ring work without bypassing ordered delivery." | "It reports paired saturated and matched-load confirmations with their distinct endpoint hierarchies." | Strong verbs, learned result, why each contribution matters, and the combined Gate A meaning. Prototype limitations are not one of the five strongest contributions. | **REWRITE** |

### Does the current Introduction follow the desired arc?

| Desired beat | Present? | Positioning diagnosis |
|---|---|---|
| 1. Surprising systems conflict | Yes | Present in P1-P2, but the opening verb "combines" undersells the conflict. |
| 2. Why normal receive steering does not solve the tested case | Yes | P3 is well scoped, but it should frame aggregate scaling as hiding the single-flow limitation. |
| 3. First hypothesis: premature polls | Yes | Clear in P4. |
| 4. Two implemented wake-side changes | Yes | Clear but compressed into the hypothesis paragraph. |
| 5. Negative result: the events are cheap | Yes | Memorable final sentence, but it deserves its own paragraph and causal role in the story. |
| 6. Research pivot | Yes | "That negative result changed the investigation" is the right transition and should be more prominent. |
| 7. New mechanism | Yes | Accurate, but its significance as bounded cooperation across pipeline stages should be explicit. |
| 8. Strong saturated result | Yes | Numerically complete but crowded by Gate B and caveats. |
| 9. Matched-load boundary | Yes | Scientifically careful, but presented as qualification rather than valuable boundary evidence. |
| 10. Contributions | Yes | Structurally present, rhetorically underpowered. |

The arc is complete. The problem is not missing content but compressed
hierarchy: beats 3-9 are packed into three paragraphs, so hypothesis rejection,
research pivot, mechanism, payoff, and boundary do not receive separate
rhetorical weight.

### Ideal paragraph order

1. **Surprising conflict.** Open with parallel decrypt completion meeting a
   serialized ordered-release point, and state why correctness can coexist with
   lost progress.
2. **Concrete inversion.** Use P1/P2 briefly, name execution-order inversion,
   and distinguish holding P2 correctly from leaving the delivery context
   unable to help.
3. **Why steering stops short.** Establish that port-aware hashing solves the
   tested multi-tunnel placement problem but cannot split the tested fixed outer
   flow or its single ordered consumer.
4. **First hypothesis and engineering response.** State the premature-poll
   theory and the two implemented wake-side mechanisms.
5. **Rejected hypothesis.** Report that the mechanisms remove the events, then
   make "frequent but about 0.02 CE in aggregate" the decisive negative result.
6. **Research pivot.** Contrast roughly microsecond empty polls with
   tens-of-microseconds incomplete-head intervals, while retaining the
   non-causal measurement boundary.
7. **New mechanism.** Introduce `wg_steal` as bounded cooperative service by the
   blocked NAPI context; state order preservation and continuing normal workers.
8. **Saturated confirmation.** Give +1.96% throughput and -3.66% total busy CPU
   together, and explain that both co-primary endpoints improve.
9. **Matched-load boundary.** State strong mechanism activation, the CPU
   non-detection, and the safe cross-regime interpretation in one compact
   paragraph.
10. **Contributions.** Use findings and consequences, not section summaries.

## 9. Contribution-list alternatives

Both alternatives state what was done, what was learned, and why it matters.
The stronger version is preferred for v3.

### A. Conservative systems-paper version

1. **Receive-path diagnosis.** We characterize how WireGuard's parallel decrypt
   workers interact with one per-peer ordered-delivery consumer and separate
   the tested single-tunnel limitation from the multi-tunnel placement problem
   addressed by port-aware receive steering.
2. **Hypothesis test and redirection.** We implement two complementary
   wake-side mechanisms and show that they reduce premature polls from about
   27% to 13-15%, while direct accounting places the entire measured stock
   empty-poll population near 0.02 CE; this redirects the investigation from
   wake frequency to incomplete-head service.
3. **Blocking characterization.** We distinguish empty-queue from
   `UNCRYPTED`-head episodes and measure the latter at roughly 35-94 us on
   average in the tested rerun, identifying a longer receive-side interval to
   target without treating it as packet latency or assigning a sole cause.
4. **Mechanism design.** We introduce `wg_steal`, which lets the current
   NAPI/softirq CPU perform bounded service on the device-wide decrypt ring
   while normal workers continue and exclusive consumption and per-peer ordered
   delivery are preserved.
5. **Regime-bounded evaluation.** In randomized paired tests, `wg_steal`
   increases saturated single-tunnel throughput by 1.96% and reduces total busy
   CPU by 3.66%; at matched 3.8-Gb/s load, no favorable CPU effect is detected
   despite strong mechanism activation, bounding the demonstrated payoff.

### B. Stronger but fully defensible version

1. **We uncover a tested single-tunnel receive limitation hidden by aggregate
   multi-tunnel scaling.** Port-aware hashing spreads distinct tunnel flows and
   raises the tested eight-tunnel throughput from about 4.1 to 8.99 Gb/s, but
   one fixed outer five-tuple remains on one hardware queue and one ordered
   delivery consumer.
2. **We rule out the obvious symptom as the dominant measured cost on this
   receiver.** Two implemented wake protocols cut the premature-poll fraction
   roughly in half, yet direct accounting shows that all measured stock
   empty polls together occupy only about 0.02 CE; the negative result changes
   the research direction.
3. **We reveal the longer service opportunity behind an incomplete ordered
   head.** Classified `UNCRYPTED`-head intervals last tens of microseconds,
   redirecting the investigation from suppressing wakeups to servicing shared
   decrypt work, without claiming packet latency or a sole scheduling cause.
4. **We design and integrate bounded receive-side work stealing.** `wg_steal`
   turns the blocked NAPI/softirq context into a bounded cooperative consumer of
   the existing device ring while retaining exclusive job ownership, normal
   completion, concurrent workers, and per-peer ordered release.
5. **We demonstrate a simultaneous saturated capacity and CPU benefit, then
   identify its observed boundary.** Gate A raises throughput 1.96% and lowers
   total busy CPU 3.66%, both co-primary; Gate B strongly activates the mechanism
   but detects no favorable CPU effect at matched load, showing why activation
   alone is not evidence of aggregate benefit.

The current fifth bullet about fairness, latency, and production-safety limits
should move out of the contribution list. Identifying limitations is good
science, but it is not one of the paper's five strongest research
contributions. Those limits should remain prominent in Design, Evaluation, and
the final conclusion beat.

## 10. Gate B framing

### Why Gate B is valuable

Strong mechanism activation with no detected CPU payoff is interesting because
it separates three levels that systems papers often conflate:

1. **Code-path activation:** `wg_steal` runs and pulls about 2.32 million jobs
   per window.
2. **Internal mechanism effect:** the descriptive classified blocked-head count
   falls from about 743,942 to 10,021 per window, approximately 98.7%.
3. **User-relevant aggregate endpoint:** the primary total-CPU contrast is not
   detected in the favorable direction at the tested matched load.

Gate B therefore teaches that changing an internal state, even dramatically,
does not by itself establish an aggregate performance benefit. It strengthens
credibility because the paper does not select only the saturated campaign,
does not turn counters into endpoints, and does not interpret a confidence
interval crossing zero as equivalence.

Read with Gate A, the result supports a saturation-dependent interpretation in
the precise weak sense that the pattern is consistent with payoff becoming
detectable as the pinned receive path approaches its service limit. It does not
prove saturation as the cause, locate a threshold, show benefit only at
saturation, or estimate a treatment-by-saturation interaction. The two
campaigns differ in load control, block count, duration, and diagnostic
settings.

### How much detail belongs where

- **Introduction:** One compact paragraph: exact matched load, no detected
  favorable CPU effect, strong descriptive activation, and one sentence
  stating that this bounds the demonstrated payoff. Include either the CI or
  the exact estimate, not the full validity-gate inventory.
- **Evaluation:** Keep the full load-matching checks, endpoint hierarchy,
  estimate, CI, exact `p`, favorable-block direction, figure, counter values,
  and non-equivalence boundary. This is Gate B's evidentiary home.
- **Conclusion:** One sentence pairing activation with non-detection, followed
  by the safe cross-regime interpretation. Do not repeat the CI, `p`, all
  counter values, and all three prohibited causal inferences.

### Three possible one-paragraph framings

#### Cautious

At the exactly matched load near 3.8 Gb/s, the primary total-CPU contrast was
-0.047 CE (-1.17%), with CI95 [-0.245,+0.134] CE, and no favorable effect was
detected. Descriptive counters nevertheless show that `wg_steal` pulled about
2.32 million jobs per window and reduced the classified blocked-head count by
approximately 98.7%. The campaign therefore confirms mechanism activation but
does not establish an aggregate-CPU benefit, equivalence, or a user-visible
latency effect at this load.

#### Balanced

Gate B turns a non-detection into boundary evidence. At matched 3.8-Gb/s load,
`wg_steal` was not dormant: it pulled about 2.32 million jobs per window and
sharply changed the classified blocked-head population. Yet the primary
aggregate-CPU effect was not detected in the favorable direction. This
separates mechanism activation from performance benefit and bounds the
confirmed payoff to the saturated campaign, while leaving open effects that
the eight-block confidence interval cannot exclude.

#### Strong but safe

Gate B reveals the operating-regime question that Gate A alone cannot answer:
bounded stealing can transform internal receive-path behavior without a
detectable aggregate-CPU payoff at the tested matched load. The mechanism pulls
millions of jobs and lowers the descriptive classified count by about 98.7%,
but the primary CPU interval spans both benefit and cost. Together with the
saturated confirmation, this pattern is consistent with cooperation paying off
as the pinned path loses headroom; it is not a causal saturation test or a
threshold result.

The **balanced** framing is recommended for the Introduction and Conclusion.
The **cautious** framing belongs in Evaluation. The **strong but safe** framing
is useful for talks and for the cross-regime discussion when its final boundary
sentence remains attached.

## 11. Conclusion structure

### Diagnosis of the current Conclusion

| Question | Verdict |
|---|---|
| Does it restate the audit instead of delivering a message? | **Partly yes.** It walks through every qualification in sequence, which is accurate but report-like. |
| Does it repeat too many limitations? | **Yes.** Causal decomposition, threshold, interaction, budget accounting, peer locality, platform breadth, and latency all appear in a short conclusion. |
| Does it emphasize the strongest result? | **Not enough.** It says throughput rose and CPU fell but omits the 1.96% and 3.66% values and does not explain why simultaneous improvement matters. |
| Does it clearly state what was discovered? | **Yes, but softly.** Execution-order inversion and frequent-but-cheap polls are present. The deeper discovery is that the visible wake symptom was not the dominant measured cost. |
| Does it state the next technical challenge? | **Yes.** CPU-time accounting, fairness, cross-platform validation, and valid latency measurement are concrete. |
| Does it leave a memorable takeaway? | **No.** The last sentence is another limitation. The reader should leave with the lesson that a serialized delivery context can cooperate with parallel workers, but the value of that cooperation depends on operating headroom. |

### Recommended five-paragraph or five-sentence structure

| Beat | Content to carry | Boundary to retain |
|---|---|---|
| 1. Discovery | Parallel decrypt completion and ordered release create a progress conflict in the tested single-tunnel path that multi-tunnel steering does not remove. | Correct ordering is not a bug; do not universalize the placement configuration. |
| 2. Rejected hypothesis | The two wake mechanisms remove many premature polls, but direct accounting shows the whole measured population is only about 0.02 CE; the visible symptom is not the dominant measured cost on this receiver. | Do not call wake fixes redundant or claim premature polling never matters. |
| 3. Mechanism | The negative result redirects the work to `wg_steal`, a bounded cooperative path that services the shared decrypt ring while preserving exclusive ownership and ordered delivery. | Keep per-pass semantics, continuing workers, and prototype scope. |
| 4. Result and boundary | At saturation, throughput rises 1.96% while total busy CPU falls 3.66%; at matched 3.8 Gb/s, strong activation produces no detected favorable CPU effect. | State that the cross-regime pattern is consistent with, not proof of, a near-limit payoff. |
| 5. Next step and takeaway | A production-oriented design needs time-based accounting, peer-aware fairness, scheduler-latency testing, and cross-platform validation; the general lesson is to measure and empower the serialized progress point rather than optimize the loudest event. | Make no user-visible latency or production-safety claim. |

The final rhetorical position should be the systems lesson or the next
mechanism challenge, not a list of prohibited inferences.

## 12. Strong-language vocabulary

### Preferred strong research verbs

| Verb | Safe use in this paper |
|---|---|
| **uncover** | The tested single-tunnel limitation that aggregate multi-tunnel scaling can hide. |
| **reveal** | The conflict between parallel completion and ordered release; the activation-versus-benefit distinction in Gate B. |
| **isolate** | Multi-tunnel placement from the single-tunnel receive path; empty-poll cost from longer incomplete-head intervals. |
| **rule out** | Premature polling as the dominant measured CPU cost on the tested receiver, not as a possible cost everywhere. |
| **demonstrate** | Gate A's simultaneous favorable co-primary effects; source-level mechanism activation in Gate B. |
| **establish experimentally** | The Gate A effects in the tested saturated campaign, with all regime qualifiers attached. |
| **redirect** | The negative poll-cost result redirecting the investigation toward incomplete-head service. |
| **integrate** | `wg_steal` into WireGuard's existing ring, completion, and ordered-delivery paths. |
| **expose** | A serialized progress point hidden behind aggregate worker parallelism. |
| **identify** | The observed boundary of the demonstrated benefit and the remaining production questions. |
| **validate** | That the wake-side mechanisms remove their targeted event and that `wg_steal` activates; not that they produce universal benefit. |
| **design** | The two wake protocols and bounded receive-side stealing mechanism. |
| **preserve** | Exclusive ring ownership and the existing per-peer ordered release path at source level. |
| **bound** | The demonstrated performance claim with Gate B and the per-pass work with `wg_steal=4`. |

### Words and phrases to avoid

- breakthrough
- groundbreaking
- revolutionary
- game-changing
- definitive
- universally
- solves WireGuard
- proves saturation
- fundamental bottleneck
- eliminates the bottleneck
- fixes WireGuard ordering
- production-ready
- formally safe
- first-ever
- optimal budget
- zero effect
- equivalent treatments
- latency improvement

### Weak or unnecessarily neutral language in the current paper

The paper does not use "merely", "simply", or "modest", which is good. Its main
underclaiming comes from neutral verbs and vague evaluative adjectives:

- **"characterizes", "separates", "introduces", "reports"** in the contribution
  list describe document actions. Replace them, where supported, with
  **uncovers**, **rules out**, **reveals**, **designs and integrates**, and
  **demonstrates**.
- **"The small empty-poll cost redirected..."** weakens a decisive measured
  pivot. Prefer the number: **"The 0.02-CE empty-poll result redirected..."**
- **"a small detected CPU reduction"** in the secondary wake-only result is
  less informative than the existing quantified -0.62% and adjusted `p`.
- **"The stolen work appears to pay off..."** is both vague and interpretive.
  The guardrail wording is stronger and more precise: **"The cross-regime
  pattern is consistent with a detectable payoff..."**
- **"It reports paired saturated and matched-load confirmations"** hides what
  was learned. State the simultaneous Gate A benefit and Gate B non-detection.
- **"The mechanism was active"** is weaker than the supported statement that
  descriptive counters **demonstrate mechanism activation and a sharply changed
  blocked-head population**.

### Hedging that must remain

Do not remove or weaken:

- **may remain pending**, because not every blocked head is proven to have its
  own job available in the ring;
- **consistent with**, for the cross-regime interpretation;
- **no favorable effect was detected**, for Gate B;
- **approximately / about / roughly**, where values come from descriptive or
  racy counters;
- **suggests**, where the mechanism trade is interpreted rather than tested
  causally;
- **source-level safety argument**, rather than formal proof;
- **research prototype**, rather than deployment-ready mechanism;
- **not packet or application latency**, for classified episode duration; and
- **tested receiver / tested configuration / saturated single-tunnel regime**,
  wherever scope protects external validity.

The phrase **"only about 0.02 CE"** is not harmful hedging. It is a useful
quantitative contrast, provided it remains scoped to the measured population
and tested receiver.

## 13. Risks of overselling

| Risk | Why it is tempting | Why it is unsupported | Required boundary |
|---|---|---|---|
| Calling the limitation hidden or fundamental without scope | Multi-tunnel steering reaches about 9 Gb/s while one tunnel remains near a pinned receive path. | Only one outer-flow configuration and limited software steering alternatives were tested. | "Tested single-tunnel limitation hidden by aggregate multi-tunnel scaling." |
| Claiming first discovery of execution-order inversion | The term gives the story a memorable conceptual center. | The closest cited WireGuard work also discusses execution-order inversion under a different attribution and intervention. | Claim this paper's characterization and intervention, not priority over the phenomenon. |
| Assigning worker scheduling as the sole cause | `wg_steal` services shared work and improves Gate A. | Classified duration combines queueing, scheduling, and crypto; a stolen job may not be the blocked head. | "Pending work may remain"; do not causally decompose the full interval. |
| Saying wake fixes failed or are redundant | They do not produce a detected throughput gain and the measured events are cheap. | They strongly reduce their targeted event; a cheap population on this receiver is not universal redundancy. | "They work as intended, but the targeted events are cheap on this receiver." |
| Turning 35-94 us into latency | The values are much larger than empty-poll duration. | They are classified blocked episodes from lightweight counters, not packet or application latency. | Keep the explicit non-latency label wherever the values appear. |
| Describing `wg_steal=4` as four workers or four jobs per poll | "Four" is memorable and easy to simplify. | It is at most four successful consumes per pass; a poll can enter multiple passes and jobs may be unavailable. | State "per pass" and "current NAPI/softirq CPU." |
| Implying the stolen job is the blocked head | The mechanism is motivated by an incomplete head. | The ring is device-wide and a stolen job may belong to another peer. | Describe cooperative shared-ring service, not head-specific rescue. |
| Generalizing Gate A | Both co-primary results are statistically favorable. | One platform, kernel, NIC family, topology, budget, and saturated single-tunnel workload were tested. | Carry the full regime and platform scope near headline results. |
| Treating simultaneous throughput and CPU movement as causal proof | The combination is strong and counterintuitive. | The experiment confirms endpoint effects but does not isolate which internal pathway causes them. | Claim the simultaneous observed effects, not a complete causal explanation. |
| Calling Gate B a null or equivalence result | Its mean estimate is favorable and mechanism counters are dramatic. | The CI spans moderate saving and small cost, with only eight paired blocks. | "No favorable effect was detected at the tested matched load." |
| Proving saturation dependence or a threshold | Gate A is near 0.99 softirq CE and Gate B near 0.81-0.86 CE. | The campaigns differ in several design dimensions and are not an interaction test. | "The pattern is consistent with"; no threshold, causality, or exclusivity. |
| Converting mechanism activation into benefit | Gate B pulls millions of jobs and cuts the descriptive classified count about 98.7%. | Counters are descriptive, racy, and not performance or latency endpoints. | Separate activation, internal-state change, and endpoint effect. |
| Claiming independent replication | There are two randomized paired campaigns. | Both ran on the same CloudLab instantiation after controlled resets. | Call them paired confirmations, not fresh-node replications. |
| Claiming production relevance too strongly | Source-level ownership and ordering arguments are solid, and soaks show no relevant failure. | CPU-time accounting, fairness, scheduler latency, cross-version behavior, and user-visible latency remain unvalidated. | "Research prototype" plus explicit production requirements. |

## 14. Recommended narrative spine

The v3 story should be organized around one causal sequence of research
decisions, not around the order in which paper sections or experiments exist:

1. **Normal scaling works - until the unit of steering stops dividing.**
   Port-aware hashing distributes many tunnels, but the tested fixed outer flow
   and its ordered consumer remain one receive path.
2. **Parallelism creates a progress conflict at ordered release.** A follower
   can complete first, while the single consumer correctly refuses to pass an
   incomplete head.
3. **The visible symptom suggests an obvious hypothesis.** Non-head
   completions wake polls that deliver nothing.
4. **The hypothesis is taken seriously in code.** Two complementary wake-side
   mechanisms suppress the consumer and gate the producer.
5. **The mechanisms work, but the hypothesis does not explain the cost.** They
   remove many premature polls; all measured stock empty polls together occupy
   only about 0.02 CE.
6. **The negative result redirects the investigation.** Incomplete-head
   intervals last tens of microseconds, revealing a longer opportunity to
   service pending work without claiming a sole cause or latency result.
7. **The new idea is cooperation at the serialized progress point.**
   `wg_steal` lets the blocked NAPI context consume a bounded amount of shared
   decrypt work through the existing ownership, completion, and ordered-release
   paths.
8. **The saturated result is the payoff.** In Gate A, bounded stealing raises
   the tested throughput ceiling by 1.96% while reducing total busy CPU by
   3.66%; both prespecified co-primary endpoints improve.
9. **The matched-load result defines the observed boundary.** Gate B shows
   strong activation and internal-state change but no detected favorable CPU
   effect at 3.8 Gb/s.
10. **The systems lesson is broader than the percentage.** Optimize the
    serialized progress point only after measuring the cost of the visible
    symptom, and evaluate a cooperative mechanism in the regimes where service
    headroom differs.

### Narrative hierarchy to preserve

- **Problem:** parallel execution versus serialized ordered progress.
- **Surprise:** the frequent event is not the expensive one.
- **Pivot:** change who can service work, not only when the consumer wakes.
- **Mechanism:** bounded receive-side cooperation with ordering preserved.
- **Payoff:** simultaneous saturated throughput increase and CPU reduction.
- **Boundary:** activation without detected matched-load CPU benefit.
- **Next question:** which measured service-headroom regimes, budgets, and
  fairness policies make this cooperation worthwhile and production-safe?

### One-sentence story test

If a revised title, abstract, Introduction, contribution list, or Conclusion
cannot be summarized by the sequence **conflict -> tested hypothesis ->
measured rejection -> design pivot -> bounded mechanism -> saturated payoff ->
matched-load boundary**, it has drifted away from the strongest supported
story.

**READY FOR V3 STORY SYNTHESIS — AGENT 1**
