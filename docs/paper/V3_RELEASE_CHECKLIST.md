# V3 Release Checklist

Pass/fail record for the v3 release candidate, originally recorded on
`paper/v3-integration` and revalidated on `paper/v3-final-corrections` after the
correction pass. Evidence for every line is in `V3_INTEGRATION_AUDIT.md`;
evidence for lines marked **[corrected]** is in
`V3_FINAL_CORRECTION_AUDIT.md`.

Build: Tectonic (XeTeX 0.999994), `make -C paper distclean && make -C paper`,
exit 0, 13 pages, 612 × 792 pt.

---

## Content integrity

| # | Check | Result |
|---|---|---|
| 1 | No placeholder boxes or scaffold text in source or PDF | **PASS** — searches for `INTERMEDIATE V3`, `FIGURE PENDING`, `no scientific content`, `Temporary scaffold` return nothing |
| 2 | No stale v2 asset bindings | **PASS** — no `v2_` reference anywhere under `paper/`; all eight floats bind `v3_*` |
| 3 | No Gate terminology in the rendered article | **PASS** — the word `Gate` appears zero times in the PDF; retained only in audit docs and artifact paths |
| 4 | `gate` never used as a validity check near a campaign name | **PASS** — §5.4 says `checks passed` |
| 5 | Text-only investigation figure absent and not replaced | **PASS** — no reference, no rebuild, no substitute flowchart |
| 6 | No visible TODO / TBD / review comment / `??` | **PASS** — zero occurrences |
| 7 | No stale v2 caption | **PASS** — all eight captions rewritten at integration |

## Identity and front matter

| # | Check | Result |
|---|---|---|
| 8 | Exact visible title, three balanced lines, no orphan | **PASS** |
| 9 | Searchable PDF title is one continuous string | **PASS** — verified with `pdfinfo` |
| 10 | Running head is the short title; even pages carry the author | **PASS** |
| 11 | Author, affiliation, city, country, email unchanged | **PASS** |
| 12 | Supervision names and second affiliation unchanged | **PASS** |
| 13 | CCS concepts, keywords, venue and DOI/ISBN metadata unchanged | **PASS** |
| 14 | Abstract within 175–190 words | **PASS [corrected]** — 187 rendered after the ending and empty-poll rewrites |
| 15 | Abstract contains no unexplained acronym | **PASS** — no `CE`, `NAPI`, `softirq`, `Gate` |
| 16 | Abstract implies no threshold, causal saturation, or interaction | **PASS** |

## Structure

| # | Check | Result |
|---|---|---|
| 17 | Seven sections in the required order | **PASS** |
| 18 | Subsection hierarchy matches the brief exactly | **PASS** — 2.1–2.3, 3.1–3.5, 4.1–4.5, 5.1–5.6 |
| 19 | All 26 section labels match `V3_IMPLEMENTATION_CONTRACT.md` §3.1 | **PASS** |
| 20 | Retired v2 labels absent | **PASS** — `sec:eval-poll-cost`, `sec:eval-blocking`, `sec:design-limitations` removed |
| 21 | Retired figure and table labels not restored | **PASS** — no `fig:recv-inversion`, `fig:investigation`, `fig:steal-panels`, `fig:gate-a`, `fig:gate-b`, `tab:design-knobs`, `tab:confirmation-results` |

## Figures

| # | Check | Result |
|---|---|---|
| 22 | Exactly eight figures | **PASS** |
| 23 | All eight bound to the audited `v3_*` assets with frozen labels | **PASS** |
| 24 | Architecture and inversion are separate figures | **PASS** |
| 25 | Intended widths kept; no asset downscaled | **PASS** — seven `figure*` at `\textwidth`, blocking at `\columnwidth`, all scale 1.000 |
| 26 | No width changed from the Figure Agent's intent | **PASS** — none required |
| 27 | Every figure introduced before it appears | **PASS** — four missing body references added |
| 27a | Every **table** introduced before it appears | **PASS [corrected]** — Table 1 and Table 3 gained body references; Table 1 ref p7/appears p7, Table 3 ref p10/appears p11 |
| 28 | Caption word counts inside per-figure bands | **PASS** — 55 / 51 / 84 / 71 / 80 / 61 / 68 / 77 |
| 29 | Caption total 450–550 words | **PASS** — 547 |
| 30 | No caption repeats a complete body paragraph | **PASS** |
| 31 | No bordered methodology box in any figure | **PASS** |
| 32 | No clipped label, hidden observation, or annotation collision | **PASS** |
| 33 | Every `\Description` written and carrying the moved disclosures | **PASS** — all eight |

