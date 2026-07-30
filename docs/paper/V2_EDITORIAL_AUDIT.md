# V2 editorial audit

**Base:** `paper-rc1` at
`609ac218b9d78884145c6ce9590ade0cc4121e4e`

**Branch:** `paper/v2-editorial`

**Scope:** front matter, title, abstract, and prose flow. Figures, tables,
bibliography, experimental artifacts, plotting scripts, and `report/` were not
changed.

## Editorial result

The paper remains a two-column acmart research article. The revision makes the
investigation easier to follow:

1. steering separates the multi-tunnel placement problem from the tested
   single-tunnel path;
2. wake mechanisms remove premature polls;
3. direct accounting shows that those polls are cheap on the tested receiver;
4. longer incomplete-head intervals redirect the investigation;
5. bounded stealing services shared ring work;
6. the saturated campaign detects both co-primary effects;
7. the matched-load campaign detects no favorable CPU effect; and
8. the comparison across regimes remains descriptive, not causal.

## Abstract evidence map

The abstract contains 11 sentences and 205 rendered words.

| # | Sentence summary | `ABSTRACT_FACTS.md` support | Status and boundary |
|---|---|---|---|
| 1 | Parallel decryption with per-peer arrival-order delivery | A1 | Source-level receive-path statement; not a UDP/IP ordering requirement. |
| 2 | A poll may make no progress while ring work may remain | A2 | Source-level mechanism plus descriptive evidence; not every episode is asserted to have a pending head job. |
| 3 | Wake mechanisms cut premature polls from about 27% to 13--15%; measured empty polls total about 0.02 CE | A2 gives the investigated event; Claim Matrix C4, C6, and C7 provide the measurements | Descriptive wake and cost evidence; no throughput or latency benefit is inferred. |
| 4 | The investigation shifts to the longer incomplete-head interval | A2 and H | Research progression, not a causal decomposition of the interval. |
| 5 | Current NAPI/softirq CPU consumes and decrypts up to four ring jobs per pass | B1 and B2 | Source-level mechanism; four is a successful-consume bound per pass, not a CPU count or whole-poll bound. |
| 6 | Normal workers continue and completion retains ordered delivery | B3 | Source-level concurrency and ordering statement; no ordering bypass. |
| 7 | Two 10-GbE CloudLab servers and randomized paired blocks | C, plus D/E campaign artifacts | Experimental-scope statement; no external-generalization claim. |
| 8 | Saturated +1.96% throughput and -3.66% total busy CPU, both co-primary | D | Confirmatory paired results; not asserted at every load. |
| 9 | Matched-load -1.17% CPU estimate with CI95 [-0.245,+0.134] CE; no favorable effect detected | E | Confirmatory primary non-detection; not equivalence or proof of absence. |
| 10 | Campaigns differ in load and instrumentation | G2 | Design boundary for comparison. |
| 11 | Cross-regime interpretation with no threshold, causal saturation effect, or formal interaction | F and G2 | Descriptive interpretation only. |

The v2 brief requires the wake-side diagnostic result in the abstract. That
measurement is not a standalone row in the earlier abstract inventory, so its
sentence is also traced to the authoritative claim matrix rather than inferred
from memory.

## Section-by-section revision

### Front matter and title

The visible identity now names Anas as author, gives the requested Inria/KrakOS
affiliation and email, and renders Alain Tchana and André Freyssinet in a
separate supervision line. The running author is Anas alone. The broader title
is documented in `V2_TITLE_SCOPE_AUDIT.md`.

### Abstract

The abstract now includes the negative wake-side cost result before introducing
stealing. It retains the per-pass bound, concurrent normal workers, ordered
completion, both saturated co-primary results, and the matched-load
non-detection with its confidence interval. The final sentence explicitly
limits the cross-regime interpretation.

### Introduction

The Introduction follows the investigation rather than duplicating the paper
section by section. It moves from execution-order inversion to tested receive
placement, the premature-poll hypothesis, the cheap-poll result, longer
incomplete-head intervals, stealing, and the two confirmations. The
contribution bullets are shorter and no longer repeat the full mechanism.

### Background

Background now teaches the NIC/NAPI context, shared device ring, per-peer
ordered queue, inversion, tested single-tunnel placement, and CE measure. The
eight-step packet narrative was reduced to one paragraph. Round-robin work-item
scheduling, locked ownership transfer, and acquire/release details remain in
Design, where they are needed.

### Design and Implementation

The section opens directly with the two intervention classes. The wording
around the two WireGuard structures and the stealing path is shorter, while
the source-level arguments remain intact: successful locked consumption
transfers exclusive ownership; workers continue; stolen jobs may belong to any
peer; normal completion and per-peer ordered delivery remain mandatory; one
poll may enter multiple steal passes; and synchronous crypto is not charged to
`work_done`.

### Evaluation

