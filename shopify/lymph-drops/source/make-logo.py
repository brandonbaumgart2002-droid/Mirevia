import sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
f=TTFont('/tmp/claude-0/s/596577626320/scratchpad/fonts/LibreBaskerville.ttf')
f=instancer.instantiateVariableFont(f,{'wght':700})
gs=f.getGlyphSet(); cmap=f.getBestCmap(); hmtx=f['hmtx']; upm=f['head'].unitsPerEm
text='Mirevia'; size=40  # px font size
s=size/upm
x=0; paths=[]; bp=BoundsPen(gs); xs={}
for ch in text:
    g=cmap[ord(ch)]
    pen=SVGPathPen(gs, ntos=lambda v: ('%.2f'%v).rstrip('0').rstrip('.'))
    tp=TransformPen(pen,(s,0,0,-s,x,0))
    gs[g].draw(tp); paths.append(pen.getCommands())
    bpen=BoundsPen(gs); gs[g].draw(TransformPen(bpen,(s,0,0,-s,x,0))); xs[len(xs)]=(ch,bpen.bounds)
    x+=hmtx[g][0]*s
W=x
allb=[b for _,b in xs.values() if b]
top=min(b[1] for b in allb); bot=max(b[3] for b in allb)
print('text w',W,'top',top,'bot',bot, xs)
GREEN=sys.argv[1] if len(sys.argv)>1 else '#154A2C'; GOLD='#C9A13B'; OUT=sys.argv[2] if len(sys.argv)>2 else 'logo.svg'
# leaf sprig above between 'v'(idx4) and 'i'(idx5)
vb=xs[4][1]; ib=xs[5][1]
cx=(vb[2]+ib[0])/2+2; base=top-3.5
line_len=26; gap=10; pad=2
L=pad; tx=L+line_len+gap
leafH=13
vx0=0; vy0=base-leafH-3; vw=tx+W+gap+line_len+pad; vh=bot-vy0+2
midy=(top+bot)/2+3
d=' '.join(paths)
leaf=f'''<g fill="{GOLD}" transform="translate({tx+cx:.2f} {base:.2f})">
<path d="M0 0 C-1 -6 -6 -10 -12 -10 C-11 -4 -6 0 0 0Z"/>
<path d="M0.5 0 C1 -7 6 -12 13 -12 C12 -5 7 0 0.5 0Z"/>
<path d="M0 0.5 L0 -5" stroke="{GOLD}" stroke-width="1.2" fill="none" stroke-linecap="round"/>
</g>'''
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vx0:.2f} {vy0:.2f} {vw:.2f} {vh:.2f}" width="{vw*2:.0f}" height="{vh*2:.0f}" role="img" aria-label="Mirevia">
<rect x="{L}" y="{midy-0.9:.2f}" width="{line_len}" height="1.8" rx="0.9" fill="{GOLD}"/>
<rect x="{tx+W+gap:.2f}" y="{midy-0.9:.2f}" width="{line_len}" height="1.8" rx="0.9" fill="{GOLD}"/>
<path fill="{GREEN}" transform="translate({tx:.2f} 0)" d="{d}"/>
{leaf}
</svg>'''
open(OUT,'w').write(svg); print('vb',vw,vh)
