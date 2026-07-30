# V3 Reader-Comprehension Review — Agent 2

**Reviewer role.** Reader comprehension, plain technical English, section value,
information architecture.
**Base.** `origin/paper/v2-release-candidate` = `e1fbd33e898bc6ca538fd19febccd9cdceab896e`
(`docs: record v2 release audit`).
**Branch.** `paper/v3-comprehension-review` (worktree
`../wireguard-paper-v3-comprehension-review`).
**Build.** `make -C paper` with `tectonic`. Compiles clean; 15 pages
(13 pages of body, 1.5 pages of references).
**Authority.** This pass identifies problems. It does not edit the paper.

**Reader model assumed throughout.** A competent systems reader: knows OS basics,
networking, queues, threads, cores, packet processing. Does **not** know WireGuard
internals, NAPI, softirq, `ptr_ring`, per-peer ordered delivery, the NAPI `missed`
bit, core-equivalents, sign-flip tests, bootstrap intervals, Holm adjustment,
Gate A/Gate B, or this internship's chronology.

**Measured shape of the paper.**

| Unit | Body words | Notes |
|---|---|---|
| Abstract | 200 | 13 unglossed technical terms |
| 1 Introduction | 665 | includes 5 contribution bullets |
| 2 Background | 1,039 + 307 caption | 6 subsections, 3 figures |
| 3 Design | 1,580 | 7 subsections, 1 table |
| 4 Evaluation | 2,232 + 485 caption | 10 subsections, 5 figures, 2 tables |
| 5 Related Work | 423 | 4 paragraphs |
| 6 Conclusion | 269 | |
| **Total** | **~7,950** | median sentence 16 words; only 11 sentences over 30 words |

The median sentence is 16 words. **Difficulty in this paper is not sentence
length.** It comes from four other sources, in descending order of damage:
undefined compound nouns, one unresolved referent (which NAPI?), caveat
saturation, and results delivered three times before the reader reaches the
experiment that produced them.

---

## 1. First-Read Comprehension Test

Answered from memory after one pass through the rendered PDF, without consulting
any review document.

