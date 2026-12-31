# sculpt the demon from smooth-blended shapes: head and torso as separate meshes, y up, facing +z
import numpy as np,struct
from skimage.measure import marching_cubes
def grid(lo,hi,h):
    ax=[np.arange(a,b+h,h) for a,b in zip(lo,hi)];return np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(np.float32)
def ell(p,c,r):q=(p-np.array(c,np.float32))/np.array(r,np.float32);k0=np.linalg.norm(q,axis=-1);k1=np.linalg.norm(q/np.array(r,np.float32),axis=-1)+1e-6;return k0*(k0-1)/k1
def cap(p,a,b,ra,rb):
    a=np.array(a,np.float32);b=np.array(b,np.float32);d=b-a;t=np.clip(((p-a)@d)/(d@d),0,1);return np.linalg.norm(p-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def su(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def sd(a,b,k):return -su(-a,b,k)
def chain(p,pts,rs,k=.02):
    d=None
    for i in range(len(pts)-1):
        e=cap(p,pts[i],pts[i+1],rs[i],rs[i+1]);d=e if d is None else su(d,e,k)
    return d
def save(n,f,lo,hi,h=.018):
    g=grid(lo,hi,h);d=f(g);v,t,nm,_=marching_cubes(d,0,spacing=(h,)*3);v+=np.array(lo)
    # normals from gradient
    open(f'../web/{n}.bin','wb').write(struct.pack('<II',len(v),len(t))+v.astype('<f4').tobytes()+(-nm if np.sum(nm*(v-v.mean(0)))<0 else nm).astype('<f4').tobytes()+t[:,::-1].astype('<u4').tobytes());print(n,len(v),len(t))
def head(p):
    q=p.copy();q[...,0]=np.abs(q[...,0])
    d=ell(q,(0,0,0),(.60,.52,.52));d=su(d,ell(q,(.22,-.20,.22),(.30,.24,.26)),.15)          # cheeks
    d=su(d,ell(q,(0,-.16,.50),(.13,.09,.12)),.08)                                               # snub nose/muzzle
    d=su(d,ell(q,(.24,.23,.42),(.21,.06,.10)),.09)                                             # brow
    ear=np.minimum(1,1)*chain(q,[(.50,.08,-.02),(.78,.20,-.08),(1.04,.40,-.14)],[.17,.12,.015],.06)
    ear=sd(ear,ell(q,(.80,.22,.06),(.22,.10,.10)),.05);d=su(d,ear,.07)
    d=sd(d,ell(q,(.23,.04,.52),(.165,.175,.14)),.05)                                           # eye sockets
    m=np.minimum.reduce([ell(q,(x,-.315+ .30*x*x,.50-.35*x*x),(.045,.016,.12)) for x in np.linspace(0,.22,9)]);d=sd(d,m,.02)        # smile
    return d
def horn(p):
    q=p.copy();q[...,0]=np.abs(q[...,0]);a=np.linspace(0,1,9);pts=[(.26+.20*s-.02*s*s+.10*np.sin(s*2.2),.40+.55*s,-.02-.16*np.sin(s*2.4)) for s in a];d=chain(q,pts,list(.115*(1-a)**.8+.008),.02)
    y=q[...,1];return d+.006*np.sin(y*75)*np.clip((.9-y)*3,0,1)
def torso(p):
    q=p.copy();q[...,0]=np.abs(q[...,0])
    d=ell(q,(0,.42,0),(.46,.50,.42));d=su(d,ell(q,(0,.40,.14),(.36,.36,.36)),.12);d=su(d,ell(q,(0,.88,-.01),(.32,.24,.26)),.18);d=su(d,cap(q,(0,.9,0),(0,1.2,0),.16,.14),.10)
    d=su(d,cap(q,(.24,.20,.08),(.36,.18,.42),.21,.17),.12);d=su(d,ell(q,(.31,.90,0),(.13,.13,.13)),.09);d=su(d,cap(q,(0,.12,-.3),(0,.06,-.55),.12,.065),.1);return d
save('head',head,(-1.2,-.7,-.7),(1.2,.7,.8));save('horn',horn,(-.8,.2,-.5),(.8,1.15,.3),.012);save('torso',torso,(-.7,-.2,-.75),(.7,1.4,.75))
