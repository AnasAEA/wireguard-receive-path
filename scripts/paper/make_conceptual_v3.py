#!/usr/bin/env python3
"""Build the v3 conceptual figures: architecture, inversion, mechanism.

These carry no measured data. They encode the execution model, the smallest
execution-order inversion, and the bounded-stealing mechanism. Every element is
constrained by docs/paper/SCIENTIFIC_GUARDRAILS.md: the geometry itself makes
claims, so a wrong drawing is a wrong claim.

The v3 rule these three figures exist to satisfy: **a figure must show system
structure, packet movement, timing, or mechanism behaviour -- never prose
inside rectangles.** The v2 versions of Figures 2 and 3 were vertical lists of
full sentences with arrows between them; the reader learned nothing from the
geometry. Here the objects are the argument:

* anonymous ring tokens versus named queue cells encode that the ring records
  jobs while the queue records order, so a scheduled worker takes the next
  available job rather than a reserved packet;
* a bracket over exactly *k* countable tokens encodes the per-pass bound as a
  measured extent;
* one NAPI box with one pull arrow encodes "one CPU", not "k CPUs";
* the ready follower staying behind the head in both panels encodes that
  ordering is preserved.

Layout is measured, not eyeballed. Every box, chip and label is registered with
Fig.claim(), which raises on overlap or on leaving the canvas, so the build
fails rather than shipping a collision.

Usage:  python3 scripts/paper/make_conceptual_v3.py --all
"""

from __future__ import annotations

import argparse

from v3_style import (BOLD, COL, FONT, FULL, GRID, INK, LE, MICRO, MID, MIDDOT,
                      MINUS, PEND, STEAL, SZ_BODY, SZ_NOTE, SZ_PANEL, WAKE,
                      WHITE, Collide, Fig, Rect, ROOT, W_ACT, W_BORDER,
                      W_FLOW, W_GRID, W_REF, box_size, tint, tw)

OUT = ROOT / "paper" / "figures" / "conceptual"

DASH_PUB = (2.4, 1.8)     # completion state published back to the queue
DASH_REF = (2.6, 2.0)     # time guide lines
DOT = (0.8, 1.8)          # inspection / secondary relation


