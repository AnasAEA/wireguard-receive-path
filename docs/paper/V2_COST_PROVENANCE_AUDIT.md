# V2 Empty-Poll Cost Provenance Audit

## Decision

The 10-us, `off` aggregate-cost cell uses only
`data/cloudlab/costacct_20260706_0613/bpf_d10000_off.txt`.
The earlier `_0539` window is excluded from Figures 5b and 5c because its
offered/delivered load was not re-established or recorded after a load-process
failure in that run. It remains admissible only as a non-cold, probe-active
per-poll timing observation. This distinction preserves the paper-wide
1.14--1.36-us timing range without treating its 0.0039-CE aggregate as a
load-comparable replication.

This is outcome A from the release-blocking audit: `_0613` is authoritative
for the plotted 10-us, `off` cost cell.

## Artifacts and integrity

| Artifact | SHA-256 | Raw-data commit |
|---|---|---|
| `data/cloudlab/costacct_20260706_0539/meta.txt` | `1315c55435887503d706e8bab53e543c936b34b430894bea8ff2d710f0632137` | `0613ffdb46c92f4e1bc26642a60a9e75128046db` |
| `data/cloudlab/costacct_20260706_0539/bpf_d10000_off.txt` | `0a26862cc4b5576ccae57191eefadf81f63c5f81498830b5ce0fc98895dc0fad` | `0613ffdb46c92f4e1bc26642a60a9e75128046db` |
| `data/cloudlab/costacct_20260706_0613/meta.txt` | `6ec4150d2e7250506bb02e098be781440d39ce698cf98e00efd32815a9f510fd` | `1ec609bf2e3643e60622eb6ac040f101a298fabb` |
| `data/cloudlab/costacct_20260706_0613/bpf_d10000_off.txt` | `d5ef885ab82a6e492422bf06729f21c014420485f4981b647eba3f21117c80ee` | `1ec609bf2e3643e60622eb6ac040f101a298fabb` |

The analysis/findings commit is
`311253c12e688ea98644ce7ee4e81b5865bc713b`. The explicit per-cell source
policy was committed in
`eeeaf5d9aaea9eee8dc904f8c18f12d075dc23fe`.

## Common experimental configuration

Both directories report WireGuard module source version
`EA06EE82AFA1C813458F113`, Linux `5.15.0-177-generic`, the `schedutil`
governor, and port-aware UDP receive hashing over source/destination addresses
and ports. The harness is
`scripts/cloudlab/measure_cost_accounting.sh`: eight peers (seven bulk
senders), nominal 2-Gb/s total offered traffic, 0- or 10-us injected decrypt
delay, `off` or `both` treatment, a separate 15-s `perf` window, and a 30-s
BPF `kprobe`/`kretprobe` window around `wg_packet_rx_poll`.

The BPF probe was active in both disputed files, and neither disputed file is
one of the explicitly cold windows. The scientific difference is load
validity, not probe state or kernel configuration.

## Window-level comparison

| Property | `_0539`, 10 us, `off` | `_0613`, 10 us, `off` |
|---|---:|---:|
| Run timestamp | 2026-07-06 05:39:34 -05:00 | 2026-07-06 06:13:31 -05:00 |
| Nominal window | 30 s | 30 s |
| Total polls | 333,296 | 1,530,685 |
| Wasted polls | 101,312 | 513,524 |
| Wasted fraction | 30.397% | 33.549% |
| Accumulated wasted time | 115,706,056 ns | 694,320,468 ns |
| Mean measured wasted poll | 1.142076516 us | 1.352070143 us |
| Aggregate wasted-poll budget | 0.003856869 CE | 0.023144016 CE |

The `_0539` run preceded the harness change that called `ensure_load` before
every measured cell. Its run log records a cold window and load-process
restarts. Although the disputed BPF window itself is non-cold, it has no
per-window delivered-load record or validity gate proving that the intended
load had recovered. Its 333,296 total polls are only 21.8% of the `_0613`
count. They are also far below the 1,305,247--1,646,183 total-poll range of
same-condition valid Phase-B windows whose delivered loads were
0.9409--1.1104 Gb/s. The discrepancy therefore cannot be attributed to
replication variation at a demonstrated common load.

The `_0613` rerun was collected after the load guard was added and filled the
missing/comparability gaps. `docs/paper/FIGURE_DATA_SOURCES.md` consequently
selects “10-us/off from `_0613` for comparable load.” The earlier raw log's
generic “valid” label is endpoint-specific: it establishes a non-cold timing
sample, not a comparable 30-s population cost.

## Final plotted cells

Figures 5b and 5c parse these five windows:

| Delay | Treatment | Artifact | SHA-256 |
|---:|---|---|---|
| 0 us | `off` | `data/cloudlab/costacct_20260706_0613/bpf_d0_off.txt` | `492f1c4a456edccf8a37c6084820136037217f62ae4b99fee02568e2ef675a8b` |
| 0 us | `both` | `data/cloudlab/costacct_20260706_0539/bpf_d0_both.txt` | `8742d4b63a472608193658d3cb24723856d1787ccdd7688acc94e3ccda78de9b` |
| 0 us | `both` | `data/cloudlab/costacct_20260706_0613/bpf_d0_both.txt` | `7c046585d62676c845ac4c6218127c704c65b73dde4d14fbecd41e8e1103b7b4` |
| 10 us | `off` | `data/cloudlab/costacct_20260706_0613/bpf_d10000_off.txt` | `d5ef885ab82a6e492422bf06729f21c014420485f4981b647eba3f21117c80ee` |
| 10 us | `both` | `data/cloudlab/costacct_20260706_0539/bpf_d10000_both.txt` | `267649861b169981469d26e14ed63d2c25f64e2ad04794b186e6428744344f07` |

Explicit exclusions are `_0539/d0/off` (80-poll cold window),
`_0613/d10000/both` (74-poll cold window), all `perf` artifacts (not a plotted
BPF-duration endpoint), and `_0539/d10000/off` from the aggregate figure for
the load-validity reason above.

## Consequences for article values

- **1.14--1.36 us remains supported.** The lower endpoint is the non-cold
  `_0539` per-poll timing observation; the upper endpoint is the load-comparable
  native/off `_0613` observation. The plotted load-comparable subset spans
  approximately 1.16--1.36 us.
- **0.0219 CE remains supported.** It is the native/off `_0613` aggregate:
  483,116 wasted polls and 656,723,241 measured ns over 30 s.
- **0.0231 CE remains supported.** It is the 10-us/off `_0613` aggregate:
  513,524 wasted polls and 694,320,468 measured ns over 30 s.

These values are descriptive, probe-inclusive upper-bound measurements on the
tested c220g2 platform. They are neither inferential estimates nor universal
per-poll costs.

## Connector audit

The missing connector between the 0- and 10-us cells is retained. These are two
categorical cost-accounting conditions, not a sampled continuous cost
dose-response. Individual points and cell-mean ticks remain visible, and the
caption identifies the source-selection rule. The five-dose wake-validation
panel separately shows the actual exploratory dose response. No paper prose
claims that the two cost cells establish a continuous relationship, so a
connector would imply more interpolation than the experiment supports.
