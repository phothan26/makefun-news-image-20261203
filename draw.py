# draw.py — draws "THE WORLD — Thursday 3 December 2026" (1024x1024 PNG).
# Flat newspaper front page: masthead, six story panels with small drawn scenes,
# and a footer strip. Deterministic: no randomness, no timestamps, fixed fonts.
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (24, 24, 24)
NAVY = (27, 42, 74)
RULE = (120, 110, 95)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def scene_jets(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(178, 205, 228))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(52, 96, 140))
    for i in range(3):
        yy = y + h * 0.62 + i * h * 0.11
        d.arc([x + 8, yy - 6, x + w - 8, yy + 10], 180, 360, fill=(210, 228, 242), width=3)
    d.ellipse([x + w - 62, y + 8, x + w - 22, y + 48], fill=(250, 214, 120))
    for jx, jy, s in [(x + 60, y + 34, 1.0), (x + 170, y + 58, 0.75)]:
        s *= 1.0
        pts = [(jx, jy), (jx + 46 * s, jy + 8 * s), (jx + 12 * s, jy + 10 * s),
               (jx + 20 * s, jy + 20 * s), (jx + 8 * s, jy + 12 * s), (jx - 6 * s, jy + 16 * s)]
        d.polygon(pts, fill=(30, 30, 34))
        d.line([jx - 52, jy + 6, jx - 8, jy + 6], fill=(255, 255, 255), width=2)


def scene_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 196, 160))
    d.polygon([(x + w * 0.5, y + 6), (x + 26, y + 34), (x + w - 26, y + 34)], fill=(122, 60, 48))
    d.rectangle([x + 26, y + 34, x + w - 26, y + h - 8], fill=(232, 222, 200))
    for i in range(5):
        cx = x + 52 + i * (w - 104) / 4
        d.rectangle([cx - 7, y + 42, cx + 7, y + h - 16], fill=(122, 60, 48))
    bx0, by0 = x + w - 104, y + h - 34
    d.rectangle([bx0, by0, bx0 + 88, by0 + 28], fill=(27, 42, 74))
    d.text((bx0 + 44, by0 + 14), "81-25", font=font(SANS_B, 15), fill=(255, 255, 255), anchor="mm")


def scene_table(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 214, 170))
    d.ellipse([x + 8, y + h - 26, x + w - 8, y + h - 4], fill=(198, 164, 110))
    d.ellipse([x + w * 0.28, y + h * 0.42, x + w * 0.72, y + h * 0.72], fill=(122, 60, 48))
    d.ellipse([x + w * 0.32, y + h * 0.46, x + w * 0.68, y + h * 0.64], fill=(146, 74, 60))
    for cx, filled in [(0.16, True), (0.38, True), (0.62, True), (0.84, False)]:
        px = x + w * cx
        if filled:
            d.rectangle([px - 13, y + h * 0.72, px + 13, y + h - 8], fill=(27, 42, 74))
        else:
            d.rectangle([px - 13, y + h * 0.72, px + 13, y + h - 8], outline=(150, 60, 50), width=3)
            d.line([px - 18, y + h * 0.68, px + 18, y + h - 4], fill=(150, 60, 50), width=3)
            d.line([px + 18, y + h * 0.68, px - 18, y + h - 4], fill=(150, 60, 50), width=3)


def scene_bowl(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 200, 150))
    d.ellipse([x + w - 66, y + 6, x + w - 26, y + 46], fill=(250, 190, 90))
    for (x0, y0, x1, y1) in [(x + 20, y + h - 30, x + 90, y + h - 8), (x + 100, y + h - 22, x + 170, y + h - 40),
                             (x + 180, y + h - 12, x + 250, y + h - 34), (x + 260, y + h - 28, x + w - 20, y + h - 10)]:
        d.line([x0, y0, x1, y1], fill=(120, 84, 52), width=2)
    cx, cy = x + w * 0.5, y + h * 0.52
    d.pieslice([cx - 58, cy - 40, cx + 58, cy + 40], 0, 180, fill=(90, 70, 60))
    d.ellipse([cx - 58, cy - 50, cx + 58, cy - 30], outline=(120, 96, 82), width=3)
    d.ellipse([cx - 44, cy - 46, cx + 44, cy - 34], fill=(226, 200, 150))


def scene_flood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 168, 186))
    for i, xx in enumerate(range(0, w, 26)):
        d.line([x + xx, y + 6, x + xx - 10, y + 26], fill=(220, 228, 236), width=2)
    for bx, bw in [(x + 16, 120), (x + 170, 110)]:
        d.polygon([(bx, y + h * 0.52), (bx + bw / 2, y + h * 0.28), (bx + bw, y + h * 0.52)], fill=(122, 60, 48))
        d.rectangle([bx + 6, y + h * 0.52, bx + bw - 6, y + h * 0.66], fill=(232, 222, 200))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(52, 96, 140))
    for i in range(3):
        yy = y + h * 0.70 + i * h * 0.10
        d.arc([x + 8, yy - 6, x + w - 8, yy + 10], 180, 360, fill=(210, 228, 242), width=3)


