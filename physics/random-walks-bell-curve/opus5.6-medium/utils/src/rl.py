"""Python side of the ray tracer: meshes, materials, lights, camera."""
import ctypes as ct,numpy as np,os
from PIL import Image
from oid import denoise
_l=ct.CDLL(os.path.dirname(os.path.abspath(__file__))+'/rt.so');fp=np.ctypeslib.ndpointer('f4',flags='C');up=np.ctypeslib.ndpointer('u4',flags='C');ip=np.ctypeslib.ndpointer('i4',flags='C');I=ct.c_int
_l.add_mesh.argtypes=[I,fp,fp,fp,I,up];_l.add_tex.argtypes=[I,I,fp];_l.set_tex.argtypes=[I,fp];_l.set_tex.restype=None
_l.render.argtypes=[I,I,I,ct.c_uint64,fp,fp,I,fp,I,fp,fp,ip,I,fp,I,fp,I,fp,fp,fp];_l.render.restype=None
RW,RH=1440,810
GEO={}
def mesh(p,n,uv,ix):
    i=_mesh(p,n,uv,ix);GEO[i]=(np.asarray(p,float),np.asarray(n,float),np.asarray(uv,float),np.asarray(ix)) if len(p)<4000 else None;return i
def _mesh(p,n,uv,ix): return _l.add_mesh(len(p),np.ascontiguousarray(p,'f4'),np.ascontiguousarray(n,'f4'),np.ascontiguousarray(uv,'f4'),len(ix),np.ascontiguousarray(ix,'u4'))
def tex(a):
    a=np.asarray(a,'f4')
    if a.shape[2]==3:a=np.concatenate([a,np.ones(a.shape[:2]+(1,),'f4')],2)
    return _l.add_tex(a.shape[1],a.shape[0],np.ascontiguousarray(a,'f4'))
def lin(c): return (np.asarray(c,float)/255)**2.2
def rbox(sx,sy,sz,r,k=3):
    """box with half sizes and rounded edges"""
    r=min(r,sx*.98,sy*.98,sz*.98);P=[];N=[];T=[];h=np.array([sx,sy,sz]);g=np.concatenate([np.linspace(-1,-1,1),[0]*0])
    m=k+1
    for ax in range(3):
        for s in(-1,1):
            a,b=(ax+1)%3,(ax+2)%3;an=np.linspace(-np.pi/4,0,m)
            def co(h_): # (position inside, bend) rows
                lo=[(-(h_-r),t) for t in an];hi=[((h_-r),-t) for t in an[::-1]];return lo+hi
            A=co(h[a]);B=co(h[b]);base=len(P)
            for u,ta in A:
                for v,tb in B:
                    d=np.zeros(3);d[ax]=s;d[a]=np.tan(ta);d[b]=np.tan(tb);d/=np.linalg.norm(d);c=np.zeros(3);c[ax]=s*(h[ax]-r);c[a]=u;c[b]=v;P.append(c+d*r);N.append(d)
            n=len(B)
            for i in range(len(A)-1):
                for j in range(n-1):
                    q=base+i*n+j;T+=[(q,q+n,q+1),(q+1,q+n,q+n+1)]
    P=np.array(P);return mesh(P,np.array(N),P[:,:2]*0,np.array(T))
def lathe(pr,n=48,smooth=True):
    """profile [(r,y),...] around y; list of segments with own normals (sharp corners)"""
    P=[];N=[];T=[];U=[];th=np.linspace(0,2*np.pi,n+1)
    pr=np.asarray(pr,float);nn=[]
    d=np.diff(pr,axis=0);sn=np.stack([d[:,1],-d[:,0]],1);sn/=np.linalg.norm(sn,axis=1,keepdims=True)+1e-12
    for i in range(len(d)):
        a=sn[i].copy();b=sn[i].copy()
        if i>0 and sn[i]@sn[i-1]>.75:a=sn[i]+sn[i-1]
        if i<len(d)-1 and sn[i]@sn[i+1]>.75:b=sn[i]+sn[i+1]
        a/=np.linalg.norm(a);b/=np.linalg.norm(b);base=len(P)
        for t in th:
            for q,m,v in((pr[i],a,0),(pr[i+1],b,1)):
                P.append((q[0]*np.cos(t),q[1],q[0]*np.sin(t)));N.append((m[0]*np.cos(t),m[1],m[0]*np.sin(t)));U.append((t/6.2831853,v))
        for k in range(n): q=base+2*k;T+=[(q,q+1,q+2),(q+1,q+3,q+2)]
    return mesh(np.array(P),np.array(N),np.array(U),np.array(T))
