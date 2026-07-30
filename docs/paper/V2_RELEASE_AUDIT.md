# V2 Release Audit

Final corrective integration of the v2 WireGuard article: the scientific-audit
branch and the independent visual review merged onto one release candidate,
with every blocker and major finding resolved or disproven by rendered
inspection.

## 1. Integration hashes

| Role | Ref | Commit |
|---|---|---|
| v2 integration base | `paper/v2-integration` | `ca50136ce4f58be1ce737908eb850c33681c48de` |
| Scientific audit head (branch base) | `paper/v2-scientific-audit` | `9a66fcae6060cb8c4a0190445de2cd08c8cb4614` |
| Independent visual review head | `paper/v2-independent-review` | `36bd2768cedaaf875529d9823a03e6fd5384b2ba` |
| Immutable scientific baseline | `paper-rc1` | `609ac218b9d78884145c6ce9590ade0cc4121e4e` |
| Release candidate | `paper/v2-release-candidate` | this branch |

The release candidate is based on the scientific-audit head, because that
branch owns the data-provenance correction, and the independent review branch
was merged into it (`45781fd101d1df4a1c2c9327da1d7a4f4ea52452`) to retain its
audit document. `paper-rc1` and `main` are untouched.

### Gate check, with one discrepancy

The independent review ends with the literal sentinel
**READY FOR V2 RELEASE INTEGRATION**.

The scientific audit does **not** carry the literal string
`READY FOR V2 RELEASE VISUAL AUDIT`; the token appears nowhere in that
branch's tree or commit messages. Its "Release recommendation" section instead
states in prose: *"No unresolved scientific blocker remains after correcting
the empty-poll figure's load-provenance selection. The v2 article is ready for
a release visual audit."* The substantive gate — audit complete, zero
unresolved blockers, readiness for the visual audit declared — is met, so
integration proceeded on that basis. The missing literal token is recorded
here rather than treated as a blocker.

## 2. Scientific-provenance decision

The scientific audit's correction is **accepted and carried forward unchanged**.
`_0539/bpf_d10000_off.txt` stays excluded from the plotted 10-us/`off`
aggregate cost cell, because that observation had a valid probe and per-poll
timing sample but no demonstrated common load for aggregate CE, so it was not
a supportable same-cell aggregate replicate.

One consequence went undocumented in the figure itself, and this integration
closes it. After the exclusion, the empty-poll cost cells hold unequal window
counts — one window per cell except `both` at 0 us, which holds two — and the
figure disclosed neither the counts nor the relationship between the cell-mean
bar and the points it summarizes. Figure 5 now states the per-cell window count
in its note and draws a connector tying a multi-window cell's points to its
mean bar. No datum, source file, filter, aggregation, interval, treatment
label, or experimental status changed; every generator assertion still passes.

No other scientific provenance question remains open.

## 3. Classification of the independent review's recommendations

The review reported **0 BLOCKER, 0 MAJOR, 2 MINOR, 8 COSMETIC**. The absence of
blockers and majors was independently re-verified here by rendered inspection
rather than taken on trust; see section 5.

### Accepted

| ID | Item | Disposition | Rationale |
|---|---|---|---|
| **M1** | Recycled scope caveats | **Accept with modification** | Real and measurable. Reworded the three mid-body repeats only, keeping the abstract and conclusion as the canonical statement, exactly as the review advised. "Detectable payoff" 5 → 2 occurrences; "delayed service of pending decrypt work" 3 → 1. Every qualification is preserved; only wording varies. |
| **C1** | Supervisor block crammed against the email | **Accept** | Confirmed visibly at 150 and 300 DPI: the email-to-supervisor leading was visibly tighter than the leading above it. Softened the negative skip to `-\medskipamount`. Front-matter leading is now even. |
| **C5** | Cell-mean bar floats between two separated points | **Accept with modification** | The review saw this at `ca50136`. The scientific audit's correction **relocated** it rather than removing it: the pattern now occurs in the `both`/0-us cell of panel (c), whose bar sat between points at ~.0048 and ~.0013 with no marker near it. Fixed by connector plus an explicit per-cell window count (see section 2). |

### Rejected

