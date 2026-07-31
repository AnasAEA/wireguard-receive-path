#!/usr/bin/env python3
"""Shared drawing system for every v3 article figure.

Frozen by docs/paper/V3_FIGURE_IMPLEMENTATION_AUDIT.md. It is the v2 system
(docs/paper/V2_FIGURE_STYLE.md) carried forward with the v3 corrections, so the
whole figure set keeps one font, one palette, one geometry and one output
contract while dropping the habits that made the v2 set read like slides.

What v3 changes, and why:

* **Typography is unchanged.** Bitstream Vera Sans is ReportLab's own bundled
  face and is the direct ancestor of DejaVu Sans, so a TikZ half and a
  ReportLab half of the same figure set are one typeface in the Latin range.
  Keeping it means v2 and v3 assets can coexist during integration without a
  visible family shift.

* **One numeric convention, enforced in code.** ``num()`` is the only way a
  number reaches a tick label or an annotation. It emits a leading zero and a
  true minus (U+2212), so the v2 defect where ticks read ``.25`` while
  annotations read ``-0.1757`` cannot recur: there is no second code path.

* **Wider gutters.** v2 used 28--34 pt between panels. A gutter must be wide
  enough that a y-axis title, its tick labels and a panel title cannot read as
  belonging to the neighbouring panel, so v3 reserves each panel's gutter from
  its own share of the width *and* raises the inter-panel gap.

* **Clearance is asserted, not searched.** v2 searched for a non-overlapping
  spot for its mean annotation and trusted the search. v3 keeps the search but
  follows it with ``assert_clear()``, which re-measures the chosen rectangle
  against every protected mark and raises. An integration pass previously
  shipped an annotation overlap that three reviews missed; a build that cannot
  produce the overlap is the only durable fix.

* **New conceptual primitives.** Queue cells, ring tokens, chamfered NAPI
  context boxes and span brackets exist so a mechanism can be drawn with the
  system's own objects instead of sentences inside rectangles.

Units are PDF big points (1/72 in), so an authored width of 241 or 506 is
exactly ``\\columnwidth`` or ``\\textwidth`` in acmart[sigconf,10pt] and the
placement scale is 1.0: the authored point size is the printed point size.
"""

from __future__ import annotations

import math
from pathlib import Path

import reportlab
from reportlab import rl_config
from reportlab.lib.colors import Color, HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rl_canvas

ROOT = Path(__file__).resolve().parents[2]

# --------------------------------------------------------------------------
# canvas widths measured from acmart[sigconf,10pt]
# --------------------------------------------------------------------------
COL = 241.0     # \columnwidth  = 241.15 pt
FULL = 506.0    # \textwidth    = 506.295 pt

# --------------------------------------------------------------------------
# font: Bitstream Vera Sans, bundled with ReportLab
# --------------------------------------------------------------------------
FONT_DIR = Path(reportlab.__file__).resolve().parent / "fonts"
rl_config.TTFSearchPath.append(str(FONT_DIR))
pdfmetrics.registerFont(TTFont("V3Sans", str(FONT_DIR / "Vera.ttf")))
pdfmetrics.registerFont(TTFont("V3Sans-Bold", str(FONT_DIR / "VeraBd.ttf")))
pdfmetrics.registerFont(TTFont("V3Sans-Oblique", str(FONT_DIR / "VeraIt.ttf")))

FONT = "V3Sans"
BOLD = "V3Sans-Bold"
ITAL = "V3Sans-Oblique"

# type scale (printed sizes; scale 1.0)
SZ_PANEL = 9.5    # (a) (b) (c)
SZ_BODY = 9.0     # node text, axis titles, direct labels
SZ_TICK = 8.5     # tick labels
SZ_NOTE = 8.5     # short annotations, state chips
MIN_TYPE = 8.5    # nothing may be smaller

# --------------------------------------------------------------------------
# notation. These spellings are the only permitted ones (V2_FIGURE_STYLE 2).
# --------------------------------------------------------------------------
MINUS = "−"        # U+2212, never a hyphen in front of a number
MICRO = "µ"        # U+00B5
LE = "≤"           # U+2264
ENDASH = "–"       # U+2013, and only between the ends of a value range:
                   # a minus sign there would read as subtraction
MIDDOT = "·"       # U+00B7, invariant-strip separator
US = MICRO + "s"


def num(v: float, dec: int = 2, signed: bool = False) -> str:
    """The only numeric formatter in the figure set.

    One leading-zero convention and a true minus for ticks *and* annotations
    alike. v2 mixed ``.25`` on the axis with ``-0.1757`` in the annotation and
    used a hyphen for both; routing every number through here removes the
    possibility.
    """
    s = f"{abs(v):.{dec}f}"
    if v < 0:
        return MINUS + s
    return ("+" + s) if signed else s


