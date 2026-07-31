#!/usr/bin/env python3
"""Build the v3 quantitative figures (V3-4 .. V3-8) from committed evidence.

Every plotted number is read from `data/cloudlab/` at generation time and every
headline value the article quotes is re-derived and asserted here, so the build
fails rather than drifting away from the text. Nothing is typed in by hand,
smoothed, resampled, or dropped.

The source files, filters, grouping, aggregation, confidence intervals,
treatment labels and declared experimental status are **identical to v2** and
carry the v2 scientific audit forward unchanged, including the per-cell
empty-poll provenance rule in `V2_COST_PROVENANCE_AUDIT.md`. What v3 changes is
presentation only:

* the bordered in-figure methodology strip is gone from all five figures --
  that text is a caption's job, and it was the single loudest "slide" tell;
* the wake figure is re-laid out as one full-width dose panel over two compact
  cost panels, instead of giving a two-point panel the same width as a
  five-dose one;
* the matched-load figure gives the validity check less width than the result;
* numbers reach the page only through `v3_style.num`, so ticks and annotations
  share one leading-zero convention and one true minus sign;
* every computed annotation position is re-measured against the marks it must
  clear, and a violation raises. An earlier integration shipped a mean label
  touching a marker that three reviews missed; `assert_clear` makes that a
  build failure rather than a review finding.

Usage:  python3 scripts/paper/make_figures_v3.py --all
"""

from __future__ import annotations

import argparse
import csv
import re
import statistics as st
from collections import defaultdict
from pathlib import Path

from v3_style import (BOLD, COL, COLOR, ENDASH, FONT, FULL, GRID, GUT2, INK,
                      MICRO, MID, MINUS, PEND, SHAPE, STEAL, STOCK, SZ_BODY,
                      SZ_NOTE, SZ_PANEL, SZ_TICK, WAKE, WHITE, Axes, Collide,
                      Fig, Rect, ROOT, US, W_BORDER, W_GRID, W_REF, dodge,
                      gutter_for, legend_row, num, panel_boxes, panel_title,
                      si, tint, tw)

DATA = ROOT / "data" / "cloudlab"
OUT = ROOT / "paper" / "figures" / "generated"

DASH_ZERO = (2.6, 2.0)
DASH_TGT = (1.0, 2.0)

# minimum ink-to-ink clearance for a computed annotation, in points
MEAN_LABEL_GAP = 2.5


# ---------------------------------------------------------------- helpers
def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise SystemExit(f"evidence check failed: {msg}")


def close(actual: float, expected: float, tol: float, name: str) -> None:
    require(abs(actual - expected) <= tol,
            f"{name}: expected {expected}, observed {actual}")


