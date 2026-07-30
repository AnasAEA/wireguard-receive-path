# V3 Implementation Contract

This document freezes the source-layout and cross-agent interface for version 3
of the WireGuard paper. It implements the decisions in
`V3_MASTER_REVISION_PLAN.md` and the task-specific long-form label contract.
Where the master plan records older shorthand labels, the labels below
supersede them.

Implementation branches must start from `paper/v3-scaffold`. Writers and the
Figure Agent must not rename files, labels, or interfaces on their own branches.
The Integration Agent owns final assembly and resolves any requested structural
change.

## 1. Final source layout

The article loads these files in this order:

| Order | Source file | Owner |
|---:|---|---|
| — | `paper/abstract.tex` | Writer A |
| 1 | `paper/01-introduction.tex` | Writer A |
| 2 | `paper/02-background.tex` | Writer B |
| 3 | `paper/03-diagnosis.tex` | Writer A |
| 4 | `paper/04-design.tex` | Writer B |
| 5 | `paper/05-evaluation.tex` | Writer B |
| 6 | `paper/06-related.tex` | Writer B |
| 7 | `paper/07-conclusion.tex` | Writer A |

`paper/main.tex` is split by region. Writer A owns only the title and
front-matter text. The Integration Agent owns the input order, packages,
assembly, and all other regions.

## 2. Stable float interface

Section files contain only one-line float inputs:

```tex
\input{floats/figNN-name}
```

The complete figure environment, asset binding, accessibility description,
caption, and final label live in the corresponding Integration-Agent-owned
file:

| Interface file | Final label | Intended section |
|---|---|---|
| `paper/floats/fig01-architecture.tex` | `fig:architecture` | Background |
| `paper/floats/fig02-inversion.tex` | `fig:inversion` | Background |
| `paper/floats/fig03-stealing.tex` | `fig:stealing` | Design |
| `paper/floats/fig04-steering.tex` | `fig:steering` | Diagnosis |
| `paper/floats/fig05-wake-cost.tex` | `fig:wake-cost` | Diagnosis |
| `paper/floats/fig06-blocking.tex` | `fig:blocking` | Diagnosis |
| `paper/floats/fig07-saturated.tex` | `fig:saturated` | Evaluation |
| `paper/floats/fig08-matched.tex` | `fig:matched` | Evaluation |

Writers may move or insert the one-line input only inside a section file they
own. Writers must not edit a float file, figure environment, asset path,
accessibility description, caption, figure label, or final figure reference.
The Figure Agent proposes caption text only in
`docs/paper/V3_CAPTION_DRAFTS.md`.

## 3. Frozen label contract

### 3.1 Sections and subsections

The final section labels are:

```text
sec:introduction

sec:background
sec:background-contexts
sec:background-queues
sec:background-inversion

sec:diagnosis
sec:diagnosis-steering
sec:diagnosis-wakes
sec:diagnosis-cost
sec:diagnosis-blocking
sec:diagnosis-implication

sec:design
sec:design-detection
sec:design-wakes
sec:design-stealing
sec:design-correctness
sec:design-budget

sec:evaluation
sec:evaluation-methodology
sec:evaluation-budget
sec:evaluation-saturated
sec:evaluation-matched
sec:evaluation-comparison
sec:evaluation-scope

sec:related
sec:conclusion
```

These are the only final public section-label names. Labels left temporarily on
v2 subsections during the scaffold pass are transitional and must not survive
final integration.

### 3.2 Figures

The final figure labels are:

```text
fig:architecture
fig:inversion
fig:stealing
fig:steering
fig:wake-cost
fig:blocking
fig:saturated
fig:matched
```

The retired labels `fig:recv-inversion`, `fig:investigation`,
`fig:steal-panels`, `fig:gate-a`, and `fig:gate-b` must not be restored.

### 3.3 Tables

The final table labels are:

```text
tab:treatments
tab:steal-sweep
tab:confirmation
```

The retired labels `tab:design-knobs` and `tab:confirmation-results` must not be
restored.

## 4. File ownership

### 4.1 Writer A

Writer A owns:

- `paper/main.tex`, title and front-matter text only;
- `paper/abstract.tex`;
- `paper/01-introduction.tex`;
- `paper/03-diagnosis.tex`;
- `paper/07-conclusion.tex`;
- `docs/paper/V3_STORY_IMPLEMENTATION_AUDIT.md`.

Writer A defines the diagnosis terminology, the core-equivalent unit at its
first numeric use, the rejected wake-cost hypothesis, and the story-level
boundary language.

