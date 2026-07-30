# V2 Independent Visual, Layout, and Prose-Quality Review

**Reviewer role:** independent visual / layout / prose-quality reviewer (read-only pass).
**Under review:** `paper/v2-integration` @ `ca50136ce4f58be1ce737908eb850c33681c48de`
**Immutable baseline:** `paper-rc1` @ `609ac218b9d78884145c6ce9590ade0cc4121e4e`
**Review branch:** `paper/v2-independent-review` (worktree built from the v2 tip commit).

This review is based on the **actual rendered 15-page PDF** that I built and
rasterized myself (pages at 150 DPI, front matter and figures at 200–300 DPI,
plus a full grayscale pass), and on the eight standalone figure PDFs. I did not
read or rely on any prior agent's audit files in `docs/paper/`. I did not modify
the paper, figures, tables, or scripts.

---

## 1. Build facts (reproduced independently)

| Item | Value |
|---|---|
| Toolchain used | **Tectonic** (`/opt/homebrew/bin/tectonic`); `latexmk`/`pdflatex` are not installed, so the Makefile's Tectonic fallback ran |
| Engine / producer | XeTeX 0.999994 (via Tectonic), `xdvipdfmx` |
| Command | `make -C paper distclean && make -C paper` |
| **Exit status** | **0** (clean build, no errors) |
| **Page count** | **15** |
| Page size | 612 × 792 pt (US Letter) |
| PDF version | 1.5; not tagged; not optimized |
| **Figure count** | **8** `\includegraphics` in 8 `figure`/`figure*` environments (3 conceptual PDFs from `figures/conceptual/`, 5 generated PDFs from `figures/generated/`) |
| **Table count** | **3** (`design_knobs` = Table 1, `steal_sweep` = Table 2, `confirmation_results` = Table 3; Table 3 is full-width `table*`) |
| **Embedded fonts** | **All embedded and subsetted** (`emb yes / sub yes` for every font). Text: Linux Libertine/Biolinum + Inconsolata + TeX-math fonts (txsys, LibertineMath, txmiaX, MinLib). Figure text: Bitstream Vera Sans (matplotlib default), embedded/subset. |
| Cross-references | No `??`, no "undefined reference", no "multiply-defined label" — all Figure/Table/Section refs resolve |
| Warnings | 0 errors. Of the raw warning volume, **425 are benign font-substitution notices** (Tectonic prints one per glyph request across 3 passes). Genuine layout warnings: **~32 overfull hboxes** (mostly < 6 pt; largest 14.9 pt), **25 underfull hboxes**, **1 overfull vbox (1.872 pt)**, and several underfull vboxes from two-column `\flushbottom` justification. |

No reliance on the integration report; the numbers above are my own.

---

## 2. Issue count by severity

| Severity | Count |
|---|---|
| BLOCKER | **0** |
| MAJOR | **0** |
| MINOR | **2** |
| COSMETIC | **8** |

No issue in this review touches scientific data, a reported number, a confidence
interval, or the meaning of a caveat. Every recommendation below is layout- or
prose-surface only.

---

## 3. Detailed issues

### MINOR

---

**M1 — Recycled signature caveat sentences (templated prose cadence).**
- **Location:** abstract (p.1, L col), introduction (p.2, both cols), contributions §3.7 (p.7, R col), evaluation §4.5/§4.7/§4.9 (p.9–12), conclusion (p.14, L col).
- **Paragraph / element:** the scope-limiting sentences that close several sections.
- **Exact problem:** three caveat constructions are reused near-verbatim across the paper:
  - *"…a detectable payoff as the pinned receive path approaches its processing limit"* — **5 occurrences** (abstract, intro, contributions, evaluation, conclusion), varying only "pinned receive path" / "RX/softirq path" / "pinned RX/softirq core".
  - *"consistent with delayed service of pending decrypt work"* — **3 verbatim occurrences** (intro, background, conclusion).
  - *"establish(es) neither a [saturation] threshold, a causal saturation effect, nor a[n] … interaction"* — **~3 occurrences** (abstract, intro, conclusion).
  - Supporting counts across body prose: `consistent with` ×13, `descriptive` ×14, `mechanism` ×31, `does/do not establish` ×3, `pending` ×22, `endpoint` ×17, rhetorical questions ×0.
