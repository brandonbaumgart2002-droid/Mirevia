import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/tmp/claude-0/s/596577626320/scratchpad/fonts/'
src='/home/user/Mirevia/shopify/lymph-drops/images/mirevia-pet-lymph-image9-life-lab-v2.jpg'
out='/home/user/Mirevia/shopify/lymph-drops/images/mirevia-pet-lymph-guarantee.jpg'
GREEN=(27,75,67); ORANGE=(217,119,43); CREAM=(247,242,230)
f=lambda w,s: ImageFont.truetype(F+f'Poppins-{w}.ttf', s)
S=2048
can=Image.new('RGB',(S,S),CREAM); d=ImageDraw.Draw(can)

# text band
eb='90-DAY MONEY-BACK GUARANTEE'; ef=f('SemiBold',34); tw=d.textlength(eb,font=ef)
d.rounded_rectangle([S/2-tw/2-30,64,S/2+tw/2+30,128],radius=32,fill=ORANGE)
d.text((S/2,96),eb,font=ef,fill='white',anchor='mm')
d.text((S/2,232),'Love it, or your money back.',font=f('Bold',112),fill=GREEN,anchor='mm')
d.text((S/2,340),"Try Paw Flow for 90 days. Not happy? We'll refund you.",font=f('Medium',46),fill=(60,88,82),anchor='mm')

# photo card
P=1560; px,py=(S-P)//2,428
ph=Image.open(src).convert('RGB').resize((P,P),Image.LANCZOS)
mask=Image.new('L',(P,P),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,P,P],radius=56,fill=255)
sh=Image.new('L',(S,S),0); ImageDraw.Draw(sh).rounded_rectangle([px,py+14,px+P,py+P+14],radius=56,fill=70)
sh=sh.filter(ImageFilter.GaussianBlur(26))
can=Image.composite(Image.new('RGB',(S,S),(60,50,30)),can,sh)
can.paste(ph,(px,py),mask); d=ImageDraw.Draw(can)

# seal on bottom-right corner
cx,cy,R=px+P-150,py+P-205,200
sh=Image.new('L',(S,S),0); ImageDraw.Draw(sh).ellipse([cx-R+6,cy-R+16,cx+R+6,cy+R+16],fill=120)
sh=sh.filter(ImageFilter.GaussianBlur(20))
can=Image.composite(Image.new('RGB',(S,S),(0,0,0)),can,sh); d=ImageDraw.Draw(can)
d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=GREEN,outline=CREAM,width=8)
d.ellipse([cx-R+26,cy-R+26,cx+R-26,cy+R-26],outline=ORANGE,width=5)
d.text((cx,cy-22),'90',font=f('Bold',140),fill='white',anchor='mm')
d.text((cx,cy+66),'DAYS',font=f('SemiBold',40),fill='white',anchor='mm')
def arc(txt,r,a0,a1,font,top):
    ws=[d.textlength(c,font=font) for c in txt]; tot=sum(ws); span=math.radians(a1-a0); k=span/tot; a=math.radians(a0)
    for c,w in zip(txt,ws):
        m=a+w*k/2; x=cx+r*math.cos(m); y=cy+r*math.sin(m)
        g=Image.new('RGBA',(100,100),(0,0,0,0)); ImageDraw.Draw(g).text((50,50),c,font=font,fill='white',anchor='mm')
        g=g.rotate((-math.degrees(m)-90) if top else (-math.degrees(m)+90),resample=Image.BICUBIC)
        can.paste(g,(int(x-50),int(y-50)),g); a+=w*k
rf=f('SemiBold',28)
arc('MONEY-BACK',R-56,-145,-35,rf,True)
arc('GUARANTEE'[::-1],R-56,40,140,rf,False)

# trust row under photo? keep clean: small footer line
can.save(out,quality=92)
can.resize((1000,1000)).save('/tmp/claude-0/s/596577626320/scratchpad/g/small.jpg',quality=85)
print(d.textlength('Love it, or your money back.',font=f('Bold',112)))
