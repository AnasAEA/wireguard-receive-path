# Final scientific audit

## Audit identity and scope

- **Audited base:** `303c1c0332ae2abc1fb12b0598b82e0ae36fa143`
  (`paper/final-language`)
- **Verified integration ancestor:**
  `059ca9ac99c7fde1425963273b87e879d2a509b4`
  (`paper/integration`)
- **Audit branch:** `paper/final-scientific-audit`
- **Method:** read-only source, evidence, implementation, build, and visual
  review before any edit; then only confirmed scientific or grammatical
  corrections in authorized files.

The audit read the complete paper source, bibliography, tables, conceptual and
quantitative figures, all required evidence and review documents, and the
relevant receive-path implementation. The unchanged base was compiled and all
13 pages were read in two-column order before edits.

## Read-only findings before edits

The malformed phrase quoted in the coordinator report,
“Normal decrypt workersstill advances only through the existing per-peer
ordered queue,” **does not exist in the committed file**. The committed
sentence was grammatically complete: normal decrypt workers continue in
parallel, and delivery still advances through the ordered queue. The corruption
occurred only in the pasted report.

The committed files did contain the following confirmed issues:

1. **Abstract claim scope:** “the receive poll stalls ... wasting the receive
   core ... while pending decrypt jobs remain” could imply that a poll
   invocation stays occupied, that a receive core is proven wasted, and that
   pending ring work exists in every incomplete-head episode.
2. **Abstract interpretation:** “it establishes no saturation threshold,
   causal effect, or formal interaction test” was grammatically awkward and did
   not name the forbidden causal saturation interpretation precisely.
3. **Background claim scope:** “two ways an inversion wastes the receive core”
   was stronger than the measured distinction between cheap premature polls and
   longer incomplete-head intervals.
4. **Design claim scope:** three sentences treated pending ring work as
   universal and described stealing as supplying “the missing prerequisite.”
   Because the ring may be empty and a stolen job may belong to another peer,
   the safe statement is that pending work may remain and the mechanism lets
   the blocked context service shared work.

No blocker was found in a file outside the authorized edit set.

## Final abstract

The final rendered abstract has **220 words** (counted from the PDF text between
the Abstract and CCS Concepts headings).

> WireGuard decrypts a tunnel's packets in parallel but delivers them in
> per-peer arrival order. Each packet is published both to a per-peer ordered
> queue and to a device-wide decrypt ring, so decryption can complete out of
> order. When a later packet finishes before an incomplete ordered head, a
> receive-poll invocation can make no delivery progress while decrypt jobs may
> still be pending in the shared ring.
>
> We present `wg_steal`, a bounded mechanism for servicing this pending work.
> When ordered delivery blocks on an incomplete head, the current NAPI/softirq
> context can synchronously consume and decrypt jobs from the device-wide ring,
> with at most four successful consumes per stealing pass. Normal decrypt
> workers continue in parallel, and delivery still advances only through the
> existing per-peer ordered queue.
>
> We evaluate `wg_steal=4` on two 10-GbE CloudLab servers using paired,
> randomized blocks. In the uncapped saturated single-tunnel regime, stealing
> raised throughput by 1.96% and reduced total busy CPU by 3.66%, the two
> co-primary endpoints. At a matched load near 3.8 Gb/s, no favorable CPU effect
> was detected; the estimated contrast was -1.17% (CI95 [-0.245,+0.134]
> core-equivalents). The cross-regime pattern is consistent with a detectable
> payoff as the pinned receive path approaches its processing limit, but it
> does not establish a threshold, a causal saturation effect, or a formal
> interaction. We make no user-visible latency claim.

## Abstract sentence-by-sentence evidence mapping

