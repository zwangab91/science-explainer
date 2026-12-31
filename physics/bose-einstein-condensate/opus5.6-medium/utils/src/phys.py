import numpy as np
h=6.62607015e-34;hb=h/2/np.pi;kB=1.380649e-23;m=86.909*1.66054e-27;AS=5.3e-9
# ---------- cooling Bose gas in a round trap: exact ideal-gas mode occupations + Thomas-Fermi condensate
class Sea:
    N=2e5;f=60.
    def __init__(s,n=480,half=13.,M=320):
        s.a=np.sqrt(hb/m/(2*np.pi*s.f));s.half=half;s.n=n;s.M=M;x=np.linspace(-half,half,n);P=np.zeros((M,n));P[0]=np.pi**-.25*np.exp(-x*x/2);P[1]=np.sqrt(2)*x*P[0]
        for k in range(2,M): P[k]=np.sqrt(2/k)*x*P[k-1]-np.sqrt((k-1)/k)*P[k-2]
        z=np.zeros(M);z[0]=np.pi**-.25
        for k in range(2,M,2): z[k]=-np.sqrt((k-1)/k)*z[k-2]
        s.P=P.astype('f4');s.r2=(x[None]**2+x[:,None]**2).astype('f4')
        r=np.random.default_rng(11);ev=np.arange(0,M,2);i=np.arange(M);s.E=(i[:,None]+i[None]);s.C=[];s.ev=ev
        for nz in ev: s.C.append(((r.normal(size=(M,M))+1j*r.normal(size=(M,M)))*np.sqrt(.5)*z[nz]*(s.E+nz<M)).astype('c8'))
        j=np.arange(0,4000);s.j=j;s.g=(j+1)*(j+2)/2;s.Tc=s.tc()
    def nex(s,T,mu=0.): e=s.j[1:]-mu;return (s.g[1:]/np.expm1(e/T)).sum()
    def tc(s):
        a,b=1,300
        for _ in range(60):
            c=(a+b)/2;a,b=(c,b) if s.nex(c)<s.N else (a,c)
        return a
    def state(s,T): # T in units of Tc -> kT, mu, N0
        kT=T*s.Tc;n=s.nex(kT)
        if n<s.N: return kT,0.,s.N-n
        a,b=-kT*8,0.
        for _ in range(50):
            c=(a+b)/2;a,b=(c,b) if s.nex(kT,c)<s.N else (a,c)
        return kT,a,1/np.expm1(-a/kT) if a<0 else 0
    def field(s,T,t,wp=.13,Om=2.1):
        kT,mu,N0=s.state(T);A=np.zeros((s.M,s.M),'c8')
        nmax=min(s.M-1,int(6*kT))
        occ=np.zeros(s.M+1);jj=np.arange(1,s.M+1);occ[1:]=np.sqrt(1/np.expm1((jj-mu)/kT));occ=occ.astype('f4')
        for c,nz in zip(s.C,s.ev): A+=c*(occ[np.minimum(s.E+nz,s.M)]*np.exp(-1j*nz*wp*t)).astype('c8')
        ph=np.exp(-1j*np.arange(s.M)*wp*t).astype('c8');A*=ph[:,None]*ph[None]
        th=s.P.T@A@s.P
        R=(15*max(N0,1e-6)*AS/s.a)**.2;n0=max(N0,0)*15/(8*np.pi*R**3)*np.clip(1-s.r2/R**2,0,None)
        c=np.sqrt(n0*(1-np.exp(-6*np.clip(1-s.r2/R**2,0,None)))).astype('f4')
        psi=(th+c)*np.exp(-1j*Om*t);nt=np.exp(-s.r2/2/kT)*(kT/2/np.pi)**1.5*2.612
        return psi.real.astype('f4'),(n0/(n0+nt)).astype('f4'),N0/s.N,T
    def top(s): N0=s.N;R=(15*N0*AS/s.a)**.2;return np.sqrt(N0*15/8/np.pi/R**3)
# ---------- 1995-style time-of-flight pictures: column density after 60 ms, trap first softened 75x (Anderson et al.)
def tof(TnK,N,f0,x):
    wz,wr=2*np.pi*120/75**.5,2*np.pi*120/8**.5/75**.5;t=.06;T=TnK*1e-9/75**.5
    X,Y=np.meshgrid(x,x) # X = tight axis, metres
    sx,sy=[np.sqrt(kB*T/m*(t*t+1/w/w)) for w in(wz,wr)]
    e=np.exp(-X**2/2/sx**2-Y**2/2/sy**2);g=sum(e**k/k**2 for k in range(1,60))/sum(1/k**3 for k in range(1,60));g*=N*(1-f0)/(g.sum()*(x[1]-x[0])**2)
    # condensate: gaussian variational widths, scaling equations for the release
    N0=N*f0;w=np.array([wz,wr,wr]);aho=np.sqrt(hb/m/w)
    if N0>0:
        b=aho.copy();G=np.sqrt(2/np.pi)*hb**2*N0*AS/m**2;acc=lambda b,w:-w*w*b+hb**2/m**2/b**3+G/(b*np.prod(b));v=np.zeros(3)
        for _ in range(200000):
            v=(v+acc(b,w)*2e-5)*.995;b=b+v*2e-5
        v=np.zeros(3)
        for _ in range(6000): v=v+acc(b,w*0)*1e-5;b=b+v*1e-5
        g=g+N0/(np.pi*b[0]*b[1])*np.exp(-X**2/b[0]**2-Y**2/b[1]**2)
        print(TnK,'condensate widths um',b*1e6,'aspect',b[0]/b[1])
    print(TnK,'thermal sigma um',sx*1e6,sy*1e6);return g
if __name__=='__main__':
    s=Sea();print('kTc/hw',s.Tc,'Tc nK',s.Tc*hb*2*np.pi*s.f/kB*1e9);
    for T in(1.2,1,.85,.6,.3): kT,mu,N0=s.state(T);print(T,kT,'states',1/(1-np.exp(-1/kT))**3,'N0/N',N0/s.N,'classical share in lowest',(1-np.exp(-1/kT))**3)
    x=np.linspace(-250e-6,250e-6,500)
    np.save('cache/tof.npy',np.array([tof(260,2e4,0,x),tof(155,9e3,.13,x),tof(50,2.2e3,.93,x)]).astype('f4'))
    import time;t=time.time();r=s.field(.85,3.);print(time.time()-t,abs(r[0]).max(),s.top())