# ===========================================================================
# V3-1  WireGuard receive architecture
# ===========================================================================
def figure_architecture() -> None:
    """One packet enters; two structures record it; two contexts act on it.

    A single ingress row forks into two lanes of identical geometry. That
    shape is the message: the left lane is the per-peer *ordered* path that
    ends at the network stack, the right lane is the device-wide *shared
    parallel* path that only publishes state back. Reading either lane top to
    bottom answers "what happens next"; comparing them answers "why are there
    two".

    Two encodings do work that would otherwise need a sentence:

    * **Chamfered boxes mark a NAPI execution context** and nothing else in
      the figure set uses that shape. The two contexts therefore read as the
      same kind of object, then separate by hue and by their own labels.
      Steering acts on the driver one; blocking and stealing concern the
      WireGuard one.
    * **Ring tokens are anonymous; queue cells are named.** The ring records
      jobs, the queue records order, so scheduling a worker cannot be read as
      reserving a particular packet. The caption states the fact once; the
      graphic does not repeat it.
    """
    H = 232.0
    f = Fig(OUT / "v3_architecture.pdf", FULL, H,
            "WireGuard receive architecture")

    # ---------------- lanes (drawn first: they are backgrounds) -----------
    # Each lane reserves a header strip for its own title, so a lane title can
    # never be read as belonging to the structure beneath it.
    gut = 30.0
    lane_w = (FULL - 16.0 - gut) / 2.0
    left = Rect(8.0, 8.0, 8.0 + lane_w, 148.0, "ordered-lane")
    right = Rect(left.x1 + gut, 8.0, FULL - 8.0, 148.0, "shared-lane")
    f.band(left, "per-peer ordered release", STEAL)
    f.band(right, "shared parallel work", PEND)

    y_queue = 108.0        # ordered queue  |  decrypt ring
    y_pub = 72.0           # completion channel, free of every box
    y_cons = 40.0          # ordered-delivery NAPI + stack  |  workers
    y_fork = 161.0
    y_ing = 194.0

    # ---------------- ingress row ----------------
    ing: list[Rect] = []
    x = 8.0
    for lines, kind in [(["NIC"], "plain"),
                        (["hardware", "RX queue"], "plain"),
                        (["NIC-driver NAPI"], "napi"),
                        (["UDP / WireGuard", "receive"], "plain")]:
        bw, _ = box_size(lines)
        cx = x + bw / 2
        if kind == "napi":
            r = f.chamfer(cx, y_ing, lines, tint(MID, 14), MID, min_w=bw)
        else:
            r = f.box(cx, y_ing, lines, fill=tint(INK, 5))
        ing.append(r)
        x = r.x1 + 20.0
    for a, b in zip(ing, ing[1:]):
        f.path([(a.x1, y_ing), (b.x0, y_ing)], INK, W_FLOW)
    enq = ing[-1]

    # where receive steering acts, braced over the objects it acts on
    y_br = ing[0].y1 + 6.0
    f.line(ing[1].x0, y_br, ing[2].x1, y_br, MID, 0.8)
    f.line(ing[1].x0, y_br, ing[1].x0, y_br - 3.0, MID, 0.8)
    f.line(ing[2].x1, y_br, ing[2].x1, y_br - 3.0, MID, 0.8)
    f.text((ing[1].x0 + ing[2].x1) / 2, y_br + 2.5,
           "receive steering acts here", SZ_NOTE, MID, FONT, "s")

    # ---------------- the fork: one packet reaches both structures --------
    cw, ch = 60.0, 27.0
    qx0 = left.cx - 1.5 * cw
    cells: list[Rect] = []
    for i, (name, state, accent) in enumerate(
            [("P1", "UNCRYPTED", PEND), ("P2", "CRYPTED", WAKE),
             ("P3", "UNCRYPTED", PEND)]):
        r = Rect(qx0 + i * cw, y_queue - ch / 2, qx0 + (i + 1) * cw,
                 y_queue + ch / 2, f"cell{name}")
        f.cell(r, name, state, accent)
        cells.append(r)

    ring = Rect(right.cx - 100.0, y_queue - 15.0, right.cx + 100.0,
                y_queue + 15.0, "ring")
    f.rrect(ring, tint(PEND, 10), PEND, 0.9)
    f.claim(ring)
    for i in range(6):
        f.token(ring.x0 + 25.0 + i * 30.0, y_queue)

    # The packet joins the queue at the tail and the ring at an arbitrary
    # slot, so the two arms land on P3 and on the ring's left end. Both
    # descent columns are kept clear of every structure label: a connector
    # running through a glyph is the one collision `claim` cannot see.
    x_ring_in = ring.x0 + 25.0
    f.path([(enq.cx, enq.y0), (enq.cx, y_fork)], INK, W_FLOW, head=False)
    f.line(cells[2].cx, y_fork, x_ring_in, y_fork, INK, W_FLOW)
    f.path([(cells[2].cx, y_fork), (cells[2].cx, cells[2].y1)], INK, W_FLOW)
    f.path([(x_ring_in, y_fork), (x_ring_in, ring.y1)], INK, W_FLOW)
    f.chip(215.0, y_fork + 3.0, ["the same packet"], anchor="s")

    # ---------------- left lane: ordered release --------------------------
    f.line(cells[0].x0 - 3.0, cells[0].y0 - 2.0,
           cells[0].x0 - 3.0, cells[0].y1 + 2.0, INK, 1.8)
    f.text(cells[0].cx, cells[0].y1 + 3.0, "head", SZ_NOTE, INK, FONT, "s")
    f.text(cells[2].cx, cells[0].y0 - 3.0, "per-peer ordered queue",
           SZ_NOTE, MID, FONT, "n")

    napi_lines = ["WireGuard per-peer", "ordered-delivery NAPI"]
    nw, _ = box_size(napi_lines)
    wg_napi = f.chamfer(left.x0 + 14.0 + nw / 2, y_cons, napi_lines,
                        tint(STEAL, 13), STEAL)
    stack = f.box(wg_napi.x1 + 17.0 + 35.6, y_cons, ["network stack"],
                  fill=tint(INK, 5))
    f.path([(cells[0].cx, cells[0].y0), (cells[0].cx, wg_napi.y1)],
           STEAL, W_ACT)
    f.path([(wg_napi.x1, y_cons), (stack.x0, y_cons)], STEAL, W_ACT)

    # ---------------- right lane: shared parallel work --------------------
    f.text(ring.cx + 30.0, ring.y1 + 3.0, "device-wide decrypt ring",
           SZ_NOTE, MID, FONT, "s")
    wk: list[Rect] = []
    ww, _ = box_size(["worker"])
    wx0 = right.cx - (3 * ww + 2 * 14.0) / 2
    for i in range(3):
        wk.append(f.box(wx0 + ww / 2 + i * (ww + 14.0), y_cons, ["worker"],
                        fill=tint(WAKE, 12), stroke=WAKE))
    f.text(wk[1].cx, wk[0].y0 - 3.0, "normal per-CPU decrypt workers",
           SZ_NOTE, MID, FONT, "n")
    for r in wk:
        f.path([(r.cx, ring.y0), (r.cx, r.y1)], PEND, W_FLOW)

    # ---------------- completion state returns to the ordered queue -------
    # Routed through the empty gutter so it crosses no other connector: the
    # shared lane publishes state, it does not deliver.
    f.path([(wk[0].x0, y_cons), (left.x1 + gut / 2, y_cons),
            (left.x1 + gut / 2, y_pub), (cells[1].cx, y_pub),
            (cells[1].cx, cells[1].y0)], WAKE, W_FLOW, DASH_PUB)
    f.chip((cells[1].cx + left.x1 + gut / 2) / 2, y_pub,
           ["publishes CRYPTED / DEAD"], color=WAKE)

    f.save()
    print(f"V3-1  {f.width:.0f}x{f.height:.0f}  -> v3_architecture.pdf")