| ID | Item | Rationale for rejection |
|---|---|---|
| **M2** | Full-width evaluation figures land ~2 pages after first reference | The review itself calls this optional, low-priority and "acceptable ACM two-column behavior". Verified here that every figure still appears **after** its first reference, no float precedes its citation, captions stay attached, and the Fig. 7 → Table 3 → Fig. 8 hierarchy holds. Forcing floats earlier risks breaking exactly that verified hierarchy for a presentational gain. Not worth the regression risk at release. |
| **C2** | Supervisors' affiliation line repeats the author's | Accurate and deliberate: author and supervisors genuinely share the team. Folding the two lines into one would attribute a single shared affiliation block in a way that reads as a claim about authorship structure. Preferred the correct, slightly redundant form. |
| **C3** | Orange/green fills collapse to similar grays in Figs. 1(b) and 3 | **Disproven as a defect by rendered inspection.** Full grayscale renders of pages 3 and 5 confirm every colored element carries its own text label ("delivery blocked", "deliver P1, then P2", "P1 decrypting", the (a)/(b) panel titles). Nothing is ambiguous in monochrome; no information depends on hue. Adding hatching would add visual noise to two already dense diagrams. |
| **C4** | "No inferential interval" stated in both figure box and caption | The redundancy is a deliberate scientific guard, and the brief requires preserving all scientific qualifications. A reader who reads only the caption and a reader who reads only the figure each need it. The review agrees keeping both is safe. Removing a guardrail to save one caption line is the wrong trade. |
| **C6** | Fig. 8(a) zoomed y-axis magnifies sub-0.1% load spread | The review's own recommendation is "none required". The panel is a validity check, and the in-figure note ("target 3.8000 Gb/s; worst deviation 0.071%") plus the caption state the true magnitude. Rescaling would flatten the check it exists to perform. |
| **C7** | Overfull hboxes protrude into the margin | Measured rather than assumed. A per-row ink-extent scan of all 15 rendered pages puts the **worst actual protrusion at 6.2 pt (~2.2 mm)**, not the 14.9 pt the TeX log implies — the log measures box overrun including glue and the hanging hyphen, while `microtype` protrusion absorbs most of it. The worst rows are hyphens deliberately hung into the margin by `microtype`. Not a defect; rewording scientific prose to chase it is unjustified. |
| **C8** | Table 3 "Mean effect" units break decimal alignment | The four rows carry **three different units** (Gb/s, CE, Gb/s/CE), so units cannot move to a single column header. A separate unit column or an `siunitx` `S` column would mean retyping four effect sizes that are co-primary and primary endpoint values, for a scanning improvement. Rejected on risk: no numeric transcription for cosmetics at release. |

### Added by this integration, not in the review

| Item | Severity | Disposition |
|---|---|---|
| Gate A Fig. 7(b): block-12 marker covered a digit of "mean −0.1757" | Treated as **major** | **Corrected.** See section 4. |

## 4. Defect found in rendered inspection

The independent review passed Figure 7. Inspecting the standalone figure PDF at
400 DPI showed that the mean annotation was anchored to the panel's right edge,
which is where the last paired block is plotted. In Gate A panel (b) the
block-12 marker was drawn on top of the "5" of **mean −0.1757** — an
observation obscuring a digit of a co-primary effect size that Table 3 also
reports. Panel (a) additionally had a stem bisecting the word "mean".

The collision was structural, not incidental: any dataset whose last block sits
near the mean would reproduce it. The figure's own collision detector missed it
because the annotation was drawn with `claim=False`.

The annotation is now placed at the position along the mean line with the most
clearance. Marker clearance is a **hard constraint** — the generator aborts if
no marker-free placement exists — while stem crossings only lower the placement
score. Both Gate A panels and both Gate B panels are now clear of every marker
and every stem. Only the label's position changed; no datum, interval, mean
line, band, or marker moved.

## 5. Rendered verification

Built from clean state (`make -C paper distclean && make -C paper`) with
Tectonic 0.16.9, exit status 0.

Every page was inspected at fit, 100% (72 DPI, 1:1 with the 612×792 pt page),
printed detail (300–400 DPI on figures and front matter), and in a full
15-page grayscale pass.

| Check | Result |
|---|---|
| Build exit status | 0 |
| Page count | **15** |
| Page size | 612 × 792 pt (US Letter) |
| Abstract word count | **202** (within 185–205) |
| Figures | **8**, all present (3 conceptual, 5 generated) |
| Tables | **3** (Table 1 and 2 column-width, Table 3 full-width) |
| Fonts embedded | All, every font `emb yes / sub yes` |
| Undefined citations/references | None; no `??` in rendered text; all Figure 1–8, Table 1–3 and Section refs resolve |
| Duplicate labels | None |
| Clipping | None; Fig. 4's 97.6% point sits below the 100 gridline, uncut |
| Overlap | None remaining; the Fig. 7 marker-over-digit collision is corrected |
| Hidden observations | None; all 12 Gate A blocks, all 8 Gate B pairs, all 5 dose-response reps per cell, all 3 blocking repetitions, and all 5 cost windows are individually visible |
| Misleading visual encoding | None; zero lines, signs, CI bands, and the descriptive/exploratory/confirmatory distinctions all render as intended |
| Float hierarchy | Intact; every figure follows its first reference, captions attached, Fig. 7 → Table 3 → Fig. 8 preserved |
| Visible TODO/TBD/FIXME | None in rendered text or source |
| Review comments | None |
| Grayscale | Safe throughout via shape coding (Figs. 4, 5, 8), fill/open coding (Figs. 7, 8), monochrome (Fig. 6), and redundant text labels (Figs. 1–3) |

## 6. Final title and front matter

