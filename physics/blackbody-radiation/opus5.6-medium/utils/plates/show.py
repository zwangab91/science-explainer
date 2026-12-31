import OpenEXR,numpy as np,sys
from PIL import Image
def rd(f):return OpenEXR.File(f).channels()['RGB'].pixels.astype(np.float32)
if __name__=='__main__':
    ims=[]
    for a in sys.argv[2:]:
        x=rd(a);ex=1
        if '*' in a:pass
        y=x*float(1);p=np.percentile(y,99);print(a,'mean',y.mean((0,1)).round(4),'std',y.std().round(4),'min/max',y.min().round(3),y.max().round(3));y=y/max(p,1e-6);ims.append((np.clip(y,0,1)**(1/2.2)*255).astype(np.uint8))
    n=len(ims);c=min(3,n);h,w=ims[0].shape[:2];S=np.zeros((h*-(-n//c),w*c,3),np.uint8)
    for i,m in enumerate(ims):S[i//c*h:i//c*h+h,i%c*w:i%c*w+w]=m
    Image.fromarray(S).save(sys.argv[1])
