#!/usr/bin/env python3
"""
EtaQuotes Stage 4 store graphics (PIL only, no browser).

Method: marketing screenshots are COMPOSED in PIL (caption headline + faithful
phone UI mock redrawn from app/index.html + STAGE2-DESIGN.md), not device-captured.
Sample quotes are loaded from ../app/data/*.json and asserted to exist verbatim.
Counts are honest: 82,000 quotes / 82 categories (verified from the data files).
Palette: ivory #FFF8EE, plum #3B1F4E, coral #FF6B4A -> amber #FFB347, teal #2A9D8F accent.

Outputs (this folder):
  play-icon-512.png, adaptive-icon-foreground.png, adaptive-icon-background.png,
  feature-graphic.png, screenshots/01..08-*.png
Run: python3 make_store_assets.py
"""
import glob
import json
import math
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, "..", "app")
OUT = HERE
SHOTS = os.path.join(OUT, "screenshots")

# ---------------------------------------------------------------- palette
IVORY = (255, 248, 238)
SURFACE = (255, 253, 248)
PLUM = (59, 31, 78)
PLUM2 = (123, 45, 91)
CORAL = (255, 107, 74)
AMBER = (255, 179, 71)
TEAL = (42, 157, 143)
MUTED = (122, 106, 134)
DARKBG = (29, 18, 41)
WHITE = (255, 255, 255)
CREAM = (255, 246, 233)
BORDER = (238, 224, 210)


def hx(s):
    s = s.lstrip("#")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


# ---------------------------------------------------------------- real data
CATS = {}
_idx = json.load(open(os.path.join(APP, "data", "index.json")))
for _c in _idx["categories"]:
    _qs = []
    for _f in _c["files"]:
        _qs += json.load(open(os.path.join(APP, _f)))["quotes"]
    CATS[_c["name"]] = {"quotes": _qs, "colors": _c.get("colors", [])}
TOTAL = sum(len(v["quotes"]) for v in CATS.values())
NCAT = len(CATS)
assert (TOTAL, NCAT) == (82000, 82), (TOTAL, NCAT)


def quote(cat, text):
    """Return (text, author) only if it exists verbatim in the real data."""
    for q, a in CATS[cat]["quotes"]:
        if q == text:
            return q, a
    raise AssertionError(f"quote not in data: {cat} / {text}")


def cat_colors(cat):
    return tuple(hx(c) for c in CATS[cat]["colors"])


Q_LIFE = quote("Life", "Your beginning does not decide your ending.")
Q_MOTIV = quote("Motivation", "Let your hunger be louder than your fear.")
Q_LOVE = quote("Love", "Love is the quiet promise that says I am here, always.")
Q_MARRIAGE = quote("Marriage", "Speak to your spouse like someone you want to grow old beside.")
Q_MONEY = quote("Money & Wealth", "Wealth built slowly usually stays longer.")
Q_PROVERB = quote("African Proverbs", "One finger cannot lift a stone.")
Q_PROVERB2 = quote("African Proverbs", "I am because we are together.")
Q_PIDGIN = quote("Pidgin Humour", "Na small key dey open big door for palace.")
Q_WISDOM = quote("Wisdom", "Wisdom grows when ego shrinks.")

# ---------------------------------------------------------------- fonts
NOTO = "/usr/share/fonts/truetype/noto/"
LIB = "/usr/share/fonts/truetype/liberation/"
DEJA = "/usr/share/fonts/truetype/dejavu/"
FONT_FILES = {
    ("sans", False, False): NOTO + "NotoSans-Regular.ttf",
    ("sans", True, False): NOTO + "NotoSans-Bold.ttf",
    ("serif", False, False): LIB + "LiberationSerif-Regular.ttf",
    ("serif", True, False): LIB + "LiberationSerif-Bold.ttf",
    ("serif", False, True): LIB + "LiberationSerif-Italic.ttf",
    ("serif", True, True): LIB + "LiberationSerif-BoldItalic.ttf",
    ("symbol", False, False): DEJA + "DejaVuSans.ttf",
    ("symbol", True, False): DEJA + "DejaVuSans-Bold.ttf",
}
_font_cache = {}


def font(size, kind="sans", bold=False, italic=False):
    key = (round(size), kind, bold, italic)
    if key not in _font_cache:
        path = FONT_FILES.get((kind, bold, italic)) or FONT_FILES[(kind, bold, False)]
        _font_cache[key] = ImageFont.truetype(path, int(round(size)))
    return _font_cache[key]


