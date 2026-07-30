# V3 Story Implementation Audit — Writer A

Implementation record for the impact, research-story, diagnosis, abstract, and
conclusion pass of the v3 WireGuard paper.

## 1. Base and branch

| Role | Ref | Full hash |
|---|---|---|
| Authoritative base | `origin/paper/v3-scaffold` | `da95f4a284875e2d77557179ca340978c0351ee6` |
| This branch | `paper/v3-story` | see §15 |
| Worktree | `../wireguard-paper-v3-story` | created from the base hash, clean tree at start |

The base hash was verified before branching, and the worktree HEAD and a clean
`git status --porcelain` were verified after branching. No existing branch or
worktree was modified.

## 2. Files owned and changed

| File | Change |
|---|---|
| `paper/main.tex` | Title text and its explicit line breaks only. Nothing else. |
| `paper/abstract.tex` | Rewritten. |
| `paper/01-introduction.tex` | Rewritten, including the five-item contribution list. |
| `paper/03-diagnosis.tex` | Scaffold notice replaced with the full diagnosis section. |
| `paper/07-conclusion.tex` | Rewritten. |
| `docs/paper/V3_STORY_IMPLEMENTATION_AUDIT.md` | New (this file). |

No other file was touched. `paper/floats/*`, `paper/figures/*`,
`paper/tables/*`, `paper/reference.bib`, `paper/Makefile`, Writer B's four
section files, scripts, and data are unchanged.

## 3. Title decision and line breaks

Frozen title, implemented exactly as specified in the master plan §4:

```latex
\title[Bounded Work Stealing for WireGuard's Receive Path]{%
  When Parallel Decryption Meets Ordered Delivery:\\
  Bounded Work Stealing for\\
  WireGuard's Receive Path}
```

Rendered as three balanced lines:

```text
When Parallel Decryption Meets Ordered Delivery:
          Bounded Work Stealing for
           WireGuard's Receive Path
```

Verified in the rendered PDF at 110 dpi:

- no single-word orphan line (the natural break puts "Path" alone; the explicit
  breaks remove it);
- no overflow past the text block;
- no excessive gap between the title and the author block;
- running header on odd pages is the short title, `Bounded Work Stealing for
  WireGuard's Receive Path`; even pages keep `Anas Ait El Hadj`;
- the PDF metadata title and the copied text of the visible title both read as
  one searchable string.

The break after "for" rather than before it was chosen because the alternative
frozen rendering in the master plan (`Bounded Work Stealing` / `for WireGuard's
Receive Path`) produces a visibly shorter middle line. Both are three balanced
lines with no orphan; the implemented form is closer to equal measure. The
running head, the metadata, and the searchable string are identical either way.

## 4. Front matter

Unchanged and re-verified in the rendered PDF:

> Anas Ait El Hadj
> Inria, KrakOS team (LIG)
> Grenoble, France
> anas.ait-el-hadj@grenoble-inp.org
> **Supervised by:** Alain Tchana and André Freyssinet
> Inria, KrakOS team (LIG)

Author identity, supervision names, affiliation, email, `\shortauthors`, the
`\@mkauthors` supervision patch, ACM class options, CCS concepts, keywords, and
all metadata fields are untouched. The `git diff` of `main.tex` against the base
contains exactly one hunk, the four title lines.

## 5. Abstract

**Rendered word count: 187** (target 175–190). Source word count 186.

Sentence-to-evidence map:

| # | Abstract sentence | Evidence |
|---|---|---|
| 1 | Parallel decryption on several CPUs, delivery in arrival order. | `ABSTRACT_FACTS.md` A1; source-level mechanism statement |
| 2 | A later packet can finish first, leaving the receive path unable to deliver. | `ABSTRACT_FACTS.md` A2; `CLAIM_EVIDENCE_MATRIX.md` C8 |
| 3 | Steering spreads distinct tunnels but cannot split the tested tunnel's fixed outer flow. | C1, C2, C3 |
| 4 | First hypothesis; premature poll defined in place; two wake-side mechanisms; 27% to 13–15%. | C4 |
| 5 | Whole measured population used about 2% of one CPU core over the window. | C6, C7 (0.0219 CE / 0.0231 CE, stated in plain language per Contract C) |
| 6 | The negative result redirected the work to the longer interval behind an unfinished head. | C8; descriptive interpretation |
| 7 | Bounded stealing: blocked receive context consumes a bounded number of shared ring jobs and decrypts them; workers continue; ordered completion preserved. | `ABSTRACT_FACTS.md` B1–B3 |
| 8 | Saturated: throughput +1.96%, total busy CPU −3.66%. | C11, C12 |
| 9 | Matched load near 3.8 Gb/s: mechanism active, no favorable CPU effect detected. | C16, C17, C18 |
| 10 | The payoff appears where the pinned receive path has least room left, a reading the campaigns cannot test. | C19; master plan §7.8 compact boundary clause |

