# V3 Integration Audit

Record of the integration pass that assembled the three v3 implementation
branches into the v3 release candidate. Written by the Integration Agent on
`paper/v3-integration`.

---

## 1. Input branches and full hashes

Every required hash was verified with `git rev-parse` before any work began.

| Role | Ref | Full hash | Verified |
|---|---|---|---|
| Shared scaffold (merge base) | `origin/paper/v3-scaffold` | `da95f4a284875e2d77557179ca340978c0351ee6` | yes |
| Story and positioning | `origin/paper/v3-story` | `0f282005640cae53686858ed506c78f6fe43e0d8` | yes |
| Technical prose | `origin/paper/v3-technical-prose` | `965bc724cb4cc0e4e71388ed3808c66152603e51` | yes |
| Figures | `origin/paper/v3-figures` | `407584cd559e39e890a76d2a5136f66579a869c3` | yes |
| Frozen plan | `origin/paper/v3-plan` | `1fabaf752342a97e398c45802aab09aae232e591` | yes |
| Rollback baseline | `origin/paper/v2-release-candidate` | `e1fbd33e898bc6ca538fd19febccd9cdceab896e` | yes |

Ancestry: `git merge-base --is-ancestor` confirms that story, technical prose,
and figures each descend from the scaffold, and that the scaffold descends from
the v2 release candidate. The three branches are siblings off the scaffold with
no cross-merges.

Worktree `../wireguard-paper-v3-integration` was created from the scaffold hash
on new branch `paper/v3-integration`; `git status --porcelain` was empty at
creation. No existing branch or worktree was modified.

## 2. Merge order

```
git merge --no-ff $STORY      -m "paper: integrate v3 research story"
git merge --no-ff $TECHNICAL  -m "paper: integrate v3 technical prose"
git merge --no-ff $FIGURES    -m "figures: integrate v3 visual redesign"
```

| Merge | Files changed | Insertions / deletions |
|---|---:|---|
| Story | 6 | +684 / −125 |
| Technical prose | 5 | +701 / −601 |
| Figures | 13 | +3106 / −0 |

## 3. Conflict report

**Zero conflicts.** All three merges completed with the `ort` strategy and a
clean `git status --porcelain` afterwards. Disjoint ownership held exactly as
the contract specified:

- Story touched `abstract.tex`, `01-introduction.tex`, `03-diagnosis.tex`,
  `07-conclusion.tex`, its own audit, and the four title lines of `main.tex`.
- Technical prose touched `02-background.tex`, `04-design.tex`,
  `05-evaluation.tex`, `06-related.tex`, and its own audit.
- Figures touched only `paper/figures/*/v3_*.pdf`, `scripts/paper/*_v3.py`,
  `scripts/paper/v3_style.py`, and two audit documents.

`main.tex` was the only shared file, and only Writer A's title region changed
there, so an `\input` reordering could not have collided.

Protected-path check across `scaffold..HEAD`: no file under `data/`,
`results/`, `report/`, kernel or analyzer sources, any v2 figure asset, or
`reference.bib` appears in the diff.

## 4. Final title

Unchanged from Writer A, verified in the final proof:

```latex
\title[Bounded Work Stealing for WireGuard's Receive Path]{%
  When Parallel Decryption Meets Ordered Delivery:\\
  Bounded Work Stealing for\\
  WireGuard's Receive Path}
```

Rendered on page 1 as three balanced lines with no single-word orphan:

```
When Parallel Decryption Meets Ordered Delivery:
        Bounded Work Stealing for
         WireGuard's Receive Path
```

The searchable PDF metadata title is one continuous string, confirmed with
`pdfinfo`:

> `When Parallel Decryption Meets Ordered Delivery: Bounded Work Stealing for WireGuard's Receive Path`

The explicit `\\` breaks do not leak into the metadata. Running head on odd
pages is the short title; even pages carry `Anas Ait El Hadj`. The three-line
title does not collide with the `\@mkauthors` supervision patch (risk R10
closed).

Front matter is byte-identical to the scaffold: author identity, affiliation,
city, country, email, `\shortauthors`, supervision names, CCS concepts,
keywords, and all metadata fields are untouched.

## 5. Final abstract and word count

**Rendered word count: 189** (target 175–190).

> WireGuard decrypts a peer's packets on several CPUs at once but delivers them
> in arrival order. A later packet can finish first, leaving the receive path
> unable to deliver. Receive steering spreads distinct tunnels across queues but
> cannot split the tested tunnel's fixed outer flow. We first blamed premature
> polls, scheduled before the head can advance; two wake-side mechanisms cut
> their share from about 27% to 13–15%. Direct accounting then showed that the
> whole measured population used only about 2% of one CPU core over the
> measurement window. That negative result redirected the work to the longer
> interval behind an incomplete head. Bounded work stealing lets the blocked
> receive context consume a bounded number of shared decrypt-ring jobs and
> decrypt them itself; normal workers continue, and packets still complete
> through WireGuard's ordered path. In a randomized paired confirmation at
> saturation, throughput rose 1.96% while total busy CPU fell 3.66%. At a
> matched load near 3.8 Gb/s the mechanism stayed active, but no favorable CPU
> effect was detected. Stealing appears to help most when the pinned receive
> path has little processing headroom, but the two campaigns cannot establish
> that link.

