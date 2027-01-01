# path-traced sets for the nuclear clock film
import numpy as np
from ptlib import *
ST=(.62,.62,.64);BK=(.012,.012,.014);BR=(.95,.62,.26);CU=(.95,.42,.20);VI=np.array([.42,.16,1.25]);WD=(.60,.38,.17)
def axR(d):
    d=np.asarray(d,float);d=d/np.linalg.norm(d);u=np.array([0,1,0.]) if abs(d[1])<.9 else np.array([1,0,0.]);x=np.cross(u,d);x/=np.linalg.norm(x);return np.stack([x,np.cross(d,x),d],1)
def tube(c,ax,ri,ro_,hh,m=1,col=ST,ro=.22,ex=()): return prim(1,m,c,(ri,ro_,hh),col,ro,axR(ax),ex)
Q=1.7            # scene units per millimetre
CR,CL=1.09/2*Q,4.94/2*Q      # the Beijing crystal TS1: 1.09 mm wide, 4.94 mm long
# ---------------- 1. crystal beside a wooden match (square stick, 2.1 mm)
def crystal_set(u,gl,W,H,spp,seed,wide=0.,dim=1.):
    P=[];a=np.array([np.cos(.30),0,-np.sin(.30)]);c0=np.array([0,CR+.01,0.])
    P.append(tube(c0,a,0,CR,CL,2))
    m=np.array([np.cos(-.12),0,-np.sin(-.12)]);w=2.1*Q/2;R=np.stack([m,[0,1,0],np.cross(m,(0,1,0))],1);hd=np.array([-7.2,w,-5.2])
    P.append(prim(0,3,hd+m*(21*Q),(20*Q,w,w),WD,.45,R))
    for k in range(40): z=(k-19.5)/20.;P.append(prim(2,3,hd+m*(z*2.9+.7),(w*1.47*(1-abs(min(z,0))**2.6*.42),0,0),(.42,.03,.018),.6))
    for sy,sz,e in((1,1,4.45),(1,-1,4.3),(-1,1,4.4)): # coating runs along the stick's edges
        k_=R[:,1]*sy*w*.60+R[:,2]*sz*w*.60;P.append(tube(hd+m*(e/2+.5)+k_,m,0,w*.60,e/2-.5,3,(.42,.03,.018),.6));P.append(prim(2,3,hd+m*e+k_,(w*.60,0,0),(.42,.03,.018),.6))
    G=[]
    if gl>0:
        for k in range(5): G.append(glow(c0+a*CL*.36*(k-2),a,1.5,.34,VI*gl*.55))
    L=[light((-22,30,-20),(9,0,0),(0,0,14),np.array((3.4,3.7,4.4))*dim),light((30,16,-26),(0,8,0),(9,0,7),np.array((1.2,2.0,3.8))*dim),light((-34,14,14),(0,7,0),(4,0,8),np.array((2.6,1.7,.9))*dim),light((6,34,26),(8,0,0),(0,5,-6),np.array((1.3,1.3,1.4))*dim)]
    c=cam((-4.+7*u,9.0-1.6*u,21-3.5*u+9*wide),(.8,1.2,-.8),32,.22,np.linalg.norm([-4+7*u,8,21.5-3.5*u+9*wide]))
    return render(c,np.array(P),L,G,np.array((.006,.007,.010,.020,.024,.036))*dim,7,spp,seed,W,H),c
# ---------------- 2. brass pendulum in front of a dark case
def pend_set(th,W,H,spp,seed,u=0.,th0=None):
    pr=[]
    for s in range(spp):
        t=th if th0 is None else th0+(th-th0)*(s+.5)/spp
        d=np.array([np.sin(t),-np.cos(t),0]);p=np.array([0,60.,0]);b=p+d*52;P=[tube(b,(0,0,1),0,6.2,.95,1,BR,.13),tube(b+[0,0,.55],(0,0,1),4.6,5.1,.62,1,BR,.10),tube(b+[0,0,.9],(0,0,1),0,.9,.35,1,ST,.12),tube(p+d*23,d,0,.42,23.5,1,ST,.16),tube(b+d*7.6,d,0,.5,1.5,1,BR,.2)]
        P.append(prim(0,3,(0,30,-9),(34,60,1.),(.085,.030,.012),.22));P.append(prim(0,3,(-21.5,30,0),(1.3,60,8),(.13,.045,.018),.25));P.append(prim(0,3,(21.5,30,0),(1.3,60,8),(.13,.045,.018),.25))
        pr.append(P)
    L=[light((-34,30,60),(16,0,10),(0,16,0),(2.1,1.9,1.6)),light((22,10,95),(26,0,0),(0,20,0),(.9,.8,.65)),light((30,6,30),(0,14,0),(5,0,-6),(.7,1.2,2.4)),light((10,70,26),(12,0,0),(0,0,8),(1.5,1.4,1.3))]
    c=cam((-9+4*u,15.,60-4*u),(4,15.,0),36,.4,60)
    return render(c,np.array(pr),L,[],(.01,.01,.012,.02,.02,.03),8,spp,seed,W,H),c
