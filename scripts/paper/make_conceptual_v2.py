#!/usr/bin/env python3
"""Build the v2 conceptual figures (V2-1, V2-2, V2-3).

These carry no measured data. They encode the execution model, the
investigation logic, and the mechanism, and they are constrained by
docs/paper/SCIENTIFIC_GUARDRAILS.md: every element here must be defensible
against the "prohibited inferences" list, especially around what the steal
budget is and is not.

Layout is measured, not eyeballed. Every box, chip and label is registered with
Fig.claim(), which raises on overlap or on leaving the canvas, so the build
fails rather than shipping a collision.

Usage:  python3 scripts/paper/make_conceptual_v2.py --all
"""

from __future__ import annotations

import argparse
from pathlib import Path

from v2_style import (BOLD, COL, FONT, FULL, GRID, INK, MID, PEND, STEAL,
                      box_size,
                      SZ_BODY, SZ_NOTE, SZ_PANEL, WAKE, WHITE, Fig, Rect,
                      ROOT, W_ACT, W_BORDER, W_FLOW, W_GRID, W_REF, tint, tw)

OUT = ROOT / "paper" / "figures" / "conceptual"

DASH_PUB = (2.4, 1.8)
DASH_REF = (2.6, 2.0)
DOT = (0.8, 1.8)


