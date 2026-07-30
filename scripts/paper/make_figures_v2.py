#!/usr/bin/env python3
"""Build the v2 quantitative figures (V2-4 .. V2-8) from committed evidence.

Every plotted number is read from `data/cloudlab/` at generation time and every
headline value in the article is re-derived and asserted here, so the build
fails rather than drifting away from the text. Nothing is typed in by hand,
smoothed, resampled, or dropped.

The v2 scientific audit applies the documented per-cell provenance rule for
the empty-poll accounting figure; all other source files, filters, grouping,
aggregation, confidence intervals, treatment labels, and experimental status
remain unchanged from paper-rc1. Display changes with interpretive weight are
recorded in the v2 figure and provenance audits.

Usage:  python3 scripts/paper/make_figures_v2.py --all
"""

from __future__ import annotations

import argparse
import csv
import re
import statistics as st
from collections import defaultdict
from pathlib import Path

from v2_style import (BOLD, COLOR, FONT, FULL, GRID, INK, MID, PEND, SHAPE,
                      STEAL, STOCK, SZ_BODY, SZ_NOTE, SZ_PANEL, SZ_TICK, WAKE,
                      WHITE, Axes, Fig, Rect, ROOT, W_BORDER, W_GRID, W_REF,
                      gutter_for, tint, tw)

DATA = ROOT / "data" / "cloudlab"
OUT = ROOT / "paper" / "figures" / "generated"

DASH_ZERO = (2.6, 2.0)
DASH_TGT = (1.0, 2.0)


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
        if line and not line.startswith(" ") and "within-block paired deltas" in line:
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


def dodge(values: list[float], span: float, tol: float) -> list[float]:
    """Deterministic horizontal offsets that keep coincident points countable.

    Random jitter was what made paper-rc1's clusters uncountable. Points within
    `tol` of each other are spread symmetrically across `span`; the mapping is
    a pure function of the data, so the figure is reproducible.
    """
    order = sorted(range(len(values)), key=lambda i: values[i])
    offs = [0.0] * len(values)
    group: list[int] = []

    def flush(g):
        if len(g) < 2:
            if g:
                offs[g[0]] = 0.0
            return
        step = span / (len(g) - 1)
        for j, idx in enumerate(g):
            offs[idx] = -span / 2 + j * step

    for i in order:
        if group and abs(values[i] - values[group[-1]]) <= tol:
            group.append(i)
        else:
            flush(group)
            group = [i]
    flush(group)
    return offs


def panel_boxes(n: int, ytick_sets: list[list[str]], y0: float, y1: float,
                gap: float = 28.0, left: float = 2.0,
                right: float = 6.0) -> list[Rect]:
    """Equal-width plot rectangles, each with its own measured left gutter.

    This is the structural fix for paper-rc1's worst recurring defect: a
    panel's rotated y-axis title landing inside its left-hand neighbour. Each
    gutter is reserved from the panel's own share of the width, so a title
    physically cannot reach the previous panel.
    """
    gutters = [gutter_for(s) for s in ytick_sets]
    plot_w = (FULL - left - right - sum(gutters) - (n - 1) * gap) / n
    require(plot_w > 40, "panel width collapsed; shorten tick labels")
    boxes, x = [], left
    for g in gutters:
        boxes.append(Rect(x + g, y0, x + g + plot_w, y1, "panel"))
        x += g + plot_w + gap
    return boxes


def endpoint_caption(f: Fig, box: Rect, letter: str, title: str) -> None:
    """Panel label and a short subject line, on a baseline shared by all
    panels. No effect sizes here -- those live in the caption and Table 3."""
    r = f.text(box.x0 - gutter_for([""]) + 2, box.y1 + 15, f"({letter})",
               SZ_PANEL, INK, BOLD, "nw")
    f.text(r.x1 + 5, box.y1 + 15, title, SZ_BODY, INK, FONT, "nw")


