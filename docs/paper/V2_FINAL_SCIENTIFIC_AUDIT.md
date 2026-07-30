# V2 Final Scientific Audit

## Scope and audited state

- Integrated source:
  `paper/v2-integration` at
  `ca50136ce4f58be1ce737908eb850c33681c48de`.
- Immutable scientific baseline:
  `paper-rc1` at
  `609ac218b9d78884145c6ce9590ade0cc4121e4e`.
- Audit branch: `paper/v2-scientific-audit`.
- Review method: read the complete source, authoritative evidence documents,
  raw/analyzed inputs, relevant receive-path implementation, plotting code,
  and the unchanged 15-page PDF before editing.

`docs/paper/EXPERIMENT_LOG.md`, named in the audit request, is not present in
the repository. The equivalent evidence was recovered from
`docs/paper/EXPERIMENT_INVENTORY.md`,
`docs/cloudlab/CLOUDLAB_EXPERIMENTS_LOG.md`,
`docs/cloudlab/CLOUDLAB_EXPERIMENTS_LOG_RAW.md`, raw metadata, Git history,
and analyzer outputs. This absence does not leave an unresolved provenance
question.

## Read-only findings before edits

1. **Release-blocking Figure 5 provenance issue.** The generator plotted both
   `_0539` and `_0613` in the 10-us/`off` cost cell even though
   `FIGURE_DATA_SOURCES.md` selects `_0613` for comparable load. The older
   observation had a valid probe and per-poll timing sample but no demonstrated
   common load for aggregate CE. Treating it as a same-cell aggregate replicate
   was not supported.
2. **Caption scope.** Figure 5 said that every valid window was plotted. That
   collapsed timing validity and population-cost/load validity into one
   category.
3. **Manual Gate-B annotation.** The 0.0316% paired-load mismatch was correct,
   but the plotting note typed it manually rather than deriving it from the
   committed rows.
4. All other v2 scientific claims, treatment mappings, numerical values,
   endpoint hierarchies, mechanism descriptions, and conceptual figures were
   consistent with committed evidence.

## Corrections

- Removed `_0539/bpf_d10000_off.txt` from the plotted 10-us/`off` aggregate
  cell and regenerated `v2_wake_cost.pdf`.
- Clarified that the load-comparable plotted durations span about
  1.16--1.36 us while the broader non-cold per-poll timing evidence remains
  1.14--1.36 us.
- Replaced “every valid window” with the exact per-cell load-comparability
  rule and documented the lower-volume timing-only observation.
- Derived and asserted Gate B's 0.0316% worst required paired-load mismatch
  from all five analyzer-specified within-block treatment comparisons.
- Retained the scientifically appropriate absence of a connector between the
  two categorical cost conditions.

No abstract, Introduction, Background, Design, Conclusion, table, conceptual
figure, raw datum, analyzer output, or scientific result was changed.

## Title and front matter

The title, **Diagnosing WireGuard Receive-Path Bottlenecks: From Receive
Steering to Bounded Work Stealing**, matches the article's substantive scope:
receive steering and multi-tunnel placement, the tested single-tunnel
limitation, execution-order inversion, wake mechanisms, direct cost
accounting, bounded stealing, and two confirmation regimes. “Bottlenecks” is
used as an investigative scope, not as a claim that every deployment has the
same limit. The title does not attribute the full interval solely to worker
scheduling or imply production readiness.

The rendered preprint front matter is:

> Anas Ait El Hadj
>
> Inria, KrakOS team (LIG)
>
> Grenoble, France
>
> anas.ait-el-hadj@grenoble-inp.org
>
> Supervised by: Alain Tchana and André Freyssinet
>
> Inria, KrakOS team (LIG)

Only Anas is encoded with `\author`; `\shortauthors` contains only Anas. The
supervision credit is a separate title-area block and is not encoded in PDF
author metadata. CNRS is not the foreground affiliation, and no venue, DOI,
ISBN, funding, or invented contact metadata is present. This is a deliberate
preprint presentation, not a statement about future venue authorship policy.

## Abstract and narrative claims

The abstract's factual sequence maps to the authoritative inventory as follows:

| Abstract content | Evidence status |
|---|---|
| Parallel decryption and per-peer arrival-order delivery can expose an incomplete ordered head | `ABSTRACT_FACTS.md` A1--A2; implementation fact |
| Wake changes reduced premature polls from about 27% to 13--15% | Claim matrix C4; descriptive mechanism evidence |
| Empty polls occupied only about 0.02 CE in aggregate | Claims C6--C7; descriptive upper-bound accounting |
| Longer incomplete-head intervals redirected the investigation | Claim C8; descriptive interpretation, not a causal decomposition |
| `wg_steal` consumes up to four available jobs per pass on the current NAPI/softirq CPU | `ABSTRACT_FACTS.md` B1--B2; implementation fact |
| Normal workers continue and ordered delivery remains through the per-peer queue | `ABSTRACT_FACTS.md` B3; implementation fact |
| Gate A increased throughput 1.96% and reduced total CPU 3.66% | Item D; confirmatory co-primary results |
| Gate B estimate -1.17%, CI95 [-0.245,+0.134] CE, no favorable effect detected | Item E; confirmatory primary CPU non-detection |
| Campaigns differ and the cross-regime pattern is interpretive | Items F and G2; no threshold, causality, or interaction claim |

