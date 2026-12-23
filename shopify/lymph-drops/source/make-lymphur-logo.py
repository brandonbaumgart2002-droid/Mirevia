"""Lymphur wordmark for the header/footer: gold-ringed paw mark + 'Lymphur' in Libre Baskerville Bold + TM.
Usage: python3 make-lymphur-logo.py  -> lymphur-logo.svg (green) and lymphur-logo-light.svg (cream)"""
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
FONT='/tmp/claude-0/s/596577626320/scratchpad/fonts/LibreBaskerville.ttf'
f=instancer.instantiateVariableFont(TTFont(FONT),{'wght':700})
gs=f.getGlyphSet(); cmap=f.getBestCmap(); hmtx=f['hmtx']; upm=f['head'].unitsPerEm
def run(text,size,x0,y0):
    s=size/upm; x=x0; d=[]; bp=BoundsPen(gs)
    for ch in text:
        g=cmap[ord(ch)]; pen=SVGPathPen(gs, ntos=lambda v: ('%.2f'%v).rstrip('0').rstrip('.'))
        gs[g].draw(TransformPen(pen,(s,0,0,-s,x,y0))); d.append(pen.getCommands())
        gs[g].draw(TransformPen(bp,(s,0,0,-s,x,y0))); x+=hmtx[g][0]*s
    return ' '.join(d), bp.bounds, x
R=21; cx=R+2; cy=R+2                       # paw mark circle
word,wb,wend=run('Lymphur',40,cx+R+12,cy+13)
tm,tb,tend=run('TM',9,wend+1.5,wb[1]+8)
W=tend+2; H=max(wb[3],cy+R)+2
def svg(green,gold,label='Lymphur'):
    paw=(f'<ellipse cx="{cx}" cy="{cy+5}" rx="8.2" ry="6.6"/>'
         f'<ellipse cx="{cx-9.2}" cy="{cy-2.5}" rx="3.1" ry="4"/><ellipse cx="{cx-3.4}" cy="{cy-8.6}" rx="3.3" ry="4.3"/>'
         f'<ellipse cx="{cx+3.4}" cy="{cy-8.6}" rx="3.3" ry="4.3"/><ellipse cx="{cx+9.2}" cy="{cy-2.5}" rx="3.1" ry="4"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.2f} {H:.2f}" width="{W*2:.0f}" height="{H*2:.0f}" role="img" aria-label="{label}">'
            f'<circle cx="{cx}" cy="{cy}" r="{R-1}" fill="none" stroke="{gold}" stroke-width="2"/>'
            f'<g fill="{green}">{paw}</g><path fill="{green}" d="{word}"/><path fill="{green}" d="{tm}"/></svg>')
open('lymphur-logo.svg','w').write(svg('#154A2C','#C9A13B'))
open('lymphur-logo-light.svg','w').write(svg('#F7F2E6','#C9A13B'))
print('viewBox',round(W,1),round(H,1),'ratio',round(W/H,2))
