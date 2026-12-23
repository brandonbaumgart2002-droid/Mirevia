"""Rebuild hero, benefits, compare-us and tier icons from the real Lymphur packaging photo.
python3 make-lymphur-composites.py <packaging.png> <old-hero.jpg> <old-benefits.jpg> <outdir>"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
pk, old_hero, old_ben, out = sys.argv[1:5]
src = Image.open(pk).convert('RGB')
a = np.array(src).astype(np.int16)
W, H = src.size

def cutout(img):
    """RGBA with the white backdrop removed (only white connected to the border)."""
    arr = np.array(img).astype(np.int16); h, w = arr.shape[:2]
    mn = arr.min(axis=2)
    th = Image.fromarray(np.where(mn > 238, 255, 0).astype(np.uint8)).copy()
    for p in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        if th.getpixel(p) == 255: ImageDraw.floodfill(th, p, 128)
    bg = np.array(th) == 128
    alpha = np.full((h, w), 255, np.uint8)
    alpha[bg] = 0
    am = Image.fromarray(alpha).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    # soft shadow pixels: keep partial alpha where slightly grey
    soft = np.clip((254 - mn) * 255 // 40, 0, 255).astype(np.uint8)
    am = np.maximum(np.array(am), np.where(bg, soft, 0)).astype(np.uint8)
    rgba = img.convert('RGBA'); rgba.putalpha(Image.fromarray(am)); return rgba

def sharpen(im): return im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
pair = src.crop((228, 2, 1267, 1015))            # box + bottle
bottle = src.crop((866, 19, 1267, 1015))          # bottle only

# HERO: keep old headline + badges, swap the packaging
oh = Image.open(old_hero).convert('RGB')
can = Image.new('RGB', (2048, 2048), (255, 255, 255))
def clean(im):
    q = np.array(im); q[q.min(axis=2) > 232] = 255; return Image.fromarray(q)
head = clean(oh.crop((0, 40, 2048, 400))); can.paste(head, (0, 210))
PW = 1250; s = PW / pair.width; pr = sharpen(pair.resize((PW, round(pair.height * s)), Image.LANCZOS))
py = 1935 - pr.height; px = (2048 - PW) // 2 - 4; can.paste(pr, (px, py))
mid = py + pr.height // 2 - 60
bs = 0.84
lb = clean(oh.crop((30, 740, 418, 1150))); lb = lb.resize((round(lb.width * bs), round(lb.height * bs)), Image.LANCZOS)
rb = clean(oh.crop((1610, 750, 2026, 1160))); rb = rb.resize((round(rb.width * bs), round(rb.height * bs)), Image.LANCZOS)
can.paste(lb, (px - lb.width + 6, mid - lb.height // 2)); can.paste(rb, (px + PW + 2, mid - rb.height // 2))
can.save(f'{out}/lymphur-hero.jpg', quality=92)

# BENEFITS: old tiles on the right, real bottle on the left
ob = Image.open(old_ben).convert('RGB')
can = ob.copy(); ImageDraw.Draw(can).rectangle((0, 0, 960, 2048), fill=(255, 255, 255))
s = 1900 / bottle.height; br = sharpen(bottle.resize((round(bottle.width * s), 1900), Image.LANCZOS))
can.paste(br, ((960 - br.width) // 2 + 10, 74))
can.save(f'{out}/lymphur-benefits.jpg', quality=92)

# COMPARE-US: single bottle on white, 1086 square
can = Image.new('RGB', (1086, 1086), (255, 255, 255))
s = 1000 / bottle.height; br = sharpen(bottle.resize((round(bottle.width * s), 1000), Image.LANCZOS))
can.paste(br, ((1086 - br.width) // 2, 50)); can.save(f'{out}/lymphur-compare-us.jpg', quality=92)

# TIERS: 1, 2, 3 bottles, transparent, 800 square
bc = cutout(bottle)
for n in (1, 2, 3):
    can = Image.new('RGBA', (800, 800), (0, 0, 0, 0))
    hgt = {1: 760, 2: 720, 3: 680}[n]
    s = hgt / bc.height; b = bc.resize((round(bc.width * s), hgt), Image.LANCZOS)
    step = round(b.width * 0.78)
    total = b.width + step * (n - 1); x0 = (800 - total) // 2
    order = {1: [0], 2: [0, 1], 3: [0, 2, 1]}[n]       # centre bottle drawn last (in front)
    for i in order:
        y = 800 - hgt - 20 + (0 if (n == 3 and i == 1) else (0 if n < 3 else -10))
        sc = b if not (n == 3 and i != 1) else b.resize((round(b.width * 0.94), round(hgt * 0.94)), Image.LANCZOS)
        yy = 800 - sc.height - 20
        can.alpha_composite(sc, (x0 + step * i + (b.width - sc.width) // 2, yy))
    can.save(f'{out}/lymphur-tier-{n}.png')
print('ok')