# ---------------------------------------------------------------- canvas
class C:
    """Supersampled canvas: draw in logical units, rendered at s x, downscaled on save."""

    def __init__(self, w, h, bg=IVORY, s=2):
        self.w, self.h, self.s = w, h, s
        mode = "RGBA" if (isinstance(bg, tuple) and len(bg) == 4) else "RGB"
        self.img = Image.new(mode, (w * s, h * s), bg)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def _b(self, box):
        return [v * self.s for v in box]

    def rect(self, box, fill=None, outline=None, width=1):
        self.d.rectangle(self._b(box), fill=fill, outline=outline,
                         width=max(1, int(width * self.s)))

    def rrect(self, box, radius, fill=None, outline=None, width=1):
        self.d.rounded_rectangle(self._b(box), radius=radius * self.s, fill=fill,
                                 outline=outline, width=max(1, int(width * self.s)))

    def ellipse(self, box, fill=None, outline=None, width=1):
        self.d.ellipse(self._b(box), fill=fill, outline=outline,
                       width=max(1, int(width * self.s)))

    def line(self, pts, fill, width=1):
        self.d.line([(x * self.s, y * self.s) for x, y in pts], fill=fill,
                    width=max(1, int(width * self.s)), joint="curve")

    def polygon(self, pts, fill=None, outline=None):
        self.d.polygon([(x * self.s, y * self.s) for x, y in pts], fill=fill, outline=outline)

    def text(self, xy, s, size=28, fill=PLUM, kind="sans", bold=False, italic=False,
             anchor="la", spacing=4):
        self.d.text((xy[0] * self.s, xy[1] * self.s), s,
                    font=font(size * self.s, kind, bold, italic), fill=fill,
                    anchor=anchor, spacing=spacing * self.s)

    def text_w(self, s, size=28, kind="sans", bold=False, italic=False):
        return self.d.textlength(s, font=font(size * self.s, kind, bold, italic)) / self.s

    def wrap(self, s, size, max_w, kind="sans", bold=False, italic=False):
        lines, cur = [], ""
        for word in s.split():
            trial = (cur + " " + word).strip()
            if self.text_w(trial, size, kind, bold, italic) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines

    def block(self, x, y, s, size, max_w, fill=PLUM, kind="sans", bold=False,
              italic=False, align="left", lh=1.32):
        """Wrapped text block; returns y just below it."""
        for ln in self.wrap(s, size, max_w, kind, bold, italic):
            if align == "center":
                self.text((x + max_w / 2, y), ln, size, fill, kind, bold, italic, anchor="ma")
            elif align == "right":
                self.text((x + max_w, y), ln, size, fill, kind, bold, italic, anchor="ra")
            else:
                self.text((x, y), ln, size, fill, kind, bold, italic)
            y += size * lh
        return y

    def gradient(self, box, c1, c2, radius=0, diagonal=True):
        """Paste a c1->c2 gradient clipped to a (rounded) rect."""
        x0, y0, x1, y1 = [int(v * self.s) for v in box]
        w, h = max(2, x1 - x0), max(2, y1 - y0)
        grad = Image.new("RGB", (w, h))
        px = grad.load()
        for yy in range(h):
            for xx in range(0, w, 4):  # step 4: fast, invisible after downscale
                t = (xx / w + yy / h) / 2 if diagonal else yy / h
                col = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
                for dx in range(4):
                    if xx + dx < w:
                        px[xx + dx, yy] = col
        mask = Image.new("L", (w, h), 0)
        md = ImageDraw.Draw(mask)
        if radius:
            md.rounded_rectangle([0, 0, w - 1, h - 1], radius=radius * self.s, fill=255)
        else:
            md.rectangle([0, 0, w - 1, h - 1], fill=255)
        self.img.paste(grad, (x0, y0), mask)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def paste_img(self, img, xy):
        self.img.paste(img, (int(xy[0] * self.s), int(xy[1] * self.s)),
                       img if img.mode == "RGBA" else None)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def save(self, path):
        out = self.img.resize((self.w, self.h), Image.LANCZOS)
        out.save(path, "PNG", optimize=True)
        print(f"{os.path.relpath(path, OUT):45s} {self.w}x{self.h}  {os.path.getsize(path)//1024} KB")
        return path


