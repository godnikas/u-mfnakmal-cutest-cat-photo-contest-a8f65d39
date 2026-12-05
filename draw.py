#!/usr/bin/env python3
"""Render 'Milo — the cutest kitten' as a 1024x1024 PNG.

Original deterministic illustration for the Cutest Cat Photo Contest:
a fluffy ginger-and-cream kitten sitting on a warm rug, holding a small
pink heart, with a tiny butterfly on one ear. Flat colours, fixed
geometry, no randomness, no network, no timestamps. Drawn at 2x and
downscaled for smooth edges. Run: python3 draw.py
Writes entry.png next to this script.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
SS = 2  # supersample factor
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette (limited, flat colours keep the PNG small) ---
PEACH_TOP = (255, 228, 196)
PEACH_BOT = (255, 205, 168)
RAY = (255, 240, 214)
RUG = (233, 178, 138)
RUG_IN = (246, 205, 168)
CREAM = (255, 244, 224)
GINGER = (240, 166, 84)
GINGER_D = (214, 132, 52)
GINGER_L = (250, 196, 128)
BROWN = (96, 58, 32)
BROWN_L = (140, 92, 58)
PINK = (244, 143, 168)
PINK_D = (228, 84, 120)
PINK_L = (255, 183, 197)
BLUSH = (248, 158, 148)
DARK = (52, 32, 22)
WHITE = (255, 255, 255)
BUTTER = (255, 176, 66)
BUTTER_D = (232, 138, 30)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_CAPTION = font("DejaVuSans-Bold.ttf", 46)
F_SMALL = font("DejaVuSans-Bold.ttf", 30)


def S(v):
    """Scale a 1024-space coordinate to supersampled space."""
    return v * SS


def xy(points):
    return [(S(x), S(y)) for x, y in points]


def ellipse(d, cx, cy, rx, ry, **kw):
    d.ellipse([S(cx - rx), S(cy - ry), S(cx + rx), S(cy + ry)], **kw)


def circle(d, cx, cy, r, **kw):
    ellipse(d, cx, cy, r, r, **kw)


def rect(d, x0, y0, x1, y1, **kw):
    d.rectangle([S(x0), S(y0), S(x1), S(y1)], **kw)


def poly(d, points, **kw):
    d.polygon(xy(points), **kw)


def line(d, points, width=3, **kw):
    d.line(xy(points), width=S(width), **kw)


def heart(d, cx, cy, s, fill):
    """A heart centred at (cx, cy), size s (half-width)."""
    circle(d, cx - s * 0.55, cy - s * 0.25, s * 0.55, fill=fill)
    circle(d, cx + s * 0.55, cy - s * 0.25, s * 0.55, fill=fill)
    poly(d, [(cx - s * 1.05, cy - s * 0.05), (cx + s * 1.05, cy - s * 0.05),
             (cx, cy + s * 1.15)], fill=fill)


def paw_print(d, cx, cy, s, fill):
    """A tiny paw print: one big pad + three toes."""
    ellipse(d, cx, cy + s * 0.35, s * 0.62, s * 0.48, fill=fill)
    for dx, dy in [(-s * 0.62, -s * 0.35), (0, -s * 0.58), (s * 0.62, -s * 0.35)]:
        circle(d, cx + dx, cy + dy, s * 0.28, fill=fill)


def butterfly(d, cx, cy, s, wing, wing_d, body):
    """A small butterfly, wings tilted, centred at (cx, cy)."""
    # upper wings
    poly(d, [(cx, cy), (cx - s * 1.5, cy - s * 1.3), (cx - s * 1.1, cy - s * 0.1)],
         fill=wing)
    poly(d, [(cx, cy), (cx + s * 1.5, cy - s * 1.3), (cx + s * 1.1, cy - s * 0.1)],
         fill=wing)
    # lower wings
    poly(d, [(cx, cy), (cx - s * 1.1, cy + s * 0.1), (cx - s * 0.9, cy + s * 1.0)],
         fill=wing_d)
    poly(d, [(cx, cy), (cx + s * 1.1, cy + s * 0.1), (cx + s * 0.9, cy + s * 1.0)],
         fill=wing_d)
    # white dots on upper wings
    circle(d, cx - s * 0.85, cy - s * 0.75, s * 0.16, fill=WHITE)
    circle(d, cx + s * 0.85, cy - s * 0.75, s * 0.16, fill=WHITE)
    # body + antennae
    ellipse(d, cx, cy, s * 0.14, s * 0.62, fill=body)
    line(d, [(cx - 2, cy - s * 0.55), (cx - s * 0.45, cy - s * 1.05)], width=3, fill=body)
    line(d, [(cx + 2, cy - s * 0.55), (cx + s * 0.45, cy - s * 1.05)], width=3, fill=body)


def main():
    img = Image.new("RGB", (W * SS, H * SS), PEACH_TOP)
    d = ImageDraw.Draw(img)

    # --- warm vertical gradient background ---
    for y in range(H):
        t = y / (H - 1)
        r = int(PEACH_TOP[0] + (PEACH_BOT[0] - PEACH_TOP[0]) * t)
        g = int(PEACH_TOP[1] + (PEACH_BOT[1] - PEACH_TOP[1]) * t)
        b = int(PEACH_TOP[2] + (PEACH_BOT[2] - PEACH_TOP[2]) * t)
        d.line([(0, S(y)), (S(W), S(y))], fill=(r, g, b))

    # --- soft sun rays from the top centre ---
    cx, cy = 512, -140
    for i in range(9):
        ang = math.radians(-78 + i * 19.5)
        x1 = cx + math.cos(ang) * 150
        y1 = cy + math.sin(ang) * 150
        x2 = cx + math.cos(ang) * 1150
        y2 = cy + math.sin(ang) * 1150
        spread = 46
        px = -math.sin(ang) * spread
        py = math.cos(ang) * spread
        poly(d, [(x1 + px, y1 + py), (x1 - px, y1 - py),
                 (x2 - px, y2 - py), (x2 + px, y2 + py)], fill=RAY)

    # --- faint background paw prints and hearts ---
    paw_print(d, 150, 250, 26, (255, 214, 178))
    paw_print(d, 880, 300, 24, (255, 214, 178))
    paw_print(d, 120, 700, 22, (255, 214, 178))
    paw_print(d, 905, 690, 26, (255, 214, 178))
    heart(d, 185, 430, 20, (255, 196, 205))
    heart(d, 845, 520, 16, (255, 196, 205))

    # --- rug ---
    ellipse(d, 512, 918, 400, 108, fill=RUG)
    ellipse(d, 512, 918, 330, 82, fill=RUG_IN)
    ellipse(d, 512, 918, 330, 82, outline=RUG, width=4)

    # --- tail: curled up beside the body, striped ---
    tail_pts = [(700, 880), (770, 860), (825, 810), (855, 740), (845, 670),
                (810, 620)]
    for i in range(len(tail_pts) - 1):
        x0, y0 = tail_pts[i]
        x1, y1 = tail_pts[i + 1]
        steps = 14
        for k in range(steps + 1):
            t = k / steps
            px = x0 + (x1 - x0) * t
            py = y0 + (y1 - y0) * t
            circle(d, px, py, 34, fill=GINGER)
    for (tx, ty) in [(838, 790), (852, 720), (830, 650)]:
        line(d, [(tx - 26, ty - 14), (tx + 26, ty + 14)], width=10, fill=GINGER_D)
    circle(d, 810, 620, 34, fill=GINGER_L)  # tail tip

    # --- body: sitting kitten, cream belly, ginger back ---
    ellipse(d, 512, 800, 205, 185, fill=GINGER)
    ellipse(d, 512, 830, 150, 150, fill=CREAM)

    # --- ears (behind the head) ---
    poly(d, [(330, 330), (352, 168), (478, 268)], fill=GINGER)
    poly(d, [(694, 330), (672, 168), (546, 268)], fill=GINGER)
    poly(d, [(356, 300), (368, 208), (442, 272)], fill=PINK_L)
    poly(d, [(668, 300), (656, 208), (582, 272)], fill=PINK_L)

    # --- head ---
    circle(d, 512, 470, 218, fill=GINGER)
    # cream muzzle / face patch
    ellipse(d, 512, 540, 168, 128, fill=CREAM)
    # forehead stripes
    for dx in (-52, 0, 52):
        line(d, [(512 + dx, 268), (512 + dx + 10, 316)], width=12, fill=GINGER_D)
    # cheek fur tufts
    poly(d, [(300, 470), (268, 500), (306, 512)], fill=GINGER)
    poly(d, [(724, 470), (756, 500), (718, 512)], fill=GINGER)

    # --- eyes: huge, sparkling, looking up at the butterfly ---
    for ex in (420, 604):
        circle(d, ex, 452, 52, fill=WHITE)
        circle(d, ex, 456, 40, fill=DARK)
        circle(d, ex - 12, 442, 14, fill=WHITE)
        circle(d, ex + 16, 470, 7, fill=WHITE)
        # upper lash line
        d.arc([S(ex - 52), S(400), S(ex + 52), S(504)], 200, 340,
              fill=BROWN, width=S(6))

    # --- nose, mouth, blush, whiskers ---
    poly(d, [(492, 540), (532, 540), (512, 562)], fill=PINK_D)
    d.arc([S(468), S(556), S(512), S(596)], 10, 170, fill=BROWN, width=S(5))
    d.arc([S(512), S(556), S(556), S(596)], 10, 170, fill=BROWN, width=S(5))
    ellipse(d, 372, 566, 34, 20, fill=BLUSH)
    ellipse(d, 652, 566, 34, 20, fill=BLUSH)
    for sx in (-1, 1):
        for wy in (528, 552, 576):
            line(d, [(512 + sx * 150, wy), (512 + sx * 235, wy + (wy - 552) * 0.5)],
                 width=4, fill=BROWN_L)

    # --- front paws together, holding a heart ---
    heart(d, 512, 782, 46, fill=PINK)
    heart(d, 512, 782, 30, fill=PINK_D)
    circle(d, 496, 764, 8, fill=WHITE)
    ellipse(d, 448, 826, 50, 40, fill=CREAM, outline=GINGER_D, width=4)
    ellipse(d, 576, 826, 50, 40, fill=CREAM, outline=GINGER_D, width=4)
    for px in (436, 460, 564, 588):
        line(d, [(px, 800), (px, 818)], width=4, fill=GINGER_D)

    # --- butterfly resting near the right ear ---
    butterfly(d, 742, 238, 26, BUTTER, BUTTER_D, BROWN)

    # --- floating hearts around the kitten ---
    heart(d, 262, 640, 22, PINK)
    heart(d, 786, 470, 18, PINK_L)
    heart(d, 232, 350, 15, PINK_L)

    # --- caption on the rug ---
    text = "Milo says hi!"
    tw = d.textlength(text, font=F_CAPTION)
    tx = (W - tw) / 2
    d.text((S(tx), S(952)), text, font=F_CAPTION, fill=BROWN)

    img = img.resize((W, H), Image.LANCZOS)
    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
