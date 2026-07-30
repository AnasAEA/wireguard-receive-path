# V3 Section-Value Matrix — Agent 2

**Base.** `origin/paper/v2-release-candidate` = `e1fbd33e898bc6ca538fd19febccd9cdceab896e`.
**Branch.** `paper/v3-comprehension-review`.
**Companion.** `docs/paper/V3_READER_COMPREHENSION_REVIEW.md`.
**Authority.** Analysis only. No paper file was modified.

## Retention rule applied

A section stays only if it adds at least one of: a new concept, a new mechanism,
a new experiment, a new result, a new interpretation, a necessary limitation, or
a necessary comparison with prior work. "Traditional paper structure" is not a
justification on its own.

## Protected content — never recommended for deletion

Per the review brief, and honoured throughout this matrix:

- endpoint hierarchy (the prespecification itself, not the phrase)
- confidence intervals
- validity gates
- experiment scope
- important negative results
- the mechanism correctness argument
- threats to validity

Where a protected item appears below under CONDENSE or MOVE, the recommendation
is about *where it is said* and *how many times*, never about removing it.

## Verdict summary

| Verdict | Count | Sections |
|---|---|---|
| KEEP | 8 | Abstract, Contributions, 2.3, 2.4, 3.4, 3.5, 4.7, 4.10 |
| REWRITE | 6 | Introduction, 2.1, 3.3, 4.1, 4.8, 4.9 |
| CONDENSE | 6 | 3.2, 3.6, 3.7, 4.2, 4.6, Related Work, Conclusion |
| MOVE | 1 | 2.5 |
| MERGE | 4 | 2.2→2.1, 2.6→2.1, 3.1+3.2, 4.3+4.4 |
| REMOVE | 0 sections, 4 paragraphs | see §"Paragraph-value audit" |

No whole section is recommended for removal. Every current section passes the
retention rule. The problems are placement, sequence, and repetition.

---

# 1. Section-by-section matrix

---

## Abstract

| Field | Assessment |
|---|---|
| **Verdict** | **KEEP** (rewrite opening and closing sentences) |
| **Unique value** | The only place the whole arc appears at once: inversion → wake negative → `wg_steal` → two campaign outcomes. |
| **Duplicated content** | Every number reappears in the introduction. That is normal for an abstract and is not counted against it. |
| **Reader prerequisite** | None assumed; but 13 technical terms are used unglossed (NAPI, softirq, device ring, ordered head, per-peer ordered queue, premature poll, empty poll, core-equivalent, paired blocks, saturated, matched load, co-primary, stealing pass). |
| **Current difficulty** | High for the declared reader. "The wake mechanisms" has no antecedent — `wg_supp` and `wg_headwake` are never named. "The longer incomplete-head interval" is a comparative with no second term. |
| **Recommended destination** | Stays. |
| **Max recommended length** | 190 words (currently 200). |
| **Scientific risk of changing it** | Low–medium. The final sentence carries three denials; compressing to one requires the scientific reviewer's sign-off. The other changes are wording only. |

---

## 1 Introduction

| Field | Assessment |
|---|---|
| **Verdict** | **REWRITE** (structure is right; density is wrong) |
| **Unique value** | ¶2's P1/P2 example is the best teaching in the paper. ¶3's "steering does not fix one tunnel" is essential framing. ¶4's negative result is the paper's intellectual spine. |
| **Duplicated content** | All seven headline numbers appear here and again in §2.4/§2.5 and again in §4.2–§4.5 and again in the conclusion. |
| **Reader prerequisite** | Assumes NAPI, softirq, five-tuple, core-equivalent, and "ordered head" — none defined until §2. |
| **Current difficulty** | Medium. The prose is clear; the term load is not. ¶5 delivers five numbers and four denials in one paragraph. Contribution bullet 4 uses "endpoint hierarchies", a term that appears exactly once in the paper and is never defined. |
| **Recommended destination** | Stays. Cut to four of the seven headline numbers: +1.96%/−3.66%, −1.17% CI, 0.02 CE, 27%→13–15%. Drop 98.7% and 2.32 M (they belong to §4.8) and the 35–94 µs range (belongs to §4.5). |
| **Max recommended length** | 600 words (currently 665) including bullets. |
| **Scientific risk** | Low. Removing numbers from the introduction removes no claim; every one survives in Evaluation. |

### Contributions (bullet list inside the Introduction)

