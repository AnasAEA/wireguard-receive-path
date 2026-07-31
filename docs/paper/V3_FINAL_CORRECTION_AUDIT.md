# V3 Final Correction Audit

Record of the small, evidence-preserving correction pass applied on
`paper/v3-final-corrections` in response to
`docs/paper/V3_INDEPENDENT_FINAL_REVIEW.md`.

No number changed. No figure, plotting script, table body, bibliography, raw
datum, analyzer output, or `report/` file was touched. Six prose source files
were edited.

---

## 1. Input hashes

Verified with `git rev-parse` before any work began.

| Role | Ref | Required hash | Verified |
|---|---|---|---|
| Integrated paper | `origin/paper/v3-integration` | `0c2531614318502d623441f765d0a2ce8098c225` | yes |
| Independent review | `origin/paper/v3-independent-final-review` | `f83740cac95bf1c32f9b6246617541da0e77ad36` | yes |
| Shared scaffold | `paper/v3-scaffold` | `da95f4a284875e2d77557179ca340978c0351ee6` | yes |
| Rollback baseline | `paper/v2-release-candidate` | `e1fbd33e898bc6ca538fd19febccd9cdceab896e` | yes |

Ancestry confirmed with `git merge-base --is-ancestor`: the review branch
descends from the integrated head; the integrated head descends from the
scaffold; the scaffold descends from the v2 rollback baseline.

Worktree `../wireguard-paper-v3-final-corrections` created on new branch
`paper/v3-final-corrections` from the integrated head, with
`git status --porcelain` empty at creation.

The review branch was merged with `--no-ff`. The merge changed exactly one
file, `docs/paper/V3_INDEPENDENT_FINAL_REVIEW.md` (+1354), and no article,
figure, table, script, data, or bibliography file. Merge commit `c064288`.

## 2. Independent-review issue disposition

| Review ID | Severity | Disposition |
|---|---|---|
| MAJOR-1 cross-campaign boundary lacks its limiting statistic | MAJOR | **Fixed** in §5.5, with the review's own phrasing adjudicated and replaced (§3 below). Contribution 5, the abstract ending, and the Conclusion adjusted to match |
| MINOR-1 Table 1 unreferenced | MINOR | **Fixed** — body reference added in §4.2 |
| MINOR-2 Table 3 referenced only from a figure caption | MINOR | **Fixed** — body reference added at the end of §5.3 |
| MINOR-3 "nearly doubles" understates 2.18× | MINOR | **Fixed** — "more than doubles" |
| MINOR-4 counter caveat in five body places, audit recorded three | MINOR | **Partly fixed** — two occurrences shortened, five locations retained on evidence (§12) |
| MINOR-5 long-sentence density | MINOR | **Fixed** — all four reviewer splits applied (§11) |
| MINOR-6 Figure 6 panel (b) release arrow leaves an `UNCRYPTED` head | MINOR | **Deferred** — requires regenerating a figure asset; brief §14 forbids figure changes absent a build defect |
| MINOR-7 Figure 8 mean label detached from its line | MINOR | **Deferred** — same reason |
| MINOR-8 no page numbers | MINOR | **No change**, classified and documented (§13) |
| MINOR-9 Figure 8 float lag | MINOR (accepted) | **No change** — re-verified unchanged; hierarchy preserved |
| MINOR-10 abstract conflates premature and empty polls | MINOR | **Fixed** (§8) |
| MINOR-11 Figure 4a `off` baseline ≈34% vs body "about 27%" | MINOR | **Deferred** — the clean fix is a caption edit naming the injected-delay campaign; brief §14 preserves captions unless a terminology correction is necessary, and this is a clarity preference, not a terminology error |
| MINOR-12 contribution 3 undersells the ownership argument | MINOR | **Not applied** — outside this brief's enumerated scope (§4–§13), which does not include contribution 3. Recorded for a future pass |
| COSMETIC-1…7 | COSMETIC | **No change** — all require figure regeneration or are protected front matter |

One defect **not** in the review was found and fixed during validation: the
correction pass itself introduced a page-turn split of `2.32 million` between
pages 10 and 11 (§16).

## 3. Statistical adjudication

The independent review identified the right gap but overstated the inference
available from it. Its phrase

> "the two campaigns' CPU results are statistically indistinguishable"

is **not adopted**, and does not appear anywhere in the paper.