def si(v: float) -> str:
    """Thousands-suffixed count for a tick label, e.g. 240000 -> '240k'."""
    if v == 0:
        return "0"
    if abs(v) >= 1000:
        q = v / 1000.0
        return (f"{q:.0f}" if abs(q - round(q)) < 1e-9 else f"{q:.1f}") + "k"
    return f"{v:.0f}"


# --------------------------------------------------------------------------
# palette: Okabe-Ito, restrained to the semantic roles the paper needs.
# A hue means one thing across the whole figure set.
# --------------------------------------------------------------------------
STOCK = HexColor("#D55E00")   # stock / off  (muted vermillion)
WAKE = HexColor("#009E73")    # wake treatment; also ready/CRYPTED
STEAL = HexColor("#0072B2")   # stealing; the WireGuard NAPI context
PEND = HexColor("#E69F00")    # incomplete / blocked / pending  (amber)
DEAD = HexColor("#C0392B")    # DEAD state only
BSTEAL = HexColor("#7B3294")  # bsteal4, the fourth treatment level
INK = HexColor("#1A1A1A")
MID = HexColor("#5A5A5A")
GRID = HexColor("#DCDCDC")
WHITE = HexColor("#FFFFFF")

# fixed marker shapes, constant across every figure
SHAPE = {"off": "circle", "both": "triangle",
         "steal4": "square", "bsteal4": "diamond"}
COLOR = {"off": STOCK, "both": WAKE, "steal4": STEAL, "bsteal4": BSTEAL}

# geometry constants
RADIUS = 2.0
W_BORDER = 0.6
W_GRID = 0.4
W_FLOW = 0.9
W_ACT = 1.4
W_REF = 0.7
PAD = 4.0
GAP_MIN = 3.0

# panel gutters. Wider than v2 (28-34) so no axis furniture can read as
# belonging to the neighbouring panel.
GUT2 = 42.0
GUT3 = 34.0


def tint(color: Color, pct: float) -> Color:
    """pct% of `color` mixed over white. Flat, never alpha, so grayscale and
    print behaviour are predictable."""
    f = pct / 100.0
    return Color(color.red * f + (1 - f), color.green * f + (1 - f),
                 color.blue * f + (1 - f))


class Collide(Exception):
    """Raised when the measured layout would overlap or leave the canvas."""


# --------------------------------------------------------------------------
# text metrics
# --------------------------------------------------------------------------
def tw(text: str, size: float, font: str = FONT) -> float:
    return pdfmetrics.stringWidth(text, font, size)


def line_height(size: float) -> float:
    return size * 1.20


def text_block(lines: list[str], size: float,
               font: str = FONT) -> tuple[float, float]:
    width = max((tw(line, size, font) for line in lines), default=0.0)
    return width, len(lines) * line_height(size)


def wrap(text: str | list[str], size: float, max_w: float,
         font: str = FONT) -> list[str]:
    paras = [text] if isinstance(text, str) else list(text)
    out: list[str] = []
    for para in paras:
        cur = ""
        for word in para.split():
            trial = f"{cur} {word}".strip()
            if cur and tw(trial, size, font) > max_w:
                out.append(cur)
                cur = word
            else:
                cur = trial
        out.append(cur)
    return out or [""]


def box_size(lines: list[str], size: float = SZ_BODY, font: str = FONT,
             min_w: float = 0.0, pad: float = PAD) -> tuple[float, float]:
    w, h = text_block(lines, size, font)
    return max(w + 2 * pad, min_w), h + 2 * pad


class Rect:
    __slots__ = ("x0", "y0", "x1", "y1", "name")

    def __init__(self, x0, y0, x1, y1, name=""):
        self.x0, self.y0, self.x1, self.y1, self.name = x0, y0, x1, y1, name

    @property
    def w(self):
        return self.x1 - self.x0

    @property
    def h(self):
        return self.y1 - self.y0

    @property
    def cx(self):
        return (self.x0 + self.x1) / 2

    @property
    def cy(self):
        return (self.y0 + self.y1) / 2

    def n(self):
        return (self.cx, self.y1)

    def s(self):
        return (self.cx, self.y0)

    def w_(self):
        return (self.x0, self.cy)

    def e(self):
        return (self.x1, self.cy)

    def grow(self, m):
        return Rect(self.x0 - m, self.y0 - m, self.x1 + m, self.y1 + m, self.name)

    def hits(self, other: "Rect") -> bool:
        return not (self.x1 <= other.x0 or other.x1 <= self.x0
                    or self.y1 <= other.y0 or other.y1 <= self.y0)

    def gap_to(self, other: "Rect") -> float:
        """Signed clearance: >0 means separated by that much, <=0 means they
        touch or overlap."""
        dx = max(other.x0 - self.x1, self.x0 - other.x1)
        dy = max(other.y0 - self.y1, self.y0 - other.y1)
        if dx >= 0 and dy >= 0:
            return math.hypot(dx, dy)
        return max(dx, dy)

    def __repr__(self):
        return (f"Rect({self.name} {self.x0:.1f},{self.y0:.1f}"
                f"-{self.x1:.1f},{self.y1:.1f})")


