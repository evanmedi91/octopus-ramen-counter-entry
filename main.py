#!/usr/bin/env python3
# Eight Arms, No Waiting: an octopus chef runs a ramen counter solo.
# Rebuilt entry program; draws one wordless 1024x1024 picture with PIL.
import math
import os
from pathlib import Path

from PIL import Image, ImageDraw

SIZE = 1024
WALL = (250, 226, 188)
WALL_DARK = (238, 196, 140)
COUNTER = (146, 92, 58)
COUNTER_TOP = (196, 138, 88)
OCTO = (232, 116, 92)
OCTO_DARK = (198, 84, 66)
CREAM = (255, 244, 220)
BROTH = (244, 178, 92)
NOODLE = (252, 222, 150)
GREEN = (96, 168, 92)
STEAM = (255, 255, 255)


def ellipse(draw, box, fill=None, outline=None, width=1):
    draw.ellipse(box, fill=fill, outline=outline, width=width)


def steam_curls(draw, cx, base_y, height=120):
    for offset in (-46, 0, 46):
        points = []
        for step in range(25):
            t = step / 24
            x = cx + offset + 18 * math.sin(t * math.pi * 2.2 + offset)
            y = base_y - t * height
            points.append((x, y))
        draw.line(points, fill=STEAM, width=11)


def ramen_bowl(draw, cx, cy, scale=1.0):
    w = 190 * scale
    h = 92 * scale
    steam_curls(draw, cx, cy - h * 0.55, int(105 * scale))
    draw.pieslice([cx - w / 2, cy - h, cx + w / 2, cy + h * 0.9],
                  start=0, end=180, fill=(64, 92, 140))
    ellipse(draw, [cx - w / 2, cy - h * 0.62, cx + w / 2, cy + h * 0.05],
            BROTH)
    for i in range(6):
        yy = cy - h * 0.48 + i * 7 * scale
        pts = [(cx - w * 0.38 + j * w * 0.76 / 20,
                yy + 5 * math.sin(j * 1.4 + i)) for j in range(21)]
        draw.line(pts, fill=NOODLE, width=max(3, int(5 * scale)))
    ellipse(draw, [cx - 52 * scale, cy - h * 0.62, cx - 8 * scale,
                   cy - h * 0.2], (255, 250, 235))
    ellipse(draw, [cx - 40 * scale, cy - h * 0.52, cx - 20 * scale,
                   cy - h * 0.3], (250, 170, 60))
    for gx in (-70, 30, 62):
        ellipse(draw, [cx + gx * scale - 11, cy - h * 0.5,
                       cx + gx * scale + 11, cy - h * 0.5 + 15], GREEN)


def tentacle(draw, points, width=34):
    draw.line(points, fill=OCTO, width=width, joint="curve")
    tip = points[-1]
    ellipse(draw, [tip[0] - width / 2, tip[1] - width / 2,
                   tip[0] + width / 2, tip[1] + width / 2], OCTO)
    for (x, y) in points[1:-1:2]:
        ellipse(draw, [x - 8, y - 8, x + 8, y + 8], CREAM)


