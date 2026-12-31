import numpy as np, numba as nb, sys, scipy.fft as sf
rng=np.random.default_rng(7)
def nbody():
    N=128; k0=2*np.pi*np.fft.fftfreq(N,1/N); kz=2*np.pi*np.arange(N//2+1)
    KX,KY,KZ=np.meshgrid(k0,k0,kz,indexing='ij'); K2=KX**2+KY**2+KZ**2; K2[0,0,0]=1; K=np.sqrt(K2)
    Lb=110.; q=K/Lb/0.2   # box 110 Mpc/h, Gamma 0.2 (BBKS CDM shape)
    Tk=np.log(1+2.34*q)/(2.34*q)*(1+3.89*q+(16.1*q)**2+(5.46*q)**3+(6.71*q)**4)**-.25
    d=sf.rfftn(rng.normal(size=(N,N,N)),workers=2)*np.sqrt(K)*Tk; d[0,0,0]=0
    f=sf.irfftn(d,workers=2); d*=1/f.std()  # sigma(cell)=1 at D=1 -> scaled below
    psi=[sf.irfftn(1j*k/K2*d,workers=2) for k in (KX,KY,KZ)]
    g=(np.stack(np.meshgrid(*[np.arange(N)/N]*3,indexing='ij'),-1)).reshape(-1,3)
    psi=np.stack(psi,-1).reshape(-1,3); S8=2.6
    # EdS leapfrog in a, D=a.  x''... use kick/drift with p=a^2 dx/dt, H0=1: 
    a=0.03; x=(g+a*S8*psi)%1; p=a**1.5*S8*psi   # dx/dt=a' psi, a'=a^-1/2 -> p=a^2*a^-.5
    snaps=[(a,x.copy())]; edges=np.geomspace(0.03,1.0,81)
    save=np.linspace(0,80,41).astype(int)
    @nb.njit(fastmath=True)
    def cic(x,N):
        r=np.zeros((N,N,N))
        for i in range(len(x)):
            u=x[i]*N; a=int(u[0]);b=int(u[1]);c=int(u[2]);f,g,h=u[0]-a,u[1]-b,u[2]-c
            for I in (0,1):
              for J in (0,1):
                for M in (0,1):
                  r[(a+I)%N,(b+J)%N,(c+M)%N]+=(f if I else 1-f)*(g if J else 1-g)*(h if M else 1-h)
        return r
    @nb.njit(fastmath=True)
    def interp(x,F,N):
        o=np.zeros((len(x),F.shape[0]))
        for i in range(len(x)):
            u=x[i]*N; a=int(u[0]);b=int(u[1]);c=int(u[2]);f,g,h=u[0]-a,u[1]-b,u[2]-c
            for I in (0,1):
              for J in (0,1):
                for M in (0,1):
                  w=(f if I else 1-f)*(g if J else 1-g)*(h if M else 1-h)
                  for q in range(F.shape[0]): o[i,q]+=w*F[q,(a+I)%N,(b+J)%N,(c+M)%N]
        return o
    def acc(x,a):
        r=cic(x,N)-1; rk=sf.rfftn(r,workers=2); ph=-1.5/a*rk/K2; ph[0,0,0]=0
        F=np.stack([-sf.irfftn(1j*k*ph,workers=2) for k in (KX,KY,KZ)])
        return interp(x,F,N),r
    out=[];den=[];
    for s in range(81):
        ac,r=acc(x,a)
        if s in save:
            rs=sf.irfftn(sf.rfftn(r)*np.exp(-K2/N**2*1.2/2))
            out.append((x*65535).astype(np.uint16)); den.append(np.log10(np.clip(interp(x,rs[None],N)[:,0]+1,.05,None)).astype(np.float16))
        if s==80:break
        a2=edges[s+1]; am=np.sqrt(a*a2)
        t=lambda a:2/3*a**1.5
        p+=ac*(t(am)-t(a)); x=(x+p*(-2*a2**-.5+2*a**-.5))%1; a=a2
        ac,r=acc(x,a); p+=ac*(t(a2)-t(am))
    np.save('nb_x.npy',np.stack(out)); np.save('nb_d.npy',np.stack(den)); print('nbody',np.stack(den)[-1].max())
def atoms():
    @nb.njit(fastmath=True)
    def step(x,v,site,ks,T,rad,h,noise,s0,dt,eps):
        n=len(x);F=np.zeros_like(x)
        for i in range(n):
            for j in range(i):
                d=x[i]-x[j];r2=(d*d).sum()
                if r2<(2.2*s0)**2:
                    q=(s0*s0/max(r2,.45*s0*s0))**3; f=24*eps*(.5*q*q-.5*q)/max(r2,.02)  # min near s0
                    f=max(-6.,min(f,400.)); F[i]+=f*d;F[j]-=f*d
            F[i]-=ks*(x[i]-site[i])
            r=np.hypot(x[i,0],x[i,2])
            if r>rad: F[i,0]-=200*(r-rad)*x[i,0]/r;F[i,2]-=200*(r-rad)*x[i,2]/r
            if x[i,1]<0:F[i,1]-=200*x[i,1]
            if x[i,1]>h:F[i,1]-=200*(x[i,1]-h)
        g=3.
        v[:]=v*np.exp(-g*dt)+F*dt+np.sqrt(2*g*T*dt)*noise
        x+=v*dt
    a=.5; s=[]
    for i in range(-6,7):
        for j in range(0,12):
            for k in range(-6,7):
                if (i+j+k)%2==0:
                    p=np.array([i*a/2**.5,j*a/2**.5,k*a/2**.5])
                    if np.hypot(p[0],p[2])<1.13 and p[1]<1.95:s.append(p)
    site=np.array(s);n=len(site);print('atoms',n)
    res={}
    for name in('ar','he'):
        rg=np.random.default_rng(3);x=site+rg.normal(size=site.shape)*.03;v=np.zeros_like(x);o=[]
        fr=30*26;sub=8
        for f in range(-150,fr):
            u=np.clip(f/(30*7.),0,1); T=.9*(1-u)**1.5 if name=='ar' else .9*(1-u)**1.5+.22
            ks=0 if (name=='he' or u<.45) else 60*((u-.45)/.55)**1.5
            if f<0:T=1.2
            for _ in range(sub): step(x,v,site,ks,T,1.13,2.1,rg.normal(size=x.shape),a*.95 if name=='ar' else a*.93,1/30/sub,.05)
            if f>=0:o.append(x.astype(np.float32).copy())
        res[name]=np.stack(o)
    np.savez('atoms.npz',**res)
def fields():
    N=512;k=np.fft.fftfreq(N,1/N);KX,KY=np.meshgrid(k,k,indexing='ij');K=np.hypot(KX,KY);K[0,0]=1
    F=[]
    for i in range(24):  # independent snapshots: vacuum of a massless field, equal-time P~1/(2k), finite probe size
        w=np.fft.fft2(rng.normal(size=(N,N)))*np.sqrt(1/(2*K))*np.exp(-(K/26)**2); w[0,0]=0
        f=np.fft.ifft2(w).real; F.append(f/f.std())
    np.save('fields.npy',np.stack(F).astype(np.float32))
    N=128;k=np.fft.fftfreq(N,1/N);A,B,C=np.meshgrid(k,k,k,indexing='ij');K=np.sqrt(A*A+B*B+C*C);K[0,0,0]=1
    P=K**-3.0*(1+3.*np.exp(-((K-14)/5)**2)*1+1.2*np.exp(-((K-30)/6)**2))*np.exp(-(K/34)**2)
    w=np.fft.fftn(rng.normal(size=(N,)*3))*np.sqrt(P);w[0,0,0]=0;f=np.fft.ifftn(w).real
    np.save('cmb.npy',(f/f.std()).astype(np.float32))
globals()[sys.argv[1]]()