# ===========================================================================
# V3-2  execution-order inversion
# ===========================================================================
def figure_inversion(width: float = FULL, out_name: str = "v3_inversion.pdf",
                     quiet: bool = False) -> Fig:
    """The smallest case in which a poll runs and delivers nothing.

    Four lanes on one schematic time axis. Three choices carry scientific
    weight:

    * **Two discrete poll boxes with a visible gap.** A single box spanning
      the interval would say the poll stays blocked. It does not: it observes
      the incomplete head, delivers zero, and completes. A later poll delivers.
    * **No ring and no worker appear.** The figure must not imply that P1 is
      necessarily still queued in the device ring, or that worker scheduling
      is the only source of the delay. Only arrival, decryption, poll and
      delivery are drawn, because only those four are being claimed.
    * **P2 is delivered, not dropped.** The final interval names both packets
      in order, so holding the ready follower reads as correct ordered
      delivery rather than loss.

    Durations are schematic: there is no numeric time axis.
    """
    H = 180.0
    f = Fig(OUT / out_name, width, H, "Execution-order inversion")

    lanes = [("arrival", ["arrival"], 158.0),
             ("decryption", ["decryption"], 120.0),
             ("poll", ["ordered-delivery", "poll"], 68.0),
             ("delivery", ["delivery"], 26.0)]
    lab_w = max(max(tw(s, SZ_NOTE) for s in block) for _, block, _ in lanes)
    t0 = 6.0 + lab_w + 12.0
    unit = (width - t0 - 26.0) / 9.0

    def T(v: float) -> float:
        return t0 + v * unit

    y = {k: v for k, _, v in lanes}
    for _, block, ly in lanes:
        f.block(6.0 + lab_w, ly, block, SZ_NOTE, INK, FONT, "e", align="right")

    # ---- arrival: P1 first, then P2 ----
    for label, t in (("P1", 0.35), ("P2", 1.35)):
        f.path([(T(t), y["arrival"] + 8.0), (T(t), y["arrival"] - 8.0)],
               INK, W_FLOW)
        f.chip(T(t) - 7.0, y["arrival"], [label], anchor="e")

    # ---- decryption: P1 starts first and finishes second ----
    # P1's bar is the lower of the two so that it borders the poll lane: the
    # poll inspects P1's state, and the inspection line then reaches it
    # without passing behind P2's completion label. Arrival order is carried
    # by the arrival ticks and by the bars' left edges, not by lane order.
    yb = y["decryption"]
    r2 = Rect(T(1.85), yb + 2.0, T(3.4), yb + 16.0, "P2bar")
    f.rrect(r2, tint(WAKE, 20), WAKE, W_BORDER, 1.5)
    f.block(r2.cx, r2.cy, ["P2"], SZ_NOTE, INK, FONT, "c", claim=False)
    f.claim(r2)
    r1 = Rect(T(0.85), yb - 16.0, T(5.9), yb - 2.0, "P1bar")
    f.rrect(r1, tint(PEND, 26), PEND, W_BORDER, 1.5)
    f.block(r1.cx, r1.cy, ["P1 decrypting"], SZ_NOTE, INK, FONT, "c",
            claim=False)
    f.claim(r1)
    f.text(r2.x1 + 5.0, r2.cy, "P2 CRYPTED first", SZ_NOTE, WAKE, FONT, "w")
    f.text(r1.x1 + 5.0, r1.cy, "P1 CRYPTED", SZ_NOTE, WAKE, FONT, "w")

    # ---- polls: two discrete invocations, with a visible gap ----
    yp = y["poll"]
    polls = []
    for a_, b_ in ((3.70, 4.30), (6.60, 7.20)):
        r = Rect(T(a_), yp - 8.0, T(b_), yp + 8.0, f"poll{a_}")
        f.rrect(r, tint(STEAL, 16), STEAL, 0.9, 1.5)
        f.claim(r)
        polls.append(r)

    # The two completion instants. The guides stop below the decryption lane:
    # the bars' own right edges already mark those instants, and a guide run
    # any higher would have to pass behind the inspection label.
    for t in (3.4, 5.9):
        f.line(T(t), y["delivery"] - 10.0, T(t), yp + 10.0, MID, W_REF,
               DASH_REF)

    # what the first poll observed -- an inspection of the head, not a wait
    f.path([(polls[0].cx, polls[0].y1), (polls[0].cx, r1.y0 - 1.0)],
           STEAL, 0.8, DOT)
    f.chip(polls[0].cx + 4.0, 88.0, ["head still UNCRYPTED"], anchor="w",
           color=STEAL)
    f.chip(polls[0].x1 + 5.0, yp, ["0 delivered"], anchor="w", color=STEAL)
    f.chip(polls[1].x1 + 5.0, yp, ["a later poll delivers"], anchor="w",
           color=STEAL)

    # ---- delivery: one blocked interval, then both packets in order ----
    # The blocked interval runs exactly between the two completion instants,
    # so the guides land on its edges. The gap before the delivery block is
    # deliberate: delivery resumes when a later poll runs, not at the instant
    # P1 completes.
    yv = y["delivery"]
    blocked = Rect(T(3.4), yv - 9.0, T(5.9), yv + 9.0, "blocked")
    f.rrect(blocked, tint(PEND, 32), PEND, 0.9, 1.5)
    f.claim(blocked)
    f.block(blocked.cx, yv, ["cannot advance"], SZ_NOTE, INK, FONT, "c",
            claim=False)
    done = Rect(T(6.6), yv - 9.0, T(8.2), yv + 9.0, "delivered")
    f.rrect(done, tint(WAKE, 20), WAKE, 0.9, 1.5)
    f.claim(done)
    f.block(done.cx, yv, ["P1, then P2"], SZ_NOTE, INK, FONT, "c",
            claim=False)
    f.path([(done.x1 + 5.0, yv), (done.x1 + 18.0, yv)], MID, 0.8)
    f.text(done.x1 + 21.0, yv, "time", SZ_NOTE, MID, FONT, "w")

    f.save()
    if not quiet:
        print(f"V3-2  {f.width:.0f}x{f.height:.0f}  -> {out_name}")
    return f


