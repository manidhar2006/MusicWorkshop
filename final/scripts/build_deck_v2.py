"""Rebuild Sonifying_the_Heart_Final.pptx with a consistent dark design system.

All content (text, figures, table cells, chart data, speaker notes) is READ from the
original deck by slide number + shape name; nothing is retyped here. Only layout,
colour and typography are defined in this file.

Usage: py -3.14 deck_tools/build_deck_v2.py <original.pptx> <out.pptx>
Writes slide_map.json (new slide -> original slide) next to <out.pptx>.
"""
import io
import json
import os
import re
import sys

from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_TICK_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

# ----------------------------------------------------------------- design tokens
BG = RGBColor(0x0B, 0x10, 0x20)
PANEL = RGBColor(0x15, 0x1C, 0x33)
PANEL_2 = RGBColor(0x1C, 0x25, 0x42)      # banded rows / raised elements
NEUTRAL = RGBColor(0x2A, 0x33, 0x54)      # neutral badges, arrows
TEXT = RGBColor(0xE8, 0xEC, 0xF5)
MUTED = RGBColor(0x9A, 0xA5, 0xC4)
CORAL = RGBColor(0xFF, 0x5A, 0x6E)        # heart / ECG / AFib / emphasis
TEAL = RGBColor(0x2D, 0xD4, 0xBF)         # audio / music / normal-calm
AMBER = RGBColor(0xFB, 0xBF, 0x24)        # highlights
CORAL_TINT = RGBColor(0x44, 0x28, 0x3F)   # 20% coral over panel
TEAL_TINT = RGBColor(0x1A, 0x41, 0x4F)    # 20% teal over panel
ECG_FAINT = RGBColor(0x60, 0x2A, 0x3B)    # 35% coral over navy
FIG_PANEL = RGBColor(0xF4, 0xF6, 0xFB)    # light panel behind white-bg figures

HEAD = "Georgia"
BODY = "Calibri"
PROJECT = "Sonifying the Heart"
SW, SH = 13.333, 7.5
M = 0.6                                   # outer margin
CW = SW - 2 * M                           # content width 12.133
L, C, R = PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.RIGHT
TOP, MID, BOT = MSO_ANCHOR.TOP, MSO_ANCHOR.MIDDLE, MSO_ANCHOR.BOTTOM

SRC_PATH, OUT_PATH = sys.argv[1], sys.argv[2]
SRC = Presentation(SRC_PATH)


# ----------------------------------------------------------------- source readers
def _shape(n, name):
    for sh in SRC.slides[n - 1].shapes:
        if sh.name == name:
            return sh
    raise KeyError(f"slide {n}: no shape {name!r}")


def P(n, name):
    """Paragraph texts of a shape in the ORIGINAL deck (slide n is 1-based)."""
    tf = _shape(n, name).text_frame
    out = []
    for p in tf.paragraphs:
        t = "".join(r.text for r in p.runs)
        if t.strip():
            out.append(t)
    return out


def IMG(n, name):
    return _shape(n, name).image.blob


def NOTES(n):
    s = SRC.slides[n - 1]
    return s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""


# ----------------------------------------------------------------- primitives
DST = Presentation()
DST.slide_width, DST.slide_height = SRC.slide_width, SRC.slide_height
BLANK = DST.slide_layouts[6]
SLIDE_MAP = []          # new slide index -> original slide index


def _no_shadow(shape):
    shape.shadow.inherit = False


def tb(s, x, y, w, h, paras, size=24, color=TEXT, bold=False, italic=False, font=BODY,
       align=L, anchor=TOP, name=None, after=0, spacing=None, margin=0.04):
    """Text box. paras: str | [str] | [[(text, {opts})]]"""
    bx = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        bx.name = name
    tf = bx.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    fill_tf(tf, paras, size, color, bold, italic, font, align, after, spacing)
    return bx


def fill_tf(tf, paras, size=24, color=TEXT, bold=False, italic=False, font=BODY,
            align=L, after=0, spacing=None):
    if isinstance(paras, str):
        paras = [paras]
    first = True
    for para in paras:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = align
        if after:
            p.space_after = Pt(after)
        if spacing:
            p.line_spacing = spacing
        runs = para if isinstance(para, list) else [(para, {})]
        for text, o in runs:
            r = p.add_run()
            r.text = text
            f = r.font
            f.name = o.get("font", font)
            f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold)
            f.italic = o.get("italic", italic)
            f.color.rgb = o.get("color", color)


def box(s, x, y, w, h, fill=PANEL, radius=0.14, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
        line=None, line_w=1.5, name=None):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    _no_shadow(sh)
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
        sh.line.width = Pt(line_w)
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = min(0.5, radius / min(w, h))
    if name:
        sh.name = name
    return sh


def badge(s, x, y, d, text, fill, color=BG, size=24):
    sh = box(s, x, y, d, d, fill=fill, shape=MSO_SHAPE.OVAL)
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MID
    fill_tf(tf, text, size=size, color=color, bold=True, align=C)
    return sh


def dot(s, x, y, d, color, hollow=False):
    if hollow:
        return box(s, x, y, d, d, fill=None, shape=MSO_SHAPE.OVAL, line=color, line_w=3)
    return box(s, x, y, d, d, fill=color, shape=MSO_SHAPE.OVAL)