**Why confidence-interval containment does not establish indistinguishability.**
A confidence interval is a statement about one estimate, not a test of the
difference between two. That the matched-load interval `[-0.245, +0.134]` CE
contains the saturated point estimate `-0.1757` CE tells us the matched-load
data are *compatible* with an effect of that size; it does not tell us the two
underlying effects are equal, close, or statistically inseparable. Three
distinct things would be needed and none was run:

- a **direct between-campaign test of the effect difference**, which would need
  the paired contrasts from both campaigns analysed jointly;
- a **treatment-by-operating-point interaction test**, which would need the two
  operating points varied inside one randomized design;
- an **equivalence test** against a prespecified margin, which is the only way
  to license any claim that the effects are close.

Comparing two intervals by eye is a weaker and well-known-to-be-unreliable
substitute for the first of these: overlapping intervals can accompany a
significant difference, and non-overlapping intervals are not required for one.
"Not shown to differ" is therefore the only conclusion the design supports, and
it is strictly weaker than "shown not to differ".

The distinctions the corrected paper preserves:

| Statement | Status in the paper |
|---|---|
| The saturated campaign detects a favorable CPU effect | asserted (§5.3, Table 3) |
| The matched-load campaign does not detect a favorable CPU effect | asserted as a non-detection (§5.4, Table 3, Figure 8) |
| The matched-load interval includes the saturated CPU point estimate | **newly asserted** (§5.5) |
| The campaigns do not establish that the treatment effects differ | **newly asserted** (§5.5, contribution 5, abstract, §7) |
| The campaigns do not establish equivalence | asserted (§5.4, §5.3, Figure 8 caption, and now §5.5) |
| A headroom-dependent reading is a hypothesis, not a proven interaction | asserted (§5.5) |

## 4. Exact major correction

`paper/05-evaluation.tex`, §5.5 *Interpreting the Two Operating Points*, final
paragraph. This is the subsection where the reader interprets the two campaigns
together, and it is the home the master plan (C6) assigns to the full
qualification — not Scope and not Threats.

**Before**

> Together, the results are consistent with the mechanism becoming valuable when
> the pinned receive context has little processing headroom. The two campaigns
> were not designed as a formal interaction test, so they cannot prove that
> saturation caused the different estimates.

**After**

> Together, the results are consistent with the mechanism becoming valuable when
> the pinned receive context has little processing headroom. That reading needs
> care. The matched-load interval also contains the saturated campaign's CPU
> estimate, and the two campaigns were not designed as a direct comparison of
> treatment effects. They therefore do not establish that the CPU effect differs
> between the two operating points, and they do not establish that it is the
> same. Neither campaign is a formal interaction test, so saturation is not shown
> to be the cause of the different estimates. Reduced headroom remains a
> hypothesis these results motivate rather than one they test.

Required elements, all verified present in the rendered PDF:

| Element | Sentence |
|---|---|
| matched interval includes saturated point estimate | "The matched-load interval also contains the saturated campaign's CPU estimate" |
| no direct comparison of effects | "not designed as a direct comparison of treatment effects" |
| no established effect difference | "do not establish that the CPU effect differs between the two operating points" |
| no equivalence claim | "and they do not establish that it is the same" |
| no formal interaction test | "Neither campaign is a formal interaction test" |
| no causal saturation claim | "saturation is not shown to be the cause of the different estimates" |
| hypothesis, not proven interaction | "Reduced headroom remains a hypothesis these results motivate rather than one they test" |

Placement in the rendered PDF: page 11, right column, directly beside Table 3,
so the reader meets the qualification with both intervals visible on the same
page. Longest sentence in the new paragraph is 28 words; the paragraph opens on
the interpretation and closes on the hypothesis, not on a denial.

## 5. Abstract correction and final word count

**Rendered word count: 187** (target 175–190).

Full corrected abstract:

> WireGuard decrypts a peer's packets on several CPUs at once but delivers them
> in arrival order. A later packet can finish first, leaving the receive path
> unable to deliver. Receive steering spreads distinct tunnels across queues but
> cannot split the tested tunnel's fixed outer flow. We first suspected premature
> polls, scheduled before the head can advance. Two wake-side mechanisms reduced
> the measured share of polls that delivered nothing from about 27% to 13–15%.
> Direct accounting then showed that the whole measured population used only
> about 2% of one CPU core over the measurement window. That negative result
> redirected the work to the longer interval behind an incomplete head. Bounded
> work stealing lets the blocked receive context consume a bounded number of
> shared decrypt-ring jobs and decrypt them itself; normal workers continue, and
> packets still complete through WireGuard's ordered path. In a randomized paired
> confirmation at saturation, throughput rose 1.96% while total busy CPU fell
> 3.66%. At a matched load near 3.8 Gb/s the mechanism stayed active, but no
> favorable CPU effect was detected. Whether the treatment effect changes with
> operating point is a question these experiments leave open.

