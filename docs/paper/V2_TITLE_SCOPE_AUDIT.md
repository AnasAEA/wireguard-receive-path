# V2 title-scope audit

The title must cover the paper's diagnostic progression as well as its final
mechanism. It must not imply that worker scheduling alone was isolated as the
cause of the measured incomplete-head intervals.

| Candidate | Strengths | Weaknesses | Scope coverage | Potential overclaim |
|---|---|---|---|---|
| **1. Diagnosing WireGuard Receive-Path Bottlenecks: From Receive Steering to Bounded Work Stealing** | Names the system, diagnostic purpose, first placement result, and final intervention. Reads as a systems-paper title. | Longer than the other candidates. “Bottlenecks” is plural and therefore relies on the paper clearly scoping each measured regime. | Covers steering, the single-tunnel investigation, wake-side diagnosis, incomplete-head measurement, and stealing. | Low. It does not say that scheduling was the sole cause or that stealing solves every receive bottleneck. |
| **2. Execution-Order Inversion in WireGuard: Diagnosis, Measurement, and Bounded Work Stealing** | Centers the precise concurrency phenomenon and separates diagnosis from intervention. | Understates the receive-steering result that motivates the single-tunnel focus. | Strong coverage after steering; weaker coverage of the opening placement result. | Low, provided “execution-order inversion” remains carefully defined. |
| **3. Diagnosing and Mitigating Ordered-Delivery Stalls in WireGuard** | Concise and technically recognizable. | Omits receive steering and the wake-side negative result; “mitigating” makes the title mechanism-centered. | Covers the central stall and intervention, but not the full investigative range. | Moderate: could suggest broader mitigation than the tested configurations establish. |
| **4. From Premature Polls to Bounded Work Stealing: Diagnosing WireGuard’s Receive Path** | Captures the key change in hypothesis and has a clear narrative. | Gives a low-level symptom unusual prominence and omits receive steering. | Covers wake-side diagnosis through stealing, but not the first placement stage. | Low scientifically, but it could mislead readers about the paper's starting point. |

## Decision

Selected:

> **Diagnosing WireGuard Receive-Path Bottlenecks: From Receive Steering to
> Bounded Work Stealing**

Candidate 1 best matches the complete paper. “From Receive Steering” names the
multi-tunnel placement result; “to Bounded Work Stealing” identifies the final
mechanism without making it the whole paper; and “Diagnosing” includes the
wake-side experiments, empty-poll accounting, incomplete-head classification,
and cross-regime evaluation.

The old alternative *Workqueue Scheduling Overhead in WireGuard* remains
unsuitable. The instrumentation does not decompose the incomplete-head interval
well enough to identify worker scheduling as its sole cause.