def arrow(s, x, y, w, h, color=NEUTRAL):
    return box(s, x, y, w, h, fill=color, shape=MSO_SHAPE.RIGHT_ARROW)


def ecg(s, x0, y0, w, h, color, width_pt=2.25, widths=None):
    """Native freeform ECG trace. widths: relative beat widths (irregular = AFib look)."""
    widths = widths or [1] * 8
    unit = w / sum(widths)
    base = y0 + h * 0.62
    amp = h * 0.6
    shape_pts = [(0, 0), (0.18, 0), (0.22, -0.08), (0.26, 0), (0.34, 0), (0.37, 0.10),
                 (0.41, -1.0), (0.45, 0.28), (0.49, 0), (0.60, 0), (0.66, -0.16),
                 (0.72, 0)]
    pts, bx = [], x0
    for bw_rel in widths:
        bw = unit * bw_rel
        cw = min(bw, unit * 0.9)          # complex has fixed width; rest is flat (R-R gap)
        for fx, fy in shape_pts:
            pts.append((bx + fx * cw, base + fy * amp))
        bx += bw
    pts.append((x0 + w, base))
    fb = s.shapes.build_freeform(Inches(pts[0][0]), Inches(pts[0][1]), scale=1.0)
    fb.add_line_segments([(Inches(px), Inches(py)) for px, py in pts[1:]], close=False)
    sh = fb.convert_to_shape()
    sh.fill.background()
    sh.line.color.rgb = color
    sh.line.width = Pt(width_pt)
    _no_shadow(sh)
    sh.name = "ECG motif"
    return sh


def figure(s, blob, x, y, w, h, pad=0.12, align="center"):
    """Place an original image blob (unchanged bytes) on a light rounded panel,
    aspect ratio preserved, fitted inside the (x, y, w, h) box."""
    px_w, px_h = Image.open(io.BytesIO(blob)).size
    ar = px_w / px_h
    iw, ih = w - 2 * pad, h - 2 * pad
    if iw / ih > ar:
        iw = ih * ar
    else:
        ih = iw / ar
    pw, ph = iw + 2 * pad, ih + 2 * pad
    px = x + (w - pw) / 2 if align == "center" else x
    py = y + (h - ph) / 2
    box(s, px, py, pw, ph, fill=FIG_PANEL, radius=0.12, name="Figure panel")
    pic = s.shapes.add_picture(io.BytesIO(blob), Inches(px + pad), Inches(py + pad),
                               Inches(iw), Inches(ih))
    return pic, (px, py, pw, ph)


def new_slide(orig_n, title=None, backup=False, footer=True):
    s = DST.slides.add_slide(BLANK)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = BG
    SLIDE_MAP.append(orig_n)
    n = len(DST.slides)
    if title is not None:
        tw = 10.4 if backup else CW
        tb(s, M, 0.36, tw, 0.75, title, size=36, font=HEAD, color=TEXT, anchor=BOT,
           name="Title", margin=0)
        box(s, M, 1.17, 0.9, 0.05, fill=CORAL, shape=MSO_SHAPE.RECTANGLE, name="Title rule")
    if backup:
        pill = box(s, SW - M - 1.45, 0.55, 1.45, 0.42, fill=None, line=AMBER, line_w=1.25,
                   radius=0.21)
        tf = pill.text_frame
        tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MID
        fill_tf(tf, P(orig_n, "Rounded Rectangle 2"), size=14, color=AMBER, bold=True, align=C)
    if footer:
        tb(s, M, 7.0, 6, 0.3, PROJECT, size=12, color=MUTED, name="Footer project", margin=0)
        tb(s, SW - M - 1.0, 7.0, 1.0, 0.3, str(n), size=12, color=MUTED, align=R,
           name="Footer number", margin=0)
    notes = NOTES(orig_n)
    if notes:
        s.notes_slide.notes_text_frame.text = notes
    return s


def kv_card(s, x, y, w, h, head, body, head_color, head_size=28, body_size=24,
            head_font=HEAD, fill=PANEL, body_color=TEXT, pad=0.25, head_h=0.6):
    box(s, x, y, w, h, fill=fill)
    tb(s, x + pad, y + 0.2, w - 2 * pad, head_h, head, size=head_size, color=head_color,
       bold=True, font=head_font)
    tb(s, x + pad, y + 0.2 + head_h + 0.08, w - 2 * pad, h - head_h - 0.45, body,
       size=body_size, color=body_color)


# ================================================================= slides
# ---- 1  Title
s = new_slide(1, footer=False)
tb(s, M, 0.75, CW, 0.45, P(1, "TextBox 1"), size=20, color=AMBER, bold=True, margin=0)
tb(s, M, 1.2, CW, 1.3, P(1, "TextBox 2"), size=66, font=HEAD, color=TEXT, anchor=MID, margin=0)
tb(s, M, 2.55, CW, 0.8, P(1, "TextBox 3"), size=28, color=MUTED, margin=0)
cw3 = (CW - 2 * 0.3) / 3
for i, (nm, sid, role) in enumerate([("TextBox 4", "TextBox 5", "TextBox 6"),
                                     ("TextBox 7", "TextBox 8", "TextBox 9"),
                                     ("TextBox 10", "TextBox 11", "TextBox 12")]):
    x = M + i * (cw3 + 0.3)
    box(s, x, 3.75, cw3, 1.75)
    tb(s, x + 0.3, 3.92, cw3 - 0.6, 0.5, P(1, nm), size=24, bold=True)
    tb(s, x + 0.3, 4.45, cw3 - 0.6, 0.4, P(1, sid), size=20, color=MUTED)
    tb(s, x + 0.3, 4.88, cw3 - 0.6, 0.45, P(1, role), size=20, color=TEXT)
