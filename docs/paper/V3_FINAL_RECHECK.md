# Version 3 Final Recheck

## 1. Input hash verification

The recheck began with `git fetch origin --tags`. All four remote inputs match
the required hashes.

| Input | Required and observed head |
|---|---|
| Corrected branch, `origin/paper/v3-final-corrections` | `fbae8e771a067a8612e0973f2a0d6f005fdf5385` |
| Integrated branch, `origin/paper/v3-integration` | `0c2531614318502d623441f765d0a2ce8098c225` |
| Independent review, `origin/paper/v3-independent-final-review` | `f83740cac95bf1c32f9b6246617541da0e77ad36` |
| v2 rollback baseline, `origin/paper/v2-release-candidate` | `e1fbd33e898bc6ca538fd19febccd9cdceab896e` |

`git merge-base --is-ancestor` confirms that the corrected branch descends from
the integrated branch. The corrected tree contains
`docs/paper/V3_INDEPENDENT_FINAL_REVIEW.md`. I created the isolated worktree
`../wireguard-paper-v3-final-recheck` and branch `paper/v3-final-recheck` from
the corrected head. It was clean before review; no existing branch or worktree
was changed.

## 2. Independent build facts

I ran `make -C paper distclean` followed by `make -C paper` in the isolated
worktree. The build completed with exit status 0.

| Fact | Independent result |
|---|---|
| Compiler | Tectonic 0.16.9, XeTeX 0.999994 |
| Exit status | 0 |
| PDF pages | 13, US Letter, 612 x 792 pt |
| Rendered abstract words | 188 by a source-aware rendered-text count; the one-word difference from the correction audit's 187 is tokenization, and both are inside 175--190 |
| Figures | 8 |
| Tables | 3 |
| Undefined citations | 0 |
| Undefined references | 0 |
| Duplicate labels | 0 |
| Missing assets | 0 |
| Overfull hboxes | 2 in the final engine log; 6 emissions across three Tectonic passes, representing the same 2 boxes |
| Maximum overfull hbox | 3.23753 pt |
| Overfull vboxes | 0 |
| Underfull boxes | 25 hboxes and 17 vboxes in the final engine log; 71 and 50 emissions across all passes |
| Bibliography warnings | 12 BibTeX entry-completeness warnings; 0 missing or unresolved citations |
| Font warnings | 2 LaTeX warning lines for unavailable Inconsolata italic and the resulting default substitution |
| Embedded fonts | 27 of 27 font objects embedded and subsetted |
| Raster objects | 0 |

The two final-pass overfull hboxes are 3.23753 pt in the generated CCS block and
2.31506 pt in Related Work. Both are below a visible margin at the inspected
sizes. The bibliography warnings concern empty publisher/address fields and one
missing pages field in existing entries; all twelve references resolve and
render. The font substitution is also reader-invisible in the inspected PDF.

For regression context, I independently built the integrated head from a Git
archive. It also produced 13 pages. Its final layout had three unique overfull
hboxes and one overfull vbox, so the correction pass did not worsen the box
profile.

## 3. Executive verdict

**Ready for user PDF review.** The final correction resolves the independent
review's major statistical-comprehension issue. It does so without changing a
number, mechanism claim, endpoint hierarchy, figure, table, or float page. The
abstract, contribution 5, Section 5.5, and the Conclusion now agree that the
matched-load campaign is a non-detection and that the experiments leave the
between-operating-point effect difference open.

No BLOCKER or MAJOR issue remains. Five pre-existing MINOR items and eight
COSMETIC items are recorded in Section 15. None requires another source change
before user review.

## 4. Major correction verification

Section 5.5 now says:

> Together, the results are consistent with the mechanism becoming valuable
> when the pinned receive context has little processing headroom. That reading
> needs care. The matched-load interval also contains the saturated campaign's
> CPU estimate, and the two campaigns were not designed as a direct comparison
> of treatment effects. They therefore do not establish that the CPU effect
> differs between the two operating points, and they do not establish that it
> is the same. Neither campaign is a formal interaction test, so saturation is
> not shown to be the cause of the different estimates. Reduced headroom remains
> a hypothesis these results motivate rather than one they test.

The passage communicates the three required levels:

| Level | What the paper now communicates | Recheck |
|---|---|---|
| Within the saturated campaign | Favorable throughput and total-busy-CPU effects were detected | Correct; both declared primary confidence intervals exclude zero |
| Within the matched-load campaign | No favorable total-CPU effect was detected; its interval includes a possible saving and a possible cost | Correct; the paper calls this a non-detection, not equivalence |
| Between campaigns | The matched interval contains the saturated CPU point estimate, but no direct effect-difference or interaction test was run | Correct; neither difference nor sameness is claimed, and reduced headroom remains a hypothesis |

