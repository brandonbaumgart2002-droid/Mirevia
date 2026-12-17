import cv2, numpy as np
img=cv2.imread('fig6.png'); H,W=img.shape[:2]
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV_FULL).astype(int)  # H 0-255
h=hsv[...,0]*360/256; s=hsv[...,1]/255; v=hsv[...,2]/255
col=(s>0.13)
# silhouette
sil=col.astype(np.uint8)*255
sil=cv2.morphologyEx(sil,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(sil)
big=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); sil=(lab==big).astype(np.uint8)
ff=sil.copy()*255; mask=np.zeros((H+2,W+2),np.uint8); cv2.floodFill(ff,mask,(0,0),128); sil=((ff!=128)).astype(np.uint8)
X=np.tile(np.arange(W),(H,1)); Y=np.tile(np.arange(H)[:,None],(1,W))
L=np.zeros((H,W),np.int32)
fam_y=(h>=35)&(h<80); fam_g=(h>=80)&(h<140); fam_t=(h>=140)&(h<172); fam_c=(h>=172)&(h<225); fam_m=(h>=270)&(h<340); fam_r=(h>=340)|(h<35)
c=col&(sil>0)&(s<0.55)
L[c&fam_y&(X<500)]=2; L[c&fam_y&(X>=500)]=9
L[c&fam_g]=4
L[c&fam_t&(X>1050)]=6; L[c&fam_t&(X<=1050)&(X<400)]=1
L[c&fam_c&(X<400)]=1; L[c&fam_c&(X>=400)]=5
L[c&fam_m&(X<650)]=10; L[c&fam_m&(X>=650)]=7
L[c&fam_r&(X<700)]=3; L[c&fam_r&(X>=700)]=8
np.save('L_raw.npy',L); np.save('sil.npy',sil)
# smooth: per-label score blur, argmax
scores=np.stack([cv2.blur((L==k).astype(np.float32),(41,41)) for k in range(1,11)])
best=scores.argmax(0)+1; best[scores.max(0)<0.02]=0
best[sil==0]=0
# keep largest component per label
out=np.zeros_like(best)
for k in range(1,11):
    m=(best==k).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n>1:
        j=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); out[lab==j]=k
# fill remaining silhouette pixels by nearest label
for it in range(200):
    hole=(out==0)&(sil>0)
    if not hole.any(): break
    for k in range(1,11):
        d=cv2.dilate((out==k).astype(np.uint8),np.ones((3,3),np.uint8))
        out[(d>0)&hole&(out==0)]=k
np.save('L.npy',out)
pal=np.array([[255,255,255],[0,160,170],[180,180,0],[220,90,60],[40,170,40],[40,120,220],[0,200,140],[200,0,160],[220,20,20],[230,200,0],[140,0,200]],np.uint8)
vis=pal[out][...,::-1]; cv2.imwrite('labels.png',cv2.addWeighted(img,0.4,vis,0.6,0))
for k in range(1,11): print(k,(out==k).sum())