ecg(s, M, 5.85, CW, 0.95, CORAL, 2.5,
    widths=[1, 1, 1, 1, 1, 0.7, 1.4, 0.6, 1.1, 0.55, 1.5, 0.8])

# ---- 2  Listen first
s = new_slide(2, P(2, "TextBox 1"))
for lab, x in (("TextBox 3", 1.6), ("TextBox 6", SW - 1.6 - 4.6)):
    box(s, x, 1.6, 4.6, 3.3)
    tb(s, x, 1.75, 4.6, 1.75, P(2, lab), size=100, font=HEAD, align=C, anchor=MID)
    tri = box(s, x + 4.6 / 2 - 0.33, 3.75, 0.7, 0.66, fill=TEAL,
              shape=MSO_SHAPE.ISOSCELES_TRIANGLE)
    tri.rotation = 90
l1, l2 = P(2, "TextBox 8")
tb(s, M, 5.25, CW, 1.4, [[(l1, {})], [(l2, {"color": AMBER})]], size=30, font=HEAD,
   italic=True, align=C, anchor=MID)

# ---- 3  A heartbeat becomes music (diagram)
s = new_slide(3, P(3, "TextBox 1"))
centers = [M + 2.0, SW / 2, SW - M - 2.0]
rings = [CORAL, TEAL, MUTED]
for cx, ring, (circ, cap) in zip(centers, rings, [("Oval 3", "TextBox 4"), ("Oval 6", "TextBox 7"),
                                                   ("Oval 9", "TextBox 10")]):
    o = box(s, cx - 1.1, 1.6, 2.2, 2.2, fill=PANEL, shape=MSO_SHAPE.OVAL, line=ring, line_w=4)
    otf = o.text_frame
    otf.vertical_anchor = MID
    otf.word_wrap = False
    otf.margin_left = otf.margin_right = 0
    fill_tf(otf, P(3, circ), size=28, font=HEAD, bold=True, align=C)
    tb(s, cx - 1.9, 4.0, 3.8, 0.6, P(3, cap), size=24, color=MUTED, align=C)
for a, b in zip(centers, centers[1:]):
    arrow(s, a + 1.35, 2.42, (b - a) - 2.7, 0.55)
box(s, M, 5.0, CW, 1.4)
tb(s, M + 0.4, 5.0, CW - 0.8, 1.4, P(3, "TextBox 12"), size=30, font=HEAD, italic=True,
   align=C, anchor=MID)

# ---- 4  Four stages (pipeline diagram)
s = new_slide(4, P(4, "TextBox 1"))
gap = 0.45
cw4 = (CW - 3 * gap) / 4
stages = [("Oval 4", "TextBox 5", "TextBox 6", CORAL), ("Oval 9", "TextBox 10", "TextBox 11", CORAL),
          ("Oval 14", "TextBox 15", "TextBox 16", TEAL), ("Oval 19", "TextBox 20", "TextBox 21", TEAL)]
for i, (num, head, desc, col) in enumerate(stages):
    x = M + i * (cw4 + gap)
    box(s, x, 1.55, cw4, 3.65)
    badge(s, x + cw4 / 2 - 0.4, 1.78, 0.8, P(4, num), col, size=28)
    tb(s, x + 0.1, 2.72, cw4 - 0.2, 0.6, P(4, head), size=28, bold=True, align=C)
    tb(s, x + 0.15, 3.35, cw4 - 0.3, 1.75, P(4, desc), size=24, color=MUTED, align=C)
    if i < 3:
        arrow(s, x + cw4 + 0.06, 3.15, gap - 0.12, 0.45, color=MUTED)
tb(s, M, 5.45, CW, 1.25, P(4, "TextBox 22"), size=28, font=HEAD, align=C, anchor=MID)

# ---- 5  Same person, two rhythms
s = new_slide(5, P(5, "TextBox 1"))
for y, head, desc in ((1.55, "TextBox 5", "TextBox 6"), (4.0, "TextBox 7", "TextBox 8")):
    box(s, M, y, 7.0, 2.25)
    dot(s, M + 0.3, y + 0.36, 0.3, CORAL)
    tb(s, M + 0.8, y + 0.2, 5.9, 0.6, P(5, head), size=30, font=HEAD, bold=True, color=CORAL)
    tb(s, M + 0.3, y + 0.9, 6.4, 1.3, P(5, desc), size=24)
for y, num, lab in ((1.55, "TextBox 9", "TextBox 10"), (3.2, "TextBox 11", "TextBox 12"),
                    (4.85, "TextBox 13", "TextBox 14")):
    box(s, 8.0, y, SW - M - 8.0, 1.4)
    tb(s, 8.2, y, 1.75, 1.4, P(5, num), size=60, bold=True, color=AMBER, anchor=MID, align=C)
    tb(s, 10.05, y, SW - M - 10.2, 1.4, P(5, lab), size=28, anchor=MID)