The paragraph is statistically correct, understandable, proportionate, and
placed correctly at the end of the operating-point interpretation. Its caution
is concentrated in one place rather than repeated across the section. It does
not imply that interval containment proves equality, that the effects are
"statistically indistinguishable," that matched load reproduced the saturated
result, that saturation caused either estimate, or that a threshold exists.

## 5. Cross-campaign statistical interpretation

The two CPU results remain:

```text
saturated:   -0.1757 CE, CI95 [-0.2038, -0.1459]
matched load: -0.047 CE, CI95 [-0.245,  +0.134 ]
```

Direct arithmetic confirms `-0.245 <= -0.1757 <= +0.134`. This is evidence of
compatibility between the saturated point estimate and the matched-load
interval. It is not a test of equal effects. Conversely, the lack of a direct
effect-difference test means the paper cannot claim that the effects differ.
The corrected wording states both limits.

The operating-point comparison remains metric-clean: the optional 87% ratio
uses `wg0` receive-byte rates on both sides and explicitly declines to compare
that rate with saturated `iperf3` goodput. The headroom explanation is introduced
as a result-consistent hypothesis, not a causal conclusion.

## 6. Abstract recheck

The rendered abstract is approximately 187 words: my independent tokenizer
counts 188 after joining line-end hyphenation. It fits on page 1 without
overflow.

The abstract now gets the scientific distinctions right:

- premature scheduling is presented as the initial hypothesis;
- the measured 27% to 13--15% population is described as polls that delivered
  nothing, not as a proven one-to-one count of premature wakes;
- it does not say that every measured empty poll had the same cause;
- "about 2% of one CPU core" remains accurate for 0.0219--0.0231 CE;
- bounded stealing consumes a bounded number of shared-ring jobs, normal
  workers continue, and packets still complete through WireGuard's ordered
  path;
- the saturated result remains +1.96% throughput and -3.66% total busy CPU;
- the matched-load result remains a non-detection.

The abstract ends:

> Whether the treatment effect changes with operating point is a question
> these experiments leave open.

That ending is accurate, clear, appropriately cautious, and still gives the
reader a useful open question. It reads as research prose rather than audit
language.

## 7. Contribution 5 recheck

The final contribution reads:

> **Operating-boundary evidence.** A matched-load confirmation shows strong
> internal mechanism activation but no detected favorable CPU effect. Read with
> the saturated result, it separates mechanism activity from a detected
> system-level benefit, without establishing that the treatment effect differs
> between the two operating points.

This is confident without being promotional. It makes no effect-difference or
equivalence claim, leaves mechanism activation descriptive, and presents the
matched-load campaign as useful boundary evidence rather than a failed test.
The contribution remains worthwhile because it separates observed internal
activity from a detected system-level outcome.

## 8. Conclusion recheck

The Conclusion retains the demonstrated saturated result and says that the
matched-load campaign produced no detected favorable CPU effect. It then states
that the campaigns mark the boundary of what is demonstrated rather than a
threshold, and that they leave open whether the effect differs between the two
operating points.

The new cross-reference to Section 5.5 is natural: it follows the one sentence
that leaves the difference open. The paragraph remains a conclusion, not a
statistical disclaimer. It neither weakens the demonstrated saturated result
nor converts the matched-load non-detection into evidence of equality.

## 9. Minor correction verification

### Premature versus empty polls

The abstract now says "polls that delivered nothing." Section 3.3 separately
defines a premature poll as the conceptual scheduling event and an empty poll
as a measured invocation delivering zero packets; it also says the measured
population is a superset. Later uses preserve this distinction. No sentence
silently turns all empty polls into proven premature wakes.

### Steering wording

"Nearly doubles" is absent. Section 3.1 now says "more than doubles." The
change from 4.08--4.13 Gb/s to 8.99 Gb/s is 2.18--2.20 times, so the wording is
accurate.

### Table references

Table 1 is introduced in the opening paragraph of Section 4.2 as a summary of
the two wake mechanisms and `wg_steal`. Its source reference precedes the table
input, and the rendered reference is directly below the top-of-column table on
page 7. Table 3 is referenced from Section 5.3 body prose as the location of the
prespecified contrasts for both confirmation campaigns. It is no longer
referenced only from Figure 7's caption.

### Long sentences

