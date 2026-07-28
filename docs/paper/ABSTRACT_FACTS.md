# Abstract facts

This inventory contains evidence-qualified building blocks, not a prose
abstract.

## A. Problem

| Verified sentence | Evidence path | Article location | Status | Forbidden stronger wording |
|---|---|---|---|---|
| WireGuard publishes each received data packet to both a per-peer arrival-order queue and a device-wide decrypt ring, allowing parallel decryption while delivery advances only from the ordered queue head. | `build/wg515-trigger/queueing.h:162-182`; `build/wg515-trigger/receive.c:503-556,740-753` | Sections 2.1--2.2 and 3.1 | Source-level mechanism statement | UDP or IP generally requires ordered delivery; the device ring preserves delivery order. |
| A later packet can complete before an incomplete ordered head, so a receive-poll invocation can make no delivery progress while decrypt jobs may remain pending in the shared ring. | `build/wg515-trigger/receive.c:503-609`; `docs/paper/CLAIM_EVIDENCE_MATRIX.md` C8 | Sections 1, 2.3, and 3.2 | Source-level mechanism plus descriptive classifier evidence | The complete interval was proven to be worker-scheduling delay; every blocked episode has a pending copy of the head in the ring. |

## B. Mechanism

| Verified sentence | Evidence path | Article location | Status | Forbidden stronger wording |
|---|---|---|---|---|
| After the ordered-delivery loop encounters an `UNCRYPTED` head, the current NAPI/softirq CPU may consume a job from the device-wide decrypt `ptr_ring` with the same locked primitive as a normal worker and decrypt it synchronously. | `build/wg515-trigger/receive.c:503-609,740-753` | Sections 3.4--3.5 | Source-level design statement | A new worker or decryption core is created; the stolen job is necessarily the blocked head. |
| With `wg_steal=4`, one steal pass successfully consumes at most four jobs; fewer may be available, a job may belong to another peer, and the same poll may later enter another pass. | `build/wg515-trigger/receive.c:576-609`; `docs/paper/SCIENTIFIC_GUARDRAILS.md` | Sections 2.5 and 3.6; Figure 4 | Source-level budget semantics | Four workers, four cores, four guaranteed jobs, or four jobs per complete poll. |
| Normal decrypt workers continue in parallel, stolen jobs use WireGuard's normal completion path, and final delivery still advances through the per-peer ordered queue. | `build/wg515-trigger/receive.c:586-609,740-753`; `build/wg515-trigger/queueing.h:218-228` | Sections 3.4--3.5 | Source-level ownership and ordering argument | Stealing bypasses ordering or allows a worker and NAPI to process the same ring element. |

## C. Experimental platform

| Verified sentence | Evidence path | Article location | Status | Forbidden stronger wording |
|---|---|---|---|---|
| The experiments used two CloudLab c220g2 nodes with dual Intel Xeon E5-2660 v3 processors, 40 hardware threads, Intel X520 10-GbE, Ubuntu 22.04, and Linux 5.15.0-177. | `docs/cloudlab/CLOUDLAB_EXPERIMENTS_LOG.md`; campaign metadata under `data/cloudlab/` | Section 4.1 | Experimental-scope statement | Results generalize to other CPUs, NICs, kernels, or deployment topologies. |

## D. Gate A result

| Verified sentence | Evidence path | Article location | Status | Forbidden stronger wording |
|---|---|---|---|---|
| In the 12-block uncapped saturated single-tunnel confirmation, steal4 versus off increased throughput by 1.96% (exact p=0.0103; 9/12 favorable) and reduced total busy CPU by 3.66% (p=0.000488; 12/12 favorable), the two co-primary endpoints; secondary derived efficiency increased by 5.83% (p=0.000488; 12/12 favorable). | `data/cloudlab/confirm_20260716_090437.analysis.txt`; `data/cloudlab/confirm_20260716_090437.csv.percore` | Section 4.7; Figure 9; Table 3 | Confirmatory co-primary results plus secondary derived endpoint | The effects hold at every load; efficiency was a third primary endpoint; the campaign is independent fresh-node replication. |

## E. Gate B result

| Verified sentence | Evidence path | Article location | Status | Forbidden stronger wording |
|---|---|---|---|---|
| In the eight-block matched-load campaign, delivered loads spanned 3.8012--3.8027 Gb/s and the primary steal4-minus-off total-CPU contrast was -0.047 CE (-1.17%), CI95 [-0.245,+0.134] CE, exact p=0.6562, favorable in 3/8 blocks; no favorable CPU effect was detected at this tested load. | `data/cloudlab/fixedload_cpu_20260718_024625.analysis.txt`; `data/cloudlab/fixedload_cpu_20260718_024625.csv`; `.meta`; `.percore` | Section 4.8; Figure 10; Table 3 | Confirmatory primary non-detection with validity evidence | No effect exists; treatments are equivalent; the confidence interval proves absence. |

## F. Interpretation

| Verified sentence | Evidence path | Article location | Status | Forbidden stronger wording |
|---|---|---|---|---|
| Gate A operated near 0.99 softirq CE whereas Gate B condition means were approximately 0.81--0.86 softirq CE; the cross-regime pattern is consistent with stealing producing a detectable payoff as the pinned receive path approaches its processing limit. | `data/cloudlab/confirm_20260716_090437.csv.percore`; `data/cloudlab/fixedload_cpu_20260718_024625.analysis.txt`; `docs/cloudlab/CLOUDLAB_EXPERIMENTS_LOG.md` Finding 10 | Sections 4.9 and 6 | Descriptive cross-regime interpretation | Saturation caused the effect; a threshold or treatment-by-saturation interaction was established; stealing works only at saturation. |

## G. Limitations

| Verified sentence | Evidence path | Article location | Status | Forbidden stronger wording |
|---|---|---|---|---|
| The closed-loop Sockperf smoke is withdrawn, and the evidence supports no user-visible latency claim. | `data/cloudlab/fixedload_smoke_20260717_030207*`; `docs/paper/CLAIM_EVIDENCE_MATRIX.md` C20 | Section 4.10 | Invalid/withdrawn latency evidence | Any latency improvement, regression, or equivalence claim. |
| Gate A and Gate B differ in load control, block count, duration, and diagnostic settings, so their comparison is not a formal interaction test and does not establish saturation as the cause of their different estimates. | Gate A and Gate B artifacts above; `docs/paper/SCIENTIFIC_GUARDRAILS.md` | Sections 4.9--4.10 and 6 | Descriptive interpretation boundary | A causal saturation claim, threshold, or benefit only at saturation. |
| The implementation is a research prototype: absence of relevant failures in the tested campaigns and soaks does not establish production safety. | `data/cloudlab/soak_20260710_0349.csv`; `data/cloudlab/soak_20260715_0530.csv`; campaign dmesg sidecars | Sections 3.7, 4.10, and 6 | Descriptive soak/safety evidence | Production-safe, formally verified, or broadly validated. |

## H. Candidate contribution sentence

| Verified sentence | Evidence path | Article location | Status | Forbidden stronger wording |
|---|---|---|---|---|
| `wg_steal` is a bounded receive-side mechanism that lets a WireGuard ordered-delivery context service pending device-ring decrypt work while preserving exclusive consumption and the existing per-peer delivery order. | `build/wg515-trigger/receive.c:503-609,740-753`; `build/wg515-trigger/queueing.h:162-182,218-228` | Sections 3.4--3.6 | Source-level contribution statement | A general-purpose scheduler, an ordering bypass, a formal proof of all safety properties, or a production-ready optimization. |
