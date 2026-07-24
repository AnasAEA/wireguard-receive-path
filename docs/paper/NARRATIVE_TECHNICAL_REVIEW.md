# Narrative Technical Review

## Review scope

- **Reviewed base:** `db6ef33ff6aaf6bba562120eb16075bbff72bd9e`
- **Review branch:** `paper/narrative-tech-review`
- **Narrative files reviewed in full:** `paper/02-introduction.tex`,
  `paper/03-background-motivations.tex`, `paper/06-related.tex`, and
  `paper/07-conclusion.tex`.
- **Conceptual figures inspected from source and rendered PDF:**
  `c1_recv_overview`, `c2_eoi_timeline`, `c3_stock_vs_steal`, and
  `c4_investigation`.
- **Technical evidence read:** `docs/paper/CLAIM_EVIDENCE_MATRIX.md`,
  `docs/paper/EXPERIMENT_INVENTORY.md`,
  `docs/paper/SCIENTIFIC_GUARDRAILS.md`, `docs/paper/TERMINOLOGY.md`,
  `paper/04-contributions.tex`, `paper/05-evaluation.tex`, all files under
  `paper/tables/`, `docs/cloudlab/CLOUDLAB_EXPERIMENTS_LOG.md`, and
  `docs/cloudlab/RECEIVE_PATH_FINDINGS.md`.
- **Implementation inspected:** `build/wg515-trigger/main.c`,
  `build/wg515-trigger/peer.c`, `build/wg515-trigger/peer.h`,
  `build/wg515-trigger/queueing.h`, and
  `build/wg515-trigger/receive.c`.
- **Literature inspected:** the full Mounah et al. paper in
  `Documents Read/systor25-cmounah.pdf`; the primary papers or official
  publication pages for all Related Work citations; and the official Linux
  NAPI, receive-scaling, workqueue, and padata documentation.
- **Out of scope and unchanged:** `report/`, `paper/main.tex`,
  `paper/abstract.tex`, `paper/04-contributions.tex`,
  `paper/05-evaluation.tex`, `paper/tables/`,
  `paper/figures/generated/`, `scripts/paper/`, and the authoritative evidence
  documents listed above.

## Issue count

| Severity | Count | Disposition |
|---|---:|---|
| BLOCKER | 0 | None found |
| MAJOR | 10 | All corrected |
| MINOR | 6 | All corrected |
| COSMETIC | 1 | Corrected |

## Issue ledger