All four requested splits preserve their original meaning and qualifications.
They remove the semicolon chains in the introduction, separate the contribution
2 result from its setup, and split the CE definition before its explanation.
No fragment, new repetition, or scientific loss was introduced.

### Counter caveats

Five descriptive-counter qualifications remain in body text. Their local jobs
are distinct:

| Location | Interpretation protected |
|---|---|
| Section 3.4 | The episode counts and durations are not exact concurrent accounting, and the instrumentation does not isolate worker scheduling as the sole cause |
| Section 4.1 | Lightweight instrumentation is not a synchronization point and gives approximate, not exact, concurrent counts |
| Section 5.1 | Mechanism counters are not statistically tested performance outcomes |
| Section 5.4 | The activation counts are not tested performance outcomes or latency measurements |
| Section 5.6 | Internal behavior does not by itself establish an exact count or system-level endpoint |

The final repetition is **acceptable**. Each statement sits where a reader
could otherwise overinterpret a nearby mechanism number; none is a free-standing
generic disclaimer.

### Page numbers

Their absence is intentional ACM template behavior. `acmart.cls` sets
`printfolios=false` for `sigconf`, while `paper/main.tex` does not override that
default. The paper's `\pagestyle{plain}` respects the class flag and is not an
accidental page-number suppression. This is acceptable preprint formatting,
not a formatting defect.

## 10. Scientific guardrails

### Receive path

- The NIC-driver NAPI and WireGuard per-peer ordered-delivery NAPI are defined
  as different contexts before they are used technically.
- Receive steering chooses the hardware RX queue and driver-side NAPI context;
  blocking and stealing concern WireGuard's later per-peer context.
- The device-wide decrypt ring and per-peer ordered queue remain distinct.
- Scheduling a work item does not reserve a packet; workers consume the next
  available shared-ring entry.
- P2 cannot pass P1 because the evaluated implementation's single consumer
  examines only the queue front and stops at an `UNCRYPTED` head.
- The ordering property is explicitly implementation-specific, not a generic
  UDP ordering guarantee.

### Wake mechanisms

- `wg_supp` and `wg_headwake` remain separate mechanisms.
- Both change when the per-peer NAPI runs; neither performs decryption.
- The MISSED state is defined before use, and the lost-wakeup protocol retains
  publication, ordering, and publish-then-recheck.
- No wake-side throughput benefit was detected. The non-detections are not
  presented as equivalence, redundancy, or proof that the mechanisms never
  matter.

### Work stealing

- Normal workers and `wg_steal` use the same locked, bottom-half-safe ring
  consume operation; a successful consume transfers exclusive ownership.
- A stolen job may belong to another peer and need not be the blocked head.
- Normal workers continue concurrently, and ring emptiness does not mean that
  no relevant job is in progress.
- Every stolen result uses the normal completion path. `wg_steal` never removes
  a per-peer queue entry or bypasses the ordered head.
- Four means at most four successful consumes per pass. Fewer may be available,
  and one NAPI poll may execute more than one pass.
- Synchronous crypto time is not charged to `work_done`.
- Fairness, longer softirq execution, and explicit work/time accounting remain
  production concerns.

### Evaluation boundaries

- The exploratory +4.15% remains separate from the confirmatory +1.96%.
- Saturated throughput and total busy CPU remain primary; efficiency remains
  secondary and derived.
- Matched-load total busy CPU remains its single primary outcome.
- Matched load remains a non-detection, with no equivalence claim.
- There is no direct effect-difference claim, formal interaction claim, causal
  saturation claim, packet-latency claim, production-safety claim, or
  independent fresh-node replication claim.

## 11. Numerical invariance

An independent rendered-text scan found all 59 tracked values, with zero
missing. The operating-context values 0.98--0.99 CE, 0.81--0.86 CE, and about
87% are also present. A numeric-token multiset comparison over all corrected
article-source files is identical between the integrated and corrected commits.

| Group | Values rechecked |
|---|---|
| Steering | 4.08--4.13 Gb/s; 8.99 Gb/s; 97.6% |
| Wake and empty polls | about 27%; 13--15%; 56%, 63%, 66%, 78%, 89%; 1.14--1.36 us; 0.0219 CE; 0.0231 CE; about 2% of one core |
| Incomplete head | approximately 150,000--298,000 episodes; 35--94 us; at most about 1% over 1 ms |
| Budget sweep | +4.15%; -3.20%; +7.60%; p=0.0079; p=0.0159 |
| Saturated means | 4.1650 and 4.2469 Gb/s; rounded prose 4.17 and 4.25 Gb/s |
| Saturated throughput | +0.0818 Gb/s; +1.96%; CI95 [+0.0343,+0.1297]; p=0.0103; 9/12 |
| Saturated CPU | -0.1757 CE; -3.66%; CI95 [-0.2038,-0.1459]; p=0.000488; 12/12 |
| Saturated efficiency | +0.0506 Gb/s/CE; +5.83%; CI95 [+0.0427,+0.0582]; p=0.000488; 12/12 |
| Matched load | 3.8012--3.8027 Gb/s; 0.071%; 0.0316%; -0.047 CE; -1.17%; CI95 [-0.245,+0.134]; p=0.6562; 3/8 |
| Counters | 743,942; 10,021; 98.7%; 2.32 million |

