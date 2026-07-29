# Final language audit

**Reviewed base:** `059ca9ac99c7fde1425963273b87e879d2a509b4` (paper/integration)
**Review branch:** `paper/final-language`
**Compiler:** Tectonic 0.16.9 (Makefile fallback; latexmk/pdflatex unavailable)
**Scope:** final abstract, whole-paper language and flow, and prose-only
reduction of significant LaTeX overflows. No scientific meaning, mechanism,
number, endpoint hierarchy, experimental scope, figure, or table was changed.

## Files edited

- `paper/abstract.tex` (written from empty placeholder)
- `paper/02-introduction.tex`
- `paper/03-background-motivations.tex`
- `paper/06-related.tex`
- `docs/paper/FINAL_LANGUAGE_AUDIT.md` (this file)

Not edited: `paper/04-contributions.tex`, `paper/05-evaluation.tex`,
`paper/07-conclusion.tex` (already clean after both review passes; their number
multisets are unchanged because they were not touched), `paper/main.tex`,
`paper/reference.bib`, `paper/tables/*`, `paper/figures/*`, `report/`, and all
authoritative/review documents.

## Abstract

**Word count:** 219 (target 180--220).
**Structure:** problem -> why it matters -> mechanism -> platform -> saturated
result -> matched-load result -> scoped interpretation -> latency limitation.
**Notation:** `CI95` matches the body; `core-equivalents` is spelled out because
the abstract stands alone before the CE definition in Section 2.6.

### Sentence-by-sentence fact mapping (`ABSTRACT_FACTS.md`)

| # | Abstract sentence (abridged) | Source fact |
|---|---|---|
| 1 | WireGuard decrypts in parallel but delivers in per-peer arrival order | A, row 1 |
| 2 | Each packet is published to both the ordered queue and the decrypt ring; decryption can complete out of order | A, row 1 |
| 3 | A later packet finishes before the head; the poll stalls; pending jobs remain in the ring | A, row 2 (single-tunnel binding: F and Sections 1/2.4) |
| 4 | We present `wg_steal`, a bounded mechanism | H (contribution) + B |
| 5 | The NAPI/softirq context synchronously consumes and decrypts a bounded number of ring jobs | B, row 1 |
| 6 | At most four per stealing pass | B, row 2 |
| 7 | Normal workers continue; delivery still advances through the per-peer ordered queue | B, row 3 |
| 8 | We evaluate `wg_steal=4` on two 10-GbE CloudLab servers, paired randomized blocks | C (platform) + B, row 2 |
| 9 | Saturated: +1.96% throughput, -3.66% total busy CPU, co-primary | D |
| 10 | Matched ~3.8 Gb/s: no favorable CPU effect detected; -1.17%, CI95 [-0.245,+0.134] CE | E |
| 11 | Consistent with a payoff as the pinned path approaches its processing limit; establishes no threshold, causal effect, or interaction test | F + G, row 2 |
| 12 | We make no user-visible latency claim | G, row 1 |

**Numbers in the abstract:** 1.96%, 3.66% (co-primary, fact D); 3.8 Gb/s,
-1.17%, CI95 [-0.245,+0.134] (fact E); "four per stealing pass" and
`wg_steal=4` (fact B); "two 10-GbE" servers (fact C). No number originates from
memory; every figure traces to `ABSTRACT_FACTS.md`.

**Limitations included:** matched-load non-detection with its CI (E);
cross-regime interpretation bounded against threshold/causal/interaction claims
(F, G2); explicit no-latency-claim (G1). The matched-load result is never called
null, zero, equivalent, unchanged, or identical.

## Whole-paper language pass

The paper had already passed narrative and technical readability review, so the
pass was a copyedit rather than a rewrite. No banned filler or certainty-
inflation phrase was present (grep clean for the section-6 list). Edits below
tighten flow and remove low-value words; each preserves meaning and every number.