The prose does not claim that every incomplete-head event has pending work,
that the stolen job is the head, that four means workers/cores/jobs per poll,
or that latency improved. It does not claim production safety.

## Mechanism audit

- NIC-driver ingress NAPI and WireGuard's per-peer ordered-delivery NAPI are
  distinguished.
- Enqueue publishes to the per-peer ordered queue and device-wide decrypt
  `ptr_ring`, then schedules CPU work round-robin; scheduling a CPU work item
  does not reserve a specific pending packet.
- Normal workers and the steal path consume through the same locked ring
  primitive. Successful consumption transfers exclusive ownership, so they
  cannot process the same queue element.
- Pending ring work is not worker-owned.
- A stolen job is device-wide: it may belong to another peer and need not be
  the blocked ordered head.
- The current NAPI/softirq CPU performs stolen decryptions synchronously while
  normal workers continue.
- Completion follows WireGuard's normal completion path and delivery advances
  only through the per-peer ordered queue.
- `wg_steal=4` bounds successful consumes in one steal pass. The ring may yield
  fewer jobs; a full poll may enter multiple passes and therefore consume more
  than four in total.
- Synchronous crypto time is not charged to `work_done`; fairness and
  softirq-duration risks are explicit.

The three v2 conceptual figures agree with these semantics.

## Experimental and statistical audit

- Steering remains scoped to the tested outer-flow hashing configuration:
  4.08--4.13 Gb/s default, 8.99 Gb/s port-aware, and 97.6% softirq on the
  hottest default core.
- Wake validation preserves 27.0, 27.3, 26.8, and 27.5% stock observations;
  14.8, 13.8, 13.1, and 14.4% with wake-side mechanisms; and 56, 63, 66, 78,
  and 89% removed over the delay sweep.
- Empty-poll evidence remains 1.14--1.36 us per measured poll, 0.0219 CE at
  native/off, and 0.0231 CE at 10-us/off, with the provenance distinction in
  `V2_COST_PROVENANCE_AUDIT.md`.
- Classified episodes remain approximately 150,000--298,000 per window,
  35--94 us on average, and at most about 1% above 1 ms. These are descriptive
  episode measurements, not packet latency.
- Exploratory budget selection remains +4.15% throughput, -3.20% busy CPU,
  +7.60% efficiency, with exact independent-permutation p=0.0079 for
  throughput/efficiency and p=0.0159 for CPU.
- Gate A preserves the two co-primary endpoints: +0.0818 Gb/s (+1.96%),
  CI95 [+0.0343,+0.1297], p=0.0103, 9/12 favorable; and -0.1757 CE
  (-3.66%), CI95 [-0.2038,-0.1459], p=0.000488, 12/12 favorable. Efficiency
  is secondary derived: +0.0506 Gb/s/CE (+5.83%), CI95
  [+0.0427,+0.0582], p=0.000488, 12/12 favorable.
- Gate B preserves loads 3.8012--3.8027 Gb/s, 0.071% maximum target
  deviation, 0.0316% worst required paired mismatch, and the primary CPU
  contrast -0.047 CE (-1.17%), CI95 [-0.245,+0.134] CE, p=0.6562, 3/8
  favorable.
- Descriptive Gate-B counters remain approximately 743,942 versus 10,021
  classified episodes (98.7% reduction) and 2.32 million pulls per steal4
  window.
- Cross-regime softirq context remains about 0.98--0.99 CE at Gate A and
  0.81--0.86 CE at Gate B.

Gate B is a non-detection, not equivalence or proof of no effect. Gate A and B
do not form a formal interaction test, and the paper makes no causal saturation
or threshold claim. Same-instantiation paired confirmation is not independent
fresh-node replication. No user-visible latency or production-safety result is
claimed.

## Release recommendation

No unresolved scientific blocker remains after correcting the empty-poll
figure's load-provenance selection. The v2 article is ready for a release
visual audit.

## Build and rendered-page audit

The final source was rebuilt with Tectonic 0.16.9 through `make -C paper`.
The build exited 0 and produced 15 pages. The rendered abstract contains 201
words. All eight cited figures (three conceptual and five quantitative) and all
three tables are present; citations and references resolve; labels are unique;
and every PDF font is embedded.

The final TeX log contains 28 overfull hboxes (maximum 8.83006 pt), one
overfull vbox (1.904 pt), 22 underfull hboxes, and 17 underfull vboxes. BibTeX
reports 12 optional-metadata warnings. The only font substitution is the known
Inconsolata italic fallback. These warnings are non-blocking: page-by-page
inspection found no clipping, overlap, missing asset, malformed bibliography,
visible TODO/TBD, or review comment.

Pages 1--7 were pixel-identical to the already read integration build. Pages
8--15 were reread after the provenance correction. Figure 5 now shows one
10-us/`off` point, retains every selected observation and its cell summary, and
does not imply missing data or a continuous two-point trend. Figures 4 and
6--8 retain their original treatment mapping, signs, zero lines, intervals,
and individual observations.
