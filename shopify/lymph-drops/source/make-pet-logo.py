from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
f=TTFont('/tmp/claude-0/s/596577626320/scratchpad/fonts/Poppins-Medium.ttf')
gs=f.getGlyphSet(); cmap=f.getBestCmap(); hmtx=f['hmtx']
x=0; paths=[]; track=-10
bp=BoundsPen(gs)
for ch in 'Mirevia':
    g=cmap[ord(ch)]
    pen=SVGPathPen(gs); gs[g].draw(pen)
    paths.append(f'<path transform="translate({x} 0)" d="{pen.getCommands()}"/>')
    gs[g].draw(TransformPen(bp,(1,0,0,1,x,0)))
    x+=hmtx[g][0]+track
xmin,ymin,xmax,ymax=bp.bounds
W=xmax-xmin
sx0=xmin+W*0.24; sx1=xmin+W*0.74; sy=-190; sw=sx1-sx0
P=lambda a,b:f"{a:.0f} {b:.0f}"
d=(f"M{P(sx0,sy-70)} "
   f"C{P(sx0+sw*0.22,sy+10)} {P(sx0+sw*0.45,sy+45)} {P(sx0+sw*0.66,sy+22)} "
   f"C{P(sx0+sw*0.8,sy+8)} {P(sx0+sw*0.9,sy+5)} {P(sx1,sy+30)} "
   f"C{P(sx0+sw*0.9,sy-30)} {P(sx0+sw*0.8,sy-50)} {P(sx0+sw*0.64,sy-45)} "
   f"C{P(sx0+sw*0.45,sy-40)} {P(sx0+sw*0.22,sy-30)} {P(sx0,sy-70)}Z")
pad=20; top=ymax+pad; bottom=sy-90
vb=f"{xmin-pad:.0f} {-top:.0f} {W+2*pad:.0f} {top-bottom:.0f}"
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="Mirevia"><title>Mirevia</title><g transform="scale(1,-1)"><g fill="#2C2C2C">{"".join(paths)}</g><path fill="#566E82" d="{d}"/></g></svg>'
open('mirevia-pet-logo.svg','w').write(svg)
# light version for dark footer
open('mirevia-pet-logo-light.svg','w').write(svg.replace('#2C2C2C','#F7F2E6').replace('#566E82','#9DB4C6'))
print(vb, len(svg))