| # | Final sentence | `ABSTRACT_FACTS.md` item | Mechanism or experiment source | Status | Forbidden stronger interpretation |
|---:|---|---|---|---|---|
| 1 | WireGuard decrypts a tunnel's packets in parallel but delivers them in per-peer arrival order. | A1 | `build/wg515-trigger/queueing.h:162-182`; `build/wg515-trigger/receive.c:503-556,740-753`; Sections 2.1--2.2 | Source-level mechanism statement | UDP/IP requires ordered delivery; the device ring preserves order. |
| 2 | Each packet is published both to a per-peer ordered queue and to a device-wide decrypt ring, so decryption can complete out of order. | A1 | Same implementation locations; Sections 2.1--2.2 and 3.1 | Source-level mechanism statement | The ring assigns a packet to a particular worker or preserves delivery order. |
| 3 | When a later packet finishes before an incomplete ordered head, a receive-poll invocation can make no delivery progress while decrypt jobs may still be pending in the shared ring. | A2 | `build/wg515-trigger/receive.c:503-609`; claim C8; Sections 1, 2.3, and 3.2 | Source-level mechanism plus descriptive classifier evidence | Every episode has pending ring work; the whole interval is proven worker-scheduling delay; the poll remains indefinitely occupied. |
| 4 | We present `wg_steal`, a bounded mechanism for servicing this pending work. | H and B | `build/wg515-trigger/receive.c:576-609,740-753`; Sections 3.4--3.6 | Source-level contribution statement | A general scheduler, ordering bypass, or production-ready optimization. |
| 5 | When ordered delivery blocks on an incomplete head, the current NAPI/softirq context can synchronously consume and decrypt jobs from the device-wide ring, with at most four successful consumes per stealing pass. | B1 and B2 | `build/wg515-trigger/receive.c:576-609,740-753`; Sections 3.4 and 3.6 | Source-level design and budget semantics | Four workers/cores, four guaranteed jobs, four jobs per complete poll, or necessarily the blocked peer's head. |
| 6 | Normal decrypt workers continue in parallel, and delivery still advances only through the existing per-peer ordered queue. | B3 | `build/wg515-trigger/receive.c:586-609,740-753`; `build/wg515-trigger/queueing.h:218-228`; Sections 3.4--3.5 | Source-level ownership and ordering argument | Stealing bypasses completion/order or duplicates worker ownership. |
| 7 | We evaluate `wg_steal=4` on two 10-GbE CloudLab servers using paired, randomized blocks. | C and B2 | CloudLab campaign metadata; Section 4.1 | Experimental-scope statement | Generalization beyond the tested machines, kernel, NIC, topology, or budget. |
| 8 | In the uncapped saturated single-tunnel regime, stealing raised throughput by 1.96% and reduced total busy CPU by 3.66%, the two co-primary endpoints. | D | `data/cloudlab/confirm_20260716_090437.analysis.txt`; `.csv.percore`; Section 4.7, Figure 9, Table 3 | Confirmatory co-primary results | Effects at every load, causal saturation, or independent fresh-node replication. |
| 9 | At a matched load near 3.8 Gb/s, no favorable CPU effect was detected; the estimated contrast was -1.17% (CI95 [-0.245,+0.134] core-equivalents). | E | `data/cloudlab/fixedload_cpu_20260718_024625.analysis.txt`; `.csv`, `.meta`, `.percore`; Section 4.8, Figure 10, Table 3 | Confirmatory primary non-detection | Zero effect, equivalence, or proof of absence; the interval spans benefit and cost. |
| 10 | The cross-regime pattern is consistent with a detectable payoff as the pinned receive path approaches its processing limit, but it does not establish a threshold, a causal saturation effect, or a formal interaction. | F and G2 | Gate A/B artifacts; CloudLab log Finding 10; Sections 4.9 and 6 | Descriptive cross-regime interpretation | Saturation caused the estimate difference; stealing works only above a threshold; a treatment-by-saturation interaction was tested. |
| 11 | We make no user-visible latency claim. | G1 | Withdrawn `data/cloudlab/fixedload_smoke_20260717_030207*`; claim C20; Section 4.10 | Invalid/withdrawn latency evidence and explicit limitation | Latency improvement, regression, non-inferiority, or equivalence. |

The abstract does not claim that every incomplete-head event has pending ring
work, that a stolen job is the blocked head, or that four denotes workers or
cores. It states successful consumes per pass, normal-worker concurrency, and
continued ordered-queue delivery. It gives both Gate A co-primary results,
reports Gate B as a non-detection with an interval spanning benefit and cost,
and keeps the cross-regime statement explicitly interpretive.

## Corrections made

### `paper/abstract.tex`

- Replaced a categorical stalled-poll/core-waste/pending-work sentence with
  “can make no delivery progress” and “may still be pending.”
- Expressed the budget as at most four successful consumes per stealing pass
  from the device-wide ring.
- Recast the cross-regime boundary as no established threshold, causal
  saturation effect, or formal interaction.

### `paper/03-background-motivations.tex`

- Replaced “two ways an inversion wastes the receive core” with the measured
  distinction that an inversion affects receive processing in two ways with
  different measured costs.

### `paper/04-contributions.tex`

- Changed universal pending-work wording to conditional wording.
- Replaced “who performs the pending decryption the poll is waiting on” with
  the exact claim that stealing changes which context can service pending work
  while delivery is blocked.
- Replaced “supplying the missing prerequisite” with servicing shared pending
  work, avoiding the implication that a stolen job is necessarily the blocked
  head.