| Field | Assessment |
|---|---|
| **Verdict** | **KEEP** (fix bullet 4's wording) |
| **Unique value** | The only enumerated statement of scope. Bullet 2 ("separates premature polling from longer incomplete-head waiting and measures the cost of each") is the single most accurate one-line description of the paper. |
| **Duplicated content** | Restates ¶2–¶5 in list form — acceptable and conventional. |
| **Reader prerequisite** | Bullet 4's "distinct endpoint hierarchies" assumes a term never defined. |
| **Current difficulty** | Low except bullet 4. |
| **Recommended destination** | Stays inside the Introduction. Does not need its own section. |
| **Max recommended length** | 110 words. |
| **Scientific risk** | None. |

---

## 2.1 WireGuard Receive Processing

| Field | Assessment |
|---|---|
| **Verdict** | **REWRITE and MERGE with 2.2 and 2.6** |
| **Unique value** | The NAPI definition, the two-structure model, the UNCRYPTED/CRYPTED/DEAD state machine. All necessary. |
| **Duplicated content** | §3.1 restates the entire subsection at implementation level, 222 words, adding only the workqueue reference and acquire semantics. |
| **Reader prerequisite** | None — this is the entry point. |
| **Current difficulty** | **Medium–high, and it contains the paper's most damaging omission**: it never says that WireGuard registers its own NAPI instance per peer. Figure 1a shows two NAPIs; the prose describes one. §2.2 then says "the tunnel's RX/NAPI poll" as though it were the NAPI already introduced. |
| **Recommended destination** | Becomes new §2.1 "Receive path and the two NAPIs", absorbing §2.2 (ordered delivery) and §2.6 (core-equivalents). |
| **Max recommended length** | 340 words for the merged subsection (currently 191 + 131 + 103 = 425). |
| **Scientific risk** | Low. The two-NAPI sentence is a factual addition that must be verified against the source by the technical reviewer, but it is asserted by the paper's own Figure 1a. |

---

## 2.2 Parallel Decryption and Ordered Delivery

| Field | Assessment |
|---|---|
| **Verdict** | **MERGE into 2.1** |
| **Unique value** | The arrival-order/completion-order distinction, and the ordered-head state rules. Both essential. |
| **Duplicated content** | The state rules (CRYPTED proceeds, DEAD drained, UNCRYPTED stops) appear here, again in §3.1, and again in Figure 1's caption. |
| **Reader prerequisite** | §2.1's two structures. |
| **Current difficulty** | Medium. The closing sentence is circular: "A completed follower cannot pass an incomplete head because doing so would violate the delivery order maintained by this WireGuard receive path." The reader's actual question — *why* does WireGuard maintain arrival order? — is never answered anywhere in the paper. |
| **Recommended destination** | Merged into §2.1. As a separate 131-word subsection with its own heading it fragments one idea across two headings. |
| **Max recommended length** | 110 words inside merged §2.1. |
| **Scientific risk** | Low for merging. **Medium for the circularity**: if a real reason exists for per-peer ordering, adding it is a content change and needs technical sign-off. |

---

## 2.3 Execution-Order Inversion

| Field | Assessment |
|---|---|
| **Verdict** | **KEEP** |
| **Unique value** | Names the phenomenon the whole paper is about, and anchors it to Figure 1b. |
| **Duplicated content** | Substantial. The P1/P2 walk-through appears in the introduction ¶2, here, and in Figure 1's caption on the same rendered page. The "we do not decompose the interval" caveat appears here *and* in Figure 1's caption, twelve centimetres apart on page 3. |
| **Reader prerequisite** | §2.1, §2.2. |
| **Current difficulty** | Low — this is the clearest subsection in the paper. |
| **Recommended destination** | Stays, becomes new §2.2. **This is the correct single home for the decomposition caveat**; the other four statements of it (intro, Fig 1 caption, §2.5, conclusion) should point here or be dropped. |
| **Max recommended length** | 120 words (currently 129). |
| **Scientific risk** | None. |

---

## 2.4 Receive Steering and the Single-Tunnel Bottleneck

| Field | Assessment |
|---|---|
| **Verdict** | **KEEP the framing, CONDENSE the numbers** |
| **Unique value** | Explains *why* the reader should not expect steering to solve this — the outer-flow hash acts on the tunnel's own header, not on the traffic inside. This is genuinely non-obvious and is the paper's best-earned background point. |
| **Duplicated content** | Reports §4.2's results in full (4.1 Gb/s, 9.0 Gb/s, eight cores). The same result appears a third time in Figure 4's caption and a fourth time in Related Work's "NAPI and receive steering" paragraph. |
| **Reader prerequisite** | Flow hashing; "outer five-tuple", which was used in the introduction one page earlier without definition. |
| **Current difficulty** | Low–medium. |
| **Recommended destination** | Stays as new §2.3. Keep the mechanism explanation and the qualitative outcome ("concentrated on one core / spread across roughly eight"); move the exact figures to §4.2, which currently has nothing left to reveal. |
| **Max recommended length** | 150 words (currently 190). |
| **Scientific risk** | None — the numbers move, they do not disappear. |

---

## 2.5 From Premature Wakes to Pending Decrypt Work

| Field | Assessment |
|---|---|
| **Verdict** | **MOVE — this is a results section wearing a background heading** |
| **Unique value** | High. The reasoning chain — premature polls are the visible symptom, wake changes remove them, the whole population is cheap, therefore look at the longer interval — is the paper's central intellectual move and must be made before the Design section. |
| **Duplicated content** | Extensive. It states the results of §4.3 (27%→13–15%, dose response), §4.4 (0.02 CE) and §4.5 (35–94 µs) in advance. Figure 2's in-figure text states all three a second time on the same page; Figure 2's caption states them a third time. §4.3, §4.4 and §4.5 then state them a fourth time. |
| **Reader prerequisite** | Core-equivalents — used here at line 132 and not defined until §2.6, one subsection later on the same page. |
| **Current difficulty** | Medium. The content is clear; the placement makes §4.3–§4.5 feel redundant when the reader reaches them. |
| **Recommended destination** | **Promote to its own short Section 3, "Why the obvious fix is not enough", placed between Background and Design.** Background then contains only what the reader needs before the paper's own work starts, which is what a background section is for. Keep the *shape* of each finding; move the numbers to §5. |
| **Max recommended length** | 320 words as a standalone section (currently 231 + Figure 2's 58-word caption). |
| **Scientific risk** | Low. Nothing is deleted; a heading is added and three number sets move forward into the evaluation that produced them. The negative result — protected content — is strengthened, not weakened, by having a section of its own. |

---

## 2.6 Measuring Receive-Side CPU

| Field | Assessment |
|---|---|
| **Verdict** | **MERGE into 2.1 — and it is currently in the worst possible place** |
| **Unique value** | Defines the paper's primary unit. Essential. |
| **Duplicated content** | **Defined twice.** §4.1's "Metrics" paragraph repeats it almost word for word five pages later ("We report core-equivalents (CE): 1 CE means one CPU core was busy continuously over the measurement window. Total busy CE sums busy time across all CPUs; softirq CE is reported separately as descriptive context."). |
| **Reader prerequisite** | None. |
| **Current difficulty** | Low in itself. **High in placement**: CE is used eight times before this definition — twice in the abstract, three times in the introduction, once in §2.4, once in §2.5, once in Figure 2 — and this subsection is the *last* in Background. |
| **Recommended destination** | Move the definition into new §2.1, before any numeric use. Delete the duplicate from §4.1. |
| **Max recommended length** | 60 words as a paragraph inside §2.1 (currently 103 as a standalone subsection plus ~55 duplicated in §4.1). |
| **Scientific risk** | None. |

---

## 3.1 Receive-Path Execution Model

| Field | Assessment |
|---|---|
| **Verdict** | **MERGE with 3.2; REMOVE its closing paragraph** |
| **Unique value** | Three genuinely new facts not in §2: the ring is fed by WireGuard's cryptographic workqueue; the ring may contain packets from *any* peer on the device; the poll removes entries only after an acquire load observes a terminal state. |
| **Duplicated content** | Paragraphs 1 and 2 restate §2.1 and §2.2 at length. Paragraph 3 announces itself as a restatement — "This is the execution-order inversion of Section 2.3, seen from the implementation side" — and is the longest sentence in the paper at 48 words. |
| **Reader prerequisite** | §2.1–§2.3. |
| **Current difficulty** | Medium, mostly because the reader is re-reading. |
| **Recommended destination** | Merge with §3.2 into "Execution model and stall detection". Keep the three new facts; delete the restatement paragraph entirely. |
| **Max recommended length** | 130 words for the retained content (currently 222). |
| **Scientific risk** | None — nothing removed is unique. |

---

## 3.2 Detecting an Ordered-Head Stall

| Field | Assessment |
|---|---|
| **Verdict** | **CONDENSE and MERGE with 3.1** |
| **Unique value** | The empty-queue / UNCRYPTED-head distinction, which the §4.5 classifier depends on. Necessary. |
| **Duplicated content** | Paragraph 2 is an instrumentation inventory — "Separate arrays store the episode count, cumulative and maximum duration, and four duration buckets… Additional counters classify the head state against the NAPI MISSED bit and record work-stealing pulls, unblocking passes, and zero-pull dry runs." "Unblocking passes" and "zero-pull dry runs" appear nowhere else in the paper. |
| **Reader prerequisite** | Uses the MISSED bit one page before §3.3 explains it. |
| **Current difficulty** | High for paragraph 2 — it is artifact bookkeeping in a design section. |
| **Recommended destination** | Keep paragraph 1 (the distinction). Reduce paragraph 2 to one sentence naming only the counters that produce results in §4.5 and §4.8, and state the racy/descriptive caveat once (protected content, retained — see §4.1's consolidation home). |
| **Max recommended length** | 90 words (currently 146). |
| **Scientific risk** | Low. The "racy, descriptive, not an inferential endpoint" caveat is protected and must survive; the recommendation is that it survive in **one** place rather than five. |

---

## 3.3 Wake-Side Mechanisms

| Field | Assessment |
|---|---|
| **Verdict** | **REWRITE** |
| **Unique value** | The only specification of `wg_supp` and `wg_headwake`. Necessary — they are two of the paper's three mechanisms and the source of its main negative result. |
| **Duplicated content** | Table 1 restates both mechanisms in one line each, more clearly than the prose. The composition paragraph partly restates both paragraphs. |
| **Reader prerequisite** | **NAPI's MISSED rescheduling protocol — never explained.** This subsection is written for someone who already knows it. |
| **Current difficulty** | **The highest in the paper.** This is where first-read question 7 ("What did `wg_supp` change?") failed outright. Three consecutive sentences of mechanism with no plain-language anchor; "two-sided protocol against lost wakeups", "store-release state publication", "gating race" in two sentences. |
| **Recommended destination** | Stays. Add two sentences explaining the MISSED flag *before* either mechanism. Rewrite both paragraphs per D7 and D8 in the companion document. Add the one sentence that is actually missing: why the race is safe ("whichever side loses the race, one of them sees the other's write"). |
| **Max recommended length** | 300 words (currently 296) — this subsection should get *longer* in explanation and shorter in jargon, net flat. |
| **Scientific risk** | Medium. The barrier and release/acquire details are correctness-relevant. Recommendation: keep every ordering primitive named, but move the formal statement to §3.5 where the rest of the ordering argument lives, and leave §3.3 with the plain account. Requires technical sign-off. |

---

## 3.4 Bounded Receive-Side Work Stealing

| Field | Assessment |
|---|---|
| **Verdict** | **KEEP** |
| **Unique value** | The paper's headline mechanism. Every sentence earns its place. |
| **Duplicated content** | One: the closing sentence — "Thus work stealing changes which context executes decryption, not the order in which packets become visible above WireGuard" — is **identical** to the last sentence of Figure 3's caption, which floats onto the *previous* page. |
| **Reader prerequisite** | §3.1's execution model; the fact that the ring is device-wide (currently stated in §3.1 and re-explained here). |
| **Current difficulty** | Low. This is the best-written subsection in the Design section. |
| **Recommended destination** | Stays. **Move Figure 3 to float after this text rather than before it** — currently the full mechanism diagram appears on page 5 and the mechanism is specified on page 6. |
| **Max recommended length** | 250 words (currently 256). |
| **Scientific risk** | None. |

---

## 3.5 Ownership and Ordering Preservation

| Field | Assessment |
|---|---|
| **Verdict** | **KEEP** |
| **Unique value** | The correctness argument — protected content. Exclusive consume, release/acquire pairing, and the explicit statement that `wg_steal` never removes an entry from the ordered queue. Without this the mechanism is not credible. |
| **Duplicated content** | The final paragraph's safety disclaimer overlaps §3.7 and §4.10's "Safety and fairness" paragraph — three statements of "absence of an observed failure is not proof of production safety". |
| **Reader prerequisite** | Acquire/release semantics, used from §3.1 without gloss. One clause would fix this. |
| **Current difficulty** | Medium. "Source-level safety argument" appears once in the paper and is never defined; it means "an argument from reading the code". |
| **Recommended destination** | Stays. Keep the full correctness argument. Keep one of the three production-safety disclaimers here or in §4.10, not both plus §3.7. |
| **Max recommended length** | 210 words (currently 230). |
| **Scientific risk** | **High if the mechanism argument is touched.** This is protected content and the recommendation is wording only: replace "source-level safety argument" with a plain phrase and drop the duplicate disclaimer. No technical claim should move. |

---

## 3.6 Selecting and Bounding the Steal Budget

| Field | Assessment |
|---|---|
| **Verdict** | **CONDENSE** |
| **Unique value** | Two facts that genuinely need saying: *k* bounds one pass rather than one poll, and stolen decrypt time is not charged to NAPI's `work_done`. The second is a real limitation and belongs to protected content. |
| **Duplicated content** | The *k*-semantics clarification is stated **three times** in three places the reader sees within two pages: Figure 3's in-figure note ("k counts jobs. It is not a CPU count, a thread count, or a guaranteed batch size"), Figure 3's caption ("k bounds one pass, not one poll; fewer than k may be available"), and here at length ("Four denotes neither decryption workers nor CPUs, and it is not guaranteed that four jobs are available"). |
| **Reader prerequisite** | §3.4. |
| **Current difficulty** | Medium, and self-inflicted: paragraph 1 says a pass consumes at most four jobs, then paragraph 2 says a poll can steal more than four. The second half rewrites the reader's understanding of the first. Stating the poll-level behaviour first would fix it. |
| **Recommended destination** | Stays. State the bound once, at pass and poll level together, in one paragraph. Keep the `work_done` limitation. |
| **Max recommended length** | 110 words (currently 174). |
| **Scientific risk** | Low. The `work_done` accounting limitation is protected and must be kept verbatim in substance. |

---

## 3.7 Implementation Limitations

| Field | Assessment |
|---|---|
| **Verdict** | **CONDENSE — and remove the cross-regime interpretation from it** |
| **Unique value** | Three concrete limitations of the mechanism itself: device-wide steal is not peer-local; stolen crypto is invisible to NAPI accounting; longer bottom-half execution affects fairness and scheduler latency. All protected content, all necessary. |
| **Duplicated content** | The opening three sentences state the cross-regime interpretation — "The uncapped campaign detected a payoff from that trade; the matched-load campaign did not. That split suggests the trade repays itself where the RX/softirq path is already close to its processing limit, but the comparison is descriptive rather than causal." This is the paper's most delicate claim, stated in the Design section **before either campaign has been introduced**, and it is the third of six statements of it. |
| **Reader prerequisite** | None for the limitations. For the cross-regime sentences: two campaigns the reader has not yet met. |
| **Current difficulty** | Medium. The limitations themselves are clear; the interpretive opening is not, because there is no evidence in the reader's hands yet. |
| **Recommended destination** | Stays. Delete the cross-regime opening (its home is §4.9). Keep all three limitations and the research-prototype paragraph. |
| **Max recommended length** | 120 words (currently 158). |
| **Scientific risk** | Low. Removing an interpretation from a section where it is unsupported *strengthens* the paper; the claim survives in full at §4.9. |

---

## 4.1 Experimental Setup and Methodology

| Field | Assessment |
|---|---|
| **Verdict** | **REWRITE and resequence** |
| **Unique value** | Testbed, treatments, endpoints, prespecification, paired-block design, statistical methods, validity gating. All main-paper essential; all protected content. |
| **Duplicated content** | The core-equivalent definition duplicates §2.6 nearly verbatim. |
| **Reader prerequisite** | Assumes the reader can absorb apparatus before knowing which comparisons matter. |
| **Current difficulty** | Medium–high, and it is the largest subsection in the paper at 485 words. Contains four undefined or dangling items: "the earlier timer-based trigger" (a mechanism that appears nowhere else in the paper), "raw-result identity", "the five-file implementation overlay", and "the analyzer's fixed seed" (this last one is worth keeping — it is genuinely reproducibility-relevant). |
| **Recommended destination** | Stays as §5.1. Resequence per §6.3 of the companion document: what we ran → what we compared → what we measured → why two campaigns → how we compared (plain, then formal) → what could invalidate a run. Move the validity-check enumeration to an artifact appendix; keep the *fact* of gating in the main text. |
| **Max recommended length** | 340 words (currently 485). |
| **Scientific risk** | **Medium — the highest in this matrix.** Validity gates and prespecification are protected. Nothing here may be deleted; the enumeration may only move to an appendix, and only with the reproducibility consequence stated (a replicator reads the appendix; a reader cannot use the list). Every statistical method name stays. This subsection should be reviewed jointly with the scientific reviewer. |

---

## 4.2 Receive Steering and the Single-Tunnel Bottleneck

| Field | Assessment |
|---|---|
| **Verdict** | **CONDENSE — and add one missing sentence** |
| **Unique value** | The exact figures (4.08–4.13 Gb/s, 97.6% softirq on the hottest CPU, 8.99 Gb/s across eight cores) and the 0.990–0.994 CE softirq measurement. |
| **Duplicated content** | §2.4 already gave the reader the result and the interpretation. Figure 4's caption gives both again. Related Work gives the interpretation a fourth time. |
| **Reader prerequisite** | §2.4. |
| **Current difficulty** | Low. |
| **Recommended destination** | Stays as §5.2. Once §2.4's numbers move here, this becomes the single home for the steering result. **Add the sentence the paper is missing**: the hottest core saturates at about 4.1 Gb/s here and the single tunnel saturates at about 4.2 Gb/s in §4.7 — the same core hitting the same limit. The paper has both numbers and never connects them, and that connection is the clearest possible support for its central framing. |
| **Max recommended length** | 180 words (currently 163, plus the numbers arriving from §2.4). |
| **Scientific risk** | Low. The added sentence is a comparison of two figures already in the paper; it should be checked by the scientific reviewer before being stated as a like-for-like comparison, since the two measurements come from different campaigns. |

---

## 4.3 Wake-Side Mechanism Validation

| Field | Assessment |
|---|---|
| **Verdict** | **MERGE with 4.4** |
| **Unique value** | The per-peer breakdown (27.0/27.3/26.8/27.5% → 14.8/13.8/13.1/14.4%), the dose-response design, and the honest observation that the reduction does *not* grow with peer count. |
| **Duplicated content** | §2.5 gave the headline; Figure 2's in-figure text and caption gave it twice more; Figure 5's caption restates the dose-response finding. |
| **Reader prerequisite** | The wake mechanisms (§3.3) and a definition of "wasted poll" that the paper never provides distinctly from "premature poll" and "empty poll". |
| **Current difficulty** | Medium — the three poll names collide here, since this subsection uses "wasted" throughout while §2.5 used "premature" and §4.4 uses "empty". |
| **Recommended destination** | Merge with §4.4 into one subsection, "Wake mechanisms and what they cost". "Do the changes remove the polls?" and "Are those polls expensive?" are two halves of one argument, and the answer to the second is what makes the first matter. Currently a full-width figure sits between them and both end with the same caveat. |
| **Max recommended length** | 320 words for the merged subsection (currently 189 + 182 = 371). |
| **Scientific risk** | Low. The negative result is protected content and is *clarified* by the merge, not weakened — the merged subsection states the mechanism worked and the target was wrong, in that order, once. |

---

## 4.4 Why Premature Polls Are Too Cheap

| Field | Assessment |
|---|---|
| **Verdict** | **MERGE with 4.3** |
| **Unique value** | The measurement that carries the paper's most important negative result: 483,116 wasted polls, 656.7 ms total, 0.0219 CE. Protected content. |
| **Duplicated content** | Its closing sentence is near-identical to Figure 5's closing caption sentence, **on the same rendered page**: "This scale is consistent with the absence of a clear throughput or aggregate-CPU payoff… but does not prove the wake changes redundant." |
| **Reader prerequisite** | kretprobe (used without gloss), "cold windows" and "prespecified per-cell provenance" (both undefined). |
| **Current difficulty** | Medium. The result is stated clearly; the provenance sentence ("The lower endpoint comes from a non-cold, lower-volume window retained only for per-poll timing") defends a choice the reader did not question, in the middle of the result. |
| **Recommended destination** | Merged into §4.3. Move the window-provenance sentence to Figure 5's caption or the artifact appendix — but it must survive somewhere, since it is the reason two different numbers appear for the same quantity. |
| **Max recommended length** | see merged §4.3. |
| **Scientific risk** | Low, provided the negative result and the upper-bound qualification on kretprobe overhead both survive verbatim in substance. Both are protected. |

---

## 4.5 Characterizing Ordered-Head Blocking

| Field | Assessment |
|---|---|
| **Verdict** | **KEEP** (light condense) |
| **Unique value** | 150k–298k episodes per window, 35–94 µs means, the 16–128 µs bucket, and the finding that the millisecond tail belongs to the empty-queue class rather than the UNCRYPTED-head class. That last detail appears only here and is genuinely informative. |
| **Duplicated content** | §2.5 gave the range; Figure 2's in-figure text gave it again; Figure 6's caption gives it a fourth time. The "these are not packet or application latency" caveat appears here, in Figure 6's in-figure note, and in Figure 6's caption — three times within one page. |
| **Reader prerequisite** | §3.2's classifier. "Spread-guaranteed rerun" is used twice in the paper and never explained. |
| **Current difficulty** | Medium, entirely because of "spread-guaranteed rerun". |
| **Recommended destination** | Stays as §5.4. Explain what the rerun guaranteed. State the not-latency caveat once. |
| **Max recommended length** | 120 words (currently 127). |
| **Scientific risk** | Low. The not-latency caveat is protected — keep it, once. |

---

## 4.6 Selecting the Steal Budget

| Field | Assessment |
|---|---|
| **Verdict** | **CONDENSE — and close one gap** |
| **Unique value** | The exploratory sweep, the Bonferroni threshold, and the honest statement that selection is separate from confirmation. The 9.50 s → 0.44 s blocked wall-time reduction from the feasibility experiment appears only here. |
| **Duplicated content** | Table 2 carries the sweep; the prose restates budget four's three numbers from it. |
| **Reader prerequisite** | Permutation tests; "252 allocations" assumes the reader recognises C(10,5). |
| **Current difficulty** | Medium. **The unclosed gap**: the sweep reports +4.15% throughput for budget four; §4.7 reports +1.96% for the same treatment. The paper explains the *status* difference ("the sweep neither proves global optimality nor supplies the final effect estimate") but never the *magnitude* difference. A reader carries 4.15% forward and is confused one page later. |
| **Recommended destination** | Stays as §5.5. Add one clause explaining why the two estimates differ (unpaired, n=5, 20-s windows versus paired, 12 blocks, 30-s windows). Explain "252 allocations" in four words or drop the number. |
| **Max recommended length** | 150 words (currently 171). |
| **Scientific risk** | Low. The added clause states a methodological fact already implicit in the paper. The exploratory/confirmatory separation is protected and must not be softened. |

---

## 4.7 Saturated Paired Confirmation

| Field | Assessment |
|---|---|
| **Verdict** | **KEEP — and add the absolute baseline** |
| **Unique value** | The paper's primary positive result. Both co-primary endpoints, effect sizes, intervals, block counts, exact p values, plus the secondary efficiency endpoint and the Holm-adjusted composition family. Protected content throughout. |
| **Duplicated content** | Table 3 and Figure 7 both carry the same numbers, which is appropriate. Figure 7's caption duplicates §4.10's replication caveat **verbatim**. |
| **Reader prerequisite** | §4.1's statistical vocabulary. "Gate A" is used here for the first time and is never defined. "Resolution floor" appears once in the paper, here, and is never defined. |
| **Current difficulty** | Low–medium. |
| **Recommended destination** | Stays as §5.6. Three changes: state the absolute throughput (≈4.17 → ≈4.25 Gb/s), replace "resolution floor" with "the smallest p value 12 paired blocks can produce", and retire "Gate A" in favour of "the saturated campaign". |
| **Max recommended length** | 230 words (currently 226). |
| **Scientific risk** | **Medium.** The absolute throughput must be taken from the harness output, not derived by dividing the percentage. If the harness does not report it directly, this addition needs the scientific reviewer to supply the figure. Everything else here is protected and stays as-is. |

---

## 4.8 Matched-Load CPU Confirmation

| Field | Assessment |
|---|---|
| **Verdict** | **REWRITE** |
| **Unique value** | The paper's primary negative result — protected content — plus the descriptive mechanism counters (743,942 → 10,021 episodes; 2.32 M jobs pulled) that show the mechanism was active while its effect was undetectable. That combination is the most interesting thing in the Evaluation. |
| **Duplicated content** | The non-detection caveat appears in Figure 8's in-figure note, Figure 8's caption, this subsection's ¶2, again in §4.9, and again in the abstract, introduction, and conclusion. |
| **Reader prerequisite** | "Matched load" is never explained as a *design choice* — the reader is told the cap was calibrated but never why holding load fixed is the right way to isolate CPU. |
| **Current difficulty** | Medium–high. ¶2 is a validity-gate manifest ("1,280 unique block/position/CPU tuples, exactly 32 raw `iperf3` JSON files, no Sockperf file, and no relevant dmesg record") sitting between the setup and the result. Sockperf is referenced here and introduced two pages later in §4.10. |
| **Recommended destination** | Stays as §5.7. Open with why matched load exists. State the result. **Add "about 91% of what the same tunnel reaches uncapped"** — the single most useful sentence the paper could add for question 14. Compress the artifact manifest to one sentence and move the counts to an appendix. State the non-detection caveat once. |
| **Max recommended length** | 250 words (currently 266). |
| **Scientific risk** | **Medium.** The validity-gate evidence is protected. The recommendation moves the *enumeration*, never the *fact* that gates were declared, checked, and passed; the reproducibility consequence is that a replicator must find the tuple counts in the appendix, which is where they will look. The non-detection framing must not be softened toward equivalence. |

---

## 4.9 Cross-Regime Interpretation

| Field | Assessment |
|---|---|
| **Verdict** | **REWRITE — and make it the single home for this claim** |
| **Unique value** | The paper's only interpretation of its two results together. Necessary; the paper would be incoherent without it. |
| **Duplicated content** | The claim is made six times across the paper (abstract, intro ¶5, §3.7, here, §4.10 Replication, conclusion) and the "not a threshold / not causal / not an interaction" denial accompanies it every time. §4.10's "Replication and dependence" paragraph closes with "The cross-regime comparison is descriptive rather than a pooled or factorial interaction test", which is this subsection's own conclusion restated one page later. |
| **Reader prerequisite** | Both campaigns; and the absolute throughput figures, which the paper never provides. |
| **Current difficulty** | **High relative to its length.** 123 words containing one 14-word claim and roughly 60 words of denial. "Service ceiling" is a fifth name for the concept the paper elsewhere calls processing limit, throughput ceiling, uncapped ceiling, and headroom. |
| **Recommended destination** | Stays as §5.8, and becomes the **only** place the cross-regime claim and its denials appear. Rewrite per 7.10 of the companion document: state the reading, say plainly that the authors believe it, give the one reason it cannot be tested, name what is not claimed. Remove the duplicate from §4.10 Replication. |
| **Max recommended length** | 160 words (currently 123 — this subsection should get slightly *longer*, because it should carry the absolute numbers and the confounder list that other sections currently carry for it). |
| **Scientific risk** | **The highest in the paper.** Every denial here is load-bearing and none may be dropped; the recommendation is that each be stated once, here, rather than six times across seven sections. This subsection must be reviewed jointly with the scientific reviewer before any wording changes. |

---

## 4.10 Limitations and Threats to Validity

| Field | Assessment |
|---|---|
| **Verdict** | **KEEP** (remove one duplicated paragraph-half) |
| **Unique value** | Protected content in full. External validity; replication dependence; instrumentation limits; the withdrawn latency study; safety and fairness. The Latency paragraph in particular is exemplary — it explains exactly why the closed-loop Sockperf data was withdrawn and states plainly that no latency claim is made. |
| **Duplicated content** | Two items. (1) "Gate A and Gate B ran on the same CloudLab instantiation after controlled resets. They are paired confirmations, not independent fresh-node replications." is **verbatim** in Figure 7's caption. (2) "The cross-regime comparison is descriptive rather than a pooled or factorial interaction test" restates §4.9's own conclusion. |
| **Reader prerequisite** | Sockperf, introduced here but referenced in §4.8 two pages earlier. |
| **Current difficulty** | Medium. The Instrumentation paragraph's closing clause — "only off and steal4 have comparable classifier semantics because the wake treatments also change episode formation" — buries a genuinely important point about what can and cannot be compared. |
| **Recommended destination** | Stays as §5.9. Keep all five paragraphs. Delete the duplicated replication sentence from Figure 7's caption (not from here). Delete the cross-regime restatement, which §4.9 owns. Rewrite the classifier-semantics clause per D19 in the companion document. |
| **Max recommended length** | 250 words (currently 257). |
| **Scientific risk** | **High if content is touched.** This is the densest concentration of protected content in the paper. The only recommendations are: remove one sentence that another section owns, and expand one clause for clarity. Nothing else. |

---

## 5 Related Work

| Field | Assessment |
|---|---|
| **Verdict** | **CONDENSE** |
| **Unique value** | Three of the four paragraphs earn their place. The `padata` comparison is the sharpest — it names a kernel framework that solves exactly this problem, states that WireGuard does not use it, and explains what WireGuard does instead. The Mounah et al. comparison is essential and correctly positioned: same phenomenon, different intervention (kthreads/workqueues versus keeping NAPI in softirq). The Cilk paragraph correctly disowns the borrowed name. |
| **Duplicated content** | The "NAPI and receive steering" paragraph restates §2.4 and §4.2 for the fourth time: "Under our tested outer-flow hashing, one tunnel's fixed five-tuple mapped to a single queue rather than being split across cores." |
| **Reader prerequisite** | XDP, `padata`, Cilk, Noise — all cited and glossed adequately. |
| **Current difficulty** | Low. This section is well written. |
| **Recommended destination** | Stays as §6. Cut the steering paragraph roughly in half — keep the citations and the positioning sentence, drop the restatement of the paper's own result. |
| **Max recommended length** | 350 words (currently 423). |
| **Scientific risk** | Low. Necessary comparison with prior work is protected; all four comparisons stay, one gets shorter. |

---

## 6 Conclusion

| Field | Assessment |
|---|---|
| **Verdict** | **CONDENSE** |
| **Unique value** | The forward-looking paragraph — explicit CPU-time accounting, per-peer fairness, cross-NIC/CPU/kernel validation, an open-loop latency study — is the only place the paper says what should happen next. That belongs here. |
| **Duplicated content** | Paragraphs 1–3 restate the abstract almost beat for beat: inversion, wake negative, 0.02 CE, 35–94 µs, `wg_steal`, 1.96%/3.66%, −1.17%, 98.7%, and the full three-part cross-regime denial. |
| **Reader prerequisite** | None. |
| **Current difficulty** | Low. |
| **Recommended destination** | Stays as §7. Compress paragraphs 1–3; point the cross-regime denial at §5.8 rather than restating all three parts. Keep the future-work paragraph intact. |
| **Max recommended length** | 220 words (currently 269). |
| **Scientific risk** | Low, provided the negative result and the prototype status both survive. Both are protected and both should stay in the conclusion. |

---

# 2. Paragraph-value audit

Within the major sections, paragraphs that repeat, restate a caption or table,
announce the next subsection, carry artifact-level detail, mix unrelated ideas,
or add no reader value.

## Recommended: DELETE (4 paragraphs)

| Location | Paragraph | Why | Risk |
|---|---|---|---|
| `04-contributions.tex:34-39` | §3.1 ¶3, "This is the execution-order inversion of Section 2.3, seen from the implementation side…" | Announces itself as a restatement. 48-word sentence. Fourth statement of the same content. | None |
| `04-contributions.tex:186-189` | §3.7 ¶1, first three sentences (the cross-regime interpretation) | The paper's most delicate claim, stated before either campaign is described. Third of six statements. §4.9 owns it. | None — claim survives in full at §4.9 |
| `05-evaluation.tex:385-387` | §4.10 Replication, final sentence, "The cross-regime comparison is descriptive rather than a pooled or factorial interaction test." | Restates §4.9's own conclusion one page later. | Low — §4.9 must retain it |
| Figure 7 caption, final sentence | "Gate A and Gate B ran on the same CloudLab instantiation after controlled resets, so these are paired confirmations, not independent fresh-node replications." | Verbatim duplicate of §4.10 Replication. Keep the body version, drop the caption version. | None |

## Recommended: SHORTEN

| Location | Paragraph | Why |
|---|---|---|
| `03-background-motivations.tex:98-107` | §2.4 ¶1 | Carries §4.2's exact figures. Keep the mechanism, move the numbers. |
| `03-background-motivations.tex:121-134` | §2.5 ¶1–¶2 | Carries §4.3's and §4.4's results. Keep the reasoning shape, move the numbers. |
| `04-contributions.tex:51-59` | §3.2 ¶2 | Instrumentation inventory. Two counter names ("unblocking passes", "zero-pull dry runs") appear nowhere else in the paper. |
| `04-contributions.tex:162-179` | §3.6 ¶1–¶3 | Three statements of the *k* bound across two pages, plus a self-correcting sequence. |
| `05-evaluation.tex:311-317` | §4.8 ¶2 | Artifact manifest in the main text. |
| `05-evaluation.tex:169-172` | §4.4 ¶2, final sentence | Window-provenance defence inside a result paragraph. |
| Figure captions 1, 3, 5 | 127 w, 122 w, 131 w | Each is a second copy of its section. Target 60–70 words each. |

## Recommended: MERGE

| Locations | Into | Why |
|---|---|---|
| §2.1 + §2.2 + §2.6 | New §2.1 "Receive path and the two NAPIs" | One idea currently fragmented across three headings, with the unit definition stranded last. |
| §3.1 + §3.2 | "Execution model and stall detection" | §3.1's surviving content is three facts; §3.2's is one distinction. Neither justifies a heading alone. |
| §4.3 + §4.4 | "Wake mechanisms and what they cost" | Two halves of one argument, currently separated by a full-width figure, both closing on the same caveat. |

## Recommended: MOVE to appendix / artifact documentation

Each with its reproducibility consequence, per the brief.

| Detail | Consequence of moving |
|---|---|
| "1,280 unique block/position/CPU tuples" (§4.8) | A replicator verifying artifact completeness needs it and will find it in the appendix. A reader cannot use it at all. |
| "exactly 32 raw `iperf3` JSON files, no Sockperf file, no relevant dmesg record" (§4.8) | Same. Retain one main-text sentence asserting completeness. |
| "knob readbacks, module version, raw-result identity, per-core snapshots, and new kernel-warning lines" (§4.1) | The *fact* of gating stays in the main text; the list is for a replicator. |
| "the five-file implementation overlay" (§4.1) | The file count carries no reproducibility weight; the per-run source version does and stays. |
| "unblocking passes", "zero-pull dry runs" (§3.2) | No result depends on them. Zero consequence. |
| "the earlier timer-based trigger" (§4.1) | Currently unusable by anyone, since the mechanism is never described. As an appendix line ("timer trigger set to zero throughout") it becomes usable. |

## Recommended: KEEP unchanged

Explicitly protected, and confirmed as adding value at their current length:

- §4.1's paired-block rationale (needs rewording for density, not shortening)
- §4.1's endpoint prespecification
- All confidence intervals and exact p values, in prose and in Table 3
- All validity-gate *facts* (as distinct from the enumerations)
- The empty-poll cost result (§4.4) — the paper's most important negative finding
- The matched-load non-detection (§4.8) — the paper's second negative finding
- §3.5's ownership and ordering argument in full
- §4.10's five threat paragraphs in full
- Related Work's `padata` and Mounah et al. comparisons

---

# 3. Net effect

| | Current | Proposed |
|---|---|---|
| Body words | ~7,950 | ~7,100 |
| Figure caption words | 792 | ~450 |
| Sections | 6 + abstract | 7 + abstract (§2.5 promoted) |
| Subsections | 23 | 18 |
| Caveat statements | 37 (of 7 distinct caveats) | ~12 |
| Distinct terms used before definition | 18 | ~3 |
| Body pages | 13 | ~12 |

The word reduction comes entirely from repetition — 37 caveat statements
reduced to roughly 12, five verbatim caption↔body duplications removed, and
four evaluation results stated once instead of three or four times. Against that
the proposal *adds*: the two-NAPI sentence, a MISSED-flag explanation, the
absolute saturated throughput, the one-core-saturates-at-4.1-Gb/s connection,
glosses for sign-flip and bootstrap and co-primary, and definitions for eight
terms currently used cold.

No scientific claim is removed. No caveat is removed — each is relocated to one
home. No protected content is deleted.

---

*Agent 2, v3 comprehension pass. No paper source, figure, table, script,
bibliography, data, or report file was modified.*