Title, unchanged and confirmed as correctly scoped:

> **Diagnosing WireGuard Receive-Path Bottlenecks: From Receive Steering to
> Bounded Work Stealing**

It renders on two balanced lines. Running heads are the short title on odd
pages and `Anas Ait El Hadj` on even pages.

Rendered front matter:

> Anas Ait El Hadj
>
> Inria, KrakOS team (LIG)
>
> Grenoble, France
>
> anas.ait-el-hadj@grenoble-inp.org
>
> **Supervised by:** Alain Tchana and André Freyssinet
>
> Inria, KrakOS team (LIG)

Only Anas is encoded with `\author` and `\shortauthors`; the supervision credit
is a separate title-area block and is not in PDF author metadata. No CNRS
affiliation, no venue, DOI, ISBN, funding, or invented contact metadata. The
leading between the email and the supervisor block is now even (C1). `André`
renders with its accent.

## 7. Final figure inventory

| # | File | Placement | Verdict |
|---|---|---|---|
| 1 | `v2_recv_inversion.pdf` | p. 3, full width | Pass |
| 2 | `v2_investigation.pdf` | p. 4, column width | Pass |
| 3 | `v2_stock_vs_steal.pdf` | p. 5, full width | Pass |
| 4 | `v2_steering.pdf` | p. 9, full width | Pass |
| 5 | `v2_wake_cost.pdf` | p. 10, full width | Pass, **changed** (per-cell n disclosed, mean bar connected) |
| 6 | `v2_blocking.pdf` | p. 11, full width | Pass |
| 7 | `v2_gate_a.pdf` | p. 12, full width | Pass, **changed** (mean annotation placement) |
| 8 | `v2_gate_b.pdf` | p. 13, full width | Pass, **changed** (same shared placement logic) |

Tables: Table 1 `design_knobs` (p. 6), Table 2 `steal_sweep` (p. 10), Table 3
`confirmation_results` (p. 12, full width, CI95 shown untruncated including the
zero-crossing `[−0.245, +0.134]` CE).

## 8. Numerical invariance

The rendered text of the release candidate was compared token-by-token against
the rendered text of the scientific-audit head:

- Baseline numeric tokens: **639**. Release candidate: **640**.
- Tokens present in the baseline but absent from the release candidate: **none**.
- Tokens added: exactly one `0`, from the new Figure 5 note text "two for both
  at 0 µs".

Every effect size, confidence interval, p value, favorable fraction, percentage,
count, and load figure is bit-identical in the rendered output. The full prose
diff contains only the seven intended edits (three caveat rewordings, one
phrase variation, the Figure 5 note, and the two mean-annotation moves) plus
reflow.

## 9. Scientific guardrails preserved

Verified present in the rendered text after editing:

- Gate B is a non-detection: "not equivalence", "does not establish
  equivalence", "not evidence of no effect".
- No threshold, causal saturation effect, or formal interaction is claimed —
  "neither a saturation threshold", "nor an exclusive operating threshold".
- Blocking measurements are "not packet or application latency" (×3).
- "No user-visible latency claim" (×2).
- "Research prototype" (×2); production safety is not claimed.
- Gate A and Gate B are "not independent fresh-node replications".
- Cost durations are "upper bounds"; the dose response is "exploratory";
  Fig. 4's whisker is "not a confidence interval".
- The cross-regime reading is "descriptive rather than causal".
- The wake dose response "does not establish an application-level benefit".

Endpoint hierarchy (Gate A co-primary throughput and total CPU; efficiency
secondary and derived; Gate B primary total CPU), mechanism semantics, and
experiment status labels are unchanged.

## 10. Warning profile

Non-blocking, from the final clean build:

| Warning | Count |
|---|---|
| Overfull `\hbox` | 32 (largest box overrun 14.89 pt; **worst measured ink protrusion 6.2 pt**) |
| Overfull `\vbox` | 1 (1.904 pt) |
| Underfull `\hbox` | 25 |
| Underfull `\vbox` | 18 (two-column `\flushbottom` justification) |
| Font substitution | 1, the known Inconsolata italic fallback |
| BibTeX | optional-metadata notices only |

None corresponds to a visible defect; the page-by-page inspection in section 5
found no clipping, overlap, missing asset, or malformed bibliography.

## 11. Release recommendation

All scientific blockers are resolved. The independent review reported no
blocker and no major finding, and that verdict was re-verified here by
independent rendered inspection rather than accepted on trust — a process that
surfaced and corrected one additional major-class defect (a data marker
obscuring a digit of a co-primary effect size) that the review had passed.

The build is clean at 15 pages with all fonts embedded, no undefined
references, no duplicate labels, all eight figures, all three tables, no
clipping, no overlap, no hidden observation, no misleading visual encoding, no
visible TODO/TBD, and no review comments. Numerical output is invariant, and
every scientific qualification is preserved.

**The v2 article is recommended for release, pending user PDF review.**