No number, table, figure, citation, endpoint, experimental scope, author field,
or bibliography entry was changed.

## Mechanism audit

1. **Two NAPI roles remain distinct.** NIC ingress/driver NAPI drains hardware
   receive queues. WireGuard separately initializes one per-peer NAPI consumer
   for the ordered receive queue (`peer.c`; `receive.c`).
2. **Enqueue and worker selection are stated accurately.** Enqueue publishes a
   packet to the per-peer queue and device ring, selects a CPU round-robin, and
   queues that CPU's work item. This scheduling decision does not reserve the
   packet for that CPU (`queueing.h:162-182`).
3. **Ring consumption is accurate.** Normal workers drain the shared
   device-wide decrypt `ptr_ring`; pending ring work is not worker-owned
   (`receive.c:740-753`).
4. **Exclusive ownership is accurate.** Workers and the stealing path use the
   same bottom-half-safe locked consume operation. A successful consume removes
   one ring element and transfers it to exactly one caller, so both paths
   cannot process the same element.
5. **Ordering is accurate.** The ring does not preserve delivery order. The
   per-peer queue records arrival order; its unique NAPI consumer advances only
   after the head reaches `CRYPTED` or `DEAD`. This is a correctness property of
   WireGuard's receive implementation, not a UDP/IP ordering requirement
   (`receive.c:503-556`).
6. **Stealing is accurately located.** It occurs after ordered delivery reaches
   an `UNCRYPTED` head and before poll completion. The current NAPI/softirq CPU
   synchronously consumes and decrypts a device-ring job; that job may belong
   to any peer (`receive.c:576-609`).
7. **Completion remains normal.** A stolen job enters the existing completion
   path and becomes visible only through its per-peer ordered queue. Stealing
   does not bypass replay checks, completion, or ordered delivery.
8. **`wg_steal=4` is consistent everywhere.** Four bounds successful consumes
   in one pass on one current NAPI CPU, sequentially. The ring may be empty, the
   head may become terminal early, normal workers continue, and fewer jobs may
   be consumed. A later incomplete head can start another pass in the same
   complete poll, so total steals per poll may exceed four.
9. **Accounting and limitation remain explicit.** Synchronous crypto is not
   charged to NAPI `work_done`; the bound limits each uninterrupted sequence
   but does not eliminate bottom-half duration or fairness risk.

## Numerical audit

Every reported value matches the claim matrix, committed tables, raw summaries,
and analyzer output:

| Evidence group | Verified article values | Status |
|---|---|---|
| Steering | 4.08--4.13 Gb/s (about 4.1) with the tested default hash; 8.99 Gb/s (about 9.0) with port-aware multi-tunnel steering | Background/tested configuration |
| Wake-side peer sweep | About 27% stock; 13--15% with both wake changes | Descriptive mechanism evidence |
| Delay sweep | 56%, 63%, 66%, 78%, and 89% removed at 0, 1, 2, 5, and 10 us | Exploratory dose response |
| Empty-poll cost | 1.14--1.36 us; 0.0219 CE native stock aggregate budget | Descriptive cost accounting; probe-inflated upper bound |
| Incomplete-head duration | Approximately 35--94 us | Descriptive classifier evidence, not latency |
| Exploratory budget four | +4.15% throughput, -3.20% busy CE, +7.60% efficiency | Exploratory selection only |
| Gate A throughput | +1.96%; exact p=0.0103; 9/12 favorable | Co-primary confirmatory |
| Gate A total busy CPU | -3.66%; exact p=0.000488; 12/12 favorable | Co-primary confirmatory |
| Gate A efficiency | +5.83%; exact p=0.000488; 12/12 favorable | Secondary derived |
| Gate B load validity | 3.8012--3.8027 Gb/s; 0.071% maximum target deviation; 0.0316% worst required paired mismatch | Prespecified validity evidence |
| Gate B total busy CPU | -0.047 CE (-1.17%); CI95 [-0.245,+0.134] CE; p=0.6562; 3/8 favorable | Primary confirmatory non-detection |
| Gate B mechanism counters | 743,942 to 10,021 classified episodes/window (about 98.7% lower); about 2.32 million pulls/steal4 window | Descriptive mechanism evidence |
| Cross-regime softirq context | Gate A about 0.98--0.99 CE; Gate B about 0.81--0.86 CE | Descriptive context, not interaction |

### Numeric-token invariance

Numeric tokens in all six section files were compared against integration head
`059ca9ac99c7fde1425963273b87e879d2a509b4`.

- `03-background-motivations.tex`, `04-contributions.tex`,
  `05-evaluation.tex`, `06-related.tex`, and `07-conclusion.tex` have identical
  numeric-token sequences.
