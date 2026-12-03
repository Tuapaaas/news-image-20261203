#!/usr/bin/env python3
"""Render the news-image-20261203 entry: a newspaper front page summing up
the world news of Thursday 3 December 2026 in one 1024x1024 PNG.

Usage: python3 render.py [output.png]
All stories were researched from live news sources on 3 Dec 2026.
"""
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (185, 28, 28)
BLUE = (30, 64, 175)
TEAL = (13, 116, 128)
GOLD = (180, 120, 10)
GREEN = (34, 120, 60)
PURPLE = (110, 60, 160)
GREY = (90, 90, 90)
PANEL = (255, 255, 255)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def kicker_bar(draw, x, y, w, label, color):
    draw.rectangle([x, y, x + w, y + 30], fill=color)
    draw.text((x + 12, y + 5), label, font=font(BOLD, 19), fill=(255, 255, 255))


def panel(draw, x, y, w, h, kicker, color, headline, caption, icon,
          icon_w=120, icon_h=64, hl_size=26, cap_size=19):
    draw.rectangle([x, y, x + w, y + h], fill=PANEL, outline=INK, width=2)
    kicker_bar(draw, x, y, w, kicker, color)
    hx = x + 14
    hw = w - icon_w - 28
    hl_font = font(BOLD, hl_size)
    lines = wrap(draw, headline, hl_font, hw)
    ty = y + 40
    # Icon occupies the top-right corner; the caption always starts
    # below both the headline and the icon, so nothing ever overlaps.
    icon(draw, x + w - icon_w - 12, ty, icon_w, icon_h)
    yy = ty
    for line in lines:
        draw.text((hx, yy), line, font=hl_font, fill=INK)
        yy += hl_size + 4
    rule_y = max(yy, ty + icon_h) + 8
    draw.line([hx, rule_y, x + w - 14, rule_y], fill=GREY, width=1)
    cy = rule_y + 10
    cap_font = font(REG, cap_size)
    for line in wrap(draw, caption, cap_font, w - 28):
        draw.text((hx, cy), line, font=cap_font, fill=INK)
        cy += cap_size + 3


def icon_train(draw, x, y, w, h):
    draw.rectangle([x, y + 0.30 * h, x + w, y + 0.72 * h], fill=RED,
                   outline=INK, width=2)
    for i in range(3):
        wx = x + w * (0.08 + i * 0.30)
        draw.rectangle([wx, y + 0.36 * h, wx + w * 0.22, y + 0.56 * h],
                       fill=(180, 220, 240), outline=INK, width=1)
    draw.rectangle([x + 0.82 * w, y, x + 0.96 * w, y + 0.30 * h], fill=INK)
    for fx in (0.16, 0.50, 0.84):
        cx = x + fx * w
        draw.ellipse([cx - 0.07 * w, y + 0.72 * h, cx + 0.07 * w, y + 0.94 * h],
                     fill=INK)
    draw.line([x - 4, y + 0.86 * h, x + w + 4, y + 0.86 * h], fill=INK, width=3)


def icon_parliament(draw, x, y, w, h):
    cx = x + w / 2
    draw.polygon([(cx, y + 0.04 * h), (x + 0.06 * w, y + 0.38 * h),
                  (x + 0.94 * w, y + 0.38 * h)], fill=BLUE, outline=INK)
    draw.rectangle([cx - 3, y, cx + 3, y + 0.10 * h], fill=GOLD)
    draw.rectangle([x + 0.04 * w, y + 0.38 * h, x + 0.96 * w, y + 0.46 * h],
                   fill=BLUE)
    for i in range(4):
        colx = x + w * (0.08 + i * 0.22)
        draw.rectangle([colx, y + 0.46 * h, colx + w * 0.12, y + 0.86 * h],
                       fill=BLUE, outline=INK, width=1)
    draw.rectangle([x, y + 0.86 * h, x + w, y + 0.96 * h], fill=BLUE)


def icon_oil(draw, x, y, w, h):
    draw.rectangle([x + 0.10 * w, y + 0.30 * h, x + 0.66 * w, y + 0.96 * h],
                   fill=INK)
    draw.rectangle([x + 0.10 * w, y + 0.30 * h, x + 0.66 * w, y + 0.42 * h],
                   fill=GOLD)
    fs = max(14, int(w * 0.26))
    d = draw
    d.text((x + 0.14 * w, y + 0.52 * h), "$96", font=font(BOLD, fs),
           fill=(255, 255, 255))
    ax = x + 0.82 * w
    d.line([ax, y + 0.92 * h, ax, y + 0.16 * h], fill=RED, width=4)
    d.polygon([(ax, y + 0.04 * h), (ax - 0.12 * w, y + 0.26 * h),
               (ax + 0.12 * w, y + 0.26 * h)], fill=RED)


def icon_cricket(draw, x, y, w, h):
    draw.rectangle([x + 0.28 * w, y + 0.06 * h, x + 0.44 * w, y + 0.70 * h],
                   fill=(210, 180, 120), outline=INK, width=2)
    draw.rectangle([x + 0.24 * w, y + 0.70 * h, x + 0.48 * w, y + 0.94 * h],
                   fill=(210, 180, 120), outline=INK, width=2)
    bx, by = x + 0.78 * w, y + 0.22 * h
    r = 0.16 * w
    draw.ellipse([bx - r, by - r, bx + r, by + r], fill=RED, outline=INK)
    draw.arc([bx - r * 0.7, by - r * 0.7, bx + r * 0.7, by + r * 0.7],
             0, 360, fill=(255, 255, 255), width=2)