The correction did not change any number. In particular, `-0.1757` lies inside
`[-0.245,+0.134]`, and Section 5.5 uses that containment only as compatibility,
never as equality or equivalence.

## 12. Figure-data invariance

I regenerated the figures in a scratch archive of the committed corrected tree:

```text
python3 scripts/paper/make_conceptual_v3.py --all
python3 scripts/paper/make_figures_v3.py --all
```

Both commands exited 0. The quantitative generator's 29 evidence assertions
ran. All eight outputs are byte-identical to the committed assets.

| Asset | SHA-256 |
|---|---|
| `conceptual/v3_architecture.pdf` | `f49f5ee8ebf9cb6d00bd52a5b5e4dedc870eda3dad9ef8cea31e121e422af8d1` |
| `conceptual/v3_inversion.pdf` | `f6b39b9d4abc97c9f5a911a270b27c6997e04ea789500565b217d96c8ec0e4d0` |
| `conceptual/v3_stock_vs_steal.pdf` | `55a23b73d9ee5afb03a05765ee75e678dcd4b94362cbf4906ceca33467d4204c` |
| `generated/v3_blocking.pdf` | `fb135faae0197788b7898a2b0094e326dd76c2a44018070adc1d2c69d44d7ac2` |
| `generated/v3_matched.pdf` | `8d04da5459e5f0fdf8cf869a3722c85c6888cc7adc8bf8825f4427161afe0b58` |
| `generated/v3_saturated.pdf` | `d043da3daaa5672e032b5fc324a61cdd4c9b182aed506010ac2fb58787de9364` |
| `generated/v3_steering.pdf` | `b750f07e474c3f8ad210c1d41a3566a5ee5e2c74cd5dd99b4e7e39580ba5dfd9` |
| `generated/v3_wake_cost.pdf` | `9771d4774a728330d527309d331b056dc515561237f213a572feda26d19eaa8c` |

The correction diff contains no data, analyzer, figure, float, table, plotting
script, or bibliography change. Exact regeneration therefore confirms both
the committed figure hashes and the source-data path used to produce them.

## 13. Layout regression check

I read all 13 rendered pages in two-column order and inspected them at fit page,
100%, 150%, approximate print size, and in grayscale. The correction introduced
no page-count increase, float reordering, large blank area, detached caption,
stranded heading, table displacement, title imbalance, abstract overflow, or
split numerical unit. `2.32~million` remains unbroken.

Float pages are identical to the independently built integrated PDF:

```text
Figures: 1 p4, 2 p4, 3 p5, 4 p6, 5 p7, 6 p9, 7 p11, 8 p12
Tables:  1 p7, 2 p10, 3 p11
```

The Figure 7 -> Table 3 -> Figure 8 hierarchy is unchanged. Figure 8 still lags
its first reference by two pages, but all its numerical evidence appears first
in Section 5.4 and Table 3; moving it would weaken the existing hierarchy. This
remains an accepted layout trade-off, not a regression.

All eleven floats have a body reference. Every first source reference precedes
its float input, and no float appears on an earlier page than its first body
reference. Table 1's top-of-column placement leaves its first rendered reference
directly below it on the same page, which is close and natural rather than an
orphan. Figures remain crisp and distinguishable in grayscale; every series has
shape, fill, line, or direct-label encoding independent of color. All fonts are
embedded, and the PDF contains zero raster objects.

## 14. Remaining review items

The unapplied items do not justify another correction pass before user review.

