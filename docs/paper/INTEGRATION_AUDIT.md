# Integration audit

## Integration state

- Integration branch: `paper/integration`.
- Common review base:
  `db6ef33ff6aaf6bba562120eb16075bbff72bd9e`.
- Narrative technical review:
  `paper/narrative-tech-review` at
  `53cd1252eb2093904023f27be3d94300aa55e552`.
- Technical readability review:
  `paper/technical-readability-review` at
  `7e8e11d3b82566b2ace59811d398eae06dbbe1e5`.
- Merge commit:
  `c65ca749585dd3cd59c320b001683b03a959621b`.
- Merge result: clean `ort` merge, no conflict; both parent histories are
  retained.
- Conceptual-PDF tracking commit:
  `265a752de7f73defd3783164851fc4c92fed5e33`.
- Whole-article consistency commit:
  `3887b260d96cd60a783e7b2f8c926d8620e9fae1`.

## Consistency issues and post-merge changes

| ID | Issue found | Resolution |
|---|---|---|
| IA-01 | Design retained the pre-review claim that the NAPI consumer was “runnable yet unable to deliver.” | Rephrased as an executing poll invocation reaching an incomplete head and making no delivery progress. |
| IA-02 | Design limitations still treated an RX/softirq core as a proven binding resource, and Evaluation said NAPI work could “alter the binding limit.” | Separated near-one-CE observation from the interpretation that a detectable payoff may emerge as the path approaches its processing limit. |
| IA-03 | “Scheduling delay” and “scheduling opportunity” could imply that the classifier decomposed the incomplete-head interval. | Replaced with waiting for pending decrypt service and a service opportunity; the paper continues to state that queueing, scheduling, crypto, and wake timing were not separately identified. |
| IA-04 | Two prose/accessibility descriptions still called an `UNCRYPTED` head “encrypted,” and one Evaluation comparison used “encrypted-head class.” | Standardized these occurrences to incomplete or `UNCRYPTED` head. |
| IA-05 | Wake-protocol prose anthropomorphized a poll as parked. | Described the NAPI instance as unscheduled until a later completion and retained the race-prevention argument. |
| IA-06 | Conclusion said the poll stalled and treated classified duration directly as a “cost.” | Assigned the stall to ordered delivery and described the measured interval as a longer-lived phenomenon, not a latency or fully decomposed CPU cost. |
| IA-07 | Gate B table displayed `-0.0470` and `[-0.2450,+0.1341]` while prose and Figure 10 used the declared three-decimal presentation. | Standardized Table 3 to `-0.047` CE and `[-0.245,+0.134]` CE. |
| IA-08 | Figure 5 caption ended with artifact provenance rather than its scientific takeaway. | Moved provenance to the surrounding text and made the caption state the multi-tunnel steering result and fixed-five-tuple boundary. |
| IA-09 | `bsteal4` was defined in methodology but not reminded at its later Gate A use. | Added “bsteal4 combines the wake-side changes with steal4” at the start of the Gate A design description. |
| IA-10 | Supporting documents retained pre-review Mounah, XDP, padata, flat-combining, ring-assignment, ownership, and saturation wording. | Updated `ARTICLE_PLAN.md`, `RELATED_WORK_MAP.md`, `CONCEPTUAL_FIGURE_SPEC.md`, and `TERMINOLOGY.md` to the reviewed semantics. Historical review reports remain unchanged as provenance. |
| IA-11 | Root `.gitignore` required force-adding conceptual PDFs. | Added `!paper/figures/conceptual/*.pdf`; all four assets are tracked normally. |

No contradiction was found between the two review branches after these
corrections.

## Numerical audit

All article values were checked against the claim matrix, committed tables,
raw sidecars, analyzer outputs, and plotting-script assertions.