# ---------------- 3. the crystal in its holder, beam along x
def lab():
    P=[];y=9.;c0=np.array([0,y,0.]);X=(1,0,0)
    P.append(tube(c0,X,0,CR*1.35,CL*1.35,2))
    for s in(-1,1):
        q=c0+np.array([s*CL*1.02,0,0]);P.append(tube(q,X,CR*1.37,CR*2.3,.42,1,CU,.16));P.append(prim(0,1,q+[0,-(CR*2.3+2.4),0],(.42,2.6,.75),CU,.2))
    P.append(prim(0,1,(0,2.6,0),(CL*1.3,.55,2.2),CU,.24));P.append(tube((0,1.1,0),(0,1,0),0,1.3,1.1,1,ST,.25))
    # laser nozzle left, detector right
    P.append(tube(c0+[-19,0,0],X,.95,2.3,5.5,1,ST,.2));P.append(tube(c0+[-13.2,0,0],X,.8,2.75,.5,1,ST,.14))
    P.append(tube((-19,3.2,0),(0,1,0),0,.8,3.6,1,ST,.25));P.append(tube((-19,.5,0),(0,1,0),0,2.4,.5,3,BK,.4))
    P.append(tube(c0+[20,0,0],X,0,3.1,6.,3,BK,.28));P.append(tube(c0+[13.7,0,0],X,2.2,3.3,.5,1,ST,.14));P.append(prim(1,2,c0+[13.7,0,0],(0,2.2,.25),R=axR(X)))
    P.append(tube((20,3.2,0),(0,1,0),0,.8,3.6,1,ST,.25));P.append(tube((20,.5,0),(0,1,0),0,2.4,.5,3,BK,.4))
    return np.array(P)
LB=None
def lab_set(bi,bo,gl,u,ty,W,H,spp,seed,az=0.,dist=34.,dim=1.):
    """bi: beam in, bo: beam out (after the crystal), gl: glow of the nuclei"""
    global LB
    if LB is None: LB=lab()
    c0=np.array([0,9.,0.]);G=[]
    # beam drawn as overlapping short glows so that in and out can differ
    if bi>0:
        for x in np.arange(-12.5,-3.,1.9): G.append(glow(c0+[x,0,0],(1,0,0),1.6,.24,VI*bi*.9))
    for x in np.arange(-3.2,3.3,1.6):
        k=(x+4)/8;v=bi*(1-k)+bo*k
        if v>0: G.append(glow(c0+[x,0,0],(1,0,0),1.5,.24,VI*v*.9))
        if gl>0: G.append(glow(c0+[x,0,0],(1,0,0),1.5,.62,VI*gl*.75))
    if bo>0:
        for x in np.arange(4.2,13.,1.9): G.append(glow(c0+[x,0,0],(1,0,0),1.6,.24,VI*bo*.9))
    L=[light((-18,34,-14),(12,0,0),(0,0,7),np.array((2.7,3.0,3.7))*dim),light((34,18,-26),(0,9,0),(7,0,8),np.array((.8,1.5,3.2))*dim),light((-36,16,16),(0,8,0),(5,0,9),np.array((1.7,1.1,.6))*dim),light((8,30,34),(12,0,0),(0,6,-4),np.array((1.0,1.0,1.1))*dim)]
    c=cam((dist*np.sin(az),12.5+2*u,dist*np.cos(az)),(0,ty,0),33,.28,dist)
    return render(c,LB,L,G,np.array((.004,.005,.008,.014,.017,.027))*dim,7,spp,seed,W,H),c
# ---------------- 4. thorium-229 nucleus: 90 protons, 139 neutrons, stretched 1.22 to 1 (beta2 = 0.22)
CC,AA=1.139,.931
def pack():
    import os
    p='cache/nuc.npz'
    if os.path.exists(p): return dict(np.load(p))
    r=np.random.default_rng(2);n=229;x=r.normal(size=(n,3));x=x/np.linalg.norm(x,axis=1)[:,None]*r.random(n)[:,None]**(1/3)*6
    for k in range(1500):
        d=x[:,None]-x[None];D=np.linalg.norm(d,axis=2)+np.eye(n)*9;o=np.clip(2.-D,0,None);x+=.28*(d/D[...,None]*o[...,None]).sum(1);x-=.006*x/np.array([AA,CC,AA])**2*np.linalg.norm(x/np.array([AA,CC,AA]),axis=1)[:,None]*.35
    typ=np.zeros(n,int);typ[r.permutation(n)[:90]]=1;np.savez(p,x=x,t=typ);return dict(x=x,t=typ)
def nuc_set(ang,dist,W,H,spp,seed,hot=0.,orb=0.,ph=0.,off=(0,0)):
    """orb: 0 lower orbit, 1 upper orbit of the lone neutron; ph its phase. off shifts the view."""
    N=pack();R1=rot((0,1,0),ang)@rot((0,0,1),.42);P=[]
    for v,t in zip(N['x'],N['t']): P.append(prim(2,3,R1@v,(1.03,0,0),(.62,.085,.05) if t else (.17,.23,.36),.22))
    G=[]
    if orb>-1:
        inc=.35+.75*orb;rr=7.9;q=np.array([rr*np.cos(ph)*AA*1.02,rr*np.sin(ph)*np.sin(inc)*CC,rr*np.sin(ph)*np.cos(inc)*AA]);q=R1@q;P.append(prim(2,3,q,(1.08,0,0),(1.,.62,.12),.2));G.append(glow(q,(0,1,0),1.5,1.5,np.array([1.,.55,.12])*(.10+.55*hot)))
    L=[light((-24,26,22),(9,0,5),(0,9,0),(5.0,5.2,5.8)),light((26,6,-22),(0,14,0),(8,0,8),(1.6,2.8,5.8)),light((-24,-14,-18),(0,10,0),(7,0,-8),(3.2,1.6,.7))]
    f=np.array([dist*.96,dist*.18,dist*.2]);f=np.array([0,dist*.16,dist]);c=cam(f+[off[0],off[1],0],(off[0],off[1],0),30,0.,dist)
    return render(c,np.array(P),L,G,(.003,.004,.007,.008,.010,.017),-1,spp,seed,W,H),c
