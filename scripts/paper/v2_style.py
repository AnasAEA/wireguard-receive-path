#!/usr/bin/env python3
"""Shared drawing system for every v2 article figure.

Frozen by docs/paper/V2_FIGURE_STYLE.md. Both the conceptual diagrams and the
quantitative plots are built on this module, so the whole figure set shares one
font, one palette, one geometry, and one output contract.

Why measured layout: every box, chip and label is sized from real font metrics
(``pdfmetrics.stringWidth``) before it is placed. Collisions, clipped labels and
axis-label/panel overlaps are therefore geometric impossibilities rather than
things to be caught by eye. ``guard_inside`` and ``Collide`` make that check
explicit and fail the build.

Units are PDF big points (1/72 in) throughout, so an authored width of 241 or
506 is exactly ``\\columnwidth`` or ``\\textwidth`` in acmart[sigconf,10pt] and
the placement scale is 1.0.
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
pdfmetrics.registerFont(TTFont("V2Sans", str(FONT_DIR / "Vera.ttf")))
pdfmetrics.registerFont(TTFont("V2Sans-Bold", str(FONT_DIR / "VeraBd.ttf")))
pdfmetrics.registerFont(TTFont("V2Sans-Oblique", str(FONT_DIR / "VeraIt.ttf")))

FONT = "V2Sans"
BOLD = "V2Sans-Bold"
ITAL = "V2Sans-Oblique"

# type scale (printed sizes; V2_FIGURE_STYLE.md section 2)
SZ_PANEL = 9.5    # (a) (b) (c)
SZ_BODY = 9.0     # node text, axis titles, direct labels
SZ_TICK = 8.5     # tick labels
SZ_NOTE = 8.5     # notes, provenance annotations
MIN_TYPE = 8.5    # nothing may be smaller

# --------------------------------------------------------------------------
# palette (V2_FIGURE_STYLE.md section 3)
# --------------------------------------------------------------------------
STOCK = HexColor("#D55E00")   # stock / off
WAKE = HexColor("#009E73")    # wake-side treatment; ready state
STEAL = HexColor("#0072B2")   # stealing treatment; the NAPI context
PEND = HexColor("#E69F00")    # incomplete / blocked / pending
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


def tint(color: Color, pct: float) -> Color:
    """pct% of `color` mixed over white, matching the TikZ !pct convention."""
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
    """Width and height of a multi-line block."""
    width = max((tw(line, size, font) for line in lines), default=0.0)
    return width, len(lines) * line_height(size)


def wrap(text: str | list[str], size: float, max_w: float,
         font: str = FONT) -> list[str]:
    """Greedy word wrap on measured widths. A list is treated as pre-broken
    paragraphs, each of which is wrapped independently."""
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
             min_w: float = 0.0, pad: float = 4.0) -> tuple[float, float]:
    """Outer size a Fig.box would take. Lets a caller lay out a row before
    drawing any of it."""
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
        return Rect(self.x0 - m, self.y0 - m, self.x1 + m, self.y1 + m)

    def hits(self, other: "Rect") -> bool:
        return not (self.x1 <= other.x0 or other.x1 <= self.x0
                    or self.y1 <= other.y0 or other.y1 <= self.y0)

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
        self.c.setCreator("scripts/paper/v2_style.py")
        self.c.setSubject("Regenerated from committed evidence; see "
                          "docs/paper/V2_FIGURE_MAPPING.md")
        self.boxes: list[Rect] = []       # collision set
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
            raise Collide(f"{rect} leaves the {self.width}x{self.height} "
                          f"canvas")
        for other in self.boxes:
            if rect.hits(other):
                raise Collide(f"{rect} overlaps {other}")
        self.boxes.append(rect)
        return rect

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

    def block(self, x: float, y: float, lines: list[str],
              size: float = SZ_BODY, color: Color = INK, font: str = FONT,
              anchor: str = "c", align: str = "center",
              claim: bool = True) -> Rect:
        """Multi-line text block; `anchor` is on the block's bounding box."""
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
        """A rounded box auto-sized to its text and centred on (cx, cy)."""
        tw_, th_ = text_block(lines, size, font)
        bw = max(tw_ + 2 * pad, min_w)
        bh = th_ + 2 * pad
        r = Rect(cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2,
                 f"box:{lines[0][:20]}")
        self.rrect(r, fill, stroke, width, radius)
        self.block(cx, cy, lines, size, text_color, font, "c", claim=False)
        self._note_size(size)
        return self.claim(r, claim)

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

    def note(self, x: float, y: float, lines: list[str] | str,
             size: float = SZ_NOTE, anchor: str = "nw",
             color: Color = INK, claim: bool = True,
             max_w: float | None = None) -> Rect:
        """A bordered aside. Statements that would clutter the graphic live
        here or in the caption, never as free-floating text.

        Text is wrapped to the available width rather than to hand-placed line
        breaks, so editing the wording cannot silently push a note off-canvas.
        """
        if max_w is None:
            max_w = self.width - 2 * x - 10.0
        lines = wrap(lines, size, max_w)
        tw_, th_ = text_block(lines, size)
        bw, bh = tw_ + 2 * 5.0, th_ + 2 * 4.0
        x0 = x if anchor.endswith("w") else x - bw
        y0 = y - bh if anchor.startswith("n") else y
        r = Rect(x0, y0, x0 + bw, y0 + bh, f"note:{lines[0][:20]}")
        self.rrect(r, WHITE, MID, 0.5)
        self.block(r.cx, r.cy, lines, size, color, FONT, "c", claim=False)
        self._note_size(size)
        return self.claim(r, claim)

    # ---- connectors ----
    def path(self, pts: list[tuple[float, float]], color: Color = INK,
             width: float = W_FLOW, dash: tuple | None = None,
             head: bool = True, radius: float = 3.0) -> None:
        """Orthogonal polyline with rounded corners and one arrowhead.

        Corners are rounded rather than mitred so that every connector in the
        set has the same joint treatment; free Beziers are not available by
        design.
        """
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
        f = 1 if fill else 1        # open markers get a white fill so that
        if not fill:                # they stay countable when they overlap
            self.c.setFillColor(WHITE)
        if shape == "circle":
            self.c.circle(x, y, size, stroke=1, fill=f)
        elif shape == "square":
            s = size * 0.90
            self.c.rect(x - s, y - s, 2 * s, 2 * s, stroke=1, fill=f)
        elif shape == "diamond":
            p = self.c.beginPath()
            p.moveTo(x, y + size * 1.28)
            p.lineTo(x + size * 1.05, y)
            p.lineTo(x, y - size * 1.28)
            p.lineTo(x - size * 1.05, y)
            p.close()
            self.c.drawPath(p, stroke=1, fill=f)
        elif shape == "triangle":
            p = self.c.beginPath()
            p.moveTo(x, y + size * 1.18)
            p.lineTo(x + size * 1.10, y - size * 0.78)
            p.lineTo(x - size * 1.10, y - size * 0.78)
            p.close()
            self.c.drawPath(p, stroke=1, fill=f)
        else:
            raise ValueError(shape)
        self.c.restoreState()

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
    never land in a neighbouring panel -- the defect that affected three
    paper-rc1 figures.
    """

    def __init__(self, fig: Fig, box: Rect,
                 xlim: tuple[float, float], ylim: tuple[float, float]):
        self.fig, self.box = fig, box
        self.xmin, self.xmax = xlim
        self.ymin, self.ymax = ylim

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
        # Tick labels and axis titles are claimed, not exempt: that is what
        # turns "the y title landed in the next panel" into a build failure.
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

    def tick_gutter(self, yticks: list[tuple[float, str]] | None = None,
                    labels: list[str] | None = None) -> float:
        src = labels if labels is not None else self._tick_labels
        return 4.2 + max((tw(t, SZ_TICK) for t in src), default=0.0)

    _tick_labels: list[str] = []

    def set_tick_labels(self, yticks: list[tuple[float, str]]) -> None:
        self._tick_labels = [label for _, label in yticks]


def gutter_for(labels: list[str]) -> float:
    """Left space a panel needs for its y tick labels plus its rotated title."""
    return 4.2 + max((tw(t, SZ_TICK) for t in labels), default=0.0) + 3.0 + SZ_BODY


def ticks(values: list[float], fmt) -> list[tuple[float, str]]:
    return [(v, fmt(v)) for v in values]