| Item | Recheck decision |
|---|---|
| Contribution 3 omits the explicit ownership-and-ordering argument | Acceptable for user review. The bullet now says the existing ordered completion path is not bypassed, and Section 4.4 gives the full exclusive-ownership argument. Adding it to the bullet would be optional strengthening, not a needed correction |
| Figure 6 shows a release arrow while P1 is still labelled `UNCRYPTED` | Worth clarifying at the next asset regeneration. The body and caption explicitly say the head is rechecked and release occurs through the normal ordered path, so the current figure is not materially misleading |
| Figure 8 mean label is separated from the mean line | Worth aligning at the next asset regeneration. The solid line, band, table, body text, and caption all give the correct result, so the label placement does not impede interpretation |
| Figure 4's approximately 34% plotted baseline and the body 27% value come from different campaigns | Worth naming more explicitly during later caption/asset polishing. The injected-delay axis and surrounding text distinguish the experiments sufficiently for user review |
| Figure 8 two-page lag | Accepted; no change recommended |
| Figure cosmetics | Record for publication polishing when assets are next regenerated; none is visibly unprofessional or scientifically consequential |

The page-number absence is not carried as an issue: it is the ACM `sigconf`
default and acceptable preprint behavior. Superseded v2 assets are also not an
article issue because they are unreferenced and retained for rollback.

## 15. Issue table

Counts: **BLOCKER 0, MAJOR 0, MINOR 5, COSMETIC 8.**

| Identifier | Severity | Page | Section / figure / table | Exact problem | Recommended action | Blocks user PDF review? |
|---|---|---:|---|---|---|---|
| MINOR-6 | MINOR | 9 | Figure 6(b) | The release arrow is drawn while the frozen P1 cell still says `UNCRYPTED`; caption and body supply the missing state transition | Clarify the post-pass state or release-arrow label at the next asset regeneration | No |
| MINOR-7 | MINOR | 12 | Figure 8(b) | The `mean -0.0470` label sits nearer the CI band's upper edge than the solid mean line | Place the label beside the mean line when the asset is regenerated | No |
| MINOR-9 | MINOR | 10--12 | Figure 8 | First reference and figure are separated by two pages | No change; retain the Figure 7 -> Table 3 -> Figure 8 hierarchy | No |
| MINOR-11 | MINOR | 4, 6 | Section 3.2 / Figure 4(a) | The body 27% value and plotted approximately 34% baseline are from different campaigns, but the caption does not name that distinction explicitly | Name the injected-delay campaign during later caption or asset polishing | No |
| MINOR-12 | MINOR | 2 | Introduction, contribution 3 | The contribution bullet does not explicitly advertise the exclusive-ownership argument developed in Section 4.4 | Optional strengthening in a future prose pass; no change needed for user review | No |
| COSMETIC-1 | COSMETIC | 5, 6, 7, 11, 12 | Generated quantitative figures | Uniform trailing whitespace remains inside five figure bounding boxes | Tighten bounding boxes at a coordinated asset regeneration | No |
| COSMETIC-2 | COSMETIC | 12 | Figure 8 | Panel titles use slightly different vertical baselines because panel (b) has a legend row | Align titles when regenerating the asset | No |
| COSMETIC-3 | COSMETIC | 5 | Figure 3(a) | Only the default-hash bar shows an observed-range whisker | Add a small explanation if the asset is revisited | No |
| COSMETIC-5 | COSMETIC | 1, 13 | CCS block / Related Work | Two overfull hboxes remain, maximum 3.23753 pt; neither is visibly clipped | Leave for review; adjust only during publication typesetting if needed | No |
| COSMETIC-6 | COSMETIC | 7 | Figure 5 | Median bars are dodged slightly right of their marker columns | Keep or refine during later asset polishing | No |
| COSMETIC-7 | COSMETIC | 9 | Figure 6 | The arrow labelled `pulls` points toward the ring rather than the pulling context | Optional arrow-direction cleanup during asset regeneration | No |
| COSMETIC-8 | COSMETIC | 13 | Bibliography | BibTeX emits 12 data-completeness warnings for existing entry metadata, although every citation resolves | Fill optional publisher/address/pages metadata before publication | No |
| COSMETIC-9 | COSMETIC | 13 | Bibliography typography | Inconsolata italic is unavailable and LaTeX substitutes the default shape; no visual defect was found | Revisit only if publication tooling requires warning-free font logs | No |

## 16. Final release recommendation

The corrected branch meets the release criteria for user PDF review:

- no BLOCKER or MAJOR remains;
- the cross-campaign interpretation is statistically correct;
- the abstract leaves the effect difference open;
- contribution 5, Section 5.5, and the Conclusion agree;
- all requested terminology and reference fixes are present;
- all tracked numbers and figure outputs are invariant;
- the independent build reproduces 13 pages with all fonts embedded and no
  raster objects;
- the correction creates no visual regression.

The remaining minor and cosmetic items are suitable for later publication
polishing. None is scientifically misleading, materially confusing, visibly
unprofessional, or likely to affect user approval.
