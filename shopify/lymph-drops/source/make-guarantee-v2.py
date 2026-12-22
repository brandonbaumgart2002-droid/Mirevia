"""Paw Flow 90-day guarantee image, v2 (2048x2048).
Lifestyle photo + seal + checklist that spells out the offer.
Fonts: Poppins (OFL) in the scratchpad fonts folder."""
import math, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = '/tmp/claude-0/s/596577626320/scratchpad/fonts/'
SRC = os.environ.get('GSRC', '/home/user/Mirevia/shopify/lymph-drops/images/mirevia-pet-lymph-image9-life-lab-v2.jpg')
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/Mirevia/shopify/lymph-drops/images/mirevia-pet-lymph-guarantee-v2.jpg'
GREEN = (27, 75, 67); GREEN_D = (20, 58, 52); ORANGE = (217, 119, 43); CREAM = (247, 242, 230)
INK = (43, 64, 59); WHITE = (255, 255, 255)
f = lambda w, s: ImageFont.truetype(F + f'Poppins-{w}.ttf', s)
S = 2048
can = Image.new('RGB', (S, S), CREAM)
d = ImageDraw.Draw(can)


def shadow(img, box, radius, blur, alpha, dy, ellipse=False):
    m = Image.new('L', (S, S), 0)
    x0, y0, x1, y1 = box
    dr = ImageDraw.Draw(m)
    if ellipse:
        dr.ellipse([x0, y0 + dy, x1, y1 + dy], fill=alpha)
    else:
        dr.rounded_rectangle([x0, y0 + dy, x1, y1 + dy], radius=radius, fill=alpha)
    m = m.filter(ImageFilter.GaussianBlur(blur))
    return Image.composite(Image.new('RGB', (S, S), (40, 35, 20)), img, m)


# ---------- headline block ----------
L = 120
pill = 'RISK-FREE  •  90 DAYS'
pf = f('SemiBold', 36)
tw = d.textlength(pill, font=pf)
d.rounded_rectangle([L, 96, L + tw + 64, 160], radius=32, fill=ORANGE)
d.text((L + 32, 128), pill, font=pf, fill=WHITE, anchor='lm')
d.text((L - 6, 200), 'Love it, or', font=f('ExtraBold', 132), fill=GREEN, anchor='lt')
d.text((L - 6, 350), 'your money back.', font=f('BoldItalic', 132), fill=ORANGE, anchor='lt')
d.text((L, 540), 'Not happy within 90 days? Full refund, no questions asked.',
       font=f('Medium', 46), fill=INK, anchor='lt')

# ---------- seal (top right) ----------
cx, cy, R = 1745, 330, 225
can = shadow(can, (cx - R, cy - R, cx + R, cy + R), 0, 22, 110, 18, ellipse=True)
d = ImageDraw.Draw(can)
# scalloped edge
pts = []
n = 36
for i in range(n * 2):
    a = math.pi * i / n
    r = R if i % 2 == 0 else R - 16
    pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
d.polygon(pts, fill=ORANGE)
d.ellipse([cx - R + 24, cy - R + 24, cx + R - 24, cy + R - 24], fill=GREEN)
d.ellipse([cx - R + 40, cy - R + 40, cx + R - 40, cy + R - 40], outline=CREAM, width=4)
d.text((cx, cy - 4), '90', font=f('ExtraBold', 150), fill=WHITE, anchor='mm')
d.text((cx, cy + 74), 'DAY', font=f('Bold', 40), fill=ORANGE, anchor='mm')


def arc(txt, r, a0, a1, font, fill, bottom=False):
    ws = [d.textlength(c, font=font) for c in txt]
    tot = sum(ws)
    span = math.radians(a1 - a0)
    k = span / tot
    a = math.radians(a0)
    for c, w in zip(txt, ws):
        m = a + w * k / 2
        x = cx + r * math.cos(m); y = cy + r * math.sin(m)
        g = Image.new('RGBA', (120, 120), (0, 0, 0, 0))
        ImageDraw.Draw(g).text((60, 60), c, font=font, fill=fill, anchor='mm')
        rot = -math.degrees(m) - 90 if not bottom else -math.degrees(m) + 90
        g = g.rotate(rot, resample=Image.BICUBIC)
        can.paste(g, (int(x - 60), int(y - 60)), g)
        a += w * k


arc('MONEY-BACK', R - 82, -150, -30, f('Bold', 40), CREAM)
arc('GUARANTEE', R - 70, 145, 35, f('Bold', 38), CREAM, bottom=True)
d = ImageDraw.Draw(can)

# ---------- photo card (left) ----------
top = 680
PW, PH = 1000, 1250
px, py = 120, top
ph = Image.open(SRC).convert('RGB')
cw = int(ph.height * PW / PH)
x0 = 300
ph = ph.crop((x0, 0, x0 + cw, ph.height)).resize((PW, PH), Image.LANCZOS)
mask = Image.new('L', (PW, PH), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, PW, PH], radius=48, fill=255)
can = shadow(can, (px, py, px + PW, py + PH), 48, 24, 70, 14)
can.paste(ph, (px, py), mask)
d = ImageDraw.Draw(can)

# ---------- checklist card (right) ----------
cx0, cx1 = px + PW + 40, S - 120
cy0, cy1 = top, top + PH
can = shadow(can, (cx0, cy0, cx1, cy1), 48, 24, 60, 14)
d = ImageDraw.Draw(can)
d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=48, fill=GREEN)
d.text((cx0 + 60, cy0 + 70), 'How it works', font=f('SemiBold', 40), fill=(244, 177, 120), anchor='lt')
items = [
    ('Try it for', 'a full 90 days'),
    ('Not happy?', '100% refund'),
    ('Keep the bottles,', 'nothing to send back'),
    ('No questions', 'asked'),
]
y = cy0 + 170
row = 232
for a, b in items:
    r = 34
    ccx, ccy = cx0 + 60 + r, y + 44
    d.ellipse([ccx - r, ccy - r, ccx + r, ccy + r], fill=ORANGE)
    d.line([(ccx - 15, ccy + 1), (ccx - 4, ccy + 13), (ccx + 17, ccy - 12)], fill=WHITE, width=8, joint='curve')
    tx = ccx + r + 30
    d.text((tx, y), a, font=f('Medium', 44), fill=CREAM, anchor='lt')
    d.text((tx, y + 58), b, font=f('Bold', 47), fill=WHITE, anchor='lt')
    assert d.textlength(b, font=f('Bold', 47)) < cx1 - 50 - tx, b
    y += row
d.line([(cx0 + 60, cy1 - 150), (cx1 - 60, cy1 - 150)], fill=(54, 102, 93), width=3)
d.text(((cx0 + cx1) / 2, cy1 - 82), 'Just email us. That\'s it.', font=f('SemiBoldItalic', 44), fill=CREAM, anchor='mm')

can.save(OUT, quality=92, optimize=True)
print('saved', OUT)