# ---------------------------------------------------------------- logo
def draw_logo(c, x, y, size, bg=True, radius_ratio=0.22):
    """Redraw app/icon.svg in PIL: plum rounded square, amber quote mark,
    coral->amber sunrise circle over a cream open book."""
    if bg:
        c.rrect([x, y, x + size, y + size], size * radius_ratio, fill=PLUM)
    u = size / 512.0  # svg units -> logical units

    def P(sx, sy):
        return (x + sx * u, y + sy * u)

    # amber quotation mark (svg: text at 118,232, font-size 200, Georgia bold)
    c.text(P(104, 52), "\u201c", 215 * u, fill=AMBER, kind="serif", bold=True)
    # sunrise circle (svg cx262 cy312 r84, coral->amber diagonal gradient)
    cx, cy, r = P(262, 312)[0], P(262, 312)[1], 84 * u
    n = max(8, int(2 * r * c.s))
    small = Image.new("RGB", (128, 128))
    sp = small.load()
    for yy in range(128):
        for xx in range(128):
            t = (xx + (127 - yy)) / 254  # coral bottom-left -> amber top-right
            sp[xx, yy] = tuple(int(CORAL[k] + (AMBER[k] - CORAL[k]) * t) for k in range(3))
    disc = small.resize((n, n), Image.BILINEAR).convert("RGBA")
    mask = Image.new("L", (n, n), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, n - 1, n - 1], fill=255)
    disc.putalpha(mask)
    c.img.paste(disc, (int((cx - r) * c.s), int((cy - r) * c.s)), disc)
    c.d = ImageDraw.Draw(c.img, "RGBA")
    # open book (svg path M82 386 Q256 314 430 386 L430 436 Q256 366 82 436 Z)
    def quad(p0, p1, p2, steps=24):
        pts = []
        for i in range(steps + 1):
            t = i / steps
            pts.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
                        (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]))
        return pts

    top = quad((82, 386), (256, 314), (430, 386))
    bottom = quad((430, 436), (256, 366), (82, 436))
    c.polygon([P(px, py) for px, py in top + bottom], fill=CREAM)
    # spine (svg line 256,352 -> 256,414, plum, width 14, round cap)
    c.line([P(256, 354), P(256, 412)], fill=PLUM, width=max(1.5, 13 * u))
    for sx, sy in ((256, 354), (256, 412)):
        px, py = P(sx, sy)
        rr = 6.5 * u
        c.ellipse([px - rr, py - rr, px + rr, py + rr], fill=PLUM)


# ---------------------------------------------------------------- shared UI bits
def pill(c, x, y, label, size=24, fill=None, grad=None, fg=WHITE, pad_x=22, h=52, bold=True):
    w = c.text_w(label, size, bold=bold) + pad_x * 2
    if grad:
        c.gradient([x, y, x + w, y + h], grad[0], grad[1], radius=h / 2)
    else:
        c.rrect([x, y, x + w, y + h], h / 2, fill=fill)
    c.text((x + w / 2, y + h / 2), label, size, fg, bold=bold, anchor="mm")
    return w


def chip(c, x, y, label, size=27, h=62):
    w = c.text_w(label, size, bold=True) + 44
    c.rrect([x, y, x + w, y + h], h / 2, fill=SURFACE, outline=BORDER, width=2.5)
    c.text((x + w / 2, y + h / 2), label, size, PLUM, bold=True, anchor="mm")
    return w


def header(c, x, y, w, badge="82,000 quotes"):
    draw_logo(c, x, y, 76)
    c.text((x + 92, y + 2), "Eta", 40, PLUM, bold=True)
    ew = c.text_w("Eta", 40, bold=True)
    c.text((x + 92 + ew, y + 2), "Quotes", 40, CORAL, bold=True)
    c.text((x + 94, y + 48), "Daily quotes for every moment", 21, MUTED)
    bw = c.text_w(badge, 21, bold=True) + 36
    pill(c, x + w - bw, y + 10, badge, size=21, grad=(CORAL, AMBER), h=46, pad_x=18)
    return y + 100


def bottom_nav(c, x, y, w, active="Home", dark=False):
    labels = ["Home", "Categories", "Maker", "Saved", "More"]
    icons = ["\u2302", "\u25a6", "\u270e", "\u2665", "\u2022\u2022\u2022"]
    navfill = (38, 24, 54) if dark else SURFACE
    c.rrect([x, y, x + w, y + 108], 48, fill=navfill)
    c.rect([x, y, x + w, y + 54], fill=navfill)
    c.line([(x, y), (x + w, y)], fill=(70, 50, 92) if dark else BORDER, width=2)
    step = w / 5
    for i, (lab, ic) in enumerate(zip(labels, icons)):
        cx = x + step * i + step / 2
        on = lab == active
        col = CORAL if on else ((190, 175, 205) if dark else MUTED)
        c.text((cx, y + 14), ic, 34, col, kind="symbol", bold=on, anchor="ma")
        c.text((cx, y + 60), lab, 21, col, bold=on, anchor="ma")


