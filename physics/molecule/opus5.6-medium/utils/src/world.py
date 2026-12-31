import numpy as np; from mr import *
def cub(D,f):  # cubic interpolation in frame index
    F=len(D); f=min(max(f,1),F-2.001); i=int(f); t=f-i
    a,b,c,d=(np.asarray(D[min(max(k,0),F-1)],np.float64) for k in(i-1,i,i+1,i+2))
    return .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)*10
def smooth(x,s):
    from scipy.ndimage import gaussian_filter1d as g; return g(x,s,axis=0,mode='nearest')
def sst(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
OCOL=srgb('2e6a86'); HCOL=srgb('c6d8de'); HOT=srgb('ff3d2e')
class Liquid:
    def __init__(s,me):
        s.D=np.load('sim/liquid_film.npy',mmap_mode='r'); s.me=me; s.L=36.; s.Lz=100.; s.n=s.D.shape[1]
        s.traj=np.asarray(s.D[:,me],np.float64)*10   # (F,3,3)
    def at(s,f,center,reach,bulk=False):
        """all molecules (z-up, Å) within periodic reach of center; 'me' is first and never duplicated"""
        P=cub(s.D,f); m=P[s.me].copy(); O=P[:,0]; sh=np.zeros_like(O); L=s.L
        if bulk: keep=(O[:,2]%s.Lz>29.6)&(O[:,2]%s.Lz<61.6); Tz=32.
        else: keep=np.ones(len(O),bool); Tz=s.Lz
        T=np.array([L,L,Tz]); keep[s.me]=False; P=P[keep]; ids=np.where(keep)[0]
        P=P-(T*np.round((P[:,0]-center)/T))[:,None] if not bulk else P-(np.array([L,L,s.Lz])*np.round((P[:,0]-[*center[:2],45.6])/np.array([L,L,s.Lz])))[:,None]
        if bulk: P=P-(np.array([0,0,Tz])*np.round((P[:,0,2:]-center[2])/Tz))[:,None]
        k=int(np.ceil(max(reach-L/2,0)/L)); kz=int(np.ceil(max(reach-Tz/2,0)/Tz)) if bulk else 0
        out=[];ii=[]
        for i in range(-k,k+1):
            for j in range(-k,k+1):
                for q in range(-kz,kz+1):
                    X=P+np.array([i*L,j*L,q*Tz]); g=np.abs(X[:,0]-center).max(1)<reach
                    if not bulk and (i or j): g&=np.abs(P[:,0,2]-45.6)<29   # draw each vapour molecule once
                    out.append(X[g]); ii.append(ids[g])
        return np.concatenate([m[None]]+out),np.concatenate([[s.me]]+ii)
    def speed(s,f,w=5):
        a=int(np.clip(f,w,len(s.D)-w-1)); u=int(a//2*2); v=np.linalg.norm((np.asarray(s.D[u+w,:,0],float)-s.D[u-w,:,0]),axis=1)/(2*w*.008); return v  # nm/ps = km/s
def style(P,you=0,r=(.88,.56)):
    n=len(P); cO=np.tile(OCOL,(n,1));cH=np.tile(HCOL,(n,1));rad=np.tile([r[0],r[1],r[1]],(n,1)).astype(float);em=np.zeros(n)
    if you is not None: cO[you]=YOU_O;cH[you]=YOU_H;em[you]=.25
    return rad,cO,cH,em
def clear(rad,P,cam,tgt,r=2.6,you=0,amt=1.,soft=.9):
    ax=tgt-cam[:3];D=np.linalg.norm(ax);ax=ax/D;q=P[:,0]-cam[:3];t=q@ax;d=np.linalg.norm(q-t[:,None]*ax,axis=1)
    rr=r*np.clip(t/D,0,1)*.9+.3; s=np.where(t<D-1.0,np.clip((d-rr)/soft,0,1),np.where(t<D+1,np.maximum(np.clip((d-rr)/soft,0,1),(t-D+1)/2),1)); s=np.sqrt(np.clip(s,0,1)); s=1-(1-s)*amt; s[you]=1
    rad*=s[:,None]; return rad
def hbonds(P,idx0=None,rmax=2.55,near=None,gain=1.,col=(1.0,.62,.2)):
    """segments H->O acceptor with smooth strength. idx0: only bonds that involve this molecule"""
    from scipy.spatial import cKDTree
    O=P[:,0]; sel=np.arange(len(P)) if near is None else np.where(np.linalg.norm(O-near[0],axis=1)<near[1])[0]
    t=cKDTree(O); S=[];C=[]
    for h in(1,2):
        for a,nb in zip(sel,t.query_ball_point(P[sel,h],rmax)):
            for b in nb:
                if a==b or (idx0 is not None and a!=idx0 and b!=idx0): continue
                v=O[b]-P[a,h]; d=np.linalg.norm(v); u=P[a,h]-O[a]; c=v@u/d/np.linalg.norm(u); s=sst(rmax,1.95,d)*sst(.55,.85,c)
                if s>.02: S.append(np.concatenate([P[a,h]+v/d*.5,O[b]-v/d*.8])); C.append([*(np.array(col)*s*gain),.10])
    return np.array(S).reshape(-1,6),np.array(C).reshape(-1,4)