def draw_ci_band(f: Fig, ax: Axes, lo: float, hi: float, mean: float,
                 color=STEAL) -> None:
    f.c.saveState()
    f.c.setFillColor(tint(color, 16))
    f.c.rect(ax.box.x0, ax.sy(lo), ax.box.w, ax.sy(hi) - ax.sy(lo),
             stroke=0, fill=1)
    f.c.restoreState()
    f.line(ax.box.x0, ax.sy(0), ax.box.x1, ax.sy(0), INK, W_REF, DASH_ZERO)
    f.line(ax.box.x0, ax.sy(mean), ax.box.x1, ax.sy(mean), color, 1.2)


def paired_panel(f: Fig, ax: Axes, values: list[float], summary: dict,
                 favourable: str, yticks, ylabel: str, xlabel: str) -> None:
    """One paired-difference panel.

    Sign is read from the zero line and from marker fill (filled = favourable),
    never from hue: paper-rc1 coloured unfavourable blocks orange, which is the
    `off` treatment's colour everywhere else in the figure set.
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
    # Place the mean label on the side away from zero, so a mean that sits
    # close to zero (Gate B) cannot collide with the zero line, and then slide
    # it along the mean line to the position with the most clearance from the
    # plotted blocks. Pinning it to the right edge put Gate A's block-12
    # marker on top of a digit of "mean -0.1757"; markers are observations and
    # must never be covered, and a reported effect size must stay legible.
    label = f"mean {summary['mean']:+.4g}"
    lw, cap = tw(label, SZ_NOTE), SZ_NOTE * 0.73
    # Markers are observations and may never be touched, so their clearance is
    # a hard constraint; the zero-to-value stems are connectors, so crossing
    # one only costs the placement score.
    marks = [(ax.sx(i), ax.sy(v), 3.6) for i, v in enumerate(values, 1)]
    stems = [(ax.sx(i),) + tuple(sorted((ax.sy(0), ax.sy(v)))) + (1.2,)
             for i, v in enumerate(values, 1)]
    up = summary["mean"] >= 0
    best = None
    for pad in (3.4, 5.5, 7.5, 9.5):
        y0 = (ax.sy(summary["mean"]) + pad if up
              else ax.sy(summary["mean"]) - pad - cap)
        if y0 < ax.box.y0 + 1 or y0 + cap > ax.box.y1 - 1:
            continue
        span, y1 = ax.box.w - 6 - lw, y0 + cap
        for k in range(121):
            x0, x1 = ax.box.x0 + 3 + span * k / 120, 0.0
            x1 = x0 + lw
            hard = min(max(x0 - px, px - x1, y0 - py, py - y1) - r
                       for px, py, r in marks)
            soft = min(max(x0 - px, px - x1, y0 - yhi, ylo - y1) - r
                       for px, ylo, yhi, r in stems)
            if hard > 0 and (best is None or min(hard, soft) > best[0]):
                best = (min(hard, soft), x0, y0)
        if best is not None and best[0] >= 1.5:
            break
    require(best is not None,
            f"no marker-free placement for the {label} annotation")
    f.text(best[1], best[2], label, SZ_NOTE, STEAL, FONT, "sw", claim=False)
    return n_fav


def legend_row(f: Fig, x: float, y: float,
               entries: list[tuple[str, object, str, bool]],
               gap: float = 22.0) -> None:
    """Series key placed above the plot rectangle, never inside it."""
    for label, color, shape, fill in entries:
        f.marker(x + 3.4, y, color, shape, 2.9, fill=fill)
        r = f.text(x + 9.5, y, label, SZ_NOTE, INK, FONT, "w")
        x = r.x1 + gap


# ================================================================ V2-4
def figure_steering() -> None:
    """Receive steering: aggregate throughput and where the softirq time went.

    paper-rc1 plotted 40 CPU ranks, 32 of which are exactly 0.0 %, and hid both
    throughput values inside the legend. Here throughput is its own panel and
    the rank axis stops where the data stop.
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

    RANKS = 12
    f = Fig(OUT / "v2_steering.pdf", FULL, 244, "Receive steering")
    ylab_a = ["0", "2", "4", "6", "8", "10"]
    ylab_b = ["0", "25", "50", "75", "100"]
    pa, pb = panel_boxes(2, [ylab_a, ylab_b], 84, 198)

    # ---- (a) aggregate throughput ----
    endpoint_caption(f, pa, "a", "Aggregate throughput, eight tunnels")
    ax = Axes(f, pa, (-0.6, 1.6), (0, 10.4))
    ax.set_tick_labels([(float(t), t) for t in ylab_a])
    ax.draw([(0, "default hash"), (1, "port-aware hash")],
            [(float(t), t) for t in ylab_a], "", "throughput (Gb/s)")
    bw = (pa.w / 2.2) / 2
    for i, (lo, hi, color, shape) in enumerate(
            [(sd_lo, sd_hi, STOCK, "circle"), (fn_gbps, fn_gbps, WAKE, "triangle")]):
        x = ax.sx(i)
        f.c.saveState()
        f.c.setFillColor(tint(color, 22))
        f.c.setStrokeColor(color)
        f.c.setLineWidth(W_BORDER)
        f.c.rect(x - bw, ax.sy(0), 2 * bw, ax.sy(lo) - ax.sy(0),
                 stroke=1, fill=1)
        f.c.restoreState()
        if hi > lo:                      # observed range, not an interval
            f.line(x, ax.sy(lo), x, ax.sy(hi), color, 1.2)
            f.line(x - 4, ax.sy(hi), x + 4, ax.sy(hi), color, 1.2)
            label = f"{lo:.2f}-{hi:.2f} Gb/s"
        else:
            label = f"{lo:.2f} Gb/s"
        f.marker(x, ax.sy(lo), color, shape, 2.9, fill=True)
        f.text(x, ax.sy(hi) + 6, label, SZ_NOTE, INK, FONT, "s", claim=False)

    # ---- (b) ranked per-core softirq occupancy ----
    endpoint_caption(f, pb, "b", "Per-core softirq occupancy, top 12 ranks")
    ax2 = Axes(f, pb, (0.4, RANKS + 0.6), (0, 105))
    ax2.set_tick_labels([(float(t), t) for t in ylab_b])
    ax2.draw([(v, str(v)) for v in (1, 3, 5, 7, 9, 11)],
             [(float(t), t) for t in ylab_b],
             "CPU rank by softirq occupancy", "softirq occupancy (%)")
    for values, color, shape in ((sd_soft, STOCK, "circle"),
                                 (fn_soft, WAKE, "triangle")):
        pts = [(ax2.sx(i + 1), ax2.sy(v)) for i, v in enumerate(values[:RANKS])]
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
    f.chip(ax2.sx(1.4), ax2.sy(sd_soft[0]) - 2,
           [f"one core at {sd_soft[0]:.1f}%"], anchor="w", color=STOCK)
    f.chip(ax2.sx(4.0), ax2.sy(fn_soft[3]) + 15,
           ["eight cores at "
            f"{fn_soft[7]:.1f}-{fn_soft[0]:.1f}%"], anchor="w", color=WAKE)

    legend_row(f, 2, 226, [("default address-only hash (sd)", STOCK, "circle", True),
                           ("port-aware hash (sdfn)", WAKE, "triangle", True)])
    f.note(2, 48, [
        "(a) bars show the observed range across runs, not a confidence "
        "interval.",
        f"(b) CPU ranks 13-40 stay at or below {tail:.1f}% in both settings.",
        "Port-aware hashing spreads distinct tunnel flows across receive "
        "queues; it does not split one fixed outer five-tuple."])
    f.save()
    print(f"V2-4  {f.width:.0f}x{f.height:.0f}  -> v2_steering.pdf")