Exclusions honoured: no "Gate A"/"Gate B", no "co-primary endpoint", no
confidence interval, no p value, no per-pass edge case, no three-part
threshold/causal/interaction denial, no standalone latency disclaimer.

Unexplained-term check on the rendered abstract: `CE`, `core-equivalent`,
`NAPI`, `softirq`, and `Gate` are all absent.

Mechanism accuracy: the abstract says the *blocked receive context* consumes a
*bounded number* of jobs from the *shared* decrypt ring. It does not say the
stolen job is the blocked head, does not mention four workers or four CPUs, and
does not tie four jobs to a complete poll.

## 6. Introduction paragraph map

| ¶ | Beat | Content |
|---|---|---|
| 1 | The surprising conflict | Parallel decryption plus per-peer arrival-order delivery; a conflict about progress, not correctness. |
| 2 | Concrete P1/P2 intuition | P1 before P2; P2 finishes first; the receive path reaches P1 unfinished; the evaluated implementation will not release P2 ahead of it, with a pointer to §2.3 for the implementation reason (contract X4). Names execution-order inversion; states that holding P2 is correct. |
| 3 | Receive steering boundary | Outer-flow hashing; 4.1 → 9.0 Gb/s for eight tunnels; the tested tunnel's fixed outer five-tuple stays on one queue and one consumer. |
| 4 | First hypothesis | Stated directly, with `premature poll` defined in place as a poll scheduled before the ordered head can advance. |
| 5 | Wake-side implementation | `wg_supp` and `wg_headwake` at high level only; both change *when* the receive path runs; neither performs decryption. No `MISSED` detail (contract X8). |
| 6 | Negative result | 27% → 13–15%; larger removed share as decrypt delay grows; no detected wake-side throughput improvement; complete measured population about 2% of one core. Ends on "Premature polls were numerous, but cheap." |
| 7 | Research pivot | Intervals tens of microseconds, tens of times an empty poll; scheduling not isolated as the sole cause; the question moves from *when* the context runs to *what* it may do. |
| 8 | New mechanism | `wg_steal`: bounded consume from the device-wide ring, synchronous decrypt, workers continue, completion and ordered delivery unchanged. Framed as a new receive-path mechanism, not a parameter change. |
| 9 | Main results | 4.17 → 4.25 Gb/s absolute; +1.96% throughput and −3.66% total busy CPU stated together; matched load near 3.8 Gb/s as operating-boundary evidence, not a failure. |
| 10 | Contributions | Five items, findings not section summaries. |

The saturated throughput-plus-CPU result renders in the **left column of page 2**
and is repeated in contribution 4 in the right column of the same page, well
before the end of page 2.

## 7. Contribution list

The five contributions and their approved meanings:

1. **Mechanism-level diagnosis** — uncovers how parallel decryption and per-peer
   ordered delivery can leave the *tested single-tunnel* receive path unable to
   advance while decrypt work remains available in a shared ring; adds that the
   state is a correct outcome of the design, not a bug.
2. **Measurement that rules out the first explanation** — implements two
   wake-side mechanisms, shows they remove their targeted polls, then shows by
   direct CPU accounting that those polls are too cheap to explain the measured
   limit; states that the negative result is what redirected the work.
3. **New receive-path mechanism** — designs and integrates bounded work stealing
   without bypassing the existing ordered completion path.
4. **Saturated experimental result** — +1.96% throughput and −3.66% total busy
   CPU at once, in a randomized paired confirmation.
5. **Operating-boundary evidence** — strong internal activation with no detected
   favorable CPU effect, separating mechanism activity from measured benefit.

Each states what was done, what was learned, and why it matters. Verbs used:
uncover, implement, show, design, integrate, increase, reduce. No novelty
priority is claimed. Prototype limitations are no longer a contribution
(master plan C11); they remain in §4.5 and §5.6, which are Writer B's.

## 8. Diagnosis section evidence map