All subsection openings now state goals directly; none begins with a rhetorical
question. The experimental hierarchy, exact tests, confidence intervals,
favorable-block counts, validity gates, and threats to validity are unchanged.
Each major qualification has a primary home: methodology, wake validation,
Gate A, Gate B, cross-regime interpretation, or limitations.

### Related Work

The section is grouped by the actual comparison. XDP remains an in-kernel early
receive hook; Mounah et al. move NAPI/GRO execution; padata remains a contrast;
and classic work stealing remains conceptually related but structurally
different. Repeated “unlike our work” constructions and generic survey framing
were removed. No citation was added or removed from this section.

### Conclusion

The conclusion now answers the measured sequence in three paragraphs and ends
with concrete prototype requirements: CPU-time accounting, per-peer fairness,
cross-platform validation, and a valid latency experiment. It no longer ends
with a generic applicability claim.

## Repetition and tone audit

The revision removed:

- six question-form Evaluation openings;
- the eight-item repetition of the P1/P2 inversion;
- repeated explanations of the ring/ordered-queue split in Background and
  Design;
- repeated “mechanism evidence” and “service opportunity” phrasing;
- repeated “unlike our work” contrasts in Related Work; and
- the generic “more broadly” ending.

The source is clean for the filler and certainty-inflation phrases listed in
the v2 brief. Necessary phrases such as “consistent with” and “no favorable
effect was detected” remain next to the claims they qualify.

## Scientific invariance

- Steering remains scoped to one tested fixed outer five-tuple under the tested
  hash configuration.
- Wake-side changes reduce premature polls, but no wake-side throughput benefit
  is claimed and the measured poll population remains cheap on this platform.
- Incomplete-head durations remain descriptive; worker scheduling is not named
  as the sole cause.
- `wg_steal=4` remains at most four successful consumes in one pass on one
  current NAPI CPU. It is not four workers, four cores, or four jobs for a
  complete poll.
- Stolen jobs may belong to another peer; workers continue; completion and
  ordered delivery are unchanged.
- Gate A throughput and total busy CPU remain co-primary; efficiency remains
  secondary and derived.
- Gate B remains a primary CPU non-detection, not equivalence or proof of no
  effect.
- The cross-regime comparison remains descriptive and is not a threshold,
  causal saturation claim, or formal interaction.
- No user-visible latency, production-safety, or independent fresh-node
  replication claim was introduced.

## Numerical-token audit

The sorted numerical-token multisets for Background, Design, Evaluation, and
Related Work are identical to `paper-rc1`. The v2 abstract adds only the
requested, evidence-backed wake-side values (27%, 13--15%, and about 0.02 CE).
The Introduction adds the same 0.02-CE accounting result while removing one
duplicated 3.8-Gb/s mention and platform/citation repetition. The Conclusion
renders “two hundredths of a core” as the equivalent `$0.02$`
core-equivalents.

All headline values in the claim matrix and unchanged tables remain present:
steering 4.08--4.13 and 8.99 Gb/s; 97.6%; wake-side 27% to 13--15% and the
56--89% dose response; empty-poll 1.14--1.36 us, 0.0219 CE, and 0.0231 CE;
blocking 35--94 us; exploratory +4.15%, -3.20%, and +7.60%; Gate A +1.96%,
-3.66%, +5.83%, exact p-values and favorable-block counts; Gate B
3.8012--3.8027 Gb/s, load gates, -0.047 CE (-1.17%), CI95
[-0.245,+0.134] CE, p=0.6562, and 3/8; descriptive 743,942-to-10,021
episodes and 2.32 million pulls; and the 0.99 versus 0.81--0.86 softirq-CE
context.

## Figure handoff

No figure, caption, table, or plotting source was changed. The editorial pass
found no scientific caption correction that must block visual integration.
The visual agent may change layout or styling only if the existing semantics
and quantitative values remain intact.

## Validation record

- Compiler: Tectonic 0.16.9, exit status 0.
- Length: 13 pages; abstract: 205 rendered words.
- Cross-references: no undefined citation, undefined reference, or duplicate
  label.
- Assets: all four conceptual figures, six quantitative figures, and three
  tables render.
- Box warnings: 29 overfull hboxes (maximum 9.29005 pt), one 1.904-pt overfull
  vbox, 25 underfull hboxes, and 11 underfull vboxes. All were inspected; none
  clips or obscures text.
- Bibliography: 12 pre-existing optional-metadata warnings; no malformed or
  broken visible entry.
- Fonts: all PDF fonts are embedded. Tectonic reports the pre-existing
  Inconsolata italic substitution once and summarizes it once.
- Visual inspection: all 13 pages were read in two-column order. The title,
  author block, supervision line, running author, figures, tables, bibliography,
  and URLs are readable, with no overlap or clipping.
- Source hygiene: no visible TODO/TBD or review comment; no auxiliary file is
  tracked.