# --------------------------------------------------------------------------
# figure
# --------------------------------------------------------------------------
class Fig:
    """A single-page PDF with measured layout and self-checking geometry."""

    def __init__(self, out: Path, width: float, height: float, title: str):
        out.parent.mkdir(parents=True, exist_ok=True)
        self.width, self.height = width, height
        self.c = rl_canvas.Canvas(
            str(out), pagesize=(width, height),
            pageCompression=1, invariant=1,
            initialFontName=FONT, initialFontSize=SZ_BODY,
        )
        self.c.setTitle(title)
        self.c.setAuthor("WireGuard receive-path experiment artifact")
        self.c.setCreator("scripts/paper/v3_style.py")
        self.c.setSubject("Regenerated from committed evidence; see "
                          "docs/paper/V3_FIGURE_IMPLEMENTATION_AUDIT.md")
        self.boxes: list[Rect] = []       # collision set
        self.protected: list[Rect] = []   # marks an annotation may never touch
        self.min_size = 99.0

    # ---- bookkeeping ----
    def claim(self, rect: Rect, check: bool = True) -> Rect:
        """Register an inked region; raise if it overlaps or leaves the page.

        `check=False` opts the region out entirely. It is for content that is
        deliberately inside something already claimed -- text within its own
        box, tick labels within their axis gutter -- which would otherwise
        collide with its own container.
        """
        if not check:
            return rect
        if (rect.x0 < -0.01 or rect.y0 < -0.01
                or rect.x1 > self.width + 0.01
                or rect.y1 > self.height + 0.01):
            raise Collide(f"{rect} leaves the {self.width:.0f}x"
                          f"{self.height:.0f} canvas")
        for other in self.boxes:
            if rect.hits(other):
                raise Collide(f"{rect} overlaps {other}")
        self.boxes.append(rect)
        return rect

    def protect(self, rect: Rect) -> Rect:
        """Declare a region that no later annotation may come near.

        Observations, stems, reference lines and panel frames are registered
        here. `assert_clear` measures against this set, which is what turns a
        near-miss annotation into a build failure instead of a review finding.
        """
        self.protected.append(rect)
        return rect

    def assert_clear(self, rect: Rect, min_gap: float, what: str,
                     against: list[Rect] | None = None) -> None:
        """Fail the build if `rect` is closer than `min_gap` to a protected
        mark. Called after every annotation whose position is computed."""
        targets = self.protected if against is None else against
        worst, who = None, None
        for t in targets:
            g = rect.gap_to(t)
            if worst is None or g < worst:
                worst, who = g, t
        if worst is not None and worst < min_gap:
            raise Collide(
                f"annotation clearance failed for {what}: {rect} is "
                f"{worst:.2f} pt from {who}, minimum is {min_gap:.2f} pt")

    def _note_size(self, size: float) -> None:
        self.min_size = min(self.min_size, size)

    # ---- primitives ----
    def text(self, x: float, y: float, s: str, size: float = SZ_BODY,
             color: Color = INK, font: str = FONT, anchor: str = "w",
             claim: bool = True) -> Rect:
        """Place one line. `anchor` names the point (x, y) refers to.

        Vertical anchors use the cap-height box, which is what the eye aligns
        on, not the font bounding box.
        """
        self._note_size(size)
        width = tw(s, size, font)
        cap = size * 0.73
        if anchor in ("w", "c", "e"):
            y0 = y - cap / 2
        elif anchor in ("n", "nw", "ne"):
            y0 = y - cap
        else:
            y0 = y
        if anchor in ("w", "nw", "sw"):
            x0 = x
        elif anchor in ("c", "n", "s"):
            x0 = x - width / 2
        else:
            x0 = x - width
        self.c.setFillColor(color)
        self.c.setFont(font, size)
        self.c.drawString(x0, y0, s)
        return self.claim(Rect(x0, y0 - size * 0.10, x0 + width,
                               y0 + cap, f"text:{s[:22]}"), claim)

    def text_rect(self, x: float, y: float, s: str, size: float,
                  anchor: str = "sw") -> Rect:
        """The rectangle `text` would occupy, without drawing it. Lets a caller
        clearance-test a label before committing to the position."""
        width = tw(s, size)
        cap = size * 0.73
        if anchor in ("w", "c", "e"):
            y0 = y - cap / 2
        elif anchor in ("n", "nw", "ne"):
            y0 = y - cap
        else:
            y0 = y
        if anchor in ("w", "nw", "sw"):
            x0 = x
        elif anchor in ("c", "n", "s"):
            x0 = x - width / 2
        else:
            x0 = x - width
        return Rect(x0, y0 - size * 0.10, x0 + width, y0 + cap,
                    f"label:{s[:22]}")

    def block(self, x: float, y: float, lines: list[str],
              size: float = SZ_BODY, color: Color = INK, font: str = FONT,
              anchor: str = "c", align: str = "center",
              claim: bool = True) -> Rect:
        self._note_size(size)
        lh = line_height(size)
        width, height = text_block(lines, size, font)
        if anchor in ("w", "c", "e"):
            y0 = y - height / 2
        elif anchor in ("n", "nw", "ne"):
            y0 = y - height
        else:
            y0 = y
        if anchor in ("w", "nw", "sw"):
            x0 = x
        elif anchor in ("c", "n", "s"):
            x0 = x - width / 2
        else:
            x0 = x - width
        self.c.setFillColor(color)
        self.c.setFont(font, size)
        for i, line in enumerate(lines):
            ly = y0 + height - (i + 1) * lh + lh * 0.24
            if align == "center":
                lx = x0 + (width - tw(line, size, font)) / 2
            elif align == "right":
                lx = x0 + width - tw(line, size, font)
            else:
                lx = x0
            self.c.drawString(lx, ly, line)
        return self.claim(Rect(x0, y0, x0 + width, y0 + height,
                               f"block:{lines[0][:20]}"), claim)

    def rrect(self, r: Rect, fill: Color | None, stroke: Color | None,
              width: float = W_BORDER, radius: float = RADIUS,
              dash: tuple | None = None) -> None:
        self.c.saveState()
        if dash:
            self.c.setDash(*dash)
        self.c.setLineWidth(width)
        if stroke is not None:
            self.c.setStrokeColor(stroke)
        if fill is not None:
            self.c.setFillColor(fill)
        self.c.roundRect(r.x0, r.y0, r.w, r.h, radius,
                         stroke=1 if stroke is not None else 0,
                         fill=1 if fill is not None else 0)
        self.c.restoreState()

    def box(self, cx: float, cy: float, lines: list[str],
            fill: Color | None = None, stroke: Color = INK,
            size: float = SZ_BODY, font: str = FONT,
            text_color: Color = INK, min_w: float = 0.0,
            pad: float = PAD, radius: float = RADIUS,
            width: float = W_BORDER, claim: bool = True) -> Rect:
        tw_, th_ = text_block(lines, size, font)
        bw = max(tw_ + 2 * pad, min_w)
        bh = th_ + 2 * pad
        r = Rect(cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2,
                 f"box:{lines[0][:20]}")
        self.rrect(r, fill, stroke, width, radius)
        self.block(cx, cy, lines, size, text_color, font, "c", claim=False)
        self._note_size(size)
        return self.claim(r, claim)

    # ---- conceptual primitives ----
    def chamfer(self, cx: float, cy: float, lines: list[str],
                fill: Color, stroke: Color, size: float = SZ_BODY,
                font: str = FONT, min_w: float = 0.0, pad: float = PAD,
                cut: float = 5.0, width: float = 1.0,
                claim: bool = True) -> Rect:
        """A cut-corner box. Reserved for the two NAPI execution contexts.

        Shape carries the "this is a NAPI context" reading, so the two
        contexts stay distinguishable from every other object *and* from each
        other (they differ in fill and border hue) without relying on colour
        alone -- the corner cut survives grayscale.
        """
        tw_, th_ = text_block(lines, size, font)
        bw = max(tw_ + 2 * pad, min_w)
        bh = th_ + 2 * pad
        r = Rect(cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2,
                 f"napi:{lines[0][:18]}")
        self.c.saveState()
        self.c.setFillColor(fill)
        self.c.setStrokeColor(stroke)
        self.c.setLineWidth(width)
        p = self.c.beginPath()
        p.moveTo(r.x0 + cut, r.y0)
        p.lineTo(r.x1 - cut, r.y0)
        p.lineTo(r.x1, r.y0 + cut)
        p.lineTo(r.x1, r.y1 - cut)
        p.lineTo(r.x1 - cut, r.y1)
        p.lineTo(r.x0 + cut, r.y1)
        p.lineTo(r.x0, r.y1 - cut)
        p.lineTo(r.x0, r.y0 + cut)
        p.close()
        self.c.drawPath(p, stroke=1, fill=1)
        self.c.restoreState()
        self.block(cx, cy, lines, size, INK, font, "c", claim=False)
        self._note_size(size)
        return self.claim(r, claim)

    def token(self, cx: float, cy: float, s: float = 5.2,
              color: Color = PEND, fill: bool = True,
              width: float = 0.7) -> Rect:
        """One pending decrypt job in the device-wide ring.

        Drawn as a small square rather than a labelled box: a ring holds jobs,
        and the count of tokens is the message, so any glyph inside would only
        compete with it.
        """
        r = Rect(cx - s, cy - s, cx + s, cy + s, "token")
        self.c.saveState()
        self.c.setStrokeColor(color)
        self.c.setFillColor(tint(color, 45) if fill else WHITE)
        self.c.setLineWidth(width)
        self.c.roundRect(r.x0, r.y0, r.w, r.h, 1.2, stroke=1, fill=1)
        self.c.restoreState()
        return r

    def cell(self, r: Rect, label: str, state: str, accent: Color,
             size: float = SZ_NOTE, bold_state: bool = True) -> Rect:
        """One packet cell of the per-peer ordered queue: name over state.

        The state name is always written out, so `UNCRYPTED` versus `CRYPTED`
        survives grayscale without depending on amber versus teal.
        """
        self.rrect(r, tint(accent, 22), INK, W_BORDER, 1.5)
        lh = line_height(size)
        self.block(r.cx, r.cy + lh * 0.48, [label], size, INK, FONT, "c",
                   claim=False)
        # The state name is set at the same size as the packet name: it is the
        # channel that keeps UNCRYPTED and CRYPTED apart in grayscale, so it
        # may not be shrunk below the type floor to buy cell width.
        self.block(r.cx, r.cy - lh * 0.48, [state], size, INK,
                   BOLD if bold_state else FONT, "c", claim=False)
        self._note_size(size)
        return self.claim(r)

    def bracket(self, x0: float, x1: float, y: float, label: str,
                color: Color = STEAL, depth: float = 4.0,
                size: float = SZ_NOTE, below: bool = True,
                align: str = "center") -> Rect:
        """A span bracket with its label. Used for the per-pass job bound, so
        `<= k` is a measured extent over real tokens, not a sentence.

        `align="end"` puts the label beside the bracket's far arm instead of
        centred over the span. Centring reads better in isolation, but a
        centred label sits exactly where a connector into the bracketed
        objects has to pass; placing it at the arm keeps the span readable and
        the channel clear.
        """
        s = -1.0 if below else 1.0
        self.c.saveState()
        self.c.setStrokeColor(color)
        self.c.setLineWidth(0.9)
        p = self.c.beginPath()
        p.moveTo(x0, y + s * depth)
        p.lineTo(x0, y)
        p.lineTo(x1, y)
        p.lineTo(x1, y + s * depth)
        self.c.drawPath(p, stroke=1, fill=0)
        self.c.restoreState()
        if align == "end":
            return self.text(x1 + 4.0, y + s * depth, label, size, color,
                             FONT, "w")
        ty = y - 3.0 if below else y + 3.0
        return self.text((x0 + x1) / 2, ty, label, size, color, FONT,
                         "n" if below else "s")

    def band(self, r: Rect, label: str, color: Color,
             size: float = SZ_NOTE) -> Rect:
        """A tinted lane behind a group of objects, with its role named once
        on the lane itself. Replaces the v2 habit of explaining a group in a
        bordered note underneath it.

        The lane fill is a background and is deliberately not claimed -- the
        lane's contents sit on top of it. The *label* is claimed like any
        other glyph, because it is ink: an earlier draft let a lane title run
        through a structure name, which is exactly the class of defect the
        collision guard exists to prevent.
        """
        self.c.saveState()
        self.c.setFillColor(tint(color, 7))
        self.c.setStrokeColor(tint(color, 40))
        self.c.setLineWidth(0.5)
        self.c.roundRect(r.x0, r.y0, r.w, r.h, 3.0, stroke=1, fill=1)
        self.c.restoreState()
        self._note_size(size)
        base = r.y1 - size * 0.73 - 4.0
        self.c.setFillColor(color)
        self.c.setFont(BOLD, size)
        self.c.drawString(r.x0 + 6, base, label)
        return self.claim(Rect(r.x0 + 6, base - size * 0.10,
                               r.x0 + 6 + tw(label, size, BOLD),
                               base + size * 0.73, f"band:{label[:16]}"))

    def chip(self, x: float, y: float, lines: list[str],
             size: float = SZ_NOTE, color: Color = INK,
             anchor: str = "c", pad: float = 2.0,
             claim: bool = True) -> Rect:
        """A white-backed label. Used wherever text must sit near a connector,
        so the connector never runs through the glyphs."""
        tw_, th_ = text_block(lines, size)
        bw, bh = tw_ + 2 * pad, th_ + 2 * pad
        if anchor in ("w", "nw", "sw"):
            x0 = x
        elif anchor in ("c", "n", "s"):
            x0 = x - bw / 2
        else:
            x0 = x - bw
        if anchor in ("w", "c", "e"):
            y0 = y - bh / 2
        elif anchor in ("n", "nw", "ne"):
            y0 = y - bh
        else:
            y0 = y
        r = Rect(x0, y0, x0 + bw, y0 + bh, f"chip:{lines[0][:20]}")
        self.c.setFillColor(WHITE)
        self.c.rect(r.x0, r.y0, r.w, r.h, stroke=0, fill=1)
        self.block(r.cx, r.cy, lines, size, color, FONT, "c", claim=False)
        self._note_size(size)
        return self.claim(r, claim)

    # ---- connectors ----
    def path(self, pts: list[tuple[float, float]], color: Color = INK,
             width: float = W_FLOW, dash: tuple | None = None,
             head: bool = True, radius: float = 3.0) -> None:
        """Orthogonal polyline with rounded corners and one arrowhead."""
        self.c.saveState()
        self.c.setStrokeColor(color)
        self.c.setLineWidth(width)
        self.c.setLineCap(0)
        self.c.setLineJoin(1)
        if dash:
            self.c.setDash(*dash)
        end = list(pts[-1])
        if head:
            px, py = pts[-2]
            qx, qy = pts[-1]
            ang = math.atan2(qy - py, qx - px)
            back = 4.4
            end = [qx - back * math.cos(ang), qy - back * math.sin(ang)]
        walk = list(pts[:-1]) + [tuple(end)]
        p = self.c.beginPath()
        p.moveTo(*walk[0])
        for i in range(1, len(walk) - 1):
            ax, ay = walk[i - 1]
            bx, by = walk[i]
            cx, cy = walk[i + 1]
            d1 = math.hypot(bx - ax, by - ay)
            d2 = math.hypot(cx - bx, cy - by)
            r = min(radius, d1 / 2, d2 / 2)
            if r > 0.4:
                p.lineTo(bx - (bx - ax) / d1 * r, by - (by - ay) / d1 * r)
                p.curveTo(bx, by, bx, by,
                          bx + (cx - bx) / d2 * r, by + (cy - by) / d2 * r)
            else:
                p.lineTo(bx, by)
        p.lineTo(*walk[-1])
        self.c.drawPath(p, stroke=1, fill=0)
        self.c.restoreState()
        if head:
            self.arrowhead(pts[-2], pts[-1], color)

    def arrowhead(self, frm, to, color: Color, size: float = 4.6) -> None:
        ang = math.atan2(to[1] - frm[1], to[0] - frm[0])
        self.c.saveState()
        self.c.setFillColor(color)
        self.c.setStrokeColor(color)
        self.c.setLineWidth(0.3)
        p = self.c.beginPath()
        p.moveTo(*to)
        p.lineTo(to[0] - size * math.cos(ang - 0.40),
                 to[1] - size * math.sin(ang - 0.40))
        p.lineTo(to[0] - size * 0.72 * math.cos(ang),
                 to[1] - size * 0.72 * math.sin(ang))
        p.lineTo(to[0] - size * math.cos(ang + 0.40),
                 to[1] - size * math.sin(ang + 0.40))
        p.close()
        self.c.drawPath(p, stroke=1, fill=1)
        self.c.restoreState()

    def line(self, x0, y0, x1, y1, color: Color = INK,
             width: float = W_BORDER, dash: tuple | None = None) -> None:
        self.c.saveState()
        self.c.setStrokeColor(color)
        self.c.setLineWidth(width)
        if dash:
            self.c.setDash(*dash)
        self.c.line(x0, y0, x1, y1)
        self.c.restoreState()

    # ---- markers ----
    def marker(self, x: float, y: float, color: Color, shape: str = "circle",
               size: float = 2.9, fill: bool = True,
               width: float = 0.9) -> None:
        self.c.saveState()
        self.c.setStrokeColor(color)
        self.c.setFillColor(color if fill else WHITE)
        self.c.setLineWidth(width)
        if not fill:                # open markers get a white fill so they
            self.c.setFillColor(WHITE)   # stay countable when they overlap
        if shape == "circle":
            self.c.circle(x, y, size, stroke=1, fill=1)
        elif shape == "square":
            s = size * 0.90
            self.c.rect(x - s, y - s, 2 * s, 2 * s, stroke=1, fill=1)
        elif shape == "diamond":
            p = self.c.beginPath()
            p.moveTo(x, y + size * 1.28)
            p.lineTo(x + size * 1.05, y)
            p.lineTo(x, y - size * 1.28)
            p.lineTo(x - size * 1.05, y)
            p.close()
            self.c.drawPath(p, stroke=1, fill=1)
        elif shape == "triangle":
            p = self.c.beginPath()
            p.moveTo(x, y + size * 1.18)
            p.lineTo(x + size * 1.10, y - size * 0.78)
            p.lineTo(x - size * 1.10, y - size * 0.78)
            p.close()
            self.c.drawPath(p, stroke=1, fill=1)
        else:
            raise ValueError(shape)
        self.c.restoreState()
        self.protect(Rect(x - size * 1.3, y - size * 1.3,
                          x + size * 1.3, y + size * 1.3, "observation"))

    def panel_label(self, x: float, y: float, letter: str,
                    title: str = "") -> Rect:
        r = self.text(x, y, f"({letter})", SZ_PANEL, INK, BOLD, "nw")
        if title:
            self.text(r.x1 + 5, y, title, SZ_BODY, INK, FONT, "nw")
        return r

    # ---- output ----
    def save(self) -> None:
        if self.min_size < MIN_TYPE - 1e-6:
            raise Collide(f"type size {self.min_size} below the "
                          f"{MIN_TYPE} pt floor")
        self.c.showPage()
        self.c.save()