### 4.2 Writer B

Writer B owns:

- `paper/02-background.tex`;
- `paper/04-design.tex`;
- `paper/05-evaluation.tex`;
- `paper/06-related.tex`;
- `docs/paper/V3_TECHNICAL_PROSE_AUDIT.md`.

Writer B defines the two NAPI contexts, the queue and ordering model, the
`MISSED` protocol, mechanism correctness, methodology, campaign-specific
results, and scope.

### 4.3 Figure Agent

The Figure Agent owns:

- `paper/figures/conceptual/v3_*`;
- `paper/figures/generated/v3_*`;
- plotting or conceptual scripts whose output is specific to the v3 figures;
- `docs/paper/V3_FIGURE_IMPLEMENTATION_AUDIT.md`;
- `docs/paper/V3_CAPTION_DRAFTS.md`.

The Figure Agent owns visual implementation and caption drafts, but not article
assembly, final captions, or references.

### 4.4 Integration Agent

The Integration Agent owns:

- final assembly of `paper/main.tex`;
- every file under `paper/floats/`;
- `paper/Makefile`;
- final captions and accessibility descriptions;
- final figure assets selected by the float files;
- all final labels and cross-references;
- `paper/tables/*` and `paper/reference.bib`;
- final layout, transition, scientific, build, and visual audits.

The Integration Agent may resolve duplication and transitions but must not
introduce a new scientific claim. A scientific gap is returned to the owning
writer.

## 5. Forbidden overlapping edits

Writer A and Writer B must not edit the same section file. Writer A's only
permitted region in `paper/main.tex` is title/front-matter text; Writer B must
not edit `paper/main.tex`.

Both writers must not edit:

- `paper/floats/*`;
- `paper/figures/*`;
- `paper/tables/*`;
- `paper/reference.bib`;
- plotting scripts;
- raw data.

The Figure Agent must not edit:

- `paper/main.tex`;
- `paper/abstract.tex`;
- `paper/01-introduction.tex`;
- `paper/02-background.tex`;
- `paper/03-diagnosis.tex`;
- `paper/04-design.tex`;
- `paper/05-evaluation.tex`;
- `paper/06-related.tex`;
- `paper/07-conclusion.tex`;
- `paper/floats/*`;
- `paper/tables/*`;
- `paper/reference.bib`.

No implementation agent may modify `report/`, experimental code, analyzer
outputs, or raw data as part of the paper rewrite.

## 6. Cross-writer contracts

### Contract A — two NAPI contexts

Writer B defines early in Background:

- NIC-driver NAPI drains a hardware RX queue;
- WireGuard uses a separate per-peer NAPI object to advance its ordered queue;
- steering affects the first;
- blocking and stealing concern the second.

Writer A may rely on this explanation after Background and must not repeat the
full definition.

### Contract B — P1/P2 order

Approved explanation:

> The evaluated WireGuard implementation appends packets to a per-peer queue
> in arrival order. Its single consumer examines only the front entry and
> stops when that entry is still UNCRYPTED. It therefore never reaches P2
> while P1 remains incomplete.

The paper must not state a generic UDP/IP ordering requirement.

### Contract C — core-equivalent

Writer A defines CE at its first numeric use in Section 3.3:

> One core-equivalent is the CPU time produced by one fully busy core during
> the measurement window.

Writer B must not repeat the full definition later. Evaluation may refer back
to Section 3.3. The abstract must prefer:

> about 2% of one CPU core over the measurement window

and must not use unexplained `0.02 CE`.

### Contract D — poll terminology

Use:

- **premature poll:** a poll scheduled before the ordered head can advance;
- **empty poll:** a measured poll invocation that delivers zero packets.

Reader-facing prose must avoid “wasted poll” except when naming a historical
counter or artifact field. Writer A owns the definitions and the explanation
that the measured empty-poll population is a superset of premature polls.
Writer B uses the terms without redefining them.

### Contract E — campaign names

Use:

- **saturated confirmation**;
- **matched-load confirmation**.

Do not use reader-facing “Gate A” or “Gate B”. Historical artifact names and
paths remain unchanged.

### Contract F — exploratory and confirmatory estimates

Approved explanation:

> The exploratory budget sweep observed +4.15% for budget four and used that
> result partly to select the budget. The later randomized paired campaign was
> a separate confirmation and produced the main estimate of +1.96%.
> Selecting the best observed budget can make the exploratory estimate look
> larger; the two values are not contradictory.