# ===========================================================================
# V2-1  receive path and execution-order inversion
# ===========================================================================
def figure_recv_inversion() -> None:
    """Panel (a) the execution model, panel (b) the smallest inversion.

    Panel (b) deliberately shows *two* discrete poll invocations. A single
    poll box spanning the blocked interval would imply that the poll stays
    blocked, which paper/03-background-motivations.tex explicitly denies: the
    poll observes the stall and completes.
    """
    f = Fig(OUT / "v2_recv_inversion.pdf", FULL, 330,
            "Receive path and execution-order inversion")

    # ================= panel (a): execution model =================
    f.panel_label(0, 326, "a", "Receive-path execution model for one tunnel")

    yTop, yFork, yStruct, yCons = 300, 262, 230, 186

    # ingress chain, laid out left edge to left edge
    ing, x = [], 6.0
    for lines in (["NIC"], ["hardware", "RX queue"],
                  ["NIC-driver NAPI", "/ UDP receive"],
                  ["WireGuard enqueue"]):
        bw, _ = box_size(lines)
        ing.append(f.box(x + bw / 2, yTop, lines, fill=tint(INK, 5)))
        x = ing[-1].x1 + 20
    for a, b in zip(ing, ing[1:]):
        f.path([(a.x1, yTop), (b.x0, yTop)], INK, W_FLOW)
    enq = ing[-1]

    # --- ordering structure (left): the per-peer queue ---
    cellw, cellh = 30.0, 22.0
    cells = []
    for i, (name, state) in enumerate([("P1", PEND), ("P2", WAKE),
                                       ("P3", PEND)]):
        r = Rect(6 + i * cellw, yStruct - cellh / 2,
                 6 + (i + 1) * cellw, yStruct + cellh / 2, f"cell{name}")
        f.rrect(r, tint(state, 22), INK, W_BORDER, 1.5)
        f.block(r.cx, r.cy, [name], SZ_NOTE, INK, FONT, "c", claim=False)
        f.claim(r)
        cells.append(r)
    # the ordering barrier: nothing may be released past the head
    f.line(cells[0].x0 - 2.6, cells[0].y0 - 1.5,
           cells[0].x0 - 2.6, cells[0].y1 + 1.5, INK, 1.8)
    f.text(cells[0].cx, cells[0].y1 + 5, "head", SZ_NOTE, INK, FONT, "s")
    f.text(cells[2].x1 + 10, yStruct, "per-peer ordered queue",
           SZ_NOTE, INK, FONT, "w")

    # --- work structure (right): the device-wide ring ---
    rx = 384.0
    ring = f.box(rx, yStruct, ["device-wide decrypt ring"],
                 fill=tint(PEND, 18), stroke=PEND)

    # --- one packet, published to both structures ---
    f.path([(enq.cx, enq.y0), (enq.cx, yFork)], INK, W_FLOW, head=False)
    f.line(cells[2].cx, yFork, rx, yFork, INK, W_FLOW)
    f.path([(cells[2].cx, yFork), (cells[2].cx, cells[2].y1)], INK, W_FLOW)
    f.path([(rx, yFork), (rx, ring.y1)], INK, W_FLOW)
    f.chip(enq.cx, yFork, ["the same packet is published to both"])

    # --- consumers ---
    poll_lines = ["per-peer ordered-delivery NAPI",
                  "(advances from the head)"]
    pw, _ = box_size(poll_lines)
    poll = f.box(6 + pw / 2, yCons, poll_lines,
                 fill=tint(STEAL, 12), stroke=STEAL)
    sw_, _ = box_size(["network stack"])
    stack = f.box(poll.x1 + 34 + sw_ / 2, yCons, ["network stack"],
                  fill=tint(INK, 5))
    f.path([(poll.x1, yCons), (stack.x0, yCons)], INK, W_FLOW)
    f.path([(cells[0].cx, cells[0].y0), (cells[0].cx, poll.y1)], INK, W_FLOW)

    wk, wx = [], rx - 53.0
    for _ in range(3):
        r = f.box(wx, yCons, ["worker"], fill=tint(WAKE, 12), stroke=WAKE)
        wk.append(r)
        wx = r.x1 + 8 + r.w / 2
    f.text(wk[1].cx, wk[0].y0 - 6, "normal per-CPU decrypt workers",
           SZ_NOTE, MID, FONT, "n")
    for r in wk:
        f.path([(r.cx, ring.y0), (r.cx, r.y1)], PEND, W_FLOW)
    f.chip(wk[1].cx, (ring.y0 + wk[0].y1) / 2,
           ["consumes the next available job"])

    # --- completion state published back into the ordered queue ---
    chan = (poll.y1 + cells[0].y0) / 2
    f.path([(wk[0].x0, yCons), (286, yCons), (286, chan),
            (cells[1].cx, chan), (cells[1].cx, cells[1].y0)],
           WAKE, W_FLOW, DASH_PUB)
    f.chip(200, chan, ["publishes CRYPTED / DEAD"], color=WAKE)

    # --- scheduling a work item does not reserve a packet ---
    f.path([(enq.x1, yTop), (FULL - 5, yTop), (FULL - 5, yCons),
            (wk[2].x1, yCons)], MID, 0.8, DOT)
    f.chip(FULL - 9, 272, ["schedules a", "per-CPU", "work item"],
           anchor="e", color=MID)

    f.note(6, 152, [
        "A scheduled worker takes the next available ring job, not a reserved "
        "packet.",
        "The ring does not preserve order; the per-peer ordered queue does."])

    # ================= panel (b): the inversion =================
    f.panel_label(0, 118, "b", "Execution-order inversion for two packets "
                               "of that tunnel")

    lanes = {"arrival": 100, "decryption": 74, "receive poll": 42,
             "delivery": 10}
    lab_w = max(tw(k, SZ_NOTE) for k in lanes)
    t0 = 8 + lab_w + 10
    unit = (FULL - 8 - t0) / 10.5

    def T(v: float) -> float:
        return t0 + v * unit

    for name, y in lanes.items():
        f.text(8 + lab_w, y, name, SZ_NOTE, INK, FONT, "e")
    for y in (88, 58):
        f.line(t0 - 4, y, FULL - 8, y, GRID, W_GRID)

    for label, t in (("P1", 0.45), ("P2", 1.55)):
        f.path([(T(t), lanes["arrival"] + 7), (T(t), lanes["arrival"] - 7)],
               INK, W_FLOW)
        f.chip(T(t) - 8, lanes["arrival"], [label], anchor="e")

    # decryption: P1 long, P2 short, so completion order inverts arrival order
    yb = lanes["decryption"]
    r1 = Rect(T(0.45), yb + 3, T(6.0), yb + 16, "P1bar")
    f.rrect(r1, tint(PEND, 24), PEND, W_BORDER, 1.5)
    f.block(r1.cx, r1.cy, ["P1 decrypting"], SZ_NOTE, INK, FONT, "c",
            claim=False)
    f.claim(r1)
    r2 = Rect(T(1.55), yb - 16, T(3.4), yb - 3, "P2bar")
    f.rrect(r2, tint(WAKE, 18), WAKE, W_BORDER, 1.5)
    f.block(r2.cx, r2.cy, ["P2 decrypting"], SZ_NOTE, INK, FONT, "c",
            claim=False)
    f.claim(r2)
    f.chip(r1.x1 + 4, r1.cy, ["P1 CRYPTED"], anchor="w", color=WAKE)
    f.chip(r2.x1 + 4, r2.cy, ["P2 CRYPTED first"], anchor="w", color=WAKE)

    for t in (3.4, 6.0):
        f.line(T(t), lanes["delivery"] - 7, T(t), yb - 18, MID, W_REF,
               DASH_REF)

    # two discrete poll invocations: the first completes without delivering
    yp = lanes["receive poll"]
    for a_, b_ in ((3.4, 4.0), (6.0, 6.6)):
        r = Rect(T(a_), yp - 7, T(b_), yp + 7, f"poll{a_}")
        f.rrect(r, tint(STEAL, 14), STEAL, W_BORDER, 1.5)
        f.claim(r)
    f.chip(T(6.6) + 4, yp, ["poll runs again and delivers"], anchor="w",
           color=STEAL)
    f.chip(T(3.4) + 2, 26.0,
           ["poll runs, head is UNCRYPTED: 0 delivered, poll completes"],
           anchor="w", color=STEAL)

    # exactly one blocked interval
    yv = lanes["delivery"]
    blocked = Rect(T(3.4), yv - 7, T(6.0), yv + 7, "blocked")
    f.rrect(blocked, tint(PEND, 30), PEND, W_BORDER, 1.5)
    f.claim(blocked)
    f.block(blocked.cx, yv, ["delivery blocked"], SZ_NOTE, INK, FONT, "c",
            claim=False)
    done = Rect(T(6.0), yv - 7, T(8.4), yv + 7, "delivered")
    f.rrect(done, tint(WAKE, 18), WAKE, W_BORDER, 1.5)
    f.claim(done)
    f.block(done.cx, yv, ["deliver P1, then P2"], SZ_NOTE, INK, FONT, "c",
            claim=False)
    f.path([(done.x1 + 6, yv), (done.x1 + 26, yv)], MID, 0.8)
    f.text(done.x1 + 30, yv, "time", SZ_NOTE, MID, FONT, "w")

    f.save()
    print(f"V2-1  {f.width:.0f}x{f.height:.0f}  -> v2_recv_inversion.pdf")