# --------------------------------------------------------------------------
# axes for quantitative panels
# --------------------------------------------------------------------------
class Axes:
    """A plot rectangle with linear scales, gridlines and ticks.

    The axis title is drawn inside the panel's own allotted strip, so it can
    never land in a neighbouring panel.
    """

    def __init__(self, fig: Fig, box: Rect,
                 xlim: tuple[float, float], ylim: tuple[float, float]):
        self.fig, self.box = fig, box
        self.xmin, self.xmax = xlim
        self.ymin, self.ymax = ylim
        self._tick_labels: list[str] = []

    def sx(self, v: float) -> float:
        return (self.box.x0
                + (v - self.xmin) * self.box.w / (self.xmax - self.xmin))

    def sy(self, v: float) -> float:
        return (self.box.y0
                + (v - self.ymin) * self.box.h / (self.ymax - self.ymin))

    def draw(self, xticks: list[tuple[float, str]],
             yticks: list[tuple[float, str]],
             xlabel: str = "", ylabel: str = "",
             ygrid: bool = True, xtick_size: float = SZ_TICK) -> None:
        f = self.fig
        if ygrid:
            for v, _ in yticks:
                f.line(self.box.x0, self.sy(v), self.box.x1, self.sy(v),
                       GRID, W_GRID)
        f.line(self.box.x0, self.box.y0, self.box.x0, self.box.y1, INK,
               W_BORDER)
        f.line(self.box.x0, self.box.y0, self.box.x1, self.box.y0, INK,
               W_BORDER)
        # the frame is protected: no annotation may sit on it
        f.protect(Rect(self.box.x0 - 1, self.box.y0 - 1,
                       self.box.x0 + 1, self.box.y1 + 1, "panel frame"))
        f.protect(Rect(self.box.x0 - 1, self.box.y0 - 1,
                       self.box.x1 + 1, self.box.y0 + 1, "panel baseline"))
        for v, label in yticks:
            f.line(self.box.x0 - 2.4, self.sy(v), self.box.x0, self.sy(v),
                   INK, W_BORDER)
            f.text(self.box.x0 - 4.2, self.sy(v), label, SZ_TICK, MID,
                   FONT, "e")
        for v, label in xticks:
            f.line(self.sx(v), self.box.y0 - 2.4, self.sx(v), self.box.y0,
                   INK, W_BORDER)
            f.text(self.sx(v), self.box.y0 - 5.0, label, xtick_size, MID,
                   FONT, "n")
        if xlabel:
            f.text(self.box.cx, self.box.y0 - 7.0 - xtick_size - 4.0,
                   xlabel, SZ_BODY, INK, FONT, "n")
        if ylabel:
            self.ylabel(ylabel)

    def ylabel(self, label: str, dx: float = 0.0) -> None:
        """Rotated y-axis title, placed from measured tick widths."""
        f = self.fig
        f._note_size(SZ_BODY)
        x = self.box.x0 - self.tick_gutter() - 3.0 + dx
        h = tw(label, SZ_BODY)
        f.claim(Rect(x - SZ_BODY * 0.75, self.box.cy - h / 2,
                     x + SZ_BODY * 0.28, self.box.cy + h / 2,
                     f"ylabel:{label[:18]}"))
        f.c.saveState()
        f.c.translate(x, self.box.cy)
        f.c.rotate(90)
        f.c.setFillColor(INK)
        f.c.setFont(FONT, SZ_BODY)
        f.c.drawCentredString(0, 0, label)
        f.c.restoreState()

    def tick_gutter(self, labels: list[str] | None = None) -> float:
        src = labels if labels is not None else self._tick_labels
        return 4.2 + max((tw(t, SZ_TICK) for t in src), default=0.0)

    def set_tick_labels(self, yticks: list[tuple[float, str]]) -> None:
        self._tick_labels = [label for _, label in yticks]