| ID | Severity | Original wording or representation | Technical concern | Corrected wording or representation | Evidence/source | Final disposition |
|---|---|---|---|---|---|---|
| NR-01 | MAJOR | “Ordered delivery is a protocol requirement.” | The audited code establishes a correctness property of WireGuard's per-peer receive implementation; it does not establish a general UDP/IP protocol-ordering requirement. | “Preserving the per-peer queue order is a correctness property of this receive path.” | `queueing.h:162-181`; `receive.c:521-556`; `wg_prev_queue_peek()` | Corrected in Introduction. |
| NR-02 | MAJOR | The delivery consumer is “runnable,” ring work is “owned by a different scheduling path,” and the poll “sits idle.” | A job still in the shared ring is not worker-owned. On an incomplete head the poll reaches completion; it is not a sleeping or continuously runnable object. | The delivery context encounters an ordering barrier while work remains available through the workqueue path; the poll completes without delivery. | `receive.c:521-576,618-737`; `ptr_ring_consume_bh()` at `receive.c:586,746` | Corrected in Introduction, Background, Conclusion, and C3. |
| NR-03 | MAJOR | One tunnel is universally bound to one receive core, “no matter how many cores,” and the core “is the binding resource.” | Evidence covers the tested fixed outer five-tuple and hashing configuration. Near-one-CE RX/softirq occupancy supports an interpretation, not a universal steering theorem or causal proof. | Scoped the queue mapping to the tested outer-flow hash; reported near-one-CE softirq occupancy separately; described binding as a consistent interpretation. | Claim matrix C3/C19; `paper/05-evaluation.tex:64-91,300-312`; Linux scaling documentation | Corrected in Introduction, Background, Related Work, and Conclusion. |
| NR-04 | MAJOR | “The head is not slow to decrypt; it is slow to be scheduled onto a worker.” | The episode classifier measures time from a zero-delivery poll to a productive poll. It does not decompose queueing, worker scheduling, in-progress crypto, and wake timing. | Incomplete-head intervals are much longer than empty polls and are consistent with delayed service of pending decrypt work; worker scheduling is not isolated as the sole cause. | Claim matrix C8; `receive.c:458-500,642-656`; E11-C artifacts identified in `EXPERIMENT_INVENTORY.md` | Corrected in Introduction, Background, and Conclusion. |
| NR-05 | MINOR | Delay-sweep behavior “confirms” causality, and wake fixes imply that no benefit “follows.” | Dose response is exploratory mechanism evidence. The campaign supports a platform-scoped non-detection, not a universal absence of benefit or redundancy. | Used “consistent with the intended mechanism” and “we detect no throughput or aggregate-CPU benefit ... on this platform.” | Claim matrix C4-C7; Scientific Guardrails | Corrected in Introduction and Background. |
| NR-06 | MAJOR | Softirq described as a generically “high-priority” context, and NAPI described as if the kernel always masks and repeatedly runs the poll. | Normal NAPI usually runs in software-interrupt context and cannot sleep, but the driver normally controls masking; threaded NAPI also exists. “High priority” is not a generally safe scheduler description. | Described normal software-interrupt execution, non-sleeping poll semantics, driver masking, budget exhaustion, and repolling. | Linux NAPI documentation, `https://docs.kernel.org/networking/napi.html` | Corrected in Background. |
| NR-07 | MAJOR | The device ring “chooses which CPU decrypts,” “assigns” a packet to any available worker, and packets are “dispatched” to workers. | Enqueue selects a CPU round-robin and queues that CPU's per-CPU work item. Workers then consume from one shared ring and may drain multiple entries; a scheduled CPU does not reserve a packet. | Distinguished CPU selection for a work item from exclusive ring consumption of a particular packet. | `queueing.h:130-136,162-182`; `receive.c:740-753` | Corrected in Background, Related Work, and C1. |
| NR-08 | MAJOR | Mounah et al. improve “the same receive path” by generically changing where deferred receive processing executes or by “relocating” the work that this paper steals. | Their many-client WireGuard study moves NAPI/GRO execution from softirq to kthreads or workqueues. It does not move decrypt workers or steal ordered-head work. | Described their workload, priority-imbalance diagnosis, and NAPI/GRO execution-context change; contrasted it with retaining softirq NAPI and servicing ring work. | Full primary paper; DOI `10.1145/3757347.3759133` | Corrected in Introduction and Related Work. |
| NR-09 | MAJOR | XDP called a kernel-bypass design that avoids the stack entirely. | XDP is an in-kernel early receive hook. Programs may drop, transmit, redirect, or pass packets to the conventional stack. The claimed interoperability/isolation contrast was not supported by the cited passage. | Described early in-kernel processing and action-dependent stack avoidance; removed the unsupported contrast. | Høiland-Jørgensen et al., CoNEXT 2018, DOI `10.1145/3281411.3281443` | Corrected in Related Work. |
| NR-10 | MINOR | padata “restores order through a dedicated serialization stage.” | The official interface farms jobs to CPUs and optionally preserves submission order through deferred serialization callbacks; the evaluated WireGuard code does not use padata. | Used the official callback terminology and made the implementation distinction explicit. | Linux padata documentation, `https://www.kernel.org/doc/html/latest/core-api/padata.html` | Corrected in Related Work. |
| NR-11 | MINOR | `wg_steal` characterized as close to flat combining. | Flat combining serializes concurrent data-structure operations under a combiner. The analogy obscured the more relevant distinctions: shared-ring consumption, an ordering stall, and a softirq per-pass bound. | Removed the analogy and its unused citation; retained the direct contrast with classic deque-based work stealing. | Hendler et al., SPAA 2010, DOI `10.1145/1810479.1810540`; implementation audit | Corrected in Related Work and bibliography. |
| NR-12 | MAJOR | C1 showed one “RX/NAPI poll” both ingesting packets from the NIC and consuming the per-peer ordered queue; it also said the ring assigns CPUs. | NIC ingress NAPI/UDP receive and WireGuard's per-peer ordered-delivery NAPI poll are distinct stages. The ring is a shared consumption source, not a scheduler. | Split ingress NAPI/UDP receive from the per-peer WireGuard NAPI consumer; showed enqueue publication to both structures and worker consumption from the ring. | `peer.c:56-59`; `queueing.h:162-182`; `receive.c:503-556,740-753` | Corrected and rerendered C1. |
| NR-13 | MINOR | C2 labeled the head “still encrypted.” | The tested state is `PACKET_STATE_UNCRYPTED`, meaning completion is not yet published; the job may be pending or in progress. | Labeled the head “incomplete.” | `receive.c:522-524`; `queueing.h:168,225` | Corrected and rerendered C2. |
| NR-14 | MAJOR | C3's steal arrow pointed from the CPU into the ring, numbered four apparent jobs beside the ring, and could imply direct head selection or four workers. | The current NAPI CPU consumes sequentially from the ring. The budget counts successful consumes per pass, fewer may be available, any peer's job may be returned, workers continue, and a poll may execute multiple passes. | Reversed the ring-to-CPU consume arrow; replaced four apparent workers/jobs with a successful-consume sequence; separated head recheck from ring selection; made per-pass and cross-poll-invocation semantics explicit in the caption. | `receive.c:576-609`; `paper/04-contributions.tex:94-164` | Corrected and rerendered C3. |
| NR-15 | MINOR | C4 said pending decrypt work is “behind” the blocked head. | Ring jobs are device-wide and are not ordered behind that peer's head; a stolen job may belong to another peer. | “Services pending decrypt work while ordered delivery is blocked.” | `receive.c:580-594`; device-wide `decrypt_queue.ring` | Corrected and rerendered C4. |
| NR-16 | MINOR | Mounah entry omitted pages and DOI and did not preserve author diacritics; padata was dated 2024. | Primary metadata gives pages 167--173 and DOI `10.1145/3757347.3759133`; the padata document is dated May 2020. | Updated author spelling, pages, DOI, and padata year; removed unused flat-combining entry. | Primary paper front matter; official kernel documentation | Corrected in `paper/reference.bib`. |
| NR-17 | COSMETIC | Corrected C1/C3 annotations overlapped in the first review render; C4 auto-hyphenated short labels. | The diagrams were technically corrected but not publication-readable at column scale. | Simplified redundant annotations, moved labels, and inserted explicit line breaks. | Poppler renders at 180 dpi | Corrected and visually rechecked. |

