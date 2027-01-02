import numpy as np, math, sys
from PIL import Image
D='/tmp/tp2/full/f%05d.jpg'
clocks={'Ben_my':(140,165,35),'Ada_asBenFinds':(332,155,60),'Ben_asAdaFinds':(627,155,60),'Ada_my':(820,165,35)}
def refine(im,cx,cy,R):
    # centre from the ring: colored ring pixels at radius ~R
    a=np.asarray(im.crop((cx-R-12,cy-R-12,cx+R+13,cy+R+13))).astype(np.float32)
    sat=a.max(2)-a.min(2); Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]]
    m=(sat>60)&(a.max(2)>120)
    if m.sum()<50: return cx,cy
    return cx-R-12+X[m].mean(), cy-R-12+Y[m].mean()
def angle(im,cx,cy,R):
    a=np.asarray(im.crop((int(cx-R),int(cy-R),int(cx+R)+1,int(cy+R)+1))).astype(np.float32)
    Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]]; X=X+int(cx-R)-cx; Y=Y+int(cy-R)-cy
    r=np.hypot(X,Y); w=np.clip(a.min(2)-170,0,None)*((r>0.25*R)&(r<0.72*R))
    if w.sum()<30: return None
    mx,my=(X*w).sum()/w.sum(),(Y*w).sum()/w.sum()
    return (math.degrees(math.atan2(mx,-my)))%360   # 0 = twelve o'clock, clockwise
im=Image.open(D%9100).convert('RGB')
C={k:(*refine(im,*v),v[2]) for k,v in clocks.items()}
print({k:(round(v[0],1),round(v[1],1)) for k,v in C.items()})
rows=[]
for i in range(8740,9200,4):
    im=Image.open(D%i).convert('RGB'); row=[i]
    for k,(cx,cy,R) in C.items():
        row.append(angle(im,cx,cy,R))
    rows.append(row)
import json; json.dump(rows,open('/tmp/tp2/hands.json','w'))
for r in rows[::3]:
    print(r[0],' '.join('%6s'%('-' if x is None else '%.1f'%x) for x in r[1:]))