| Evidence family | Integrated value | Audit result |
|---|---|---|
| Wake peer sweep | Approximately 27% wasted polls reduced to 13--15% | Exact article values agree with `twosided_peersweep_20260626.csv`. |
| Decrypt-delay sweep | 56%, 63%, 66%, 78%, and 89% of wasted polls removed at 0, 1, 2, 5, and 10 us | Article reports the correct 56--89% range; underlying values agree with `decsweep_20260706_0321.csv`. |
| Empty-poll accounting | 1.14--1.36 us; stock native window 0.0219 CE | Agrees with committed BPF artifacts and Figure 7 assertions. |
| Classified blocking | Mean 35--94 us | Agrees with the spread-guaranteed `stallclass_20260710_0332.csv`; remains descriptive and is not latency. |
| Gate A throughput | +1.96%, p=0.0103, 9/12 favorable | Confirmatory co-primary; agrees with analyzer, Figure 9, and Table 3. |
| Gate A total busy CPU | -3.66%, p=0.000488, 12/12 favorable | Confirmatory co-primary; agrees with analyzer, Figure 9, and Table 3. |
| Gate A efficiency | +5.83%, p=0.000488, 12/12 favorable | Correctly retained as secondary and derived. |
| Gate B matching | 3.8012--3.8027 Gb/s; 0.071% maximum target deviation; 0.0316% worst required paired mismatch | All load-validity values agree with the CSV, experiment log, and Figure 10. |
| Gate B total busy CPU | -0.047 CE (-1.17%), CI95 [-0.245,+0.134] CE, p=0.6562, 3/8 favorable | Confirmatory primary non-detection; table, figure, Introduction, and Evaluation are synchronized. |
| Gate B mechanism counters | 743,942 to 10,021 classified episodes/window (approximately 98.7% lower); approximately 2.32 million pulls/window | Correctly labeled descriptive, not inferential or latency evidence. |
| Softirq context | Gate A condition means 0.990--0.994 CE; Gate B 0.810--0.856 CE | Article safely summarizes these as approximately 0.99 and 0.81--0.86 CE. |

## Terminology audit

- NIC ingress/driver NAPI is distinct from WireGuard's per-peer ordered-queue
  NAPI consumer.
- Enqueue selects a CPU round-robin and schedules its per-CPU work item; it
  does not reserve a packet for that CPU.
- Normal workers and `wg_steal` consume from the shared device-wide ring.
- A pending ring job is not worker-owned; successful locked consumption
  transfers exclusive ownership.
- The device ring does not preserve delivery order. The per-peer queue and its
  single consumer do.
- Ordered delivery is a correctness property of this WireGuard receive
  implementation, not a general UDP/IP ordering requirement.
- `wg_steal=4` means at most four successful consumes in one pass by the
  current NAPI CPU, sequentially. Fewer may occur, jobs may belong to another
  peer, normal workers continue, and one poll may enter multiple passes.
- XDP is an in-kernel early receive hook; Mounah et al. move NAPI/GRO execution
  context; padata is only a contrast; flat combining is absent.

## Claim audit

- Gate A throughput and total busy CPU remain the two co-primary endpoints.
- Gate A efficiency remains secondary and derived.
- Gate B remains a primary CPU non-detection, not equivalence or proof of
  absence.
- Wake-side changes measurably reduce wasted polls but the measured stock
  empty-poll population is only about 0.022 CE on the tested platform.
- Classifier and pull counters remain descriptive mechanism evidence.
- The cross-regime comparison is not a formal interaction test and does not
  establish causal saturation or an exclusive threshold.
- The two confirmations used the same CloudLab instantiation after controlled
  resets; they are not independent fresh-node replications.
- No user-visible latency or production-safety claim is present.

## Optional recommendation decisions

- **S1 -- applied.** Figure 5 now ends with the steering takeaway; provenance
  moved to the surrounding Evaluation text.
- **S2 -- retained.** Table 3 remains because it provides a compact,
  hierarchy-explicit record of all declared confirmation contrasts.
- **S3 -- accepted.** Figure 8's placement remains understandable in
  two-column reading order; no float-forcing or page-count compression was
  introduced.
- **S4 -- applied.** Gate A briefly reminds readers that `bsteal4` combines
  both wake changes with steal4.

## Build and layout audit

- Compiler: Tectonic fallback through `make -C paper`.
- Exit status: 0.
- Rendered length: 13 letter-size pages; the abstract is intentionally empty.
- References: no undefined citations, references, or duplicate labels.
- Figures/tables: four conceptual figures, six quantitative figures, and
  three tables all resolve.
- Warnings: 41 overfull hboxes (maximum 23.18924 pt), zero overfull vboxes,
  30 underfull hboxes, 10 underfull vboxes, two font-warning lines for one
  Inconsolata italic substitution, and 12 BibTeX optional-metadata warnings.
- Visual result: all 13 pages were read in two-column order. No clipped text,
  overlapping figure labels, inaccessible text, broken URL, or malformed
  bibliography entry was found. The box warnings are visible only as normal
  line-spacing/justification variation and do not make content unreadable.

## Remaining work for the final abstract/language pass

- Write the abstract from `ABSTRACT_FACTS.md`; do not introduce claims beyond
  its evidence-qualified sentences.
- Perform a final language copyedit after the abstract is inserted.
- Optional publisher/address metadata may be added only from verified primary
  records; the current BibTeX warnings do not represent unresolved citations.
- Author ordering and contact details remain explicitly provisional in
  `paper/main.tex`.

There is no remaining scientific blocker for the abstract pass.