| # | Question | Verdict | What actually happened on the first read |
|---|---|---|---|
| 1 | What problem did the project begin with? | **Partially clear** | The paper opens on a mechanism ("WireGuard's receive path combines two orderings"), not a problem. I could state the mechanism after one read; I could not state what was originally *wrong* — slow single-tunnel throughput? high CPU? latency? The nearest answer is assembled from §2.4 ("softirq near one core-equivalent") and §4.2 (4.1 Gb/s on one core), which arrive on pages 3 and 8. Figure 2's disclaimer "This is the reasoning, not a chronology" removes the narrative without putting a problem statement in its place. |
| 2 | What does receive steering solve? | **Immediately clear** | Spreads *distinct* tunnels (distinct outer UDP flows) across hardware receive queues and therefore cores. §2.4 and §4.2 both land this. |
| 3 | What does it not solve? | **Immediately clear** | It cannot split one tunnel: one fixed outer five-tuple hashes to one queue. Stated four times (§2.4, §4.2, Fig 4 caption, Related Work) — clear, and over-stated. |
| 4 | What is execution-order inversion? | **Immediately clear** | Completion order of decryption differs from arrival order. Intro ¶2 + §2.3 + Figure 1b is the paper's strongest teaching sequence. |
| 5 | Why can P2 not pass P1? | **Partially clear — the given reason is circular** | §2.2: "doing so would violate the delivery order maintained by this WireGuard receive path." That says ordering is preserved because ordering must be preserved. The paper never gives the *reason* WireGuard maintains per-peer arrival order. A reader who wonders "could WireGuard just deliver out of order?" gets no answer anywhere in 13 pages. |
| 6 | What is a premature poll? | **Clear after rereading — and the terminology collides** | Three names are used for closely related things and their relationship is never stated: *premature poll* (12 uses, the causal framing, defined in §2.5 on page 4), *wasted poll* (10 uses, the measured fraction, §4.3), *empty poll* (8 uses, "receive-poll invocations returning zero", §4.4). Are all polls returning zero premature? No — §3.2 says an empty queue is a *distinct* condition, so some zero-return polls are not inversion-related at all. The paper never says whether the 27% "wasted" figure includes empty-queue polls. I had to reread §2.5, §3.2 and §4.4 together to work this out. |
| 7 | What did `wg_supp` change? | **Unclear** | §3.3 ¶1 depends entirely on NAPI's `missed` bit, which is used at §3.2 (page 5) before being explained at §3.3 (page 6), and is never explained *as a concept* — only as a bit that gets cleared and restored. For the stated reader model, the paragraph is unreadable: clears MISSED, barrier, recheck, restore. I could recite it; I could not have explained it to someone else. |
| 8 | What did `wg_headwake` change? | **Partially clear** | The idea ("only wake the poll for the packet it is actually waiting on") is graspable; the paragraph buries it under "the poll publish the packet on which it is blocked", "compares the published pointer but never dereferences it", and "three elements form a two-sided protocol against lost wakeups". The one-line summary in Table 1 is clearer than the prose. |
| 9 | Why were those changes insufficient? | **Immediately clear** | The paper's single best passage. The events were removed; the events were cheap (0.02 CE total); the real interval is 35–94 µs. §2.5 + Figure 2 + §4.4 land this cleanly. |
| 10 | What does `wg_steal` do? | **Immediately clear** | When ordered delivery hits an incomplete head, the CPU currently running the poll pulls up to *k* jobs off the shared decrypt ring and decrypts them itself. Figure 3 does the work. |
| 11 | What does the value four mean? | **Clear after rereading** | §3.6 is well aimed but self-undermining in sequence: sentence 2 says a pass consumes "at most four jobs"; three sentences later a poll "can therefore steal more than four jobs in total." Reading the second half rewrites the first half. The same clarification is also in Figure 3's in-figure note and its caption — three statements of one bound, and I still had to reread. |
| 12 | What did the saturated experiment show? | **Immediately clear** | +1.96% throughput, −3.66% total busy CPU, both co-primary, both favorable. Table 3 and Figure 7 are excellent. |
| 13 | What did the matched-load experiment show? | **Clear on the number, unclear on the setup** | −1.17% CPU, CI95 [−0.245, +0.134] CE, 3/8 blocks favorable, not detected. But *why 3.8 Gb/s* is never justified, and the reader cannot judge how far below saturation that is (see #14). |
| 14 | Why are those results different? | **Partially clear — blocked by one missing number** | §4.9 argues the payoff appears where the pinned core has least headroom, and supports it with 0.99 CE vs 0.81–0.86 CE softirq. That part works. But **the paper never states Gate A's absolute throughput.** It reports only "+0.0818 Gb/s, or 1.96%", from which the reader must divide to recover a ≈4.17 Gb/s baseline. The entire cross-regime argument is "3.8 is below the ceiling" and the ceiling is never printed. A reader cannot tell whether 3.8 Gb/s is 91% or 45% of saturation. |
| 15 | What is still unknown? | **Immediately clear** | Fairness, softirq duration, latency, production safety, other NICs/kernels, whether saturation is causal. Stated in §3.7, §4.10, the conclusion, the abstract, the intro, and five figure captions — clear, and by a wide margin the most repeated content in the paper. |

**Score: 7 immediately clear, 3 clear after rereading, 4 partially clear, 1 unclear, 0 misleading in the strict sense.**

**Two near-misleading items, recorded separately.**

- **"Gate A" / "Gate B".** The word "gate" carries two unrelated meanings inside
  Section 4. Gate A/B name the two confirmation campaigns; "validity gates",
  "dmesg gates", and "the predeclared 5% absolute and 1.5% paired gates" name
  pass/fail checks. §4.8 opens "The matched-load confirmation (Gate B)…" and
  three sentences later says "All validity gates passed." On first read I took
  "Gate A" to mean a quality gate the work had to clear. **The term "Gate" is
  never defined anywhere in the paper** — it appears first at §4.7 in
  parentheses and is simply assumed. It is internship-internal vocabulary that
  survived into the paper.
- **+4.15% vs +1.96%.** §4.6 reports budget four at +4.15% throughput; §4.7
  reports the confirmed effect at +1.96%. The paper explains the *status*
  difference ("the sweep neither proves global optimality nor supplies the final
  effect estimate") but never the *magnitude* difference. A reader who
  remembers page 9 will carry 4.15% as the headline and be confused on page 10.
  One sentence — the sweep was unpaired, n=5, 20-s windows, so its point
  estimate is not comparable to the paired 30-s confirmation — closes this.

**The paper's failure mode, stated once.** It fails question 14, its own
headline interpretive claim, because a number the reader needs (saturated
throughput ≈ 4.17 Gb/s) exists only as a percentage of an unstated base. It
also fails question 7 outright for the declared reader model. Everything else
that is hard is hard because of vocabulary, not because of reasoning.

---

## 2. Terminology-Introduction Audit

Page numbers are rendered PDF pages. "Defined before use?" asks whether the
reader meets a usable definition *at or before* the first occurrence in reading
order — which includes figure captions, since floats displace text.

| Term | First occurrence | Defined before use? | Current definition | Difficulty | Recommended first-use wording |
|---|---|---|---|---|---|
| receive queue | Intro ¶3, p1 | Partly — §2.1 p2 defines it one page later | "A modern NIC exposes several hardware receive queues" | Low | Fine once §2.1 precedes it; move the concept ahead of the Intro's use or accept the forward gap. |
| receive steering | §2.4 p3 | Yes | "Flow hashing distributes distinct flows across receive queues and cores" | Low | "Receive steering is how the NIC decides which receive queue — and so which CPU — handles a packet." |
| flow hash / outer five-tuple | Intro ¶3, p1 | **No** — "outer five-tuple" is used on p1 and only explained at §2.4 p3 | "steering acts on the *outer* UDP flow… the default address-only hash" | Medium | At first use: "The NIC hashes the packet's outer UDP header — for WireGuard, the tunnel's own source/destination address and port, not the encrypted traffic inside. We call that the outer five-tuple." |
| NAPI | Abstract, p1 | **No** — abstract; §2.1 p2 defines it | "Linux drains receive events with NAPI: after an interrupt schedules a NAPI instance, the driver normally keeps further interrupts masked while its poll method processes a batch" | Medium | "Linux processes received packets in batches through NAPI, a polling mechanism the driver enters after an interrupt instead of taking one interrupt per packet." |
| softirq | Abstract, p1 | **No** — abstract; §2.1 p2 glosses it as "software interrupt context" | "NAPI processing usually runs in software interrupt context and the poll method cannot sleep" | Medium | "NAPI normally runs in Linux's non-sleeping software-interrupt context, called softirq context. Code there cannot block and delays every other softirq on that CPU." |
| **which NAPI (driver vs per-peer)** | §2.2 p2, "the tunnel's RX/NAPI poll" | **No — never stated in prose anywhere** | *(none)* | **Critical** | See §5.1. The paper needs one sentence: "WireGuard registers its own NAPI instance per peer. There are therefore two polls on this path: the NIC driver's, which delivers the encrypted UDP packet, and WireGuard's per-peer poll, which delivers decrypted packets to the stack. Everything below concerns the second." |
| receive poll | Intro ¶2, p1 | No — used before the NAPI/poll model exists | implicit | Medium | Introduce only after the two-NAPI sentence above; then "receive poll" unambiguously means WireGuard's per-peer poll. |
| WireGuard device | §2.1 p2, "shared by the WireGuard device" | **No — never defined** | *(none)* | Medium | "A WireGuard device is one `wg0`-style interface. One device can carry many peers, and they share its decrypt ring — which is why a stolen job need not belong to the blocked peer." This single sentence also pre-answers the §3.4 and §3.7 surprise. |
| device-wide decrypt ring | Abstract, p1 | **No** | §2.1 p2: "The same packet is also published to a device-wide decrypt ring shared by the WireGuard device" | Medium | "One queue of pending decrypt jobs per WireGuard device. Any worker on any CPU takes the next job; the ring does not preserve order and does not reserve a packet for a particular worker." |
| cryptographic workqueue | §3.1 p5 | Yes, in place | "The ring feeds per-CPU workers from WireGuard's cryptographic workqueue" | Low | Acceptable; add "a Linux workqueue is a pool of kernel threads that run queued work items" only if space allows. |
| decrypt worker | §2.1 p2 | Yes | "Per-CPU *decrypt workers* consume that ring in parallel, authenticate and decrypt packets" | Low | Good as written. |
| per-peer ordered queue | Abstract, p1 | **No** | §2.1 p2: "a data packet enters a *per-peer ordered queue* in arrival order" | Medium | "Each peer also has a list of its own packets in the order they arrived. This list decides the order packets may leave WireGuard; it is not where decryption happens." |
| device ring **vs** ordered queue | §2.1 p2 | Yes, but weakly | "The ring supplies decrypt jobs; the per-peer queue records the order in which packets may leave." | Medium | Keep this sentence — it is the best one-liner in the paper — but state it *first*, as the topic sentence of §2.1 ¶2, not last. See sample rewrite 7.3. |
| ordered head | Abstract, p1 | **No** | §2.2 p2: "the *ordered head*, the next packet the queue may release" | Medium | "The ordered head is the oldest packet the peer has not yet delivered. Nothing behind it can leave until it does." |
| UNCRYPTED / CRYPTED / DEAD | §2.1 p2 | Yes | "marked UNCRYPTED… mark each one CRYPTED, or DEAD on failure" | Low | Good. Consider one clause: "a packet is UNCRYPTED until a worker finishes with it, then CRYPTED, or DEAD if authentication failed." |
| execution-order inversion | Intro ¶2, p1 | Yes — the intro defines it on the spot | "We call this mismatch an *execution-order inversion*" | Low | Best-taught term in the paper. Keep the P1/P2 example ahead of the name. |
| premature poll | Abstract, p1 | **No** | §2.5 p4: "a completed non-head packet wakes the poll, which runs, finds the head still UNCRYPTED, and delivers nothing" | **High — three competing names** | Pick one name and define it once: "A *premature poll* is a run of the receive poll that finds the head still undecrypted and delivers nothing. We measure them as the fraction of poll invocations that return zero." Then use "premature poll" everywhere and retire "wasted" and "empty". If the measured population genuinely differs from the conceptual one (it does — empty-queue polls also return zero), say so in that same place, in one clause. |
| wasted poll | Intro ¶4, p1 | **No** | never distinguished from the above | High | Retire, or define as "the measured proxy". |
| empty poll | Abstract, p1 | **No** | §4.4 p8: "receive-poll invocations returning zero" | High | Retire, or define as above. |
| missed bit | §3.2 p5 | **No** — used at §3.2, explained at §3.3 p6, never explained conceptually | "a concurrently completed non-head packet may have set NAPI's MISSED bit. Leaving the bit set immediately reschedules the poll" | **High** | "If a packet completes while the poll is already running, NAPI records that fact in a MISSED flag and reruns the poll rather than losing the wake-up. Under an inversion that rerun finds the same undelivered head." Place this *before* §3.2's counter list. |
| core-equivalent (CE) | Abstract, p1 | **No — and this is the paper's primary unit** | §2.6 p4: "One core-equivalent represents one CPU core busy continuously over the measurement interval" — after **8 prior uses** (abstract ×2, intro ×3, §2.4, §2.5, Fig 2) | **High** | "One core-equivalent (CE) is the CPU time one fully busy core produces over the measurement window. 4 CE is four saturated cores, or the same total spread over more." Must appear before its first numeric use. |
| paired block | Abstract, p1 | **No** | §4.1 p8: "Each final campaign randomizes the four treatments within a block and analyzes within-block contrasts" | Medium | "A block runs every treatment close together in time, in a fresh random order. Comparing treatments inside one block removes drift the whole block shares." The existing §4.1 sentence says this well but is 40 words long and arrives on page 8. |
| sign-flip test | §4.1 p8 | Partly | "exact two-sided sign-flip tests on paired block differences" | Medium | "We test each paired difference by flipping the signs of the block differences in every possible combination and asking how often chance alone produces a mean this large. With 12 blocks that is 4,096 combinations, so the smallest reachable two-sided p value is 0.000488." That last clause also retires "resolution floor". |
| bootstrap confidence interval | §4.1 p8 | Partly | "10,000-resample paired bootstrap confidence intervals with the analyzer's fixed seed" | Medium | "We resample the 12 block differences with replacement 10,000 times and report the middle 95% of the resulting means." |
| Holm adjustment | §4.1 p8 | Yes, well | "Holm adjustment, which controls the chance that any one of several secondary comparisons is a false positive" | Low | This gloss is already correct and plain. Model for the other three. |
| descriptive counter | Intro ¶5, p2 | **No** | §3.2 p5: "intentionally lightweight, racy integer accumulators" | Medium | "These counters are plain integers updated without locking. They can be off by a little under concurrency, so we use them for ratios and orders of magnitude, never as a tested result." Say it once, here. |
| inferential endpoint | §3.2 p5 | **No — never defined, used twice** | *(none)* | Medium | Replace both uses with "a result we test statistically". The term adds nothing the plain phrase does not. |
| endpoint hierarchy | Intro contribution bullet 4, p2 | **No — appears once, never defined** | *(none)* | Medium | Either delete from the bullet or say what it means: "each campaign declared in advance which endpoints were primary." §4.1's "Experimental hierarchy" paragraph is the definition; it arrives six pages later. |
| co-primary endpoint | Abstract, p1 | **No** | §4.1 p8: "declares throughput and total busy CPU as co-primary endpoints" — states the fact, not the meaning | Medium | "We declared two primary endpoints before running: throughput and total busy CPU. Both had to move favorably for the campaign to count as a success." |
| matched load | Abstract, p1 | **No** | §4.8 p11: cap calibrated to hit 3.8 Gb/s | Medium | "In the second campaign we hold delivered traffic fixed across treatments, so that a CPU difference cannot be explained by one treatment simply carrying more bytes." That is the *reason* for the design, which the paper never gives. |
| saturation / saturated | Abstract, p1 | **No** | never defined; nearest is §4.7 "where RX/softirq processing approaches one core-equivalent" | **High** | Define once against a number: "We call the uncapped single-tunnel load *saturated* because the one receive core it pins runs at 0.99 CE softirq and throughput stops at about 4.2 Gb/s." Then "processing limit", "service ceiling", "throughput ceiling", "uncapped ceiling" and "headroom" all collapse into one term. |
| stealing pass | Abstract, p1 | **No** | §3.4/§3.6 p6–7 | Medium | "One pass = one entry into the steal loop, bounded at k successful pulls. A single poll may enter the loop more than once." Currently stated three times (Fig 3 note, Fig 3 caption, §3.6) and still needs a reread. |
| validity gate | §4.1 p8 | Partly | "the analyzer rejects incomplete blocks or failed validity gates" | Medium | Keep, but rename **Gate A/Gate B** so "gate" has one meaning. |
| Gate A / Gate B | §4.7 p10 | **No — never defined** | *(none)* | **High** | Retire. Use "saturated campaign" and "matched-load campaign" — the paper already uses those names in §4.1 and they are self-explanatory. |
| resolution floor | §4.7 p10 | **No — appears once** | *(none)* | Medium | Replace with the plain fact: "0.000488 is the smallest two-sided p value 12 paired blocks can produce." |
| service ceiling / processing limit / throughput ceiling / headroom | Abstract, p1 | **No — five names for one idea** | *(none)* | **High** | One name. "Processing limit" is the clearest of the five and already the most used (5×). |
| source-level safety argument | §3.5 p7 | **No — appears once** | *(none)* | Low | "This argument comes from reading the code, not from a proof or a model checker." |
| load-comparable window | §4.4 p8, Fig 5 | **No — the "documented rule" is not in the paper** | *(none)* | Medium | Either state the rule in one clause or say "windows carrying comparable load (rule in the artifact)". As written the reader is pointed at documentation they do not have. |
| spread-guaranteed rerun | §4.5 p9 | **No — appears twice, never explained** | *(none)* | Medium | Say what was guaranteed: "a rerun in which each delay setting was guaranteed three separate repetitions" (or whatever it in fact means — the reader cannot tell). |
| cold window | §4.4 p8 | **No** | *(none)* | Medium | "windows recorded before the receiver reached steady state". |
| per-cell provenance | §4.4 p8 | **No** | *(none)* | Medium | Replace with "the prespecified rule for which window each cell contributes". |
| descriptive vs inferential | §4.1 p8 | Partly | "Mechanism studies and the steal-budget sweep are exploratory or descriptive" | Medium | One sentence up front: "Two campaigns were prespecified and are tested statistically. Everything else in this section is exploratory or descriptive: it shows what the mechanism does, not that an effect is real." Then most of the 20+ individual "descriptive" tags become unnecessary. |

**Terminology summary.** 18 of 41 tracked terms are used before any definition
the reader can act on. Five of those are in the abstract. Three problems are
structural rather than local:

1. **Three names for one poll** (premature / wasted / empty), relationship never stated.
2. **Five names for one ceiling** (processing limit / service ceiling / throughput ceiling / uncapped ceiling / headroom).
3. **Five names for one experiment** (campaign 19× / confirmation 21× / regime 8× / Gate 9× / experiment 15×), plus "study" and "sweep" for the exploratory ones.

None of these is a scientific error. Each one costs the reader a reread.

---

## 3. English-Difficulty Audit

Selection criterion is not length. The median sentence is 16 words and only 11
sentences exceed 30 words. These are the 22 sentences that cost the most
comprehension per word, ordered by damage.

Every rewrite below preserves the scientific content; where a nuance is at risk
I say so explicitly.

---

**D1.** `abstract.tex:4` — Abstract
> "The wake mechanisms cut premature polls from about 27\% to 13--15\%, yet direct accounting found that measured empty polls totaled only about 0.02 core-equivalents (CE)."

*Why difficult.* "The wake mechanisms" is a definite reference to something the
reader has never met — `wg_supp` and `wg_headwake` are never named in the
abstract. "Premature polls", "empty polls" and "core-equivalents" are all
undefined, and the sentence silently switches from the first name to the second
as if they were the same thing.

*Rewrite.* "We first tried to remove those wasted polls with two wake-side
changes. They worked — the wasted fraction fell from about 27% to 13–15% — but
direct measurement showed the whole population of wasted polls cost only about
0.02 core-equivalents (CE), where 1 CE is one fully busy core."

*Nuance risk.* None. The rewrite adds the CE gloss and names the negative
result more plainly.

---

**D2.** `abstract.tex:6` — Abstract
> "This shifted the investigation to the longer incomplete-head interval."

*Why difficult.* "Longer" than what? The comparison is to the ~1.2 µs empty
poll, a number the abstract never gives. The reader is asked to hold a
comparative with no second term.

*Rewrite.* "That sent us to a longer-lived problem: the tens of microseconds
during which delivery sits behind a head that has not finished decrypting."

*Nuance risk.* None.

---

**D3.** `abstract.tex:19` — Abstract
> "Their cross-regime pattern is consistent with a detectable payoff as the pinned receive path approaches its processing limit, but it establishes neither a threshold, a causal saturation effect, nor a formal interaction."

*Why difficult.* Five abstract nouns in 32 words ("cross-regime pattern",
"detectable payoff", "processing limit", "causal saturation effect", "formal
interaction"), and the second clause is a three-item legal disclaimer of things
the reader has not yet been told anyone might claim. This is the most
AI-academic sentence in the paper.

*Rewrite.* "Taken together the two results fit a simple reading: stealing pays
off when the single receive core has little spare capacity. We cannot prove
that reading. The two campaigns differ in more than load, so we did not test
saturation as a cause."

*Nuance risk.* Low. "Threshold" is dropped; it is the weakest of the three
denials and is stated again in §4.9 where it belongs. Confirm with the
scientific reviewer that dropping "threshold" from the abstract is acceptable.

---

**D4.** `03-background-motivations.tex:74` — §2.2
> "A completed follower cannot pass an incomplete head because doing so would violate the delivery order maintained by this WireGuard receive path."

*Why difficult.* Circular. The clause after "because" restates the clause
before it. The reader asks "why is order maintained?" and gets "because order
is maintained."

*Rewrite.* "A packet that has finished decrypting still cannot go out ahead of
an unfinished head: WireGuard delivers each peer's packets to the network stack
in the order they arrived, and this poll is the only thing that removes them
from the queue."

*Nuance risk.* The rewrite states the design fact rather than justifying it.
If a real justification exists (replay-window handling, application ordering
expectations), one clause here would answer first-read question 5 outright.
Flag for the technical reviewer — this is a content gap, not just wording.

---

**D5.** `04-contributions.tex:34` — §3.1 final paragraph
> "This is the execution-order inversion of Section~\ref{sec:background-inversion}, seen from the implementation side: when worker completion order and arrival order differ, an invocation of the NAPI consumer can reach an incomplete head and make no delivery progress while decrypt jobs may still remain pending in the shared device ring."

*Why difficult.* 48 words, the longest in the paper, and it announces itself as
a repeat. The reader has now been given this exact statement four times
(intro ¶2, §2.3, Figure 1 caption, here).

*Rewrite.* Delete. If a bridge is needed: "Restated at the implementation
level: the poll can reach an UNCRYPTED head while jobs are still pending in the
ring. That is the state the rest of this section acts on."

*Nuance risk.* None — nothing here is new.

---

**D6.** `04-contributions.tex:55` — §3.2
> "Additional counters classify the head state against the NAPI \textsc{missed} bit and record work-stealing pulls, unblocking passes, and zero-pull dry runs."

*Why difficult.* Uses MISSED a page before it is explained, then adds three
unexplained counter names ("unblocking passes", "zero-pull dry runs") that
appear nowhere else in the paper. Pure artifact bookkeeping.

*Rewrite.* "Further counters record how many jobs stealing pulled and how often
a pass found nothing to pull."

*Nuance risk.* None. The dropped names are not used in any result.

---

**D7.** `04-contributions.tex:69-78` — §3.3, `wg_supp` paragraph
> "When a poll is about to complete with an \textsc{uncrypted} head, a concurrently completed non-head packet may have set NAPI's \textsc{missed} bit. Leaving the bit set immediately reschedules the poll, which observes the same incomplete head and does no useful work. The suppression path clears \textsc{missed}, executes an ordering barrier, and rechecks the head."

*Why difficult.* The whole paragraph is written for someone who already knows
NAPI's rescheduling protocol. Three consecutive sentences with no plain-language
anchor. This is the paragraph that made first-read question 7 fail.

*Rewrite.* "NAPI has a MISSED flag: if a packet completes while the poll is
already running, the kernel sets it so the poll is rerun rather than losing the
wake-up. Under an inversion that rerun is pointless — it finds the same
undecrypted head. `wg_supp` clears MISSED before the poll finishes. Because a
packet could complete in the instant between the clear and the exit, it then
rechecks the head and puts MISSED back if the head became ready."

*Nuance risk.* None; the barrier is implied by "in the instant between". If the
barrier must be named for correctness, add ", with a memory barrier between,"
— but the barrier detail belongs in §3.5 with the rest of the ordering
argument, not here.

---

**D8.** `04-contributions.tex:86-89` — §3.3, `wg_headwake` paragraph
> "Three elements form a two-sided protocol against lost wakeups: store-release state publication, a full barrier, and the poll's publish-then-recheck sequence. Together they prevent a gating race from leaving the NAPI instance unscheduled after its head becomes deliverable."

*Why difficult.* "Two-sided protocol against lost wakeups", "store-release
state publication", "gating race" — three compound nouns in two sentences, none
defined. The reader cannot tell whether this is a claim, a design, or a proof.

*Rewrite.* "Gating creates a risk: if the producer decides not to wake the poll
at the same moment the poll decides to stop, the peer could stall with a ready
head. Three things prevent that — the producer publishes the completed state
before checking, there is a barrier between, and the poll publishes what it is
waiting for and then rechecks. Whichever side loses the race, one of them sees
the other's write."

*Nuance risk.* Low. The last sentence is the actual argument and is currently
missing; the paper asserts the protocol works without saying why.

---

**D9.** `04-contributions.tex:153` — §3.5
> "These properties provide a source-level safety argument for exclusive ring ownership and order preservation. They are not a formal proof of all lifetime, scheduling, or cross-version properties."

*Why difficult.* "Source-level safety argument" appears once and is never
defined; "all lifetime, scheduling, or cross-version properties" is a
disclaimer listing three categories the reader had not considered.

*Rewrite.* "This argument comes from reading the code, not from a proof. It
covers ring ownership and delivery order; it says nothing about object
lifetimes, scheduling behaviour, or other kernel versions."

*Nuance risk.* None.

---

**D10.** `04-contributions.tex:186-189` — §3.7
> "The uncapped campaign detected a payoff from that trade; the matched-load campaign did not. That split suggests the trade repays itself where the RX/softirq path is already close to its processing limit, but the comparison is descriptive rather than causal."

*Why difficult.* This is the cross-regime interpretation, stated in the *Design*
section, before either campaign has been described. The reader meets the paper's
most delicate claim with no evidence in hand, and meets it for the third time
(abstract, intro, here) before §4.9 states it a fourth time.

*Rewrite.* Delete from §3.7. Keep only the limitation the subsection owns:
"The prototype trades waiting for synchronous work in softirq context. That
trade creates three limitations."

*Nuance risk.* None — §4.9 is the correct and sufficient home.

---

**D11.** `05-evaluation.tex:57-60` — §4.1, Paired blocks
> "Pairing matters because a bare-metal receiver drifts over a multi-hour campaign: comparing treatments inside a block, where all four run close together in a newly shuffled order, cancels drift that the block shares, which comparing pooled per-treatment means would not."

*Why difficult.* 40 words, one colon, three subordinate clauses, and the
payload ("cancels drift") is in the middle. The explanation is *correct and
valuable* — it is one of the few places the paper explains a statistical choice
in plain terms — but it is one sentence too dense.

*Rewrite.* "A bare-metal receiver drifts over a multi-hour campaign. A block
runs all four treatments close together in a freshly shuffled order, so drift
affects them roughly equally and cancels when we subtract within the block.
Pooling per-treatment means across the whole campaign would not cancel it."

*Nuance risk.* None.

---

**D12.** `05-evaluation.tex:47-53` — §4.1, Experimental hierarchy
> "Mechanism studies and the steal-budget sweep are exploratory or descriptive, and budget selection is kept separate from both confirmations. Each confirmation declares its endpoints before the run."

*Why difficult.* "Exploratory or descriptive" — the reader does not know these
are distinct categories, nor which is which. "Declares its endpoints before the
run" states a procedure without saying why prespecification matters.

*Rewrite.* "This section contains two kinds of experiment. Two campaigns were
planned in advance, down to which numbers would count as the result, and are
tested statistically; those are the claims. Everything else — the mechanism
studies and the budget sweep — is exploratory. It shows what the mechanism does
and how we picked a parameter, and we do not draw statistical conclusions from
it. We fixed the budget before either campaign so that selection could not
contaminate the confirmation."

*Nuance risk.* None; this is the same content, sequenced.

---

**D13.** `05-evaluation.tex:167-168` — §4.4
> "After excluding cold windows according to the prespecified per-cell provenance, a measured wasted poll occupied approximately 1.14--1.36 us."

*Why difficult.* "Cold windows" and "prespecified per-cell provenance" are both
undefined; "provenance" is being used to mean "selection rule", which is not
what the word normally means.

*Rewrite.* "Excluding windows recorded before the receiver reached steady
state — by a rule fixed in advance — one wasted poll took about 1.14–1.36 µs."

*Nuance risk.* None, provided "cold window" really does mean pre-steady-state.
Confirm with the technical reviewer; the paper gives the reader no way to check.

---

**D14.** `05-evaluation.tex:170-172` — §4.4
> "The lower endpoint comes from a non-cold, lower-volume window retained only for per-poll timing; the aggregate comparison uses the load-comparable windows in Figure~\ref{fig:wake-cost}c."

*Why difficult.* Three qualifiers stacked ("non-cold, lower-volume, retained
only for"), and it defends a methodological choice the reader did not
challenge. This is artifact-provenance detail sitting in the middle of a
results paragraph.

*Rewrite.* Move to the figure caption or the artifact appendix. If it must
stay: "The 1.14 µs end comes from a lighter-traffic window we kept only for
per-poll timing; the aggregate numbers use windows carrying comparable load."

*Nuance risk.* None if the caption keeps it. Removing it entirely would weaken
reproducibility — keep it somewhere.

---

**D15.** `05-evaluation.tex:189-191` — §4.5
> "We use the spread-guaranteed rerun with three 30-s repetitions at native, 5-us, and 10-us decrypt delay."

*Why difficult.* "Spread-guaranteed rerun" appears twice in the paper and is
never explained. The reader cannot tell what was guaranteed, why a rerun was
needed, or whether the first run was discarded.

*Rewrite.* Whatever it means, say it: "We use the rerun in which every delay
setting was guaranteed three separate repetitions, at native cost, 5 µs, and
10 µs."

*Nuance risk.* If the rerun replaced an earlier flawed run, saying so is a
strength, not a weakness. Currently the reader is left with an unexplained
"rerun" and may assume the worst.

---

**D16.** `05-evaluation.tex:262-264` — §4.7
> "All 12 blocks were favorable and the exact test reaches its two-sided resolution floor, $p=0.000488$."

*Why difficult.* "Resolution floor" appears once in the paper and is never
defined. The reader is being told the p value is at a boundary without being
told what boundary.

*Rewrite.* "All 12 blocks were favorable, which gives the smallest p value 12
paired blocks can produce, $p = 0.000488$."

*Nuance risk.* None — this is strictly clearer, and it is the honest reading.

---

**D17.** `05-evaluation.tex:314-317` — §4.8
> "These values are far inside the predeclared 5\% absolute and 1.5\% paired gates. The artifact set contains 1,280 unique block/position/CPU tuples, exactly 32 raw \texttt{iperf3} JSON files, no Sockperf file, and no relevant dmesg record."

*Why difficult.* The second sentence is a file manifest in the main text. "1,280
unique block/position/CPU tuples" means nothing to a reader (it is 8 blocks × 4
positions × 40 CPUs, which the reader must reconstruct). "No Sockperf file"
references a tool introduced two pages later in §4.10.

*Rewrite.* "These are far inside the 5% absolute and 1.5% within-block limits we
fixed in advance. Per-CPU snapshots are complete for all 32 runs, the latency
probe is absent as intended, and the kernel logged nothing relevant."

*Nuance risk.* Low, and the exact counts belong in the artifact appendix where
a replicator will look for them. State the reproducibility consequence: a
replicator checking artifact completeness needs the tuple count, so it must
survive somewhere.

---

**D18.** `05-evaluation.tex:365-370` — §4.9
> "This pattern tracks the pinned RX/softirq core nearing its service ceiling: the stolen work appears to pay off where that core has least headroom. It does not formally establish a saturation-by-treatment interaction: the campaigns have different load controls, block counts, durations, and diagnostic settings. Nor does it establish saturation as the cause of the different estimates or an exclusive operating threshold for the treatment."

*Why difficult.* Three sentences, two colons, and four distinct denials
("not a formal interaction", "not a cause", "not an exclusive threshold", plus
the four confounders). "Service ceiling" is a fifth name for the processing
limit. The result is that the reader remembers the denials, not the claim.

*Rewrite.* "Stealing paid off on the core that had least room to spare. That is
the natural reading and we think it is the right one, but we cannot support it
statistically: the two campaigns differ in load control, block count, window
length, and instrumentation, so we cannot separate saturation from those. We did
not run a factorial test of load against treatment, and we do not claim a
threshold below which stealing stops working."

*Nuance risk.* None. The rewrite is the same set of claims and denials, said
once each, with the claim first.

---

**D19.** `05-evaluation.tex:391-394` — §4.10, Instrumentation
> "Gate A disables them; Gate B enables them uniformly, but only off and steal4 have comparable classifier semantics because the wake treatments also change episode formation."

*Why difficult.* "Comparable classifier semantics" and "change episode
formation" are both compound abstractions. The point — that you cannot compare
episode counts between wake and non-wake treatments because the wake changes
alter what counts as an episode — is genuinely important and genuinely buried.

*Rewrite.* "The saturated campaign runs with counters off; the matched-load
campaign runs with them on for every treatment. Even so, only *off* and *steal4*
can be compared on episode counts: the wake changes alter when an episode starts,
so their counts measure something slightly different."

*Nuance risk.* None; this is a faithful expansion.

---

**D20.** `02-introduction.tex:79-80` — Contribution bullet 4
> "It reports paired saturated and matched-load confirmations with their distinct endpoint hierarchies."

*Why difficult.* "Endpoint hierarchies" appears exactly once in the paper and is
never defined. A contribution bullet — the highest-visibility sentence type in
the introduction — is carrying an undefined term.

*Rewrite.* "It reports two paired campaigns, one saturated and one at matched
load, each with the endpoints declared before the run."

*Nuance risk.* None.

---

**D21.** `03-background-motivations.tex:141-142` — §2.5
> "These intervals are much longer than an empty poll and point to decrypt work that is pending but not yet serviced; the classifier does not identify worker scheduling as the sole cause."

*Why difficult.* Result-then-immediate-retraction in one sentence, joined by a
semicolon. The reader has to decide whether the first half survived the second.
The same pairing occurs in the intro, in Figure 1's caption, in §2.3, and in the
conclusion — five times for one caveat.

*Rewrite.* "These intervals are tens of times longer than an empty poll, and
they mark time in which decrypt work is pending but not yet done. We cannot say
how much of that is queueing, how much is worker scheduling, and how much is
the decryption itself."

*Nuance risk.* None. Say it once, here, and drop the other four.

---

**D22.** `05-evaluation.tex:30-31` — §4.1, Treatments
> "Injected decrypt delay and the earlier timer-based trigger are disabled."

*Why difficult.* "The earlier timer-based trigger" is a definite reference to a
mechanism that appears nowhere else in the paper. The reader is told something
was turned off without ever learning what it was. This is a leftover from the
project's own history.

*Rewrite.* "Injected decrypt delay is disabled." (Drop the timer trigger, or
introduce it properly in §3 if it matters.)

*Nuance risk.* None, provided the trigger genuinely plays no role. If the
artifact exposes the knob, the artifact appendix is the place to say it was zero.

---

### Cross-cutting English observations

- **Nominalization density, not clause depth, is the problem.** Typical
  offenders: "descriptive mechanism evidence", "cross-regime pattern",
  "treatment-by-saturation interaction", "load-comparable aggregate",
  "source-level safety argument", "per-cell provenance", "endpoint hierarchy",
  "resolution floor". Each one packs a verb into a noun and hides the actor.
- **Definite articles for unintroduced entities.** "The wake mechanisms"
  (abstract), "the earlier timer-based trigger" (§4.1), "the documented per-cell
  load-comparability rule" (Fig 5), "the spread-guaranteed rerun" (§4.5), "the
  five-file implementation overlay" (§4.1). Each signals to the reader that they
  missed something. They did not.
- **The formal statistical vocabulary is fine and should stay.** Sign-flip,
  bootstrap, Holm, co-primary, exact two-sided p — all belong in §4.1 and Table 3.
  The Holm gloss ("which controls the chance that any one of several secondary
  comparisons is a false positive") is already exactly right. Apply that same
  one-clause-gloss pattern to sign-flip, bootstrap, and co-primary, and the
  methodology becomes readable without losing a single formal term.

---

## 4. AI-Tone and Repetition Audit

### 4.1 Counted constructions

| Construction | Count | Where it concentrates |
|---|---|---|
| "consistent with" | 10 | abstract, intro ×2, §2.4, §2.5, §4.3, §4.4, Fig 5 caption, conclusion |
| "does not / do not / neither / nor" as a caveat | 29 | everywhere |
| "descriptive" | 14 | §3.2, §4.1, §4.5, §4.8, §4.9, §4.10, three captions |
| "mechanism" | 31 | all sections |
| "the tested …" | 10 | usually as a hedge modifier |
| "not a / not proof of / not evidence of" | 9 | §3.5, §4.10, captions |
| "therefore" | 9 | §2.3, §2.4, §4.2, §4.5, §4.7, §4.8 |
| "exploratory" | 5 | §3.6, §4.1, §4.5, §4.6, Fig 5 caption |
| "non-detection / not detected / no favorable" | 9 | abstract, intro, §4.7, §4.8 ×3, §4.9, Fig 8 ×2 |

### 4.2 The seven caveats and how many times each is stated

This is the core finding of this section. Each row is one idea the paper is
careful about. Every one of these caveats is correct and none should be
deleted — but none needs to be said this many times.

| Caveat | Times stated | Locations |
|---|---|---|
| "Cross-regime is not a threshold / not causal / not an interaction" | **6** | abstract, intro ¶5, §3.7, §4.9 (three denials in one paragraph), §4.10 Replication, conclusion |
| "The pinned receive path is near its processing limit" (the positive half of the same claim) | **7** | abstract, intro ¶3, intro ¶5, §2.4, §3.7, §4.9, conclusion |
| "These are not packet or application latency" | **7** | §4.5, Fig 6 in-figure note, Fig 6 caption, §4.8, §4.10 Latency, intro, conclusion |
| "Counters are racy / descriptive / not inferential endpoints" | **5** | §3.2, §4.1 Metrics, Fig 6 caption, §4.8, §4.10 Instrumentation |
| "We cannot decompose the interval into queueing / scheduling / crypto" | **5** | intro ¶4, §2.3, Fig 1 caption, §2.5, conclusion |
| "This does not make the wake mechanisms redundant" | **4** | §4.4, Fig 5 caption, §4.7, (implied §2.5) |
| "Absence of failure is not proof of production safety" | **3** | §3.5, §3.7, §4.10 Safety |

Total: **37 statements of 7 distinct caveats.** At ~7,950 body words, roughly
one in every 215 words is a re-statement of a caution the reader has already
been given.

### 4.3 The triple-statement pattern in figures

Every data figure states its own caveats **three times**: in an in-figure text
box, again in the caption, and again in the body paragraph. Verified in the
rendered PDF:

| Figure | In-figure note says | Caption repeats it | Body repeats it |
|---|---|---|---|
| Fig 3 (steal panels) | "k bounds one pass, not one poll… k counts jobs. It is not a CPU count, a thread count, or a guaranteed batch size." | yes, nearly verbatim | §3.6, at length |
| Fig 4 (steering) | "(a) bars show the observed range across runs, not a confidence interval." | yes, verbatim | — |
| Fig 5 (wake cost) | "durations include kretprobe overhead and are upper bounds. No inferential interval is implied anywhere in this figure." | yes, verbatim | §4.4 |
| Fig 6 (blocking) | "Descriptive mechanism evidence… not packet or application latency." | yes | §4.5 |
| Fig 7 (Gate A) | "Each point is one within-block steal4-minus-off difference across the 12 randomized blocks…" | yes, verbatim | §4.7 |
| Fig 8 (Gate B) | "the CI95 spans a moderate saving and a small cost, so this is a non-detection…" | yes | §4.8 |

**Verbatim or near-verbatim caption↔body duplications** (same page or adjacent
page in the rendered layout):

1. Fig 3 caption: "Work stealing changes which context executes decryption, not
   the order in which packets become visible above WireGuard." — **identical**
   to `04-contributions.tex:128-129` (§3.4 closing sentence).
2. Fig 7 caption: "Gate A and Gate B ran on the same CloudLab instantiation
   after controlled resets, so these are paired confirmations, not independent
   fresh-node replications." — **identical** to `05-evaluation.tex:384-385`
   (§4.10 Replication).
3. Fig 5 caption: "This scale is consistent with the absence of a clear
   throughput or aggregate-CPU payoff, but does not prove the wake changes
   redundant." — near-identical to `05-evaluation.tex:179-182` (§4.4), **on the
   same rendered page**.
4. Fig 1 caption: "the measurements do not decompose this interval into
   queueing, worker scheduling, and cryptographic time." — near-identical to
   `03-background-motivations.tex:89-91` (§2.3), **on the same rendered page**.
5. Fig 8 caption: "The interval spans both a moderate saving and a small cost,
   so this is a non-detection at the tested matched load, not equivalence…" —
   near-identical to `05-evaluation.tex:322-324` (§4.8), **on the same rendered
   page**.

Captions total **792 words** across eight figures — 10% of the paper's body
text. Figure 5's caption alone is 131 words; Figure 1's is 127; Figure 3's is
122. A caption that long is a second copy of the section.

### 4.4 Result numbers stated three to eight times

| Number | Times |
|---|---|
| "0.02 CE" (empty-poll aggregate) | **8** — abstract, intro, §2.5, Fig 2 note, Fig 2 caption, §4.4, Fig 5c, conclusion |
| "27% → 13–15%" | **6** — abstract, intro, §2.5, Fig 2 note, Fig 2 caption, §4.3 |
| "35–94 µs" / "tens of microseconds" | **6** — intro, §2.5, Fig 2 note, §4.5, Fig 6, conclusion |
| "+1.96% / −3.66%" | **5** — abstract, intro, §4.7, Table 3, Fig 7 |
| "−1.17%, CI95 [−0.245,+0.134]" | **5** — abstract, intro, §4.8, Table 3, Fig 8 |
| "98.7%" | **3** — intro, §4.8, conclusion |
| "4.1 → 9.0 Gb/s steering" | **4** — §2.4, §4.2, Fig 4, Related Work |

Abstract + introduction together already contain every headline number in the
paper. Background §2.4 and §2.5 then state four of them a third time, before the
experiments that produced them. By the time the reader reaches §4.2, §4.3, §4.4
and §4.5, those four subsections deliver no new information at all — only
precision.

### 4.5 Paragraph templates

Three templates recur mechanically:

**Template A — result → caveat → non-claim → second caveat.** Instances:
§2.5 ¶2, §4.3 ¶2, §4.4 ¶2, §4.5 ¶2, §4.7 ¶3, §4.8 ¶2, §4.8 ¶3, §4.9, and the
abstract's final two sentences. Nine instances. The rhythm is so consistent that
by §4.5 the reader begins skipping the last sentence of every paragraph — which
is exactly where the paper puts its most careful thinking.

**Template B — mechanism statement → qualification → qualification →
qualification.** Instances: §2.3 ¶2, §3.5 ¶3, §3.7 ¶1, §4.9. The §4.9 case is
the worst: one 14-word claim followed by 60 words of denial.

**Template C — "We first / We next / We then …" subsection openers.** §4.2 "We
first isolate…", §4.3 "We next test whether…", §4.4 "Direct accounting then
tests whether…", §4.5 "The small empty-poll cost redirected…", §4.6 "We chose
the confirmation budget in two exploratory steps." These are fine and actually
help — keep them. They are the paper's clearest structural signal.

### 4.6 Where consolidation should happen

Do **not** delete caveats. Relocate them.

- Create one home for the descriptive-vs-tested distinction: §4.1's
  "Experimental hierarchy" paragraph. Say there, once, that module counters are
  racy, descriptive, and never tested; that episode durations are not latency;
  and that exploratory studies do not support claims. Then delete those three
  caveats from §3.2, §4.5, §4.8, §4.10, Fig 5, Fig 6 — six removals, zero loss
  of caution.
- Create one home for the cross-regime denial: §4.9. Remove it from the
  abstract's final clause (compress to one denial), from intro ¶5, from §3.7
  entirely, and from §4.10 Replication (which duplicates §4.9 word for word).
- Create one home for "no latency claim": §4.10 Latency. It is a good
  paragraph. Everything else can point at it.
- Delete in-figure caveat boxes where the caption already carries the same text,
  or delete the caption sentence where the in-figure box carries it. Do not keep
  both. The in-figure box is better placed for a skimming reader; the caption
  is better for a linear reader. Pick per figure and be consistent.

Estimated recovery: **550–750 words**, roughly one full page of the two-column
layout, with no caveat lost.

---

## 5. Explanation-Order Audit

### 5.1 The one ordering defect that matters most

**The reader is never told there are two NAPI instances on this path.**

Figure 1a shows them clearly: a "NIC-driver NAPI / UDP receive" box and,
separately, a "per-peer ordered-delivery NAPI" box. The prose never says it.
§2.1 introduces NAPI generically ("Linux drains receive events with NAPI"), and
§2.2 then refers to "the tunnel's RX/NAPI poll" as though it were the same
object.

Everything downstream depends on the reader keeping them apart:

- §2.4's steering argument is about the **NIC's** queue-to-core mapping.
- §2.2/§2.3's blocking is in **WireGuard's** per-peer poll.
- §3.4's "current NAPI/softirq CPU" is the CPU running **WireGuard's** poll.
- §4.2's "0.99 CE softirq" aggregates **both**.

A reader who fuses them will conclude that the NIC driver's poll is being
blocked by WireGuard decryption, which is wrong and which makes the steering
section look like it should have fixed the problem. This is a one-sentence fix
with outsized value.

### 5.2 Concepts introduced before their prerequisites

| Concept | First used | Defined | Pages of gap |
|---|---|---|---|
| core-equivalent | abstract, p1 (8 uses before definition) | §2.6, p4 | 3 |
| the two NAPIs | §2.2, p2 | never | — |
| MISSED bit | §3.2, p5 | §3.3, p6 | 1 |
| Figure 3 (the whole steal mechanism) | referenced §2.5, floats to **p5** | specified §3.4, **p6** | 1, backwards |
| premature vs wasted vs empty poll | abstract, p1 | never reconciled | — |
| Gate A / Gate B | §4.7, p10 | never | — |
| Sockperf | §4.8, p11 ("no Sockperf file") | §4.10, p13 | 2, backwards |
| saturated | abstract, p1 | never, numerically | — |

**Figure 3 is the sharpest case.** The full five-step diagram of `wg_steal`,
with its invariants and its *k*-bound note, floats onto page 5. §3.4, which
specifies the mechanism, is on page 6. The reader meets the solution diagram
before the solution. §2.5's forward reference ("Figure 3 contrasts the stock
path with one stealing pass; Section 3.4 specifies the mechanism") acknowledges
the problem rather than fixing it.

### 5.3 Results stated before the experiments that produced them

Background §2.4 and §2.5 contain the results of four evaluation subsections:

| Background text | Result it pre-announces | Evaluation home |
|---|---|---|
| §2.4: "4.1 Gb/s … roughly eight cores at about 9.0 Gb/s" | steering | §4.2 |
| §2.5: "27% to 13–15%, and the share they remove grows as decryption is slowed" | wake validation + dose response | §4.3 |
| §2.5: "all measured empty polls together occupy only about 0.02 CE" | poll cost | §4.4 |
| §2.5: "means of roughly 35–94 µs" | blocking | §4.5 |

This is why §4.2–§4.5 feel thin on a first read: they *are* thin, because their
findings were spent in Background. Section 2 is currently a results section
wearing a background section's title.

There is a real argument for §2.5 as written: it motivates `wg_steal` before the
design section, so the reader knows why the mechanism exists. That argument is
sound. But it can be satisfied without the numbers — the *shape* of the finding
("we removed the polls, they turned out to be cheap, the blocked interval is far
longer") motivates the design fully. The numbers belong to §4.

### 5.4 The ideal sequence

The rule the paper should follow: **simple mental model → concrete example →
formal terminology → implementation detail → statistical detail.** Currently
it inverts this in §3.3 (implementation before model) and §4.1 (statistical
detail before the reader knows which comparisons matter).

**A. Receive architecture**
1. One tunnel's packets arrive at one NIC receive queue, so one core does its receive work.
2. WireGuard sits between the NIC and the network stack: it must decrypt before delivering.
3. Decryption is parallel — a shared per-device ring feeds workers on many CPUs.
4. Delivery is ordered — each peer has its own arrival-order list with **one** consumer, WireGuard's own per-peer NAPI poll. *(This is where the two-NAPI sentence goes.)*
5. Only then: UNCRYPTED / CRYPTED / DEAD, and the term "ordered head".

**B. P1/P2 inversion**
1. The P1/P2 story, in three sentences, with the figure. *(Current intro ¶2 does this well — keep it.)*
2. Name it: execution-order inversion.
3. State that holding P2 is correct — **once**.
4. State what the paper cannot decompose — **once**, here.

**C. Receive steering**
1. What steering is and what it is for (many flows, many cores).
2. The measured result: eight tunnels, 4.1 → 9.0 Gb/s.
3. Why it does not help here: one tunnel is one outer five-tuple is one queue.
4. **Add:** the number that makes the whole paper click — one core saturates at about 4.1 Gb/s in the multi-tunnel case and about 4.2 Gb/s in the single-tunnel case. Same core, same limit. The paper has both numbers and never puts them side by side.

**D. Premature polls**
1. One name only. Define it against the picture: a poll that runs, finds the head undecrypted, delivers nothing.
2. Say how it is measured (polls returning zero) and note that empty-queue polls also return zero.
3. Only then the 27% figure.

**E. Wake mechanisms**
1. The MISSED flag, in plain terms, *before* either mechanism.
2. `wg_supp` in three sentences: clear the flag, recheck, restore if the head became ready.
3. `wg_headwake` in three sentences: only wake for the packet the poll is waiting on; publish it; recheck.
4. The lost-wakeup argument, once, with the "whichever side loses the race, one sees the other's write" sentence that is currently missing.

**F. Empty-poll cost**
1. The question: are these events expensive?
2. The measurement: kretprobe, zero-return polls, 30-s windows, upper bound.
3. The answer: ~1.2 µs each, 0.02 CE in total.
4. The consequence: one sentence, and stop.

**G. Incomplete-head intervals**
1. The classifier and the distinction it draws (empty queue vs undecrypted head).
2. The result: 150k–298k episodes, 35–94 µs mean, 16–128 µs bucket.
3. The comparison: tens of times an empty poll.
4. The single caveat about decomposition — but only if it was not already stated in **B4**. It was. Drop it here.

**H. Bounded stealing**
1. The idea in one sentence.
2. Figure 3, placed **after** the mechanism text, not before.
3. Ownership and ordering (§3.5).
4. The budget and what *k* bounds.
5. Limitations of the trade.

**I. Experimental confirmations**
1. Plain-English design first: two campaigns, one saturated and one at fixed load; why each exists.
2. Then the formal machinery: paired blocks, sign-flip, bootstrap, Holm — each with a one-clause gloss.
3. Then results, saturated first.
4. Then cross-regime interpretation, in one place, with the two absolute throughput numbers visible.

---

## 6. Methodology Simplification (§4.1)

§4.1 is 485 words across five paragraphs — the largest subsection in the paper.
It is also the point where a reader who has followed everything so far starts to
lose the thread, because it front-loads apparatus before the reader knows which
comparisons will matter.

### 6.1 Main-paper essentials — keep, but resequence

| Item | Currently | Recommendation |
|---|---|---|
| Testbed (two c220g2, Xeon E5-2660 v3, X520 10 GbE, Ubuntu 22.04 / Linux 5.15) | ¶1 | Keep. Compress the module-provenance clause. |
| Workload (four TCP streams in one tunnel = one outer five-tuple) | ¶2 | **Keep and promote.** The "one outer five-tuple even though its inner workload contains several streams" point is essential and currently sits at the end of a paragraph about namespaces. |
| Treatment definitions (off / both / steal4 / bsteal4) | ¶3 | Keep. Consider a two-line table instead of prose. |
| Primary endpoints and which campaign declared which | ¶5 | Keep. Rewrite per D12. |
| Randomized paired blocks, and *why* | ¶6 | Keep. Rewrite per D11. |
| Confidence intervals, exact tests, Holm | ¶6 | Keep, with the one-clause glosses from section 2 of this document. |
| Core-equivalent definition | ¶4 | **Delete here** — it duplicates §2.6 almost word for word. Define once, early (see 7.5). |
| Validity checks (knob readbacks, module version, per-core snapshots, dmesg, incomplete-block rejection) | ¶6 | Keep the *fact* that runs were gated and rejected. Move the enumeration to the appendix. |

### 6.2 Compressible to an artifact appendix

Each item below is followed by its reproducibility consequence, since nothing
should move without one.

| Detail | Where | Consequence of moving |
|---|---|---|
| "1,280 unique block/position/CPU tuples" (§4.8) | main text | A replicator verifying artifact completeness needs this. Moving it to an appendix "artifact completeness" table costs nothing, because a replicator is reading the appendix anyway. A reader of the paper cannot use it at all. |
| "exactly 32 raw `iperf3` JSON files, no Sockperf file, no relevant dmesg record" (§4.8) | main text | Same. Keep one main-text sentence: "all runs produced complete records and the kernel logged nothing relevant." |
| "the five-file implementation overlay" (§4.1) | main text | The count of files is not reproducibility-relevant; the *source version recorded per run* is. Keep the second, drop the first. |
| "the analyzer's fixed seed" (§4.1) | main text | Genuinely reproducibility-relevant. **Keep** — it is four words and it lets someone reproduce the bootstrap exactly. |
| "252 allocations" (§4.6) | main text | Keep, but explain: it is the number of ways to split 10 runs into two groups of 5, which is why the exact test's resolution is limited. Without that clause the number is noise. |
| "knob readbacks, module version, raw-result identity, per-core snapshots, and new kernel-warning lines" (§4.1) | main text | The *existence* of gating matters to a reader; the list matters to a replicator. Keep "every run recorded its configuration and was rejected if any check failed"; move the list. |
| "the earlier timer-based trigger" (§4.1) | main text | Zero reproducibility value as written, since the mechanism is never described. Either describe it in §3 or drop it. Appendix note: "the timer trigger knob was set to zero throughout." |
| "spread-guaranteed rerun" (§4.5) | main text | **Do not move — fix.** A replicator needs to know which run this was and why. Currently neither a reader nor a replicator can tell. |
| "prespecified per-cell provenance" / "load-comparability rule" (§4.4, Fig 5) | main text and caption | The rule itself must be stated somewhere the reader can reach. Currently the paper points at "documented" rules that are not in the paper. Either state the rule in one clause in the caption or cite the artifact file by name. |

### 6.3 Proposed shape: plain English first, formal method second

Give §4.1 this order, with the plain statement leading each pair:

1. **What we ran.** Two machines, one tunnel, four TCP streams inside it, 10 GbE.
2. **What we compared.** Four treatments; a two-line table.
3. **What we measured, and why that unit.** Throughput and total busy CPU in
   core-equivalents. *(One CE = one fully busy core over the window. This is the
   only definition in the paper.)*
4. **Two campaigns and why there are two.** Plain: "The first runs the link as
   hard as it will go and asks whether stealing raises throughput and lowers
   CPU. The second holds delivered traffic fixed and asks only about CPU, so
   that a CPU difference cannot be explained by carrying more bytes."
   Formal: co-primary endpoints for the first; a single primary endpoint for the
   second; both declared before the runs.
5. **How we compared, in plain terms then formal terms.** Plain: "A block runs
   all four treatments close together in a fresh random order, so drift cancels
   when we subtract inside a block." Formal: exact two-sided sign-flip tests on
   paired block differences; 10,000-resample paired bootstrap CIs, fixed seed;
   Holm for the secondary family.
6. **What could invalidate a run.** One sentence, list in the appendix.

Target length: **340 words** (down from 485), with more explanation and less
apparatus.

---

## 7. Sample Simpler Rewrites

Voice target: a technically strong student or researcher writing carefully.
Not a textbook, not marketing. Short declaratives, concrete nouns, the actor
visible.

### 7.1 Abstract opening

*Current:*
> "WireGuard decrypts packets in parallel but delivers each peer's packets in
> arrival order. If a later packet completes before the ordered head, a receive
> poll may make no delivery progress even though decrypt jobs may remain in the
> shared device ring."

*Proposed:*
> "WireGuard decrypts a peer's packets on many CPUs at once but must deliver
> them in the order they arrived. When a later packet finishes decrypting before
> the oldest undelivered one, the poll that delivers packets runs, finds nothing
> it is allowed to release, and returns — while decrypt jobs it could have done
> sit waiting in WireGuard's shared queue. We measure how much this costs on a
> single saturated tunnel and change which CPU does that pending work."

*Why.* Removes the double "may", replaces "ordered head" with a description at
first use, and — the substantive gain — ends with what the paper *does*, which
the current opening defers by three sentences.

### 7.2 NAPI and softirq

*Proposed, for §2.1:*
> "Linux does not take an interrupt per packet. After the first interrupt the
> driver switches to NAPI, a polling loop that pulls a batch of packets and
> masks further interrupts while it runs. That loop executes in softirq
> context — Linux's non-sleeping software-interrupt context — so it cannot
> block, and time spent there delays every other softirq on the same CPU."

*Why.* Two definitions, four lines, and the last clause is the one that makes
§3.7's fairness limitation land later. The current text says the poll "cannot
sleep" without saying why the reader should care.

### 7.3 Device ring versus ordered queue

*Proposed, replacing §2.1 ¶2:*
> "WireGuard keeps two structures for two different jobs. **The device decrypt
> ring holds work.** It is shared by the whole WireGuard interface, it carries
> jobs from every peer on that interface, and per-CPU workers take whatever job
> is next — so decryption is parallel and unordered. **The per-peer queue holds
> order.** Each peer has its own list of packets in arrival order, and it
> decides which packet may leave next; it is not where decryption happens.
> Every arriving packet goes into both: into its peer's queue marked UNCRYPTED,
> and into the ring as a decrypt job. A worker that finishes marks the packet
> CRYPTED, or DEAD if authentication failed."

*Why.* Leads with the contrast rather than closing with it. The paper's existing
one-liner — "The ring supplies decrypt jobs; the per-peer queue records the
order in which packets may leave" — is excellent and currently arrives last,
after 90 words of mechanism.

### 7.4 Execution-order inversion

*Current intro ¶2 is already good.* One change:

*Current:*
> "Holding \texttt{P2} is correct; the inefficiency lies in leaving the delivery
> context unable to advance while useful work may remain available elsewhere."

*Proposed:*
> "Holding P2 is correct — that is what ordered delivery means. The waste is
> that the CPU running the poll now has nothing to do for this peer, while
> decrypt jobs for the whole interface sit unclaimed."

*Why.* "Delivery context unable to advance" and "useful work may remain
available elsewhere" are both abstractions of something concrete: an idle CPU
and a queue of jobs. Naming both makes `wg_steal` feel inevitable when it
arrives — which is the point of the sentence.

### 7.5 Core-equivalent

*Proposed, to appear in §2.1 or §2.2, before any numeric use:*
> "We report CPU cost in **core-equivalents (CE)**. One CE is the CPU time one
> fully busy core produces over the measurement window: 4 CE means four
> saturated cores, or the same total work spread over more cores. We sum busy
> time across all 40 logical CPUs for total busy CE, and report the softirq
> share separately."

*Why.* Same content as §2.6 and §4.1 combined, in 60 words instead of 190
across two places, and positioned before the first of its eight early uses.

### 7.6 Paired blocks

*Proposed:*
> "A bare-metal receiver drifts over a multi-hour campaign — thermals, cache
> state, background daemons. So we run in blocks: one block runs all four
> treatments back to back in a freshly shuffled order, and we only ever compare
> treatments inside the same block. Drift the block shares cancels when we
> subtract. Averaging each treatment across the whole campaign would not cancel
> it."

*Why.* The current version says the same thing correctly in one 40-word
sentence. Splitting it into four short ones costs 15 words and removes the
reread.

### 7.7 Endpoint hierarchy

*Proposed, replacing "with their distinct endpoint hierarchies" in the intro
bullet and §4.1's "Experimental hierarchy" opening:*
> "Before running either campaign we wrote down which numbers would count as the
> result. The saturated campaign has two: throughput and total busy CPU. Both had
> to improve. The matched-load campaign has one: total busy CPU. Efficiency
> (Gb/s per CE) is derived from the first two and is reported as secondary.
> Everything else in this section is exploratory or descriptive, and we draw no
> statistical conclusion from it."

*Why.* Retires "endpoint hierarchy", "co-primary" (as an unexplained term),
"inferential endpoint", and most of the 14 scattered "descriptive" tags, in five
sentences.

### 7.8 Gate A result (saturated)

*Proposed:*
> "In the saturated campaign, stealing improved both declared endpoints.
> Throughput rose 0.0818 Gb/s (+1.96%, CI95 [+0.034, +0.130]), favourable in 9
> of 12 blocks, exact p = 0.0103. Total busy CPU fell 0.1757 CE (−3.66%, CI95
> [−0.204, −0.146]), favourable in all 12 blocks, p = 0.000488 — the smallest
> value 12 paired blocks can produce. In absolute terms the receiver went from
> about 4.17 to about 4.25 Gb/s while using less CPU, with the receive core
> pinned near 0.99 CE of softirq throughout."

*Why.* Same numbers, plus the missing absolute baseline, plus "resolution
floor" replaced by what it means. That last sentence is what makes §4.9 work.
*(The absolute figures are derived from +0.0818 Gb/s = +1.96%; the exact values
must be taken from the harness, not from this arithmetic.)*

### 7.9 Gate B non-detection (matched load)

*Proposed:*
> "At a fixed 3.8 Gb/s — about 91% of what the same tunnel reaches uncapped — we
> found no CPU benefit. The mean difference was −0.047 CE (−1.17%), with CI95
> [−0.245, +0.134] and 3 of 8 blocks favourable (p = 0.6562). The interval
> covers both a useful saving and a small cost, so this is a non-detection, not
> a demonstration that the effect is absent. The mechanism was plainly running:
> classified blocked-head episodes fell from about 743,900 per window to about
> 10,000, and stealing pulled about 2.32 million jobs per window. It did the work
> and we could not see it in aggregate CPU at this load."

*Why.* "About 91% of uncapped" is the number the reader needs and the paper
never supplies. The closing sentence states the finding in the author's own
voice instead of a fourth denial.

### 7.10 Cross-regime interpretation

*Proposed, replacing §4.9 entirely:*
> "The two campaigns differ in what they found and in the load they ran at. In
> the saturated campaign the receive core sat at 0.99 CE of softirq and stealing
> both raised throughput and lowered CPU. At the fixed 3.8 Gb/s load the same
> core sat at 0.81–0.86 CE, classified blocking was almost eliminated, and the
> CPU difference was not detectable.
>
> The natural reading is that stealing pays off when the pinned receive core has
> little room left, and we think it is the right one. We cannot support it
> statistically. The campaigns differ in load control, block count, window
> length, and instrumentation, so saturation is confounded with all three of
> those. We did not run the factorial experiment that would separate them, and we
> do not claim a load threshold above which stealing starts working."

*Why.* One claim, one honest endorsement of it, one reason it cannot be tested,
one thing not claimed. The current version makes four denials and never says
plainly that the authors believe the reading.

### 7.11 Production limitation

*Proposed, replacing §3.7 ¶2 and echoed in the conclusion:*
> "This is a research prototype, tested on one server class, one NIC family, one
> kernel, and one budget value. Three things would have to change before
> production use. Stolen decryption is not charged against NAPI's delivery
> budget, so the budget no longer bounds CPU time in softirq — that needs an
> explicit time-based policy. A steal is device-wide, so a blocked peer's poll
> can spend its CPU on another peer's packets, and we did not measure what that
> does to fairness. And longer softirq execution can hurt scheduler latency even
> when throughput and total CPU improve; we did not measure that either."

*Why.* Same three limitations, each with its consequence attached rather than
listed abstractly. Removes "weakens the budget's relationship to CPU time",
which is a nominalization of "the budget no longer bounds CPU time".

---

## 8. Recommended Final Structure (v3)

Constraint: keep a recognizable systems-paper shape. Target 12 body pages, down
from 13, with more explanation and less repetition.

| § | Title | Reader question answered | Key content | Explicitly excluded | Target | Primary visual |
|---|---|---|---|---|---|---|
| — | Abstract | What did you find and how sure are you? | Problem in two sentences; wake result as a negative; `wg_steal`; both campaign outcomes; one denial | Second and third denials; "cross-regime pattern"; unnamed "the wake mechanisms" | 190 w | — |
| 1 | Introduction | Why should I read this? | P1/P2 story; why steering does not fix it; the negative wake result; `wg_steal`; both outcomes; 5 contributions | Repeating every headline number (keep 4 of 7); "endpoint hierarchies" | 600 w | — |
| 2 | Background | What do I need to know to follow this? | **2.1 Receive path and the two NAPIs** (merges 2.1+2.2, adds the two-NAPI sentence and the CE definition); **2.2 Execution-order inversion** (2.3, with the P1/P2 figure); **2.3 Receive steering** (2.4, without §4.2's numbers) | §2.5 entirely (see below); §2.6 (folded into 2.1); all evaluation numbers | 700 w | Fig 1 |
| 3 | Why the obvious fix is not enough | Did you try the easy thing first? | *(new home for §2.5, moved after Background so Background stays background)*: premature polls defined once; what the wake changes did; that they were cheap; the longer interval; therefore stealing | The numbers — they belong to §5; the decomposition caveat is stated once **here** | 320 w | Fig 2 |
| 4 | Design and Implementation | How does it work and is it safe? | **4.1 Execution model and stall detection** (merges 3.1+3.2, drops the §3.1 restatement); **4.2 Wake mechanisms** (3.3, with MISSED explained first); **4.3 Bounded stealing** (3.4, Fig 3 placed *after* the text); **4.4 Ownership and ordering** (3.5); **4.5 Budget** (3.6, halved); **4.6 Limitations** (3.7, cross-regime claim removed) | §3.1's closing restatement; counter enumeration; the cross-regime interpretation | 1,150 w | Fig 3, Table 1 |
| 5 | Evaluation | Does it work, and how do you know? | **5.1 Setup and method** (4.1, resequenced per 6.3); **5.2 Steering** (4.2, with the one-core-saturates-at-4.1-Gb/s link); **5.3 Wake mechanisms and their cost** (merges 4.3+4.4 — one question, one answer); **5.4 Blocked-head intervals** (4.5); **5.5 Choosing the budget** (4.6, with the 4.15/1.96 discrepancy explained); **5.6 Saturated campaign** (4.7, with absolute throughput); **5.7 Matched-load campaign** (4.8, with "91% of uncapped"); **5.8 Reading the two together** (4.9, rewritten per 7.10); **5.9 Threats to validity** (4.10, minus what 5.8 now owns) | Artifact file manifests; repeated descriptive tags; the §4.10 Replication paragraph that duplicates 5.8 | 2,050 w | Figs 4–8, Tables 2–3 |
| 6 | Related Work | Who else has done this? | Four paragraphs as-is; trim the steering paragraph, which restates §5.2 | Third restatement of "cannot split one five-tuple" | 350 w | — |
| 7 | Conclusion | What should I take away? | Inversion; wake negative; stealing; two outcomes; what is unknown | The full cross-regime denial (point to 5.8) | 220 w | — |

**Net: ~7,950 → ~7,100 body words**, with the two-NAPI sentence, the CE
definition moved forward, the absolute throughput numbers added, MISSED
explained, and the poll-naming collapsed — all of which are additions. The
savings come entirely from the 37 caveat re-statements and the 792 words of
caption.

**Structural changes worth arguing about**

- **Promoting §2.5 out of Background into its own short section.** Background
  should be what the reader needs before the paper's own work starts. §2.5 is
  the paper's own work. Making it Section 3 costs one section number and makes
  Background honest.
- **Merging §4.3 and §4.4.** "Do the wake changes remove the polls?" and "Are
  those polls expensive?" are two halves of one argument, and the answer to the
  second makes the first moot. Currently they are separated by a full-width
  figure and both end with the same caveat.
- **Moving Figure 3 after §4.3's text.** Currently it floats a page ahead of the
  mechanism it illustrates. `[b]` placement or a later float point fixes this.

---

## 9. Top Ten Comprehension Priorities

Ordered by reader value per unit of editing effort.

1. **Say that there are two NAPI instances.** One sentence in §2.1. Figure 1
   already shows it; the prose never does. Without it the reader can fuse the
   NIC driver's poll with WireGuard's per-peer poll, which breaks the steering
   argument, the blocking argument, and the stealing argument simultaneously.
   *Cost: one sentence. Value: the largest in this review.*

2. **Print Gate A's absolute throughput.** The paper reports "+0.0818 Gb/s, or
   +1.96%" and never states the baseline (≈4.17 Gb/s). §4.9's entire
   cross-regime argument asks the reader to judge whether 3.8 Gb/s is near the
   ceiling, and the ceiling is not in the paper. Add the two absolute numbers
   and "about 91% of uncapped" to §4.8. *Cost: two clauses. Value: fixes
   first-read question 14.*

3. **Define core-equivalent before its first use.** Currently used 8 times
   (abstract ×2, intro ×3, §2.4, §2.5, Fig 2) before its §2.6 definition on page
   4, and then defined a second time in §4.1. Move one definition to §2.1;
   delete the other.

4. **Pick one name for the poll and explain the measurement.** "Premature",
   "wasted" and "empty" are used 12/10/8 times for closely related things whose
   relationship is never stated — and §3.2 says empty-queue polls are a
   *distinct* condition, so the measured population is not the conceptual one.
   One name, one definition, one clause acknowledging the gap.

5. **Consolidate 37 caveat statements into 7.** No caveat should be deleted; the
   cross-regime denial appears 6 times, "not latency" 7 times, "racy counters" 5
   times, "cannot decompose the interval" 5 times. Give each one home (§4.1 for
   descriptive-vs-tested, §4.9 for cross-regime, §4.10 Latency for latency,
   §2.3/new-§3 for decomposition) and remove the rest. *Recovers 550–750 words
   and stops the reader skipping paragraph-final sentences.*

6. **Explain the NAPI MISSED flag before using it, and rewrite the `wg_supp`
   paragraph.** This is the one place the paper is genuinely unreadable for its
   declared audience. Three sentences of mechanism with no plain anchor, and the
   flag is used in §3.2 a page before §3.3 introduces it.

7. **Retire "Gate A" and "Gate B".** Never defined, and "gate" already means
   validity check three sentences away in the same subsection. "Saturated
   campaign" and "matched-load campaign" are already used in §4.1 and need no
   glossary.

8. **Cut figure captions roughly in half and stop stating each caveat three
   times.** 792 caption words across 8 figures, with five verbatim or
   near-verbatim caption↔body duplications, and every data figure carrying an
   in-figure note that the caption then repeats. Pick one location per caveat
   per figure.

9. **Move the four evaluation results out of Background.** §2.4 and §2.5
   currently deliver the findings of §4.2, §4.3, §4.4 and §4.5. Keep the
   motivating *shape* of each finding in Background; move the numbers to
   Evaluation, where four subsections currently have nothing left to reveal.

10. **Fix the undefined methodology vocabulary.** "Spread-guaranteed rerun",
    "prespecified per-cell provenance", "cold windows", "load-comparable
    windows", "raw-result identity", "resolution floor", "endpoint hierarchy",
    "inferential endpoint", "the earlier timer-based trigger", "1,280
    block/position/CPU tuples". Each is one or two occurrences; each stops the
    reader; none needs to survive in its current form. Explain the four that
    carry reproducibility weight, and move the rest to an artifact appendix.

---

## Appendix: What the paper does well

Recorded so that v3 editing does not damage it.

- **The P1/P2 example** (intro ¶2 + Figure 1b) is the clearest teaching in the
  paper. Keep it, keep its position, keep the figure.
- **The negative result on wake mechanisms** (§2.5 + Figure 2 + §4.4) is
  genuinely well argued and unusually honest. The chain — the mechanism worked,
  the events were cheap, therefore the target was wrong — is the paper's
  strongest intellectual content.
- **The Holm gloss** in §4.1 ("which controls the chance that any one of several
  secondary comparisons is a false positive") is exactly the right register.
  It should be the model for the sign-flip, bootstrap, and co-primary glosses.
- **Table 3** does more work per square centimetre than anything else in the
  paper. Four rows carry both campaigns, all endpoints, effect sizes, intervals,
  block counts, and exact p values.
- **Figure 3's stock-vs-steal contrast** is the right way to explain the
  mechanism. It only needs to be moved after the text it illustrates.
- **The subsection openers** ("We first isolate…", "We next test whether…",
  "Direct accounting then tests whether…") are the paper's clearest structural
  signal and should be preserved everywhere.
- **The refusal to overclaim** is correct and must survive v3 editing. The
  problem is repetition, not caution. Every caveat in the paper is true and
  earns its place — once.

---

*Agent 2, v3 comprehension pass. No paper source, figure, table, script,
bibliography, data, or report file was modified.*
