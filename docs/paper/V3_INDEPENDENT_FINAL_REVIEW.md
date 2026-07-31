# V3 Independent Final Review

Independent final review of the v3 WireGuard paper, performed on
`paper/v3-independent-final-review` by a reviewer who did not write the paper,
design its figures, or perform its integration.

Every fact below was established from the rendered PDF, the committed source, or
an independent build. Where an existing audit makes a claim, that claim was
re-tested rather than accepted; two audit statements are corrected in §19 and
§13.

Read-only with respect to the article. No `.tex`, figure, plotting script,
table, bibliography, data, analyzer output, or `report/` file was modified.

---

## 1. Input hash verification

`git fetch origin --tags` completed cleanly. All three required refs match on
both the local and the remote side.

| Role | Ref | Required hash | `git rev-parse` | Match |
|---|---|---|---|---|
| Integrated head | `origin/paper/v3-integration` | `0c2531614318502d623441f765d0a2ce8098c225` | `0c2531614318502d623441f765d0a2ce8098c225` | yes |
| Shared scaffold | `origin/paper/v3-scaffold` | `da95f4a284875e2d77557179ca340978c0351ee6` | `da95f4a284875e2d77557179ca340978c0351ee6` | yes |
| Rollback baseline | `origin/paper/v2-release-candidate` | `e1fbd33e898bc6ca538fd19febccd9cdceab896e` | `e1fbd33e898bc6ca538fd19febccd9cdceab896e` | yes |

Local branches `paper/v3-integration`, `paper/v3-scaffold`, and
`paper/v2-release-candidate` are identical to their remotes.

Review worktree created at
`../wireguard-paper-v3-independent-final-review` on new branch
`paper/v3-independent-final-review` from
`0c2531614318502d623441f765d0a2ce8098c225`.
`git status --porcelain` was empty at creation. No existing branch or worktree
was modified. The v2 comparison PDF was produced by `git archive` into a
scratch directory, so no worktree was touched for it either.

## 2. Independent build facts

Run from a clean state: `make -C paper distclean && make -C paper`.

| Item | Independently measured |
|---|---|
| Compiler | Tectonic 0.16.9 (XeTeX 0.999994). `latexmk`, `pdflatex`, `bibtex` absent on this host; the Makefile's documented fallback chain selected Tectonic |
| Build exit status | 0 |
| Page count | **13** |
| Page size | 612 × 792 pt (US Letter) |
| Rendered abstract word count | **188** (integration audit reports 189; the ±1 is hyphen/number tokenization, both inside the 175–190 target) |
| Figure count | 8 |
| Table count | 3 |
| Undefined citations | 0 |
| Undefined references | 0 |
| Duplicate labels | 0 |
| Missing assets | 0 |
| `??` in rendered text | 0 |
| Overfull `\hbox` | 9 log occurrences across 3 TeX passes, **3 unique** |
| Largest overfull `\hbox` | **3.23753 pt**, `main.tex:83` (CCS concepts block) |
| Other overfull `\hbox` | 1.54588 pt `main.tex:83`; 2.31506 pt `06-related.tex:15` |
| Overfull `\vbox` | 1, **2.37999 pt**, `main.tex:96` |
| Underfull `\hbox` / `\vbox` | 62 / 56 |
| Bibliography warnings | 0; 12 references, all resolved |
| Font warnings | `Requested font` substitution notices only (Libertine/Minion/Inconsolata chain). No missing-font and no unembedded-font warning |
| Embedded fonts | **27 of 27 embedded and subset** (`pdffonts`: every row `emb=yes sub=yes uni=yes`) |
| Raster objects | **0** (`pdfimages -list` returns an empty table; all figures vector) |
| Figure text searchable | yes — figure labels appear in the PDF text layer |

**The committed tree reproduces the integration build exactly.** Every value
the integration audit reports in its §17 warning profile matches my independent
measurement, including the 3-unique/9-occurrence overfull split, the 3.24 pt
worst box, the 2.38 pt vbox, the 62/56 underfull counts, 27/27 embedded fonts,
and zero raster objects. Build reproducibility is **confirmed**; the NOT READY
condition of brief §2 does not apply.

Page-flow measurement (ink scan of all 13 grayscale renders): first ink row
92–93/1210 on every page except p1 (127, title block); last ink row 1077/1210
on eleven pages, 1047 on p11, 1073 on p13. Bottom margin is a uniform
11.0–13.5%. **No page carries excessive blank space.**

## 3. Executive verdict

v3 is a substantially better paper than v2 on every axis the revision targeted,
and it is scientifically sound in all twelve mechanism semantics and all
fifty-nine numbers I checked. The build is reproducible, the figures are vector
and readable in grayscale at printed size, the numbering is correct, no
placeholder or Gate-era wording survives, and the twelve-step investigation
narrative is immediately clear at every step.

One issue blocks a clean release recommendation, and it is a missing sentence
rather than a wrong one.

> **The matched-load confidence interval `[−0.245, +0.134]` CE fully contains
> the saturated point estimate `−0.1757` CE, and indeed contains the entire
> saturated interval `[−0.2038, −0.1459]` CE. The two campaigns' CPU results are
> therefore statistically indistinguishable. The paper builds a named
> contribution, an abstract closing sentence, and a conclusion paragraph on the
> contrast between them without ever telling the reader this.**