**Ending replaced.**

| | |
|---|---|
| Before | "Stealing appears to help most when the pinned receive path has little processing headroom, but the two campaigns cannot establish that link." |
| After | "Whether the treatment effect changes with operating point is a question these experiments leave open." |

Requirement check:

- **Accurate** — the preceding two sentences already state that the paired gains
  were obtained in the saturated campaign and that no favorable CPU effect was
  detected at matched load, so "detected only in the saturated campaign" is
  carried by the abstract without a fourth results sentence.
- **No equivalence claim** — "leave open" denies both directions.
- **No formal effect difference claimed** — "whether … changes" is a question,
  not a finding.
- **Threshold, causality, and interaction are not enumerated** — one clause
  replaces the previous three-part construction; the full qualification lives in
  §5.5.
- **Interesting ending preserved** — the abstract closes on an open question
  that names the next experiment rather than on a list of denials.
- **No unexplained acronym** — CPU and Gb/s only; `CE`, `NAPI`, `softirq` still
  absent.

## 6. Contribution 5 correction

**Before**

> **Operating-boundary evidence.** A matched-load confirmation shows strong
> internal mechanism activation with no detected favorable CPU effect, separating
> internal mechanism activity from a measured system-level benefit and bounding
> what we claim.

**After**

> **Operating-boundary evidence.** A matched-load confirmation shows strong
> internal mechanism activation but no detected favorable CPU effect. Read with
> the saturated result, it separates mechanism activity from a detected
> system-level benefit, without establishing that the treatment effect differs
> between the two operating points.

The bullet no longer implies that the matched-load campaign statistically
identifies a distinct effect region. It stays confident: it reports what the
campaign shows, states what the pair of campaigns achieves, and names the one
thing they do not establish. It is not reduced to "we ran another experiment",
and the matched-load result is not called a failure. The previous
self-referential tail "and bounding what we claim" is gone.

## 7. Conclusion correction

One sentence added; no confidence interval repeated; the Conclusion keeps its
narrative register.

**Before**

> Read together, the two campaigns mark the operating boundary of what we
> demonstrate rather than a threshold we establish (Section 5.5).

**After**

> Read together, the two campaigns mark the operating boundary of what we
> demonstrate rather than a threshold we establish. They leave open whether the
> effect itself differs between the two operating points (Section 5.5).

"Leave open" was chosen over the brief's literal "do not establish that the
treatment effects differ" because the literal form, standing alone in a
conclusion, can be read as an invitation to infer sameness. "Leave open" denies
both directions in the same clause and matches the abstract's phrasing, so the
two bookends of the paper now agree.

## 8. Premature-versus-empty-poll correction

The abstract attributed a measurement of the zero-delivery poll population to
premature polls. §3.3 draws that distinction carefully — "an *empty poll* is a
measured poll invocation that delivers zero packets … the measured population is
a superset of the premature one" — and the abstract now respects it.

| | |
|---|---|
| Before | "We first blamed premature polls, scheduled before the head can advance; two wake-side mechanisms cut **their share** from about 27% to 13–15%." |
| After | "We first suspected premature polls, scheduled before the head can advance. Two wake-side mechanisms reduced **the measured share of polls that delivered nothing** from about 27% to 13–15%." |

The hypothesis and the measured quantity are now separate sentences: the first
names what was suspected, the second reports what was measured. No claim is made
that every measured empty poll was caused by the premature-wake mechanism.
"Polls that delivered nothing" was preferred over "empty-poll fraction" because
it stays readable to a non-specialist and is the exact wording §3.2 uses.

"blamed" → "suspected" also removes the only slightly informal verb in the
abstract.

## 9. Steering wording correction

`paper/03-diagnosis.tex` §3.1. The measured change is 4.08–4.13 → 8.99 Gb/s,
a factor of 2.18–2.20.

| | |
|---|---|
| Before | "it **nearly doubles** what that case achieves" |
| After | "it **more than doubles** what that case achieves" |