- `02-introduction.tex` has the same numeric-token multiset. The final-language
  pass moved “3/8” after the Gate B confidence interval, changing only token
  order, not any value.
- The audit's own edits introduced or changed no section number.
- Every number in `abstract.tex` maps directly to items B--E in
  `ABSTRACT_FACTS.md`.

## Endpoint hierarchy and claim audit

- Gate A throughput and total busy CPU remain the two co-primary endpoints.
- Gate A throughput per busy CE remains secondary and derived.
- Gate A composition contrasts remain secondary and multiplicity-adjusted.
- Gate B total busy CPU remains its single primary endpoint.
- Gate B is reported as a non-detection at the tested matched load, not
  equivalence or proof of absence. Its CI spans benefit and cost.
- Classifier, pull-count, per-core, and softirq results remain descriptive.
- Wake-side changes demonstrably remove premature polls, but the measured poll
  population is cheap on the tested platform; they are not called redundant.
- Gate A and Gate B are not treated as a formal interaction test. The paper
  states neither a causal saturation effect nor a threshold.
- Gate A and Gate B ran on the same CloudLab instantiation after controlled
  resets; they are paired confirmations, not independent fresh-node
  replications.

## Latency and safety audit

- The withdrawn closed-loop Sockperf smoke supports no latency inference.
  Classified episode durations are explicitly not packet or application
  latency, and the abstract and paper make no user-visible latency claim.
- The implementation is consistently called a research prototype.
- Soak and campaign observations are not presented as proof of reliability or
  production safety.
- The paper retains the uncharged-softirq-work, fairness, kernel-version,
  hardware, topology, and loss-tolerant-latency limitations.

## Related-work audit

- XDP is described as an in-kernel early receive hook before the conventional
  stack, with selected traffic dropped, transmitted, redirected, or passed to
  the stack. It is not called kernel bypass.
- Mounah et al. are scoped to WireGuard reception under a many-client workload,
  the priority relationship between workqueue decryption and NAPI/GRO in
  softirq, and moving that processing into kthreads or workqueues.
- Linux `padata` is presented as a contrasting ordered-parallel framework; the
  paper explicitly states that the evaluated WireGuard implementation does not
  use it.
- Flat combining is absent.
- The final-language pass introduced no new source or unsupported comparison.
  All citation-bearing sentences retain the positioning verified in the
  narrative technical review.

## Title and front matter

- **Title:** “Breaking Ordered-Delivery Stalls in WireGuard with Bounded Work
  Stealing” (unchanged).
- **Authors and order:** Anas Ait El Hadj; Alain Tchana (unchanged).
- **Affiliation:** Univ. Grenoble Alpes, CNRS, Grenoble INP, LIG, Grenoble,
  France (unchanged).
- **Emails:** none are present; none were invented.
- **Format:** `acmart` with `nonacm,sigconf,10pt`,
  `printacmref=false`, plain page style, ACM reference formatting.
- **Abstract placement:** before `\maketitle`, as required.
- **Metadata:** no conference name, DOI, ISBN, price, or copyright metadata is
  fabricated.
- **Remaining provisional field:** the source comment explicitly marks author
  order and contact details as provisional. This is not a release blocker for
  the present provisional manuscript.

## Build and visual audit

- **Compiler:** Tectonic 0.16.9 through the Makefile fallback.
- **Exit status:** 0.
- **Pages:** 13.
- **Abstract words:** 220 rendered words.
- **Overfull hboxes:** 32; maximum 9.79837 pt.
- **Overfull vboxes:** 0.
- **Underfull hboxes:** 28.
- **Underfull vboxes:** 12.
- **Bibliography warnings:** 12 optional-metadata warnings (empty
  publisher/address or missing page metadata in existing entries); no malformed
  rendered entry.
- **Font warnings:** one Inconsolata italic shape substitution, reported in two
  log lines; all PDF fonts are embedded.
- **References and citations:** no undefined citation/reference, duplicate
  label, or unresolved cross-reference.
- **Assets:** all four conceptual figures, six quantitative figures, and three
  tables exist and render.
- **Visual inspection:** every page was read in two-column order after the final
  correction. No clipped text, overlap, inaccessible label, broken URL,
  malformed bibliography, visible TODO/TBD, placeholder, or review comment was
  found. Remaining box warnings are visually harmless.

## Unresolved release blockers

None.

## Final release recommendation

The branch is scientifically consistent with the implementation and committed
evidence, preserves the endpoint hierarchy and all inferential limits, and is
ready to be used as the release-candidate merge source.