Ending rewritten (see §10). Threshold check: no sentence asserts a threshold, a
causal saturation effect, or an interaction. `appears to help most` is an
observation, `cannot establish that link` denies the inference. The abstract
contains no unexplained acronym: `CE`, `core-equivalent`, `NAPI`, `softirq`,
and `Gate` are all absent.

## 6. Final section inventory

Seven sections in the required order, all 26 labels matching
`V3_IMPLEMENTATION_CONTRACT.md` §3.1.

| § | Rendered title | Label | Page |
|---|---|---|---:|
| 1 | Introduction | `sec:introduction` | 1 |
| 2 | WireGuard Receive Architecture | `sec:background` | 2 |
| 2.1 | Two Receive Contexts | `sec:background-contexts` | 2 |
| 2.2 | Shared Decryption and Ordered Delivery | `sec:background-queues` | 3 |
| 2.3 | Execution-Order Inversion | `sec:background-inversion` | 3 |
| 3 | Diagnosing the Bottleneck | `sec:diagnosis` | 3 |
| 3.1 | Receive Steering: What It Solves | `sec:diagnosis-steering` | 3 |
| 3.2 | First Hypothesis: Premature Polls | `sec:diagnosis-wakes` | 3 |
| 3.3 | Direct Cost Accounting | `sec:diagnosis-cost` | 5 |
| 3.4 | Longer Incomplete-Head Intervals | `sec:diagnosis-blocking` | 5 |
| 3.5 | Design Implication | `sec:diagnosis-implication` | 6 |
| 4 | Design and Implementation | `sec:design` | 7 |
| 4.1 | Stall Detection and Execution Model | `sec:design-detection` | 7 |
| 4.2 | Wake-Side Mechanisms | `sec:design-wakes` | 7 |
| 4.3 | Bounded Receive-Side Work Stealing | `sec:design-stealing` | 8 |
| 4.4 | Ownership and Order Preservation | `sec:design-correctness` | 8 |
| 4.5 | Budget and Design Trade-Offs | `sec:design-budget` | 8 |
| 5 | Evaluation | `sec:evaluation` | 9 |
| 5.1 | Experimental Setup and Methodology | `sec:evaluation-methodology` | 9 |
| 5.2 | Selecting the Steal Budget | `sec:evaluation-budget` | 10 |
| 5.3 | Saturated Confirmation | `sec:evaluation-saturated` | 10 |
| 5.4 | Matched-Load Confirmation | `sec:evaluation-matched` | 10 |
| 5.5 | Interpreting the Two Operating Points | `sec:evaluation-comparison` | 11 |
| 5.6 | Scope and Remaining Validation | `sec:evaluation-scope` | 11 |
| 6 | Related Work | `sec:related` | 12 |
| 7 | Conclusion | `sec:conclusion` | 13 |