## Tables

| # | Check | Result |
|---|---|---|
| 34 | Three tables with the frozen labels | **PASS** — `tab:treatments`, `tab:steal-sweep`, `tab:confirmation` |
| 35 | Table 3 primary/secondary hierarchy preserved | **PASS** |
| 36 | Table 3 values, intervals, p values, favorable counts, units unchanged | **PASS** |
| 37 | Table 3 readable at full width | **PASS** — no cell wraps |
| 38 | Table 3 accompanies the saturated confirmation | **PASS** — same page, directly beneath Figure 7 |

## Numerical invariance

| # | Check | Result |
|---|---|---|
| 39 | Steering: 4.08–4.13 Gb/s, 8.99 Gb/s, 97.6% | **PASS [corrected]** — values unchanged; prose now says "more than doubles", matching the measured 2.18–2.20× |
| 40 | Wake: about 27%, 13–15%, 56/63/66/78/89% | **PASS** |
| 41 | Empty poll: 1.14–1.36 µs, 0.0219 CE, 0.0231 CE, about 2% of one core | **PASS** |
| 42 | Incomplete-head: 150,000–298,000, 35–94 µs, ≤ about 1% above 1 ms | **PASS** |
| 43 | Sweep: +4.15%, −3.20%, +7.60%, p=0.0079, p=0.0159 | **PASS** |
| 44 | Saturated absolutes: 4.1650, 4.2469, 4.17, 4.25 Gb/s | **PASS** |
| 45 | Saturated throughput: +0.0818 Gb/s, +1.96%, CI95 [+0.0343,+0.1297], p=0.0103, 9/12 | **PASS** |
| 46 | Saturated CPU: −0.1757 CE, −3.66%, CI95 [−0.2038,−0.1459], p=0.000488, 12/12 | **PASS** |
| 47 | Saturated efficiency: +0.0506 Gb/s/CE, +5.83%, CI95 [+0.0427,+0.0582], p=0.000488, 12/12 | **PASS** |
| 48 | Matched: 3.8012–3.8027 Gb/s, 0.071%, 0.0316%, −0.047 CE, −1.17%, CI95 [−0.245,+0.134], p=0.6562, 3/8 | **PASS** |
| 49 | Counters: 743,942, 10,021, 98.7%, 2.32 million | **PASS** |
| 50 | Operating context: 0.98–0.99 CE, 0.81–0.86 CE, about 87% | **PASS** |
| 51 | Numeric-token diff against v2 fully explained | **PASS** — 33 v2-only tokens, every one a documented consolidation or a v2 section number |
| 52 | No old scientific token lost without documented consolidation | **PASS** |

## Mechanism guardrails

| # | Check | Result |
|---|---|---|
| 53 | Two NAPI contexts distinct; steering scoped to the driver side | **PASS** |
| 54 | Scheduling work does not reserve a packet | **PASS** |
| 55 | P2 cannot pass P1 because the consumer examines only the front entry | **PASS** |
| 56 | Stated as implementation-specific, not generic UDP ordering | **PASS** |
| 57 | `wg_supp` and `wg_headwake` distinct, composable, and not decrypting | **PASS** |
| 58 | No wake-side throughput improvement claimed; not declared redundant | **PASS** |
| 59 | Successful consume transfers exclusive ownership | **PASS** |
| 60 | Stolen job may belong to another peer and need not be the blocked head | **PASS** |
| 61 | Normal workers continue; normal completion path retained | **PASS** |
| 62 | Delivery order preserved | **PASS** |
| 63 | `wg_steal=4` is up to four successful consumes per pass; fewer may be available | **PASS** |
| 64 | Multiple passes may occur in one poll | **PASS** |
| 65 | Crypto time not charged to `work_done` | **PASS** |
| 66 | Fairness and softirq-duration risks stated | **PASS** |