def percentile(values: list[float], q: float) -> float:
    o = sorted(values)
    pos = (len(o) - 1) * q
    lo, hi = int(pos // 1), min(int(pos // 1) + 1, len(o) - 1)
    frac = pos - lo
    return o[lo] * (1 - frac) + o[hi] * frac


STAT_RE = re.compile(
    r"^\s+(\S+)\s+n=(\d+)\s+mean\s+([-+\d.]+)\s+\(([-+\d.]+)%\)\s+"
    r"median\s+\S+\s+CI95\s+\[([-+\d.]+),([-+\d.]+)\]\s+"
    r"\+(\d+)/-(\d+)/0:(\d+)\s+p=([\d.]+)")
FLOOR_RE = re.compile(r"p floor with (\d+) blocks:\s*\d+/\d+\s*=\s*([\d.]+)")


def parse_analysis(path: Path, metric: str,
                   contrast: str = "steal4-off") -> dict:
    """Pull one contrast out of a committed analyzer report.

    The analyzer prints p to four decimals, which collapses the exact
    sign-flip resolution floor to "0.0005". The floor itself is printed in the
    report header, so the exact value the article quotes (0.000488) is derived
    from the file rather than hard-coded.
    """
    text = path.read_text(encoding="utf-8").replace("\N{MINUS SIGN}", "-")
    floor = None
    m = FLOOR_RE.search(text)
    if m:
        floor = float(m.group(2))
    section, out = None, None
    for line in text.splitlines():
        if (line and not line.startswith(" ")
                and "within-block paired deltas" in line):
            section = line.split(" ", 1)[0]
        hit = STAT_RE.match(line)
        if hit and section == metric and hit.group(1) == contrast:
            out = {"n": int(hit.group(2)), "mean": float(hit.group(3)),
                   "pct": float(hit.group(4)), "lo": float(hit.group(5)),
                   "hi": float(hit.group(6)), "pos": int(hit.group(7)),
                   "neg": int(hit.group(8)), "zero": int(hit.group(9)),
                   "p": float(hit.group(10))}
    require(out is not None, f"cannot parse {metric}/{contrast} from {path}")
    if floor is not None and abs(out["p"] - floor) < 5e-5:
        out["p_exact"] = f"{floor:.6f}".rstrip("0")
    else:
        out["p_exact"] = f"{out['p']:.4f}"
    return out


def paired_table(path: Path, n_blocks: int):
    rows = read_csv(path)
    table = {}
    for row in rows:
        key = (int(row["block"]), row["cond"])
        require(key not in table, f"duplicate paired row {key} in {path}")
        table[key] = row
    blocks = sorted({k[0] for k in table})
    require(len(blocks) == n_blocks,
            f"{path} has {len(blocks)} blocks, expected {n_blocks}")
    for b in blocks:
        got = {c for bb, c in table if bb == b}
        require(got == {"off", "both", "steal4", "bsteal4"},
                f"block {b} conditions: {got}")
    return table, blocks


def deltas(table, blocks, metric, treat="steal4", base="off"):
    return [float(table[(b, treat)][metric]) - float(table[(b, base)][metric])
            for b in blocks]


# ------------------------------------------------- shared paired-panel art
def draw_ci_band(f: Fig, ax: Axes, lo: float, hi: float, mean: float,
                 color=STEAL) -> None:
    """CI95 band, zero reference and mean line, in one encoding shared by both
    confirmation figures so the two are read the same way."""
    f.c.saveState()
    f.c.setFillColor(tint(color, 16))
    f.c.rect(ax.box.x0, ax.sy(lo), ax.box.w, ax.sy(hi) - ax.sy(lo),
             stroke=0, fill=1)
    f.c.restoreState()
    f.line(ax.box.x0, ax.sy(0), ax.box.x1, ax.sy(0), INK, W_REF, DASH_ZERO)
    f.line(ax.box.x0, ax.sy(mean), ax.box.x1, ax.sy(mean), color, 1.2)
    # The whole band is protected, not just its edges: a mean label sitting
    # inside the interval reads as one of the plotted quantities. The zero and
    # mean lines are protected separately so a label cannot sit on either.
    f.protect(Rect(ax.box.x0, ax.sy(lo), ax.box.x1, ax.sy(hi), "CI95 band"))
    for yv, name in ((0.0, "zero line"), (mean, "mean line")):
        f.protect(Rect(ax.box.x0, ax.sy(yv) - 1.2, ax.box.x1,
                       ax.sy(yv) + 1.2, name))


def paired_panel(f: Fig, ax: Axes, values: list[float], summary: dict,
                 favourable: str, yticks, ylabel: str, xlabel: str) -> int:
    """One paired-difference panel.

    Sign is read from the zero line and from marker fill (filled = favourable),
    never from hue: colouring unfavourable blocks orange would collide with
    `off`'s colour everywhere else in the figure set.

    The mean label is searched for the position with the most clearance and
    then *asserted* clear. Markers are observations and may never be touched;
    the stems are connectors, so crossing one only costs placement score.
    """
    ax.set_tick_labels(yticks)
    ax.draw([(i + 1, str(i + 1)) for i in range(len(values))], yticks,
            xlabel, ylabel)
    draw_ci_band(f, ax, summary["lo"], summary["hi"], summary["mean"])
    for i, v in enumerate(values, 1):
        good = v > 0 if favourable == "up" else v < 0
        f.line(ax.sx(i), ax.sy(0), ax.sx(i), ax.sy(v), MID, 0.65)
        f.marker(ax.sx(i), ax.sy(v), STEAL, "circle", 2.9, fill=good)
    n_fav = sum((v > 0) if favourable == "up" else (v < 0) for v in values)

    # The mean label is placed by searching the *same* rectangle the assertion
    # will later measure, against the *same* protected set. Searching one box
    # and checking another is how a near-miss survives review; here a position
    # that passes the search cannot fail the assertion.
    label = f"mean {num(summary['mean'], 4, signed=True)}"
    lw, cap, desc = tw(label, SZ_NOTE), SZ_NOTE * 0.73, SZ_NOTE * 0.10
    stems = [Rect(ax.sx(i) - 1.2, min(ax.sy(0), ax.sy(v)),
                  ax.sx(i) + 1.2, max(ax.sy(0), ax.sy(v)), f"stem{i}")
             for i, v in enumerate(values, 1)]
    guard = list(f.protected)
    # Away from zero first, so a mean sitting close to zero cannot produce a
    # label that reads as belonging to the zero line; the other side is tried
    # when the CI band and the observations leave no room on the first.
    away = -1.0 if summary["mean"] < 0 else 1.0
    best = None
    for pad in (3.0 + 0.5 * i for i in range(64)):
        for sign in (away, -away):
            base = (ax.sy(summary["mean"]) + pad if sign > 0
                    else ax.sy(summary["mean"]) - pad - cap)
            if base - desc < ax.box.y0 + 2 or base + cap > ax.box.y1 - 2:
                continue
            span = ax.box.w - 8 - lw
            for k in range(201):
                x0 = ax.box.x0 + 4 + span * k / 200
                r = Rect(x0, base - desc, x0 + lw, base + cap,
                         f"annot:{label}")
                hard = min(r.gap_to(t) for t in guard)
                soft = min(r.gap_to(s) for s in stems)
                if hard >= MEAN_LABEL_GAP and (best is None
                                               or min(hard, soft) > best[0]):
                    best = (min(hard, soft), r, base)
            if best is not None:
                break
        if best is not None:
            break
    require(best is not None,
            f"no clear placement for the {label} annotation")
    f.assert_clear(best[1], MEAN_LABEL_GAP, f"{ylabel} mean label")
    f.text(best[1].x0, best[2], label, SZ_NOTE, STEAL, FONT, "sw",
           claim=False)
    return n_fav


# ================================================================ V3-4
def figure_steering() -> None:
    """Receive steering: aggregate throughput, and where the softirq time went.

    v2 put a scatter marker on top of each bar and a marker legend beside it,
    double-encoding two bars the x-axis already names. Both are gone; the
    legend now serves only panel (b), where two line series genuinely need a
    key. The bordered methodology strip is gone with them.
    """
    sd = read_csv(DATA / "cpu_sd_spread.csv")
    sdfn = read_csv(DATA / "cpu_sdfn_spread.csv")
    require(len(sd) == 40 and len(sdfn) == 40, "steering CPU CSV row count")
    sd_soft = sorted((float(r["softirq_pct"]) for r in sd), reverse=True)
    fn_soft = sorted((float(r["softirq_pct"]) for r in sdfn), reverse=True)
    sd_busy = sorted((float(r["busy_pct"]) for r in sd), reverse=True)

    log = (ROOT / "docs/cloudlab/CLOUDLAB_EXPERIMENTS_LOG_RAW.md").read_text(
        encoding="utf-8")
    m_sd = re.search(r"(?m)^sd\s+([0-9.]+)[-–]([0-9.]+)", log)
    m_fn = re.search(r"(?m)^sdfn\s+([0-9.]+)[-–]([0-9.]+)", log)
    require(m_sd is not None and m_fn is not None,
            "steering throughput ranges missing from committed log")
    sd_lo, sd_hi = float(m_sd.group(1)), float(m_sd.group(2))
    fn_gbps = float(m_fn.group(1))

    close(sd_lo, 4.08, 0.001, "default throughput lower bound")
    close(sd_hi, 4.13, 0.001, "default throughput upper bound")
    close(fn_gbps, 8.99, 0.001, "port-aware throughput")
    close(sd_soft[0], 97.6, 0.05, "hottest default CPU softirq share")
    close(sd_busy[0], 100.0, 0.05, "hottest default CPU busy share")
    require(sum(1 for v in fn_soft if v > 10) == 8,
            "port-aware active-core count")
    tail = max(max(sd_soft[12:]), max(fn_soft[12:]))
    require(tail <= 0.1, f"CPU ranks 13-40 reach {tail}%, too high to omit")
    # rank 1 and the tail bound leave ranks 2-12 unpinned; the totals close that
    close(sum(sd_soft), 105.0, 0.05, "default per-core softirq total")
    close(sum(fn_soft), 238.0, 0.05, "port-aware per-core softirq total")

    RANKS = 12
    f = Fig(OUT / "v3_steering.pdf", FULL, 218, "Receive steering")
    yl_a = [num(v, 0) for v in (0, 2, 4, 6, 8, 10)]
    yl_b = [num(v, 0) for v in (0, 25, 50, 75, 100)]
    pa, pb = panel_boxes([yl_a, yl_b], 62, 176, gap=GUT2)

    # ---- (a) aggregate throughput ----
    panel_title(f, pa, "a", "Aggregate throughput, eight tunnels")
    ax = Axes(f, pa, (-0.62, 1.62), (0, 10.4))
    ax.set_tick_labels([(float(t), t) for t in yl_a])
    ax.draw([(0, "default hash"), (1, "port-aware hash")],
            [(float(t), t) for t in yl_a], "", "throughput (Gb/s)")
    bw = (pa.w / 3.4) / 2
    for i, (lo, hi, color) in enumerate([(sd_lo, sd_hi, STOCK),
                                         (fn_gbps, fn_gbps, WAKE)]):
        x = ax.sx(i)
        f.c.saveState()
        f.c.setFillColor(tint(color, 22))
        f.c.setStrokeColor(color)
        f.c.setLineWidth(W_BORDER)
        f.c.rect(x - bw, ax.sy(0), 2 * bw, ax.sy(lo) - ax.sy(0),
                 stroke=1, fill=1)
        f.c.restoreState()
        if hi > lo:              # an observed range across runs, not a CI
            f.line(x, ax.sy(lo), x, ax.sy(hi), color, 1.2)
            f.line(x - 4, ax.sy(hi), x + 4, ax.sy(hi), color, 1.2)
            label = f"{num(lo, 2)}{ENDASH}{num(hi, 2)} Gb/s"
        else:
            label = f"{num(lo, 2)} Gb/s"
        f.text(x, ax.sy(hi) + 6, label, SZ_NOTE, INK, FONT, "s")

    # ---- (b) ranked per-core softirq occupancy ----
    panel_title(f, pb, "b", "Per-core softirq occupancy, top 12 ranks")
    ax2 = Axes(f, pb, (0.4, RANKS + 0.6), (0, 108))
    ax2.set_tick_labels([(float(t), t) for t in yl_b])
    ax2.draw([(v, str(v)) for v in (1, 3, 5, 7, 9, 11)],
             [(float(t), t) for t in yl_b],
             "CPU rank by softirq occupancy", "softirq occupancy (%)")
    for values, color, shape in ((sd_soft, STOCK, "circle"),
                                 (fn_soft, WAKE, "triangle")):
        pts = [(ax2.sx(i + 1), ax2.sy(v))
               for i, v in enumerate(values[:RANKS])]
        f.c.saveState()
        f.c.setStrokeColor(color)
        f.c.setLineWidth(1.1)
        p = f.c.beginPath()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        f.c.drawPath(p, stroke=1, fill=0)
        f.c.restoreState()
        for q in pts:
            f.marker(q[0], q[1], color, shape, 2.5, fill=False)
    f.chip(ax2.sx(1.5), ax2.sy(sd_soft[0]) - 3,
           [f"one core at {num(sd_soft[0], 1)}%"], anchor="w", color=STOCK)
    f.chip(ax2.sx(4.1), ax2.sy(fn_soft[3]) + 16,
           [f"eight cores at {num(fn_soft[7], 1)}{ENDASH}{num(fn_soft[0], 1)}%"],
           anchor="w", color=WAKE)

    legend_row(f, 2, 200,
               [("default address-only hash (sd)", STOCK, "circle", False),
                ("port-aware hash (sdfn)", WAKE, "triangle", False)])
    f.save()
    print(f"V3-4  {f.width:.0f}x{f.height:.0f}  -> v3_steering.pdf")


# ================================================================ V3-5
def parse_cost(path: Path) -> tuple[int, float, float]:
    text = path.read_text(encoding="utf-8")
    cnt = re.search(r"@wasted:\s+(\d+)", text)
    ns = re.search(r"@wasted_ns:\s+(\d+)", text)
    require(cnt is not None and ns is not None,
            f"cost fields missing in {path}")
    count, total = int(cnt.group(1)), int(ns.group(1))
    return count, total / count / 1000, total / (30 * 1e9)


def figure_wake_cost() -> None:
    """Wake-side response, and what the removed work actually costs.

    Re-laid out for v3: (a) gets the full width its five doses need, while the
    two cost panels -- two x-positions and a handful of windows each -- become
    the compact comparisons they actually are. v2 gave all three equal thirds,
    which starved (a) and left (b) and (c) floating in whitespace.

    The missing connector between the two categorical cost cells is retained
    deliberately (V2_COST_PROVENANCE_AUDIT.md): they are two conditions, not a
    sampled continuous relationship.
    """
    rows = [r for r in read_csv(DATA / "decsweep_20260706_0321.csv")
            if r["status"] == "ok" and r["condition"] in {"off", "both"}]
    require(len(rows) == 50, "decrypt-delay valid row count")
    frac = defaultdict(list)
    for r in rows:
        frac[(int(r["delay_ns"]) // 1000, r["condition"])].append(
            100 * float(r["wasted_frac"]))
    delays = [0, 1, 2, 5, 10]
    require(all(len(frac[(d, c)]) == 5
                for d in delays for c in ("off", "both")),
            "decrypt-delay cell size")
    med = {(d, c): st.median(frac[(d, c)])
           for d in delays for c in ("off", "both")}
    close(med[(0, "off")], 34.4, 0.06, "median off at 0 us")
    close(med[(0, "both")], 15.2, 0.06, "median both at 0 us")
    close(med[(10, "off")], 34.6, 0.06, "median off at 10 us")
    close(med[(10, "both")], 3.8, 0.06, "median both at 10 us")
    # Four medians leave 46 of the 50 repetitions unpinned. The per-condition
    # totals make every plotted repetition load-bearing.
    close(sum(v for d in delays for v in frac[(d, "off")]), 857.13, 0.02,
          "total plotted off repetitions")
    close(sum(v for d in delays for v in frac[(d, "both")]), 260.86, 0.02,
          "total plotted both repetitions")
    # the removed share the article quotes, re-derived from the plotted medians
    removed = [100 * (1 - med[(d, "both")] / med[(d, "off")]) for d in delays]
    for got, want in zip(removed, (56, 63, 66, 78, 89)):
        close(round(got), want, 0.5, f"removed share at dose index")

    cells = [
        (0, "off", "0613", DATA / "costacct_20260706_0613/bpf_d0_off.txt"),
        (0, "both", "0539", DATA / "costacct_20260706_0539/bpf_d0_both.txt"),
        (0, "both", "0613", DATA / "costacct_20260706_0613/bpf_d0_both.txt"),
        (10, "off", "0613", DATA / "costacct_20260706_0613/bpf_d10000_off.txt"),
        (10, "both", "0539",
         DATA / "costacct_20260706_0539/bpf_d10000_both.txt"),
    ]
    cost = defaultdict(list)
    for d, cond, win, path in cells:
        count, us, ce = parse_cost(path)
        cost[(d, cond)].append((us, ce, count, win))
    # `_0613` is authoritative for the load-comparable 10-us/off aggregate;
    # `_0539`'s 10-us/off window is admissible only as per-poll timing and is
    # deliberately absent from this figure.
    require(all(w != "0539" for _, _, _, w in cost[(10, "off")]),
            "the 10-us/off aggregate cell must come from _0613 only")
    close(cost[(0, "off")][0][1], 0.0218907747, 1e-7, "native stock wasted CE")
    close(cost[(0, "off")][0][0], 1.3593, 5e-4, "native stock per-poll us")
    require(cost[(0, "off")][0][2] == 483116, "native stock wasted-poll count")
    close(cost[(10, "off")][0][1], 0.023144, 1e-6, "10 us stock wasted CE")
    allus = [v[0] for vs in cost.values() for v in vs]
    close(min(allus), 1.1558, 5e-4,
          "minimum plotted load-comparable poll duration")
    close(max(allus), 1.3593, 5e-4, "maximum measured poll duration")

    f = Fig(OUT / "v3_wake_cost.pdf", FULL, 312,
            "Wake response and empty-poll cost")
    yl_a = [num(v, 0) for v in (0, 10, 20, 30, 40)]
    yl_b = [num(v, 1) for v in (0, 0.4, 0.8, 1.2, 1.6)]
    yl_c = [num(v, 3) for v in (0, 0.005, 0.010, 0.015, 0.020, 0.025)]

    # ---- (a) dose response, full width ----
    pa = panel_boxes([yl_a], 196, 278, gap=0)[0]
    panel_title(f, pa, "a", "Wake dose response, all five repetitions per cell")
    ax = Axes(f, pa, (-0.5, len(delays) - 0.5), (0, 48))
    ax.set_tick_labels([(float(t), t) for t in yl_a])
    ax.draw([(i, str(d)) for i, d in enumerate(delays)],
            [(float(t), t) for t in yl_a],
            f"injected decrypt delay ({US})", "wasted polls (%)")
    for cond, off in (("off", -0.11), ("both", 0.11)):
        color, shape = COLOR[cond], SHAPE[cond]
        meds = []
        for i, d in enumerate(delays):
            vals = frac[(d, cond)]
            q1, q3 = percentile(vals, .25), percentile(vals, .75)
            meds.append((i, med[(d, cond)]))
            x = ax.sx(i + off)
            f.line(x, ax.sy(q1), x, ax.sy(q3), color, 1.0)      # IQR whisker
            f.line(x - 2.4, ax.sy(q1), x + 2.4, ax.sy(q1), color, 1.0)
            f.line(x - 2.4, ax.sy(q3), x + 2.4, ax.sy(q3), color, 1.0)
            for k, dx in enumerate(dodge(vals, 0.16, 0.30)):
                f.marker(ax.sx(i + off + dx), ax.sy(vals[k]), color, shape,
                         1.9, fill=False, width=0.7)
        f.c.saveState()
        f.c.setStrokeColor(color)
        f.c.setLineWidth(1.2)
        p = f.c.beginPath()
        p.moveTo(ax.sx(meds[0][0] + off), ax.sy(meds[0][1]))
        for i, v in meds[1:]:
            p.lineTo(ax.sx(i + off), ax.sy(v))
        f.c.drawPath(p, stroke=1, fill=0)
        f.c.restoreState()
    f.text(ax.sx(3), ax.sy(29.5), "off", SZ_NOTE, STOCK, FONT, "c",
           claim=False)
    f.text(ax.sx(3), ax.sy(12.8), "both wake changes", SZ_NOTE, WAKE, FONT,
           "c", claim=False)
    # the removed share, re-derived from the two plotted medians at each dose
    f.text(ax.sx(-0.42), ax.sy(45.0), "wasted polls removed", SZ_NOTE, MID,
           FONT, "w")
    for i, pct in enumerate(removed):
        f.text(ax.sx(i), ax.sy(39.6), f"{round(pct):.0f}%", SZ_NOTE, MID,
               FONT, "c")

    # ---- (b) per-poll duration and (c) aggregate cost ----
    pb, pc = panel_boxes([yl_b, yl_c], 62, 144, gap=GUT2)
    for box, letter, title, idx, ylab, ylabel, ymax, dec in (
            (pb, "b", f"Measured duration per empty poll", 0, yl_b,
             f"mean duration ({US})", 1.7, 1),
            (pc, "c", "Aggregate empty-poll CPU cost", 1, yl_c,
             "aggregate busy CE", 0.026, 3)):
        panel_title(f, box, letter, title)
        a2 = Axes(f, box, (-0.58, 1.58), (0, ymax))
        vals = [float(t) for t in ylab]
        a2.set_tick_labels(list(zip(vals, ylab)))
        a2.draw([(0, f"0 {US}"), (1, f"10 {US}")], list(zip(vals, ylab)),
                f"injected decrypt delay ({US})", ylabel)
        for cond, off in (("off", -0.17), ("both", 0.17)):
            color, shape = COLOR[cond], SHAPE[cond]
            for xi, d in enumerate((0, 10)):
                series = [v[idx] for v in cost[(d, cond)]]
                x = a2.sx(xi + off)
                m = st.mean(series)
                if len(series) > 1:
                    # tie a multi-window cell to its own summary: an
                    # unconnected bar between two points reads as a stray mark
                    f.line(x, a2.sy(min(series)), x, a2.sy(max(series)),
                           color, 0.6)
                    f.text(x, a2.sy(max(series)) + 5.0,
                           f"n={len(series)}", SZ_NOTE, MID, FONT, "s",
                           claim=False)
                f.line(x - 7, a2.sy(m), x + 7, a2.sy(m), color, 1.3)
                for k, dx in enumerate(dodge(series, 0.16, ymax * 0.05)):
                    f.marker(a2.sx(xi + off + dx), a2.sy(series[k]), color,
                             shape, 2.4, fill=False, width=0.8)

    legend_row(f, 2, 304,
               [("off", STOCK, SHAPE["off"], False),
                ("both wake changes", WAKE, SHAPE["both"], False),
                (f"(a) median {chr(0x00B7)} IQR whisker    "
                 f"(b), (c) cell-mean bar    one point = one window",
                 None, "circle", False)])
    f.save()
    print(f"V3-5  {f.width:.0f}x{f.height:.0f}  -> v3_wake_cost.pdf")


# ================================================================ V3-6
def figure_blocking(width: float = COL, out_name: str = "v3_blocking.pdf",
                    outdir: Path | None = None, stacked: bool = True,
                    quiet: bool = False) -> Fig:
    """Classified UNCRYPTED-head episodes: how many, and how long.

    Width is decided by measurement, not preference (master plan C4). Three
    layouts were built and inspected:

    * single column, two panels side by side -- **fails**: each plot rectangle
      collapses to 58 pt and panel (a)'s title runs into panel (b)'s label;
    * single column, two panels stacked -- **passes**: every tick label, every
      one of the nine repetitions, and every median bar stays clear at print
      size, and the two panels share one x-axis title;
    * full width, side by side -- also passes, but spends 104k pt2 of page on
      three dose positions per panel.

    The stacked column layout ships. It is the layout the storyboard allows,
    it satisfies C4's condition that nothing clips or collides, and it turns a
    full-width float into a column float, which is what the reassessment asked
    for to relieve full-width pressure in the diagnosis section.
    `--column-proof` rebuilds the two rejected layouts outside the repository.
    """
    rows = [r for r in read_csv(DATA / "stallclass_20260710_0332.csv")
            if r["class"] == "uncrypt"]
    require(len(rows) == 9, "UNCRYPTED-head row count")
    g = defaultdict(list)
    for r in rows:
        g[int(r["delay_ns"]) // 1000].append(r)
    require(all(len(g[d]) == 3 for d in (0, 5, 10)), "repetitions per delay")

    eps = {d: [float(r["episodes"]) for r in g[d]] for d in (0, 5, 10)}
    dur = {d: [float(r["mean_us"]) for r in g[d]] for d in (0, 5, 10)}
    alle = [v for vs in eps.values() for v in vs]
    alld = [v for vs in dur.values() for v in vs]
    close(min(alle), 150175, 1, "minimum episode count")
    close(max(alle), 297735, 1, "maximum episode count")
    close(min(alld), 34.6, 0.05, "minimum mean duration")
    close(max(alld), 93.9, 0.05, "maximum mean duration")
    worst = max(float(r["gt1ms"]) / float(r["episodes"]) for r in rows)
    require(worst <= 0.011, f"gt-1ms share {worst:.4f} exceeds about 1%")
    # Extremes alone leave the six interior observations unpinned: a perturbed
    # middle value would still satisfy min/max. The plotted medians and the
    # totals make every one of the nine observations load-bearing.
    for d, m in ((0, 163360.0), (5, 211617.0), (10, 226552.0)):
        close(st.median(eps[d]), m, 0.5, f"episode median at {d} us")
    for d, m in ((0, 71.0), (5, 54.9), (10, 67.6)):
        close(st.median(dur[d]), m, 0.05, f"duration median at {d} us")
    close(sum(alle), 1902615.0, 0.5, "total plotted episode count")
    close(sum(alld), 533.1, 0.05, "total plotted mean duration")

    yl_a = [si(v) for v in (0, 80000, 160000, 240000, 320000)]
    yl_b = [num(v, 0) for v in (0, 25, 50, 75, 100)]
    if stacked:
        height, legend_y = 300.0, 288.0
        f = Fig((outdir or OUT) / out_name, width, height,
                "Incomplete-head blocking")
        pa = panel_boxes([yl_a], 176, 250, gap=0, total=width)[0]
        pb = panel_boxes([yl_b], 56, 130, gap=0, total=width)[0]
    else:
        height, legend_y = 206.0, 188.0
        f = Fig((outdir or OUT) / out_name, width, height,
                "Incomplete-head blocking")
        pa, pb = panel_boxes([yl_a, yl_b], 66, 164, gap=GUT2, total=width)

    for box, letter, title, series, ylab, ylabel, ymax, vals in (
            (pa, "a", "Episodes per 30-s window", eps, yl_a,
             "episodes / window", 340000,
             [0, 80000, 160000, 240000, 320000]),
            (pb, "b", "Mean incomplete-head episode duration", dur, yl_b,
             f"mean duration ({US})", 106, [0, 25, 50, 75, 100])):
        panel_title(f, box, letter, title)
        ax = Axes(f, box, (-0.5, 2.5), (0, ymax))
        ax.set_tick_labels(list(zip(map(float, vals), ylab)))
        # stacked panels share one x-axis title, printed under the lower panel
        xtitle = "" if (stacked and letter == "a") \
            else f"injected decrypt delay ({US})"
        ax.draw([(i, str(d)) for i, d in enumerate((0, 5, 10))],
                list(zip(map(float, vals), ylab)), xtitle, ylabel)
        for i, d in enumerate((0, 5, 10)):
            v = series[d]
            m = st.median(v)
            # The median bar is offset from the observation column so it can
            # never sit on a marker: v2 drew it centred, and at 5 us it ran
            # through one of the three repetitions.
            f.line(ax.sx(i) + 3.0, ax.sy(m), ax.sx(i) + 15.0, ax.sy(m),
                   STEAL, 1.3)
            for k, dx in enumerate(dodge(v, 0.16, ymax * 0.04)):
                f.marker(ax.sx(i + dx) - 6.0, ax.sy(v[k]), STEAL, "circle",
                         2.6, fill=False, width=0.85)
    if stacked:
        # a column-wide legend does not hold both entries on one row
        legend_row(f, 2, legend_y,
                   [("one 30-s repetition", STEAL, "circle", False)])
        legend_row(f, 2, legend_y - 11.0,
                   [("bar = median of the three repetitions", None,
                     "circle", False)])
    else:
        legend_row(f, 2, legend_y,
                   [("one 30-s repetition", STEAL, "circle", False),
                    ("bar = median of the three repetitions", None,
                     "circle", False)])
    f.save()
    if not quiet:
        print(f"V3-6  {f.width:.0f}x{f.height:.0f}  -> {out_name}")
    return f


# ================================================================ V3-7
def figure_saturated() -> None:
    """Saturated paired confirmation: both co-primary endpoints.

    Panels are equal in width and height because the endpoints are co-primary;
    neither may look like the lead result. Detailed statistics stay in Table 3.
    """
    csv_path = DATA / "confirm_20260716_090437.csv"
    ana = DATA / "confirm_20260716_090437.analysis.txt"
    table, blocks = paired_table(csv_path, 12)
    gbps = deltas(table, blocks, "gbps")
    cpu = deltas(table, blocks, "total_busy_ce")
    gs = parse_analysis(ana, "gbps")
    cs = parse_analysis(ana, "total_busy_ce")
    close(st.mean(gbps), gs["mean"], 6e-5, "saturated throughput mean")
    close(st.mean(cpu), cs["mean"], 6e-5, "saturated CPU mean")
    close(gs["mean"], 0.0818, 5e-5, "saturated throughput mean value")
    close(cs["mean"], -0.1757, 5e-5, "saturated CPU mean value")
    close(gs["pct"], 1.96, 0.001, "saturated throughput percent")
    close(cs["pct"], -3.66, 0.001, "saturated CPU percent")
    close(gs["lo"], 0.0343, 1e-4, "saturated throughput CI low")
    close(gs["hi"], 0.1297, 1e-4, "saturated throughput CI high")
    close(cs["lo"], -0.2038, 1e-4, "saturated CPU CI low")
    close(cs["hi"], -0.1459, 1e-4, "saturated CPU CI high")
    require(sum(v > 0 for v in gbps) == 9,
            "saturated throughput favourable count")
    require(sum(v < 0 for v in cpu) == 12, "saturated CPU favourable count")
    require(gs["p_exact"] == "0.0103", f"throughput p {gs['p_exact']}")
    require(cs["p_exact"] == "0.000488", f"CPU p {cs['p_exact']}")

    f = Fig(OUT / "v3_saturated.pdf", FULL, 220,
            "Saturated paired confirmation")
    ya = [-0.05, 0, 0.05, 0.10, 0.15, 0.20, 0.25]
    yb = [-0.30, -0.25, -0.20, -0.15, -0.10, -0.05, 0]
    yl_a = [num(v, 2) for v in ya]
    yl_b = [num(v, 2) for v in yb]
    pa, pb = panel_boxes([yl_a, yl_b], 62, 178, gap=GUT2)

    n1 = paired_panel(
        f, Axes(f, pa, (0.4, 12.6), (-0.075, 0.26)), gbps, gs, "up",
        list(zip(ya, yl_a)), "throughput difference (Gb/s)", "paired block")
    panel_title(f, pa, "a", "Throughput (co-primary)")
    n2 = paired_panel(
        f, Axes(f, pb, (0.4, 12.6), (-0.30, 0.035)), cpu, cs, "down",
        list(zip(yb, yl_b)), "total busy CPU difference (CE)", "paired block")
    panel_title(f, pb, "b", "Total busy CPU (co-primary)")
    require((n1, n2) == (9, 12), "saturated favourable counts on the plot")

    legend_row(f, 2, 202, [
        ("favorable block", STEAL, "circle", True),
        ("unfavorable block", STEAL, "circle", False),
        ("line = mean, band = paired-bootstrap CI95", None, "circle", False)])
    f.save()
    print(f"V3-7  {f.width:.0f}x{f.height:.0f}  -> v3_saturated.pdf")


# ================================================================ V3-8
def figure_matched() -> None:
    """Matched-load confirmation: the load really was matched, and the CPU
    contrast is a non-detection with an interval that crosses zero.

    Panel (a) is a validity check and panel (b) is the result, so (b) gets the
    width. The v2 marker legend is dropped: panel (a)'s x-axis already names
    all four conditions, and panel (b) has one series.
    """
    csv_path = DATA / "fixedload_cpu_20260718_024625.csv"
    ana = DATA / "fixedload_cpu_20260718_024625.analysis.txt"
    table, blocks = paired_table(csv_path, 8)
    cpu = deltas(table, blocks, "total_busy_ce")
    cs = parse_analysis(ana, "total_busy_ce")
    close(st.mean(cpu), cs["mean"], 6e-5, "matched CPU mean")
    close(cs["mean"], -0.047, 5e-4, "matched CPU mean value")
    close(cs["pct"], -1.17, 0.001, "matched CPU percent")
    close(cs["lo"], -0.2450, 1e-4, "matched CI low")
    close(cs["hi"], 0.1341, 1e-4, "matched CI high")
    require(cs["lo"] < 0 < cs["hi"], "the matched CI95 must cross zero")
    require(sum(v < 0 for v in cpu) == 3, "matched favourable blocks")
    require(cs["p_exact"] == "0.6562", f"matched p {cs['p_exact']}")
    loads = {c: [float(table[(b, c)]["load_window_gbps"]) for b in blocks]
             for c in ("off", "both", "steal4", "bsteal4")}
    allloads = [v for vs in loads.values() for v in vs]
    require(len(allloads) == 32, "matched delivered-load count")
    close(min(allloads), 3.8012, 1e-5, "matched minimum load")
    close(max(allloads), 3.8027, 1e-5, "matched maximum load")
    dev = max(abs(v - 3.8) for v in allloads) / 3.8 * 100
    close(dev, 0.071, 0.001, "matched maximum target deviation")
    required_pairs = (("steal4", "off"), ("both", "off"),
                      ("bsteal4", "steal4"), ("bsteal4", "both"),
                      ("bsteal4", "off"))
    pair_mismatch = max(
        100 * abs(float(table[(b, a)]["load_window_gbps"]) -
                  float(table[(b, base)]["load_window_gbps"])) /
        ((float(table[(b, a)]["load_window_gbps"]) +
          float(table[(b, base)]["load_window_gbps"])) / 2)
        for b in blocks for a, base in required_pairs)
    close(pair_mismatch, 0.0316, 5e-5,
          "matched worst required paired-load mismatch")

    f = Fig(OUT / "v3_matched.pdf", FULL, 220,
            "Matched-load CPU confirmation")
    yv = [3.8010, 3.8015, 3.8020, 3.8025, 3.8030]
    yb = [-0.6, -0.4, -0.2, 0, 0.2, 0.4]
    yl_a = [num(v, 4) for v in yv]
    yl_b = [num(v, 1) for v in yb]
    # the validity check is deliberately the narrower panel
    pa, pb = panel_boxes([yl_a, yl_b], 62, 178, gap=GUT2,
                         weights=[0.78, 1.22])

    # ---- (a) delivered load ----
    panel_title(f, pa, "a", "Delivered load, all 32 windows")
    ax = Axes(f, pa, (-0.6, 3.6), (3.8010, 3.8030))
    ax.set_tick_labels(list(zip(yv, yl_a)))
    ax.draw([(i, c) for i, c in enumerate(loads)], list(zip(yv, yl_a)),
            "condition", "delivered load (Gb/s)", xtick_size=SZ_NOTE)
    # The 3.8000-Gb/s target sits below the plotted range: every window is
    # within 0.071% of it, so an in-panel target line would be indistinguishable
    # from the axis. The caption carries the deviation.
    for i, cond in enumerate(loads):
        v = loads[cond]
        for k, dx in enumerate(dodge(v, 0.34, 2e-5)):
            f.marker(ax.sx(i + dx), ax.sy(v[k]), COLOR[cond], SHAPE[cond],
                     2.5, fill=False, width=0.85)

    # ---- (b) paired CPU contrast, the primary endpoint ----
    n = paired_panel(
        f, Axes(f, pb, (0.4, 8.6), (-0.64, 0.38)), cpu, cs, "down",
        list(zip(yb, yl_b)), "total busy CPU difference (CE)", "paired block")
    panel_title(f, pb, "b", f"Paired steal4 {MINUS} off total CPU (primary)")
    require(n == 3, "matched favourable count on the plot")

    # Scoped over panel (b): panel (a) draws open markers for all four
    # conditions, and a favorable/unfavorable key sitting above it would
    # invite reading those as unfavorable blocks.
    legend_row(f, pb.x0 - 30, 202, [
        ("favorable block", STEAL, "circle", True),
        ("unfavorable block", STEAL, "circle", False)])
    f.save()
    print(f"V3-8  {f.width:.0f}x{f.height:.0f}  -> v3_matched.pdf")


FIGURES = {
    "steering": figure_steering,
    "wake-cost": figure_wake_cost,
    "blocking": figure_blocking,
    "saturated": figure_saturated,
    "matched": figure_matched,
}


def main() -> None:
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--all", action="store_true")
    g.add_argument("--figure", choices=sorted(FIGURES))
    g.add_argument("--column-proof", metavar="DIR",
                   help="build the single-column blocking attempt into DIR "
                        "(untracked) so the width decision is measured")
    args = p.parse_args()
    if args.column_proof:
        d = Path(args.column_proof)
        d.mkdir(parents=True, exist_ok=True)
        for w, stk, name in (
                (COL, False, "v3_blocking_column_sidebyside.pdf"),
                (FULL, False, "v3_blocking_fullwidth_fallback.pdf")):
            try:
                figure_blocking(width=w, out_name=name, outdir=d, stacked=stk)
                print(f"width proof built: {name}")
            except Collide as exc:
                print(f"width proof FAILED ({name}): {exc}")
        return
    chosen = FIGURES if args.all else {args.figure: FIGURES[args.figure]}
    for fn in chosen.values():
        fn()


if __name__ == "__main__":
    main()
