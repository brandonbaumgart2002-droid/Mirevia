"""Recolour the orange graphics in the product images to the premium palette (24 Dec 2026).
Only listed regions change. Each pixel is read as a blend of a background colour and the orange,
then rebuilt as the same blend of that background and the new colour, so edges stay smooth.
python3 recolor-badges.py <images dir> <out dir>"""
import sys, numpy as np
from PIL import Image
src, out = sys.argv[1:3]
ORANGE = None  # measured per image
GREEN_D = (27, 75, 67); LEAF = (47, 107, 85); GOLD = (176, 138, 46); GOLD_L = (226, 194, 117)
WHITE = (255, 255, 255); CREAM = (247, 242, 230)

# file: (orange colour, [ (x0, y0, x1, y1, new colour, [backgrounds]) ])
JOBS = {
  'lymphur-v3/lymphur-hero.jpg': ((249, 126, 49), [
      (280, 340, 1800, 560, LEAF, [WHITE]),                # "their lymph flowing"
      (1620, 1076, 2030, 1450, GOLD, [WHITE]),             # 90 day badge
  ]),
  'lymphur-v3/lymphur-guarantee.jpg': ((217, 120, 43), [
      (90, 90, 590, 200, GREEN_D, [CREAM, WHITE]),         # eyebrow pill
      (90, 310, 1360, 520, LEAF, [CREAM, WHITE]),          # "your money back."
      (1495, 85, 1995, 590, GOLD, [CREAM, WHITE]),         # seal
      (1205, 820, 1325, 1645, GOLD_L, [(27, 75, 67), WHITE]),  # ticks on the green card
  ]),
  'lymphur-v3/lymphur-vs-tried.jpg': ((235, 138, 47), [
      (566, 1010, 746, 1870, GOLD_L, [(27, 75, 67), WHITE]),   # ticks in the Lymphur column
  ]),
  'lymphur-v3/lymphur-herbs.jpg': ((225, 127, 41), [
      (30, 630, 370, 780, GOLD_L, [(22, 70, 52)]), (30, 990, 370, 1100, GOLD_L, [(22, 70, 52)]),
      (30, 1350, 370, 1450, GOLD_L, [(22, 70, 52)]), (30, 1700, 370, 1830, GOLD_L, [(22, 70, 52)]),
      (1680, 630, 2030, 780, GOLD_L, [(22, 70, 52)]), (1680, 1010, 2030, 1130, GOLD_L, [(22, 70, 52)]),
      (1680, 1395, 2030, 1515, GOLD_L, [(22, 70, 52)]),
  ]),
  'mirevia-pet-lymph-signs.jpg': ((235, 119, 56), [
      (1205, 0, 1645, 200, GOLD, [WHITE, (27, 75, 67)]),   # circle round "lymph"
  ]),
}

# herb circles in the herbs image: centre x, centre y, rim radius (found by fitting the orange rim)
RINGS = {'lymphur-v3/lymphur-herbs.jpg': [(572, 646, 172), (556, 1004, 172), (556, 1362, 172), (556, 1724, 176),
                                          (1476, 648, 176), (1484, 1032, 176), (1484, 1416, 176)]}

def recolour(a, o, box, new, bgs, ring=None):
    x0, y0, x1, y1, = box
    p = a[y0:y1, x0:x1].astype(float)
    hsv = np.array(Image.fromarray(a[y0:y1, x0:x1]).convert('HSV')).astype(float)
    hue = hsv[..., 0] * 360 / 255; sat = hsv[..., 1] / 255
    orangey = (hue > 6) & (hue < 48) & (sat > 0.12)
    best_t = np.zeros(p.shape[:2]); best_r = np.full(p.shape[:2], 1e9); best_bg = np.zeros(p.shape)
    for bg in bgs:
        bg = np.array(bg, float); d = np.array(o, float) - bg
        t = np.clip(((p - bg) @ d) / (d @ d), 0, 1)
        r = np.linalg.norm(p - (bg + t[..., None] * d), axis=2)
        k = r < best_r; best_r[k] = r[k]; best_t[k] = t[k]; best_bg[k] = bg
    use = orangey & (best_t > 0.03) & (best_r < 60)
    if ring:  # only the rim of a circle: (cx, cy, r_in, r_out)
        cx, cy, r0, r1 = ring; yy, xx = np.mgrid[y0:y1, x0:x1]; d = np.hypot(xx - cx, yy - cy)
        use &= (d >= r0) & (d <= r1)
    res = best_bg + best_t[..., None] * (np.array(new, float) - best_bg)
    q = p.copy(); q[use] = res[use]
    a[y0:y1, x0:x1] = np.clip(q, 0, 255).astype(np.uint8)

for f, (o, regions) in JOBS.items():
    a = np.array(Image.open(f'{src}/{f}').convert('RGB'))
    for x0, y0, x1, y1, new, bgs in regions: recolour(a, o, (x0, y0, x1, y1), new, bgs)
    for cx, cy, R in RINGS.get(f, []):
        recolour(a, o, (cx - R - 14, cy - R - 14, cx + R + 14, cy + R + 14), GOLD_L, [(22, 70, 52), (245, 240, 230)], (cx, cy, R - 18, R + 10))
    name = f.split('/')[-1].replace('mirevia-pet-lymph-', 'lymphur-')
    name = name.replace('.jpg', '-v4.jpg')
    Image.fromarray(a).save(f'{out}/{name}', quality=92); print(name)
