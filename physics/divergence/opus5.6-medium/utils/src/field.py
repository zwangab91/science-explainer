"""The pond's water. Lengths in units of 25 cm; time is film time (the pond runs 4x faster on screen than in life).
Velocity = swirling background (the curl of a potential, so exactly divergence-free) + a drain in the flat bed (exact flow into a hole in a floor)."""
import numpy as np, json, os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
UNIT=.25; SPEED=4.; Q_L=5.                      # metres per unit, time-lapse factor, drain in litres a second
Q=Q_L/1000/UNIT**3*SPEED                        # units^3 per film second = 1.28
D=np.array([1.37,-.83,0.]); L=24.; HZ=6.; RD=.16
_r=np.random.default_rng(17)
def _modes(n):
    M=[]
    while len(M)<n:
        i,j=_r.integers(-7,8,2); k=np.hypot(i,j)
        if 2<=k<=7: M.append((i,j,_r.uniform(0,6.28),_r.uniform(-.25,.25),_r.choice([-1,1])/k**1.0,_r.uniform(0,.9)))
    return M
MZ,MX,MY=_modes(16),_modes(9),_modes(9); K=2*np.pi/L
def bg(P,t):
    """curl of A=(ax sin(pi z/H), ay sin(pi z/H), az(1-.4 z/H)): zero vertical speed at the bed and at the surface"""
    x,y,z=P[...,0],P[...,1],P[...,2]; u=np.zeros_like(P); f=np.sin(np.pi*z/HZ); fz=np.pi/HZ*np.cos(np.pi*z/HZ); h=1-.4*z/HZ
    for i,j,p,w,a,_ in MZ: s=-np.sin(K*(i*x+j*y)+p+w*t)*a*h; u[...,0]+=s*K*j; u[...,1]-=s*K*i
    for i,j,p,w,a,_ in MX: c=K*(i*x+j*y)+p+w*t; u[...,1]+=.45*a*np.cos(c)*fz; u[...,2]-=-.45*a*np.sin(c)*K*j*f
    for i,j,p,w,a,_ in MY: c=K*(i*x+j*y)+p+w*t; u[...,0]-=.45*a*np.cos(c)*fz; u[...,2]+=-.45*a*np.sin(c)*K*i*f
    return u*BG
BG=1.; BG=.30/np.sqrt((bg(np.random.default_rng(1).uniform(0,1,(20000,3))*[L,L,HZ],0.)**2).sum(1).mean())
def drain(P,q=Q,c=D):
    d=P-c; r=np.linalg.norm(d,axis=-1,keepdims=True); return -q/(2*np.pi)*d/np.maximum(r,1e-9)**3
def vel(P,t): return bg(P,t)+drain(P)
def flux(fun,lo,hi,n=160,parts=False):
    """outflow through the walls of a box, by midpoint rule on each face"""
    lo,hi=np.asarray(lo,float),np.asarray(hi,float); o=[]
    for ax in range(3):
        u,v=[k for k in range(3) if k!=ax]; g=(np.arange(n)+.5)/n; A,B=np.meshgrid(lo[u]+g*(hi[u]-lo[u]),lo[v]+g*(hi[v]-lo[v])); dA=(hi[u]-lo[u])*(hi[v]-lo[v])/n**2
        for s,x in((-1,lo[ax]),(1,hi[ax])): P=np.empty(A.shape+(3,)); P[...,ax]=x; P[...,u]=A; P[...,v]=B; o.append(s*fun(P)[...,ax]*dA)
    o=np.array(o); return (o.sum(),o[o>0].sum(),-o[o<0].sum()) if parts else o.sum()
FPS=24; NP=int(3.0*L*L*HZ); DEN=NP/(L*L*HZ)
def simulate(T,seed=3,t0=0.,sub=4):
    from scipy.stats import qmc
    P=qmc.scale(qmc.Sobol(3,seed=seed).random(NP),[-L/2,-L/2,0],[L/2,L/2,HZ]); r=np.random.default_rng(seed); n=int(T*FPS); O=np.zeros((n,NP,3),'f4'); born=np.zeros((n,NP),bool); h=1/FPS/sub
    for k in range(n):
        O[k]=P; t=t0+k/FPS
        for s in range(sub):
            v=vel(P,t); m=P+v*h/2; v2=vel(m,t+h/2); near=np.linalg.norm(P-D,axis=1)<.5; v2[near]=v[near]; P=P+v2*h; t+=h
            g=np.linalg.norm(P-D,axis=1)<RD
            if g.any(): P[g]=np.c_[r.uniform(-L/2,L/2,(g.sum(),2)),np.full(g.sum(),HZ-.01)]; born[min(k+1,n-1),g]=True   # the inflow far above
        w=np.abs(P[:,:2])>L/2
        if w.any(): b=w.any(1); P[:,:2]=(P[:,:2]+L/2)%L-L/2; born[min(k+1,n-1),b]=True
        P[:,2]=np.clip(P[:,2],.001,HZ-.001)
    return O,born
if __name__=='__main__':
    P=np.random.default_rng(5).uniform([-10,-10,.3],[10,10,5.7],(500,3)); e=1e-4; dv=sum((vel(P+e*np.eye(3)[i],3.)[:,i]-vel(P-e*np.eye(3)[i],3.)[:,i])/(2*e) for i in range(3)); print('largest divergence away from the drain',abs(dv).max())
    for lo,hi in(([-4,-3,0],[0,3,2.4]),([0,-3,0],[4,3,2.4])): print('half',np.array(flux(lambda q:vel(q,60.),lo,hi,400))/Q*Q_L)