# ---- 6  Finding the heartbeats (figure + stats)
s = new_slide(6, P(6, "TextBox 1"))
pic, (fx, fy, fw, fh) = figure(s, IMG(6, "Picture 3"), M, 1.5, 8.25, 3.8)
tb(s, M, fy + fh + 0.06, 8.25, 0.4, P(6, "TextBox 4"), size=16, color=MUTED)
for y, num, lab, col in ((1.5, "TextBox 5", "TextBox 7", TEAL), (3.45, "TextBox 8", "TextBox 10", CORAL)):
    box(s, 9.15, y, SW - M - 9.15, 1.8)
    tb(s, 9.4, y + 0.15, 3.2, 0.95, P(6, num), size=48, bold=True, color=col)
    tb(s, 9.4, y + 1.1, 3.2, 0.5, P(6, lab), size=24, color=MUTED)
box(s, M, 5.85, CW, 0.9)
dot(s, M + 0.3, 6.15, 0.3, CORAL)
tb(s, M + 0.8, 5.85, CW - 1.0, 0.9, P(6, "TextBox 12"), size=26, bold=True, anchor=MID)

# ---- 7  The rule (numbered steps + worked example)
s = new_slide(7, P(7, "TextBox 1"))
for y, num, head, desc in ((1.55, "Oval 4", "TextBox 5", "TextBox 6"),
                           (3.25, "Oval 8", "TextBox 9", "TextBox 10"),
                           (4.95, "Oval 12", "TextBox 13", "TextBox 14")):
    box(s, M, y, 6.9, 1.55)
    badge(s, M + 0.25, y + 0.38, 0.8, P(7, num), NEUTRAL, color=TEXT, size=28)
    tb(s, M + 1.3, y + 0.1, 5.4, 0.5, P(7, head), size=26, bold=True)
    tb(s, M + 1.3, y + 0.58, 5.4, 0.95, P(7, desc), size=24, color=MUTED)
ex_x, ex_w = 7.85, SW - M - 7.85
box(s, ex_x, 1.55, ex_w, 4.95)
tb(s, ex_x + 0.25, 1.68, ex_w - 0.5, 0.5, P(7, "TextBox 16"), size=26, bold=True)
gaps_s = [0.8, 0.8, 0.8, 0.8, 0.6]          # mirrors the five bars in the original figure
k = (ex_w - 0.5 - 0.04 * 4) / sum(gaps_s)
bx = ex_x + 0.25
for i, g in enumerate(gaps_s):
    box(s, bx, 2.3, g * k, 0.7, fill=CORAL if i == 4 else RGBColor(0x46, 0x53, 0x80), radius=0.06)
    bx += g * k + 0.04
tb(s, ex_x + 0.25, 3.08, ex_w - 0.5, 0.4, P(7, "TextBox 22"), size=18, color=MUTED)
tb(s, ex_x + 0.25, 3.5, ex_w - 0.5, 0.85, P(7, "TextBox 23"), size=44, bold=True, color=CORAL)
tb(s, ex_x + 0.25, 4.4, ex_w - 0.5, 0.55, P(7, "TextBox 24"), size=24)
tb(s, ex_x + 0.25, 5.0, ex_w - 0.5, 1.2, P(7, "TextBox 25"), size=54, font=HEAD, bold=True, color=AMBER)

# ---- 8  Same person, two melodies (big figure + side cards)
s = new_slide(8, P(8, "TextBox 1"))
pic, (fx, fy, fw, fh) = figure(s, IMG(8, "Picture 3"), M, 1.45, 9.15, 4.25)
tb(s, M, fy + fh + 0.08, 9.15, 0.4, P(8, "TextBox 4"), size=16, color=MUTED)
cx8 = M + 9.15 + 0.3
kv_card(s, cx8, 1.45, SW - M - cx8, 2.0, P(8, "TextBox 7"), P(8, "TextBox 8"), TEAL,
        head_size=26, head_font=BODY, head_h=0.5)
kv_card(s, cx8, 3.65, SW - M - cx8, 2.4, P(8, "TextBox 9"), P(8, "TextBox 10"), CORAL,
        head_size=26, head_font=BODY, head_h=0.5)

# ---- 9  Harmony sours (three cards + two outcome banners)
s = new_slide(9, P(9, "TextBox 1"))
tb(s, M, 1.38, CW, 0.5, P(9, "TextBox 3"), size=24, color=MUTED, margin=0)
cw9 = (CW - 2 * 0.3) / 3
for i, (head, rule, chord, col, hollow) in enumerate(
        [("TextBox 6", "TextBox 7", "TextBox 8", TEAL, False),
         ("TextBox 11", "TextBox 12", "TextBox 13", CORAL, True),
         ("TextBox 16", "TextBox 17", "TextBox 18", CORAL, False)]):
    x = M + i * (cw9 + 0.3)
    box(s, x, 2.05, cw9, 2.9)
    dot(s, x + 0.3, 2.28, 0.45, col, hollow=hollow)
    tb(s, x + 0.95, 2.18, cw9 - 1.1, 0.65, P(9, head), size=28, font=HEAD, bold=True)
    tb(s, x + 0.3, 3.0, cw9 - 0.5, 0.55, P(9, rule), size=24, color=MUTED)
    tb(s, x + 0.3, 3.75, cw9 - 0.5, 0.9, P(9, chord), size=24, bold=True)