- **Why it matters:** verbatim recycling of the same hedge is the single most "generated-sounding" pattern in the paper. It flattens the abstract, intro, and conclusion into echoes of one another and dulls the force of an otherwise carefully argued scope limit.
- **Recommended correction:** keep the qualification in the abstract and conclusion (where it belongs) and **reword the mid-body repeats** so the same clause is not printed five times — e.g., in §4.9 say the effect "tracks the pinned core nearing its service ceiling," and in §3.7 phrase the trade-off in terms of that section's specific contrast. Vary "delayed service of pending decrypt work" between its three sites.
- **Risk to scientific meaning:** **None**, provided the correlation-not-causation and non-detection-not-equivalence content is preserved. This is a phrasing change only; do **not** delete the qualifications themselves — they are scientifically correct and load-bearing.

---

**M2 — Full-width evaluation figures land ~2 pages after their first reference.**
- **Location:** Fig. 5 (ref p.8 → appears p.10), Fig. 6 (ref p.9 → appears p.11), Fig. 7 (ref p.10 → appears p.12), Fig. 8 (ref p.11 → appears p.13).
- **Element:** float placement of the `figure*` blocks in §4.
- **Exact problem:** the evaluation contains seven full-width figures plus one full-width table, all of which can only occupy page tops; they queue, so each of Figs 5–8 appears roughly two pages after it is first cited. (Every figure still appears **after** its first reference — none floats ahead of its citation — and captions stay attached.)
- **Why it matters:** the reader must page forward to see the figure under discussion, which mildly interrupts the argument in the densest part of the paper.
- **Recommended correction:** optional and low-priority. Options: pull one or two figures closer with `[t!]`/`\afterpage{}`, allow a `[b]` bottom float for the less time-critical figure (e.g., Fig. 6), or demote one two-panel figure to column width so it can sit inline. Acceptable to ship as-is; this is normal ACM two-column behavior.
- **Risk to scientific meaning:** **None** (layout only).

### COSMETIC

---

**C1 — Front-matter leading: "Supervised by" line is crammed against the email.**
- **Location:** p.1, centered title block. Root cause: `main.tex:34`, the `\@mkauthors` patch inserts the supervisor block after `\vspace{-\bigskipamount}` in `\small`.
- **Exact problem:** the vertical gap between `anas.ait-el-hadj@grenoble-inp.org` and `Supervised by: Alain Tchana and André Freyssinet` is visibly tighter than the leading between the author-affiliation lines above it, so the supervisor line reads as slightly squeezed.
- **Why it matters:** it is the one spot in an otherwise deliberate front matter that looks a hair off-balance.
- **Recommended correction:** soften the negative skip (`-\medskipamount` or `-0.5\bigskipamount`) so the supervisor block sits below the email with even leading.
- **Risk to scientific meaning:** None.

---

**C2 — Second "Inria, KrakOS team (LIG)" line repeats the author's affiliation verbatim.**
- **Location:** p.1, centered block, supervisor sub-block (`main.tex:37`).
- **Exact problem:** the supervisors' affiliation line duplicates the author's affiliation word-for-word. It is accurate (author and supervisors share the team) and clearly intentional, but reads as mild redundancy.
- **Why it matters:** minor visual repetition in the front matter.
- **Recommended correction:** optional — either keep it (defensible) or fold the shared affiliation into a single line covering author and supervisors.
- **Risk to scientific meaning:** None.

---

**C3 — Grayscale: orange/green fills in Fig. 1(b) and Fig. 3 collapse to near-identical grays.**
- **Location:** p.3 (Fig. 1 panel b timeline bars), p.5 (Fig. 3 stock/steal boxes).
- **Exact problem:** the "blocked/decrypting" (orange) vs "CRYPTED/delivered" (green) coding becomes two similar mid-grays when printed black-and-white. No information is lost because every colored element also carries a text label ("delivery blocked", "deliver P1, then P2", etc.), but the color contrast that guides the eye in color is gone in grayscale.
- **Why it matters:** slightly reduced at-a-glance legibility on a monochrome printout.
- **Recommended correction:** optional — add a light hatch/pattern or a border-weight difference to one series so the two states remain separable without color.
- **Risk to scientific meaning:** None.