def plane(sx,sz): return mesh([(-sx,0,-sz),(sx,0,-sz),(-sx,0,sz),(sx,0,sz)],[(0,1,0)]*4,[(0,1),(1,1),(0,0),(1,0)],[(0,2,1),(1,2,3)])
def mat(ty,c=(1,1,1),ro=.4,coat=1.,tx=-1,*ex): v=[ty,*c,ro,coat,tx,*ex];return np.array(v+[0]*(14-len(v)),'f4')
def M(pos=(0,0,0),R=None,s=1.): 
    A=np.eye(3) if R is None else np.asarray(R,float);A=A*np.asarray(s,float);return np.concatenate([A,np.asarray(pos,float).reshape(3,1)],1).ravel()
def inst(me,ma,m0,m1=None): return np.concatenate([[me,ma],m0,m0 if m1 is None else m1]).astype('f4')
def rot(ax,a):
    ax=np.asarray(ax,float);ax=ax/np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def cam(pos,tgt,fov,ap=0.,foc=None,clamp=8,up=(0,1,0)):
    p=np.array(pos,float);f=np.array(tgt,float)-p;d=np.linalg.norm(f);f/=d;r=np.cross(f,up);r/=np.linalg.norm(r);u=np.cross(r,f);return np.array([*p,*r,*u,*f,1/np.tan(np.radians(fov/2)),foc or d,ap,clamp],'f4')
def proj(c,P,W=1920,H=1080):
    q=np.asarray(P,float)-c[:3];x,y,z=q@c[3:6],q@c[6:9],q@c[9:12];return W/2+x/z*c[12]*H/2,H/2-y/z*c[12]*H/2,z
def light(c,tgt,w,h,e,vis=0):
    c=np.asarray(c,float);n=np.asarray(tgt,float)-c;n/=np.linalg.norm(n);u=np.cross(n,(0,1,0) if abs(n[1])<.95 else (0,0,-1.));u/=np.linalg.norm(u);v=np.cross(n,u);  # cross(u,v)=n
    if np.cross(u,v)@n<0:v=-v
    return [*c,*(u*w/2),*(v*h/2),*np.broadcast_to(np.asarray(e,float),(3,)),vis]
def genv(z,h,g): return np.array([-1,*z,*h,*g],'f4')
Z4=np.zeros((1,4),'f4');ZI=np.zeros(1,'i4')
def render(c,mats,ins,lights,envv,balls=None,spp=6,seed=0,W=None,H=None,maxb=3,dn=True,up=True):
    """balls=(pos0 (n,4), pos1, mat index)"""
    W=W or RW;H=H or RH;mt=np.ascontiguousarray(np.stack(mats),'f4');it=np.ascontiguousarray(np.stack(ins),'f4');li=np.ascontiguousarray(lights,'f4').reshape(-1,13)
    b0,b1,bm=(Z4,Z4,ZI) if balls is None else (np.ascontiguousarray(balls[0],'f4'),np.ascontiguousarray(balls[1],'f4'),np.ascontiguousarray(balls[2],'i4'));nb=0 if balls is None else len(b0)
    o=np.zeros((H,W,3),'f4');a=o.copy();n=o.copy();e=np.zeros(10,'f4');e[:len(envv)]=envv
    _l.render(W,H,spp,seed+1,c,mt,len(mt),it,len(it),b0,b1,bm,nb,li,len(li),e,maxb,o,a,n)
    if dn:o=denoise(o,a,n)
    return o

def merge(I):
    """join still, rigidly placed pieces that share a material into one mesh each (same picture, faster to trace)"""
    G={}
    for q in I: G.setdefault(int(q[1]),[]).append(q)
    o=[]
    for ma,L in G.items():
        P=[];N=[];U=[];T=[];b=0
        for q in L:
            p,n,uv,ix=GEO[int(q[0])];A=q[2:14].reshape(3,4).astype(float);P.append(p@A[:,:3].T+A[:,3]);N.append(n@A[:,:3].T);U.append(uv);T.append(ix+b);b+=len(p)
        o.append(inst(_mesh(np.concatenate(P),np.concatenate(N),np.concatenate(U),np.concatenate(T)),ma,M()))
    return o