hw = (CW - 0.3) / 2
for x, src, col, fill in ((M, "TextBox 21", TEAL, TEAL_TINT), (M + hw + 0.3, "TextBox 22", CORAL, CORAL_TINT)):
    box(s, x, 5.2, hw, 1.3, fill=fill)
    tb(s, x + 0.3, 5.2, hw - 0.6, 1.3, P(9, src), size=24, bold=True, color=col, anchor=MID)

# ---- 10  Reading emotion (features -> quadrant grid)
s = new_slide(10, P(10, "TextBox 1"))
for y, src in ((1.7, "TextBox 4"), (2.95, "TextBox 6"), (4.2, "TextBox 8")):
    box(s, M, y, 4.5, 1.05)
    dot(s, M + 0.3, y + 0.39, 0.28, TEAL)
    tb(s, M + 0.8, y, 3.6, 1.05, P(10, src), size=26, bold=True, anchor=MID)
tb(s, M, 5.5, 5.5, 0.6, P(10, "TextBox 10"), size=24, italic=True, color=MUTED, margin=0)
arrow(s, 5.3, 3.17, 1.1, 0.6, color=MUTED)
qx, qy, qw, qh, g = 6.75, 1.7, 2.85, 2.05, 0.1
quads = [("TextBox 12", 0, 0, CORAL_TINT, CORAL), ("TextBox 14", 1, 0, PANEL, TEXT),
         ("TextBox 16", 0, 1, PANEL, TEXT), ("TextBox 18", 1, 1, TEAL_TINT, TEAL)]
for src, cx_, cy_, fill, col in quads:
    x, y = qx + cx_ * (qw + g), qy + cy_ * (qh + g)
    box(s, x, y, qw, qh, fill=fill, radius=0.1)
    tb(s, x + 0.1, y, qw - 0.2, qh, P(10, src), size=26, bold=True, color=col, align=C, anchor=MID)
tb(s, qx, 6.05, 2 * qw + g, 0.45, P(10, "TextBox 19"), size=18, color=MUTED, margin=0)

# ---- 11  Live demo (two columns, figure each)
s = new_slide(11, P(11, "TextBox 1"))
colw = (CW - 0.3) / 2
for i, (head, desc, img, cap, col) in enumerate(
        [("TextBox 5", "TextBox 6", "Picture 9", "TextBox 11", TEAL),
         ("TextBox 7", "TextBox 8", "Picture 10", "TextBox 12", AMBER)]):
    x = M + i * (colw + 0.3)
    box(s, x, 1.45, colw, 1.15)
    tb(s, x + 0.3, 1.52, colw - 0.5, 0.5, P(11, head), size=26, bold=True, color=col)
    tb(s, x + 0.3, 2.02, colw - 0.5, 0.5, P(11, desc), size=24)
    pic, (fx, fy, fw, fh) = figure(s, IMG(11, img), x, 2.75, colw, 3.7)
    tb(s, fx, fy + fh + 0.05, colw, 0.35, P(11, cap), size=16, color=MUTED)

# ---- 12  Headline results (big numbers + native chart)
s = new_slide(12, P(12, "TextBox 1"))
for y, num, lab, col, sz in ((1.55, "TextBox 3", "TextBox 4", TEAL, 54),
                             (3.25, "TextBox 5", "TextBox 6", CORAL, 54),
                             (4.95, "TextBox 7", "TextBox 8", CORAL, 48)):
    box(s, M, y, 5.35, 1.5)
    tb(s, M + 0.25, y, 2.5, 1.5, P(12, num), size=sz, bold=True, color=col, anchor=MID)
    tb(s, M + 2.75, y, 2.45, 1.5, P(12, lab), size=24, anchor=MID)
src_chart = _shape(12, "Chart 9").chart
cd = CategoryChartData()
cd.categories = list(src_chart.plots[0].categories)
for se in src_chart.plots[0].series:
    cd.add_series(se.name, list(se.values))
box(s, 6.25, 1.55, SW - M - 6.25, 4.9)
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(6.4), Inches(1.65),
                        Inches(SW - M - 6.55), Inches(4.7), cd)
ch = gf.chart
ch.font.name = BODY
ch.font.size = Pt(16)
ch.font.color.rgb = MUTED
ch.has_title = True
ch.chart_title.text_frame.text = src_chart.chart_title.text_frame.text
for r in ch.chart_title.text_frame.paragraphs[0].runs:
    r.font.size, r.font.bold, r.font.color.rgb, r.font.name = Pt(20), True, TEXT, BODY
ch.has_legend = True
ch.legend.position = XL_LEGEND_POSITION.BOTTOM
ch.legend.include_in_layout = False
ch.legend.font.size = Pt(16)
ch.legend.font.color.rgb = TEXT
plot = ch.plots[0]
plot.gap_width = 60
plot.overlap = 0
for se, col in zip(plot.series, (TEAL, CORAL)):
    se.invert_if_negative = False          # otherwise negative bars render white
    se.format.fill.solid()
    se.format.fill.fore_color.rgb = col