def gutter_for(labels: list[str]) -> float:
    """Left space a panel needs for its y tick labels plus its rotated title."""
    return (4.2 + max((tw(t, SZ_TICK) for t in labels), default=0.0)
            + 3.0 + SZ_BODY)


def panel_boxes(ytick_sets: list[list[str]], y0: float, y1: float,
                gap: float = GUT2, left: float = 2.0, right: float = 6.0,
                weights: list[float] | None = None,
                total: float = FULL) -> list[Rect]:
    """Plot rectangles, each with its own measured left gutter.

    Each gutter is reserved from that panel's own share of the width, so a
    rotated y title physically cannot reach the previous panel. `weights`
    lets a validity-check panel be narrower than the panel carrying the
    result, which is the point of Figure 8's asymmetry.
    """
    n = len(ytick_sets)
    gutters = [gutter_for(s) for s in ytick_sets]
    free = total - left - right - sum(gutters) - (n - 1) * gap
    if weights is None:
        weights = [1.0] * n
    wsum = sum(weights)
    widths = [free * w / wsum for w in weights]
    if min(widths) <= 40:
        raise Collide(f"panel width collapsed to {min(widths):.1f} pt; "
                      f"shorten tick labels or widen the canvas")
    boxes, x = [], left
    for g, w in zip(gutters, widths):
        boxes.append(Rect(x + g, y0, x + g + w, y1, "panel"))
        x += g + w + gap
    return boxes


