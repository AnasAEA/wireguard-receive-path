# Related-work map

How each cited work positions the paper, and why it earns its place. The paper
is not a new VPN protocol, a new cipher, a receive-steering algorithm, a removal
of ordered delivery, or a general-purpose task scheduler. It is a bounded
receive-path mechanism inside WireGuard's existing ordering model. Every entry
below is used to sharpen that boundary.

Metadata for all added entries was verified against the ACM Digital Library,
USENIX, DBLP, and kernel.org before it was added to `paper/reference.bib`. No
BibTeX was fabricated.

## Entries and their role

| Key | Category | Role in the paper | Where cited |
|---|---|---|---|
| `donenfeld2017` | WireGuard architecture | Defines the system and its in-kernel receive path. | Intro, Related, Background |
| `wireguard-linux` | WireGuard implementation | Source of the two-queue receive model. | Background, Design |
| `rfc8439` | Cipher | ChaCha20-Poly1305, the decrypt work being scheduled. | Background, Related |
| `noise` | Protocol framework | Handshake context; one line only. | Related |
| `mounah2025` | Kernel VPN performance (closest prior work) | Their many-client WireGuard study moves NAPI/GRO from softirq to kthreads or workqueues; we retain softirq NAPI and let an ordered-head stall service pending decrypt work. | Intro, Related |
| `hoiland2018xdp` | Early in-kernel receive processing | XDP executes before the conventional stack and can drop, transmit, redirect, or pass selected traffic; our mechanism remains inside WireGuard's decrypt-and-deliver path. | Related |
| `salim2001beyond` | NAPI foundation | Establishes the batched-poll receive model the paper builds on. | Background, Related |
| `linux-napi` | NAPI + RSS/RPS/RFS | Receive steering that spreads flows across cores. | Background, Related |
| `pesterev2012affinity` | Receive locality (Affinity-Accept) | Steering/placement acts between flows; cannot divide one tunnel. | Background, Related |
| `linux-padata` | Parallel kernel crypto with ordered output | Contrast: padata can preserve submission order through an optional serialization callback; the evaluated WireGuard path instead uses a per-peer ordered queue and does not use padata. | Related |
| `blumofe1999` | Work stealing (theory) | Names the lineage; we contrast intent (blocked consumer, not idle worker) and structure (shared ring, not per-worker deques). | Related |
| `frigo1998cilk` | Work-stealing runtime (Cilk-5) | The canonical randomized-deque scheduler we are *not*; sharpens "not a general-purpose scheduler". | Related |

## Category coverage (brief's seven areas)

1. WireGuard architecture and Linux implementation -> `donenfeld2017`,
   `wireguard-linux`, `rfc8439`, `noise`.
2. Linux NAPI and receive steering -> `salim2001beyond`, `linux-napi`,
   `pesterev2012affinity`.
3. Parallel packet processing with ordered completion -> `linux-padata`,
   `mounah2025`.
4. Head-of-line blocking in parallel systems -> discussed conceptually in the
   ordered-completion paragraph; no forced citation.
5. Work stealing -> `blumofe1999`, `frigo1998cilk`.
6. Cooperative kernel/network execution -> `mounah2025`.
7. Encrypted-tunnel receive performance -> `mounah2025`, `donenfeld2017`,
   `hoiland2018xdp`.

## Deliberately excluded

- Generic VPN comparison surveys (IPsec vs. OpenVPN vs. WireGuard throughput):
  out of scope; the paper is about one receive-path mechanism, not a survey.
- General user-space work-stealing schedulers beyond the two anchors: cited only
  enough to draw the contrast; more would blur it.
- DPDK/netmap kernel-bypass: not needed for the focused XDP positioning.
- Flat combining: verified but excluded because its combiner analogy obscures
  the shared-ring ownership and ordered-head trigger used here.

## Resolved verification note

The complete Mounah et al. primary paper was reviewed during the narrative
technical audit. The article now describes the NAPI/GRO execution-context
change precisely, and the source review comments have been removed.
