import numpy as np,ctypes as ct,cv2,os
from oid import denoise
cv2.setNumThreads(1)
_l=None
def lib():
    global _l
    if _l is None:
        _l=ct.CDLL(os.path.abspath('ring.so'));_l.init(int(os.environ.get('ND',1500)),ct.c_long(int(float(os.environ.get('NP',3e7)))))
    return _l
def ring(W,H,*a,**k):
    # shot at 2/3 size, cleaned with Open Image Denoise, then enlarged: the image is soft from depth of field anyway
    if W<1900: return _ring(W,H,*a,**k)
    return np.maximum(cv2.resize(denoise(_ring(W*2//3,H*2//3,*a,**k)),(W,H),interpolation=cv2.INTER_CUBIC),0)
def _ring(W,H,cam,tgt,fov=30,focus=None,ap=.6,S=1.,on=1,glow=0.,gc=(1,.7,.4),em=(0,0,0),spp=8,seed=1):
    o=np.empty((H,W,3),np.float32);F=lambda v:(ct.c_float*3)(*map(float,v))
    if focus is None: focus=float(np.linalg.norm(np.subtract(tgt,cam)))
    f=ct.c_float
    lib().ring(o.ctypes.data_as(ct.c_void_p),W,H,F(cam),F(tgt),f(fov),f(focus),f(ap),f(S),int(on),f(glow),F(gc),F(em),spp,seed);return o
def smooth(a,b,x): x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def lerp(a,b,t): return np.asarray(a)*(1-t)+np.asarray(b)*t
def bloom(im,amt=.10,thr=None):
    H,W=im.shape[:2];s=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA);s=np.minimum(s,30)
    b=sum(cv2.GaussianBlur(s,(0,0),W/1920*r)*w for r,w in((3,.4),(9,.3),(27,.2),(70,.1)))
    return im*(1-amt)+cv2.resize(b,(W,H))*amt*1.6
def tone(x):
    x=np.maximum(x,0);y=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);return np.clip(y,0,1)**(1/2.2)
def finish(im,seed,bl=.1,exp=1.):
    H,W=im.shape[:2];im=bloom(im*exp,bl)
    y,x=np.ogrid[-1:1:H*1j,-1:1:W*1j];im=im*(1-.28*np.clip((x*x*.75+y*y*.45),0,1.2)).astype(np.float32)[...,None]
    o=tone(im);r=np.random.default_rng(seed);g=r.standard_normal((H,W,1),np.float32)*.011
    return np.clip(o+g*(1-.5*o),0,1).astype(np.float32)