The sweep chose the parameter; the confirmation measured the effect. Neither
estimate may be called wrong or a correction of the other.

### Contract G — saturated absolute throughput

Authoritative means:

```text
off mean:    4.1650 Gb/s
steal4 mean: 4.2469 Gb/s
```

Approved rounded prose:

```text
4.17 Gb/s off
4.25 Gb/s with steal4
```

The paired treatment difference remains:

```text
+0.0818 Gb/s
+1.96%
```

These are `iperf3` goodput values and the saturated campaign's declared
throughput endpoint. Do not call this operating point close to the 10-GbE wire
limit.

### Contract H — cross-regime operating point

The matched campaign is approximately 87% of the saturated campaign only when
the same `wg0` delivered-rate metric is used:

```text
matched load_window_gbps mean:              3.8017 Gb/s
saturated off rx_window_gbps mean:          4.3716 Gb/s
3.8017 / 4.3716 = 0.8696:                   about 87%
```

Do not compare matched `wg0` rate directly with saturated `iperf3` goodput
without explicitly acknowledging the metric difference. In particular,
`3.8017 / 4.1650 = 91.3%` is a forbidden mixed-metric comparison.

The ratio is optional. Use it only when it helps comprehension and its
like-for-like `wg0` metric is stated. The saturated `rx_window_gbps` value is
descriptive and is not promoted to a primary endpoint.

## 7. Shared terminology and numerical interface

Across both writers:

- “ordered head” means the front of the evaluated per-peer queue;
- “device-wide decrypt ring” and “per-peer ordered queue” are different
  structures and must not be collapsed into “the queue” when ambiguous;
- “steal4” means at most four successful consumes in one steal pass, not four
  CPUs, threads, workers, guaranteed jobs, or a whole-poll limit;
- normal workers continue while the current NAPI/softirq CPU decrypts stolen
  work synchronously;
- a stolen job need not belong to the blocked peer;
- completion uses the normal path and ordered delivery is not bypassed;
- classified blocking duration is descriptive and is not packet or application
  latency;
- the matched result is a non-detection, never equivalence;
- mechanism counters are descriptive, never endpoints;
- the implementation is a research prototype.

Cross-file numeric statements must use the values in Contracts C, F, G, and H
and in `CLAIM_EVIDENCE_MATRIX.md`. No writer may recompute, re-round, or
strengthen them independently.

## 8. Temporary scaffold content

The scaffold deliberately contains temporary material so all implementation
branches compile:

1. `paper/floats/fig01-architecture.tex` contains a visibly marked
   non-scientific architecture placeholder.
2. `paper/floats/fig02-inversion.tex` contains a visibly marked
   non-scientific inversion placeholder.
3. `paper/floats/fig03-stealing.tex` through
   `paper/floats/fig08-matched.tex` temporarily bind the audited v2 assets and
   captions to the stable v3 interfaces.
4. `paper/03-diagnosis.tex` contains a visible non-scientific compilation
   notice before Writer A supplies the section.

Items 1, 2, and 4 are forbidden in final integration. The v2 bindings in item 3
must be replaced with the corresponding audited `v3_*` assets and final
captions. No scaffold notice, placeholder box, v2 asset binding, or temporary
caption may survive the v3 release candidate.

## 9. Final integration responsibilities

The Integration Agent must:

1. merge the two writing branches and the figure branch from the common
   scaffold base;
2. preserve the source-file ownership boundary while resolving transitions;
3. remove the diagnosis notice and both placeholder boxes;
4. select the eight final `v3_*` assets and verify that every float uses the
   matching asset, caption, description, and frozen label;
5. apply final captions from the Figure Agent's drafts after scientific review;
6. ensure each float appears at or after its first reference and in its intended
   section;
7. remove every transitional v2 label and normalize all references to the
   frozen label contract;
8. confirm exactly one CE definition, one two-NAPI explanation, and one P1/P2
   implementation explanation;
9. enforce the poll and campaign terminology contracts in the final PDF;
10. preserve endpoint hierarchy, non-detection wording, prototype scope, and
    every scientific guardrail;
11. verify the absolute throughput means and any optional 87% comparison
    against the evidence matrix before publication;
12. rebuild after section, float, table, and v3 figure changes;
13. run the final reference, duplicate-label, numerical, scientific, visual,
    grayscale, font-embedding, and page-layout audits;
14. confirm that `report/`, experimental code, analyzer outputs, and raw data
    remain unchanged.

Final integration is blocked if any temporary scaffold content remains.