def quote_card(c, x, y, w, h, cat_label, q, author, colors, qsize=46, author_size=26):
    c.gradient([x, y, x + w, y + h], colors[0], colors[1], radius=36)
    c.text((x + 44, y + 38), cat_label.upper(), 23, WHITE, bold=True)
    c.text((x + w - 44, y + 30), "\u201c", 74, (255, 255, 255, 190), kind="serif", bold=True, anchor="ra")
    yy = c.block(x + 44, y + 104, "\u201c" + q + "\u201d", qsize, w - 88,
                 fill=WHITE, kind="serif", lh=1.38)
    c.text((x + 44, yy + 16), "\u2014 " + author, author_size, (255, 255, 255, 235))
    return yy + 60


def phone(c, x, y, w, h, dark=False):
    """Phone frame; returns inner screen box (x, y, w, h)."""
    shadow = Image.new("RGBA", c.img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle([(x + 6) * c.s, (y + 22) * c.s, (x + w + 6) * c.s, (y + h + 22) * c.s],
                         radius=64 * c.s, fill=(59, 31, 78, 70))
    c.img.paste(Image.alpha_composite(c.img.convert("RGBA"),
                                      shadow.filter(ImageFilter.GaussianBlur(18 * c.s))),
                (0, 0))
    c.d = ImageDraw.Draw(c.img, "RGBA")
    c.rrect([x, y, x + w, y + h], 64, fill=(24, 14, 36))
    inset = 14
    sx, sy, sw, sh = x + inset, y + inset, w - 2 * inset, h - 2 * inset
    c.rrect([sx, sy, sx + sw, sy + sh], 52, fill=DARKBG if dark else IVORY)
    # notch pill
    c.rrect([x + w / 2 - 70, y + 26, x + w / 2 + 70, y + 54], 14, fill=(24, 14, 36))
    return sx, sy, sw, sh


def screenshot(caption_lines, sub, draw_screen, fname, dark=False):
    c = C(1080, 1920, bg=IVORY, s=2)
    # soft decorative sunrise circles top-right / bottom-left
    c.ellipse([820, -260, 1340, 260], fill=(255, 227, 194))
    c.ellipse([-300, 1620, 220, 2140], fill=(255, 227, 194))
    c.ellipse([920, -160, 1240, 160], fill=(255, 205, 160))
    y = 74
    for ln in caption_lines:
        c.text((540, y), ln, 76, PLUM, bold=True, anchor="ma")
        y += 92
    c.text((540, y + 6), sub, 33, MUTED, anchor="ma")
    # phone
    pw, ph = 800, 1390
    px, py = (1080 - pw) / 2, 1920 - ph - 56
    sx, sy, sw, sh = phone(c, px, py, pw, ph, dark=dark)
    draw_screen(c, sx, sy, sw, sh)
    c.save(os.path.join(SHOTS, fname))


def cat_tile(c, x, y, w, h, name):
    cols = cat_colors(name)
    c.gradient([x, y, x + w, y + h], cols[0], cols[1], radius=32)
    c.ellipse([x + 24, y + 20, x + 80, y + 76], fill=(255, 255, 255, 70))
    c.text((x + 52, y + 48), name[0], 32, WHITE, bold=True, anchor="mm")
    yy = c.block(x + 24, y + h - 66, name, 28, w - 40, fill=WHITE, bold=True, lh=1.1)
    c.text((x + 24, yy + 1), f"{len(CATS[name]['quotes'])} quotes", 21, (255, 255, 255, 230))


def cat_row(c, x, y, w, name, h=104):
    cols = cat_colors(name)
    c.rrect([x, y, x + w, y + h], 26, fill=SURFACE, outline=BORDER, width=2.5)
    c.gradient([x + 22, y + 22, x + 22 + h - 44, y + h - 22], cols[0], cols[1], radius=18)
    c.text((x + 22 + (h - 44) / 2, y + h / 2), name[0], 32, WHITE, bold=True, anchor="mm")
    c.text((x + h + 6, y + 16), name, 30, PLUM, bold=True)
    c.text((x + h + 6, y + 54), f"{len(CATS[name]['quotes'])} quotes", 23, MUTED)
    c.text((x + w - 30, y + h / 2), "\u203a", 44, MUTED, anchor="mm")
    return y + h


# ---------------------------------------------------------------- icons / feature
def make_icons():
    # Play icon: full-bleed plum (Play applies its own mask), motif large & centred
    c = C(512, 512, bg=PLUM, s=4)
    draw_logo(c, 26, 26, 460, bg=False)
    c.save(os.path.join(OUT, "play-icon-512.png"))

    # Adaptive foreground: transparent, motif inside the central safe zone (~66%)
    c = C(432, 432, bg=(0, 0, 0, 0), s=4)
    draw_logo(c, 76, 76, 280, bg=False)
    c.save(os.path.join(OUT, "adaptive-icon-foreground.png"))

    # Adaptive background: solid plum
    c = C(432, 432, bg=PLUM, s=1)
    c.save(os.path.join(OUT, "adaptive-icon-background.png"))


def make_feature():
    c = C(1024, 500, bg=PLUM, s=3)
    c.gradient([0, 0, 1024, 500], PLUM, PLUM2, radius=0)
    c.ellipse([700, -320, 1240, 220], fill=(255, 179, 71, 46))
    c.ellipse([-240, 300, 200, 740], fill=(255, 107, 74, 40))
    draw_logo(c, 56, 62, 168, bg=True)
    c.text((248, 86), "Eta", 76, WHITE, bold=True)
    ew = c.text_w("Eta", 76, bold=True)
    c.text((248 + ew, 86), "Quotes", 76, AMBER, bold=True)
    c.block(60, 262, "Daily Quotes \u2014 find the right words for any moment",
            37, 560, fill=CREAM, lh=1.3)
    pill(c, 60, 392, "82,000 quotes  \u00b7  82 categories  \u00b7  No login",
         size=27, grad=(CORAL, AMBER), h=58, pad_x=28)
    # sample quote card motif, slightly tilted, right side
    card = C(312, 392, bg=(0, 0, 0, 0), s=3)
    quote_card(card, 6, 6, 300, 380, "Motivation", Q_MOTIV[0], Q_MOTIV[1],
               cat_colors("Motivation"), qsize=38, author_size=21)
    img = card.img.resize((312, 392), Image.LANCZOS).rotate(
        4, expand=True, resample=Image.BICUBIC)
    img = img.resize((img.width * c.s, img.height * c.s), Image.LANCZOS)
    c.img.paste(img, (int(648 * c.s), int(48 * c.s)), img)
    c.d = ImageDraw.Draw(c.img, "RGBA")
    c.save(os.path.join(OUT, "feature-graphic.png"))


# ---------------------------------------------------------------- screenshots
def s01_home(c, sx, sy, sw, sh):
    x, w = sx + 40, sw - 80
    y = header(c, x, sy + 66, w)
    c.text((x, y + 14), "Good morning", 52, PLUM, bold=True)
    c.text((x, y + 80), "What do you need today?", 34, MUTED)
    y += 148
    rows = [["Motivate me", "Make her smile"], ["Birthday", "Apology", "Money mindset"],
            ["Marriage words", "African wisdom"]]
    for row in rows:
        cx = x
        for lab in row:
            cx += chip(c, cx, y, lab) + 16
        y += 76
    y += 8
    c.text((x, y), "Quote of the Day", 34, PLUM, bold=True)
    y += 54
    quote_card(c, x, y, w, 296, "Quote of the Day \u00b7 Life", Q_LIFE[0], Q_LIFE[1],
               (CORAL, AMBER), qsize=44)
    y += 326
    c.text((x, y), "Explore categories", 34, PLUM, bold=True)
    y += 54
    tw = (w - 20) / 2
    for i, name in enumerate(["Motivation", "Love", "Money & Wealth", "African Proverbs"]):
        cat_tile(c, x + (i % 2) * (tw + 20), y + (i // 2) * 140, tw, 128, name)
    bottom_nav(c, sx, sy + sh - 108, sw, "Home")


def s02_feed(c, sx, sy, sw, sh):
    x, w = sx + 40, sw - 80
    y = header(c, x, sy + 66, w)
    c.text((x, y + 10), "Motivation", 50, PLUM, bold=True)
    c.text((x, y + 76), "Swipe for the next quote \u00b7 double-tap to save", 26, MUTED)
    y += 140
    quote_card(c, x, y, w, 560, "Motivation", Q_MOTIV[0], Q_MOTIV[1],
               cat_colors("Motivation"), qsize=56)
    y += 596
    actions = [("Copy", "\u29c9"), ("WhatsApp", "\u2706"), ("Facebook", "f"),
               ("Save", "\u2665"), ("Listen", "\u25b6")]
    aw = (w - 4 * 14) / 5
    for i, (lab, ic) in enumerate(actions):
        ax = x + i * (aw + 14)
        saved = lab == "Save"
        if saved:
            c.gradient([ax, y, ax + aw, y + 116], CORAL, AMBER, radius=26)
        else:
            c.rrect([ax, y, ax + aw, y + 116], 26, fill=SURFACE, outline=BORDER, width=2.5)
        fg = WHITE if saved else PLUM
        c.text((ax + aw / 2, y + 18), ic, 38, fg, kind="symbol", bold=True, anchor="ma")
        c.text((ax + aw / 2, y + 70), lab, 21, fg, bold=True, anchor="ma")
    y += 140
    bw = (w - 16) / 2
    c.gradient([x, y, x + bw, y + 92], CORAL, AMBER, radius=26)
    c.block(x + 16, y + 16, "WhatsApp Status image", 26, bw - 32, fill=WHITE,
            bold=True, align="center", lh=1.15)
    c.gradient([x + bw + 16, y, x + w, y + 92], PLUM, PLUM2, radius=26)
    c.block(x + bw + 32, y + 16, "Facebook square image", 26, bw - 32, fill=WHITE,
            bold=True, align="center", lh=1.15)
    y += 130
    c.ellipse([x, y, x + 76, y + 76], fill=SURFACE, outline=BORDER, width=2.5)
    c.text((x + 38, y + 38), "\u2039", 48, PLUM, anchor="mm")
    c.text((sx + sw / 2, y + 38), "1 / 100", 28, MUTED, anchor="mm")
    c.ellipse([x + w - 76, y, x + w, y + 76], fill=SURFACE, outline=BORDER, width=2.5)
    c.text((x + w - 38, y + 38), "\u203a", 48, PLUM, anchor="mm")
    bottom_nav(c, sx, sy + sh - 108, sw, "Home")


def s03_categories(c, sx, sy, sw, sh):
    x, w = sx + 40, sw - 80
    y = sy + 66
    c.text((x, y), "Categories", 54, PLUM, bold=True)
    pill(c, x + w - 210, y + 4, "82 in all", size=24, grad=(CORAL, AMBER), h=54)
    y += 80
    c.rrect([x, y, x + w, y + 80], 26, fill=SURFACE, outline=BORDER, width=2.5)
    c.ellipse([x + 32, y + 24, x + 64, y + 56], outline=MUTED, width=4)
    c.line([(x + 58, y + 50), (x + 72, y + 64)], fill=MUTED, width=5)
    c.text((x + 92, y + 42), "Search quotes or categories", 27, MUTED, anchor="lm")
    y += 108
    groups = [("Life & Mindset \u00b7 30", ["Motivation", "Money & Wealth"]),
              ("Love & Family \u00b7 17", ["Love", "Marriage"]),
              ("Fun & Social \u00b7 15", ["Pidgin Humour", "African Proverbs"]),
              ("Occasions \u00b7 20", ["Birthday", "Good Morning"])]
    for gname, names in groups:
        c.text((x, y), gname.upper(), 24, MUTED, bold=True)
        y += 40
        for name in names:
            y = cat_row(c, x, y, w, name, h=88) + 12
        y += 14
    bottom_nav(c, sx, sy + sh - 108, sw, "Categories")


def s04_status(c, sx, sy, sw, sh):
    x, w = sx + 40, sw - 80
    y = sy + 66
    c.text((x, y), "Share as an image", 50, PLUM, bold=True)
    c.text((x, y + 68), "WhatsApp Status 9:16 \u00b7 Facebook square", 27, MUTED)
    y += 138
    # 9:16 status preview
    pw2, ph2 = 470, 836
    px = sx + (sw - pw2) / 2
    cols = cat_colors("Love")
    c.gradient([px, y, px + pw2, y + ph2], cols[0], cols[1], radius=36)
    c.text((px + pw2 / 2, y + 64), "L O V E", 27, WHITE, bold=True, anchor="ma")
    c.block(px + 48, y + 250, "\u201c" + Q_LOVE[0] + "\u201d", 48, pw2 - 96,
            fill=WHITE, kind="serif", align="center", lh=1.4)
    c.text((px + pw2 / 2, y + ph2 - 150), "\u2014 " + Q_LOVE[1], 25, WHITE, anchor="ma")
    c.text((px + pw2 / 2, y + ph2 - 84), "E T A Q U O T E S", 25, WHITE, bold=True, anchor="ma")
    y += ph2 + 36
    c.gradient([x, y, x + w, y + 96], CORAL, AMBER, radius=28)
    c.text((sx + sw / 2, y + 48), "WhatsApp Status image", 32, WHITE, bold=True, anchor="mm")
    bottom_nav(c, sx, sy + sh - 108, sw, "Home")


def s05_maker(c, sx, sy, sw, sh):
    x, w = sx + 40, sw - 80
    y = sy + 66
    c.text((x, y), "Quote Maker", 54, PLUM, bold=True)
    c.text((x, y + 72), "Your words, your name, your style", 28, MUTED)
    y += 140
    # preview (coral->amber template, as in app default mkTpl=1)
    c.gradient([x, y, x + w, y + 520], CORAL, AMBER, radius=36)
    c.block(x + 56, y + 110, "\u201c" + Q_LIFE[0] + "\u201d", 50, w - 112,
            fill=WHITE, kind="serif", align="center", lh=1.4)
    c.text((sx + sw / 2, y + 372), "\u2014 Denis", 30, WHITE, anchor="ma")
    c.text((sx + sw / 2, y + 448), "E T A Q U O T E S", 24, WHITE, bold=True, anchor="ma")
    y += 556
    c.text((x, y), "Template", 28, PLUM, bold=True)
    y += 48
    templates = [("#3B1F4E", "#7B2D5B"), ("#FF6B4A", "#FFB347"), ("#E5446D", "#FF8FA3"),
                 ("#2A9D8F", "#57CC99"), ("#1E3A8A", "#38BDF8"), ("#111827", "#374151"),
                 ("#FFF6E9", "#FFE3C2"), ("#7B2D5B", "#FF6B4A")]
    sw2 = (w - 7 * 14) / 8
    for i, (a, b) in enumerate(templates):
        tx = x + i * (sw2 + 14)
        c.gradient([tx, y, tx + sw2, y + sw2], hx(a), hx(b), radius=20)
        if i == 1:
            c.rrect([tx - 5, y - 5, tx + sw2 + 5, y + sw2 + 5], 24, outline=PLUM, width=5)
    y += sw2 + 40
    c.text((x, y), "Font", 28, PLUM, bold=True)
    y += 48
    cx = x
    for i, lab in enumerate(["Serif", "Clean", "Elegant", "Bold"]):
        fw = c.text_w(lab, 27, bold=True) + 52
        if i == 0:
            c.gradient([cx, y, cx + fw, y + 68], CORAL, AMBER, radius=34)
            fg = WHITE
        else:
            c.rrect([cx, y, cx + fw, y + 68], 34, fill=SURFACE, outline=BORDER, width=2.5)
            fg = PLUM
        c.text((cx + fw / 2, y + 34), lab, 27, fg, bold=True, anchor="mm")
        cx += fw + 16
    y += 108
    c.text((x, y), "Your name / signature", 28, PLUM, bold=True)
    y += 48
    c.rrect([x, y, x + w, y + 84], 24, fill=SURFACE, outline=BORDER, width=2.5)
    c.text((x + 32, y + 42), "Denis", 30, PLUM, anchor="lm")
    bottom_nav(c, sx, sy + sh - 108, sw, "Maker")


def s06_proverbs(c, sx, sy, sw, sh):
    x, w = sx + 40, sw - 80
    y = header(c, x, sy + 66, w)
    c.text((x, y + 10), "African wisdom", 50, PLUM, bold=True)
    c.text((x, y + 76), "Proverbs & clean Pidgin humour", 28, MUTED)
    y += 142
    quote_card(c, x, y, w, 364, "African Proverbs", Q_PROVERB[0], Q_PROVERB[1],
               cat_colors("African Proverbs"), qsize=54)
    y += 396
    quote_card(c, x, y, w, 364, "Pidgin Humour", Q_PIDGIN[0], Q_PIDGIN[1],
               cat_colors("Pidgin Humour"), qsize=50)
    y += 396
    c.rrect([x, y, x + w, y + 136], 30, fill=SURFACE, outline=BORDER, width=2.5)
    c.block(x + 40, y + 30, "\u201c" + Q_PROVERB2[0] + "\u201d", 36, w - 80,
            fill=PLUM, kind="serif", lh=1.3)
    c.text((x + 40, y + 104), "African Proverbs \u00b7 100 quotes", 24, MUTED)
    bottom_nav(c, sx, sy + sh - 108, sw, "Categories")


def s07_love_money(c, sx, sy, sw, sh):
    x, w = sx + 40, sw - 80
    y = sy + 66
    c.text((x, y), "Love, marriage", 54, PLUM, bold=True)
    c.text((x, y + 72), "& money words", 54, PLUM, bold=True)
    y += 156
    c.rrect([x, y, x + w, y + 80], 26, fill=SURFACE, outline=BORDER, width=2.5)
    c.ellipse([x + 32, y + 24, x + 64, y + 56], outline=MUTED, width=4)
    c.line([(x + 58, y + 50), (x + 72, y + 64)], fill=MUTED, width=5)
    c.text((x + 92, y + 42), "Search 82,000 quotes", 28, MUTED, anchor="lm")
    y += 110
    for name, q in [("Love", Q_LOVE), ("Marriage", Q_MARRIAGE), ("Money & Wealth", Q_MONEY)]:
        cols = cat_colors(name)
        c.gradient([x, y, x + w, y + 274], cols[0], cols[1], radius=34)
        c.text((x + 42, y + 34), name.upper(), 23, WHITE, bold=True)
        yy = c.block(x + 42, y + 84, "\u201c" + q[0] + "\u201d", 42, w - 84,
                     fill=WHITE, kind="serif", lh=1.35)
        c.text((x + 42, yy + 8), "\u2014 " + q[1], 24, (255, 255, 255, 235))
        y += 302
    bottom_nav(c, sx, sy + sh - 108, sw, "Categories")


def s08_saved(c, sx, sy, sw, sh):
    # dark-mode screen
    x, w = sx + 40, sw - 80
    y = sy + 66
    c.text((x, y), "Saved", 54, WHITE, bold=True)
    c.text((x, y + 72), "Your favourites, kept on this device", 27, (200, 185, 215))
    y += 142
    for name, q in [("Wisdom", Q_WISDOM), ("Motivation", Q_MOTIV), ("Love", Q_LOVE)]:
        cols = cat_colors(name)
        c.rrect([x, y, x + w, y + 172], 30, fill=(42, 28, 62), outline=(74, 54, 100), width=2)
        c.gradient([x + 28, y + 26, x + 40, y + 146], cols[0], cols[1], radius=6)
        c.block(x + 66, y + 30, "\u201c" + q[0] + "\u201d", 35, w - 110,
                fill=WHITE, kind="serif", lh=1.32)
        c.text((x + 66, y + 122), name, 24, (200, 185, 215), bold=True)
        c.text((x + w - 36, y + 34), "\u2665", 34, CORAL, kind="symbol", anchor="ma")
        y += 194
    rows = [("Daily streak", "Open EtaQuotes daily to grow it", "7 days"),
            ("Daily reminder", "Quote of the Day at your chosen time", "7:00 AM"),
            ("Dark mode", "Easy on the eyes at night", "On")]
    for title, sub, val in rows:
        c.rrect([x, y, x + w, y + 116], 28, fill=(42, 28, 62), outline=(74, 54, 100), width=2)
        c.text((x + 36, y + 24), title, 32, WHITE, bold=True)
        c.text((x + 36, y + 72), sub, 23, (200, 185, 215))
        # toggle
        tx = x + w - 150
        c.gradient([tx, y + 36, tx + 104, y + 92], CORAL, AMBER, radius=28)
        c.ellipse([tx + 52, y + 42, tx + 98, y + 86], fill=WHITE)
        c.text((tx - 18, y + 64), val, 23, (200, 185, 215), bold=True, anchor="rm")
        y += 136
    bottom_nav(c, sx, sy + sh - 108, sw, "Saved", dark=True)


def make_screenshots():
    os.makedirs(SHOTS, exist_ok=True)
    screenshot(["Find the right words", "for any moment"],
               "82,000 quotes \u00b7 82 categories \u00b7 No login",
               s01_home, "01-home-what-do-you-need.png")
    screenshot(["Swipe. Copy. Share."],
               "WhatsApp & Facebook on every quote",
               s02_feed, "02-quote-feed-share.png")
    screenshot(["82 categories for", "every feeling"],
               "Life, love, fun & occasions \u2014 grouped for you",
               s03_categories, "03-categories-82.png")
    screenshot(["Made for", "WhatsApp Status"],
               "Beautiful 9:16 share images, one tap",
               s04_status, "04-whatsapp-status-image.png")
    screenshot(["Make it yours"],
               "Quote Maker \u2014 templates, fonts, your name",
               s05_maker, "05-quote-maker.png")
    screenshot(["African wisdom,", "Pidgin laughter"],
               "Proverbs & clean Pidgin humour",
               s06_proverbs, "06-african-proverbs-pidgin.png")
    screenshot(["Love, marriage", "& money"],
               "Search all 82,000 quotes in seconds",
               s07_love_money, "07-love-marriage-money-search.png")
    screenshot(["Saved, streaks", "& dark mode"],
               "Favourites, daily reminder \u2014 no account",
               s08_saved, "08-saved-streak-reminder-dark.png", dark=True)


if __name__ == "__main__":
    make_icons()
    make_feature()
    make_screenshots()
    print(f"Done. Verified data: {TOTAL} quotes / {NCAT} categories.")