# ================================================================ V2-5
def parse_cost(path: Path) -> tuple[int, float, float]:
    text = path.read_text(encoding="utf-8")
    cnt = re.search(r"@wasted:\s+(\d+)", text)
    ns = re.search(r"@wasted_ns:\s+(\d+)", text)
    require(cnt is not None and ns is not None, f"cost fields missing in {path}")
    count, total = int(cnt.group(1)), int(ns.group(1))
    return count, total / count / 1000, total / (30 * 1e9)


def figure_wake_cost() -> None:
    """Wake-side response and what the removed work actually costs.

    Merges paper-rc1 Figures 6 and 7. The story must land in one look: the
    wake path responds strongly to decrypt delay (a), while the whole empty-poll
    population is worth hundredths of a core (c).
    """
    rows = [r for r in read_csv(DATA / "decsweep_20260706_0321.csv")
            if r["status"] == "ok" and r["condition"] in {"off", "both"}]
    require(len(rows) == 50, "decrypt-delay valid row count")
    frac = defaultdict(list)
    for r in rows:
        frac[(int(r["delay_ns"]) // 1000, r["condition"])].append(
            100 * float(r["wasted_frac"]))
    delays = [0, 1, 2, 5, 10]
    require(all(len(frac[(d, c)]) == 5 for d in delays for c in ("off", "both")),
            "decrypt-delay cell size")
    close(st.median(frac[(0, "off")]), 34.4, 0.06, "median off at 0 us")
    close(st.median(frac[(0, "both")]), 15.2, 0.06, "median both at 0 us")
    close(st.median(frac[(10, "off")]), 34.6, 0.06, "median off at 10 us")
    close(st.median(frac[(10, "both")]), 3.8, 0.06, "median both at 10 us")

    cells = [
        (0, "off", "0613", DATA / "costacct_20260706_0613/bpf_d0_off.txt"),
        (0, "both", "0539", DATA / "costacct_20260706_0539/bpf_d0_both.txt"),
        (0, "both", "0613", DATA / "costacct_20260706_0613/bpf_d0_both.txt"),
        (10, "off", "0613", DATA / "costacct_20260706_0613/bpf_d10000_off.txt"),
        (10, "both", "0539", DATA / "costacct_20260706_0539/bpf_d10000_both.txt"),
    ]
    cost = defaultdict(list)
    for d, cond, win, path in cells:
        count, us, ce = parse_cost(path)
        cost[(d, cond)].append((us, ce, count, win))
    close(cost[(0, "off")][0][1], 0.0218907747, 1e-7, "native stock wasted CE")
    close(cost[(0, "off")][0][0], 1.3593, 5e-4, "native stock per-poll us")
    require(cost[(0, "off")][0][2] == 483116, "native stock wasted-poll count")
    close(cost[(10, "off")][0][1], 0.023144, 1e-6, "10 us stock wasted CE")
    allus = [v[0] for vs in cost.values() for v in vs]
    close(min(allus), 1.1558, 5e-4,
          "minimum plotted load-comparable poll duration")
    close(max(allus), 1.3593, 5e-4, "maximum measured poll duration")

    f = Fig(OUT / "v2_wake_cost.pdf", FULL, 272,
            "Wake response and empty-poll cost")
    yl_a = ["0", "10", "20", "30", "40"]
    yl_b = ["0", "0.4", "0.8", "1.2", "1.6"]
    yl_c = ["0", ".005", ".010", ".015", ".020", ".025"]
    pa, pb, pc = panel_boxes(3, [yl_a, yl_b, yl_c], 94, 216, gap=26)

    # ---- (a) dose response ----
    endpoint_caption(f, pa, "a", "Dose response, 5 reps/cell")
    ax = Axes(f, pa, (-0.5, len(delays) - 0.5), (0, 42))
    ax.set_tick_labels([(float(t), t) for t in yl_a])
    ax.draw([(i, str(d)) for i, d in enumerate(delays)],
            [(float(t), t) for t in yl_a],
            "injected decrypt delay (µs)", "wasted polls (%)")
    for cond, off in (("off", -0.13), ("both", 0.13)):
        color, shape = COLOR[cond], SHAPE[cond]
        meds = []
        for i, d in enumerate(delays):
            vals = frac[(d, cond)]
            q1, med, q3 = (percentile(vals, .25), percentile(vals, .50),
                           percentile(vals, .75))
            meds.append((i, med))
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
    f.text(ax.sx(3), ax.sy(29.0), "off", SZ_NOTE, STOCK, FONT, "c",
           claim=False)
    f.text(ax.sx(3), ax.sy(13.2), "both", SZ_NOTE, WAKE, FONT, "c",
           claim=False)

    # ---- (b) and (c) measured cost ----
    for box, letter, title, idx, ylab, ylabel, ymax in (
            (pb, "b", "Measured per-poll cost", 0, yl_b,
             "mean duration (µs)", 1.7),
            (pc, "c", "Measured aggregate cost", 1, yl_c,
             "aggregate busy CE", 0.026)):
        # (b) and (c) share (a)'s dose axis; one x-axis title for the figure
        endpoint_caption(f, box, letter, title)
        a2 = Axes(f, box, (-0.55, 1.55), (0, ymax))
        a2.set_tick_labels([(0.0, t) for t in ylab])
        vals = [float(t) for t in ylab]
        a2.draw([(0, "0 µs"), (1, "10 µs")], list(zip(vals, ylab)), "",
                ylabel)
        for cond, off in (("off", -0.17), ("both", 0.17)):
            color, shape = COLOR[cond], SHAPE[cond]
            for xi, d in enumerate((0, 10)):
                series = [v[idx] for v in cost[(d, cond)]]
                x = a2.sx(xi + off)
                m = st.mean(series)
                if len(series) > 1:
                    # Tie a multi-window cell to its mean bar. After the
                    # provenance correction only one cell holds two windows,
                    # and an unconnected bar sitting between them reads as a
                    # stray mark rather than as their summary.
                    f.line(x, a2.sy(min(series)), x, a2.sy(max(series)),
                           color, 0.6)
                f.line(x - 7, a2.sy(m), x + 7, a2.sy(m), color, 1.3)
                for k, dx in enumerate(dodge(series, 0.16, ymax * 0.05)):
                    f.marker(a2.sx(xi + off + dx), a2.sy(series[k]), color,
                             shape, 2.4, fill=False, width=0.8)
    legend_row(f, 2, 244,
               [("off", STOCK, SHAPE["off"], False),
                ("both wake changes", WAKE, SHAPE["both"], False),
                ("bar = cell mean; whisker in (a) = IQR", WHITE, "circle", False)])
    f.note(2, 58, [
        "(a) is exploratory: all five repetitions per cell, with median and "
        "interquartile range.",
        "(b) and (c) are descriptive: points follow the documented per-cell "
        "load-comparability rule (one window per cell; two for both at 0 µs); "
        "durations include kretprobe overhead and are upper bounds.",
        "No inferential interval is implied anywhere in this figure."])
    f.save()
    print(f"V2-5  {f.width:.0f}x{f.height:.0f}  -> v2_wake_cost.pdf")


# ================================================================ V2-6
def figure_blocking() -> None:
    """Classified UNCRYPTED-head episodes: how many, and how long."""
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

    f = Fig(OUT / "v2_blocking.pdf", FULL, 236,
            "Classified ordered-head blocking")
    yl_a = ["0", "80k", "160k", "240k", "320k"]
    yl_b = ["0", "25", "50", "75", "100"]
    pa, pb = panel_boxes(2, [yl_a, yl_b], 78, 190)

    for box, letter, title, series, ylab, ylabel, ymax, vals in (
            (pa, "a", "Episodes per 30-s window", eps, yl_a,
             "episodes / window", 340000,
             [0, 80000, 160000, 240000, 320000]),
            (pb, "b", "Mean episode duration", dur, yl_b,
             "mean duration (µs)", 106, [0, 25, 50, 75, 100])):
        endpoint_caption(f, box, letter, title)
        ax = Axes(f, box, (-0.5, 2.5), (0, ymax))
        ax.set_tick_labels(list(zip(map(float, vals), ylab)))
        ax.draw([(i, str(d)) for i, d in enumerate((0, 5, 10))],
                list(zip(map(float, vals), ylab)), "", ylabel)
        for i, d in enumerate((0, 5, 10)):
            v = series[d]
            m = st.median(v)
            f.line(ax.sx(i) - 9, ax.sy(m), ax.sx(i) + 9, ax.sy(m), STEAL, 1.3)
            for k, dx in enumerate(dodge(v, 0.20, ymax * 0.04)):
                f.marker(ax.sx(i + dx), ax.sy(v[k]), STEAL, "circle", 2.6,
                         fill=False, width=0.85)
    f.text(FULL / 2, 56, "injected decrypt delay (µs)", SZ_BODY, INK,
           FONT, "n")
    legend_row(f, 2, 218,
               [("one 30-s repetition", STEAL, "circle", False),
                ("bar = median of the three repetitions", WHITE, "circle", False)])
    f.note(2, 40, ["Descriptive mechanism evidence. These are classified "
                   "blocked-delivery intervals, not packet or application "
                   "latency."])
    f.save()
    print(f"V2-6  {f.width:.0f}x{f.height:.0f}  -> v2_blocking.pdf")


# ================================================================ V2-7
def figure_gate_a() -> None:
    """Saturated paired confirmation: both co-primary endpoints."""
    csv_path = DATA / "confirm_20260716_090437.csv"
    ana = DATA / "confirm_20260716_090437.analysis.txt"
    table, blocks = paired_table(csv_path, 12)
    gbps = deltas(table, blocks, "gbps")
    cpu = deltas(table, blocks, "total_busy_ce")
    gs = parse_analysis(ana, "gbps")
    cs = parse_analysis(ana, "total_busy_ce")
    close(st.mean(gbps), gs["mean"], 6e-5, "Gate A throughput mean")
    close(st.mean(cpu), cs["mean"], 6e-5, "Gate A CPU mean")
    close(gs["pct"], 1.96, 0.001, "Gate A throughput percent")
    close(cs["pct"], -3.66, 0.001, "Gate A CPU percent")
    close(gs["lo"], 0.0343, 1e-4, "Gate A throughput CI low")
    close(gs["hi"], 0.1297, 1e-4, "Gate A throughput CI high")
    close(cs["lo"], -0.2038, 1e-4, "Gate A CPU CI low")
    close(cs["hi"], -0.1459, 1e-4, "Gate A CPU CI high")
    require(sum(v > 0 for v in gbps) == 9, "Gate A throughput favourable count")
    require(sum(v < 0 for v in cpu) == 12, "Gate A CPU favourable count")
    require(gs["p_exact"] == "0.0103", f"Gate A throughput p {gs['p_exact']}")
    require(cs["p_exact"] == "0.000488", f"Gate A CPU p {cs['p_exact']}")

    f = Fig(OUT / "v2_gate_a.pdf", FULL, 248, "Saturated paired confirmation")
    yl_a = ["-.05", "0", ".05", ".10", ".15", ".20", ".25"]
    yl_b = ["-.30", "-.25", "-.20", "-.15", "-.10", "-.05", "0"]
    pa, pb = panel_boxes(2, [yl_a, yl_b], 82, 202)

    n1 = paired_panel(
        f, Axes(f, pa, (0.4, 12.6), (-0.075, 0.26)), gbps, gs, "up",
        list(zip([-0.05, 0, 0.05, 0.10, 0.15, 0.20, 0.25], yl_a)),
        "throughput difference (Gb/s)", "paired block")
    endpoint_caption(f, pa, "a", "Throughput (co-primary)")
    n2 = paired_panel(
        f, Axes(f, pb, (0.4, 12.6), (-0.30, 0.035)), cpu, cs, "down",
        list(zip([-0.30, -0.25, -0.20, -0.15, -0.10, -0.05, 0], yl_b)),
        "total busy CPU difference (CE)", "paired block")
    endpoint_caption(f, pb, "b", "Total busy CPU (co-primary)")
    require((n1, n2) == (9, 12), "Gate A favourable counts on the plot")

    legend_row(f, 2, 230, [
        ("favourable block", STEAL, "circle", True),
        ("unfavourable block", STEAL, "circle", False),
        ("line = mean, band = paired-bootstrap CI95", WHITE, "circle", False)])
    f.note(2, 44, ["Each point is one within-block steal4-minus-off "
                   "difference across the 12 randomized blocks of the uncapped "
                   "single-tunnel campaign."])
    f.save()
    print(f"V2-7  {f.width:.0f}x{f.height:.0f}  -> v2_gate_a.pdf")


# ================================================================ V2-8
def figure_gate_b() -> None:
    """Matched-load confirmation: the load really was matched, and the CPU
    contrast is a non-detection with a wide interval."""
    csv_path = DATA / "fixedload_cpu_20260718_024625.csv"
    ana = DATA / "fixedload_cpu_20260718_024625.analysis.txt"
    table, blocks = paired_table(csv_path, 8)
    cpu = deltas(table, blocks, "total_busy_ce")
    cs = parse_analysis(ana, "total_busy_ce")
    close(st.mean(cpu), cs["mean"], 6e-5, "Gate B CPU mean")
    close(cs["pct"], -1.17, 0.001, "Gate B CPU percent")
    close(cs["lo"], -0.2450, 1e-4, "Gate B CI low")
    close(cs["hi"], 0.1341, 1e-4, "Gate B CI high")
    require(sum(v < 0 for v in cpu) == 3, "Gate B favourable blocks")
    require(cs["p_exact"] == "0.6562", f"Gate B p {cs['p_exact']}")
    loads = {c: [float(table[(b, c)]["load_window_gbps"]) for b in blocks]
             for c in ("off", "both", "steal4", "bsteal4")}
    allloads = [v for vs in loads.values() for v in vs]
    require(len(allloads) == 32, "Gate B delivered-load count")
    close(min(allloads), 3.8012, 1e-5, "Gate B minimum load")
    close(max(allloads), 3.8027, 1e-5, "Gate B maximum load")
    dev = max(abs(v - 3.8) for v in allloads) / 3.8 * 100
    close(dev, 0.071, 0.001, "Gate B maximum target deviation")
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
          "Gate B worst required paired-load mismatch")

    f = Fig(OUT / "v2_gate_b.pdf", FULL, 252, "Matched-load CPU confirmation")
    yl_a = ["3.8010", "3.8015", "3.8020", "3.8025", "3.8030"]
    yl_b = ["-.6", "-.4", "-.2", "0", ".2", ".4"]
    pa, pb = panel_boxes(2, [yl_a, yl_b], 82, 202)

    # ---- (a) delivered load ----
    endpoint_caption(f, pa, "a", "Delivered load, all 32 windows")
    ax = Axes(f, pa, (-0.5, 3.5), (3.8010, 3.8030))
    yv = [3.8010, 3.8015, 3.8020, 3.8025, 3.8030]
    ax.set_tick_labels(list(zip(yv, yl_a)))
    ax.draw([(i, c) for i, c in enumerate(loads)], list(zip(yv, yl_a)),
            "condition", "delivered load (Gb/s)")
    for i, cond in enumerate(loads):
        v = loads[cond]
        for k, dx in enumerate(dodge(v, 0.34, 2e-5)):
            f.marker(ax.sx(i + dx), ax.sy(v[k]), COLOR[cond], SHAPE[cond],
                     2.5, fill=False, width=0.85)

    # ---- (b) paired CPU contrast ----
    n = paired_panel(
        f, Axes(f, pb, (0.4, 8.6), (-0.64, 0.38)), cpu, cs, "down",
        list(zip([-0.6, -0.4, -0.2, 0, 0.2, 0.4], yl_b)),
        "total busy CPU difference (CE)", "paired block")
    endpoint_caption(f, pb, "b", "Paired steal4 - off total CPU (primary)")
    require(n == 3, "Gate B favourable count on the plot")

    legend_row(f, 2, 230, [
        ("off", STOCK, SHAPE["off"], False),
        ("both", WAKE, SHAPE["both"], False),
        ("steal4", STEAL, SHAPE["steal4"], False),
        ("bsteal4", COLOR["bsteal4"], SHAPE["bsteal4"], False)])
    f.note(2, 46, [
        f"(a) target 3.8000 Gb/s; worst deviation {dev:.3f}%, worst "
        f"within-block paired mismatch {pair_mismatch:.4f}%.",
        "(b) the CI95 spans a moderate saving and a small cost, so this is a "
        "non-detection at the tested matched load, not equivalence and not "
        "evidence of no effect."])
    f.save()
    print(f"V2-8  {f.width:.0f}x{f.height:.0f}  -> v2_gate_b.pdf")


FIGURES = {
    "steering": figure_steering,
    "wake-cost": figure_wake_cost,
    "blocking": figure_blocking,
    "gate-a": figure_gate_a,
    "gate-b": figure_gate_b,
}


def main() -> None:
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--all", action="store_true")
    g.add_argument("--figure", choices=sorted(FIGURES))
    args = p.parse_args()
    chosen = FIGURES if args.all else {args.figure: FIGURES[args.figure]}
    for fn in chosen.values():
        fn()


if __name__ == "__main__":
    main()