# ===========================================================================
# V3-3  stock versus bounded stealing
# ===========================================================================
def figure_stock_vs_steal() -> None:
    """The mechanism, drawn with the system's own objects.

    Both panels contain the *same* five structures at the *same* coordinates:
    the network stack, the per-peer ordered queue with an incomplete head and
    a ready follower, one NAPI CPU, the device-wide ring holding pending job
    tokens, and the normal worker lane. Only the arrows differ. Identical
    geometry makes the comparison instant, and it stops the reader inferring
    that stealing adds structure when all it adds is an action.

    Guardrails encoded in the geometry (SCIENTIFIC_GUARDRAILS.md), so that
    each one can be read without reading any text:

    * **one** NAPI box and **one** pull arrow -- k is not a CPU, thread or
      worker count;
    * a bracket spanning exactly k tokens that stay individually countable --
      k is a per-pass job bound, not a stream;
    * the tokens are anonymous and identical -- a stolen job need not belong
      to the blocked peer, and no token is drawn as "the head's job";
    * the ring is equally full in both panels -- stealing does not drain it,
      and panel (a) does not claim the blocked packet is still in it;
    * the ready follower P2 stays behind the head in both panels, and the
      release arrow still leaves from the head -- ordering is never bypassed;
    * the worker lane is present and running in both panels -- normal workers
      do not stop while the NAPI CPU decrypts;
    * release is blocked at the head in (a) and completes from the head in
      (b), against the *same* network stack box, so the outcome difference is
      a difference in one arrow.
    """
    H = 262.0
    f = Fig(OUT / "v3_stock_vs_steal.pdf", FULL, H,
            "Stock behaviour versus one bounded stealing pass")

    gut = 46.0                      # wider than the v2 panel gutter (34)
    pw = (FULL - 12.0 - gut) / 2.0
    panels = [Rect(6.0, 18.0, 6.0 + pw, 236.0, "A"),
              Rect(6.0 + pw + gut, 18.0, FULL - 6.0, 236.0, "B")]

    f.panel_label(panels[0].x0, H - 6.0, "a", "Stock")
    f.panel_label(panels[1].x0, H - 6.0, "b", "Bounded stealing (wg_steal)")

    # a full-height rule in the gutter: two readings of the same system
    f.line(panels[0].x1 + gut / 2, 20.0, panels[0].x1 + gut / 2, H - 18.0,
           GRID, 0.8)

    y_stack = 222.0
    y_queue = 194.0
    y_napi = 148.0
    y_ring = 74.0
    y_work = 34.0

    def scaffold(p: Rect) -> dict:
        """The five shared structures, identical in both panels."""
        stack = f.box(p.x1 - 40.0, y_stack, ["network stack"],
                      fill=tint(INK, 5), size=SZ_NOTE)

        cw, ch = 60.0, 27.0
        qx0 = p.cx - 1.5 * cw
        cells = []
        for i, (name, state, accent) in enumerate(
                [("P1", "UNCRYPTED", PEND), ("P2", "CRYPTED", WAKE),
                 ("P3", "UNCRYPTED", PEND)]):
            r = Rect(qx0 + i * cw, y_queue - ch / 2, qx0 + (i + 1) * cw,
                     y_queue + ch / 2, f"{p.name}cell{name}")
            f.cell(r, name, state, accent)
            cells.append(r)
        f.line(cells[0].x0 - 3.0, cells[0].y0 - 2.0,
               cells[0].x0 - 3.0, cells[0].y1 + 2.0, INK, 1.8)
        f.text(cells[0].cx, cells[0].y1 + 3.0, "head", SZ_NOTE, INK, FONT,
               "s")

        napi = f.chamfer(p.cx, y_napi, ["one WireGuard", "NAPI CPU"],
                         tint(STEAL, 13), STEAL)

        ring = Rect(p.cx - 96.0, y_ring - 14.0, p.cx + 96.0, y_ring + 14.0,
                    f"{p.name}ring")
        f.rrect(ring, tint(PEND, 10), PEND, 0.9)
        f.claim(ring)
        # Eight identical, anonymous, equally pending tokens in both panels.
        tokens = [ring.x0 + 18.0 + i * 22.0 for i in range(8)]
        for x in tokens:
            f.token(x, y_ring)
        f.text(ring.x1 - 55.0, ring.y0 - 3.0, "device-wide decrypt ring",
               SZ_NOTE, MID, FONT, "n")

        lane = Rect(p.x0, y_work - 13.0, p.x1, y_work + 13.0, f"{p.name}lane")
        f.rrect(lane, tint(WAKE, 7), WAKE, 0.5, 3.0, dash=(2.4, 1.8))
        f.claim(lane)
        ww, _ = box_size(["worker"], SZ_NOTE)
        wk = [f.box(lane.x0 + 14.0 + ww / 2 + i * (ww + 12.0), y_work,
                    ["worker"], fill=tint(WAKE, 14), stroke=WAKE,
                    size=SZ_NOTE, claim=False) for i in range(2)]
        f.text(wk[-1].x1 + 8.0, y_work, "keep running", SZ_NOTE, MID, FONT,
               "w", claim=False)
        for r in wk:
            f.path([(r.cx, r.y1), (r.cx, ring.y0)], WAKE, 0.8)

        # the head-inspection connector, identical in both panels
        mid = (napi.y1 + cells[0].y0) / 2
        return {"cells": cells, "napi": napi, "ring": ring, "tokens": tokens,
                "lane": lane, "stack": stack, "mid": mid, "panel": p}

    A = scaffold(panels[0])
    B = scaffold(panels[1])

    def head_arrow(S: dict, label: str) -> None:
        """NAPI CPU reaches the ordered head. Same route in both panels."""
        p, napi, head = S["panel"], S["napi"], S["cells"][0]
        f.path([(p.cx, napi.y1), (p.cx, S["mid"]), (head.cx, S["mid"]),
                (head.cx, head.y0)], STEAL, W_ACT)
        f.chip((p.cx + head.cx) / 2, S["mid"], [label], color=STEAL)

    # ---------------- panel (a): reach the head, release nothing ----------
    head_arrow(A, "reaches the head")
    f.chip(A["panel"].x0 + 76.0, 118.0, ["0 delivered, poll returns"],
           anchor="w", color=STEAL)
    # release is blocked at the head: a stub that ends in a bar, against the
    # same network stack panel (b) reaches
    hxa = A["cells"][0].cx + 18.0
    f.path([(hxa, A["cells"][0].y1), (hxa, y_stack)], PEND, W_ACT, head=False)
    f.line(hxa - 11.0, y_stack, hxa + 11.0, y_stack, PEND, 2.2)
    f.text(A["ring"].x0 + 96.0, A["ring"].y1 + 6.0, "jobs stay pending",
           SZ_NOTE, MID, FONT, "w")

    # ---------------- panel (b): one bounded pass on the same CPU ---------
    K = 4
    f.bracket(B["tokens"][0] - 8.0, B["tokens"][K - 1] + 8.0,
              B["ring"].y1 + 2.0, f"{LE} k jobs per pass", STEAL, 4.0,
              below=False, align="end")
    # one CPU, one pull arrow
    f.path([(B["napi"].x0 - 8.0, y_napi - 8.0),
            (B["napi"].x0 - 8.0, B["ring"].y1)], STEAL, W_ACT)
    f.chip(B["napi"].x0 - 10.0, 136.0, ["pulls"], anchor="e", color=STEAL)
    f.chip(B["panel"].x0 + 76.0, 118.0, ["decrypts them in sequence"],
           anchor="w", color=STEAL)
    # each stolen job finishes through the normal per-peer completion path:
    # the same dashed teal arrow the workers' completions use elsewhere
    f.path([(B["napi"].x1 + 8.0, y_napi + 6.0),
            (B["napi"].x1 + 8.0, B["cells"][2].y0)], WAKE, W_FLOW, DASH_PUB)
    f.chip(B["napi"].x1 + 10.0, 150.0, ["normal", "completion", "path"],
           anchor="w", color=WAKE)
    head_arrow(B, "rechecks the head")
    # release resumes, still from the head and still in order
    hxb = B["cells"][0].cx + 18.0
    f.path([(hxb, B["cells"][0].y1), (hxb, y_stack), (B["stack"].x0, y_stack)],
           WAKE, W_ACT)
    f.chip((hxb + B["stack"].x0) / 2, y_stack, ["P1, then P2"], color=WAKE)

    # ---------------- invariant footer -------------------------------------
    f.line(6.0, 12.0, FULL - 6.0, 12.0, GRID, W_GRID)
    f.text(FULL / 2, 5.0,
           f"one CPU   {MIDDOT}   {LE} k per pass   {MIDDOT}   "
           f"head order unchanged", SZ_NOTE, MID, FONT, "s")

    f.save()
    print(f"V3-3  {f.width:.0f}x{f.height:.0f}  -> v3_stock_vs_steal.pdf")


FIGURES = {
    "architecture": figure_architecture,
    "inversion": figure_inversion,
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