---

**C4 — Fig. 5: the "no inferential interval" / "descriptive" message is stated twice.**
- **Location:** p.10, Fig. 5 in-figure bottom annotation box **and** the LaTeX caption.
- **Exact problem:** both the figure's own annotation ("No inferential interval is implied anywhere in this figure") and the caption ("No inferential confidence interval is implied…"; "(b) and (c) are descriptive") carry the same disclaimer.
- **Why it matters:** mild redundancy; the caption is already long (spans ~10 lines).
- **Recommended correction:** optional — keep the in-figure box and trim the duplicate sentence from the caption (or vice-versa). Both are protective, so keeping both is safe.
- **Risk to scientific meaning:** None (the guard is preserved in at least one place).

---

**C5 — Fig. 5(c): cell-mean bar floats between two widely separated "off" points at 10 µs.**
- **Location:** p.10, Fig. 5 panel (c), 10 µs condition.
- **Exact problem:** the "off" mean bar (~0.0135 CE) sits midway between two lone points (~0.023 and ~0.004 CE) with no marker near it, which can momentarily read as a stray bar. The caption ("each cell holds one or two valid windows … bars mark cell means") explains it.
- **Why it matters:** a brief double-take on an otherwise clear descriptive panel.
- **Recommended correction:** optional — annotate n per cell, or connect the two windows to the bar, so the bar visibly summarizes the two points.
- **Risk to scientific meaning:** None.

---

**C6 — Fig. 8(a): zoomed y-axis (3.8010–3.8030) visually magnifies sub-0.1 % load spread.**
- **Location:** p.13, Fig. 8 panel (a).
- **Exact problem:** the delivered-load axis spans only 0.002 Gb/s around 3.8 Gb/s, so the run-to-run spread looks large relative to the plot even though it is tiny in absolute terms. This is **mitigated** by the in-figure note ("target 3.8000 Gb/s; worst deviation 0.071%") and the caption ("all far inside the predeclared gates"), which state the true magnitude.
- **Why it matters:** without the annotation a reader could over-read the spread; with it, the true scale is communicated.
- **Recommended correction:** none required (the annotation does its job). Optional: a small full-scale inset or a "±0.07 %" band to make the tightness obvious visually.
- **Risk to scientific meaning:** None — the panel is a validity check and the annotation prevents misreading.

---

**C7 — A handful of overfull hboxes protrude slightly into the margin.**
- **Location:** largest at p.2 (intro, ~14.9 pt ≈ 5 mm), p.14 (related work, ~13.8 pt), plus several 5–9 pt cases in intro/related/conclusion; mostly long URLs/tokens.
- **Exact problem:** a few lines extend a couple of millimetres past the text block.
- **Why it matters:** minor typographic overrun; visible only on close inspection.
- **Recommended correction:** optional — reword or add discretionary hyphens at the offending long tokens; `microtype` already absorbs most of it.
- **Risk to scientific meaning:** None.

---

**C8 — Table 3 "Mean effect" column: appended units break decimal alignment.**
- **Location:** p.12, Table 3 (`confirmation_results`).
- **Exact problem:** cells combine a number with a trailing unit (`+0.0818 Gb/s`, `−0.1757 CE`, `+0.0506 Gb/s/CE`, `−0.047 CE`) and are right-aligned as whole strings, so the decimal points and signs do not line up across rows. (Signs are true minus glyphs, not hyphens — good.)
- **Why it matters:** the numeric column scans less cleanly than a decimal-aligned column would.
- **Recommended correction:** optional — move units into the header or a separate column and align the numbers on the decimal (e.g., `siunitx` `S` column).
- **Risk to scientific meaning:** None.

---

## 4. Front-matter verdict — **PASS**

