import numpy as np
# 1. independent transmission: strip with hard walls, Peierls phase, recursive Green's function, flaw at the edge
def T(B,W=60,L=70,EF=None,flaw=None,seed=0,rnd=0.):
    # lattice a; field B = flux/2pi per plaquette phase; t=1; onsite 4
    j=np.arange(W);H1=np.eye(W,k=1)+np.eye(W,k=-1)
    ph=np.exp(1j*B*j);Hop=-np.diag(ph)      # x-hop
    H0=4*np.eye(W)-H1
    E=EF+1e-9j
    # surface GF by decimation
    def surf(tau):
        a=tau.copy();b=tau.conj().T.copy();e=H0.astype(complex);es=H0.astype(complex);I=np.eye(W)
        for _ in range(60):
            g=np.linalg.inv(E*I-e);es=es+a@g@b;e=e+a@g@b+b@g@a;a=a@g@a;b=b@g@b
            if abs(a).max()+abs(b).max()<1e-13:break
        return np.linalg.inv(E*I-es)
    # lead right: hop from slice n to n+1 = Hop ; H_{n+1,n}=Hop, H_{n,n+1}=Hop^+
    gR=surf(Hop.conj().T);gL=surf(Hop)
    SL=Hop@gL@Hop.conj().T;SR=Hop.conj().T@gR@Hop
    GL=1j*(SL-SL.conj().T);GR=1j*(SR-SR.conj().T)
    rg=np.random.default_rng(seed)
    g=None;Gn1=None
    for n in range(L):
        V=np.zeros(W)
        if flaw: 
            for (x0,y0,r,h) in flaw: V+=h*(((n-x0)**2+(j-y0)**2)<r*r)
        V+=rnd*(rg.random(W)-.5)
        S=SL if n==0 else Hop@g@Hop.conj().T
        A=E*np.eye(W)-H0-np.diag(V)-S-(SR if n==L-1 else 0)
        g=np.linalg.inv(A);Gn1=g if n==0 else g@Hop@Gn1
    t=np.trace(GR@Gn1@GL@Gn1.conj().T).real
    return t
wc=.12   # hbar wc in units of t: B phase = wc/2
for B,EF,nm in((.06,.06*2*1.0,'field, 1 lane'),(.06,.06*4,'field, 2 lanes'),(.06,.06*6.0,'field, 3 lanes')):
    print(nm,'clean',round(T(B,EF=EF),5),'flaw at edge',round(T(B,EF=EF,flaw=[(35,3,12,2.)]),5),'random',round(T(B,EF=EF,rnd=.10),5))
for EF in(.05,.12):
    print('no field EF',EF,'clean',round(T(0.,EF=EF),4),'flaw',round(T(0.,EF=EF,flaw=[(35,30,12,2.)]),4),'flaw at edge',round(T(0.,EF=EF,flaw=[(35,3,12,2.)]),4))