def measured_gutter(a: Rect, b: Rect, ylabels_b: list[str]) -> float:
    """Ink-to-ink clearance between two panels: from the left panel's right
    frame to the leftmost glyph the right panel actually draws."""
    return (b.x0 - gutter_for(ylabels_b)) - a.x1


def ticks(values: list[float], fmt) -> list[tuple[float, str]]:
    return [(v, fmt(v)) for v in values]


def dodge(values: list[float], span: float, tol: float) -> list[float]:
    """Deterministic horizontal offsets that keep coincident points countable.

    Random jitter makes clusters uncountable; the mapping here is a pure
    function of the data, so the figure is reproducible.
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


def legend_row(f: Fig, x: float, y: float,
               entries: list[tuple[str, object, str, bool]],
               gap: float = 22.0) -> None:
    """Series key placed above the plot rectangle, never inside it."""
    for label, color, shape, fill in entries:
        if color is not None:
            f.marker(x + 3.4, y, color, shape, 2.9, fill=fill)
            r = f.text(x + 9.5, y, label, SZ_NOTE, INK, FONT, "w")
        else:
            r = f.text(x, y, label, SZ_NOTE, MID, FONT, "w")
        x = r.x1 + gap


def panel_title(f: Fig, box: Rect, letter: str, title: str,
                dy: float = 15.0) -> None:
    """Panel label and a short subject line, on a baseline shared by all
    panels. No effect sizes here: those live in the caption and Table 3."""
    r = f.text(box.x0 - gutter_for([""]) + 2, box.y1 + dy, f"({letter})",
               SZ_PANEL, INK, BOLD, "nw")
    f.text(r.x1 + 5, box.y1 + dy, title, SZ_BODY, INK, FONT, "nw")
