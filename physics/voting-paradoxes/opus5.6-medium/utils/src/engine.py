import ctypes as ct, numpy as np, os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rt=ct.CDLL(R+"/work/librt.so"); dnl=ct.CDLL(R+"/work/libdn.so"); P=lambda a:a.ctypes.data_as(ct.c_void_p); F=lambda a:np.ascontiguousarray(a,np.float32)
rt.init(); ID={}; TEX={}
#        colour           rough spec kind tint emit
MATS=[(1,1,1,            .55,.8,0,0,0),   # food
      (1,1,1,            .4,.9,1,0,0),    # table
      (1,1,1,            .38,1,2,.0,0),   # wood (skin of dolls, blocks)
      (1,1,1,            .30,1,2,1,0),    # painted coat, colour per person
      (1,1,1,            .22,1,0,0,0),    # gloss
      (1,1,1,            .16,1,0,0,0),    # ceramic
      (.95,.68,.28,      .28,1,4,0,0),    # brass
      (.012,.012,.014,   .12,1,0,0,0),    # black
      (1,1,1,            .40,1,3,0,0),    # printed picture
      (1,1,1,            1,0,5,1,1),      # camera-only glow
      (1,1,1,            .7,.4,6,1,0),   # stone, each side its own shade
      (1,1,1,            .36,1,2,0,0),    # stained wood, hair
      (1,1,1,            .26,1,0,0,0)]    # moist food
_m=F(MATS); rt.set_mats(len(MATS),P(_m))
def mesh(k):
    if k not in ID:
        d=np.load(f"{R}/work/mesh/{k}.npz"); v,n,c,f,m=(np.ascontiguousarray(d[x]) for x in "vncfm"); uv=np.zeros((len(v),2),"f4")
        if (m==8).any(): i=np.unique(f[m==8]); q=v[i,:2]; uv[i]=(q-q.min(0))/(q.max(0)-q.min(0))
        ID[k]=rt.add_mesh(len(v),P(v),P(n),P(uv),P(c),len(f),P(f),P(m))
    return ID[k]
def tex(name,arr):
    if name not in TEX: a=F(arr); TEX[name]=rt.add_tex(a.shape[1],a.shape[0],P(a))
    return TEX[name]
def X(t=(0,0,0),s=1,rz=0,rx=0,ry=0):
    s=np.broadcast_to(np.asarray(s,float),3); cz,sz=np.cos(rz),np.sin(rz);cx,sx=np.cos(rx),np.sin(rx);cy,sy=np.cos(ry),np.sin(ry)
    Q=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
    return np.concatenate([Q*s[None],np.asarray(t,float).reshape(3,1)],1).ravel()
class Scene:
    """one moment: things (key, mesh, transform, tint, glow, texture), lights, sky, camera"""
    def __init__(s): s.o=[];s.bulk=[];s.L=[];s.sky=(.05,)*9;s.cam=None
    def add(s,m,x,tint=(1,1,1),glow=1,tex=-1): s.o.append((mesh(m),tex,x,tint,glow))
    def many(s,m,xs,tints): s.bulk.append((mesh(m),np.asarray(xs),np.asarray(tints)))
    def light(s,p,to,w,h,e,k=0):
        p=np.array(p,float);d=np.array(to,float)-p;d/=np.linalg.norm(d);u=np.cross(d,[0,0,1.]);u/=np.linalg.norm(u)+1e-9;v=np.cross(u,d); s.L.append(np.concatenate([p,u*w/2,-v*h/2,e,[k]]))  # u x v faces the target
    def look(s,p,to,fov,aper=0,focus=None,ortho=None,asp=16/9,roll=0):
        p=np.array(p,float);to=np.array(to,float);f=to-p;D=np.linalg.norm(f);f/=D;r=np.cross(f,[0,0,1.]);r/=np.linalg.norm(r);u=np.cross(r,f)
        if roll: c,q=np.cos(roll),np.sin(roll); r,u=r*c+u*q,u*c-r*q
        hh=ortho/2 if ortho else np.tan(np.radians(fov)/2); s.cam=dict(p=p,f=f,r=r,u=u,hw=hh*asp,hh=hh,ap=aper,fo=focus or D,o=bool(ortho))
    def proj(s,q):   # to 0..1 screen
        c=s.cam; d=np.asarray(q,float)-c["p"]; z=d@c["f"]; k=1 if c["o"] else z; return .5+.5*(d@c["r"])/k/c["hw"], .5-.5*(d@c["u"])/k/c["hh"], z
def render(A,B,W,H,spp,seed,nth=2,depth=3,den=True):
    ids=[(o[0],o[1]) for o in A.o]; xa=[o[2] for o in A.o]; xb=[o[2] for o in B.o]; ti=[o[3] for o in A.o]; gl=[o[4] for o in A.o]
    ids=np.array(ids,np.int32).reshape(-1,2); xa=np.array(xa).reshape(-1,12); xb=np.array(xb).reshape(-1,12); ti=np.array(ti,float).reshape(-1,3); gl=np.array(gl,float)
    for a,b in zip(A.bulk,B.bulk):
        n=len(a[1]); ids=np.concatenate([ids,np.tile(np.array([[a[0],-1]],np.int32),(n,1))]); xa=np.concatenate([xa,a[1]]);xb=np.concatenate([xb,b[1]]);ti=np.concatenate([ti,a[2]]);gl=np.concatenate([gl,np.ones(n)])
    ids=np.ascontiguousarray(ids); xa,xb,ti,gl,L,sk=map(F,(xa,xb,ti,gl,np.array(A.L),tuple(A.sky)+((-1,-1,-1) if len(A.sky)<12 else ()))); rt.set_scene(len(ids),P(ids),P(xa),P(xb),P(ti),P(gl),len(A.L),P(L),P(sk))
    c=A.cam; q=F(np.concatenate([c["p"],c["f"],c["r"],c["u"],[c["hw"],c["hh"],c["ap"],c["fo"],c["o"]]])); rt.set_cam(P(q))
    C,Al,N=(np.zeros((H,W,3),np.float32) for _ in range(3)); rt.render(W,H,spp,depth,ct.c_uint64(seed),nth,P(C),P(Al),P(N))
    if den: dnl.dn(W,H,nth,P(C),P(Al),P(N))
    return C
def tone(c,ex=1.0):
    c=np.maximum(c,0)*ex; a,b,cc,d,e=2.51,.03,2.43,.59,.14; m=np.clip((c*.62*(a*c*.62+b))/(c*.62*(cc*c*.62+d)+e),0,1); return np.where(m<.0031308,12.92*m,1.055*m**(1/2.4)-.055)