Of the three permitted forms, "more than doubles" was chosen rather than the
brief's preferred "raises throughput from about 4.1 to 9.0 Gb/s" because the
exact figures 4.08–4.13 and 8.99 Gb/s appear two sentences earlier in the same
subsection; repeating them here would be the fourth statement of the same pair
on one page. No ratio number is introduced, and no plotted value changed.

## 10. Table-reference additions

**Table 1** — `paper/04-design.tex` §4.2, appended to the opening paragraph:

> The two wake-side mechanisms change when WireGuard's per-peer NAPI runs;
> neither performs decrypt work itself. **Table 1 summarizes them together with
> `wg_steal`, the third receive-path control.**

Placed in §4.2's *opening* paragraph rather than its closing one. The closing
position was tried first and rendered the reference on page 8 while the table
floats to page 7 — a table appearing before its first reference. The opening
position puts the reference on page 7, directly beneath the table, and also
bridges naturally to §4.3.

**Table 3** — `paper/05-evaluation.tex`, end of §5.3:

> These non-detections do not establish equivalence or redundancy. **Table 3
> reports the prespecified contrasts for both confirmation campaigns.**

Neither addition repeats a table value, and neither is "see Table" filler: the
first tells the reader the table spans all three controls including the one not
yet specified, and the second tells them the table covers both campaigns, which
matters because §5.4's contrast appears in a table introduced during §5.3.

All eleven floats now carry a body reference, and every float appears at or
after its first reference:

| Float | First referenced | Appears |
|---|---|---|
| Figure 1 | p3 | p4 |
| Figure 2 | p3 | p4 |
| Figure 3 | p3 | p5 |
| Figure 4 | p4 | p6 |
| Figure 5 | p5 | p7 |
| Figure 6 | p8 | p9 |
| Figure 7 | p10 | p11 |
| Figure 8 | p10 | p12 (accepted lag, unchanged) |
| Table 1 | p7 | p7 |
| Table 2 | p10 | p10 |
| Table 3 | p10 | p11 |

## 11. Long-sentence decisions

All four of the reviewer's proposed splits were accepted; each preserves every
scope qualifier verbatim and introduces no new claim.

| ID | Location | Before | After | Accepted |
|---|---|---|---|---|
| S1 | §1 contribution 2, p2 | 42 w, "show … and then show by direct CPU accounting that …" | Split after "the polls they target."; second sentence begins "Direct CPU accounting then shows that the whole measured population of those polls …" | **yes** |
| S2 | §1 ¶3, p1 | 41 w, semicolon joining two measurement statements | Split at the semicolon | **yes** |
| S3 | §1 ¶4, p1 | 40 w, definition + colon + three-clause chain | Definition ends at "can advance."; mechanism follows as its own sentence | **yes** |
| S4 | §3.3 ¶1, p5 | 38 w, unit definition + expansion + two readings | Colon replaced by a full stop after "(CE)" | **yes** |

Scope qualifiers retained verbatim in S1: "whole measured population", "the
receive-path limit we measured", "on this receiver".

**Rejected / not attempted.** No other sentence was touched. In particular the
31-word abstract sentence on bounded stealing (mechanism semantics), the 38-word
§4.3 stealing-loop sentence, and the 39-word Conclusion production-steps list
were all left alone: each is a single enumerated or mechanism-bearing structure
where a split would either repeat a subject or separate a guarantee from its
condition. No broad style rewrite was performed.

Measured effect over the whole body:

| | Before | After |
|---|---:|---:|
| Body words | 5,815 | 5,908 |
| Sentences | 347 | 359 |
| Sentences > 30 words | 23 | **20** |
| Per 1,000 body words | 3.96 | **3.39** |
| Longest sentence | 42 w | **39 w** |

## 12. Counter-caveat final count

All five body occurrences were located and assessed against the four
interpretations the qualification protects.

| # | Location | Protects against | Decision |
|---|---|---|---|
| 1 | §3.4 ¶3 | exact concurrent accounting — sits directly beside the 150,000–298,000 / 35–94 µs numbers, and is the first place counter values appear | **retained verbatim** |
| 2 | §4.1 ¶2 | exact concurrent accounting, where the instrumentation is defined | **retained, shortened** −10 words: the duplicated "statistically tested performance results" half was dropped (owned by §5.1); the exact-accounting guard stays local |
| 3 | §5.1 | inferential performance endpoints — the prespecification declaration in the outcomes paragraph | **retained verbatim** |
| 4 | §5.4 ¶4 | endpoints and packet latency — guards 743,942 / 10,021 / 2.32 million, the largest counter numbers in the paper, inside the results section | **retained verbatim** |
| 5 | §5.6 ¶2 | proof of system benefit — the Scope section's enumeration of limits | **retained, shortened** −6 words: "are lightweight and descriptive. They show" → "show", since three earlier statements already establish the status |