Nothing the paper states is false — every causal claim is disclaimed three
times — but the interpretation it invites ("stealing appears to help most when
the receive path has little headroom") is not separable from "the second
campaign was underpowered at n=8", and the paper does not say so. The fix is one
clause in §5.4 and carries no scientific risk. See MAJOR-1.

Counts: **0 BLOCKER, 1 MAJOR, 12 MINOR, 7 COSMETIC.**

## 4. First-page impact review

Reviewed page 1 at fit-page, 100%, 150%, approximate printed size, and
grayscale.

| Question | Verdict |
|---|---|
| Title memorable and technically accurate? | Yes. See §5 |
| Three title lines balanced? | Acceptable. Descending shape (47/25/25 characters); the long first line carries the colon, the two short lines carry the subtitle. No single-word orphan, no hyphenation, no collision with the supervision block |
| Author and supervision block professional? | Yes. Name, institution, city, country, email, then a smaller `Supervised by:` line with both supervisors and the team. Clean, correctly subordinated |
| Abstract explains the problem without WireGuard-specific knowledge? | Yes. Sentence 1 states the conflict in plain terms ("decrypts on several CPUs at once but delivers them in arrival order"); no acronym beyond CPU and Gb/s appears anywhere in the abstract |
| Rejected first hypothesis visible? | Yes, sentences 4–6, roughly the middle third of the abstract |
| Measurement-driven pivot clear? | Yes — "That negative result redirected the work to the longer interval behind an incomplete head" |
| Important without artificial hype? | Yes. No superlative, no "dramatically", no "novel". Importance is carried by numbers and by the pivot |
| Saturated throughput and CPU prominent enough? | Yes. Abstract sentence 8, and again on p2 left column in §1 ¶9 with absolute means |
| Matched-load boundary strengthens the story? | Yes. It converts a single positive result into a scoped one, and it is the reason contribution 5 exists |
| Introduction begins with a surprising systems conflict? | Yes. "Both properties are deliberate, and each is reasonable on its own. Together they create a conflict about progress rather than about correctness." This is the strongest sentence pair on the page |
| Strongest result by end of page 2? | Yes, twice — §1 ¶9 (p2 left column, absolute means 4.17 → 4.25 Gb/s with +1.96%/−3.66%) and contribution 4 (p2 right column) |

Running heads: p1 none; even pages `Anas Ait El Hadj`; odd pages the short title
`Bounded Work Stealing for WireGuard's Receive Path`. Consistent and correct.

One front-matter omission: **no page numbers on any of the 13 pages** (verified
by extracting the bottom 62 pt of every page — all empty). See MINOR-8.

## 5. Title verdict

> When Parallel Decryption Meets Ordered Delivery:
> Bounded Work Stealing for WireGuard's Receive Path

| Criterion | Verdict | Evidence |
|---|---|---|
| Fits the actual scope | Yes | The paper is about exactly this collision, and the mechanism is exactly bounded work stealing on the receive path |
| Foregrounds the right conflict | Yes | Parallel decryption vs. ordered delivery is the paper's thesis, stated in §1 ¶1, §2.3, Figure 2, and §7 ¶1 |
| Overstates nothing | Yes | No performance number, no "efficient", no "fast", no "scalable". "Bounded" is a real property of the design (§4.5) |
| Remains readable | Yes | Plain-English first clause; the only technical noun in it is "decryption" |
| Remains memorable | Yes | "When X Meets Y" is a recognizable systems-paper form and the pairing is genuinely surprising |
| Underplays steering? | Slightly, and correctly | Steering is a diagnostic waypoint (§3.1), not a contribution. It solves a different problem and the paper says so. Naming it in the title would misdescribe the work |
| Underplays diagnosis? | Mildly | The rejected-hypothesis arc — the most distinctive intellectual content — is invisible in the title. The v2 title led with "Diagnosing", which was more honest about that but far weaker overall |
| Professional systems-paper title | Yes | Metadata title is one continuous string, verified with `pdfinfo`; the `\\` breaks do not leak |

**No title change recommended.** The diagnosis under-representation is a
trade-off, not a defect: a title that carried both the conflict and the pivot
would exceed three lines. The abstract and contribution 2 carry the pivot
instead, which is the right place for it.

## 6. Abstract sentence audit

**188 rendered words, 10 sentences, one paragraph.**

| # | Sentence | Verdict |
|---|---|---|
| 1 | "WireGuard decrypts a peer's packets on several CPUs at once but delivers them in arrival order." | Correct. States both properties, no jargon |
| 2 | "A later packet can finish first, leaving the receive path unable to deliver." | Correct and compact |
| 3 | "Receive steering spreads distinct tunnels across queues but cannot split the tested tunnel's fixed outer flow." | **Correctly scoped.** "distinct tunnels" / "the tested tunnel's fixed outer flow" — steering is not overclaimed and the single-tunnel limit is attributed to the flow, not to steering being broken |
| 4 | "We first blamed premature polls, scheduled before the head can advance; two wake-side mechanisms cut their share from about 27% to 13–15%." | Numbers correct (§3.2). **"their share" attributes to premature polls a figure measured on the superset population of empty polls**, a distinction §3.3 draws carefully. See MINOR-10 |
| 5 | "Direct accounting then showed that the whole measured population used only about 2% of one CPU core over the measurement window." | **Accurate.** 0.0219 CE and 0.0231 CE are 2.19% and 2.31% of a core. "the whole measured population" is the correct scope word, and "about 2%" is honest one-significant-figure rounding |
| 6 | "That negative result redirected the work to the longer interval behind an incomplete head." | Correct. The pivot is explicit |
| 7 | "Bounded work stealing lets the blocked receive context consume a bounded number of shared decrypt-ring jobs and decrypt them itself; normal workers continue, and packets still complete through WireGuard's ordered path." | **Mechanism described accurately.** Bounded ✓, shared ring ✓, normal workers continue ✓, ordered completion preserved ✓. Nothing misrepresented |
| 8 | "In a randomized paired confirmation at saturation, throughput rose 1.96% while total busy CPU fell 3.66%." | Both numbers correct and match Table 3 |
| 9 | "At a matched load near 3.8 Gb/s the mechanism stayed active, but no favorable CPU effect was detected." | **Non-detection preserved.** "was detected" not "was absent"; "stayed active" is supported by the counters |
| 10 | "Stealing appears to help most when the pinned receive path has little processing headroom, but the two campaigns cannot establish that link." | See below |

Confirmations required by the brief:

- No unexplained acronym: **confirmed.** CPU and Gb/s only.
- Receive steering scoped correctly: **confirmed** (sentence 3).
- "about 2% of one CPU core" accurate: **confirmed** (0.0219–0.0231 CE).
- Research pivot clear: **confirmed** (sentences 4→6).
- Bounded stealing described accurately: **confirmed** (sentence 7).
- Normal workers / ordered completion not misrepresented: **confirmed**.
- +1.96% and −3.66% correct: **confirmed** against Table 3.
- Matched-load remains a non-detection: **confirmed** (sentence 9).
- Ending does not claim causal saturation: **confirmed** — "cannot establish that link".
- No latency or production claim implied: **confirmed**; neither word appears.

### The final sentence

> Stealing appears to help most when the pinned receive path has little
> processing headroom, but the two campaigns cannot establish that link.

Is "appears to help most" sufficiently qualified? **As a causal statement, yes.**
"appears" hedges, and the second clause disclaims the link outright. This is a
clear improvement over the v2 ending, which used the three-item negative
parallelism "establishes neither a threshold, a causal saturation effect, nor a
formal interaction".

Is it sufficiently *supported*? **No, and this is the paper's one real gap.**
"help most when" asserts a difference in effect between two operating points.
The matched-load interval `[−0.245, +0.134]` CE contains the saturated point
estimate `−0.1757` CE and the whole saturated interval `[−0.2038, −0.1459]` CE.
The data are therefore equally consistent with "the effect is the same at both
loads and the eight-block campaign could not resolve it". The disclaimer says
the *link* cannot be established; it does not tell the reader that the
*difference itself* is not established. Flagged as MAJOR-1.

## 7. Story and impact review

All twelve steps, classified against the rendered paper:

| # | Step | Where | Classification |
|---|---|---|---|
| 1 | Parallel decryption meets ordered delivery | Abs s1–2; §1 ¶1–2 p1; §2.2–2.3 p3; Fig 1–2 p4 | immediately clear |
| 2 | Receive steering fixes multi-tunnel placement | §1 ¶3 p1; §3.1 p3; Fig 3 p5 | immediately clear |
| 3 | The tested single-tunnel path remains limited | §1 ¶3 p1 (last two sentences); §3.1 ¶3 p3 | immediately clear |
| 4 | Premature polls are the first hypothesis | §1 ¶4 p1; §3.2 ¶1 p3 | immediately clear |
| 5 | Wake changes remove those polls | §1 ¶5 p1–2; §3.2 ¶2 p4; Fig 4a p6; §4.2 p7 | immediately clear |
| 6 | Direct accounting shows they are cheap | §1 ¶6 p2; §3.3 p5; Fig 4b,c p6 | immediately clear |
| 7 | This negative result redirects the work | §1 ¶7 p2 ("That measurement changed the direction of the work"); §3.3 ¶4 p5; §3.5 p6; contribution 2 p2; §7 ¶2 p13 | immediately clear |
| 8 | Longer incomplete-head intervals become the target | §1 ¶7 p2; §3.4 p5–6; Fig 5 p7 | immediately clear |
| 9 | Bounded work stealing is designed | §1 ¶8 p2; §4.3–4.5 p8; Fig 6 p9 | immediately clear |
| 10 | Saturated throughput rises while total CPU falls | §1 ¶9 p2; §5.3 p10; Fig 7 + Table 3 p11; §7 p13 | immediately clear |
| 11 | Matched load shows activation without detected CPU benefit | §1 ¶9 p2; §5.4 p10; Fig 8 p12; Table 3 p11 | immediately clear |
| 12 | Production challenges remain | §4.5 last ¶ p8; §5.6 p11–12; §7 last ¶ p13 | immediately clear |

**Twelve of twelve immediately clear.** No step required rereading, none is
partial, none is missing. This is the strongest single result of the review: the
investigation reads as one continuous argument rather than as a diagnosis
section bolted to an evaluation section.

Importance is carried by evidence, not promotion. There is no superlative
anywhere in the body, no "significantly" used loosely, no unsupported appeal to
impact.

### Are the five claims sold strongly enough?

| Claim | Verdict |
|---|---|
| A non-obvious receive-path stall was uncovered | **Well sold.** §1 ¶1–2, Figure 2, and contribution 1's "The ordering rule is not at fault; the opportunity is the progress lost while the head is incomplete" |
| An initially plausible explanation was experimentally rejected | **Very well sold.** "Frequency was not cost, and that negative result is what redirected the work" is the best sentence in the contribution list |
| A new kernel receive-path mechanism was designed and integrated | **Mildly undersold.** See MINOR-12 |
| Saturated throughput and CPU both improved | **Well sold and correctly confident.** Contribution 4 states it without hedge; "The two primary outcomes move together" in §5.3 |
| The matched-load campaign defines an observed boundary | **Oversold relative to the statistics.** See MAJOR-1 |

**Underselling:** contribution 3 (MINOR-12). **Overselling:** the cross-campaign
boundary (MAJOR-1) and, dependent on it, §5.4's "rather than a failed version of
the saturated test", which is doing rhetorical work the interval does not
support.

## 8. English and human-voice review

The paper reads as written by a person who understands the system and is
explaining it, not as generated prose. Audit register is close to eliminated.

### Marker counts (body text, 8 source files)

| Marker | v3 | v2 | Assessment |
|---|---:|---:|---|
| "does not establish" | **0** | 2 | eliminated |
| "does not prove" | **0** | 0 | absent in both |
| "establishes neither" | **0** | 1 | eliminated |
| "consistent with" | **1** | 10 | excellent restraint |
| "descriptive" | 5 | 16 | see §19 |
| "mechanism" | 36 | — | high but load-bearing; it is the paper's subject noun |
| "evidence" | 4 | — | restrained |
| "headroom" | 2 | 2 | abstract + §5.5, the two places it belongs |
| "boundary" | 4 | 0 | new v3 term; §1, §5.4, §5.5, §7 |
| "we" | 32 | — | ~4 per page; natural for a first-person systems paper |
| "our" | 5 | — | restrained |
| semicolons | 22 | — | ~1 per 360 words; not semicolon-heavy |
| sentences ≥2 colons/semicolons | 6 real | — | none confusing |

Zero instances of `bug to be fixed`, `bounded producer of progress`,
`buys capacity`, `what it is worth` (in the contribution list), `Gate A`,
`Gate B`, `validity gate`, TODO, TBD, or placeholder text.

### Sentence-length regression

| | v2 body | v3 body |
|---|---:|---:|
| Words | 6,314 | 5,815 |
| Sentences | 381 | 347 |
| Mean length | 16.6 w | 16.8 w |
| Sentences > 30 w | 10 | **23** |
| Long sentences per 1,000 w | 1.58 | **3.96** |
| Longest sentence | 49 w | 42 w |

v3 removed the audit vocabulary but **more than doubled the density of >30-word
sentences**. Mean length is unchanged and the worst offender got shorter, so
comprehension does not suffer — I answered all 24 reader questions on one pass —
but against the stated "strong B2/C1, direct" target this is a measurable
regression in one dimension. Flagged as MINOR-5 with four zero-risk rewrites.

### Problematic sentences

**S1 — p2, right column, §1 contribution 2 (42 words, longest in the paper)**

> We implement two wake-side mechanisms, show that they remove the polls they
> target, and then show by direct CPU accounting that the whole measured
> population of such polls is far too cheap to explain the receive-path limit we
> measured on this receiver.

*Problem:* triple-verb chain with "show … and then show"; the payload sits in
the third clause, 28 words from the subject.
*Rewrite:* "We implement two wake-side mechanisms and show that they remove the
polls they target. Direct CPU accounting then shows that the whole measured
population of those polls is far too cheap to explain the receive-path limit we
measured on this receiver."
*Scientific risk:* none. All three scope qualifiers — "whole measured
population", "the receive-path limit we measured", "on this receiver" — are
retained verbatim.

**S2 — p1, right column, §1 ¶3 (41 words)**

> On our testbed the default address-only hash sent eight tunnels between the
> same two hosts to a single queue; adding the UDP ports to the hash gave them
> distinct hash inputs and raised aggregate throughput from about 4.1 to
> 9.0 Gb/s.

*Problem:* a semicolon joining two independent measurement statements; the
reader holds the first clause across 20 words.
*Rewrite:* split at the semicolon into two sentences.
*Scientific risk:* none.

**S3 — p1, right column, §1 ¶4 (40 words)**

> A premature poll is a poll scheduled before the ordered head can advance: a
> packet that is not the head completes, the completion wakes the receive path,
> and the invocation that follows meets the same incomplete head and delivers
> nothing.

*Problem:* a definition followed by a colon and a three-clause causal chain.
This is the paper's most important definition and the hardest sentence on p1.
*Rewrite:* "A premature poll is a poll scheduled before the ordered head can
advance. A packet that is not the head completes and wakes the receive path;
the invocation that follows meets the same incomplete head and delivers
nothing."
*Scientific risk:* none — the definition is preserved word for word.

**S4 — p5, left column, §3.3 ¶1 (38 words)**

> We report CPU cost in core-equivalents (CE): one core-equivalent is the CPU
> time produced by one fully busy core during the measurement window, so 4 CE
> means four continuously busy cores, or the same total spread across more.

*Problem:* the unit definition, its expansion, and two worked readings in one
sentence, at the exact point where the reader first meets the unit.
*Rewrite:* "We report CPU cost in core-equivalents (CE). One core-equivalent is
the CPU time produced by one fully busy core during the measurement window, so
4 CE means four continuously busy cores, or the same total spread across more."
*Scientific risk:* none.

### Sections inspected for register

- **Abstract** — natural, one paragraph, no audit register. Best version so far.
- **Contribution list** — five bullets, bold lead-ins, each ending on a point
  rather than a caveat. Contribution 5's closing "and bounding what we claim" is
  the one mildly self-referential tail; acceptable at one clause.
- **Section transitions** — genuinely good. §3's opening ("in the order in which
  they changed our mind") and §3.5's handoff to §4 do real work.
- **Diagnosis pivot** — §3.3 ¶4 and §3.5 are the clearest prose in the paper.
- **Ownership argument** — §4.4 is precise and correctly bounded ("This argument
  comes from reading the evaluated source … it is not formal verification").
- **Statistical methodology** — §5.1's "Paired design and statistics" explains
  sign-flip tests and blocking in plain terms without a textbook detour. Strong.
- **Saturated result** — §5.3 is clean and confident.
- **Matched-load interpretation** — §5.4 is careful but incomplete (MAJOR-1).
- **Scope** — §5.6 is honest and does not repeat §4.5's trade-offs; it covers
  platform coverage, counter status, the withdrawn latency experiment, and
  future validation. Two of its sentences duplicate §5.1/§5.4 (MINOR-4).
- **Conclusion** — concludes rather than repeats. §7 ¶2's "The mechanisms did
  what they were built to do; they were aimed at the wrong cost" is the single
  best sentence in the paper.

No sentence was found that is marketing-like, artificial, legalistic, or
vague. No over-qualification survives that protects nothing.

## 9. Reader-comprehension test

Answered after one complete read, without consulting any audit document.

| # | Question | Answer found | Where | Class |
|---|---|---|---|---|
| 1 | Two NAPI contexts? | NIC-driver NAPI (drains a hardware RX queue) and WireGuard's per-peer ordered-delivery NAPI | §2.1 p2–3; Fig 1 p4 | immediately clear |
| 2 | Which does receive steering affect? | The driver-side one — it chooses the hardware RX queue "and with it the driver-side NAPI context" | §2.1 p3 | immediately clear |
| 3 | Which runs `wg_steal`? | WireGuard's per-peer ordered-delivery NAPI/softirq context | §2.1 p3; §4.3 p8; Fig 6 box "one WireGuard NAPI CPU" p9 | immediately clear |
| 4 | Device-wide decrypt ring? | Holds pending decrypt jobs for the whole interface, including jobs from different peers | §2.2 p3 | immediately clear |
| 5 | Per-peer ordered queue? | Records the order in which that peer's packets may leave WireGuard | §2.2 p3 | immediately clear |
| 6 | Why can P2 not pass P1? | The single consumer examines only the front entry and stops when it is `UNCRYPTED`; it never reaches P2 | §2.3 p3 | immediately clear |
| 7 | Is that a generic UDP ordering guarantee? | No — "a correctness property of the evaluated WireGuard receive implementation, not a general UDP ordering guarantee" | §2.3 p3 | immediately clear |
| 8 | Premature poll? | A poll scheduled before the ordered head can advance | §1 ¶4 p1; §3.2 p3 | immediately clear |
| 9 | Empty poll? | A measured poll invocation that delivers zero packets — a superset of the premature population | §3.3 p5 | immediately clear |
| 10 | What did `wg_supp` change? | Clears a pending `MISSED` reschedule when the head is still `UNCRYPTED`, then rechecks for a racing completion | §4.2 p7; Table 1 p7 | immediately clear |
| 11 | What did `wg_headwake` change? | Lets the poll publish the packet it waits for; completion wakes NAPI only when that head becomes terminal | §4.2 p7; Table 1 p7 | immediately clear |
| 12 | Why were wake changes insufficient? | They removed the events but those events cost only ~0.02 CE — too cheap to explain the limit | §3.3 p5; §1 ¶6 p2 | immediately clear |
| 13 | What does `wg_steal` do? | On an `UNCRYPTED` head, the current NAPI CPU consumes ring jobs with the normal locked primitive and decrypts them synchronously | §4.3 p8; Fig 6 p9 | immediately clear |
| 14 | Does it directly select the blocked head? | No — "may belong to a different peer and need not be the head that blocked the current poll" | §4.3 p8; Fig 6 caption p9 | immediately clear |
| 15 | What does `wg_steal=4` bound? | At most four *successful ring consumes* in one stealing pass. "Four is not a worker count, a CPU count, or a guaranteed batch size" | §4.5 p8 | immediately clear |
| 16 | Can one complete poll steal more than four? | Yes — the bound is per pass; a poll can start a new pass with a fresh counter | §4.5 p8 | immediately clear |
| 17 | Why are +4.15% and +1.96% both present? | +4.15% is the exploratory sweep that selected the budget; +1.96% is the separate randomized confirmation. Selection inflates the first | §5.2 p10 | immediately clear |
| 18 | Saturated absolute throughput means? | 4.1650 Gb/s `off`, 4.2469 Gb/s `steal4` | §5.3 p10 | immediately clear |
| 19 | What did the saturated confirmation show? | +0.0818 Gb/s (+1.96%, 9/12, p=0.0103) and −0.1757 CE (−3.66%, 12/12, p=0.000488) | §5.3 p10; Fig 7 + Table 3 p11 | immediately clear |
| 20 | What did the matched-load confirmation show? | −0.047 CE (−1.17%), CI95 [−0.245,+0.134], p=0.6562, 3/8 — a non-detection | §5.4 p10; Fig 8 p12; Table 3 p11 | immediately clear |
| 21 | Why is the matched-load result valuable? | "It provides boundary evidence for the demonstrated benefit rather than a failed version of the saturated test" | §5.4 p10 | **clear after rereading** — the stated reason is not fully supported; see MAJOR-1 |
| 22 | Does the paper prove a saturation threshold? | No — "they cannot prove that saturation caused the different estimates"; §7 "rather than a threshold we establish" | §5.5 p11; §7 p13 | immediately clear |
| 23 | Packet or application latency? | No — "The paper therefore reports no user-visible latency result" | §5.6 p11–12; Fig 5 caption p7 | immediately clear |
| 24 | What remains before production use? | Explicit work/time accounting, fairness testing, broader kernel validation, loss-tolerant latency study | §4.5 p8; §5.6 p12; §7 p13 | immediately clear |

**23 immediately clear, 1 clear after rereading, 0 unclear, 0 wrong or
misleading.** Question 21 is the only one whose stated answer is weaker than it
appears, and it is the same issue as MAJOR-1.

## 10. Section-value review

| Section | Verdict | Adds |
|---|---|---|
| §1 Introduction | essential | concept, conflict, pivot, all five contributions, headline result |
| §2 WireGuard Receive Architecture | essential | concepts and vocabulary the rest of the paper depends on |
| §2.1 Two Receive Contexts | essential | the distinction the whole paper turns on |
| §2.2 Shared Decryption and Ordered Delivery | essential | the four structures; the no-reservation property |
| §2.3 Execution-Order Inversion | essential | the mechanism; the correctness-vs-opportunity separation |
| §3 Diagnosing the Bottleneck | essential | the investigation |
| §3.1 Receive Steering | essential | measurement + the scope boundary for the rest of the paper |
| §3.2 First Hypothesis | essential | measurement + the hypothesis under test |
| §3.3 Direct Cost Accounting | essential | the negative result — the paper's intellectual core |
| §3.4 Longer Incomplete-Head Intervals | essential | measurement + the new target |
| §3.5 Design Implication | **useful, mildly compressible** | see below |
| §4 Design and Implementation | essential | mechanism |
| §4.1 Stall Detection and Execution Model | essential | state model; instrumentation status |
| §4.2 Wake-Side Mechanisms | essential | the two protocols and the lost-wakeup argument |
| §4.3 Bounded Work Stealing | essential | the mechanism itself |
| §4.4 Ownership and Order Preservation | essential | the correctness argument — the hardest technical content |
| §4.5 Budget and Design Trade-Offs | essential | bound semantics; four trade-offs; prototype status |
| §5 Evaluation | essential | results |
| §5.1 Setup and Methodology | essential | testbed, treatments, endpoint hierarchy, statistics |
| §5.2 Selecting the Steal Budget | essential | parameter provenance + the +4.15%/+1.96% reconciliation |
| §5.3 Saturated Confirmation | essential | primary result |
| §5.4 Matched-Load Confirmation | essential | boundary result |
| §5.5 Interpreting the Two Operating Points | essential | the only place the two campaigns are compared |
| §5.6 Scope and Remaining Validation | **essential, two sentences compressible** | platform limits, withdrawn latency experiment, future work |
| §6 Related Work | essential, concise | four paragraphs, 4 positioning statements, ~400 words. Correct length |
| §7 Conclusion | essential | concludes; does not repeat |

**Diagnosis and Evaluation now have distinct purposes.** §3 answers "where did
the cost go and what changed our mind"; §5 answers "does the mechanism measurably
help, and where". No diagnostic result is duplicated between them: the steering,
wake-composition, empty-poll-cost, and blocking-interval numbers appear only in
§3; the sweep and the two confirmations appear only in §5. §5.1 refers back to
§3 for the CE definition and for mechanism-study status rather than restating
them. This is the single largest structural improvement over v2.

**Does §3.5 add value or merely announce Design?** It adds value, but thinly. Its
first paragraph restates §3.3 and §3.4's conclusions; its second paragraph does
real work — it derives the design requirement ("change what the blocked receive
context may do, not when it runs") and states the two safety conditions (small
bound, ordered release untouched) that §4 then satisfies. Verdict: **useful, not
filler.** Its first paragraph (5 lines) is the one genuinely compressible
paragraph in the paper. I do **not** recommend removing it — the derivation in
paragraph 2 is the logical hinge between the two halves of the paper, and it
would be worse placed anywhere else.

**Is the Design instrumentation detail proportionate?** Yes. §4.1 ¶2 is six
lines, explains why the counters are cheap, and states their epistemic status.
That is the right amount for a paper that later reports counter values.

**Does the optional 87% comparison improve comprehension?** Yes. Without it a
reader cannot tell whether "matched load" means 10% or 50% below saturation. The
comparison is correctly scoped in its second sentence — both sides use `wg0`
receive bytes, and it explicitly does not compare against the `iperf3` endpoint.
This is exactly the right treatment of a like-for-like caveat. Keep.

**Does Scope repeat Design trade-offs?** No. §4.5 lists mechanism trade-offs
(any-peer work, softirq duration, accounting, fairness); §5.6 lists measurement
and coverage limits (one platform, same instantiation, counter status, withdrawn
latency experiment). The only overlap is "production use requires …", which
appears in both — one sentence each, in registers that suit their sections.

**Is Related Work concise enough?** Yes. Four paragraphs, each ending in a
positioning sentence that says what this paper does differently. The
`mounah2025` paragraph is the most valuable — it names the closest prior work
and states the concrete difference (kthreads/workqueues vs. keeping per-peer
NAPI in softirq).

**Does Conclusion repeat rather than conclude?** It concludes. It restates the
arc in four short paragraphs and ends on four named production steps that appear
nowhere else in that form.

**Paragraphs removable without losing scientific content:** exactly one — §3.5
¶1. Removing it would cost a little narrative smoothing and no science. Not
recommended.

## 11. Contribution-list audit

| # | Contribution | Clarity | Strength | Evidence | Novelty signal | Overclaim risk | Naturalness |
|---|---|---|---|---|---|---|---|
| 1 | Mechanism-level diagnosis | high | high | §2.3, §3 | medium | none | high |
| 2 | Measurement that rules out the first explanation | high | **highest** | §3.2, §3.3 | high | none | high |
| 3 | New receive-path mechanism | high | **medium** | §4.3, §4.4 | medium | none | high |
| 4 | Saturated experimental result | high | high | §5.3, Table 3 | medium | none | high |
| 5 | Operating-boundary evidence | high | medium | §5.4, §5.5 | medium | **see MAJOR-1** | good |

Forbidden-language check across the `itemize` block: `bug to be fixed` 0,
`bounded producer of progress` 0, `buys capacity` 0, `what it is worth` 0,
`consistent with` 0, `does not` 0. **All clear.**

**Contribution 1 distinguishes correct ordering from performance opportunity:**
confirmed, explicitly — "The ordering rule is not at fault; the opportunity is
the progress lost while the head is incomplete."

**Contribution 2 scopes "too cheap" to all three required boundaries:** confirmed
— "the whole measured population of such polls" (measured events), "on this
receiver" (tested receiver), "the receive-path limit we measured" (measured
limit). All three scope words are present in one sentence. This is the
best-scoped claim in the paper.

**Contribution 4 states the simultaneous benefit confidently:** confirmed — "the
mechanism raises throughput by 1.96% while reducing total busy CPU by 3.66%."
No hedge, no qualifier; `while` carries the simultaneity; the bold lead-in
"Saturated experimental result" supplies the regime scope.

**Contribution 5 presents boundary evidence naturally:** mostly. "A matched-load
confirmation shows strong internal mechanism activation with no detected
favorable CPU effect, separating internal mechanism activity from a measured
system-level benefit and bounding what we claim." The separation is well put;
the closing "and bounding what we claim" is a mild self-referential tail. The
substantive concern is MAJOR-1, not the wording.

**Contribution 3 is the weakest of the five** and undersells the work — see
MINOR-12.

## 12. Scientific-mechanism audit

Every item verified against body text, captions, and the conceptual figures.

| # | Required semantics | Verdict | Evidence |
|---|---|---|---|
| 1 | NIC-driver NAPI and WireGuard ordered-delivery NAPI are distinct | **correct** | §2.1 "This is not the NIC driver's NAPI instance"; Fig 1 draws both as separately labelled chamfered boxes |
| 2 | Receive steering acts on the driver-side path | **correct** | §2.1; Fig 1 brace spans the hardware RX queue and the NIC-driver NAPI only |
| 3 | Blocking and stealing concern the per-peer path | **correct** | §2.1 final sentence names all three (inversion, blocking, `wg_steal`) as per-peer |
| 4 | Enqueue schedules work but does not reserve a packet | **correct** | §2.2 "Scheduling a work item on a CPU does not reserve a particular packet for that worker" |
| 5 | Workers consume a shared device-wide ring | **correct** | §2.2; Fig 1 draws ring → workers |
| 6 | Pending work is not worker-owned | **correct** | §2.2 "it consumes whichever shared-ring entry is next" |
| 7 | P2 cannot pass P1 because the consumer examines only the front entry | **correct** | §2.3 ¶2 |
| 8 | Ordered holding is implementation-specific and correct | **correct** | §2.3 ¶3 "not a general UDP ordering guarantee"; "Holding P2 is correct" |
| 9 | `wg_supp` and `wg_headwake` remain distinct | **correct** | §4.2 two separate `\paragraph`s; Table 1 two rows |
| 10 | Wake changes do not perform decrypt work | **correct** | §1 ¶5, §4.2 ¶1, §4.2 last ¶ — stated three times, each in a different register |
| 11 | `wg_steal` uses the same locked consume mechanism as normal workers | **correct** | §4.3 "the same locked primitive used by normal decrypt workers"; §4.4 "the same bottom-half-safe consume operation" |
| 12 | Successful consume transfers exclusive ownership | **correct** | §4.4 ¶1 |
| 13 | Stolen work may belong to another peer | **correct** | §4.3 ¶3; §4.5 trade-off 1; Fig 6 caption |
| 14 | A stolen job need not be the blocked head | **correct** | §4.3 ¶3; Fig 6 caption; Fig 6's ring tokens are identical and unnamed, so no visual implies otherwise |
| 15 | Normal workers continue | **correct** | §4.3 ¶3; Fig 6 both panels show the worker lane connected and labelled "keep running" |
| 16 | Completion uses the normal path | **correct** | §4.3 ¶1 and ¶3; §4.4 ¶3 |
| 17 | Ordered delivery remains unchanged | **correct** | §4.4 "`wg_steal` never removes an entry from the per-peer ordered queue, so it cannot bypass the queue head" |
| 18 | Four means successful consumes per pass | **correct** | §4.5 ¶1 "at most four successful ring consumes"; "Four is not a worker count, a CPU count, or a guaranteed batch size" |
| 19 | Fewer may be available | **correct** | §4.5 ¶1 |
| 20 | Multiple passes may happen in one poll | **correct** | §4.5 ¶2 "One poll may therefore consume more than four jobs in total" |
| 21 | Crypto time is not charged to `work_done` | **correct** | §4.5 ¶2; §4.5 trade-off 3 |
| 22 | Fairness and softirq-duration risks explicit | **correct** | §4.5 trade-offs 2 and 4 |
| 23 | The design remains a prototype | **correct** | §4.5 last ¶; §7 last ¶ |

**No text or visual element implies stronger or different semantics**, with one
small exception: Figure 6 panel (b) draws the release arrow "P1, then P2"
leaving a head cell that is still labelled `UNCRYPTED` (MINOR-6). Every other
element is semantically exact.

Independently checked against `SCIENTIFIC_GUARDRAILS.md`: all 16 required
mechanism-wording items and all 14 prohibited inferences are satisfied by the
rendered article.

## 13. Numerical and statistical audit

All fifty-nine values in the brief's list were located in the rendered PDF text.
Three apparent misses were spacing artifacts in math-mode interval rendering and
resolved on re-query.

| Group | Value | Present | Notes |
|---|---|---|---|
| Steering | 4.08–4.13 Gb/s | ✓ ×2 | §3.1, Fig 3a |
| | 8.99 Gb/s | ✓ ×2 | §3.1, Fig 3a |
| | 97.6% | ✓ ×2 | §3.1, Fig 3b |
| Wake | ~27% | ✓ ×3 | abstract, §1, §3.2 |
| | 13–15% | ✓ ×3 | abstract, §1, §3.2 |
| | 56%, 63%, 66%, 78%, 89% | ✓ all five | §3.2 gives 56→89; Fig 4a plots all five |
| Empty-poll | 1.14–1.36 µs | ✓ | §3.3. Plotted panel range is 1.16–1.36 — see below |
| | 0.0219 CE | ✓ | §3.3, Fig 4c |
| | 0.0231 CE | ✓ | §3.3, Fig 4c |
| Blocking | ~150,000–298,000 | ✓ | §3.4; Fig 5a spans the same range |
| | ~35–94 µs | ✓ | §3.4; Fig 5b spans the same range |
| | ≤1% above 1 ms | ✓ | §3.4 |
| Sweep | +4.15%, −3.20%, +7.60% | ✓ | §5.2 and Table 2 |
| | p=0.0079, p=0.0159 | ✓ | §5.2 |
| Saturated | 4.1650 / 4.2469 Gb/s | ✓ | §5.3 |
| | +0.0818 Gb/s, +1.96% | ✓ | §5.3, Fig 7a, Table 3 |
| | CI95 [+0.0343, +0.1297] | ✓ | §5.3, Table 3 |
| | p=0.0103, 9/12 | ✓ | §5.3, Table 3; Fig 7a shows exactly 3 open markers |
| | −0.1757 CE, −3.66% | ✓ | §5.3, Fig 7b, Table 3 |
| | CI95 [−0.2038, −0.1459] | ✓ | §5.3, Table 3 |
| | p=0.000488, 12/12 | ✓ | Fig 7b shows all 12 below zero |
| | +0.0506 Gb/s/CE, +5.83% | ✓ | §5.3, Table 3 |
| | CI95 [+0.0427, +0.0582], p=0.000488, 12/12 | ✓ | Table 3 |
| Matched | 3.8012–3.8027 Gb/s | ✓ | §5.4, Fig 8a |
| | 0.071%, 0.0316% | ✓ | §5.4, Fig 8a caption |
| | −0.047 CE, −1.17% | ✓ | §5.4, Fig 8b, Table 3 |
| | CI95 [−0.245, +0.134], p=0.6562, 3/8 | ✓ | §5.4, Table 3; Fig 8b shows 3 filled / 5 open |
| Counters | ~743,942 / ~10,021 / ~98.7% / ~2.32 M | ✓ | §5.4 |
| Context | ~0.98–0.99 CE, ~0.81–0.86 CE, ~87% | ✓ | §5.5 |

### Independent arithmetic consistency

| Check | Computed | Reported | Verdict |
|---|---|---|---|
| 4.2469 − 4.1650 | 0.0819 | +0.0818 | consistent within rounding of the two 4-dp means |
| 0.0818 / 4.1650 | 1.964% | +1.96% | correct |
| −0.1757 CE at −3.66% ⇒ `off` total busy | 4.801 CE | — | plausible for 40 threads under this load |
| Efficiency from implied means: 4.2469/(4.8005−0.1757) ÷ 4.1650/4.8005 | +5.84% | +5.83% | correct within rounding |
| (743,942 − 10,021) / 743,942 | 98.65% | 98.7% | correct |
| Empty-poll cost as % of a core | 2.19% and 2.31% | "about 2%" | honest 1-s.f. rounding |
| 3.8 Gb/s ÷ 0.87 ⇒ saturated `off` `wg0` rate | ≈4.37 Gb/s | — | consistent: above the 4.165 Gb/s `iperf3` goodput, as `wg0` byte counters must be. The paper explicitly refuses the cross-endpoint comparison |
| 8.99 ÷ 4.08–4.13 | **2.18–2.20×** | "nearly doubles" (§3.1) | **understates.** See MINOR-3 |

### Status hierarchy

| Requirement | Verdict |
|---|---|
| Budget sweep remains exploratory | **confirmed** — §5.2 "These are exploratory selection results, not a claim of global optimality"; Table 2 caption reads "Exploratory"; §5.1 says the sweep does not replace either confirmation |
| Saturated throughput and CPU remain primary | **confirmed** — §5.1, Table 3 "(co-primary)" on both rows |
| Efficiency remains secondary | **confirmed** — §5.1 "derived … remains secondary"; Table 3 "(secondary)" |
| Matched-load CPU remains primary | **confirmed** — §5.1, Table 3 "(primary)" |
| Matched-load is non-detection, not equivalence | **confirmed in wording** — §5.4, Fig 8 caption. **Incomplete in statistics** — MAJOR-1 |
| Mechanism counters remain descriptive | **confirmed**, five times (§19) |
| Cross-campaign comparison remains interpretive | **confirmed in wording** — §5.5 "consistent with"; "cannot prove that saturation caused the different estimates" |
| No latency endpoint exists | **confirmed** — §5.6; Fig 5 caption |
| No production-safety inference exists | **confirmed** — §4.5, §5.6, §7 |

### The one number that needs attention

Not a wrong number — a missing comparison.

```
saturated CPU effect  −0.1757 CE   CI95 [−0.2038, −0.1459]
matched   CPU effect  −0.0470 CE   CI95 [−0.245,  +0.134 ]
```

`[−0.245, +0.134]` ⊇ `[−0.2038, −0.1459]`. The matched-load interval contains
not only the saturated point estimate but the entire saturated interval. The two
campaigns' CPU results are statistically indistinguishable, and the paper never
says so. See MAJOR-1.

### 1.14–1.36 µs versus the plotted 1.16–1.36 µs

Checked because the brief separates "overall timing evidence" from
"load-comparable plotted range". §3.3 states 1.14–1.36 µs for the timing
evidence and, in the same sentence, that "the panels plot only windows carrying
comparable load, following a rule we fixed in advance". Figure 4b plots
1.16–1.36. **The distinction is correctly drawn and correctly disclosed.** No
issue.

## 14. Figure-by-figure review

Reviewed in rendered order by content. Each standalone PDF was also rendered at
its intended paper width, at 150%, and in grayscale.

All eight figure assets are authored at exactly the paper's measure — 506 pt for
`figure*`, 241 pt for the single-column `figure` — so `width=\textwidth` and
`width=\columnwidth` apply a scale factor of ≈1.0 and every figure's typography
renders at its design size. This is why the figure text is readable at printed
size, and it is a genuine quality decision worth recording.

---

### Figure 1 — Architecture (page 4, full width)

| Field | Value |
|---|---|
| Content | Ingress row NIC → RX queue → NIC-driver NAPI → UDP/WireGuard receive, then a fork into the per-peer ordered-release lane and the shared parallel-work lane |
| Intended takeaway | One packet enters two structures; two NAPI contexts act on it |
| Width | `\textwidth`, 506 × 232 pt, native |
| Text size | Legible at printed size and in grayscale |
| Panel separation | Two tinted lanes with bold titles; unambiguous |
| Caption | 55 words. Takeaway + structure mapping + one qualification. Well judged |
| Placement | Referenced §2.1 p3, appears p4 — one page, correct order |
| Verdict | **excellent** |

Required checks: two NAPI contexts unmistakable ✓ (both drawn as chamfered
boxes, both separately labelled, one explicitly "NIC-driver", one "WireGuard
per-peer ordered-delivery"). Shared ring and ordered queue distinct ✓ (different
lanes, different tints, different shapes — named cells vs. identical tokens).
Receive steering attached to the correct context ✓ (brace spans RX queue +
NIC-driver NAPI only). Worker scheduling does not look like packet reservation ✓
(arrows run ring → workers; the tokens are unnamed and interchangeable). No
text/connector collision ✓. No presentation-slide appearance ✓.

The fork is the figure's best detail: the left arm lands on the queue's **tail**
cell P3, because packets are appended in arrival order, and the right arm lands
at the ring's **left end**, because a ring slot carries no order. That is a
correct and non-obvious distinction rendered visually.

---

### Figure 2 — Execution-order inversion (page 4, full width)

| Field | Value |
|---|---|
| Content | Four lanes on one schematic time axis: arrival, decryption, ordered-delivery poll, delivery |
| Intended takeaway | P2 finishes first; the poll meets an incomplete head and delivers nothing; a later poll delivers in order |
| Width | 506 × 180 pt, native |
| Text size | Legible in grayscale |
| Panel separation | Lane labels at left, one shared axis; clear |
| Caption | 51 words, ends on "Durations are illustrative, not measured" |
| Placement | Referenced §2.3 p3, appears p4 |
| Verdict | **excellent** |

Required checks: P2 completes first ✓ ("P2 CRYPTED first" before "P1 CRYPTED").
First poll stops at incomplete P1 ✓ (dotted connector from the poll box to the
still-running P1 bar, labelled "head still UNCRYPTED"). Zero delivery visible ✓
("0 delivered"). Later delivery remains ordered ✓ ("P1, then P2"). Blocked
interval clear ✓ (the "cannot advance" bar spans exactly P2-complete to
P1-complete, bounded by dashed verticals). P1 not implied to remain in the ring
✓ — **no ring and no worker are drawn at all**, which is the right call.
Scheduling not implied as the sole delay cause ✓ — **two separate poll boxes
with a visible gap**, so the poll is not drawn as sitting blocked.

The two deliberate omissions (no ring, gap between polls) are the figure's
strongest scientific feature: each forecloses a specific misreading.

---

### Figure 3 — Receive steering (page 5, full width) — file `fig04-steering.tex`

| Field | Value |
|---|---|
| Content | (a) two-bar aggregate throughput; (b) ranked per-core softirq occupancy, top 12 |
| Intended takeaway | Port-aware hashing fixes multi-tunnel placement, not the single-tunnel path |
| Width | 506 × 218 pt, native |
| Text size | Legible; annotations placed inline rather than in a legend box |
| Panel separation | Clear; panel (b) has its own axis pair |
| Caption | 71 words. Takeaway, panel mapping, and two qualifications (whisker ≠ CI; rank truncation) |
| Placement | Referenced §3.1 p3, appears p5 |
| Verdict | **good** |

Required checks: observed range not presented as CI ✓ — the caption says
outright "the whisker is an observed range across runs, not a confidence
interval". Hottest point not clipped ✓ — 97.6% sits inside a 0–100 axis.
Rank truncation clear ✓ — stated in the panel title, in the caption, and with
the ≤0.1% floor. Grayscale readable ✓ — circle vs. triangle markers plus inline
text labels; the two bars are the same fill but are distinguished by axis labels
and value annotations. Fixed-flow qualification visible ✓ — caption closes with
"it cannot split one fixed outer five-tuple", and §3.1 ¶3 makes the same point.

Minor: only the default-hash bar carries a whisker; the port-aware bar has none,
and the asymmetry is unexplained (COSMETIC-3).

---

### Figure 4 — Wake response and cost (page 6, full width) — file `fig05-wake-cost.tex`

| Field | Value |
|---|---|
| Content | (a) full-width empty-poll share vs. injected delay; (b) mean duration per empty poll; (c) aggregate empty-poll CPU cost |
| Intended takeaway | The wake changes act on the polls they target, but that work is cheap |
| Width | 506 × 312 pt, native |
| Text size | Legible at printed size |
| Panel separation | Strong hierarchy — (a) full width on top, (b) and (c) side by side beneath |
| Caption | 80 words. Takeaway, three-panel mapping, two qualifications |
| Placement | Referenced §3.2 p4 and §3.3 p5, appears p6, spanning both discussions |
| Verdict | **good** |

Required checks: top-vs-bottom hierarchy clear ✓. All five repetitions visible ✓
(counted in every dose cell of panel a). Panels (b) and (c) distinct ✓ —
different quantities, different scales, different y-labels. **Categorical cost
points not connected as a trend ✓** — panels (b) and (c) draw isolated markers
with cell-mean bars and *no connector* between the 0 µs and 10 µs conditions,
while panel (a), which is a sampled dose response, does connect. That contrast is
correct and deliberate. Sample counts clear ✓ — `n=2` annotated on the two
two-window cells. No methodology box ✓ — the encoding legend is a single compact
header row. `_0613` provenance reflected ✓ — panel (c)'s `off`/10 µs cell reads
0.0231 CE, matching §3.3's aggregate. Descriptive/inferential distinction clear ✓
— "Panel (a) is exploratory; (b) and (c) are descriptive single-window
measurements".

One comprehension speed bump: panel (a)'s `off` series sits near **34%**, while
§3.2's headline stock figure is **about 27%** (from the peer sweep, a different
campaign). Neither the caption nor the body reconciles them, and the ~34%
baseline is never stated in text. The two are two pages apart (text p4, figure
p6), which limits the risk. MINOR-11.