- Title renders on two balanced lines with a natural break after the colon; it is large but does not dominate the page.
- Author "Anas Ait El Hadj" is correctly centered; "Inria, KrakOS team (LIG)" / "Grenoble, France" / email are aligned and the email fits on one line (not broken, not cramped).
- "Supervised by: Alain Tchana and André Freyssinet" is present and legible; "André" renders with its accent correctly.
- The second Inria/KrakOS line is intentional (supervisors' affiliation).
- Reads as deliberate research-paper front matter, not misplaced body text.
- **No stale CNRS affiliation** anywhere.
- Running headers are correct: short title *"Diagnosing WireGuard Receive-Path Bottlenecks"* on odd pages, author *"Anas Ait El Hadj"* on even pages (the intended `\shortauthors`).
- ABSTRACT, CCS CONCEPTS, and KEYWORDS are well separated from the block above and from each other.
- Only nits: **C1** (tight supervisor leading) and **C2** (repeated affiliation line).

## 5. Figure-by-figure verdict

| Fig | Name | Verdict | Notes |
|---|---|---|---|
| **V2-1** | Receive path & inversion (p.3) | **PASS** | Panels (a) architecture / (b) timeline clearly distinguishable and balanced; boxes aligned; "the same packet is published to both" is a connector *label*, not a crossing; P1/P2/P3 and all state labels visible; blocked interval shown; nothing implies P1 must stay in the ring (caption correctly says pending ring work *may* include P1's job). Grayscale carried by text labels (see C3). |
| **V2-2** | Investigation progression (p.4) | **PASS** | All five boxes share width and left/right edges; arrows centered; terminal "bounded work stealing" box highlighted; no orphaned punctuation; reads top-to-bottom immediately; caption states "reasoning, not a chronology." |
| **V2-3** | Stock vs stealing (p.5) | **PASS** | Panels laid out comparably with flanking "workers keep running in parallel" boxes; "one current NAPI CPU" is unambiguous; per-pass note and bottom annotation are framed and attached, not detached; no text crosses a connector. Box counts differ (4 vs 5) by design — stealing has more steps — not a symmetry defect. |
| **V2-4** | Receive steering (p.9) | **PASS** | Throughput (bar) and occupancy (line) panels balanced; rank truncation stated in title and box ("ranks 13–40 ≤ 0.1%"); hottest point (97.6%) sits just below the 100 gridline, **not clipped**; throughput labels sit above the bars; circle vs triangle markers keep default/port-aware distinct in grayscale. |
| **V2-5** | Wake response & cost (p.10) | **PASS** | Three panels aligned; combined legend outside data; 0/1/2/5/10 µs on a linear axis, distinguishable; all five reps per cell plotted in (a); duration (µs) vs aggregate CE panels clearly titled — cannot be confused; absent connecting line in (b)/(c) does not read as missing data because mean bars anchor each condition. Nits: **C4** (duplicated disclaimer), **C5** (floating mean bar in c). |
| **V2-6** | Classified blocking (p.11) | **PASS** | Equal-size panels; middle y-axis has a comfortable gap from panel (a) — does not occupy the seam; all three repetitions visible with median bar; monochrome (grayscale-safe); both in-figure box and caption explicitly state these are blocked-delivery intervals, **not packet or application latency**. |
| **V2-7** | Saturated confirmation (p.12) | **PASS** | Throughput and CPU panels equal and side-by-side — neither co-primary subordinate; zero dashed lines visible in both; signs obvious (favorable = up in a, down in b); all 12 block points present (9/12 and 12/12 favorable, matching Table 3); mean line vs CI band distinguishable; filled/open markers grayscale-safe. |
| **V2-8** | Matched-load confirmation (p.13) | **PASS** | Load range legible; the four conditions use shape-coded markers (○△□◇) that survive grayscale (verified); all eight paired points visible; CI band **unmistakably straddles zero**; non-detection is guarded in both box and caption ("not equivalence, absence of an effect, or a proved null"). Panel (a) zoom noted as **C6**, mitigated by the annotation. |

**Figure verdict overall: PASS.** Every figure meets its specific checklist. Grayscale readability is achieved throughout via shape-coding (Figs 4, 5, 8), fill/open coding (Figs 7, 8), monochrome (Fig 6), or redundant text labels (Figs 1–3).

## 6. Table verdict — **PASS**

- **Table 1** (design_knobs, p.6, column-width): booktabs rules, readable type, aligned header, knob names in mono, no cramped rows, no caption collision, abbreviations (`wg_supp`/`wg_headwake`/`wg_steal`) defined in-row; fits the column.
- **Table 2** (steal_sweep, p.10, column-width): Budget/Throughput/Busy CE/Gb/s per CE; percentages carry explicit +/− with true minus glyphs; selected budget 4 bolded; aligned; fits the column.
- **Table 3** (confirmation_results, p.12, full-width `table*`): all four contrasts, mean effects, relative %, **CI95 shown in full and untruncated** (including the zero-crossing `[−0.245, +0.134] CE`), favorable fractions, exact p; readable, fits full width, no caption collision. Only nit: **C8** (unit-appended decimals not aligned).

No table is wider than its available space; no confidence interval is truncated; no row is cramped.

## 7. Page-flow verdict — **PASS (with MINOR M2)**

- Every figure appears **after** its first reference; none floats ahead of its citation.
- All captions remain attached to their floats.
- No page is visually overloaded; the only large blank region is the tail of the reference list on p.15, which is the natural end of the document.
- **Fig. 7 → Table 3 → Fig. 8 hierarchy is clear**: Fig. 7 and Table 3 stack on p.12 (Fig. 7's caption even points forward to Table 3), Fig. 8 follows on p.13.
- No section heading is stranded; no paragraph is split unnaturally by a float.
- The one flow weakness is the ~2-page float lag of Figs 5–8 (**M2**), which is acceptable ACM two-column behavior.

## 8. Human-tone verdict — **PASS (with MINOR M1)**

Strengths:
- **Zero rhetorical questions** in the body prose.
- First-person use is moderate (`we`/`We` ×33 over 15 pages) — not over-used.
- Evaluation subsection openings are genuinely varied and narrative ("We first isolate…", "We next test…", "Direct accounting then tests…", "The small empty-poll cost redirected…", "The uncapped confirmation (Gate A) tests…"). The investigative progression from premature polls → cheap-poll null result → ordered-head blocking → bounded stealing → paired confirmations is easy to follow.
- No AI boilerplate openings ("In this paper we present a comprehensive…"), consistent small-caps for packet states, concrete numbers throughout.

Weakness:
- The recycled caveat sentences (**M1**) are the one clearly templated pattern. The `consistent with`/`descriptive`/`does not establish` family is dense (13/14/several occurrences); most instances are scientifically warranted and must stay, but the near-verbatim repeats of the "detectable payoff…processing limit" clause (×5) and "delayed service of pending decrypt work" (×3) should be varied.

Per the brief, I do **not** recommend removing any qualification that protects scientific accuracy — only de-duplicating the wording of the repeats.

## 9. Title verdict — **KEEP (no change required)**

> **Diagnosing WireGuard Receive-Path Bottlenecks: From Receive Steering to Bounded Work Stealing**

- **Scope:** accurate. The paper is a diagnosis of the receive path (execution-order inversion, ordered-head blocking) plus two interventions — receive steering (port-aware hashing) and bounded work stealing (`wg_steal`). "From X to Y" captures the investigative arc.
- **"Bottlenecks":** slightly broad on its own, but adequately narrowed by "Receive-Path" and by the paper's own repeated insistence that the finding concerns the *pinned* single-tunnel receive path, "not a universal claim about WireGuard." "Diagnosing" (not "Eliminating") correctly signals a diagnostic contribution. No concrete scope error.
- **Subtitle structure:** the "From … to …" form reads naturally.
- **Emphasis:** balanced, ending on "Bounded Work Stealing," which is the primary contribution — correct weighting; it does not over-sell steering.
- **Length:** two balanced rendered lines; does not dominate the page.
- **Contribution class:** a systems reader immediately reads this as a measurement/diagnosis + mechanism paper.

No change recommended; there is no concrete scope or readability defect to justify one.

## 10. Release recommendation

There are **no blockers and no major issues**. The build is clean (exit 0, 15 pages,
all fonts embedded, no undefined references). The front matter is correct and free
of stale affiliations. All eight figures pass their specific visual checklists and
are grayscale-safe. All three tables are readable with untruncated intervals.
Float order is sound. The prose reads as researcher-written, with one de-duplication
opportunity that does not affect meaning. The two MINOR items (M1 prose recycling,
M2 float lag) and eight COSMETIC items are polish, none of which alters any datum,
interval, or scientific claim, and none of which needs to gate the release.

---

**READY FOR V2 RELEASE INTEGRATION**