Plus two caption occurrences, both retained: Figure 4 (panel status,
exploratory versus descriptive) and Figure 5 (the only latency guard adjacent to
a duration plot).

**Final count: five body locations, two shortened, none deleted; two captions.**
Total qualification wording reduced by 16 words.

No occurrence was deleted, because each of the five protects a distinct local
interpretation at the point a reader could form it, and the master plan rates
removing a caveat from a place a reader needs it as a critical risk (R5). The
independent review's observation stands: the integration audit's recorded count
of three was wrong. The corrected count is five, and
`V3_RELEASE_CHECKLIST.md` line 111 has been updated accordingly.

## 13. Page-number decision

**Classification: intentional template behavior.**

Established from the class source rather than inferred.
`acmart.cls` sets the folio default by format:

```latex
\if@ACM@manuscript
  \settopmatter{printfolios=true}
\else
  \if@ACM@journal
    \settopmatter{printfolios=true}
  \else
    \settopmatter{printfolios=false}
  \fi
\fi
```

This paper uses `sigconf`, which is neither `manuscript` nor `journal`, so
`printfolios` is false by class default — ACM inserts folios at production. The
paper's own `\pagestyle{plain}` respects `\if@ACM@printfolios` and does not
suppress anything; nothing in this paper's configuration accidentally turns
folios off.

Per brief §13, page numbering is therefore **left unchanged**. Recorded for the
author: `\settopmatter{printacmref=false, printfolios=true}` in `main.tex` is
the supported one-line opt-in if folios are wanted for circulation and review,
and it would require a page-count recheck. Not a formatting defect.

## 14. Scientific invariance

Verified in the rendered PDF after correction.

| # | Guardrail | Status |
|---|---|---|
| 1 | Saturated campaign detects favorable throughput and CPU effects | PASS — §5.3, Table 3, Figure 7 |
| 2 | Matched-load campaign does not detect a favorable CPU effect | PASS — §5.4, Table 3, Figure 8 |
| 3 | Matched-load interval includes both a possible saving and a possible cost | PASS — §5.4 |
| 4 | Matched-load interval includes the saturated CPU point estimate | PASS — **new**, §5.5 |
| 5 | Campaigns do not establish that effects differ | PASS — **new**, §5.5, contribution 5, abstract, §7 |
| 6 | Campaigns do not establish equivalence | PASS — §5.3, §5.4, §5.5, Figure 8 caption |
| 7 | No formal interaction test claimed | PASS — §5.5 |
| 8 | No causal saturation claim | PASS — §5.5 |
| 9 | No exclusive threshold claim | PASS — §7, and the abstract asserts none |
| 10 | Strong mechanism activation remains descriptive | PASS — §5.4 |
| 11 | No packet-latency claim | PASS — §5.6, Figure 5 caption |
| 12 | No production-safety claim | PASS — §4.5, §5.6, §7 |

Phrase scan of the rendered PDF: `statistically indistinguishable` 0,
`effects are the same` 0, `reproduced at matched load` 0, `confirms the
saturated` 0, `headroom threshold` 0, `proves` 0. Every occurrence of
`equivalen*` is either the `core-equivalent` unit or an explicit denial of
equivalence.

Existing mechanism guardrails re-verified unchanged: two NAPI contexts distinct;
steering scoped to the driver side; enqueue does not reserve a packet; workers
consume a shared ring; P2 cannot pass P1 because the consumer examines only the
front entry; ordering is implementation-specific, not generic UDP; `wg_supp` and
`wg_headwake` distinct and non-decrypting; consume transfers exclusive
ownership; a stolen job may belong to another peer and need not be the blocked
head; normal workers continue; completion uses the normal path; ordered delivery
unchanged; four bounds successful consumes per pass; fewer may be available;
multiple passes may occur in one poll; crypto time is not charged to
`work_done`; fairness and softirq-duration risks explicit; prototype status
stated. Zero Gate terminology.