def scene_fire(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 48, 52))
    for cx, r in [(x + 60, 26), (x + 120, 34), (x + 210, 28)]:
        d.ellipse([cx - r, y + 4, cx + r, y + 4 + r], fill=(120, 116, 120))
    for bx, bw in [(x + 14, 130), (x + 168, 120)]:
        d.rectangle([bx, y + h * 0.42, bx + bw, y + h - 6], fill=(90, 70, 60))
        d.rectangle([bx + 8, y + h * 0.50, bx + bw - 8, y + h * 0.62], fill=(250, 214, 120))
        for fx in (bx + 26, bx + bw / 2, bx + bw - 26):
            d.polygon([(fx - 16, y + h * 0.52), (fx, y + h * 0.18), (fx + 16, y + h * 0.52)],
                      fill=(230, 110, 40))
            d.polygon([(fx - 8, y + h * 0.52), (fx, y + h * 0.32), (fx + 8, y + h * 0.52)],
                      fill=(250, 200, 60))


PANELS = [
    ("EAST CHINA SEA", (27, 42, 74), scene_jets,
     "China flies combat patrols; Japan scrambles jets",
     "Beijing calls the flights a \u201cnecessary response\u201d to Japanese provocations. Tokyo tracked an H-6 bomber and two spy planes 150 km off its coast."),
    ("PORT MORESBY", (122, 60, 48), scene_parliament,
     "PNG votes down Bougainville independence",
     "Parliament votes 81\u201325 against ratifying the 2019 referendum, in which 97.7% backed secession. PM Marape offers 15 years of self-government instead."),
    ("ABU DHABI", (146, 100, 32), scene_table,
     "UAE quits the Sudan peace Quad",
     "Abu Dhabi leaves the four-nation group with immediate effect, saying there was no consensus on a ceasefire and a civilian-led transition for Sudan."),
    ("NEW YORK", (90, 70, 60), scene_bowl,
     "UN: famine \u201cflashing red\u201d in three nations",
     "Guterres warns 19 million face acute hunger in Sudan, over half of South Sudan is in crisis, and 1.5 million in Somalia face emergency levels."),
    ("SOUTHERN CALIFORNIA", (52, 96, 140), scene_flood,
     "Record storm floods Southern California",
     "Ventura County takes 10 inches of rain in a day; airport records fall. Three dead, a 72-year-old missing, and a state of emergency in two counties."),
    ("JAYAPURA, INDONESIA", (150, 60, 50), scene_fire,
     "Papua unrest leaves 17 dead",
     "Mobs burn homes and shops after independence-anniversary rallies. Six die in Jayapura, 11 bodies \u2014 six of them children \u2014 are found in Paniai."),
]

FOOTER = ("ALSO TODAY:  Russian strikes kill 25 in Kyiv, German embassy hit  \u00b7  Warren Buffett dies at 96  \u00b7  "
          "US Senate passes the Epstein files bill  \u00b7  Michael Caine dies at 93  \u00b7  "
          "Nobel Peace Prize chair ousted in Oslo  \u00b7  November: first month above 2\u00b0C")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 92], fill=NAVY)
    d.text((W // 2, 46), "THE WORLD", font=font(SERIF_B, 62), fill=(255, 255, 255), anchor="mm")
    d.text((W // 2, 122), "Thursday 3 December 2026  \u00b7  Six stories from one day",
           font=font(SERIF, 23), fill=INK, anchor="mm")
    d.line([24, 142, W - 24, 142], fill=RULE, width=2)

    # Panels: 2 columns x 3 rows
    mx, my, gut = 24, 156, 16
    pw = (W - 2 * mx - gut) // 2
    ph = 248
    for i, (loc, colour, scene, headline, body) in enumerate(PANELS):
        col, row = i % 2, i // 2
        x = mx + col * (pw + gut)
        y = my + row * (ph + 14)
        d.rectangle([x, y, x + pw, y + ph], fill=(255, 255, 255), outline=(150, 140, 125), width=2)
        d.rectangle([x, y, x + pw, y + 30], fill=colour)
        d.text((x + 12, y + 15), loc, font=font(SANS_B, 18), fill=(255, 255, 255), anchor="lm")
        scene(d, x + 2, y + 32, pw - 4, 84)
        d.line([x + 2, y + 116, x + pw - 2, y + 116], fill=(150, 140, 125), width=1)
        ty = y + 126
        for line in wrap(d, headline, font(SERIF_B, 23), pw - 24)[:2]:
            d.text((x + 12, ty), line, font=font(SERIF_B, 23), fill=INK)
            ty += 28
        for line in wrap(d, body, font(SANS, 16), pw - 24)[:3]:
            d.text((x + 12, ty), line, font=font(SANS, 16), fill=(52, 52, 52))
            ty += 21

    # Footer
    fy = my + 3 * ph + 2 * 14 + 8
    d.line([24, fy, W - 24, fy], fill=RULE, width=2)
    ty = fy + 10
    for line in wrap(d, FOOTER, font(SANS_B, 15), W - 48):
        d.text((24, ty), line, font=font(SANS_B, 15), fill=INK)
        ty += 21
    d.text((W - 24, H - 14), "make.fun  \u00b7  news-image-20261203", font=font(SANS, 13),
           fill=(110, 100, 88), anchor="rb")

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