## Endpoint hierarchy and boundaries

| # | Check | Result |
|---|---|---|
| 67 | Budget sweep exploratory; +4.15% not the final estimate | **PASS** |
| 68 | Saturated throughput and total busy CPU co-primary | **PASS** |
| 69 | Efficiency secondary and derived | **PASS** |
| 70 | Matched-load total busy CPU the single primary | **PASS** |
| 71 | Matched-load result a non-detection, never equivalence | **PASS** |
| 71a | Matched-load interval stated to contain the saturated CPU estimate | **PASS [corrected]** — §5.5; stated as a fact about the intervals, never as proof of equal effects |
| 71b | Campaigns stated not to establish that the treatment effects differ | **PASS [corrected]** — §5.5, contribution 5, abstract, §7 |
| 71c | No claim of statistical indistinguishability anywhere | **PASS [corrected]** — phrase absent; no between-campaign, interaction, or equivalence test was run |
| 72 | Mechanism counters descriptive, never endpoints | **PASS** |
| 73 | No packet or application latency claim | **PASS** |
| 74 | No production-safety claim; research prototype stated | **PASS** |
| 75 | No causal saturation claim | **PASS** |
| 76 | No formal interaction claim | **PASS** |
| 77 | No independent fresh-node replication claim | **PASS** |
| 78 | All ten forbidden phrases absent | **PASS** — the two naive string matches occur only inside required denials |

## Figure-data integrity

| # | Check | Result |
|---|---|---|
| 79 | Generators rerun from scratch, exit 0 | **PASS** |
| 80 | All eight assets rebuild byte-identically | **PASS** |
| 81 | All build assertions execute and pass | **PASS** — 29 `require()` calls |
| 82 | Assertions verified live by a negative test | **PASS** — tampered expectation aborts the build; source restored, tree clean |
| 83 | All thirteen source-data hashes match the audits | **PASS** |
| 84 | `_0613` authoritative for the 10-µs/`off` aggregate; `_0539` timing-only | **PASS** — enforced in code |
| 85 | Missing connector between the two categorical cost cells preserved | **PASS** |
| 86 | All repetitions, paired blocks, and 32 matched-load windows visible | **PASS** |
| 87 | No unfavourable observation hidden | **PASS** — 3 unfavourable throughput blocks, 5 unfavourable matched-load blocks visible |
| 88 | Confidence intervals and signs unchanged | **PASS** |
| 89 | No manual plotted-value substitution | **PASS** |
| 90 | Rank truncation disclosed with the ≤0.1% assertion intact | **PASS** |
| 91 | No raw data, analyzer output, or `report/` file modified | **PASS** — `git status` clean after every rebuild |

## Build and layout

| # | Check | Result |
|---|---|---|
| 92 | Build exit 0 from clean state | **PASS** |
| 93 | No undefined citation | **PASS** — 0 |
| 94 | No undefined reference | **PASS** — 0 |
| 95 | No duplicate label | **PASS** — 0 |
| 96 | No missing figure or table | **PASS** — 0 |
| 97 | Page count 13–15 | **PASS** — 13 |
| 98 | No significant overflow | **PASS [corrected]** — now 2 unique overfull hboxes, worst 3.24 pt (protected CCS block), and 0 overfull vboxes; a 9.39 pt box introduced mid-pass was diagnosed and cleared by wording, with no `\sloppy`, stretch, margin, or font change |
| 99 | No `\sloppy`, global emergency stretch, font, margin, or title-size hack | **PASS** — only the paper's own per-section group, now uniform across all seven files |
| 100 | All fonts embedded | **PASS** — 27 of 27 embedded and subset |
| 101 | Figures vector, zero raster objects | **PASS** |
| 102 | Grayscale inspection of all eight figures | **PASS** |
| 103 | Float placement rules satisfied | **PASS** — one accepted separation, documented |
| 104 | Hierarchy Figure 7 → Table 3 → Figure 8 preserved | **PASS** |

