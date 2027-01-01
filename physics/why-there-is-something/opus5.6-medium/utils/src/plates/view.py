import sys,numpy as np,OpenEXR
from PIL import Image
def rd(f):
    c=OpenEXR.File(f).channels();k=list(c)
    if len(k)==1: return np.asarray(c[k[0]].pixels)[...,:3].astype('f4')
    p=[x for x in k if x.split('.')[-1] in 'RGB'];p.sort(key=lambda x:'RGB'.index(x.split('.')[-1]));return np.stack([c[x].pixels for x in p[:3]],-1).astype('f4')
if __name__=='__main__':
    for f in sys.argv[2:]:
        a=rd(f)*float(sys.argv[1]);a=np.clip(a*(2.51*a+.03)/(a*(2.43*a+.59)+.14),0,1)**(1/2.2);Image.fromarray((a*255).astype('u1')).save(f.replace('.exr','.jpg'))