def draw_scene():
    img = Image.new("RGB", (SIZE, SIZE), WALL)
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(0, 700, 4):
        shade = tuple(int(WALL[i] + (WALL_DARK[i] - WALL[i]) * y / 700)
                      for i in range(3))
        d.line([(0, y), (SIZE, y)], fill=shade, width=4)
    # hanging lanterns, no words anywhere
    for lx in (150, 512, 874):
        d.line([(lx, 0), (lx, 92)], fill=(90, 60, 40), width=6)
        ellipse(d, [lx - 62, 92, lx + 62, 212], (226, 84, 64))
        ellipse(d, [lx - 62, 132, lx + 62, 172], (244, 120, 84))
        d.rectangle([lx - 26, 82, lx + 26, 98], fill=(90, 60, 40))
        d.rectangle([lx - 26, 204, lx + 26, 220], fill=(90, 60, 40))
    # back shelf with jars
    d.rectangle([70, 330, 954, 356], fill=COUNTER)
    for jx, col in [(120, GREEN), (205, (226, 84, 64)), (790, BROTH),
                    (875, (64, 92, 140))]:
        d.rounded_rectangle([jx, 262, jx + 62, 330], 12, fill=col)
        d.rectangle([jx + 8, 248, jx + 54, 264], fill=(90, 60, 40))
    # counter
    d.rectangle([0, 700, SIZE, SIZE], fill=COUNTER)
    d.rectangle([0, 676, SIZE, 724], fill=COUNTER_TOP)
    for x in range(40, SIZE, 128):
        d.line([(x, 730), (x, SIZE)], fill=(120, 72, 44), width=5)
    # eight busy arms first, body over their roots
    cx, cy = 512, 470
    tentacle(d, [(cx - 120, cy + 90), (330, 560), (238, 640), (210, 700)])
    tentacle(d, [(cx - 140, cy + 40), (300, 470), (215, 520), (180, 600)])
    tentacle(d, [(cx - 130, cy - 10), (320, 380), (250, 330), (205, 360)])
    tentacle(d, [(cx - 90, cy - 70), (380, 300), (330, 250), (285, 275)])
    tentacle(d, [(cx + 120, cy + 90), (694, 560), (786, 640), (814, 700)])
    tentacle(d, [(cx + 140, cy + 40), (724, 470), (809, 520), (844, 600)])
    tentacle(d, [(cx + 130, cy - 10), (704, 380), (774, 330), (819, 360)])
    tentacle(d, [(cx + 90, cy - 70), (644, 300), (694, 250), (739, 275)])
    # head and body
    ellipse(d, [cx - 165, cy - 205, cx + 165, cy + 165], OCTO)
    ellipse(d, [cx - 165, cy + 60, cx + 165, cy + 190], OCTO)
    for sx, sy, sr in [(-95, -130, 20), (70, -160, 15), (110, -80, 12),
                       (-120, -40, 13)]:
        ellipse(d, [cx + sx - sr, cy + sy - sr, cx + sx + sr, cy + sy + sr],
                OCTO_DARK)
    # headband with a plain knot
    d.rectangle([cx - 168, cy - 150, cx + 168, cy - 96], fill=CREAM)
    d.rectangle([cx - 168, cy - 150, cx + 168, cy - 134], fill=(226, 84, 64))
    d.polygon([(cx + 150, cy - 140), (cx + 225, cy - 185),
               (cx + 205, cy - 105)], fill=CREAM)
    # focused face
    for ex in (-62, 62):
        ellipse(d, [cx + ex - 34, cy - 62, cx + ex + 34, cy + 6],
                (255, 255, 255))
        ellipse(d, [cx + ex - 15, cy - 40, cx + ex + 15, cy - 10],
                (40, 32, 32))
        ellipse(d, [cx + ex - 6, cy - 36, cx + ex + 4, cy - 26],
                (255, 255, 255))
        d.line([(cx + ex - 40, cy - 82), (cx + ex + 34, cy - 66)],
               fill=(90, 48, 40), width=11)
    ellipse(d, [cx - 118, cy + 18, cx - 66, cy + 52], (246, 150, 130))
    ellipse(d, [cx + 66, cy + 18, cx + 118, cy + 52], (246, 150, 130))
    d.arc([cx - 42, cy + 6, cx + 42, cy + 66], start=15, end=165,
          fill=(90, 48, 40), width=9)
    # apron
    d.polygon([(cx - 105, cy + 105), (cx + 105, cy + 105),
               (cx + 135, cy + 235), (cx - 135, cy + 235)], fill=CREAM)
    d.line([(cx - 105, cy + 105), (cx - 60, cy + 55)], fill=CREAM, width=16)
    d.line([(cx + 105, cy + 105), (cx + 60, cy + 55)], fill=CREAM, width=16)
    # bowls on the counter, chopsticks in two upper arms
    ramen_bowl(d, 215, 790, 1.05)
    ramen_bowl(d, 512, 822, 1.25)
    ramen_bowl(d, 809, 790, 1.05)
    for (hx, hy, tx, ty) in [(205, 360, 150, 700), (819, 360, 874, 700)]:
        d.line([(hx, hy), (tx, ty)], fill=(120, 72, 44), width=9)
        d.line([(hx + 22, hy + 6), (tx + 26, ty)], fill=(146, 92, 58),
               width=9)
    # ladle and strainer in the middle arms
    d.line([(180, 600), (150, 730)], fill=(110, 110, 118), width=10)
    ellipse(d, [112, 724, 188, 786], (170, 174, 184))
    d.line([(844, 600), (880, 726)], fill=(110, 110, 118), width=10)
    ellipse(d, [842, 720, 922, 792], outline=(150, 154, 164), width=9)
    return img


def main():
    out_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    draw_scene().save(out_dir / "entry.png", format="PNG")


if __name__ == "__main__":
    main()
