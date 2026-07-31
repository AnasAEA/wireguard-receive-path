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

    Two *packet state tracks* and two *system lanes* share one left-to-right
    time axis, and six aligned event guides t1..t6 tie every transition to an
    instant on that axis. The reader follows the guides, not the caption.

    The earlier draft drew the same facts as four loosely coupled rows:
    arrival ticks floated a unit to the left of the decrypt bars they opened,
    the states `UNCRYPTED` and `CRYPTED` were named only in free annotations,
    and the inspection connector left the first poll and pointed *backwards*
    into the middle of P1's bar. Nothing forced the eye through the sequence,
    so the caption had to reconstruct it. Four changes fix that:

    * **Arrival and decryption are one object.** A packet's row is its state
      over time: the arrival marker's tip touches the decrypt interval it
      opens at t1 (t2 for P2), the interval carries the state name, and a
      heavy transition tick ends it at the completion instant. No arrow floats
      free of the interval it refers to.
    * **Six shared guides carry the causality.** Drawn behind the lanes, they
      are occluded by the bars, so the guide at t4 visibly *enters* P1's
      decrypt interval: at that instant P1 is mid-decrypt. The backward
      inspection connector is gone; alignment replaced it.
    * **Two discrete poll events with a visible gap.** A single box spanning
      the interval would say the poll stays blocked. It does not: it reads the
      head, delivers zero, and returns. What it saw is a compact keyed callout
      attached to the poll box itself, not a note near it.
    * **The blocked interval is delivery state, not work.** It is a light
      shaded region behind the delivery lane -- not a filled bar in the same
      weight as an active decrypt interval, which is what made the amber
      `cannot advance` block read as a running operation.

    Three encodings carry scientific weight and may not be simplified away:

    * **No ring and no worker appear.** The figure must not imply that P1 is
      necessarily still queued in the device ring, or that worker scheduling
      is the only source of the delay. Only the two packets, the poll and the
      delivery outcome are drawn, because only those are being claimed.
    * **P2 is held, not dropped.** Its track continues past t3 as a ready
      interval labelled `held behind P1`, and both packets appear at t6 in
      order, so the delay reads as correct ordered delivery rather than loss.
    * **The poll boxes are compact and separated.** Their width is a label
      box, not a duration; the gap between them is what says the poll did not
      stay resident for the blocked interval.

    Durations are schematic: the axis carries event names, never numbers.
    """
    H = 184.0
    f = Fig(OUT / out_name, width, H, "Execution-order inversion")

    # ---------------- lanes and the one shared time axis -------------------
    lanes = [("p1", ["P1 state"], 158.0),
             ("p2", ["P2 state"], 120.0),
             ("napi", ["WireGuard", "ordered-delivery", "NAPI"], 87.0),
             ("del", ["delivered", "packets"], 55.0)]
    lab_w = max(max(tw(s, SZ_NOTE) for s in block) for _, block, _ in lanes)
    t0 = 6.0 + lab_w + 12.0
    unit = (width - t0 - 12.0) / 10.0

    def T(v: float) -> float:
        return t0 + v * unit

    y = {k: v for k, _, v in lanes}
    for _, block, ly in lanes:
        f.block(6.0 + lab_w, ly, block, SZ_NOTE, INK, FONT, "e", align="right")

    # The six instants the figure claims, in order. Spacing is chosen so that
    # P1's interval is unmistakably the longer one and so that t4..t5 is wide
    # enough to hold the blocked-delivery label without shrinking type.
    EV = {1: 0.50, 2: 1.60, 3: 3.60, 4: 4.40, 5: 7.40, 6: 8.35}

    Y_AXIS, Y_TICK, Y_GUIDE = 8.0, 13.0, 21.0
    GUIDE = tint(INK, 30)

    # Guides first: everything else is drawn over them, so an interval that
    # covers an instant hides its guide, which is exactly the reading wanted
    # at t4 -- the poll happens while P1 is still inside its decrypt interval.
    for v in EV.values():
        f.line(T(v), Y_GUIDE, T(v), y["p1"] + 8.0, GUIDE, W_REF, DASH_REF)

    # one time arrow under the whole diagram, not a stub beside the last block
    f.path([(6.0, Y_AXIS), (width - 6.0, Y_AXIS)], MID, 0.9)
    f.text(6.0, Y_TICK + 3.1, "time", SZ_NOTE, MID, FONT, "w")
    for i, v in EV.items():
        f.line(T(v), Y_AXIS, T(v), Y_AXIS + 3.5, MID, 0.7)
        f.text(T(v), Y_TICK, f"t{i}", SZ_NOTE, MID, FONT, "s")

    # ---------------- packet-track primitives ------------------------------
    def arrives(x: float, y_top: float, color) -> None:
        """Arrival: a solid wedge whose tip touches the interval it opens.

        Tying the marker to the bar edge is the whole point -- the previous
        draft's free-floating tick sat a unit away from the decrypt bar and
        left the reader to infer that they were the same event.
        """
        s = 4.0
        f.c.saveState()
        f.c.setFillColor(color)
        f.c.setStrokeColor(color)
        f.c.setLineWidth(0.6)
        p = f.c.beginPath()
        p.moveTo(x, y_top + 0.8)
        p.lineTo(x - s, y_top + 0.8 + s * 1.6)
        p.lineTo(x + s, y_top + 0.8 + s * 1.6)
        p.close()
        f.c.drawPath(p, stroke=1, fill=1)
        f.c.restoreState()
        f.claim(Rect(x - s, y_top + 0.8, x + s, y_top + 0.8 + s * 1.6,
                     "arrival"))
        f.text(x + s + 4.0, y_top + 9.0, "arrives", SZ_NOTE, INK, FONT, "w")

    def crypted(x: float, yc: float) -> None:
        """The completion instant: a heavy tick on the track, named above it.

        Written out rather than left to hue, so the transition survives
        grayscale and matches the `CRYPTED` cells of Figures 1 and 3.
        """
        f.line(x, yc - 10.0, x, yc + 10.0, WAKE, 2.2)
        f.chip(x, yc + 17.0, ["CRYPTED"], color=WAKE)

    def ready(x0: float, x1: float, yc: float, label: str) -> Rect:
        """Completed, ordered behind the head, not yet released. Drawn thinner
        and dashed so it can never be mistaken for running decrypt work."""
        r = Rect(x0, yc - 6.0, x1, yc + 6.0, f"ready:{label[:12]}")
        f.rrect(r, tint(WAKE, 9), WAKE, 0.7, 1.5, dash=(2.2, 1.6))
        f.block(r.cx, r.cy, [label], SZ_NOTE, INK, FONT, "c", claim=False)
        return f.claim(r)

    # ---------------- P1: arrives first, decrypts longest ------------------
    y1 = y["p1"]
    b1 = Rect(T(EV[1]), y1 - 8.0, T(EV[5]), y1 + 8.0, "P1decrypt")
    f.rrect(b1, tint(PEND, 26), PEND, W_BORDER, 1.5)
    f.block(b1.cx, b1.cy, [f"decrypting   {MIDDOT}   UNCRYPTED"], SZ_NOTE,
            INK, FONT, "c", claim=False)
    f.claim(b1)
    arrives(T(EV[1]), b1.y1, PEND)
    ready(T(EV[5]), T(EV[6]), y1, "ready")
    crypted(T(EV[5]), y1)

    # ---------------- P2: arrives second, completes first ------------------
    y2 = y["p2"]
    b2 = Rect(T(EV[2]), y2 - 8.0, T(EV[3]), y2 + 8.0, "P2decrypt")
    f.rrect(b2, tint(WAKE, 20), WAKE, W_BORDER, 1.5)
    f.block(b2.cx, b2.cy, ["decrypting"], SZ_NOTE, INK, FONT, "c",
            claim=False)
    f.claim(b2)
    arrives(T(EV[2]), b2.y1, WAKE)
    ready(T(EV[3]), T(EV[6]), y2, "ready, held behind P1")
    crypted(T(EV[3]), y2)

    # ---------------- the ordered-delivery NAPI: two discrete polls --------
    yn = y["napi"]
    poll1 = f.chamfer(T(EV[4]), yn, ["poll"], tint(STEAL, 16), STEAL,
                      SZ_NOTE, min_w=30.0)
    # What the poll read, as a ruled annotation rather than a bordered box.
    # A box here would put a second rectangle in the lane reaching most of the
    # way to t5, and horizontal extent in this lane means duration -- exactly
    # the "the poll stayed blocked" reading the two discrete events exist to
    # deny. Ragged left-aligned text under a rule cannot be read as an
    # interval.
    seen = ["head = P1", "state = UNCRYPTED", "return 0"]
    ax = poll1.x1 + 8.0
    note = f.block(ax + 5.0, yn, seen, SZ_NOTE, INK, FONT, "w", align="left")
    f.line(poll1.x1, yn, ax, yn, STEAL, 0.7)
    f.line(ax, note.y0, ax, note.y1, STEAL, 1.2)
    poll2 = f.chamfer(T(EV[6]), yn, ["poll"], tint(STEAL, 16), STEAL,
                      SZ_NOTE, min_w=30.0)

    # ---------------- delivery: nothing at t4, both packets at t6 ----------
    yd = y["del"]
    # A light shaded region, drawn behind the lane. It is the delivery *state*
    # over t4..t5; it is deliberately not the weight of a decrypt interval and
    # not the colour of a poll, so it cannot read as an operation in progress.
    blocked = Rect(T(EV[4]), 23.0, T(EV[5]), 67.0, "blocked")
    f.rrect(blocked, tint(PEND, 12), tint(PEND, 55), 0.7, 2.0)
    f.line(t0, yd, T(10.0), yd, tint(INK, 25), 0.7)
    f.c.saveState()
    f.c.setStrokeColor(MID)
    f.c.setFillColor(WHITE)
    f.c.setLineWidth(0.9)
    f.c.circle(T(EV[4]), yd, 4.0, stroke=1, fill=1)
    f.c.restoreState()
    f.claim(Rect(T(EV[4]) - 4.0, yd - 4.0, T(EV[4]) + 4.0, yd + 4.0, "zero"))
    # An open marker on the delivery track: at t4 the count released is zero.
    # Named above the track rather than on it, so no white patch has to be
    # punched through the shaded region to keep the label legible.
    f.text(T(EV[4]) + 6.0, yd + 7.0, "none", SZ_NOTE, MID, FONT, "w")
    f.block(blocked.cx, 35.5, ["delivery blocked by", "incomplete P1"],
            SZ_NOTE, INK, FONT, "c")

    d1 = f.box(T(EV[6]) + 8.0 + box_size(["P1"], SZ_NOTE)[0] / 2.0, yd,
               ["P1"], fill=tint(PEND, 26), stroke=PEND, size=SZ_NOTE)
    d2 = f.box(d1.x1 + 16.0 + box_size(["P2"], SZ_NOTE)[0] / 2.0, yd,
               ["P2"], fill=tint(WAKE, 20), stroke=WAKE, size=SZ_NOTE)
    f.path([(d1.x1 + 2.0, yd), (d2.x0 - 1.0, yd)], INK, 0.9)
    f.path([(T(EV[6]), poll2.y0), (T(EV[6]), yd), (d1.x0 - 3.0, yd)],
           STEAL, W_ACT)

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