## 15. Numerical invariance

**No number changed.** All 59 tracked numerical tokens are present in the
rendered PDF; independent re-scan reports 0 missing.

Required spot checks:

| Quantity | Value in PDF |
|---|---|
| Saturated CPU estimate | `−0.1757` CE |
| Saturated CI | `[−0.2038, −0.1459]` CE |
| Matched CPU estimate | `−0.047` CE |
| Matched CI | `[−0.245, +0.134]` CE |

Arithmetic confirmation: `−0.245 ≤ −0.1757 ≤ +0.134`, so the saturated point
estimate lies inside the matched-load interval. The matched interval is 0.379 CE
wide against the saturated interval's 0.0579 CE, a factor of 6.5. **This
containment is stated in §5.5 as a fact about the intervals and is nowhere
offered as proof of equal effects.**

Figure and table contents are untouched, so all committed figure-build
assertions and source-data hashes recorded in `V3_INTEGRATION_AUDIT.md` §15
remain valid by construction: no plotting script, figure asset, or table body
appears in the diff.

## 16. Build facts

Clean build, `make -C paper distclean && make -C paper`.

| Item | Before correction | After correction |
|---|---|---|
| Compiler | Tectonic 0.16.9 (XeTeX 0.999994) | same |
| Exit status | 0 | **0** |
| Pages | 13 | **13** |
| Page size | 612 × 792 pt | same |
| Rendered abstract words | 189 | **187** (target 175–190) |
| Figures | 8 | **8** |
| Tables | 3 | **3** |
| Undefined citations | 0 | **0** |
| Undefined references | 0 | **0** |
| Duplicate labels | 0 | **0** |
| Missing assets | 0 | **0** |
| Visible TODO / TBD / placeholder / `??` | 0 | **0** |
| Gate terminology | 0 | **0** |
| Unique overfull `\hbox` | 3 (1.55, 2.32, 3.24 pt) | **2 (2.32, 3.24 pt)** |
| Largest overfull `\hbox` | 3.24 pt | **3.24 pt**, unchanged, in the protected CCS block |
| Overfull `\vbox` | 1 (2.38 pt) | **0** |
| Underfull `\hbox` / `\vbox` | 62 / 56 | 71 / 50 |
| Fonts embedded | 27 / 27 | **27 / 27** |
| Raster objects | 0 | **0** |

**No new significant overfull box.** The box profile improved: the pre-existing
1.55 pt hbox and the 2.38 pt vbox both cleared, and the remaining two boxes are
unchanged in size and location.

### Regressions caught and fixed during validation

Two were introduced by the corrections themselves and neither survives.

1. **A 9.39 pt overfull hbox in the abstract.** The first draft of the abstract
   edits left "…throughput rose 1.96% while" overhanging the column. Four ending
   variants were built and measured with no effect, which localised the cause to
   the sentence-4 rewrite rather than the ending. Four sentence-4 variants were
   then built; changing the verb "cut" to "reduced" restored the original break
   pattern and returned the maximum overfull box to the 3.24 pt baseline. No
   `\emergencystretch`, `\sloppy`, margin, or font change was used, so release
   checklist item 99 still holds.
2. **A page-turn split of `2.32 million`.** Reflow put "2.32" at the foot of
   page 10 and "million jobs per window" at the head of page 11. Fixed with a
   non-breaking space, `2.32~million`, matching the paper's existing convention
   for number-unit pairs (`3.8~Gb/s`, `4~CE`, `1~ms`).

## 17. Visual inspection

All 13 pages re-rendered and inspected at fit-page, 100%, 150%, approximate
printed size, and grayscale.

| Target | Page | Finding |
|---|---|---|
| Abstract | 1 | Reads cleanly; no overhanging line; the split hypothesis/measurement sentences improve the middle third |
| Contribution list | 2 | Contribution 2's split reads better than the original chain; contribution 5 fits its bullet with no widow |
| Steering diagnosis | 3 | "more than doubles" sets without reflow |
| Table 1 reference | 7 | Table 1 at the top of the right column with its reference directly beneath it, same page |
| Saturated result | 11 | Figure 7 and Table 3 unchanged and still on one page |
| Table 3 reference | 10 | Sentence sits at the end of §5.3, immediately before the table's page |
| Cross-operating-point interpretation | 11 | §5.5's new paragraph occupies the right column beside Table 3 — the reader sees both intervals and the qualification together |
| Conclusion | 13 | One added sentence, no interval repeated, no audit register |