def icon_speech(draw, x, y, w, h):
    draw.rounded_rectangle([x + 0.04 * w, y + 0.06 * h, x + 0.96 * w,
                            y + 0.72 * h], radius=12, fill=(255, 255, 255),
                           outline=PURPLE, width=3)
    draw.polygon([(x + 0.20 * w, y + 0.72 * h), (x + 0.40 * w, y + 0.72 * h),
                  (x + 0.20 * w, y + 0.94 * h)], fill=(255, 255, 255),
                 outline=PURPLE)
    fs = max(16, int(h * 0.52))
    draw.text((x + 0.16 * w, y + 0.16 * h), "AI", font=font(BOLD, fs),
              fill=PURPLE)


def icon_bus(draw, x, y, w, h):
    draw.rounded_rectangle([x + 0.03 * w, y + 0.16 * h, x + 0.97 * w,
                            y + 0.74 * h], radius=10, fill=TEAL, outline=INK,
                           width=2)
    for i in range(4):
        wx = x + w * (0.10 + i * 0.22)
        draw.rectangle([wx, y + 0.26 * h, wx + w * 0.15, y + 0.50 * h],
                       fill=(180, 220, 240), outline=INK, width=1)
    for fx in (0.22, 0.78):
        cx = x + fx * w
        draw.ellipse([cx - 0.09 * w, y + 0.74 * h, cx + 0.09 * w, y + 0.96 * h],
                     fill=INK)


ICONS = {
    "train": icon_train,
    "parliament": icon_parliament,
    "oil": icon_oil,
    "cricket": icon_cricket,
    "speech": icon_speech,
    "bus": icon_bus,
}


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.line([24, 24, 1000, 24], fill=INK, width=3)
    d.text((512, 34), "THE WORLD IN ONE DAY",
           font=font(BOLD, 26), fill=RED, anchor="mt")
    d.text((512, 68), "3 DECEMBER 2026",
           font=font(BOLD, 64), fill=INK, anchor="mt")
    d.text((512, 140), "THURSDAY  \u2022  SIX STORIES FROM AROUND THE GLOBE",
           font=font(REG, 20), fill=GREY, anchor="mt")
    d.line([24, 168, 1000, 168], fill=INK, width=3)

    # ---- lead story: Kim wraps up China visit ----
    panel(d, 24, 184, 976, 208, "LEAD  \u2022  ASIA", RED,
          "Kim wraps up historic China visit",
          "First state visit by a North Korean leader in 44 years ends; "
          "Kim heads home after talks with Xi in Beijing.",
          ICONS["train"], icon_w=220, icon_h=64, hl_size=30, cap_size=20)

    # ---- row of three ----
    rw, rh, ry = 314, 252, 408
    panel(d, 24, ry, rw, rh, "INDIA", BLUE,
          "India votes on seat redraw",
          "Rajya Sabha votes on the Delimitation Bills; the Lok Sabha "
          "would grow, with 33% of seats for women.",
          ICONS["parliament"], icon_w=92, icon_h=62, hl_size=24, cap_size=18)
    panel(d, 355, ry, rw, rh, "MARKETS", GOLD,
          "Brent crude tops $96 a barrel",
          "Oil climbs on fears of shipping disruption in the Strait of "
          "Hormuz; Sensex falls 852 points.",
          ICONS["oil"], icon_w=92, icon_h=62, hl_size=24, cap_size=18)
    panel(d, 686, ry, rw, rh, "SPORT", GREEN,
          "India\u2013NZ Test ends in a draw",
          "Rain-hit second Test drawn; the two-match series finishes "
          "0\u20130. KL Rahul is Player of the Series.",
          ICONS["cricket"], icon_w=92, icon_h=62, hl_size=24, cap_size=18)

    # ---- row of two ----
    rw2, rh2, ry2 = 480, 224, 676
    panel(d, 24, ry2, rw2, rh2, "LANGUAGE", PURPLE,
          "\u2018Slopaganda\u2019 is Word of 2026",
          "Oxford names \u2018slopaganda\u2019 its Word of the Year as "
          "AI-made propaganda floods the internet.",
          ICONS["speech"], icon_w=120, icon_h=64)
    panel(d, 520, ry2, rw2, rh2, "DISASTER", TEAL,
          "Bus crash kills at least 24 in Myanmar",
          "Students and staff among the dead in a road crash "
          "reported on Thursday.",
          ICONS["bus"], icon_w=120, icon_h=64)

    # ---- footer ----
    d.line([24, 920, 1000, 920], fill=INK, width=3)
    d.text((512, 934), "THE WORLD IN ONE DAY",
           font=font(BOLD, 30), fill=INK, anchor="mt")
    d.text((512, 972), "THURSDAY 3 DECEMBER 2026  \u2022  NEWS FROM EVERY TIME ZONE",
           font=font(REG, 19), fill=GREY, anchor="mt")

    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {W}x{H}")


if __name__ == "__main__":
    main()