| Subsection | Label | Evidence stated | Float |
|---|---|---|---|
| 3.1 Receive Steering: What It Solves | `sec:diagnosis-steering` | 4.08–4.13 Gb/s default; 97.6% softirq on the hottest core; 8.99 Gb/s across roughly eight cores; the tested tunnel's fixed outer five-tuple is not divisible | `\input{floats/fig04-steering}` |
| 3.2 First Hypothesis: Premature Polls | `sec:diagnosis-wakes` | premature poll defined; both mechanisms at high level; about 27% stock, 13–15% with both; 56% → 89% removed across the delay sweep; no detected wake-side throughput improvement | `\input{floats/fig05-wake-cost}` |
| 3.3 Direct Cost Accounting | `sec:diagnosis-cost` | CE defined at first numeric use; empty poll defined; superset relationship stated once; 1.14–1.36 µs per measured empty poll; plotted load-comparable subset follows the committed per-cell rule; 0.0219 CE native/off; 0.0231 CE 10-µs/off; about 2% of one CPU core; probe overhead makes each measurement an upper bound | — |
| 3.4 Longer Incomplete-Head Intervals | `sec:diagnosis-blocking` | classifier separates empty-queue from unfinished-head episodes; 150,000–298,000 episodes per 30-s window; means 35–94 µs; at most about 1% above 1 ms; tens of times an empty poll | `\input{floats/fig06-blocking}` |
| 3.5 Design Implication | `sec:diagnosis-implication` | the pivot, and the transition to Design | — |

Only the three authorized float inputs appear, each placed inside the
subsection that first refers to its figure. No float file was edited. The
removed text-only investigation figure is not referenced or recreated.

Repeated material removed from the diagnosis narrative:

- the three-way poll-name collision (premature / wasted / empty) is replaced by
  two defined terms and one stated relationship;
- the "not packet or application latency" caveat, the racy-counter caveat, and
  the "scheduling is not isolated as the sole cause" caveat are each stated
  **once**, together, at the end of §3.4, instead of being repeated wherever the
  numbers appear;
- the wake-mechanism protocol detail (`MISSED`, barriers, publish-and-recheck)
  is not restated here; §3.2 points at §4.2, which owns it;
- the `wg_steal` algorithm is not restated in §3.5.

## 9. Terminology defined by Writer A

| Term | Where | Wording |
|---|---|---|
| premature poll | §3.2, and in place in the Introduction ¶4 | a poll scheduled before the ordered head can advance |
| empty poll | §3.3 | a measured poll invocation that delivers zero packets |
| superset relationship | §3.3, once | a poll that finds an empty queue also delivers zero, so the measured population is a superset of the premature one, and its cost is therefore an upper bound |
| core-equivalent (CE) | §3.3, at first numeric use | the CPU time produced by one fully busy core during the measurement window; 4 CE means four continuously busy cores, or the same total spread across more |