va = ch.value_axis
va.minimum_scale, va.maximum_scale, va.major_unit = -1.0, 1.0, 0.5
va.major_gridlines.format.line.color.rgb = NEUTRAL
va.format.line.fill.background()
va.tick_labels.font.size = Pt(16)
va.tick_labels.font.color.rgb = MUTED
ca = ch.category_axis
ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW
ca.format.line.color.rgb = MUTED
ca.tick_labels.font.size = Pt(16)
ca.tick_labels.font.color.rgb = MUTED
# transparent chart + plot area so the dark panel shows through
C_NS = "http://schemas.openxmlformats.org/drawingml/2006/chart"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
NOFILL = f'<c:spPr xmlns:c="{C_NS}" xmlns:a="{A_NS}"><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>'
cs = ch._chartSpace
cs.find(qn("c:chart")).addnext(etree.fromstring(NOFILL))
cs.find(qn("c:chart")).find(qn("c:plotArea")).append(etree.fromstring(NOFILL))

# ---- 13  Every pair moves toward tense (square figure + cards)
s = new_slide(13, P(13, "TextBox 1"))
pic, (fx, fy, fw, fh) = figure(s, IMG(13, "Picture 3"), M, 1.45, 5.6, 5.35, align="left")
cx13 = 6.8
for y, src, col, hollow in ((1.75, "TextBox 6", TEAL, False), (3.4, "TextBox 9", CORAL, False),
                            (5.05, "TextBox 12", CORAL, True)):
    box(s, cx13, y, SW - M - cx13, 1.4)
    dot(s, cx13 + 0.3, y + 0.43, 0.55, col, hollow=hollow)
    tb(s, cx13 + 1.1, y, SW - M - cx13 - 1.3, 1.4, P(13, src), size=26, bold=True, anchor=MID)

# ---- 14  Three models (native styled table)
s = new_slide(14, P(14, "TextBox 1"))
src_tbl = _shape(14, "Table 3").table
nr, nc = len(src_tbl.rows), len(src_tbl.columns)
ROW_H = 0.85
gft = s.shapes.add_table(nr, nc, Inches(M), Inches(1.55), Inches(CW), Inches(ROW_H * nr))
tbl = gft.table
tbl_el = gft._element.graphic.graphicData.tbl
tbl_el.tblPr.find(qn("a:tableStyleId")).text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"  # No Style, No Grid
for j, frac in enumerate((0.34, 0.33, 0.33)):
    tbl.columns[j].width = Inches(CW * frac)