---

### Figure 5 — Incomplete-head blocking (page 7, single column) — file `fig06-blocking.tex`

| Field | Value |
|---|---|
| Content | (a) episodes per 30-s window; (b) mean incomplete-head episode duration; three delays, three repetitions each |
| Intended takeaway | Blocked intervals last tens of microseconds — far longer than an empty poll costs |
| Width | `\columnwidth`, 241 × 300 pt, native |
| Text size | **Verified readable at 100 dpi (approximate printed size)** — axis labels, tick labels, panel titles, and the two-line legend all resolve |
| Panel separation | Adequate gutter between (a)'s axis and (b)'s title |
| Caption | 61 words; ends on "not packet or application latency" |
| Placement | Referenced §3.4 p5, appears p7 |
| Verdict | **good** |

Required checks: single-column version readable at print size ✓ (rendered and
read at 100 dpi). All nine observations visible ✓ — I counted 3 markers per
delay in each panel, 9 per panel, ranges 150k–298k and 35–94 µs, matching §3.4
exactly. Panel gutter sufficient ✓. No latency implication ✓ — the caption
forecloses it explicitly. No awkward blank area caused by the narrow float ✓ —
p7's left column runs to the standard bottom margin.

The median bars are dodged to the right of their marker columns rather than
drawn through them. This avoids overplotting three near-coincident points and is
explained in the legend, but it does read as slightly detached (COSMETIC-6).