Page-flow measurement by ink scan of all 13 grayscale renders: first ink row
92–93/1210 on every page except page 1 (127, title block); last ink row
1076–1077/1210 on twelve pages and 1052 on page 4. Bottom margin uniform at
11.0–13.1%. No stranded heading, interrupted sentence, detached caption,
overloaded page, or new blank area.

Float placement is byte-for-byte the same as before the correction: Figures 1–2
p4, Figure 3 p5, Figure 4 p6, Figure 5 p7, Figure 6 p9, Figure 7 p11, Figure 8
p12; Table 1 p7, Table 2 p10, Table 3 p11. **The Figure 7 → Table 3 → Figure 8
hierarchy and Figure 8's accepted two-page lag are both preserved.**

### Human-reader check

| Question | Where a reader finds it |
|---|---|
| A. Evidence within each campaign | §5.3 states the saturated detection; §5.4 states the matched-load non-detection; Table 3 shows both with intervals |
| B. Evidence comparing the campaigns | §5.5: no direct comparison was designed, so no difference is established and no equivalence is established |
| C. Interpretation | §5.5's opening and closing sentences: headroom is consistent with the results and remains a hypothesis these results motivate rather than one they test |

The paragraph opens on the interpretation, places the limits in the middle, and
closes on the open hypothesis, so the qualification reads as scientific care
rather than as a defensive list. The abstract and Conclusion use the same "leave
open" formulation, so the three statements agree.

## 18. Remaining minor and cosmetic issues

None is a blocker; all are documented and none is newly introduced.

| ID | Severity | Item | Why it remains |
|---|---|---|---|
| MINOR-6 | MINOR | Figure 6 panel (b) draws the release arrow from a head cell still labelled `UNCRYPTED` | Requires regenerating a figure asset; caption and body disambiguate |
| MINOR-7 | MINOR | Figure 8's "mean −0.0470" label sits near the band's top edge rather than beside its line | Requires regenerating a figure asset |
| MINOR-8 | MINOR | No page folios | Intentional `acmart` sigconf behavior; §13 |
| MINOR-9 | MINOR (accepted) | Figure 8 two pages after its first reference | No safe alternative preserves the Figure 7 → Table 3 → Figure 8 hierarchy |
| MINOR-11 | MINOR | Figure 4a's `off` baseline ≈34% is never reconciled with §3.2's "about 27%" | Different campaigns; the clean fix is a caption edit, out of scope here |
| MINOR-12 | MINOR | Contribution 3 does not mention the ownership-and-ordering argument | Outside this brief's enumerated scope; recorded for a future pass |
| COSMETIC-1 | COSMETIC | 28–35 pt of trailing whitespace inside the five generated figure bounding boxes | Fixing it would break the byte-identical figure rebuild guarantee |
| COSMETIC-2…7 | COSMETIC | Figure 8 panel-title baselines, Figure 3 whisker asymmetry, superseded v2 assets in the tree, two sub-4 pt overfull boxes, Figure 5 median-bar dodge, Figure 6 "pulls" arrow direction | Each needs figure regeneration or touches protected front matter |

Counter-caveat repetition (MINOR-4) is reduced but not eliminated, deliberately
and on evidence; see §12.

## 19. Release recommendation

The independent review's single MAJOR issue is resolved, in the subsection the
master plan assigns to it, in wording that is stronger scientifically than the
review's own proposal because it does not claim indistinguishability. Five of
the review's MINOR issues are fixed, one is partly fixed on evidence, one is
classified and documented, and the remainder are deferred with reasons.

Every number is unchanged. Every mechanism guardrail holds. The build is
reproducible at 13 pages with a strictly better box profile than before the
pass, all fonts embedded, zero raster objects, and no Gate or placeholder
content. Float placement and the Figure 7 → Table 3 → Figure 8 hierarchy are
unchanged. All eleven floats now carry a body reference and none appears before
it is referenced.

**Recommendation: ready for the v3 final recheck.**

---

*Final Correction Agent, v3. Six prose files edited:* `abstract.tex`,
`01-introduction.tex`, `03-diagnosis.tex`, `04-design.tex`, `05-evaluation.tex`,
`07-conclusion.tex`. *No figure, plotting script, table body, bibliography, raw
datum, analyzer output, kernel source, or* `report/` *file was modified. Not
merged into* `main`.