for i in range(nr):
    tbl.rows[i].height = Inches(ROW_H)
    for j in range(nc):
        scell = src_tbl.cell(i, j)
        txt = scell.text_frame.text
        srun = scell.text_frame.paragraphs[0].runs[0]
        flagged = srun.font.color.type is not None and str(srun.font.color.rgb) == "9B1B30"
        cell = tbl.cell(i, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = BG if i == 0 else (PANEL if i % 2 else PANEL_2)
        cell.margin_left = cell.margin_right = Inches(0.25)
        cell.vertical_anchor = MID
        if i == 0:
            fill_tf(cell.text_frame, txt, size=22, color=TEAL, bold=True)
        elif flagged:
            fill_tf(cell.text_frame, txt, size=22, color=CORAL, bold=True)
        else:
            fill_tf(cell.text_frame, txt, size=22, color=TEXT, bold=(j == 0))
box(s, M, 1.55 + ROW_H - 0.03, CW, 0.03, fill=TEAL, shape=MSO_SHAPE.RECTANGLE)  # header rule
tb(s, M, 5.15, CW, 0.7, P(14, "TextBox 4"), size=30, font=HEAD, bold=True, margin=0)
box(s, M, 6.06, 0.26, 0.26, fill=CORAL, radius=0.04)                             # legend key
tb(s, M + 0.4, 5.95, CW - 0.4, 0.5, P(14, "TextBox 5"), size=18, color=MUTED, margin=0, anchor=MID)

# ---- 15  Record 219 (figure + stats + callout)
s = new_slide(15, P(15, "TextBox 1"))
pic, (fx, fy, fw, fh) = figure(s, IMG(15, "Picture 3"), M, 1.45, 7.0, 4.6, align="left")
tb(s, M, fy + fh + 0.06, 7.0, 0.4, P(15, "TextBox 4"), size=16, color=MUTED)
sx = 7.95
for y, num, lab, col in ((1.45, "TextBox 5", "TextBox 6", CORAL), (3.05, "TextBox 7", "TextBox 8", TEAL)):
    tb(s, sx, y, SW - M - sx, 0.85, P(15, num), size=48, bold=True, color=col)
    tb(s, sx, y + 0.85, SW - M - sx, 0.55, P(15, lab), size=24, color=MUTED)
box(s, sx, 4.75, SW - M - sx, 1.75)
box(s, sx + 0.25, 4.98, 0.42, 0.38, fill=CORAL, shape=MSO_SHAPE.HEART)
tb(s, sx + 0.85, 4.85, SW - M - sx - 1.05, 1.55, P(15, "TextBox 10"), size=24, bold=True, anchor=MID)

# ---- 16  Two more lessons (two big-number panels)
s = new_slide(16, P(16, "TextBox 1"))
pw = (CW - 0.3) / 2
for x, num, head, desc, col in ((M, "TextBox 5", "TextBox 6", "TextBox 7", CORAL),
                                (M + pw + 0.3, "TextBox 8", "TextBox 9", "TextBox 10", AMBER)):
    box(s, x, 1.55, pw, 4.95)
    tb(s, x + 0.35, 1.8, pw - 0.7, 1.25, P(16, num), size=54, bold=True, color=col)
    tb(s, x + 0.35, 3.2, pw - 0.7, 1.05, P(16, head), size=28, bold=True)
    tb(s, x + 0.35, 4.45, pw - 0.7, 1.7, P(16, desc), size=24, color=MUTED)

# ---- 17  Found and fixed (numbered rows)
s = new_slide(17, P(17, "TextBox 1"))
for y, num, head, desc in ((1.55, "Oval 4", "TextBox 5", "TextBox 6"), (2.85, "Oval 8", "TextBox 9", "TextBox 10"),
                           (4.15, "Oval 12", "TextBox 13", "TextBox 14"), (5.45, "Oval 16", "TextBox 17", "TextBox 18")):
    box(s, M, y, CW, 1.12)
    badge(s, M + 0.25, y + 0.18, 0.76, P(17, num), AMBER, size=26)
    tb(s, M + 1.3, y, 3.3, 1.12, P(17, head), size=26, bold=True, anchor=MID)
    tb(s, M + 4.6, y, CW - 4.8, 1.12, P(17, desc), size=24, color=MUTED, anchor=MID)

# ---- 18  What results do not show (3x2 grid)
s = new_slide(18, P(18, "TextBox 1"))
gw = (CW - 2 * 0.3) / 3
cells18 = [("TextBox 4", "TextBox 5"), ("TextBox 7", "TextBox 8"), ("TextBox 10", "TextBox 11"),
           ("TextBox 13", "TextBox 14"), ("TextBox 16", "TextBox 17"), ("TextBox 19", "TextBox 20")]
for k_, (head, desc) in enumerate(cells18):
    x = M + (k_ % 3) * (gw + 0.3)
    y = 1.55 + (k_ // 3) * (2.45 + 0.25)
    box(s, x, y, gw, 2.45)
    box(s, x + 0.25, y + 0.33, 0.32, 0.28, fill=AMBER, shape=MSO_SHAPE.ISOSCELES_TRIANGLE)
    tf18 = tb(s, x + 0.7, y + 0.18, gw - 0.8, 0.6, P(18, head), size=26, font=HEAD, bold=True,
              color=CORAL).text_frame
    tf18.word_wrap = False
    tb(s, x + 0.25, y + 0.95, gw - 0.45, 1.3, P(18, desc), size=24)

# ---- 19  Listening study (three-step flow + status banner)
s = new_slide(19, P(19, "TextBox 1"))
gap19 = 0.45
cw19 = (CW - 2 * gap19) / 3
for i, (num, desc) in enumerate((("TextBox 4", "TextBox 5"), ("TextBox 8", "TextBox 9"), ("TextBox 12", "TextBox 13"))):
    x = M + i * (cw19 + gap19)
    box(s, x, 1.55, cw19, 3.4)
    tf19 = tb(s, x + 0.25, 1.72, cw19 - 0.4, 0.95, P(19, num), size=34, font=HEAD, bold=True,
              color=TEAL, anchor=MID).text_frame
    tf19.word_wrap = False
    tb(s, x + 0.25, 2.75, cw19 - 0.45, 2.0, P(19, desc), size=24)
    if i < 2:
        arrow(s, x + cw19 + 0.08, 3.0, gap19 - 0.16, 0.45, color=MUTED)
box(s, M, 5.25, CW, 1.25, fill=AMBER)
tb(s, M + 0.4, 5.25, CW - 0.8, 1.25, P(19, "TextBox 15"), size=28, bold=True, color=BG, anchor=MID)

# ---- 20  Next steps (four numbered cards)
s = new_slide(20, P(20, "TextBox 1"))
g20 = 0.2
cw20 = (CW - 3 * g20) / 4
for i, (num, head, desc) in enumerate((("Oval 4", "TextBox 5", "TextBox 6"), ("Oval 8", "TextBox 9", "TextBox 10"),
                                       ("Oval 12", "TextBox 13", "TextBox 14"), ("Oval 16", "TextBox 17", "TextBox 18"))):
    x = M + i * (cw20 + g20)
    box(s, x, 1.55, cw20, 3.85)
    badge(s, x + 0.2, 1.8, 0.8, P(20, num), TEAL, size=28)
    tb(s, x + 0.2, 2.85, cw20 - 0.3, 0.6, P(20, head), size=26, bold=True)
    tb(s, x + 0.2, 3.6, cw20 - 0.3, 1.6, P(20, desc), size=24, color=MUTED)
arrow(s, M, 5.86, 0.45, 0.4, color=AMBER)
tb(s, M + 0.65, 5.65, CW - 0.65, 0.85, P(20, "TextBox 19"), size=24, anchor=MID, margin=0)

# ---- 21  Takeaway
s = new_slide(21, P(21, "TextBox 1"))
for y, lab, txt in ((1.55, "TextBox 3", "TextBox 4"), (2.95, "TextBox 5", "TextBox 6"), (4.35, "TextBox 7", "TextBox 8")):
    box(s, M, y, CW, 1.2)
    tb(s, M + 0.35, y, 2.2, 1.2, P(21, lab), size=28, bold=True, color=AMBER, anchor=MID)
    tb(s, M + 2.7, y, CW - 3.0, 1.2, P(21, txt), size=30, anchor=MID)
ecg(s, M, 5.85, CW, 0.85, ECG_FAINT, 2.25, widths=[1, 1, 1, 1, 0.7, 1.4, 0.6, 1.1, 0.55, 1.5])

# ---- 22  Questions (divider)
s = new_slide(22)
ecg(s, 0, 4.45, SW, 1.0, ECG_FAINT, 2.0, widths=[1] * 6 + [0.7, 1.4, 0.6, 1.1, 0.55, 1.5])
tb(s, M, 1.3, CW, 1.8, P(22, "TextBox 1"), size=80, font=HEAD, align=C, anchor=MID)
box(s, SW / 2 - 0.6, 3.2, 1.2, 0.05, fill=CORAL, shape=MSO_SHAPE.RECTANGLE)
tb(s, M, 3.45, CW, 0.6, P(22, "TextBox 2"), size=24, color=MUTED, align=C)
tb(s, M, 6.15, CW, 0.5, P(22, "TextBox 4"), size=18, color=MUTED, align=C)

# ---- 23 / 24  Likely questions (Q&A cards)
for n, pairs in ((23, [("TextBox 5", "TextBox 6"), ("TextBox 8", "TextBox 9"), ("TextBox 11", "TextBox 12")]),
                 (24, [("TextBox 5", "TextBox 6"), ("TextBox 8", "TextBox 9")])):
    s = new_slide(n, P(n, "TextBox 1"), backup=True)
    for i, (q, a) in enumerate(pairs):
        y = 1.55 + i * 1.8
        box(s, M, y, CW, 1.6)
        tb(s, M + 0.3, y + 0.15, CW - 0.6, 0.5, P(n, q), size=26, bold=True, color=TEAL)
        tb(s, M + 0.3, y + 0.68, CW - 0.6, 0.85, P(n, a), size=24)

# ---- 25 / 26  Backup lists
for n, items, col, step in ((25, ["TextBox 5", "TextBox 7", "TextBox 9", "TextBox 11", "TextBox 13", "TextBox 15"], CORAL, 0.88),
                            (26, ["TextBox 5", "TextBox 7", "TextBox 9", "TextBox 11", "TextBox 13"], TEAL, 1.0)):
    s = new_slide(n, P(n, "TextBox 1"), backup=True)
    for i, src in enumerate(items):
        y = 1.5 + i * step
        box(s, M, y, CW, step - 0.14, fill=PANEL)
        dot(s, M + 0.3, y + (step - 0.14) / 2 - 0.14, 0.28, col)
        tb(s, M + 0.85, y, CW - 1.1, step - 0.14, P(n, src), size=24, anchor=MID)

# ---- 27  Cross-model caveat
s = new_slide(27, P(27, "TextBox 1"), backup=True)
for i, src in enumerate(["TextBox 5", "TextBox 7", "TextBox 9", "TextBox 11"]):
    y = 1.6 + i * 1.2
    box(s, M, y, CW, 1.0)
    badge(s, M + 0.3, y + 0.28, 0.44, str(i + 1), AMBER, size=16)
    tb(s, M + 0.95, y, CW - 1.2, 1.0, P(27, src), size=24, anchor=MID)

# ---- 28  Demo fallback (two figures)
s = new_slide(28, P(28, "TextBox 1"), backup=True)
for i, (img, cap, col) in enumerate((("Picture 4", "TextBox 6", CORAL), ("Picture 5", "TextBox 7", TEAL))):
    x = M + i * (colw + 0.3)
    pic, (fx, fy, fw, fh) = figure(s, IMG(28, img), x, 1.4, colw, 3.95)
    dot(s, fx, fy + fh + 0.17, 0.2, col)
    tb(s, fx + 0.3, fy + fh + 0.05, colw - 0.3, 0.45, P(28, cap), size=18, color=MUTED, margin=0)
box(s, M, 5.95, CW, 0.85)
tb(s, M + 0.35, 5.95, CW - 0.7, 0.85, P(28, "TextBox 9"), size=24, bold=True, anchor=MID)


# ----------------------------------------------------------------- theme fonts + save
def set_theme_fonts(prs, major, minor):
    part = prs.slide_master.part.part_related_by(RT.THEME)
    xml = part.blob.decode("utf-8")
    xml = re.sub(r'(<a:majorFont>\s*<a:latin typeface=")[^"]*"', rf'\g<1>{major}"', xml)
    xml = re.sub(r'(<a:minorFont>\s*<a:latin typeface=")[^"]*"', rf'\g<1>{minor}"', xml)
    part._blob = xml.encode("utf-8")


set_theme_fonts(DST, HEAD, BODY)
DST.core_properties.title = PROJECT
DST.save(OUT_PATH)
with open(os.path.join(os.path.dirname(os.path.abspath(OUT_PATH)), "slide_map.json"), "w") as f:
    json.dump({"new_to_orig": SLIDE_MAP, "moved_to_notes": []}, f, indent=1)
print(f"saved {OUT_PATH}: {len(DST.slides)} slides")
