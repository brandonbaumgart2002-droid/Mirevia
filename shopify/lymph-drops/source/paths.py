import cv2, numpy as np, json
L=np.load('L.npy')
out={}
for k in range(1,11):
    m=(L==k).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
    m=cv2.dilate(m,np.ones((3,3),np.uint8))  # slight overlap to hide seams
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    cs=[c for c in cs if cv2.contourArea(c)>400]
    d=''
    for c in cs:
        a=cv2.approxPolyDP(c,1.3,True).reshape(-1,2)
        d+='M'+' '.join(f'{x} {y}' for x,y in a)+'Z'
    out[k]=d; print(k,len(cs),len(d))
json.dump(out,open('paths.json','w'))
print(sum(len(v) for v in out.values()))
