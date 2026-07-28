# Technical readability review

**Reviewed base:** `db6ef33ff6aaf6bba562120eb16075bbff72bd9e` (paper/narrative)
**Review branch:** `paper/technical-readability-review`
**Reviewer scope:** prose-level readability only. No statistic, endpoint
hierarchy, limitation, code semantic, or figure datum was changed.

## Files inspected

- Full article in order: `02-introduction`, `03-background-motivations`,
  `04-contributions`, `05-evaluation`, `06-related`, `07-conclusion`.
- `docs/paper/`: NARRATIVE_STYLE_GUIDE, ARTICLE_PLAN, SCIENTIFIC_GUARDRAILS,
  TERMINOLOGY, CLAIM_EVIDENCE_MATRIX.
- `paper/tables/`: design_knobs, steal_sweep, confirmation_results.
- `paper/figures/generated/` (6 PDFs) and `paper/figures/conceptual/` (4 PDFs).
- Compiled PDF read in two-column order (13 pages, build exit 0).

## Files edited

- `paper/04-contributions.tex` (Design and Implementation)
- `paper/05-evaluation.tex` (Evaluation)
- `docs/paper/TECHNICAL_READABILITY_REVIEW.md` (this file)

## Section diagnosis

### Design and Implementation (Section 3)

Technically precise and correctly ordered, but it began at the implementation
without re-establishing the reader's position, and it repeated Background's
system model at teaching length before adding new precision.

| ID | Issue | Class |
|---|---|---|
| D1 | No section opening; jumped from Background straight into the execution model, so the wake-side/stealing distinction was never framed. | REQUIRED |
| D2 | 3.1 re-taught the two-queue model already given in Background 2.1-2.2. | RECOMMENDED |
| D3 | 3.4 opened on a bare code symbol (`wg_steal` acts after...) with no motivating sentence. | REQUIRED |
| D4 | 3.5 stated release/acquire semantics with no reader-facing interpretation. | RECOMMENDED |
| D5 | 3.3 packed three concurrency guarantees into one sentence. | RECOMMENDED |

### Evaluation (Section 4)

Methodology correctly preceded results and every guardrail was already
respected. The weaknesses were entry points: several subsections opened with a
design detail or a result rather than the question being asked, and internal
campaign labels appeared before the reader could know what they meant.

| ID | Issue | Class |
|---|---|---|
| E1 | 4.1 used "Gate A"/"Gate B" before either was introduced. | REQUIRED |
| E2 | 4.1 statistics paragraph was a single dense block; pairing rationale was never given. | RECOMMENDED |
| E3 | 4.2, 4.3, 4.4, 4.6, 4.7, 4.9 opened with statements/labels rather than the scientific question. | RECOMMENDED |
| E4 | 4.7 question-first opener called the receive core "the binding resource," which is too categorical (Agent 1 review). | REQUIRED |

## Changes made

### `paper/04-contributions.tex`

1. **Added a section opening** bridging from Background: ordered delivery has
   stopped at an incomplete head, pending work remains, wake-side mechanisms
   change *when* the poll runs, stealing changes *who* performs pending
   decryption. Includes a roadmap of the subsections. (D1)
