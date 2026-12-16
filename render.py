#!/usr/bin/env python3
"""Sofa Fluff Denial: proud retriever, exploded cushion, zero remorse.

Original cartoon drawn in code with PIL at 2x, downscaled to 1024x1024,
written beside this file as entry.png. Caption-free by design: the joke
is the pose -- chin up, eyes half closed in smug innocence, one paw
resting possessively on a torn cushion chunk, fluff halo behind the
head and one tuft stuck on top of it. main.py (stdlib only) copies the
bundled PNG to /output/entry.png for the grader.
"""
import math
import os
import random

from PIL import Image, ImageDraw

S = 2
W = H = 1024 * S
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

INK = (46, 38, 34)
WALL = (196, 214, 188)      # sage
WALL_D = (172, 194, 166)
FLOOR = (178, 128, 84)
FLOOR_D = (150, 104, 64)
RUG = (84, 110, 140)
RUG_L = (110, 138, 168)
SOFA = (196, 96, 64)        # rust
SOFA_D = (164, 74, 48)
SOFA_L = (220, 122, 84)
GOLD = (246, 198, 110)
GOLD_D = (222, 158, 74)
GOLD_DD = (196, 132, 56)
CREAM = (254, 234, 196)
FLUFF = (255, 253, 248)
FLUFF_SH = (214, 220, 226)

img = Image.new("RGB", (W, H), WALL)
d = ImageDraw.Draw(img, "RGBA")
rng = random.Random(16)


def sc(*vals):
    return [v * S for v in vals]


def ellipse(box, fill, outline=None, width=1):
    d.ellipse(sc(*box), fill=fill, outline=outline, width=width * S)


def rrect(box, r, fill, outline=None, width=1):
    d.rounded_rectangle(sc(*box), radius=r * S, fill=fill, outline=outline, width=width * S)


def line(pts, fill, width=4):
    d.line([tuple(sc(x, y)) for x, y in pts], fill=fill, width=width * S, joint="curve")


def poly(pts, fill, outline=None, width=1):
    d.polygon([tuple(sc(x, y)) for x, y in pts], fill=fill, outline=outline, width=width * S)


def fluff_cloud(cx, cy, r, seed=0):
    r2 = random.Random(seed)
    blobs = [(cx, cy, r)]
    for i in range(8):
        a = i / 8 * math.tau + r2.uniform(-0.25, 0.25)
        blobs.append((cx + math.cos(a) * r * 0.66, cy + math.sin(a) * r * 0.46,
                      r * r2.uniform(0.4, 0.58)))
    for x, y, rr in blobs:
        ellipse([x - rr, y - rr * 0.8, x + rr, y + rr * 0.8], FLUFF_SH)
    for x, y, rr in blobs:
        ellipse([x - rr, y - rr * 0.8 - 4, x + rr, y + rr * 0.8 - 4], FLUFF)


# ---------- room ----------
d.rectangle(sc(0, 716, 1024, 1024), fill=FLOOR)
for y in (760, 828, 904, 976):
    line([(0, y), (1024, y)], FLOOR_D, 3)
for x in range(64, 1024, 170):
    line([(x, 716), (x - 44, 1024)], FLOOR_D, 3)
# window light from the left
poly([(70, 60), (300, 60), (300, 380), (70, 380)], (240, 248, 232), INK, 6)
line([(185, 60), (185, 380)], INK, 5)
line([(70, 220), (300, 220)], INK, 5)
ellipse([104, 92, 168, 156], (255, 214, 84))
poly([(70, 380), (300, 380), (300, 330), (220, 288), (150, 336), (70, 300)], (150, 190, 150))
poly([(300, 120), (760, 716), (420, 716), (300, 380)], (255, 250, 210, 46))
# crooked frame, right wall (collateral damage)
poly([(742, 104), (940, 140), (916, 316), (720, 282)], (255, 252, 240), INK, 6)
poly([(768, 132), (912, 160), (894, 288), (750, 260)], (244, 214, 170))
ellipse([788, 178, 822, 248], GOLD_D, INK, 4)          # portrait of the culprit
ellipse([844, 178, 878, 248], GOLD_D, INK, 4)
ellipse([800, 176, 866, 242], GOLD, INK, 4)
ellipse([816, 196, 830, 212], INK)
ellipse([838, 196, 852, 212], INK)
ellipse([824, 216, 846, 234], (52, 40, 38))
ellipse([84, 856, 940, 1008], RUG, INK, 4)
ellipse([168, 882, 856, 984], RUG_L)

# ---------- sofa ----------
ellipse([104, 796, 920, 896], (0, 0, 0, 56))
rrect([132, 404, 892, 692], 48, SOFA_D, INK, 6)
rrect([170, 432, 500, 632], 36, SOFA, INK, 5)
rrect([524, 432, 854, 632], 36, SOFA_L, INK, 5)
for cx in (335, 689):                                # cushion buttons
    ellipse([cx - 12, 520, cx + 12, 544], SOFA_D, INK, 3)
rrect([92, 548, 252, 824], 54, SOFA, INK, 6)
rrect([772, 548, 932, 824], 54, SOFA, INK, 6)
rrect([218, 632, 806, 836], 38, SOFA_D, INK, 6)
# the exploded seat cushion: two torn halves flanking the dog
poly([(252, 692), (386, 656), (448, 706), (420, 792), (300, 816), (244, 752)],
     (250, 222, 176), INK, 5)
poly([(252, 692), (340, 716), (300, 816), (244, 752)], SOFA_L, INK, 4)
poly([(772, 692), (638, 656), (576, 706), (604, 792), (724, 816), (780, 752)],
     (250, 222, 176), INK, 5)
