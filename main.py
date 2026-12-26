#!/usr/bin/env python3
"""Eight Arms, No Waiting - a focused octopus chef running a ramen counter,
drawn procedurally with PIL. Writes /output/entry.png (or
$MAKEFUN_OUTPUT_DIR/entry.png), 1024x1024, family-friendly, no text."""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
random.seed(9180)
img = Image.new("RGB", (W, H), (66, 34, 30))
d = ImageDraw.Draw(img, "RGBA")

# warm kitchen wall and hanging lamps
for y in range(0, 700):
    t = y / 700
    d.line([(0, y), (W, y)], fill=(int(112 - 34 * t), int(52 - 14 * t), int(40 - 8 * t)))
for lx in (180, 512, 844):
    d.line([(lx, 0), (lx, 92)], fill=(40, 26, 22), width=7)
    d.polygon([(lx - 74, 150), (lx + 74, 150), (lx + 34, 92), (lx - 34, 92)], fill=(196, 58, 48))
    d.ellipse([lx - 34, 138, lx + 34, 196], fill=(255, 214, 130))
    d.ellipse([lx - 120, 120, lx + 120, 330], fill=(255, 190, 100, 42))
# shelves with jars and bowls
for sy in (262, 372):
    d.rectangle([56, sy, 968, sy + 16], fill=(92, 52, 34))
for i, jx in enumerate(range(96, 950, 104)):
    col = [(214, 120, 62), (96, 150, 110), (220, 180, 90), (150, 84, 96)][i % 4]
    d.rounded_rectangle([jx, 196, jx + 58, 262], 12, fill=col)
    d.rectangle([jx + 8, 184, jx + 50, 200], fill=(70, 44, 30))
for i, bx in enumerate(range(110, 940, 118)):
    col = [(238, 232, 220), (90, 130, 170), (214, 90, 70)][i % 3]
    d.pieslice([bx, 318, bx + 82, 384], 0, 180, fill=col)
    d.ellipse([bx, 318, bx + 82, 340], fill=(250, 246, 236))

# counter
d.rectangle([0, 742, W, H], fill=(122, 70, 42))
d.rectangle([0, 722, W, 758], fill=(168, 104, 60))
for x in range(0, W, 128):
    d.line([(x, 758), (x - 24, H)], fill=(96, 54, 32), width=5)

OCTO = (232, 106, 92)
OCTO_D = (198, 78, 70)
CREAM = (255, 224, 196)