# ===========================================================================
# V2-2  investigation progression
# ===========================================================================
def figure_investigation() -> None:
    """Why the work moved from suppressing wakes to advancing pending work.

    Every quantity is stated inside the step it belongs to. paper-rc1 hung
    "real,", "but cheap" and "longer-lived" outside the boxes in three colours;
    those are gone.
    """
    f = Fig(OUT / "v2_investigation.pdf", COL, 272, "Investigation progression")

    steps = [
        ("premature polls observed",
         ["a completed non-head packet wakes the poll"], INK, False),
        ("wake-side changes remove many",
         ["about 27% of polls down to 13-15%,",
          "and a larger share as decrypt slows"], WAKE, False),
        ("but the whole population is cheap",
         ["every empty poll together: about 0.02 CE"], PEND, False),
        ("head blocking lasts far longer",
         ["classified episodes average about 35-94 µs"], PEND, False),
        ("bounded work stealing",
         ["services pending device-ring work",
          "while ordered delivery is blocked"], STEAL, True),
    ]

    inner = COL - 16
    y = 258.0
    boxes = []
    for head, subs, accent, goal in steps:
        hh = (SZ_BODY * 1.20 + len(subs) * SZ_NOTE * 1.20 + 2 * 5.0)
        r = Rect(8, y - hh, 8 + inner, y, f"step:{head[:16]}")
        f.rrect(r, tint(accent, 12) if goal else tint(INK, 4),
                accent if goal else INK, 0.9 if goal else W_BORDER)
        f.block(r.cx, r.y1 - 5.0 - SZ_BODY * 0.60, [head], SZ_BODY, INK,
                BOLD if goal else FONT, "c", claim=False)
        f.block(r.cx, r.y0 + 5.0 + len(subs) * SZ_NOTE * 1.20 / 2,
                subs, SZ_NOTE, MID, FONT, "c", claim=False)
        f.claim(r)
        boxes.append(r)
        y = r.y0 - 20

    for u, v in zip(boxes, boxes[1:]):
        f.path([(u.cx, u.y0), (u.cx, v.y1)], INK, W_FLOW)

    f.save()
    print(f"V2-2  {f.width:.0f}x{f.height:.0f}  -> v2_investigation.pdf")