---

### Figure 6 — Stock versus bounded stealing (page 9, full width) — file `fig03-stealing.tex`

| Field | Value |
|---|---|
| Content | Two panels holding identical structures, differing only in arrows |
| Intended takeaway | The blocked NAPI CPU consumes at most k ring jobs, decrypts them, and rechecks — nothing else changes |
| Width | 506 × 262 pt, native; tightest crop of the eight (3.4 pt bottom padding) |
| Text size | Legible in grayscale |
| Panel separation | Vertical rule between panels plus a shared footer strip |
| Caption | **84 words — the longest in the paper** |
| Placement | Referenced §4.3 p8, appears p9 |
| Verdict | **good, with one semantic imprecision** |

Required checks: one NAPI CPU visible ✓ (a single box labelled "one WireGuard
NAPI CPU" in both panels). ≤k-per-pass meaning visible ✓ — three ways: the
bracket label "≤ k jobs per pass", the footer "≤ k per pass", and the caption.
**I measured the bracket: it spans exactly four of the eight ring tokens.**
Queue/ring/worker objects representative rather than textual ✓ — the ring is
eight identical unnamed tokens. Normal workers continue ✓ — the dashed worker
lane labelled "keep running" is present and connected to the ring in *both*
panels. Head order preserved ✓ — footer "head order unchanged". Stolen job not
shown as necessarily P1 ✓ — the bracketed tokens are unnamed and the caption
says so. Panels clearly separated ✓. Reader understands the mechanism without
reading the full caption ✓ — the arrow labels ("pulls", "decrypts them in
sequence", "normal completion path", "rechecks the head") carry it.

**The imprecision:** panel (b)'s release arrow "P1, then P2 →" leaves a head
cell still labelled `UNCRYPTED`. Because the paper's central rule is that an
`UNCRYPTED` head blocks delivery, a reader who has internalised that rule will
pause here. The panel is deliberately frozen at the blocked instant so that only
arrows differ between (a) and (b), and "rechecks the head" implies the state
change — but the figure does not show it. MINOR-6.

---

### Figure 7 — Saturated confirmation (page 11, full width)

| Field | Value |
|---|---|
| Content | Per-block paired differences: (a) throughput, (b) total busy CPU |
| Intended takeaway | Both declared co-primary endpoints move favorably and both bands exclude zero |
| Width | 506 × 220 pt, native |
| Text size | Legible |
| Panel separation | Two identically sized panels |
| Caption | 68 words; hands the statistics to Table 3 |
| Placement | Referenced §5.3 p10, appears p11 — **directly above Table 3** |
| Verdict | **excellent — the best figure in the paper** |

Required checks: all 12 block points visible in both panels ✓ (counted). Both
primary outcomes have equal visual weight ✓ — identical panel dimensions,
identical encoding, neither given more space. Mean annotations clear ✓ — "mean
+0.0818" and "mean −0.1757" each placed immediately adjacent to their solid
line. CI bands correct ✓ — (a) ≈[+0.034,+0.130] entirely above zero, (b)
≈[−0.204,−0.146] entirely below zero, both matching Table 3. Zero lines clear ✓
— dashed, distinct from the solid mean line. No overlap ✓ — stems from zero to
each marker keep the twelve points separable. Table 3 remains the detailed
statistical home ✓ — the caption says so and the table sits immediately below.

Favorable/unfavorable encoding survives grayscale: filled vs. open markers, and
panel (a)'s three open markers (blocks 5, 8, 12) are exactly the 3 of 12
unfavorable blocks Table 3 reports.

---

### Figure 8 — Matched-load confirmation (page 12, full width)

| Field | Value |
|---|---|
| Content | (a) all 32 delivered loads by condition; (b) eight paired total-CPU differences |
| Intended takeaway | The mechanism was active but no favorable CPU effect was detected |
| Width | 506 × 220 pt, native |
| Text size | Legible, including the six-digit y-tick labels in panel (a) |
| Panel separation | Unequal widths, deliberate — (b) is given more room as the primary endpoint |
| Caption | 77 words; closes on non-detection ≠ equivalence |
| Placement | Referenced §5.4 p10, appears p12 — **two-page lag**, see §18 |
| Verdict | **good, with a label-placement defect** |

Required checks: all 32 load observations visible ✓ — four conditions × 8, each
with its own marker shape, all inside 3.8012–3.8027 Gb/s. All eight CPU
differences visible ✓. Five unfavorable and three favorable points visible ✓ —
5 open above zero, 3 filled below, matching "three of eight blocks favor
`steal4`". **CI crossing zero unmistakable ✓** — the shaded band spans roughly
−0.245 to +0.134 and the dashed zero line sits inside it; this is obvious at a
glance and survives grayscale. Non-detection not visually presented as
equivalence ✓ — the band is wide, asymmetric, and manifestly not a null band.

**Defect:** the "mean −0.0470" label is placed near the **top edge of the CI
band**, roughly 0.2 CE above the solid mean line it annotates, with no leader.
Figure 7 places both of its mean labels immediately adjacent to their lines; the
inconsistency is visible when the two figures are compared. MINOR-7.

Cosmetic: the (a) and (b) panel titles sit at different heights because (b)
carries a legend row above it (COSMETIC-2).

## 15. Figure-numbering review

Float-file order and rendered order differ, because Diagnosis precedes Design
and the stealing figure is defined in `fig03-*.tex` but introduced in §4.3.

| Rendered | Content | Float file | Section | Referenced | Appears |
|---|---|---|---|---|---|
| Figure 1 | Architecture | `fig01-architecture.tex` | §2.1 | p3 | p4 |
| Figure 2 | Inversion | `fig02-inversion.tex` | §2.3 | p3 | p4 |
| Figure 3 | Steering | **`fig04`**-steering.tex | §3.1 | p3 | p5 |
| Figure 4 | Wake and cost | **`fig05`**-wake-cost.tex | §3.2, §3.3 | p4, p5 | p6 |
| Figure 5 | Blocking | **`fig06`**-blocking.tex | §3.4 | p5 | p7 |
| Figure 6 | Stock vs stealing | **`fig03`**-stealing.tex | §4.3 | p8 | p9 |
| Figure 7 | Saturated | `fig07-saturated.tex` | §5.3 | p10 | p11 |
| Figure 8 | Matched | `fig08-matched.tex` | §5.4 | p10 | p12 |

| Property | Verdict |
|---|---|
| Logical | **yes** — every figure appears in the section that discusses it |
| Ascending | **yes** — 1…8 in reading order with no gaps or repeats |
| Easy to follow | **yes** |
| Correctly referenced | **yes** — all eight verified by content and label |
| Free of stale textual assumptions about figure number | **yes** |

Independently verified: `grep` for literal `Figure N`, `Table N`, and `Fig. N`
across all article sources returns **zero matches**. Every cross-reference is
symbolic (`\ref{fig:...}`), so the file-vs-rendered offset cannot produce a
wrong number. Searching specifically for language of the form "the mechanism in
Figure 3" found nothing — §4.3 says "Figure~\ref{fig:stealing}", which resolves
to Figure 6.

**Classification: maintenance risk only.** Zero reader-visible effect. The risk
is confined to planning and audit documents that refer to figures by file
number; anyone reading an audit beside the PDF must map by content. Not worth a
source change, and renaming the float files now would churn four files for no
reader benefit.

## 16. Caption audit

Independently counted, LaTeX stripped.

| Rendered | Words | Contains | Verdict |
|---|---:|---|---|
| Figure 1 | 55 | takeaway + structure mapping + 1 qualification | proportionate |
| Figure 2 | 51 | takeaway + lane mapping + 1 qualification ("illustrative, not measured") | proportionate |
| Figure 3 | 71 | takeaway + (a)/(b) mapping + 2 qualifications (whisker ≠ CI, rank truncation) | proportionate |
| Figure 4 | 80 | takeaway + (a)/(b)/(c) mapping + 2 qualifications (exploratory vs descriptive, upper bounds) | slightly long, all load-bearing |
| Figure 5 | 61 | takeaway + (a)/(b) mapping + 1 qualification (not latency) | proportionate |
| Figure 6 | 84 | takeaway + (a)/(b) mapping + 3 qualifications | **longest**; see below |
| Figure 7 | 68 | takeaway + (a)/(b) mapping + encoding key + Table 3 pointer | proportionate |
| Figure 8 | 77 | takeaway + (a)/(b) mapping + 1 qualification (non-detection ≠ equivalence) | proportionate |
| **Figure total** | **547** | | **inside the 450–550 target** |
| Table 1 | 8 | — | minimal |
| Table 2 | 14 | status + n | minimal |
| Table 3 | 39 | hierarchy + interval and test types | proportionate |
| **All captions** | **608** | | |

Flag checks:

- **Body-text duplication:** none found. Captions state takeaways and encodings;
  the body states the argument. The only shared numbers are the ones a caption
  needs to be self-contained (3.8012–3.8027, 0.071%, +0.0818, −0.1757).
- **Repeated numbers:** 4 across 547 caption words. Acceptable — each is the
  anchor value of its own panel.
- **Full mechanism restatement:** none. Figure 6's caption describes what the
  panels show, not how `wg_steal` is implemented.
- **Excessive methodology:** none. Figure 4's "durations include probe overhead,
  so they are upper bounds" is a status statement, not a method.
- **Repeated caveats:** the descriptive-counter qualification appears in the
  Figure 4 and Figure 5 captions. Both are needed — different panels, different
  claims.
- **Vague caption openings:** none. Every caption opens on its takeaway, not on
  "This figure shows…".
- **Captions requiring the body first:** none. All eight are self-contained.
- **Gate A / Gate B:** **zero occurrences** across all captions.
- **Stale v2 wording:** none.
- **"descriptive mechanism evidence" used unnecessarily:** the phrase does not
  appear. Figure 5's "descriptive mechanism counters, not packet or application
  latency" is necessary — it is the only latency guard adjacent to a duration
  plot.
- **Captions overclaiming causality or equivalence:** none. Figure 8's caption in
  particular refuses both ("a non-detection at the tested matched load, not
  equivalence or absence of an effect").

**Figure 6 at 84 words** carries three qualifications rather than one: normal
workers keep running; the bound is per pass, not per poll; a stolen job need not
belong to the blocked peer. Each guards a specific misreading that §12 of this
review requires the paper to foreclose, and each corresponds to a semantics item
the mechanism audit checks. Removing any of them would create scientific risk.
**Verdict: acceptable at 84 words; no change recommended.**

## 17. Table review

| | Table 1 (p7) | Table 2 (p10) | Table 3 (p11) |
|---|---|---|---|
| Content | Receive-path treatments | Exploratory budget sweep | Prespecified confirmation contrasts |
| Font | `\small`, matches body | `\small` | `\small` |
| Column alignment | `l X` — knob left, action justified | all right-aligned numerics | `llrrrrl` — labels left, numerics right, p left |
| Signs | n/a | correct (+/− on every cell) | correct on all four rows |
| Units | n/a | % throughout | Gb/s, CE, Gb/s/CE — all stated |
| Intervals | n/a | n/a | **untruncated** — all four printed in full |
| p-values | n/a | n/a | 0.0103, 0.000488, 0.000488, 0.6562 — all correct |
| Favorable counts | n/a | n/a | 9/12, 12/12, 12/12, 3/8 — all correct, all match the figures |
| Primary/secondary hierarchy | n/a | caption says "Exploratory" | **explicit in the Endpoint column**: "(co-primary)", "(co-primary)", "(secondary)", "(primary)" |
| Gate terminology | none | none | none |
| Caption | 8 words | 14 words | 39 words |
| Placement | p7 right column, adjacent to §4.2 | p10 left column, adjacent to §5.2 | p11, immediately under Figure 7 |
| Verdict | **good, but unreferenced** | **good** | **excellent** |

Table 2's bolding of the budget-4 throughput and efficiency cells correctly
marks the selected value without asserting optimality; §5.2 says outright that
this is a selection result.

### Table 3 and the reader hierarchy

The required chain is **saturated figure → confirmation table → matched-load
figure**. In the rendered PDF:

- Figure 7 occupies the top of p11 and its caption ends with "Table 3 carries the
  effect sizes, intervals, and exact p values."
- Table 3 begins immediately beneath it, on the same page.
- Figure 8 follows at the top of p12.

**The hierarchy is preserved and is clear despite float queuing.** Figure 7 and
Table 3 being on one page is the strongest layout outcome in the paper — the
reader sees the per-block evidence and the formal statistics without turning a
page. Table 3's fourth row also carries the matched-load contrast, so the reader
has the complete numeric result *before* reaching Figure 8.

### Reference completeness

- Table 1 (`tab:treatments`): **zero references anywhere in the document.**
  MINOR-1.
- Table 2 (`tab:steal-sweep`): referenced from §5.2 body. ✓
- Table 3 (`tab:confirmation`): referenced **only from Figure 7's caption**,
  never from body prose. MINOR-2.

## 18. Float and page-flow review

Every page inspected at fit-page, 100%, 150%, approximate printed size, and
grayscale, plus a programmatic ink scan.

| Check | Result |
|---|---|
| Stranded headings | none — no heading is the last element in a column |
| Interrupted sentences | none — no full-width float splits a sentence |
| Detached captions | none at page level; every caption is on its figure's page. See COSMETIC-1 for within-float spacing |
| Excessive blank space | **none.** Last ink row is 1077/1210 on eleven pages, 1047 on p11, 1073 on p13. Bottom margin is a uniform 11.0–13.5% |
| Overloaded pages | none. Densest is p2 at 10.28% ink; lightest is p4 at 4.97%, and p4 still fills to the bottom margin |
| Figures before first reference | **none** — all eight appear after their first reference |
| Figures too far from first reference | one — Figure 8 (below) |
| Awkward column breaks | none observed |
| References split badly | no — the bibliography flows p13 left → right column and ends cleanly |
| Conclusion placement | §7 opens p12 right column, completes p13 left column, followed by References. Correct |
| Front-matter balance | good — title, author, supervision, abstract, CCS, keywords, and §1 all fit p1 without crowding |

### The reported matched-load separation

| Question | Finding |
|---|---|
| Exact reference page | **page 10, right column**, §5.4 ¶3: "Three of eight blocks are favorable (Figure 8)." |
| Exact figure page | **page 12**, top, full width |
| Important numbers available in text before the figure? | **Yes, all of them.** §5.4 on p10 gives 3.8012–3.8027 Gb/s, 0.071%, 0.0316%, −0.047 CE, −1.17%, CI95 [−0.245, +0.134], p=0.6562, and 3/8. Table 3 on p11 repeats the primary contrast in full. Nothing in Figure 8 is numerically new |
| Does the delay create real reader confusion? | **No.** §5.4's prose continues onto p11 and §5.5's interpretation is on p11 left column, so the reader turns exactly one page from the end of the discussion to the figure |
| Does a safe layout change exist? | **No.** I tested the alternatives independently: (i) `figure*` in two-column LaTeX can only take a top-of-page or float-page slot, never a column bottom, so p11 bottom is unavailable; (ii) placing Figure 8 at the top of p11 forces Figure 7 to p12 and inverts the required hierarchy; (iii) putting Figures 7 and 8 plus Table 3 on p11 starves the page of text and would push Table 3 off the figure's page, breaking the chain; (iv) converting Figure 8 to single column would require regenerating the asset with stacked panels, compressing the 32-point strip chart |
| Would changing placement damage Figure 7 → Table 3 → Figure 8? | **Yes** — options (ii) and (iii) both break it |

**Classification: acceptable trade-off** (recorded as MINOR-9). The integration
audit's judgment on this point is independently confirmed. I do not recommend a
float change.

## 19. Repeated counter-caveat review

The integration audit (§20 item 3, and the caveat table row "Counters
descriptive, not endpoints") states the qualification survives in **three**
places: §4.1, §5.1, §5.6.

**That count is wrong. I find five in the body text, plus two in captions.**

| # | Location | Page/col | Text | Local purpose | Necessary? |
|---|---|---|---|---|---|
| 1 | §3.4 ¶3 | p5–6 | "The counters are lightweight racy accumulators, so they support ratios and orders of magnitude rather than exact concurrent accounting." | Scopes the 150k–298k / 35–94 µs numbers at the point they are introduced | **yes** — distinct wording, distinct claim, adjacent to its numbers |
| 2 | §4.1 ¶2 | p7 | "…so they do not turn the instrumentation into a synchronization point. They are suitable for describing counts, ratios, and approximate durations, but not for exact concurrent accounting or statistically tested performance results." | Design rationale — why the counters are cheap | **first half yes**, second half duplicates #3 |
| 3 | §5.1 | p9 | "Mechanism counters are lightweight descriptive measurements rather than statistically tested outcomes." | The prespecification declaration, in the outcomes paragraph | **yes** — this is the assigned home |
| 4 | §5.4 ¶4 | p10 | "These counters are not statistically tested performance outcomes or latency measurements." | Guards 743,942 / 10,021 / 2.32 million — the largest and most impressive counter numbers in the paper, inside the results section | **yes** — closest guard to the highest-risk numbers |
| 5 | §5.6 ¶2 | p11 | "Diagnostic counters are lightweight and descriptive. They show internal behavior, not exact concurrent counts or performance endpoints." | Scope-section restatement | **no** — duplicates #3 and #4 almost entirely |
| c1 | Figure 4 caption | p6 | "(b) and (c) are descriptive single-window measurements…" | Panel status | yes |
| c2 | Figure 5 caption | p7 | "These are descriptive mechanism counters, not packet or application latency." | Latency guard on a duration plot | yes |

Answers to the required questions:

- **Are all necessary?** Four of five body instances are locally load-bearing.
  #5 is not: it arrives ~30 rendered lines after #4 and adds nothing #3 and #4
  have not already established.
- **Could two be consolidated?** Yes — #5's first two sentences, and the second
  sentence of #2. Both could be dropped or reduced to a cross-reference.
- **Would removing one expose a misleading interpretation?** Removing #1, #3, or
  #4 would. Removing #5 would not, because §5.4 already guards the numbers and
  §5.1 already declares the status.
- **Is the repetition noticeable enough to harm the prose?** Marginally. A
  front-to-back reader notices at #4 and again at #5, which sit one page apart.
  Five occurrences across 5,815 body words in five registers is not oppressive,
  but §5.6's is the one that reads as a template.

**Classification: MINOR-4** — non-critical repetition, one safely removable
instance, plus a documentation-accuracy correction to the integration audit's
count. I do **not** recommend deleting to hit a numeric target; I recommend
dropping exactly one sentence pair (§5.6 ¶2's first two sentences) if the author
wants the reduction, and leaving the other four alone.

## 20. Visual professionalism review

**v3 now looks like a professional systems paper, not slides inside a paper.**

| Aspect | Assessment |
|---|---|
| Conceptual-figure object design | Restrained. Rounded rectangles, chamfered boxes reserved for NAPI contexts, thin tinted lane panels. No drop shadows, no gradients, no 3-D, no icons, no clip art |
| Plot typography | One sans family throughout, three sizes (panel title, axis label, tick). Matches across all five plot figures |
| Panel spacing | Consistent; the (a)/(b)/(c) hierarchy in Figure 4 is the only asymmetric layout and it is justified by content |
| Caption density | 547 figure-caption words for 8 figures, mean 68. Proportionate |
| Colour restraint | Four hues total across the whole paper — blue (per-peer/ordered), amber (shared/ring), teal (treatment), purple (fourth condition). Semantically consistent: amber always means shared parallel work, blue always means the ordered path |
| Grayscale encoding | **Every figure survives grayscale.** Verified by rendering all eight in `-gray`. Series are separated by marker *shape* (circle/triangle/square/diamond) and fill (filled/open), never by hue alone. Inline text labels back up every series |
| Consistency across figures | High. Same legend idiom, same zero-line convention (dashed), same mean-line convention (solid), same CI convention (shaded band) in Figures 7 and 8 |
| Annotation style | Inline callouts near the data ("one core at 97.6%", "eight cores at 14.9–38.5%", "mean +0.0818") rather than legend boxes. This is the single biggest improvement over v2 |
| Line weight | Consistent; connectors are thinner than data lines; no hairlines that would drop out at print size |
| Boxes | No methodology boxes, no boxed legends, no framed annotations. Figure 4's encoding key is a plain header row |
| Visual hierarchy | Clear in all eight |
| Balance between prose and figures | 8 figures + 3 tables over 13 pages. Ink coverage 4.97%–10.28% per page with no outlier |

Flag checks: presentation-like ✗, over-designed ✗, AI-generated ✗,
mechanically symmetrical ✗ (Figure 4's 1+2 panel layout and Figure 8's unequal
panel widths are both content-driven), too colourful ✗, too text-heavy ✗,
under-explained ✗, visually unfinished ✗ — with two small exceptions already
recorded: Figure 8's detached mean label (MINOR-7) and the uniform ~34 pt of
trailing whitespace in the five generated figure bounding boxes (COSMETIC-1).

Zero raster objects across the whole document, and figure text is in the PDF
text layer and searchable. At 150% and at printed size, every glyph in every
figure is crisp.

## 21. Comparison with v2

v2 built independently from `e1fbd33` by `git archive` into a scratch directory.
15 pages, same document class, same fonts.

| Axis | v2 | v3 | Verdict |
|---|---|---|---|
| **Title** | "Diagnosing WireGuard Receive-Path Bottlenecks: From Receive Steering to Bounded Work Stealing" — descriptive, "From X to Y", names no conflict | Names the conflict, then the mechanism | **much better** |
| **Impact** | Result appears on p1 but buried in a three-paragraph abstract | Conflict in abstract sentence 1; absolute means and both endpoints by p2 left column | **better** |
| **Narrative** | Diagnosis interleaved with Evaluation (§4.2–4.4 are diagnostic subsections *inside* Evaluation) | Dedicated §3 Diagnosis with its own arc, then §5 Evaluation for confirmations only | **much better — the central structural fix** |
| **Comprehension** | "Gate A"/"Gate B" used 10 times as primary vocabulary; undecodable without the plan | **Zero Gate terminology**; regimes named "saturated" and "matched-load" | **much better** |
| **English accessibility** | "does not establish" ×2, "does not prove" ×2, "establishes neither" ×1, "not inferential" ×1, "consistent with" ×10, "descriptive" ×16, "endpoint" ×19, "validity gate" ×2 | 0, 0, 0, 0, 1, 5, 7, 0 | **much better** |
| **Abstract** | 200 words, 3 paragraphs, ends "establishes neither a threshold, a causal saturation effect, nor a formal interaction" | 188 words, 1 paragraph, ends "but the two campaigns cannot establish that link" | **better** |
| **Section value** | Evaluation carried diagnosis, methodology, protocol language, and results | Every section has one job | **much better** |
| **Figure usefulness** | Same evidence, but panels denser and legends boxed | Inline annotation, explicit takeaway in every caption | **better** |
| **Panel separation** | Weaker | Tinted lanes, vertical rules, consistent gutters | **better** |
| **Professional appearance** | Acceptable | Restrained palette, consistent typography, grayscale-safe throughout | **better** |
| **Caption concision** | Longer, more methodology in-caption | 547 words for 8 figures, takeaway-first | **better** |
| **Scientific transparency** | Heavy caveat load, delivered as audit register | Same caveats, better placed and more readable; **one comparison now missing** (MAJOR-1) | **mixed — better in form, one gap in substance** |
| **Length** | 15 pages, 8,792 PDF words, 6,314 body words | 13 pages, 7,713 PDF words, 5,815 body words | shorter with no science lost |

### What v3 made worse

1. **Long-sentence density more than doubled** — 1.58 → 3.96 sentences over 30
   words per 1,000 body words. v3 fixed the vocabulary but not the syntax.
   (MINOR-5)
2. **The cross-campaign boundary claim lost a qualifier it needed.** v2's ending
   listed the three things it did not establish; v3's ending is far more readable
   but no longer tells the reader the two campaigns' CPU estimates are
   statistically indistinguishable. Readability was bought with one unit of
   transparency. (MAJOR-1)
3. **Counter-descriptiveness repetition is well down from v2's five
   near-identical restatements but still at five in the body** — improved, not
   solved, and the integration audit believes it is at three. (MINOR-4)

### Classification

**Major improvement.**

The structural fix — extracting Diagnosis into its own section with its own
narrative arc — converts a report of experiments into an investigation with a
plot. The elimination of Gate terminology and the near-elimination of audit
register make the paper readable by someone outside the project. Two pages and
1,000 words came out with no scientific content lost. The one substantive
regression (MAJOR-1) is a single missing clause, not a structural problem, and
the sentence-length regression is a stylistic drift that four splits would
reverse.

## 22. Issue table

### BLOCKER — 0

None. No scientific error, no wrong number, no broken mechanism semantics, no
missing evidence, no unreadable essential figure, no incorrect front matter, no
unreproducible build, no materially misleading claim.

### MAJOR — 1

---

**MAJOR-1 — The cross-campaign boundary claim omits the one statistic that most
limits it**

| Field | Value |
|---|---|
| **Severity** | MAJOR (missing necessary qualification; claim stronger than the evidence supports) |
| **Page / column** | p1 left col (abstract s10); p2 right col (contribution 5); p10 right col (§5.4 ¶3); p11 left col (§5.5 ¶3); p13 left col (§7 ¶4) |
| **Section / figure** | §5.4, §5.5, abstract, contribution 5, §7 |

**Exact problem.** The saturated CPU effect is −0.1757 CE with CI95
[−0.2038, −0.1459]. The matched-load CPU effect is −0.047 CE with CI95
[−0.245, +0.134]. **The matched-load interval contains not only the saturated
point estimate but the entire saturated interval.** The two campaigns' CPU
results are therefore statistically indistinguishable, and the matched-load
non-detection is equally consistent with "the effect is the same at both loads
and eight blocks could not resolve it". The paper builds a named contribution
("Operating-boundary evidence"), an abstract closing sentence ("Stealing appears
to help most when the pinned receive path has little processing headroom"), a
§5.4 assertion ("It provides boundary evidence for the demonstrated benefit
rather than a failed version of the saturated test"), a §5.5 interpretation, and
a §7 paragraph on the contrast between the two campaigns — without ever stating
this overlap.

**Why it matters.** The paper's existing hedges disclaim *causality*: "the two
campaigns cannot establish that link", "cannot prove that saturation caused the
different estimates", "rather than a threshold we establish". None of them
disclaims the *difference itself*. A reader is invited to accept that the effect
is smaller at matched load, which the data do not show. This is the one place
where an external reviewer will push back, and §5.4's "rather than a failed
version of the saturated test" is the sentence that will draw the push-back,
because that is precisely what an underpowered non-detection cannot rule out.
Every number in the paper is correct; only this comparison is unstated.

**Recommended correction.** Add one sentence to §5.4, immediately after "so this
is a non-detection rather than equivalence", along the lines of:

> The interval also contains the saturated campaign's CPU effect, so these eight
> blocks do not resolve whether the effect differs between the two loads.

Optionally soften §5.4's next sentence from "It provides boundary evidence for
the demonstrated benefit" to "It marks the operating point at which we stopped
detecting the benefit". No change is needed to the abstract, the contribution
list, §5.5, or §7 once §5.4 carries the fact, because all four already disclaim
the causal link and would then be qualified by a stated premise.

**Scientific risk of the correction.** None. The added sentence is arithmetic on
two intervals the paper already prints in Table 3. It removes an unsupported
implication and adds no new claim. It strengthens contribution 5 by making the
boundary explicitly an *observational* boundary — which is what §5.5 and §7
already call it.

---

### MINOR — 12

| ID | Severity | Page / col | Section / float | Problem | Why it matters | Correction | Risk of correction |
|---|---|---|---|---|---|---|---|
| **MINOR-1** | MINOR | p7 right col | Table 1 (`tab:treatments`) | **Zero `\ref` to this table anywhere in the document.** Verified by grep across all sources | An orphan float. The table also straddles two subsections — it lists `wg_supp`/`wg_headwake` (§4.2) and `wg_steal` (§4.3) — so a reader arriving at it has no pointer telling them which text it serves | Add `(Table~\ref{tab:treatments})` in §4.2 ¶1 or in §5.1's *Treatments* paragraph | none |
| **MINOR-2** | MINOR | p11 | Table 3 (`tab:confirmation`) | Referenced **only** from Figure 7's caption; never from body prose | The paper's principal statistical table is never pointed at from the running text. The Figure 7 → Table 3 chain works, but §5.3's prose gives all four rows in sentences without ever saying "Table 3" | Add "Table~\ref{tab:confirmation} collects the prespecified contrasts." at the end of §5.3 | none |
| **MINOR-3** | MINOR | p3 right col | §3.1 ¶3 | "it nearly doubles what that case achieves" — but 4.08–4.13 → 8.99 Gb/s is **2.18–2.20×**, i.e. more than doubling | The prose understates the paper's own measurement. Harmless in direction, but it is the one place where a reader who divides gets a different answer from the text, in a paper that is otherwise exact | "more than doubles what that case achieves" | none — the replacement is what 4.08–4.13 → 8.99 shows |
| **MINOR-4** | MINOR | p5–6, p7, p9, p10, p11 | §3.4, §4.1, §5.1, §5.4, §5.6 | Counter-descriptiveness qualification appears **five** times in body text (integration audit records three). §5.6 ¶2's first two sentences duplicate §5.1 and §5.4 | Noticeable at the fourth and fifth occurrences, which sit one page apart. Also a documentation-accuracy error: the release checklist propagates the count of three | Drop §5.6 ¶2's first two sentences only, or reduce them to a cross-reference. Leave §3.4, §4.1, §5.1, §5.4 untouched. Correct the count in the integration audit | none — §5.1 declares the status and §5.4 guards the numbers |
| **MINOR-5** | MINOR | throughout | all body sections | 23 sentences exceed 30 words (3.96 per 1,000 body words) versus v2's 10 (1.58 per 1,000) — a 2.5× increase against the stated B2/C1 target | Comprehension does not fail, but the paper is harder to read aloud than it needs to be, and the four worst sentences sit in high-traffic positions (p1 ×2, p2 contribution list, p5 unit definition) | Apply the four splits given in §8 (S1–S4) | none — all four preserve every scope qualifier verbatim |
| **MINOR-6** | MINOR | p9 | Figure 6 panel (b) | The release arrow "P1, then P2 →" leaves a head cell still labelled `UNCRYPTED` | The paper's central rule is that an `UNCRYPTED` head blocks delivery; the figure appears to show release from one. The panel is frozen at the blocked instant so only arrows differ between (a) and (b), and "rechecks the head" implies the state change — but the figure does not show it | On regeneration: relabel panel (b)'s P1 cell, or mark the release arrow "after the pass completes P1". Until then the caption disambiguates | none, but requires regenerating a figure asset — **defer** |
| **MINOR-7** | MINOR | p12 | Figure 8 panel (b) | The "mean −0.0470" label sits near the **top edge of the CI band**, ~0.2 CE above the solid mean line, with no leader | Figure 7 places both mean labels adjacent to their lines; the inconsistency is visible on comparison, and a reader may briefly read the label as annotating the band's upper bound | On regeneration: move the label beside the mean line, matching Figure 7 | none, but requires regenerating a figure asset — **defer** |
| **MINOR-8** | MINOR | all 13 pages | front matter | **No page numbers.** Verified by extracting the bottom 62 pt of every page — all empty | A 13-page document that supervisors will read, annotate, and discuss by page. Every internal audit already cites page numbers the PDF does not print | `\settopmatter{printacmref=false, printfolios=true}` in `main.tex` | none — folios do not alter content. Would need a page-count recheck after the change |
| **MINOR-9** | MINOR (accepted) | ref p10 right col, figure p12 | Figure 8 | Two-page separation between first reference and appearance | Investigated in full in §18 | **No change recommended.** All of the figure's numbers are in §5.4's prose on p10 and in Table 3 on p11; every alternative placement either breaks the Figure 7 → Table 3 → Figure 8 hierarchy or requires regenerating the asset as single-column | n/a |
| **MINOR-10** | MINOR | p1 left col | abstract, sentence 4 | "two wake-side mechanisms cut **their** share from about 27% to 13–15%" — "their" refers to premature polls, but the measurement is of *empty* polls, a superset the paper distinguishes carefully in §3.3 | The abstract is looser than the body about the paper's own key distinction, and it overstates how many of the removed polls were premature | "cut the share of polls that delivered nothing from about 27% to 13–15%" | none — this is §3.2's own wording |
| **MINOR-11** | MINOR | text p4 left col, figure p6 | §3.2 ¶2 and Figure 4a | Body gives the stock share as "about 27%" (peer sweep); Figure 4a's `off` series sits near **34%** (injected-delay campaign). The ~34% baseline is never stated in text and the caption does not say the panel is a different campaign | A reader checking the figure against the text finds two different numbers for what looks like the same quantity in the same condition. Mitigated by the two-page separation | Add "in the injected-delay campaign" to Figure 4's panel-(a) clause, or name the ~34% baseline in §3.2 | none — the two campaigns are already distinct in the source data |
| **MINOR-12** | MINOR | p2 right col | §1 contribution 3 | "New receive-path mechanism" describes *what* was built but not that it required an ownership-and-ordering argument for exclusive ring consumption under the existing lock — the hardest technical content in the paper (§4.4) | Undersells the contribution. §1 ¶8 does say "a new receive-path mechanism rather than a parameter adjustment", but the bullet itself stops at the design | Extend the bullet: "…without bypassing the existing ordered completion path, with an ownership and ordering argument for exclusive ring consumption." | none — §4.4 already makes exactly that claim and already bounds it ("not formal verification") |

### COSMETIC — 7

| ID | Page | Item | Note |
|---|---|---|---|
| **COSMETIC-1** | p5, 6, 7, 11, 12 | Trailing whitespace in generated figure bounding boxes | Measured: `v3_steering` 34.5 pt, `v3_wake_cost` 34.1 pt, `v3_blocking` 28.3 pt, `v3_saturated` 34.5 pt, `v3_matched` 34.5 pt below the last ink, against 3.8–13.9 pt above it. The three conceptual figures are tightly cropped (3.4–15.8 pt). ~0.5 in of dead space between five plots and their captions. Uniform, so it reads as a deliberate gutter; fix is `bbox_inches='tight'` at regeneration. **Not recommended for this release** — it would break the byte-identical figure rebuild the integration audit relies on |
| **COSMETIC-2** | p12 | Figure 8 panel titles on different baselines | "(a) Delivered load…" and "(b) Paired steal4 − off…" are vertically offset because (b) carries a legend row above it |
| **COSMETIC-3** | p5 | Figure 3 panel (a) whisker asymmetry | Only the default-hash bar carries an observed-range whisker; the port-aware bar has none, unexplained |
| **COSMETIC-4** | n/a | Superseded figure assets remain in the tree | `figures/conceptual/v2_*.pdf`, `c1`–`c4`, `figures/generated/v2_*.pdf`, `gate_a_paired.pdf`, `gate_b_matched.pdf` and others are present but not referenced by the v3 build. Not reader-visible; retained deliberately for the v2 rollback path |
| **COSMETIC-5** | p1, p12 | Overfull hboxes | 3.24 pt and 1.55 pt in the auto-generated CCS concepts block (`main.tex:83`, protected front matter, present in v2 too); 2.32 pt in Related Work (`06-related.tex:15`). All well below the ~5 pt visibility threshold |
| **COSMETIC-6** | p7 | Figure 5 median bars dodged right of their marker columns | Avoids overplotting three near-coincident points; explained in the legend, but reads slightly detached from the data |
| **COSMETIC-7** | p9 | Figure 6 "pulls" arrow points down into the ring | A "pull" conventionally points toward the puller. Here the arrow points at the object being acted on, consistent with "reaches the head" and "rechecks the head" in the same figure, so the internal convention is self-consistent |

## 23. Release recommendation

Against the brief's release criteria:

| Criterion | Status |
|---|---|
| No BLOCKER remains | ✅ 0 blockers |
| No unresolved MAJOR scientific or comprehension issue | ❌ **MAJOR-1 open** |
| Title and abstract work | ✅ |
| One coherent story | ✅ all 12 steps immediately clear |
| Mechanism semantics correct | ✅ 23 of 23 verified |
| Every number correct | ✅ 59 of 59 located, all arithmetic consistent |
| Figures readable and professional | ✅ all 8 readable at printed size and in grayscale |
| Captions proportionate | ✅ 547 words, inside 450–550 |
| Matched-load boundary clear | ⚠️ clear in wording, incompletely supported — MAJOR-1 |
| Build reproducible | ✅ reproduces the integration build exactly |
| No placeholder or stale v2 content | ✅ zero Gate terminology, zero TODO/TBD/placeholder |

**Eleven of twelve criteria pass.** The single failing criterion is closed by one
added sentence.

## 24. Required corrections

**Required before release (1):**

1. **MAJOR-1** — add one sentence to §5.4 stating that the matched-load interval
   also contains the saturated CPU effect, so the eight blocks do not resolve
   whether the effect differs between loads. Optionally soften §5.4's "provides
   boundary evidence for the demonstrated benefit". No other section needs to
   change.

**Recommended, low cost, zero risk (5):**

2. MINOR-1 — add a `\ref` to Table 1.
3. MINOR-2 — add a `\ref` to Table 3 in §5.3.
4. MINOR-3 — "nearly doubles" → "more than doubles" in §3.1.
5. MINOR-10 — abstract sentence 4: "cut the share of polls that delivered nothing".
6. MINOR-12 — extend contribution 3 with the ownership-and-ordering argument.

**Optional (5):**

7. MINOR-4 — drop §5.6 ¶2's first two sentences; correct the integration audit's count from three to five.
8. MINOR-5 — apply the four sentence splits S1–S4 from §8.
9. MINOR-8 — enable `printfolios` and recheck the page count.
10. MINOR-11 — name the injected-delay campaign in Figure 4's caption.
11. COSMETIC-2/3 — Figure 8 title alignment and Figure 3 whisker note, at the next figure regeneration.

**Deferred (asset regeneration; not recommended for this release):**

- MINOR-6 — Figure 6 panel (b) `UNCRYPTED` head under the release arrow.
- MINOR-7 — Figure 8 mean-label placement.
- COSMETIC-1 — figure bounding-box trailing whitespace.

**Not recommended:**

- Any float placement change for Figure 8 (MINOR-9). No safe option exists that
  preserves the Figure 7 → Table 3 → Figure 8 hierarchy.
- Any title change.
- Any further caveat deletion beyond the single §5.6 sentence pair.

---

*Independent Final Reviewer, v3. Read-only with respect to the article: no
`.tex`, figure, plotting script, table, bibliography, raw datum, analyzer
output, experimental implementation, or `report/` file was modified. The v2
comparison PDF was produced with `git archive` into a scratch directory, so no
existing branch or worktree was touched. The only file added by this pass is
this document.*