## Numerical and scientific-claim audit

- The Introduction retains Gate A throughput and total busy CPU as the two
  co-primary endpoints: `+1.96%` throughput and `-3.66%` total busy CPU.
- Efficiency is not promoted to a primary endpoint in the reviewed narrative.
- Gate B remains a non-detection: `-1.17%`, CI95
  `[-0.245,+0.134]` CE, favorable in `3/8` blocks. No equivalence or proof of
  absence is claimed.
- The approximately `98.7%` reduction in classified blocked-head counts and
  approximately `2.32 million` pulls per window are explicitly identified as
  descriptive mechanism counters.
- Wake-side values (`27%` to `13--15%`), empty-poll accounting
  (approximately `0.02` CE), and classified episode means
  (approximately `35--94 us`) match the claim matrix.
- Near-one-CE RX/softirq occupancy is reported as an observation. The
  binding-resource and cross-regime statements are explicitly interpretations
  consistent with the evidence, not established causal interactions.
- No user-visible latency, equivalence, wake-fix redundancy, causal saturation,
  or production-safety claim remains in the reviewed files.

## Literature verification

| Key | Verification source | Metadata/prose disposition |
|---|---|---|
| `salim2001beyond` | Official USENIX ALS '01 paper page and proceedings | Authors, title, venue, year, and pages 165--172 retained. |
| `pesterev2012affinity` | Primary author-hosted EuroSys '12 PDF at MIT CSAIL | Authors, title, pages 337--350, and DOI `10.1145/2168836.2168870` retained; prose limited to connection locality/placement. |
| `blumofe1999` | Journal paper and Cilk publication archive | JACM 46(5), pages 720--748, DOI `10.1145/324133.324234` retained. |
| `frigo1998cilk` | Primary Cilk-5 paper | PLDI '98, pages 212--223, DOI `10.1145/277650.277725` retained. |
| `hendler2010flat` | Primary SPAA '10 publication, pages 355--364, DOI `10.1145/1810479.1810540` | Verified, then removed because the flat-combining analogy was unnecessary and potentially misleading. |
| `hoiland2018xdp` | Primary CoNEXT '18 paper | Metadata retained; prose corrected to describe an in-kernel early receive hook with pass/drop/transmit/redirect actions. |
| `linux-padata` | Official Linux kernel documentation | Prose corrected to optional ordered serialization callbacks; bibliography year corrected to 2020. |
| `mounah2025` | Full SYSTOR '25 primary paper and HAL record | Authors, pages 167--173, and DOI added; mechanism description corrected as above. |

## Resolved source comments

1. **`% EVIDENCE REVIEW:` in `paper/02-introduction.tex`**  
   Verified the headline results against
   `docs/paper/CLAIM_EVIDENCE_MATRIX.md` C11, C12, C17, and
   `paper/tables/confirmation_results.tex`. The paragraph now states the Gate A
   co-primary hierarchy, Gate B CI and `3/8` direction count, and the
   descriptive status of the mechanism counters. The comment was removed.

2. **`% TECHNICAL REVIEW:` in `paper/06-related.tex`**  
   Read the complete Mounah et al. primary paper. The original generic
   “same receive path” description was replaced by the exact NAPI/GRO
   softirq-to-kthread/workqueue change and a direct contrast with
   `wg_steal`. The matching Introduction sentence was corrected. The comment
   was removed.

## Figure dispositions

- **C1 receive overview — corrected.** It now distinguishes NIC ingress
  NAPI/UDP receive from the per-peer WireGuard NAPI consumer and represents the
  device ring as a shared source consumed by scheduled workers.
- **C2 inversion timeline — corrected.** The ordered head is labeled
  “incomplete,” avoiding an unsupported claim about whether its job is queued
  or executing. The timeline remains an illustrative completion-order
  inversion, not a causal delay decomposition.
- **C3 stock versus steal — corrected.** The consume arrow, ownership,
  any-peer behavior, sequential single-CPU execution, per-pass budget,
  early-stop behavior, normal-worker concurrency, ordered delivery, and
  possible multiple passes per poll are now explicit.
- **C4 investigation — corrected.** The final step targets device-wide pending
  work while delivery is blocked, not work notionally “behind” a peer head.

No conceptual figure was rejected.