# ===========================================================================
# V2-3  stock behaviour versus one bounded stealing pass
# ===========================================================================
def figure_stock_vs_steal() -> None:
    """Two panels with one shared grammar: the same step width, the same
    baselines, the same parallel-worker lane.

    The panels have four and five steps because the mechanism has five; forcing
    equal counts would misdescribe it. Symmetry is carried by the shared
    geometry and the shared baselines instead.

    Guardrail: k is a per-pass job bound. Nothing here may suggest four CPUs,
    four workers, four jobs per poll, direct selection of the blocked head, or
    any bypass of ordered delivery (SCIENTIFIC_GUARDRAILS.md).
    """
    f = Fig(OUT / "v2_stock_vs_steal.pdf", FULL, 292,
            "Stock behaviour versus one bounded stealing pass")

    gut = 34.0
    pw = (FULL - gut) / 2
    panels = [Rect(0, 0, pw, 292, "A"), Rect(pw + gut, 0, FULL, 292, "B")]
    stepw, lanew, lanegap = 162.0, 62.0, 12.0
    slots = [252.0, 212.0, 172.0, 132.0, 92.0]

    f.panel_label(panels[0].x0, 286, "a", "Stock")
    f.panel_label(panels[1].x0, 286, "b", "Bounded stealing (wg_steal)")

    def steps(panel: Rect, items) -> list[Rect]:
        out = []
        for (lines, accent), y in zip(items, slots):
            hh = len(lines) * SZ_BODY * 1.20 + 2 * 5.0
            r = Rect(panel.x0, y - hh / 2, panel.x0 + stepw, y + hh / 2,
                     f"s:{lines[0][:16]}")
            f.rrect(r, tint(accent, 12), accent, W_BORDER)
            f.block(r.cx, r.cy, lines, SZ_BODY, INK, FONT, "c", claim=False)
            f.claim(r)
            out.append(r)
        for u, v in zip(out, out[1:]):
            f.path([(u.cx, u.y0), (u.cx, v.y1)], INK, W_FLOW)
        return out

    a_ = steps(panels[0], [
        (["ordered head is incomplete"], PEND),
        (["the receive poll cannot deliver"], STEAL),
        (["the poll completes"], STEAL),
        (["pending ring work may remain"], PEND),
    ])
    b_ = steps(panels[1], [
        (["ordered head is incomplete"], PEND),
        (["the current NAPI CPU consumes",
          "up to k jobs from the device ring"], STEAL),
        (["it decrypts them sequentially"], STEAL),
        (["each finishes through the normal",
          "per-peer completion path"], STEAL),
        (["it rechecks the ordered head;",
          "delivery resumes only if ready"], WAKE),
    ])

    # the parallel worker lane: unchanged by the treatment, present in both
    for panel, steps_ in ((panels[0], a_), (panels[1], b_)):
        lane = Rect(panel.x0 + stepw + lanegap,
                    b_[-1].y0, panel.x0 + stepw + lanegap + lanew,
                    a_[0].y1, "lane")
        f.rrect(lane, tint(WAKE, 8), WAKE, W_BORDER, dash=(2.4, 1.8))
        f.block(lane.cx, lane.cy,
                ["normal", "decrypt", "workers", "keep", "running", "in",
                 "parallel"], SZ_NOTE, INK, FONT, "c", claim=False)
        f.claim(lane)

    # invariants, centred on the figure rather than on either panel
    yb = 62.0
    f.line(6, yb + 15, FULL - 6, yb + 15, GRID, W_GRID)
    inv = ["one current NAPI CPU", "a per-pass bound",
           "ordered delivery preserved"]
    widths = [tw(t, SZ_NOTE) + 4 for t in inv]
    gap = (FULL - 24 - sum(widths)) / (len(inv) - 1)
    x = 12.0
    for t, w in zip(inv, widths):
        f.chip(x, yb, [t], anchor="w")
        x += w + gap

    f.note(6, 44, [
        "k bounds one pass, not one poll: a later blocked head in the same "
        "poll invocation starts a new pass.",
        "Fewer than k jobs may be available, and a stolen job need not belong "
        "to the blocked peer.",
        "k counts jobs. It is not a CPU count, a thread count, or a "
        "guaranteed batch size."])

    f.save()
    print(f"V2-3  {f.width:.0f}x{f.height:.0f}  -> v2_stock_vs_steal.pdf")


FIGURES = {
    "recv": figure_recv_inversion,
    "investigation": figure_investigation,
    "steal": figure_stock_vs_steal,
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