poly([(772, 692), (684, 716), (724, 816), (780, 752)], SOFA, INK, 4)
for x, y in [(386, 700), (638, 700), (420, 752), (604, 752)]:
    line([(x - 16, y - 8), (x + 16, y + 8)], INK, 3)
    line([(x - 16, y + 8), (x + 16, y - 8)], INK, 3)

# fluff burst: halo behind the head, eruption at the seat
for cx, cy, r, seed in [(512, 306, 104, 21), (330, 430, 92, 22), (694, 430, 92, 23),
                        (512, 668, 128, 24), (292, 648, 84, 25), (732, 648, 84, 26),
                        (196, 736, 62, 27), (828, 736, 62, 28)]:
    fluff_cloud(cx, cy, r, seed)

# torn cushion halves redrawn in front of the fluff so the damage reads
poly([(238, 706), (392, 664), (452, 722), (424, 812), (288, 836), (230, 768)],
     (250, 222, 176), INK, 5)
poly([(238, 706), (332, 732), (288, 836), (230, 768)], SOFA_L, INK, 4)
poly([(786, 706), (632, 664), (572, 722), (600, 812), (736, 836), (794, 768)],
     (250, 222, 176), INK, 5)
poly([(786, 706), (692, 732), (736, 836), (794, 768)], SOFA, INK, 4)
for x, y in [(392, 712), (632, 712), (424, 764), (600, 764)]:
    line([(x - 16, y - 8), (x + 16, y + 8)], INK, 3)
    line([(x - 16, y + 8), (x + 16, y - 8)], INK, 3)
fluff_cloud(330, 700, 40, 43)
fluff_cloud(694, 700, 40, 44)

# ---------- the dog: sitting proudly, denying everything ----------
line([(612, 798), (726, 836), (806, 800)], GOLD_DD, 46)   # tail
line([(612, 798), (726, 836), (806, 800)], GOLD, 32)
fluff_cloud(800, 794, 34, 29)
ellipse([344, 540, 680, 862], GOLD, INK, 6)               # body
ellipse([316, 724, 462, 868], GOLD_D, INK, 5)             # haunches
ellipse([562, 724, 708, 868], GOLD_D, INK, 5)
ellipse([408, 536, 616, 856], CREAM)                      # chest, puffed out
for i in range(4):
    y = 648 + i * 42
    line([(458, y), (512, y + 20), (566, y)], (240, 212, 168), 5)
rrect([392, 712, 460, 852], 30, GOLD, INK, 5)             # front legs
rrect([564, 712, 632, 852], 30, GOLD, INK, 5)
ellipse([376, 822, 476, 876], CREAM, INK, 5)              # paws
ellipse([548, 822, 648, 876], CREAM, INK, 5)
for x in (410, 440, 584, 614):
    line([(x, 836), (x, 862)], INK, 4)
# ears, swept back like a lion's mane of innocence
ellipse([338, 318, 462, 606], GOLD_D, INK, 6)
ellipse([562, 318, 686, 606], GOLD_D, INK, 6)
ellipse([368, 360, 436, 560], GOLD_DD)
ellipse([588, 360, 656, 560], GOLD_DD)
# head held high
ellipse([380, 282, 644, 552], GOLD, INK, 6)
ellipse([432, 282, 592, 404], (248, 192, 106))
# muzzle, chin up
ellipse([436, 430, 588, 546], CREAM, INK, 5)
ellipse([476, 440, 548, 490], (52, 40, 38))
ellipse([492, 446, 518, 464], (128, 110, 104))
line([(512, 490), (512, 510)], INK, 5)
d.arc(sc(470, 484, 554, 544), start=20, end=160, fill=INK, width=5 * S)  # smug smile
ellipse([556, 512, 592, 548], (246, 170, 150, 120))       # cheek blush
# half-closed smug eyes, glancing away from the evidence
for cx in (456, 568):
    ellipse([cx - 28, 372, cx + 28, 420], (255, 255, 255), INK, 4)
    ellipse([cx - 26, 380, cx + 2, 416], (52, 40, 38))    # pupils look left, away
    ellipse([cx - 18, 386, cx - 8, 398], (255, 255, 255))
    d.pieslice(sc(cx - 31, 356, cx + 31, 418), start=180, end=360, fill=GOLD)
    line([(cx - 29, 390), (cx + 29, 390)], INK, 5)       # heavy lid line
    d.arc(sc(cx - 32, 322, cx + 32, 374), start=205, end=335, fill=GOLD_DD, width=9 * S)
# the evidence he cannot see: fluff on head and nose
fluff_cloud(512, 276, 44, 30)
fluff_cloud(512, 452, 20, 31)
fluff_cloud(404, 528, 28, 32)

# ---------- fluff everywhere ----------
for cx, cy, r, seed in [(168, 884, 58, 33), (856, 888, 62, 34), (512, 924, 68, 35),
                        (288, 940, 46, 36), (736, 944, 48, 37), (128, 632, 42, 38),
                        (896, 612, 44, 39), (236, 452, 32, 40), (788, 440, 34, 41),
                        (512, 150, 40, 42)]:
    fluff_cloud(cx, cy, r, seed)
for _ in range(52):
    x, y, r = rng.uniform(52, 972), rng.uniform(240, 780), rng.uniform(7, 18)
    if 366 < x < 658 and 268 < y < 566:
        continue
    ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], FLUFF, FLUFF_SH, 2)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save(OUT, optimize=True)
print(f"wrote {OUT}: {img.size[0]}x{img.size[1]}, {os.path.getsize(OUT) / 1024:.1f} KiB")
