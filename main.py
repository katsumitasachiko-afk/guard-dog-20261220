#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
World's Worst Guard Dog: The Snack Heist
make.fun bounty u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a

Pure Python 3 standard library. Renders one wordless flat-cartoon image:

  A hugely dopey golden guard dog wearing a burglar eye-mask tiptoes across
  the kitchen like a proud waiter, carrying the ENTIRE pulled-out counter
  drawer as a serving tray heaped with snacks, paws gripping under its
  bottom edges. A tiny raccoon rides on top of the heap, cheeks bulging,
  stuffing a cookie, one paw raised in triumph, striped tail curling up.
  Behind them: the empty drawer-shaped gap in the counter and a tipped-over
  empty cookie jar. No text, captions, labels or lettering anywhere.

The scene, the gate and the judge brief are in RESEARCH.md.

Output: $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
Deterministic, offline, stdlib only (no PIL). 1024x1024 PNG, well under 1 MiB.
"""

import math
import os
import struct
import zlib

# ----------------------------------------------------------------------------
# canvas
# ----------------------------------------------------------------------------
SS = 2                    # supersample factor: render 2048, box-downsample to 1024
W = H = 1024
SW = SH = W * SS

buf = bytearray(SW * SH * 3)

# ----------------------------------------------------------------------------
# palette (flat bold cartoon, high contrast)
# ----------------------------------------------------------------------------
DARK    = (56, 40, 22)     # warm near-black outlines
WALL    = (247, 236, 205)
FLOOR   = (222, 148, 98)   # warm clay floor
SKIRT   = (186, 116, 74)
CAB     = (64, 143, 141)   # teal cabinets
CAB2    = (49, 114, 112)
SLAB    = (242, 237, 226)
SLAB2   = (219, 212, 199)
GAP     = (56, 36, 20)     # empty drawer opening
GAP2    = (99, 66, 38)
WOOD    = (198, 130, 64)   # drawer
WOOD2   = (172, 108, 52)
INWR    = (92, 60, 33)     # drawer interior
HEAP    = (233, 199, 140)  # snack mound base
DOG     = (243, 186, 78)
DOG2    = (252, 229, 176)
EAR     = (216, 150, 48)
TONGUE  = (243, 114, 139)
COLLAR  = (227, 76, 60)
TAG     = (248, 199, 78)
MASK    = (39, 34, 30)
EYEWH   = (255, 252, 244)
MOUTH   = (74, 40, 30)
RAC1    = (155, 163, 174)  # raccoon gray
RAC2    = (203, 209, 216)  # raccoon light
RAC3    = (60, 65, 73)     # raccoon dark
COOKIE  = (226, 178, 112)
CHIP    = (92, 59, 35)
DOUGH   = (227, 159, 97)
FROST   = (241, 161, 181)
CHEESE  = (248, 202, 73)
CHEESE2 = (228, 175, 47)
CUPW    = (227, 105, 139)
CUPF    = (253, 246, 236)
CHERRY  = (217, 68, 76)
BANANA  = (248, 210, 85)
SAUS    = (182, 84, 61)
JAR     = (215, 89, 71)
JAR2    = (181, 71, 56)
CRUMB   = (146, 96, 52)

_cb_cache = {}


def cb(col):
    b = _cb_cache.get(col)
    if b is None:
        b = bytes(col)
        _cb_cache[col] = b
    return b


# ----------------------------------------------------------------------------
# raster primitives (scanline spans; coords in 2048-space floats)
# ----------------------------------------------------------------------------
def hspan(py, xa, xb, colb):
    if xb <= 0 or xa >= SW:
        return
    ia = int(xa)
    ib = int(xb)
    if ia < 0:
        ia = 0
    if ib > SW:
        ib = SW
    if ib <= ia:
        return
    off = (py * SW + ia) * 3
    buf[off:off + (ib - ia) * 3] = colb * (ib - ia)


def fill_rect(x, y, w, h, col):
    colb = cb(col)
    y0 = max(0, int(y))
    y1 = min(SH - 1, int(y + h))
    for py in range(y0, y1 + 1):
        hspan(py, x, x + w, colb)


def fill_ellipse(cx, cy, rx, ry, col):
    if rx <= 0 or ry <= 0:
        return
    colb = cb(col)
    y0 = max(0, int(cy - ry))
    y1 = min(SH - 1, int(cy + ry) + 1)
    ry2 = ry * ry
    for py in range(y0, y1):
        dy = py + 0.5 - cy
        d = 1.0 - (dy * dy) / ry2
        if d <= 0:
            continue
        h = rx * math.sqrt(d)
        hspan(py, cx - h, cx + h, colb)


def fill_circle(cx, cy, r, col):
    fill_ellipse(cx, cy, r, r, col)


def fill_poly(pts, col):
    colb = cb(col)
    n = len(pts)
    ys = [p[1] for p in pts]
    y0 = max(0, int(min(ys)))
    y1 = min(SH - 1, int(max(ys)) + 1)
    for py in range(y0, y1):
        yy = py + 0.5
        xs = []
        for i in range(n):
            ax, ay = pts[i]
            bx, by = pts[(i + 1) % n]
            if ay == by:
                continue
            lo, hi = (ay, by) if ay < by else (by, ay)
            if lo <= yy < hi:
                t = (yy - ay) / (by - ay)
                xs.append(ax + t * (bx - ax))
        if len(xs) < 2:
            continue
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            hspan(py, xs[i], xs[i + 1], colb)


def chain(points, r, col):
    """Thick stroked curve: overlapping discs along a polyline."""
    colb = cb(col)
    step = max(0.4, r * 0.38)
    for i in range(len(points) - 1):
        ax, ay = points[i]
        bx, by = points[i + 1]
        L = math.hypot(bx - ax, by - ay)
        n = max(1, int(L / step))
        for j in range(n + 1):
            t = j / n
            fill_circle(ax + (bx - ax) * t, ay + (by - ay) * t, r, col)


def capsule(ax, ay, bx, by, r, col, ow=0, dark=DARK):
    if ow > 0:
        chain([(ax, ay), (bx, by)], r + ow, dark)
    chain([(ax, ay), (bx, by)], r, col)


def poly_outlined(pts, col, ow=0, dark=DARK):
    if ow > 0:
        fill_poly(pts, dark)
        n = len(pts)
        for i in range(n):
            chain([pts[i], pts[(i + 1) % n]], ow, dark)
    fill_poly(pts, col)


def ellipse(cx, cy, rx, ry, col, ow=0, dark=DARK):
    if ow > 0:
        fill_ellipse(cx, cy, rx + ow, ry + ow, dark)
    fill_ellipse(cx, cy, rx, ry, col)


def arc(cx, cy, r, a0, a1, w, col):
    """Thin motion arc: radians, stroked with small discs."""
    L = abs(a1 - a0) * r
    n = max(2, int(L / (w * 0.5)))
    pts = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    chain(pts, w * 0.62, col)


# ----------------------------------------------------------------------------
# scene
# ----------------------------------------------------------------------------
OW = 13  # outline width in 2048-space


def cookie(x, y, r):
    fill_circle(x, y, r + OW, DARK)
    fill_circle(x, y, r, COOKIE)
    fill_circle(x - r * 0.32, y - r * 0.30, r * 0.17, CHIP)
    fill_circle(x + r * 0.36, y + r * 0.08, r * 0.15, CHIP)
    fill_circle(x - r * 0.05, y + r * 0.44, r * 0.14, CHIP)


def render():
    rad = math.radians

    # ---- room -------------------------------------------------------------
    fill_rect(0, 0, SW, SH, WALL)
    fill_rect(0, 1680, SW, SH - 1680, FLOOR)          # floor
    fill_rect(0, 1630, SW, 50, SKIRT)                 # baseboard
    fill_rect(0, 1674, SW, 12, DARK)

    # ---- cabinets (minimal) -------------------------------------------------
    fill_rect(0, 1010, SW, 620, CAB)
    fill_rect(0, 1630, SW, 12, DARK)                  # cabinet base line
    ellipse(120, 1320, 24, 24, TAG, ow=9)             # one plain knob

    # ---- the empty drawer gap (right of the dog, where the drawer came from)
    fill_rect(1620, 1100, 380, 480, GAP)
    fill_rect(1620, 1100, 380, 40, GAP2)              # inner rail hint
    for (ax, ay, bx, by) in ((1620, 1100, 2000, 1100),
                             (2000, 1100, 2000, 1580),
                             (2000, 1580, 1620, 1580),
                             (1620, 1100, 1620, 1580)):
        capsule(ax, ay, bx, by, 6, DARK)

    # ---- countertop slab ----------------------------------------------------
    poly_outlined([(0, 880), (SW, 880), (SW, 1010), (0, 1010)], SLAB, ow=OW)
    fill_rect(0, 1010, SW, 14, SLAB2)
    fill_rect(0, 1022, SW, 10, DARK)

    # ---- tipped-over empty cookie jar on the counter ------------------------
    ellipse(1810, 790, 140, 98, JAR, ow=OW)           # jar lying on its side
    ellipse(1666, 790, 44, 74, JAR2, ow=10)           # open mouth, toward heist
    fill_ellipse(1666, 790, 30, 56, (66, 30, 22))     # empty inside
    ellipse(1960, 838, 45, 45, JAR, ow=10)            # lid rolled away
    fill_circle(1740, 950, 9, CRUMB)
    fill_circle(1680, 962, 7, CRUMB)

    # ---- dog tail sweeping out to the left, with wag arcs --------------------
    chain([(565, 1120), (430, 1000), (330, 880)], 66 + OW, DARK)
    chain([(565, 1120), (430, 1000), (330, 880)], 66, DOG)
    fill_circle(315, 862, 56 + OW, DARK)
    fill_circle(315, 862, 56, DOG2)                   # pale tail tip
    arc(285, 795, 115, rad(190), rad(285), 11, DARK)
    arc(285, 795, 160, rad(195), rad(280), 11, DARK)

    # ---- hind legs: exaggerated tiptoe, right leg mid-step -------------------
    chain([(660, 1520), (645, 1780)], 72 + OW, DARK)
    chain([(660, 1520), (645, 1780)], 72, DOG)
    fill_ellipse(660, 1870, 88, 46, DARK)             # left foot, toes down
    fill_ellipse(660, 1876, 76, 36, DOG)
    fill_circle(575, 1815, 40 + OW, DARK)             # heel kicked up
    fill_circle(575, 1815, 40, DOG)
    chain([(990, 1520), (1040, 1740), (1090, 1820)], 74 + OW, DARK)
    chain([(990, 1520), (1040, 1740), (1090, 1820)], 74, DOG)
    fill_ellipse(1120, 1855, 88, 46, DARK)            # right foot mid-step
    fill_ellipse(1120, 1861, 76, 36, DOG)
    fill_circle(1045, 1800, 40 + OW, DARK)
    fill_circle(1045, 1800, 40, DOG)
    arc(545, 1885, 55, rad(-20), rad(75), 10, DARK)   # tiptoe arcs
    arc(1195, 1945, 58, rad(155), rad(245), 10, DARK)

    # ---- body ----------------------------------------------------------------
    ellipse(830, 1280, 310, 400, DOG, ow=OW)
    fill_ellipse(830, 1300, 170, 240, DOG2)           # belly patch
    fill_ellipse(795, 940, 205, 50, DARK)             # collar
    fill_ellipse(795, 940, 192, 40, COLLAR)
    fill_circle(795, 1005, 38, DARK)
    fill_circle(795, 1005, 30, TAG)                   # plain tag, no letters

    # ---- head ------------------------------------------------------------------
    ellipse(720, 600, 278, 262, DOG, ow=OW)
    chain([(505, 360), (430, 540), (465, 750)], 80 + OW, DARK)   # floppy ears
    chain([(505, 360), (430, 540), (465, 750)], 80, EAR)
    chain([(935, 360), (1010, 540), (975, 750)], 80 + OW, DARK)
    chain([(935, 360), (1010, 540), (975, 750)], 80, EAR)

    # ---- muzzle, curved grin, sideways tongue -----------------------------------
    ellipse(720, 770, 175, 130, DOG2, ow=10)
    fill_ellipse(720, 690, 66, 48, DARK)              # nose
    fill_ellipse(700, 676, 22, 15, (94, 70, 48))      # nose shine
    fill_poly([(545, 785), (620, 872), (720, 898), (820, 872), (895, 785),
               (820, 838), (720, 862), (620, 838)], MOUTH)   # curved grin
    ellipse(838, 890, 52, 85, TONGUE, ow=10)          # tongue lolling sideways
    capsule(500, 400, 595, 375, 17, DARK)             # eager raised eyebrows
    capsule(845, 375, 940, 400, 17, DARK)

    # ---- burglar eye-mask + up-glancing eyes ------------------------------------
    fill_ellipse(720, 470, 240, 88, MASK)
    ellipse(595, 470, 62, 70, EYEWH, ow=9, dark=MASK)
    ellipse(845, 470, 62, 70, EYEWH, ow=9, dark=MASK)
    fill_circle(618, 438, 21, DARK)                   # pupils up toward raccoon
    fill_circle(868, 438, 21, DARK)
    fill_circle(624, 430, 7, EYEWH)
    fill_circle(874, 430, 7, EYEWH)

    # ---- the pulled-out drawer as a serving tray --------------------------------
    fill_rect(300, 1140, 1210, 120, INWR)             # open-box interior
    fill_rect(320, 1160, 1180, 100, HEAP)             # heap base
    fill_ellipse(560, 1180, 200, 130, HEAP)           # taller snack mounds
    fill_ellipse(900, 1150, 270, 160, HEAP)
    fill_ellipse(1240, 1180, 210, 140, HEAP)

    # snacks heaped above the rim
    cookie(430, 1000, 64)
    cookie(640, 930, 54)
    cookie(1060, 980, 62)
    cookie(1470, 1040, 52)
    ellipse(790, 1000, 88, 66, DOUGH, ow=10)          # donut
    fill_ellipse(790, 997, 68, 48, FROST)
    fill_ellipse(790, 997, 24, 17, INWR)
    fill_circle(830, 975, 7, CHERRY)
    fill_circle(755, 1010, 6, CHEESE)
    fill_circle(805, 1022, 6, (120, 180, 120))
    poly_outlined([(885, 985), (1015, 985), (990, 885), (910, 885)],
                  CUPW, ow=9)                          # cupcake wrapper
    ellipse(950, 862, 82, 50, CUPF, ow=9)
    ellipse(950, 826, 54, 36, CUPF, ow=8)
    fill_circle(950, 778, 33, DARK)
    fill_circle(950, 778, 24, CHERRY)                 # cherry
    poly_outlined([(1400, 940), (1545, 1055), (1355, 1055)], CHEESE, ow=9)
    fill_circle(1462, 1018, 14, CHEESE2)              # cheese wedge
    fill_circle(1502, 1040, 10, CHEESE2)
    chain([(520, 1105), (610, 1055), (700, 1095)], 44, DARK)
    chain([(520, 1105), (610, 1055), (700, 1095)], 34, BANANA)
    fill_circle(508, 1112, 12, CHIP)                  # banana tips
    fill_circle(712, 1102, 12, CHIP)
    chain([(1420, 1155), (1515, 1130)], 48, DARK)     # sausage links
    chain([(1420, 1155), (1515, 1130)], 38, SAUS)
    chain([(1425, 1200), (1520, 1175)], 48, DARK)
    chain([(1425, 1200), (1520, 1175)], 38, SAUS)

    # ---- raccoon riding the heap -------------------------------------------------
    # striped tail curling up, alternating light/dark bands
    tail_pts = [(1400, 1060), (1520, 1010), (1580, 900)]
    chain(tail_pts, 50 + OW, DARK)
    bands = [((1400, 1060), (1460, 1035), RAC1),
             ((1460, 1035), (1520, 1010), RAC3),
             ((1520, 1010), (1550, 955), RAC1),
             ((1550, 955), (1580, 900), RAC3)]
    for (a, b, col) in bands:
        chain([a, b], 50, col)
    fill_circle(1585, 885, 50 + OW, DARK)
    fill_circle(1585, 885, 50, RAC3)                  # dark tail tip
    # body
    ellipse(1250, 1020, 175, 140, RAC1, ow=OW)
    fill_ellipse(1250, 1050, 105, 80, RAC2)
    # head
    ellipse(1250, 830, 148, 140, RAC1, ow=OW)
    poly_outlined([(1160, 730), (1195, 640), (1252, 728)], RAC1, ow=10)
    poly_outlined([(1248, 728), (1305, 640), (1340, 730)], RAC1, ow=10)
    fill_poly([(1172, 722), (1196, 668), (1230, 720)], RAC3)
    fill_poly([(1258, 720), (1296, 668), (1326, 722)], RAC3)
    # natural mask markings + eyes on the cookie
    fill_ellipse(1188, 812, 54, 46, RAC3)
    fill_ellipse(1312, 812, 54, 46, RAC3)
    ellipse(1194, 806, 27, 30, EYEWH, ow=7, dark=RAC3)
    ellipse(1306, 806, 27, 30, EYEWH, ow=7, dark=RAC3)
    fill_circle(1200, 818, 12, DARK)
    fill_circle(1300, 818, 12, DARK)
    fill_ellipse(1250, 908, 80, 58, RAC2)             # muzzle
    fill_ellipse(1250, 878, 24, 18, DARK)             # nose
    chain([(1215, 935), (1250, 948), (1285, 935)], 8, DARK)  # smile
    # bulging stuffed cheeks
    ellipse(1152, 952, 60, 54, RAC2, ow=8)
    ellipse(1348, 952, 60, 54, RAC2, ow=8)
    # cookie stuffed into the mouth
    fill_circle(1282, 928, 45, DARK)
    fill_circle(1282, 928, 36, COOKIE)
    fill_circle(1272, 918, 6, CHIP)
    fill_circle(1292, 936, 5, CHIP)
    # arms: one stuffing the cookie, one raised in triumph
    chain([(1130, 1060), (1185, 965)], 38, DARK)
    chain([(1130, 1060), (1185, 965)], 30, RAC1)
    fill_circle(1210, 948, 34, DARK)
    fill_circle(1210, 948, 26, RAC2)
    chain([(1370, 1050), (1455, 915)], 38, DARK)
    chain([(1370, 1050), (1455, 915)], 30, RAC1)
    fill_circle(1465, 898, 38, DARK)
    fill_circle(1465, 898, 30, RAC2)

    # ---- upper arms from the body sides, hidden behind the drawer -----------------
    chain([(545, 1180), (330, 1320), (255, 1400)], 58 + OW, DARK)
    chain([(545, 1180), (330, 1320), (255, 1400)], 58, DOG)
    chain([(1120, 1180), (1335, 1320), (1555, 1400)], 58 + OW, DARK)
    chain([(1120, 1180), (1335, 1320), (1555, 1400)], 58, DOG)

    # ---- drawer front panel (covers heap bottom) ---------------------------------
    poly_outlined([(250, 1230), (1560, 1230), (1560, 1560), (250, 1560)],
                  WOOD, ow=OW)
    poly_outlined([(330, 1290), (1480, 1290), (1480, 1500), (330, 1500)],
                  WOOD2, ow=9)
    ellipse(895, 1395, 36, 36, TAG, ow=9)             # knob, no text

    # ---- paws gripping the drawer side edges at mid-height -------------------------
    # (short arms run from the body sides behind the drawer; paws + wrist show)
    chain([(225, 1475), (243, 1425)], 63, DARK)
    chain([(225, 1475), (243, 1425)], 50, DOG)
    fill_circle(255, 1390, 69, DARK)
    fill_circle(255, 1390, 56, DOG)
    capsule(232, 1368, 232, 1410, 5, DARK)
    capsule(266, 1364, 266, 1406, 5, DARK)
    chain([(1575, 1475), (1557, 1425)], 63, DARK)
    chain([(1575, 1475), (1557, 1425)], 50, DOG)
    fill_circle(1555, 1390, 69, DARK)
    fill_circle(1555, 1390, 56, DOG)
    capsule(1534, 1368, 1534, 1410, 5, DARK)
    capsule(1568, 1364, 1568, 1406, 5, DARK)

    # ---- crumbs + a fallen cookie on the floor ------------------------------------
    cookie(1560, 1790, 42)
    fill_circle(1440, 1860, 12, CRUMB)
    fill_circle(1350, 1900, 9, CRUMB)
    fill_circle(1660, 1840, 11, CRUMB)
    fill_circle(1250, 1930, 9, CRUMB)


# ----------------------------------------------------------------------------
# downsample + PNG
# ----------------------------------------------------------------------------
def downsample():
    out = bytearray(W * H * 3)
    for oy in range(H):
        ra = buf[(oy * SS) * SW * 3:(oy * SS + 1) * SW * 3]
        rb = buf[(oy * SS + 1) * SW * 3:(oy * SS + 2) * SW * 3]
        o = oy * W * 3
        for ox in range(W):
            i = ox * SS * 3
            j = o + ox * 3
            out[j] = (ra[i] + ra[i + 3] + rb[i] + rb[i + 3]) >> 2
            out[j + 1] = (ra[i + 1] + ra[i + 4] + rb[i + 1] + rb[i + 4]) >> 2
            out[j + 2] = (ra[i + 2] + ra[i + 5] + rb[i + 2] + rb[i + 5]) >> 2
    return out


def write_png(path, w, h, rgb):
    stride = w * 3
    raw = bytearray()
    prev = bytes(stride)
    for y in range(h):
        row = rgb[y * stride:(y + 1) * stride]
        raw.append(2)  # Up filter
        raw += bytes((a - b) & 0xFF for a, b in zip(row, prev))
        prev = row
    comp = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        return (struct.pack('>I', len(data)) + tag + data
                + struct.pack('>I', zlib.crc32(tag + data) & 0xFFFFFFFF))

    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
    png += chunk(b'IDAT', comp)
    png += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)
    return len(png)


def main():
    render()
    rgb = downsample()
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, 'entry.png')
    size = write_png(path, W, H, rgb)
    print('wrote %s (%d bytes, %dx%d)' % (path, size, W, H))


if __name__ == '__main__':
    main()