Contract compliance: CE is defined exactly once in the paper's story files, at
its first numeric use, per Contract C and master plan C7. The abstract and the
Introduction use plain language ("about 2% of one CPU core over the measurement
window") and no unexplained acronym. "Wasted poll" does not appear in any prose
owned by Writer A; it survives only in float captions and figure axis labels,
which are the Integration Agent's and Figure Agent's files.

## 10. Research-pivot wording

Introduction ¶7: *"That measurement changed the direction of the work."* followed
by the length contrast, the non-causal boundary, and the reframed question —
from *when the delivery context runs* to *what it may usefully do while it
cannot deliver*.

Diagnosis §3.5: *"Suppressing premature scheduling removed real events, and
direct accounting showed that those events were not the dominant measured
cost."* followed by the design implication that the intervention should service
pending work rather than suppress scheduling.

Conclusion beat 2: *"The mechanisms did what they were built to do; they were
aimed at the wrong cost."*

## 11. Conclusion structure

Five beats, in order:

1. **Discovery** — parallel decryption and ordered delivery each behave
   correctly and can still combine into a receive-path stall on the tested
   single tunnel.
2. **Rejected first hypothesis** — the wake mechanisms removed many polls, but
   the whole measured population occupied only about 0.02 CE on the tested
   receiver.
3. **Mechanism** — bounded work stealing services shared decrypt work while
   preserving the existing ordered delivery path.
4. **Result and boundary** — +1.96% throughput with −3.66% total busy CPU at
   saturation; strong activation and no detected favorable CPU effect at matched
   load; one sentence marking the operating boundary, with a pointer to §5.5.
5. **Next technical step** — stolen-work accounting, per-peer fairness, broader
   kernel and platform validation, a loss-tolerant latency study.

Removed from the previous conclusion: the full three-part cross-regime denial
(now one compact clause pointing at its §5.5 home), the 98.7% counter, the
per-mechanism implementation recap, and the closing generic limitation
sentence. The conclusion does not end on a broad-applicability claim.

## 12. Strong claims introduced, and what was not strengthened

Strengthened to the approved wording column of the master plan §10:

- "We uncover how parallel decryption and per-peer ordered delivery can leave
  the tested single-tunnel receive path unable to advance…"
- "…direct CPU accounting that those polls are far too cheap to explain the
  limit we measured."
- "We design and integrate bounded work stealing into WireGuard's receive path…"
- "…increases throughput by 1.96% and reduces total busy CPU by 3.66% at once."
- "Premature polls were numerous, but cheap."

Deliberately **not** strengthened:

- the incomplete-head interval is never attributed to a single cause;
- the matched-load result is a non-detection, never equivalence or absence;
- the cross-regime reading is an observation about where the payoff appears, and
  the text states that the campaigns cannot test it;
- steering is scoped to the tested configuration;
- no novelty priority, no production-safety claim, no latency claim.

## 13. Guardrail review of flagged words

| Word | Uses in owned prose | Verdict |
|---|---|---|
| bottleneck | §3 title (mandated); §3.1 "a real bottleneck in the tested multi-tunnel case" | Scoped to the tested multi-tunnel case; no universal or fundamental bottleneck claim |
| prove / proves | none | — |
| always | none | — |
| only | "only about 2% of one CPU core", "only the second class is reported", "only re-observe" | Quantitative contrast and scoping; no exclusivity claim |
| no effect | none; the text says "no favorable CPU effect was detected" | Correct non-detection wording |
| equivalent | none except inside the unit name "core-equivalent" | — |
| saturation / saturated | regime names only ("at saturation", "saturated confirmation") | No causal saturation claim |
| threshold | Conclusion: "rather than a threshold we establish" | Explicit denial, not a claim |
| production | Conclusion: "a production design" and "research prototype" | No production-safety claim |
| latency | §3.4 "not packet or application latency"; Conclusion "before any latency claim is made" | Required caveat and a statement that no claim is made |

Banned-vocabulary scan of all four owned prose files returned zero matches for:
breakthrough, groundbreaking, revolutionary, game-changing, definitive,
universally, fundamental bottleneck, eliminates the bottleneck, fixes WireGuard
ordering, proves saturation, solves WireGuard, production-ready, formally safe,
first-ever, optimal budget, zero effect, equivalent treatments, latency
improvement.

Preserved guardrails, verified in the rendered text:

- one tested fixed outer five-tuple;
- no universal steering claim;
- the wake mechanisms reduce their targeted events;
- no detected wake-side throughput improvement;
- empty polls are cheap **on the tested receiver**, and the text says this does
  not make them irrelevant elsewhere or the wake mechanisms redundant;
- incomplete-head intervals are descriptive, not latency, not causally
  decomposed;
- stolen work may belong to another peer and need not be the blocked head — the
  owned prose never implies otherwise and never names the stolen job as the head;
- normal workers continue; ordered delivery is unchanged;
- `wg_steal=4` is described as a per-pass successful-consume bound ("a budget of
  four successful consumes per stealing pass");
- saturated throughput and total busy CPU are the two outcomes declared before
  the runs; efficiency is not mentioned in owned prose;
- the matched-load result is a non-detection;
- no causal saturation, threshold, or interaction claim;
- research-prototype status stated in the Conclusion.

## 14. Numerical invariance

Every value below was checked against the rendered PDF text after the final
build. No value was recomputed, re-rounded, or added from memory.

| Group | Values | Present |
|---|---|---|
| Steering | 4.08–4.13 Gb/s; 8.99 Gb/s; 97.6%; "about 4.1 to 9.0 Gb/s" in the Introduction | yes |
| Wake | about 27%; 13–15%; 56% → 89% | yes |
| Empty poll | 1.14–1.36 µs; 0.0219 CE; 0.0231 CE; "about 2% of one CPU core"; 0.02 CE in the Conclusion | yes |
| Blocking | 150,000–298,000 per window; 35–94 µs; at most about 1% above 1 ms | yes |
| Saturated | 4.17 Gb/s off; 4.25 Gb/s steal4; +1.96%; −3.66% | yes |
| Matched | approximately 3.8 Gb/s; no favorable CPU effect detected | yes |

`+0.0818 Gb/s`, `−0.1757 CE`, `−1.17%`, and all confidence intervals and p
values appear only in Writer B's Evaluation and in Table 3, unchanged.

## 15. Build result

Toolchain: Tectonic (no `latexmk`/`pdflatex` on this host; the Makefile's
fallback chain selects Tectonic).

```
make -C paper clean
make -C paper      -> exit 0
```

| Check | Result |
|---|---|
| Build exit status | 0 |
| Page count | **16** (master plan C9 permits 16 as an intermediate build; §3 is new on this branch and Writer B's condensation of §2 and §5 has not yet been merged) |
| Page size | 612 × 792 pt (US Letter) |
| Rendered abstract | 187 words |
| Undefined references or citations | none; no `??` in the rendered text |
| Duplicate labels | none |
| Overfull `\hbox` | 16 (max 13.80 pt, in `06-related.tex`, Writer B's file); 0 in `01-introduction.tex` and `03-diagnosis.tex`, 1 in `07-conclusion.tex` at 3.11 pt |
| Overfull `\vbox` | 1 (1.90 pt, pre-existing) |
| Underfull `\hbox` / `\vbox` | 32 / 19, the known acmart two-column justification profile |
| Visible TODO/TBD | none |

`\begingroup\setlength{\emergencystretch}{1.5em}` … `\par\endgroup` was applied
to `01-introduction.tex` and `03-diagnosis.tex`, matching the pattern already
used in `04-design.tex` and `05-evaluation.tex`. Measured against a scratch
build of the same source without those two groups, it removes all 16 overfull
hboxes the new prose introduced (8 per file, worst 16.87 pt).

Compared with the base scaffold build, the branch is strictly better on this
metric:

| Build | Unique overfull `\hbox` | Worst overrun |
|---|---:|---:|
| Base scaffold `da95f4a` | 32 | 14.89 pt |
| This branch without the two `\emergencystretch` groups | 32 | 16.87 pt |
| **This branch as committed** | **16** | **13.80 pt** |

The remaining 13.80 pt case is in `06-related.tex`, is unchanged from the base,
and belongs to Writer B.

Visual inspection: pages 1–6 and 16 were rendered at 100–110 dpi and read
directly; the remaining pages were read as extracted text in two-column reading
order. Page 1 shows the three-line title with no orphan and balanced columns.
Figures 3, 4, and 5 (the diagnosis floats) each appear at or after their first
reference, with captions attached and no clipping. The temporary scaffold
placeholder boxes for the architecture and inversion figures are present on
page 4, as expected at this stage.

## 16. Unresolved integration notes

1. **Absolute saturated means appear twice.** The task brief requires the
   Introduction to report 4.17 Gb/s and 4.25 Gb/s; the master plan's contract X6
   assigned the absolutes to §5.3 alone. Both now state them. This is a
   deliberate, brief-mandated duplication. The Integration Agent should keep the
   Introduction's version and confirm §5.3 states them once, not remove them
   from the Introduction.
2. **Page count is 16.** Expected while §3 exists on this branch without Writer
   B's condensation of §2.4–§2.6 and §5.2–§5.5. The four diagnostic results now
   have a single home in §3; Writer B must not restate them with numbers in §5
   (contract X5), which is where the surplus pages come back.
3. **Section 3 title.** The frozen title "Diagnosing the Bottleneck" is the only
   place the singular noun appears without a scope qualifier. It is mandated by
   the brief and the master plan; recorded here so the final scientific audit
   does not read it as an unscoped claim.
4. **Cross-references into Writer B's files.** The owned prose refers to
   `sec:background-inversion`, `sec:design-wakes`, `sec:design-stealing`,
   `sec:design`, `sec:evaluation-saturated`, `sec:evaluation-matched`, and
   `sec:evaluation-comparison`. All resolve against the scaffold's transitional
   labels; the Integration Agent must re-verify them after the label contract in
   `V3_IMPLEMENTATION_CONTRACT.md` §3.1 is normalized.
5. **Figure captions still duplicate body text.** Figure 4's caption repeats the
   "does not prove the wake changes redundant" sentence that §3.3 now owns, and
   Figure 5's caption repeats the not-latency caveat that §3.4 now owns. Both
   are float files and outside Writer A's ownership; the master plan §15
   caption/body duplication rule assigns both to the body.
6. **Scaffold placeholders.** The architecture and inversion placeholder boxes
   and the v2 asset bindings remain, as the contract intends at this stage.

---

*Writer A, v3 story implementation pass. No figure, table, script, bibliography,
data, analyzer output, or experimental file was modified, and no section file
owned by another agent was edited.*