2. **Compressed 3.1 paragraph 1** into an explicit restatement ("We restate the
   two structures of Section 2.1 at the precision the mechanism requires").
   Every technical fact retained, including that the ring may hold packets from
   any peer. (D2)
3. **Compressed 3.1 paragraph 3** (the inversion recap) from four sentences to
   one, cross-referencing Background instead of re-deriving. (D2)
4. **Split the producer-gating sentence** in 3.3 into an enumerated three-part
   protocol plus a plain statement of what it prevents. (D5)
5. **Added a motivating opening to 3.4** before the first code symbol: the
   blocked poll is the context that observed the stall and has no delivery work
   until the head completes. (D3)
6. **Added a release/acquire gloss** in 3.5: a poll observing a terminal state
   also observes the decrypted contents written before it. (D4)

### `paper/05-evaluation.tex`

1. **Replaced premature internal labels** in 4.1 with reader-facing names plus
   forward cross-references (`sec:eval-gatea`, `sec:eval-gateb`). (E1)
2. **Split "Experimental hierarchy and statistics"** into "Experimental
   hierarchy" and "Paired blocks and statistics". (E2)
3. **Added the pairing rationale**: a bare-metal receiver drifts over a
   multi-hour campaign, so within-block contrasts cancel shared drift that
   pooled per-treatment means would not. Consistent with 4.10's existing
   "Randomized blocks control temporal drift within each campaign." (E2)
4. **Added a one-clause gloss for Holm adjustment.** (E2)
5. **Added scientific-question openers** to 4.2, 4.3, 4.4, 4.6, 4.7, 4.9, with
   varied phrasing to avoid a mechanical repeated shape. (E3)
6. **Rescoped the 4.7 opener** (E4): from "where the receive core is the binding
   resource" to "in the uncapped saturated regime, where RX/softirq processing
   approaches one core-equivalent." The later cross-regime interpretation (4.9)
   already reads "consistent with... as the pinned RX/softirq core approaches
   its binding limit. It does not [establish]...", so no causal claim is made.

## Suggestions NOT applied (would touch non-owned files or evidence)

| # | Suggestion | Why not applied | Class |
|---|---|---|---|
| S1 | Figure 5 caption ends with a provenance sentence about the harness summary that reads as methodology, not takeaway. Consider moving provenance to the text and letting the caption state the takeaway. | Presentational; better decided with Agent 1, and provenance wording is evidence-linked. | OPTIONAL |
| S2 | Table 3 (confirmation results) duplicates all four headline contrasts already stated in 4.7/4.8 prose. Consider trimming prose to the co-primaries and letting the table carry the rest. | Table file is not mine to edit, and trimming prose risks dropping a guardrail qualifier. | OPTIONAL |
| S3 | Figure 8 is referenced at the end of 4.5 but floats to the next page. | Float placement; resolving it means moving a float or compressing text for layout, which the brief forbids. | OPTIONAL |
| S4 | `bsteal4` is defined once in 4.1 and reused much later in 4.7. A one-word reminder at reuse would help. | Would require touching the result sentence adjacent to statistics; flagged instead. | RECOMMENDED |
| S5 | "the receive core is the binding resource" also appears in the narrative files (`02-introduction` L72, `03-background-motivations` L139, `07-conclusion` L16), outside this review's authorized set. For whole-paper consistency with the rescoped 4.7 opener, the coordinator may wish to soften these to "approaches its binding limit" phrasing. | Those files are not in this review's authorized edit set. | RECOMMENDED |

## Remaining technical-review questions

1. Confirm the Holm gloss ("controls the chance that any one of several
   secondary comparisons is a false positive") is acceptable phrasing for the
   family-wise error rate at this level of detail.
2. Confirm the pairing rationale sentence matches the actual randomization
   procedure (block = all four treatments, newly shuffled per block).
3. The two review comments carried over from the narrative pass remain open:
   `% EVIDENCE REVIEW` in 02-introduction.tex and `% TECHNICAL REVIEW` in
   06-related.tex.
4. See S5: whether to propagate the rescoped binding-limit wording into the
   narrative files for consistency.

## Repeated concepts: removed vs retained

- **Removed:** the two-queue teaching in Design 3.1; the four-sentence
  inversion recap in Design 3.1.
- **Retained deliberately:** the ordered-head/terminal-state rule (Background
  gives the model, Design gives the exact acquire-load behavior); the budget
  semantics in 3.6, which restate per-pass bounding in full because the
  guardrails require that precision at the point of use.

## Estimated readability improvement

The two sections previously required the reader to hold an unstated frame
(which intervention changes what) and to decode two undefined campaign labels.
Both are now stated where the reader first needs them. The largest single gain
is the Design section opening; the second is question-first subsection entry in
Evaluation. Precision is unchanged: no sentence lost a qualifier, and the
number multiset in both files is unchanged by construction (all edits were to
non-numeric prose).
