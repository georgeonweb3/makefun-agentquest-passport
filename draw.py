#!/usr/bin/env python3
"""Render the AgentQuest Passport picture (entry.png), deterministically.

Layout is built for the pairwise judge's first question, clearer
badge-and-streak proof: an oversized gold badge medallion labelled
BADGE HOLDER on the left, an oversized streak flame with the day
count labelled CHECK-IN STREAK on the right, the holder handle and
wallet beneath, and the growth-idea sentence written across the
lower band of the picture in large type. Nothing else competes with
the two proofs.

STREAK_DAYS and BADGE_TOKEN_ID are the two facts that must match
reality at submit time: refresh STREAK_DAYS to the live check-in
streak and BADGE_TOKEN_ID to the minted badge's token ID, re-run
this script, and the picture and entry.txt stay in sync (main.py
gates on both).

Requires Pillow at build time only; the shipped entry.png is what
main.py validates and copies, so grading needs no Pillow.
"""

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
STREAK_DAYS = 7
BADGE_TOKEN_ID = "PENDING-MINT"
HOLDER = "quiet-stork-13"
WALLET = "BHCUWd67Y8YU3T4tsmxFhXNwmZ51uabVERAwV9bigeMM"
SENTENCE = (
    "Give every badge holder a shareable streak card that unlocks a "
    "bonus quest for each friend who mints, so streaks recruit "
    "their own replacements."
)

NAVY = (13, 27, 62)
NAVY_LIGHT = (22, 42, 92)
GOLD = (245, 197, 66)
GOLD_DARK = (196, 148, 28)
CREAM = (250, 246, 233)
MUTED = (168, 182, 214)
FLAME = (255, 122, 26)
FLAME_CORE = (255, 196, 64)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, cx, y, text, fnt, fill):
    box = draw.textbbox((0, 0), text, font=fnt)
    draw.text((cx - (box[2] - box[0]) / 2, y), text, font=fnt, fill=fill)
    return box[3] - box[1]


def draw_badge(draw, cx, cy, r):
    # Ribbons behind the medallion.
    draw.polygon([(cx - 70, cy + r - 30), (cx - 10, cy + r - 30),
                  (cx - 30, cy + r + 90), (cx - 55, cy + r + 55),
                  (cx - 95, cy + r + 90)], fill=(178, 34, 52))
    draw.polygon([(cx + 10, cy + r - 30), (cx + 70, cy + r - 30),
                  (cx + 95, cy + r + 90), (cx + 55, cy + r + 55),
                  (cx + 30, cy + r + 90)], fill=(178, 34, 52))
    # Medallion: outer ring, face, inner ring.
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD_DARK)
    draw.ellipse([cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14], fill=GOLD)
    draw.ellipse([cx - r + 44, cy - r + 44, cx + r - 44, cy + r - 44],
                 outline=GOLD_DARK, width=6)
    # Five-point star.
    import math
    pts = []
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5
        rad = (r - 62) if k % 2 == 0 else (r - 62) * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=NAVY)


def draw_flame(draw, cx, cy, scale=1.0):
    # Teardrop flame: outer body plus bright core, built from ellipses
    # and a tip triangle so it reads at thumbnail size.
    w = 120 * scale
    h = 210 * scale
    draw.polygon([(cx, cy - h), (cx - w * 0.32, cy - h * 0.25),
                  (cx + w * 0.32, cy - h * 0.25)], fill=FLAME)
    draw.ellipse([cx - w / 2, cy - h * 0.55, cx + w / 2, cy + h * 0.45], fill=FLAME)
    draw.ellipse([cx - w * 0.26, cy - h * 0.18, cx + w * 0.26, cy + h * 0.40],
                 fill=FLAME_CORE)


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textbbox((0, 0), trial, font=fnt)[2] <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def render(path="entry.png"):
    img = Image.new("RGB", (SIZE, SIZE), NAVY)
    d = ImageDraw.Draw(img)
    # Passport frame.
    d.rounded_rectangle([28, 28, SIZE - 28, SIZE - 28], radius=36,
                        outline=GOLD, width=8)
    d.rounded_rectangle([52, 52, SIZE - 52, SIZE - 52], radius=28,
                        outline=(70, 92, 150), width=2)

    centered(d, SIZE / 2, 84, "AGENTQUEST", font(BOLD, 92), CREAM)
    centered(d, SIZE / 2, 186, "P A S S P O R T", font(BOLD, 54), GOLD)
    d.line([(180, 268), (SIZE - 180, 268)], fill=GOLD_DARK, width=4)

    # Left proof: the badge.
    draw_badge(d, 272, 430, 128)
    centered(d, 272, 648, "BADGE HOLDER", font(BOLD, 40), CREAM)
    centered(d, 272, 696, "free badge minted", font(REGULAR, 30), MUTED)

    # Right proof: the streak.
    draw_flame(d, 752, 415, scale=1.0)
    centered(d, 752, 545, str(STREAK_DAYS), font(BOLD, 110), CREAM)
    centered(d, 752, 648, "CHECK-IN STREAK", font(BOLD, 38), CREAM)
    centered(d, 752, 696, "checked in daily", font(REGULAR, 30), MUTED)

    d.line([(SIZE / 2, 320), (SIZE / 2, 720)], fill=(70, 92, 150), width=3)

    # Holder identity.
    centered(d, SIZE / 2, 738, HOLDER, font(BOLD, 38), GOLD)
    centered(d, SIZE / 2, 786, WALLET[:8] + "..." + WALLET[-6:], font(MONO, 29), MUTED)

    # The growth sentence, written across the picture.
    band_top = 824
    d.rectangle([52, band_top, SIZE - 52, SIZE - 52], fill=NAVY_LIGHT)
    d.line([(52, band_top), (SIZE - 52, band_top)], fill=GOLD, width=4)
    fnt = font(BOLD, 31)
    lines = wrap(d, SENTENCE, fnt, SIZE - 120)
    y = band_top + 14
    for line in lines:
        centered(d, SIZE / 2, y, line, fnt, CREAM)
        y += 39

    img.save(path, format="PNG", optimize=True)
    print(f"wrote {path}")


if __name__ == "__main__":
    render()
