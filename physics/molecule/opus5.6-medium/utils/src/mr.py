import numpy as np, ctypes as C, os
_l=C.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libmolr.so'))
_f=np.ctypeslib.ndpointer(np.float32,flags='C'); _u=np.ctypeslib.ndpointer(np.uint8,flags='C')
_l.render.argtypes=[C.c_int]*3+[_f,C.c_int,_f,_f,_f,_f,_f,C.c_int,_f,_f,_f,_u,C.c_void_p]
F=[('fogDens',1),('bgTop',3),('bgBot',3),('bgGlow',3),('glowDir',3),('glowPow',1),('lightDir',3),('lightCol',3),('skyAmb',3),('gndAmb',3),('rim',3),('ptPos',3),('ptCol',3),
 ('focus',1),('aperture',1),('k',1),('spec',1),('aoR',1),('aoStr',1),('exposure',1),('bloom',1),('vign',1),('nearA',1),('nearB',1),('shadowR',1),('focusPt',3),('fogPow',1),('satur',1),('grain',1),('seed',1)]
assert _l.nparams()==sum(n for _,n in F)
def srgb(h): c=np.array([int(h[i:i+2],16) for i in(0,2,4)])/255; return (c**2.2)
YOU_O=srgb('ffb21c'); YOU_H=srgb('fff0c4'); O_=srgb('2f7fa8'); H_=srgb('dfe9ec')
BASE=dict(fogDens=1/24,bgTop=(.012,.05,.075),bgBot=(.002,.008,.016),bgGlow=(.05,.12,.14),glowDir=(.3,.6,-.7),glowPow=5,lightDir=(.45,.8,.4),lightCol=(1.5,1.42,1.3),skyAmb=(.16,.30,.38),gndAmb=(.03,.06,.10),
 rim=(.10,.24,.32),ptPos=(0,0,0),ptCol=(0,0,0),focus=12,aperture=.12,k=.42,spec=.55,aoR=2.6,aoStr=1.0,exposure=1.05,bloom=.55,vign=.45,nearA=1.6,nearB=3.2,shadowR=32,focusPt=(0,0,0),fogPow=1.6,satur=1.12,grain=.018,seed=0)
def mixp(a,b,t): return {k:np.asarray(a[k],float)*(1-t)+np.asarray(b[k],float)*t for k in a}
def look(E,T,up=(0,0,1),fov=50,roll=0):
    E=np.asarray(E,float);T=np.asarray(T,float);f=T-E;f/=np.linalg.norm(f);r=np.cross(f,up);r/=np.linalg.norm(r);u=np.cross(r,f)
    if roll: c,s=np.cos(roll),np.sin(roll); r,u=c*r+s*u,c*u-s*r
    return np.concatenate([E,r,u,f,[1/np.tan(np.radians(fov)/2)]])
# world is z-up in simulations; renderer background uses y -> remap z-up to y-up
def zy(a): a=np.asarray(a,np.float32); return np.stack([a[...,0],a[...,2],-a[...,1]],-1)
J=[(.125,.375),(-.375,-.125),(.375,-.375),(-.125,.125),(-.25,.4),(.3,.1)]
def render(cams,pos,rad,cO,cH,em,params,segs=None,segc=None,W=1920,H=1080,hdr=False):
    """cams: list(ns) of 13-vectors, pos (ns,n,3,3), rad(n,3), colours (n,3), em(n)"""
    ns=len(cams); cm=np.array([np.concatenate([c,J[i%6]]) for i,c in enumerate(cams)],np.float32)
    pv=np.concatenate([np.atleast_1d(np.asarray(params[k],np.float32)).ravel() for k,_ in F]).astype(np.float32)
    A=lambda a:np.ascontiguousarray(a,np.float32); out=np.empty((H,W,3),np.uint8); h=np.empty((H,W,3),np.float32) if hdr else None
    ng=0 if segs is None else segs.shape[1]
    _l.render(W,H,ns,A(cm),pos.shape[1],A(pos),A(rad),A(cO),A(cH),A(em),ng,A(segs if ng else np.zeros(6)),A(segc if ng else np.zeros(4)),pv,out,h.ctypes.data if hdr else None)
    return (out,h) if hdr else out