def tentacle(points, width=44):
    d.line(points, fill=OCTO, width=width, joint="curve")
    for (x, y) in points[1:]:
        d.ellipse([x - width // 2, y - width // 2, x + width // 2, y + width // 2], fill=OCTO)
    # suckers along the arm
    for (x, y) in points:
        d.ellipse([x - 10, y - 6, x + 10, y + 14], fill=CREAM)


def bowl(cx, cy, scale=1.0, broth=(238, 166, 74)):
    s = scale
    d.chord([cx - 105 * s, cy - 92 * s, cx + 105 * s, cy + 72 * s], 0, 180, fill=(52, 78, 118))
    d.rectangle([cx - 105 * s, cy - 14 * s, cx + 105 * s, cy + 2 * s], fill=(52, 78, 118))
    d.ellipse([cx - 105 * s, cy - 42 * s, cx + 105 * s, cy + 6 * s], fill=(238, 242, 246))
    d.ellipse([cx - 92 * s, cy - 36 * s, cx + 92 * s, cy], fill=broth)
    # noodle swirls
    for i in range(5):
        nx = cx - 58 * s + i * 28 * s
        d.arc([nx, cy - 34 * s, nx + 42 * s, cy - 4 * s], 180, 360, fill=(250, 220, 150), width=max(3, int(6 * s)))
    # egg half and greens
    d.ellipse([cx + 34 * s, cy - 34 * s, cx + 76 * s, cy - 6 * s], fill=(252, 248, 236))
    d.ellipse([cx + 48 * s, cy - 28 * s, cx + 64 * s, cy - 12 * s], fill=(246, 164, 52))
    for gx in (-70, -46, 6):
        d.ellipse([cx + gx * s, cy - 30 * s, cx + (gx + 20) * s, cy - 14 * s], fill=(92, 166, 92))
    # steam curls
    for sx in (-48, 0, 48):
        pts = [(cx + sx * s + 14 * math.sin(t / 9), cy - 52 * s - t) for t in range(0, 74, 8)]
        d.line(pts, fill=(255, 250, 240, 190), width=max(3, int(7 * s)))


# eight busy arms first (behind body where they reach out)
tentacle([(430, 610), (330, 660), (238, 700), (196, 742)])          # to left bowl
tentacle([(596, 610), (700, 656), (792, 700), (832, 742)])          # to right bowl
tentacle([(420, 560), (300, 540), (206, 560), (150, 606)])          # ladle arm
tentacle([(606, 560), (724, 536), (820, 552), (884, 600)])          # chopstick arm
tentacle([(452, 668), (420, 742), (436, 812)])                      # front left
tentacle([(574, 668), (606, 742), (590, 812)])                      # front right
tentacle([(400, 640), (292, 724), (252, 806), (286, 856)])          # wiping arm
tentacle([(626, 640), (738, 722), (780, 802), (742, 856)])          # serving arm

# body / head
d.ellipse([372, 330, 654, 700], fill=OCTO)
d.ellipse([404, 356, 622, 690], fill=(240, 122, 104))
for (sx, sy, r) in [(440, 470, 20), (590, 452, 16), (520, 404, 13), (462, 610, 15), (576, 616, 18)]:
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(248, 158, 132))
# chef headband (hachimaki) with knot
d.rectangle([378, 398, 648, 452], fill=(248, 246, 240))
d.rectangle([378, 438, 648, 452], fill=(206, 58, 52))
d.polygon([(648, 404), (716, 376), (700, 428), (648, 438)], fill=(248, 246, 240))
d.polygon([(648, 438), (708, 452), (678, 492), (648, 462)], fill=(238, 234, 226))
d.ellipse([486, 406, 540, 448], fill=(206, 58, 52))  # plain red disc, no lettering
# focused face: determined brows, eyes glancing at both bowls
for ex in (452, 546):
    d.ellipse([ex, 492, ex + 54, 552], fill=(255, 255, 255))
    d.ellipse([ex + 16, 510, ex + 42, 540], fill=(38, 30, 34))
    d.ellipse([ex + 24, 514, ex + 34, 526], fill=(255, 255, 255))
d.line([(446, 484), (510, 500)], fill=(120, 44, 40), width=11)
d.line([(606, 484), (544, 500)], fill=(120, 44, 40), width=11)
d.arc([484, 566, 548, 618], 15, 165, fill=(120, 44, 40), width=9)  # small set mouth
for bx in (424, 574):
    d.ellipse([bx, 556, bx + 44, 584], fill=(248, 150, 128))

# tools in the outer arms: ladle (left), chopsticks lifting noodles (right)
d.line([(150, 606), (104, 520)], fill=(150, 110, 70), width=12)
d.ellipse([66, 466, 142, 528], fill=(190, 196, 204))
d.ellipse([78, 476, 130, 518], fill=(238, 166, 74))
d.line([(884, 600), (946, 500)], fill=(120, 80, 48), width=9)
d.line([(868, 612), (918, 506)], fill=(120, 80, 48), width=9)
for i in range(6):
    x = 920 + i * 5
    d.line([(x, 506), (x - 8, 592 + (i % 3) * 16)], fill=(250, 220, 150), width=6)
# cloth in wiping arm, tray in serving arm
d.polygon([(252, 820), (322, 806), (336, 872), (268, 888)], fill=(240, 240, 234))
d.ellipse([652, 824, 838, 864], fill=(170, 178, 188))
bowl(745, 826, 0.52)

# bowls on the counter, one centre-front being finished
bowl(196, 770, 1.0)
bowl(832, 770, 1.0, broth=(222, 128, 66))
bowl(512, 826, 1.18)
# garnish sprinkled mid-air from a front arm
for _ in range(26):
    gx = random.randint(430, 600)
    gy = random.randint(700, 790)
    d.ellipse([gx, gy, gx + 12, gy + 8], fill=(104, 184, 96))
# ticket rail with blank tickets (no writing)
d.rectangle([300, 150, 724, 160], fill=(60, 40, 32))
for tx in range(322, 700, 76):
    d.rectangle([tx, 160, tx + 56, 232], fill=(250, 244, 228))
    d.line([(tx + 10, 186), (tx + 46, 186)], fill=(190, 170, 140), width=5)
    d.line([(tx + 10, 204), (tx + 38, 204)], fill=(190, 170, 140), width=5)

# soft vignette
vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-220, -220, W + 220, H + 220], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(140))
img = Image.composite(img, Image.new("RGB", (W, H), (38, 18, 16)), vig)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "entry.png")
img.save(out, "PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