## Language and comprehension

| # | Check | Result |
|---|---|---|
| 105 | Contribution list uses defensible verbs; no marketing language | **PASS** |
| 106 | Contributions 1, 3, 4, 5 reworded per the brief | **PASS** |
| 107 | Contribution 2 scoped to the tested receiver and measured population | **PASS** |
| 108 | Abstract ending rewritten in plain technical English | **PASS** |
| 109 | Introduction and Evaluation number hierarchy resolved | **PASS** |
| 110 | Terminology consistent throughout | **PASS** — microsecond notation and head naming unified |
| 111 | Caveat templates reduced without removing any caveat | **PASS [corrected]** — the recorded count of three was wrong; the true count is five body locations. Two were shortened (−16 words), none deleted, each protecting a distinct local interpretation |
| 112 | Section transitions natural; no section-announcing filler | **PASS** |
| 113 | Sentences over 30 words at 8%, none a clause chain | **PASS [corrected]** — four reviewer splits applied; >30-word sentences 23 → 20 (3.96 → 3.39 per 1,000 body words), longest 42 w → 39 w |
| 114 | No consecutive paragraphs opening with "We" | **PASS** |
| 115 | Human-reader test: all 18 answers immediately clear from one location | **PASS** |

## Repository state

| # | Check | Result |
|---|---|---|
| 116 | Worktree clean | **PASS** |
| 117 | No v2 branch, v2 figure asset, or historical `report/` file modified | **PASS** |
| 118 | `paper/reference.bib` unchanged | **PASS** — no compile defect required a correction |
| 119 | Kernel implementation and analyzer outputs unchanged | **PASS** |
| 120 | Rollback baseline intact | **PASS** — `e1fbd33e898bc6ca538fd19febccd9cdceab896e` |

---

## Independent review and correction

| # | Check | Result |
|---|---|---|
| 121 | Independent final review performed and merged | **PASS** — `V3_INDEPENDENT_FINAL_REVIEW.md`, 0 BLOCKER / 1 MAJOR / 12 MINOR / 7 COSMETIC |
| 122 | The MAJOR cross-campaign issue resolved | **PASS [corrected]** — §5.5 now states the interval containment, the absence of a direct comparison, and that neither a difference nor equivalence is established |
| 123 | Review wording adjudicated, not copied | **PASS [corrected]** — "statistically indistinguishable" rejected; CI containment does not test a difference. See `V3_FINAL_CORRECTION_AUDIT.md` §3 |
| 124 | Abstract attributes the 27%→13–15% measurement to the zero-delivery population | **PASS [corrected]** |
| 125 | Contribution 5 confident, not a failure, no distinct-effect-region implication | **PASS [corrected]** |
| 126 | Conclusion gains one sentence, no intervals repeated, no audit register | **PASS [corrected]** |
| 127 | No number changed by the correction pass | **PASS [corrected]** — 59/59 tracked tokens present, 0 missing |
| 128 | Float placement and the Figure 7 → Table 3 → Figure 8 hierarchy unchanged | **PASS [corrected]** |
| 129 | Page folios classified | **PASS [corrected]** — intentional `acmart` sigconf class default (`printfolios=false` for non-manuscript, non-journal); not a defect, left unchanged |
| 130 | No new page-flow regression | **PASS [corrected]** — a page-turn split of `2.32 million` introduced mid-pass was found and fixed with a non-breaking space |

---

**Result: 130 of 130 PASS.** Four items carry a recorded, non-blocking
deviation. Three are unchanged from integration and are explained in
`V3_INTEGRATION_AUDIT.md` §20: the float-file versus rendered figure numbering,
and the matched-load figure's two-page separation from its first reference. The
third of those — the counter-descriptiveness repetition — is now corrected in
this checklist from three occurrences to five and explained in
`V3_FINAL_CORRECTION_AUDIT.md` §12. The fourth is the set of deferred figure
cosmetics (`V3_FINAL_CORRECTION_AUDIT.md` §18), each of which would require
regenerating an audited figure asset.

None of the four is a blocker.