### `paper/02-introduction.tex`
- Wake-side paragraph: relocated the Mounah citation off the end-of-line tie,
  cut "substantially" (the numbers carry it) and "which is," and merged the
  final two sentences while keeping "real but cheap" ("The wake-side changes are
  real and work as intended; they are simply not where the detectable cost
  lives").
- Results paragraph: joined the near-one-CE observation to the co-primary result
  as one sentence; moved the matched-load CI into a parenthetical after the
  estimate (mirrors the abstract); merged the mechanism-counter sentence with
  "so the mechanism remained active."
- Contributions list: "and that quantifies" -> "and quantifies."

### `paper/03-background-motivations.tex`
- §2.3: removed the mild filler "are worth stating plainly, because both" ->
  "Two points guard against a natural misreading"; "We call this pattern" ->
  "We call this."
- §2.5: recast the empty-poll accounting sentence ("Over a measurement window,
  the summed duration of all empty polls is only about 0.02 core-equivalents");
  "it locates the cost, and it redirects" -> "it locates the cost and redirects."
- §2.6: "so we report CPU in" -> "so we report it in."

### `paper/06-related.tex`
- WireGuard paragraph: merged the Mounah move/keep contrast into one sentence
  ("They move that processing into kthreads or workqueues, whereas we keep NAPI
  in softirq..."); made the XDP action list active ("dropping, transmitting, or
  redirecting selected traffic early and passing the rest into the stack").
- NAPI/steering paragraph: "outer-flow hashing configuration" -> "outer-flow
  hashing"; "one queue rather than being divided across queues" -> "a single
  queue rather than being split across cores" (removes the queue/queues echo).

### Repetitions removed
- The Introduction/Background/Design/Conclusion division was preserved. The
  Introduction still previews the headline result while Background teaches and
  Conclusion summarizes; no full explanation was duplicated. The redundant
  second reference to "NAPI/GRO processing" in Related Work was reduced to "that
  processing," and the "queue ... queues" echo in Related Work was removed.

## Terminology and technical consistency

- Canonical terms unchanged: device-wide decrypt ring, per-peer ordered queue,
  ordered head, incomplete head, decrypt worker, receive poll, stealing pass,
  steal budget, core-equivalent, matched load, uncapped saturated regime,
  non-detection.
- The four structures (NIC RX queue, device decrypt ring, cryptographic
  workqueue, per-peer ordered queue) remain distinct; the abstract keeps NIC
  ingress separate from WireGuard's per-peer NAPI consumer implicitly by never
  conflating them.
- Mechanism semantics preserved and verified in the rendered PDF: round-robin
  CPU selection of a work item (not packet reservation); workers consume the
  shared device-wide ring; a pending ring job is not worker-owned; locked
  consume transfers exclusive ownership; the ring does not preserve order;
  ordered delivery is a WireGuard correctness property, not a UDP/IP requirement.
- `wg_steal=4` semantics preserved: up to four successful consumes per pass; one
  NAPI CPU; sequential; device-wide ring; a job may belong to another peer;
  fewer than four possible; workers continue; multiple passes per poll; delivery
  through the ordered queue; no ordering bypass. The abstract states "at most
  four per stealing pass" and `wg_steal=4`, making clear that four is a per-pass
  budget, not four workers or cores.
- No terminology inconsistency between the abstract, narrative, and technical
  sections was found.

## Scientific and numerical audit

- **Endpoint hierarchy:** Gate A throughput and total busy CPU remain co-primary;
  efficiency remains secondary and derived; Gate B total busy CPU remains the
  single primary. Unchanged.
- **Gate A scope:** uncapped saturated single-tunnel; same-instantiation paired
  confirmation, not fresh-node replication. Unchanged.
- **Gate B:** primary CPU non-detection; -1.17%, CI95 [-0.245,+0.134] CE spans
  benefit and cost; favorable 3/8; "does not establish equivalence or absence."
  Unchanged; the abstract mirrors this exactly.
- **Counters:** classifier and pull counts remain descriptive mechanism evidence
  (743,942 -> 10,021, ~98.7%; ~2.32 million pulls).
- **Cross-regime:** "consistent with"; no threshold, no causal saturation, no
  formal interaction. The abstract and Introduction match this wording.
- **Latency:** no user-visible latency claim anywhere; the closed-loop probe is
  withdrawn.
- **Safety:** research prototype; no production-safety or formal-verification
  claim.
- **Numerical invariance:** for all six section files, the sorted numeric-token
  multiset is **byte-identical** to base:

  | File | Result |
  |---|---|
  | 02-introduction.tex | IDENTICAL |
  | 03-background-motivations.tex | IDENTICAL |
  | 04-contributions.tex | IDENTICAL (untouched) |
  | 05-evaluation.tex | IDENTICAL (untouched) |
  | 06-related.tex | IDENTICAL |
  | 07-conclusion.tex | IDENTICAL (untouched) |

  The abstract introduces only numbers from `ABSTRACT_FACTS.md` (see mapping).

## Layout audit

| Metric | Baseline (integration head, empty abstract) | Final (with abstract) |
|---|---|---|
| Overfull hboxes | 41 | 33 |
| Maximum overfull | 23.18924 pt | 9.79837 pt |
| Overfull vboxes | 0 | 0 |
| Underfull hboxes | 30 | 30 |
| Underfull vboxes | 10 | 12 |

Every overfull box greater than ~5 pt was inspected against the rendered PDF.
The significant fixes (all prose-only; no `\sloppy`, `\emergencystretch`, font,
spacing, or geometry change) were:

- Introduction wake-side paragraph (23.19 pt): the widest box in the paper,
  caused by a `~\cite{mounah2025}` non-breaking tie at a line end. Relocating
  the citation and tightening the paragraph removed it.
- Introduction matched-load CI (16--17 pt cluster): the wide inline-math
  interval `$[-0.245,+0.134]$` tied to "core-equivalents." Reordering the CI
  into a parenthetical and relaxing the tie removed the cluster.
- Related Work WireGuard paragraph (20--22 pt): unbreakable slashed `NAPI/GRO`
  tokens plus a dense action list. Merging the move/keep contrast and making the
  XDP list active reflowed it; the redundant second `NAPI/GRO` was dropped.
- Related Work NAPI/steering paragraph (17.85 pt): removed the "queue/queues"
  echo and "configuration," reflowing the `five-tuple` line.
- Background §2.5 (16.42 pt) and §2.3 (14.40 pt): tightened the empty-poll
  accounting and the head-of-line naming sentences.

**Remaining warnings:** 33 overfull hboxes, all under 10 pt (largest 9.80 pt in
the Introduction results paragraph, whose wide inline-math CI is intrinsic to a
two-column measure). These are visible only as normal justification variation;
none protrudes into the margin in the rendered PDF. Underfull vboxes rose by two
(10 -> 12) from the page-1 reflow after inserting the abstract; underfull boxes
add whitespace only and are not visible protrusions. The one Inconsolata-italic
font-substitution note and the BibTeX optional-metadata notes are cosmetic and
predate this pass.

## Page count

Baseline (empty abstract): 13 pages. Final (219-word abstract): **13 pages**.
Inserting the abstract briefly produced a 14th page; tightening repetitive prose
in the narrative sections returned the article to 13 pages without deleting any
limitation, confidence interval, endpoint, mechanism detail, threat to validity,
or future-work constraint.

## Build and visual audit

- `make -C paper` exit 0; abstract renders correctly on page 1.
- No undefined citations or references; no duplicate labels.
- All 4 conceptual figures, 6 quantitative figures, and 3 tables resolve and
  appear near their references.
- All 13 pages read in two-column order: no clipped text, overlapping label,
  broken URL, malformed bibliography entry, visible TODO/TBD, or leftover review
  comment.
- Tree clean after `make distclean`.

## Unresolved questions for Agent 1

1. **Author metadata.** `paper/main.tex` still marks author order and contact
   details provisional. Not in this pass's edit scope.
2. **BibTeX optional metadata.** Empty publisher/address notes remain (cosmetic);
   may be filled from verified primary records if desired.
3. **Commit granularity.** The narrative language edits and the overflow
   reductions are the same prose edits (tightening a paragraph improved both flow
   and line-breaking), so they are recorded as one narrative commit rather than
   two artificial ones. Flagged for transparency.
4. Nothing scientific is unresolved; no guardrail decision was reopened.

## Final recommendation

The abstract is complete and fact-grounded, the whole-paper language pass is
applied without altering any result, all numeric multisets are invariant, the
maximum layout overflow dropped from 23.19 pt to 9.80 pt with no new overfull
vbox, and the article renders cleanly at 13 pages. Ready for Agent 1's final
scientific audit.