Stale labels removed at integration: `sec:eval-poll-cost`, `sec:eval-blocking`
(Writer B's transitional aliases so the isolated branch would build) and
`sec:design-limitations` (the retired v2 name). No v2 heading, label, or
reference survives; every `\ref` resolves and no label is multiply defined.

## 7. Final figure inventory

All eight floats rebound to the audited v3 assets in a single commit
(risk R12 mitigation), replacing two scaffold placeholder boxes and six
temporary v2 bindings.

| Float file | Asset | Label | Env | Width | Scale | Renders as |
|---|---|---|---|---|---|---|
| `fig01-architecture.tex` | `conceptual/v3_architecture.pdf` | `fig:architecture` | `figure*` | `\textwidth` | 1.000 | Figure 1, p4 |
| `fig02-inversion.tex` | `conceptual/v3_inversion.pdf` | `fig:inversion` | `figure*` | `\textwidth` | 1.000 | Figure 2, p4 |
| `fig03-stealing.tex` | `conceptual/v3_stock_vs_steal.pdf` | `fig:stealing` | `figure*` | `\textwidth` | 1.000 | Figure 6, p9 |
| `fig04-steering.tex` | `generated/v3_steering.pdf` | `fig:steering` | `figure*` | `\textwidth` | 1.000 | Figure 3, p5 |
| `fig05-wake-cost.tex` | `generated/v3_wake_cost.pdf` | `fig:wake-cost` | `figure*` | `\textwidth` | 1.000 | Figure 4, p6 |
| `fig06-blocking.tex` | `generated/v3_blocking.pdf` | `fig:blocking` | `figure` | `\columnwidth` | 1.000 | Figure 5, p7 |
| `fig07-saturated.tex` | `generated/v3_saturated.pdf` | `fig:saturated` | `figure*` | `\textwidth` | 1.000 | Figure 7, p11 |
| `fig08-matched.tex` | `generated/v3_matched.pdf` | `fig:matched` | `figure*` | `\textwidth` | 1.000 | Figure 8, p12 |

**Float-file number versus rendered number.** The planning documents identify
figures by float-file number (`fig01`…`fig08`). LaTeX numbers figures in the
order they appear in the output. Because the steering, wake-cost, and blocking
figures live in §3 while the mechanism figure lives in §4.3, the two schemes
differ for four figures: steering renders as Figure 3, wake cost as Figure 4,
blocking as Figure 5, and stock-versus-stealing as Figure 6. This is the
correct reader-facing behaviour — figures appear in ascending numerical order
throughout the paper — and it is why every width, caption, and placement
decision below was applied by figure *content*, never by number. All references
go through `\label`/`\ref`, so no number is hard-coded anywhere.

**Widths.** No asset is placed at a fractional width, so the authored point size
is the printed point size and the 8.5 pt type floor holds on the page. Every
intended width from `V3_FIGURE_IMPLEMENTATION_AUDIT.md` §3 was kept; **no width
was changed**.

The blocking figure's width was the Figure Agent's one open layout call
(their §22.1). The single-column stacked asset (241 × 300 pt) is **kept**.
Rendered inspection at p7 confirms all nine repetitions, both median bars, and
every tick label are clear at print size, and the column float leaves room for
§4.1 to start on the same page. It relieves full-width pressure in a section
that already carries two full-width floats, and the paper lands at 13 pages. The
full-width fallback was not needed.

**Removed.** No placeholder box, no `INTERMEDIATE V3 SCAFFOLD` text, no v2 asset
binding, no temporary caption, and no retired v2 figure label survives. Search
of the rendered PDF for `INTERMEDIATE V3`, `FIGURE PENDING`, `no scientific
content`, `Temporary scaffold`, `TODO`, `TBD`, and `??` returns nothing. The
text-only investigation figure is not referenced, not rebuilt, and not replaced
by another flowchart; `v2_investigation.pdf` remains in the repository as
history and is bound by nothing.

**References added.** The scaffold left four figures with a label but no body
reference. `fig:architecture` (§2.1), `fig:stealing` (§4.3), `fig:saturated`
(§5.3), and `fig:matched` (§5.4) are now each introduced in prose before they
appear.

**Makefile.** The prerequisite list pointed at the six v2 assets, so a v3 asset
change would not have triggered a rebuild (risk R3). It now names the eight v3
assets explicitly.

## 8. Final captions and word counts

Source of truth: `V3_CAPTION_DRAFTS.md`, revised under the ownership decisions
in the integration brief. Counts are whitespace-delimited tokens with panel
markers included and markup excluded.

| Figure content | Words | Target | Status |
|---|---:|---:|---|
| Architecture | 55 | 45–70 | within |
| Inversion | 51 | 40–60 | within |
| Stock versus stealing | 84 | 60–85 | within |
| Steering | 71 | 50–75 | within |
| Wake response and cost | 80 | 70–100 | within |
| Incomplete-head blocking | 61 | 50–75 | within |
| Saturated confirmation | 68 | 60–85 | within |
| Matched-load confirmation | 77 | 60–85 | within |
| **Total** | **547** | **450–550** | **within** |

Every caption carries one takeaway, the panel mapping, and at most the
qualifications the brief assigns to it.

Changes from the drafts:

- **Architecture.** Trimmed the non-reservation sentence to `The ring records
  jobs; the queue records order`, because §2.2 states the full fact
  (`Scheduling a work item on a CPU does not reserve a particular packet`).
- **Stock versus stealing.** Added `Normal workers keep running`, which the
  brief requires and the draft left to the graphic; compressed the per-pass
  edge cases to one closing sentence.
- **Steering.** Took back the two disclosures the draft had moved to the
  `\Description`: the whisker is an observed range and not a confidence
  interval, and the omitted ranks stay at or below 0.1%. The brief assigns both
  to the caption. Dropped the repeated throughput values, which §3.1 owns.
- **Wake response and cost.** Dropped `the removed share grows from 56% to 89%`;
  §3.2 states the range and the figure draws all five values. Added a one-clause
  gloss naming the panel-(a) axis, `wasted polls`, as the counter's name, which
  is the only reader-facing use of that retired term and is what Contract D
  permits. Kept the three status statements the brief assigns here.
- **Saturated.** Removed the replication caveat (§5.6 owns it) and the mention
  of the secondary efficiency endpoint (Table 3 owns it). Made `All 12
  randomized blocks are plotted` explicit.
- **Matched-load.** Kept the non-equivalence sentence, the one duplication the
  master plan assigns to a caption rather than the body, and compressed §5.4's
  version accordingly.

All eight `\Description` strings were written at integration. They carry the
disclosures that belong to the accessibility text rather than the caption: the
architecture fork landing on the queue tail versus the ring's end, the inversion
figure drawing no ring and no worker, the bracket spanning exactly four of eight
tokens, the steering rank truncation, the zero-based cost axes and the absent
connector between the two categorical cost cells, the blocking classifier's
empty-queue versus incomplete-head split, and the matched-load target line lying
below the plotted range.

## 9. Table terminology changes

| Location | Before | After |
|---|---|---|
| Table 3 caption | `Gate A throughput and total busy CPU are co-primary` | `Saturated throughput and total busy CPU are co-primary` |
| Table 3 caption | `Gate B total busy CPU is primary` | `Matched-load total busy CPU is primary` |
| Table 3 caption | `steal4 minus off` in roman | `\texttt{steal4}` minus `\texttt{off}`, matching the body |

`design_knobs.tex` and `steal_sweep.tex` contained no Gate terminology. Table 3's
row labels already read `Saturated` and `Matched 3.8 Gb/s` and were left alone,
so the caption and the rows now agree.

**The word `Gate` does not appear anywhere in the rendered article.** Verified by
full-text search of the final PDF. `Gate A` and `Gate B` survive only in
`docs/paper/*` audit documents, artifact paths, and analyzer output, all
unchanged.

The `V3_MASTER_REVISION_PLAN.md` §7.5 hard constraint also holds: the article
never uses `gate` in the sense of a validity check near a campaign name. §5.4
says `All prespecified load, configuration, completeness, source-version, and
kernel-warning checks passed`.

Preserved in Table 3: primary/secondary hierarchy in the Endpoint column, all
mean effects, relatives, CI95 intervals, favorable counts, exact p values, and
units. Rendered at full width on p11 directly beneath Figure 7; all seven
columns are legible and no cell wraps.

## 10. Strong-language edits

| # | Before | After | Reason |
|---|---|---|---|
| 1 | `we show that this state is a correct outcome of the design rather than a bug to be fixed` | `The ordering rule is not at fault; the opportunity is the progress lost while the head is incomplete.` | The old wording reads as an argument against fixing the stall, which is exactly what the paper's mechanism does. The new wording keeps the correctness point and names the optimization opportunity. It also stops repeating the Introduction's own `Holding P2 back is correct behavior` from a page earlier. |
| 2 | `those polls are far too cheap to explain the limit we measured` | `the whole measured population of such polls is far too cheap to explain the receive-path limit we measured on this receiver` | Scoped to the measured empty-poll population, the receive-path limit, and the tested receiver, as the brief requires. No universal claim. |
| 3 | `so a stalled consumer becomes a bounded producer of progress` | `so that the blocked ordered-delivery context can perform a bounded amount of shared decrypt work` | The slogan is memorable but presentation-like; the brief's safer form reads naturally here and states the same thing. |
| 4 | `which shows that the intervention buys capacity without paying for it in aggregate CPU` | `the mechanism raises throughput by 1.96% while reducing total busy CPU by 3.66%` | Replaced as instructed; the old phrase is promotional. |
| 5 | `separating what a mechanism does from what it is worth` | `separating internal mechanism activity from a measured system-level benefit` | Preserves the meaning in a register that matches the rest of the paper. |
| Abstract | `The payoff appears where the pinned receive path has least room left, a reading the two campaigns cannot test.` | `Stealing appears to help most when the pinned receive path has little processing headroom, but the two campaigns cannot establish that link.` | Plain technical English. States the reading and the limit on it without enumerating threshold, causal saturation, and interaction. |

Also removed from contribution 4: `Both outcomes were declared before the runs`,
which repeated the prespecification note from the Introduction paragraph
immediately above it. The paper still states it once, in §1.

## 11. Cross-writer duplication resolutions

| Duplication | Resolution |
|---|---|
| Saturated absolute means in §1 and §5.3 | §1 keeps the rounded pair `4.17 → 4.25 Gb/s` with the combined relative result in one sentence. §5.3 keeps the exact means `4.1650` and `4.2469` and drops its `In rounded terms…` restatement. The four-decimal means appear only in Evaluation. |
| Combined result restated in five places | Hierarchy now: §1 headline (rounded absolutes + both relatives), contribution 4 (relatives only), §5.3 complete result with intervals and p values, Figure 7 caption visual takeaway with no effect sizes, Table 3 compact full statistics, §7 relative headline with the one plain-English gloss. |
| `execution-order inversion` defined twice with `We call this mismatch…` | §1 ¶2 keeps the naming. §2.3 now closes on the consequence and refers to the term as established. |
| Premature-poll definition, ~40 words verbatim in §1 ¶4 and §3.2 | §1 keeps the full definition at first use. §3.2 compresses to a naming clause and spends its words on the argument only it makes. |
| `wg_supp`/`wg_headwake` description, ~35 words near-verbatim in §1 ¶5 and §3.2 ¶2 | §1 keeps the description. §3.2 names the two mechanisms, points at §4.2 for protocols, and keeps its own point: neither changes the head's state, so neither can shorten an episode whose missing prerequisite is the decryption. |
| Endpoint hierarchy stated in §5.1, §5.3, and Table 3 | §5.3's `Efficiency is secondary, not a third primary outcome` removed; §5.1 and Table 3 remain, per the caveat map's target of two. |
| Sweep labelled exploratory three times in §5.2 | One label dropped from the Table 2 lead-in; the status statement and the Contract F reconciliation remain, and the table caption still reads `Exploratory`. |
| Matched-load non-equivalence in §5.4 and Figure 8 caption | Caption keeps the full sentence (master plan §15 assigns it there); §5.4 compressed to `so this is a non-detection rather than equivalence`. |
| Not-latency caveat in §3.4 body and Figure 5 caption | Caption owns it, per the brief's Figure 6 ownership decision. §3.4's three-limit paragraph becomes two limits and keeps the racy-counter and not-causally-decomposed limits, which are its own. |

### Caveat-consolidation counts in the final PDF

| Boundary | Target | Final | Where |
|---|---:|---:|---|
| Ordered-delivery correctness | 2 | 2 | §1 ¶2, §2.3 |
| Scheduling not the sole cause | 1 | 1 | §3.4 |
| Sweep is exploratory | 2 | 2 | §5.2 status sentence, Table 2 caption (plus the Contract F reconciliation, which is mandated wording) |
| Matched-load non-equivalence | 2 | 2 | §5.4, Figure 8 caption |
| No interaction / threshold / causal saturation | 1 + abstract + §7 | 3 | §5.5 full form, abstract clause, §7 clause — exactly the allowance |
| Not packet or application latency | 2 | 2 | Figure 5 caption, §5.6 |
| Production safety not established | 2 | 2 | §4.5, §5.6 (plus §7's compact summary, which the plan permits) |
| Wake mechanisms not redundant | 1 | 1 | §3.3 |
| Counters descriptive, not endpoints | 1 | 3 | §4.1, §5.1, §5.6 |

**One deviation, recorded deliberately.** The counters boundary sits at three
rather than one. The three statements are not a repeated template: §4.1 explains
why the instrumentation uses lightweight integer updates (design rationale),
§5.1 declares that counters are not tested outcomes (the assigned home), and
§5.6 states the scope boundary in the subsection whose job is scope. The v2
defect the target was written against was five near-identical restatements; that
is gone. Deleting either of the surviving two would remove a caveat from a place
a reader needs it, which §17 of the master plan explicitly forbids (risk R5,
rated critical). No caveat was removed anywhere in this pass — each was
relocated or compressed, and every one survives at full strength in its home.

## 12. Terminology consistency

Enforced in the rendered article:

- `NIC-driver NAPI` and `WireGuard per-peer ordered-delivery NAPI` are named
  distinctly wherever ambiguity is possible; no bare `receive NAPI` appears in
  an ambiguous position.
- `device-wide decrypt ring` and `per-peer ordered queue` are never collapsed
  into `the queue`.
- `premature poll` (conceptual) and `empty poll` (measured) are each defined
  once, with the superset relationship stated once in §3.3.
- `saturated confirmation` and `matched-load confirmation` throughout; no
  `Gate`.
- `total busy CPU`, `core-equivalent`, `steal pass`, `per-pass bound` used as
  frozen.
- `UNCRYPTED`, `CRYPTED`, `DEAD` set in small caps throughout, matching the
  existing convention.
- Absent from the article: `wasted poll` in narrative prose, `service
  opportunity`, `service ceiling`, `uncapped ceiling`, `throughput ceiling`,
  `cross-regime`, `spread-guaranteed`, `descriptive mechanism evidence`,
  `endpoint hierarchy`, `inferential endpoint`.

Two split vocabularies were unified at integration:

1. **Microseconds.** The body wrote `us` while every figure axis reads `µs`, so
   the rendered paper said `94 us` beside an axis labelled `(µs)`, and `us` also
   reads as an English word in running text. All four body and caption uses now
   use `µs` (U+00B5), matching the figures. Verified to render correctly under
   XeTeX with the acmart Libertine fonts.
2. **The blocked object.** The narrative sections called it an `unfinished
   head` and the technical sections an `incomplete head`, so §3.4 alone offered
   three names for one thing: an `Incomplete-Head` heading, an `incomplete-head`
   figure panel title, and `unfinished-head` prose. The paper now uses `ordered
   head` for the structure and `incomplete head` for its blocked state, 14
   occurrences changed.

One deliberate retention: `wasted polls` appears twice in the wake-cost caption
and description, both times explicitly naming the plotted counter. Contract D
permits exactly this use, and it resolves what would otherwise be an unexplained
mismatch between the panel-(a) axis label and the surrounding prose.

`headroom` appears twice, in the abstract and §5.5, as the identical phrase
`little processing headroom`. The master plan's replacement table maps several
competing names onto `processing limit`; here the limit itself is called the
`processing limit` (§3.3) and the distance to it `processing headroom`, each
with exactly one name. The brief prescribes the abstract wording, and §5.5 was
already using it.

## 13. Scientific invariance

All 36 guardrail checks pass against the rendered PDF. Spot list:

**Receive path.** Two NAPI contexts remain distinct (§2.1). Receive steering is
scoped to the driver side (§2.1). Ordered-head blocking and stealing are scoped
to the WireGuard per-peer side (§2.1). Scheduling a work item does not reserve a
packet (§2.2). Workers consume a shared device-wide ring (§2.2). P2 cannot pass
P1 because the single consumer examines only the front entry (§2.3). Stated as a
property of the evaluated implementation, not a general UDP ordering guarantee
(§2.3).

**Wake mechanisms.** `wg_supp` and `wg_headwake` remain distinct and composable
(§4.2). They remove targeted premature execution and perform no decryption
(§3.2, §4.2). No wake-side throughput improvement was detected (§3.2). They are
not declared redundant (§3.3, §5.3).

**Work stealing.** The current NAPI/softirq CPU consumes from the shared ring
(§4.3). A successful consume transfers exclusive ownership to one caller (§4.4).
A stolen job may belong to another peer and need not be the blocked head (§4.3,
Figure 6 caption). Normal workers continue (§4.3, Figure 6). Completion reuses
the stock per-peer path (§4.3, §4.4). Delivery order is preserved (§4.4).
`wg_steal=4` bounds successful consumes in one pass (§4.5). Fewer may be
available (§4.5). One poll may enter several passes (§4.5). Stolen crypto time
is not charged to `work_done` (§4.5). Fairness and softirq-duration risks remain
(§4.5).

**Experiments.** The budget sweep is exploratory (§5.2). +4.15% is not the final
estimate and the two values are reconciled without calling either wrong (§5.2).
Saturated throughput and total busy CPU are co-primary; efficiency is secondary
and derived (§5.1, Table 3). Matched-load total busy CPU is the single primary
outcome (§5.1). The matched-load result is a non-detection, never equivalence
(§5.4, Figure 8 caption). Mechanism counters are descriptive (§5.1). No packet-
or application-latency claim (§3.4 figure caption, §5.6). No production-safety
claim (§4.5, §5.6). No causal saturation and no formal interaction claim (§5.5).
No independent fresh-node replication claim (§5.6).

**Forbidden phrases.** All ten absent. The two strings that match a naive search
— `saturation caused` and `production-saf` — occur only inside the required
denials `cannot prove that saturation caused the different estimates` and
`provide no production-safety result`. `equivalent` occurs only inside the unit
name `core-equivalent(s)`.

## 14. Numerical invariance

**Every value required by the brief §17 is present in the rendered PDF.** A
64-item check over steering, wake, empty-poll accounting, incomplete-head
intervals, the budget sweep, saturated confirmation, matched-load confirmation,
counters, and operating context returned zero misses. The four confidence
intervals are each present twice, in the body and in Table 3; they render with
a thin space after the comma, which is math-mode spacing, not a value change.

New tokens relative to v2, all expected: `4.1650`, `4.2469`, `4.17`, `4.25`,
`87%`, `2% of one CPU core`, plus `63%`, `66%`, `78%` (the wake dose-response
shares, which v3's figure now draws and v2's did not) and the tick labels of the
redesigned figures.

**Numeric-token comparison against v2.** A token diff of the two rendered PDFs
(bibliography excluded) shows 33 tokens present in v2 and not in v3. Every one
is accounted for:

| Tokens | Disposition |
|---|---|
| `2.4 2.5 2.6 3.6 3.7 4.6 4.7 4.8 4.9 4.10` | v2 section numbers, replaced by the v3 structure. Not scientific values. |
| `27.0% 27.3% 26.8% 27.5% 14.8% 13.8% 13.1% 14.4%` | The eight per-peer wake-sweep values, consolidated to `about 27%` and `13–15%`, which bracket them exactly. Mandated by the §11 word budget; full values retained in the data and audits. |
| `34.4% 34.6% 15.2% 3.8%` | Figure 5(a) medians, which v2 printed as in-figure text labels. The v3 redesign removed in-figure clutter; the medians are still plotted and are asserted at build time. |
| `483,116` `656.7` | Inputs to the 0.0219 CE aggregate. The derived value is printed; the inputs live in `V2_COST_PROVENANCE_AUDIT.md`. Writer A's audit records the deliberate exclusion. |
| `1,280` | The block/position/CPU tuple count, whose removal the master plan §16 explicitly mandates. |
| `0.990 0.994` | Saturated softirq CE, superseded by the brief's required `0.98–0.99 CE`. |
| `5% 1.5%` | The predeclared validity-gate thresholds. They disappeared with the word `gate`, which §7.5 required. The achieved deviations `0.071%` and `0.0316%` — the load-bearing evidence — are both present. |
| `0.96 1.05` | The capped generator's delivered rate in the cost-accounting runs, condensed out of §3.3. |
| `99.9` | The `p99.9` support of the withdrawn Sockperf smoke. No latency claim depends on it. |
| `2.5 4.10` etc. | Remaining entries are v2 cross-reference numbers. |

**No scientific token disappeared without a documented consolidation.**

## 15. Figure-data invariance

The v3 generators were run from scratch after deleting all eight assets:

```
python3 scripts/paper/make_conceptual_v3.py --all
python3 scripts/paper/make_figures_v3.py --all
```

Both exit 0. SHA-256 comparison against the committed files: **all eight
byte-identical**. `git status --porcelain` is empty afterwards, so no raw data,
analyzer output, or figure asset was modified.

| Asset | SHA-256 (first 16) | Rebuild |
|---|---|---|
| `conceptual/v3_architecture.pdf` | `f49f5ee8ebf9cb6d` | identical |
| `conceptual/v3_inversion.pdf` | `f6b39b9d4abc97c9` | identical |
| `conceptual/v3_stock_vs_steal.pdf` | `55a23b73d9ee5afb` | identical |
| `generated/v3_blocking.pdf` | `fb135faae0197788` | identical |
| `generated/v3_matched.pdf` | `8d04da5459e5f0fd` | identical |
| `generated/v3_saturated.pdf` | `d043da3daaa5672e` | identical |
| `generated/v3_steering.pdf` | `b750f07e474c3f8a` | identical |
| `generated/v3_wake_cost.pdf` | `9771d4774a728330` | identical |

All thirteen committed source-data artifacts hash-match
`V2_FINAL_FIGURE_DATA_AUDIT.md` and `V2_COST_PROVENANCE_AUDIT.md`.

**Assertions are live, not decorative.** `make_figures_v3.py` carries 29
`require()` calls. A controlled negative test changing the expected saturated
CPU effect from −3.66 to −3.99 aborts the build:

```
evidence check failed: saturated CPU percent: expected -3.99, observed -3.66
```

The script was restored and rebuilt, and `git status` confirms a clean tree.

Specific integrity checks: `_0613` remains authoritative for the 10-µs/`off`
aggregate cost cell, enforced in code by
`require(all(w != "0539" for _, _, _, w in cost[(10, "off")]), …)`; `_0539`
remains admissible only as timing evidence; the missing connector between the
two categorical cost cells is preserved; all five repetitions per dose cell,
all three repetitions per blocking delay, all twelve saturated paired blocks,
all eight matched paired blocks, and all thirty-two matched-load windows are
drawn; the three unfavourable throughput blocks and five unfavourable
matched-load blocks remain visible; the steering rank truncation stays disclosed
with the ≤0.1% assertion intact; all confidence intervals and signs are
unchanged; no plotted value is substituted by hand.

## 16. Layout and float decisions

**Page count: 13**, inside the 13–15 target and two pages below the v2 release
candidate's 15.

Placement, all verified by rendered inspection:

| Requirement | Result |
|---|---|
| Saturated headline by end of page 2 | Page 1 (abstract) and page 2 (§1 ¶9 and contribution 4) |
| Architecture near the two-NAPI explanation | Referenced p3, appears p4 |
| Inversion near the P1/P2 explanation | Referenced p3, appears p4 |
| Stealing after the mechanism is introduced | Referenced p8 (§4.3), appears p9 |
| Steering in Diagnosis steering | Referenced p3 and p5, appears p5 (§3.1) |
| Wake cost across wake and direct-cost discussion | Referenced p5 and p6, appears p6, spanning §3.2–§3.3 |
| Blocking near incomplete-head intervals | Referenced p6, appears p7 (§3.4 material) |
| Saturated in saturated confirmation | Referenced p10, appears p11 |
| Table 3 follows or accompanies saturated confirmation | Same page as Figure 7, directly beneath it |
| Matched in matched-load confirmation | Referenced p10, appears p12 |
| Every figure introduced before it appears | Yes, all eight |
| Hierarchy Figure 7 → Table 3 → Figure 8 | Preserved |
| No full-width figure interrupts a sentence | Confirmed |
| No stranded heading, detached caption, or overloaded page | Confirmed on all 13 pages |
| No large unexplained blank area | Confirmed; the only slack is the foot of the final page |

**One accepted separation, recorded.** The matched-load figure is first
referenced on p10 and appears at the top of p12. Page 11 is already carrying
Figure 7 and Table 3, which are the companion results and whose order the brief
requires preserving, and page 10 is full with Table 2 and text. In two-column
LaTeX a starred float can only take a top-of-page or float-page slot, never a
bottom, so p12 is the earliest position available without either breaking the
Figure 7 → Table 3 → Figure 8 hierarchy or putting three full-width floats on
one page and starving it of text. No safe improvement exists, and §5.4's prose
runs to p11, so the reader turns one page from the end of the discussion to the
figure.

**Float parameters, `\sloppy`, margins, font sizes, and the title size were not
touched.**

## 17. Warning profile

Clean build from `make -C paper distclean && make -C paper`.

| Item | Value |
|---|---|
| Compiler | Tectonic (XeTeX 0.999994); the Makefile's supported fallback chain, as `latexmk` and `pdflatex` are absent on this host |
| Build exit status | 0 |
| Page count | 13 |
| Page size | 612 × 792 pt (US Letter) |
| Rendered abstract | 189 words |
| Figures | 8 |
| Tables | 3 |
| Overfull `\hbox` | 9 occurrences across passes, **3 unique**, worst **3.24 pt** |
| Maximum overfull `\hbox` | 3.24 pt, in `main.tex:83` |
| Overfull `\vbox` | 1, 2.38 pt |
| Underfull `\hbox` / `\vbox` | 62 / 56, the known acmart two-column justification profile |
| Undefined citations | 0 |
| Undefined references | 0 |
| Duplicate labels | 0 |
| Missing figures or tables | 0 |
| `??` in rendered text | 0 |
| Visible TODO / TBD / placeholder | 0 |
| Bibliography warnings | 0; 12 references, all resolved |
| Font warnings | 425 `Requested font` notices, the normal Tectonic/Libertine substitution chatter; no missing-font or unembedded-font warning |
| Embedded fonts | 27 of 27 embedded and subset |
| Raster objects | 0; all figures vector |

The two remaining boxes over 1 pt are both at `main.tex:83`, inside the
auto-generated CCS concepts block, which is protected front matter and carried
the same overflow in the v2 release candidate. The third, 2.32 pt in Related
Work, is under one character wide.

**Overfull reduction.** The merged baseline had 15 unique overfull hboxes with a
worst case of 14.78 pt. Most were fixed by wording: splitting a citation-heavy
sentence in Related Work, replacing a repeated `above WireGuard` with `to the
network stack`, and reflowing the efficiency sentence in §5.3 whose tied
`+0.0506~Gb/s/CE` unit could not fit after a long lead-in. The residue was
cleared by applying the paper's own per-section `\begingroup
\setlength{\emergencystretch}{1.5em} … \par\endgroup` pattern to §2, §6 and §7;
§1, §3, §4 and §5 already used it, so all seven section files now behave
identically. This is a grouped, per-section setting, not a document-wide one,
and no `\sloppy`, font reduction, margin change, or negative spacing was used.

## 18. Full visual audit

Every page was rendered at 110 dpi and read in two-column order; the figure
pages were additionally rendered at 120 dpi in grayscale.

| Check | Result |
|---|---|
| Title balance | Three lines, no orphan, no overflow, no collision with the supervision block |
| Front-matter spacing | Correct; author, affiliation, email, supervision block all present |
| Column balance | Even on all pages |
| Panel separation | 42–46 pt gutters on side-by-side figures; 46 pt vertical on the stacked blocking figure |
| Axis readability | All tick and axis labels legible at print size; 8.5 pt floor holds at scale 1.0 |
| Caption attachment | All eight captions attached to their float; none orphaned across a column or page |
| Table alignment | Table 3's seven columns align; no cell wraps; Tables 1 and 2 fit their column |
| CI visibility | Both saturated bands clearly exclude zero; the matched-load band unmistakably crosses it |
| Zero lines | Dashed at zero in Figures 7 and 8, distinct from the solid mean line |
| Marker visibility | All observations countable; no hidden or occluded point |
| Annotation clearance | Mean labels clear of markers and bands in all three paired panels |
| Connector/text collisions | None |
| Clipped labels | None |
| Methodology boxes | None; all five removed by the Figure Agent and none reintroduced |
| Grayscale | Passes. The two NAPI contexts stay distinct by chamfer shape and written label; favorable/unfavorable stays distinct by filled versus open marker; the four matched-load conditions stay distinct by marker shape; state names remain written |

Points of particular attention from the brief:

- **The two NAPI contexts in the architecture figure** read as the same kind of
  object (both chamfered) and as different instances (fill, border, lane, and
  full written labels). The distinction survives grayscale.
- **The inversion figure's blocked interval** spans exactly the two completion
  instants, with two discrete poll boxes and a visible gap, so it does not claim
  the poll stays blocked.
- **The mechanism figure's one-CPU and ≤k-per-pass meaning** is carried by
  geometry: one NAPI box, one pull arrow, a bracket over exactly four of eight
  countable tokens, and the worker lane connected in both panels.
- **The wake-cost figure's two-row hierarchy** is clear, and panels (b) and (c)
  are unmistakably different by title, unit, and scale.
- **The blocking figure at single-column width** is fully legible, with all nine
  repetitions and both median bars clear.
- **The saturated figure's mean labels** clear the band in both panels.
- **The matched-load figure's CI** visibly straddles the dashed zero line.
- **Table 3** is readable at full width and free of Gate terminology.

## 19. Human-reader test

Each answer was located in the final PDF. All eighteen are answerable from a
single identifiable location.

| # | Question | Found in | Clarity |
|---|---|---|---|
| 1 | Why is the problem surprising? | Abstract p1; §1 ¶1–2, p1 | immediately clear |
| 2 | What are the two NAPI contexts? | §2.1, p2 | immediately clear |
| 3 | What does receive steering solve? | §3.1, p3 | immediately clear |
| 4 | What does it leave unsolved? | §3.1, p3 | immediately clear |
| 5 | Why can P2 not pass P1? | §2.3, p3 | immediately clear |
| 6 | What is a premature poll? | §1 ¶4, p1 (definition); §3.2, p3 | immediately clear |
| 7 | What is an empty poll? | §3.3, p5 | immediately clear |
| 8 | What did the wake mechanisms change? | §3.2, p4 | immediately clear |
| 9 | Why were those changes insufficient? | §3.3, p5 | immediately clear |
| 10 | What does `wg_steal` do? | §4.3, p8; Figure 6, p9 | immediately clear |
| 11 | What does four bound? | §4.5, p8 | immediately clear |
| 12 | Why are +4.15% and +1.96% both present? | §5.2, p10 | immediately clear |
| 13 | What was the saturated absolute operating point? | §5.3, p10 | immediately clear |
| 14 | What did the saturated confirmation show? | §5.3, p10; Table 3, p11 | immediately clear |
| 15 | What did the matched-load confirmation show? | §5.4, p10; Table 3, p11 | immediately clear |
| 16 | Why is the matched-load result valuable? | §5.4, p10 | immediately clear |
| 17 | Why do the campaigns not prove a saturation threshold? | §5.5, p11 | immediately clear |
| 18 | What remains before production use? | §5.6, p11–12; §7, p13 | immediately clear |

No answer required searching across sections. Questions 6 and 8 were the two
that this pass improved: the premature-poll definition and the wake-mechanism
description had each been stated twice in near-identical words, which made the
second statement read as new information; the paper now defines each once, at
first use.

## 20. Remaining non-blocking issues

1. **Float-file numbers differ from rendered figure numbers** for the four
   middle figures, because document order and float-file order are not the same.
   The rendered numbering is correct and ascending; the planning documents use
   the file numbering. Anyone reading an audit alongside the PDF should map by
   figure content. No change is warranted.
2. **The matched-load figure sits two pages after its first reference.** Forced
   by float geometry; explained in §16. Acceptable.
3. **Counter-descriptiveness is stated three times** rather than the master
   plan's target of one, in three different registers and for three different
   local purposes. Explained in §11. Removing either surviving statement would
   weaken the paper.
4. **Two overfull hboxes remain in the CCS concepts block**, 3.24 pt and
   1.55 pt. This block is auto-generated from protected `\ccsdesc` metadata and
   carried the same overflow in v2. Fixing it would mean editing protected front
   matter.
5. **The wake-cost figure's panel (a) axis reads `wasted polls`** while the
   prose uses `empty poll`. Resolved in the caption by naming the axis as the
   counter's name, which Contract D permits. A future asset revision could
   relabel the axis, but that would break the byte-identical rebuild guarantee
   and was out of scope here.
6. **`microtype` is loaded but Tectonic's XeTeX build applies only a subset**
   of its features. Not a defect; noted so a later `pdflatex` build is not
   mistaken for a regression.

## 21. Rollback hash

`paper/v2-release-candidate` at `e1fbd33e898bc6ca538fd19febccd9cdceab896e` is a
complete, audited, releasable 15-page paper. Abandoning v3 costs nothing
scientific: no experiment was re-run, no datum changed, no analysis recomputed.
All v2 figure assets and plotting scripts remain in the tree and were verified
to rebuild byte-identically on the figures branch.

Individual stages can also be reverted: the figure rebinding is one commit
(`9aeb8a9`), as risk R12 requires.

---

*Integration Agent, v3 integration pass. No raw experimental data, analyzer
output, kernel implementation, historical `report/` file, v2 branch, or v2
figure asset was modified. `paper/reference.bib` is unchanged; no compile defect
required a bibliography correction.*
