import sys,numpy as np,scipy.fft as sf,json
hb,cl,e0=1.054571817e-34,2.99792458e8,8.8541878128e-12
def ho():
    # ground state of a trapped particle by direct diagonalisation (units hbar=m=w=1)
    x=np.linspace(-9,9,1801);h=x[1]-x[0];from scipy.linalg import eigh_tridiagonal as et
    w,v=et(1/h**2+.5*x**2,-.5/h**2*np.ones(len(x)-1),select='i',select_range=(0,2));p=v[:,0]**2
    sx=np.sqrt((p*x*x).sum());dp=np.gradient(v[:,0],h);sp=np.sqrt((dp**2).sum())
    print('HO levels',w.round(5),'sigma_x',sx,'(1/sqrt2=',.5**.5,') sx*sp',sx*sp)
    m,f=.005,1.;print('5 g marble, 1 Hz bowl: zero-point spread %.1e m'%np.sqrt(hb/(2*m*2*np.pi*f)))
    m,f=6.6e-26,1e5;print('argon-mass atom (40 u), 100 kHz trap: %.1e m'%np.sqrt(hb/(2*m*2*np.pi*f)))
def efield():
    A=lambda a:np.sqrt(hb*cl/(12*np.pi**2*e0*a**4))
    print('rms E, one component, Gaussian probe a=1um: %.3g V/m; a=0.5um: %.3g'%(A(1e-6),A(5e-7)))
    def fields(alist,N,seed):
        rg=np.random.default_rng(seed);am=min(alist);M=int(min(N//2-1,3.6/am/(2*np.pi)));k=np.arange(-M,M+1)*2*np.pi;X,Z=np.meshgrid(k,k,indexing='ij');q2=X**2+Z**2
        acc=[np.zeros(q2.shape,complex) for _ in alist]
        for m in range(-M,M+1):
            ky=2*np.pi*m;k2=q2+ky*ky;k2s=np.where(k2==0,1,k2);amp=np.sqrt(np.sqrt(k2)*.5*(q2/k2s));n=rg.normal(size=q2.shape)+1j*rg.normal(size=q2.shape)
            for i,a in enumerate(alist):acc[i]+=n*amp*np.exp(-k2*a*a/2)
        o=[]
        for F in acc:
            G=np.zeros((N,N),complex);ix=np.arange(-M,M+1)%N;G[np.ix_(ix,ix)]=F;o.append((sf.ifft2(G)*N*N).real)
        return o   # units: hbar c/eps0=1, box=1 ; Var = sum amp^2
    a=.0105;S=[fields([a],512,s)[0] for s in range(12)]
    th=1/np.sqrt(12*np.pi**2)/a**2;print('snapshot rms / analytic:',[round(f.std()/th,3) for f in S][:6]);np.save('fields.npy',np.stack([f/th for f in S]).astype('f4'))
    z=4**(np.arange(9)/8);al=.4/23/z;Zs=fields(list(al),1024,99);r=np.array([f.std() for f in Zs]);print('zoom rms*a^2 (const expected %.5f):'%(1/np.sqrt(12*np.pi**2)),(r*al**2).round(5),' growth x4 zoom:',r[-1]/r[0])
    np.save('zoom.npy',np.stack([f/(1/np.sqrt(12*np.pi**2)/a_**2) for f,a_ in zip(Zs,al)]).astype('f4'))
def pars():
    import camb
    p=camb.set_params(H0=67.36,ombh2=.02237,omch2=.1200,mnu=.06,omk=0,tau=.0544,As=2.1e-9,ns=.9649,lmax=2600);return camb,p
def cmb():
    import healpy as hp
    camb,p=pars();r=camb.get_results(p);D=r.get_cmb_power_spectra(p,CMB_unit='muK')['total'][:,0];l=np.arange(len(D));C=np.zeros(len(D));C[2:]=D[2:]*2*np.pi/(l[2:]*(l[2:]+1.))
    np.random.seed(2015);m=hp.synfast(C[:2049],1024,fwhm=np.radians(7/60),new=True);print('CMB rms %.1f uK -> dT/T = %.2e'%(m.std(),m.std()/2.7255e6))
    W,H=4096,2048;th=(np.arange(H)+.5)/H*np.pi;ph=(np.arange(W)+.5)/W*2*np.pi;T,Ph=np.meshgrid(th,ph,indexing='ij');np.save('sky.npy',hp.get_interp_val(m,T,Ph).astype('f4'))
def nbody():
    import numba as nb,sim_util as U
    camb,p=pars();p.set_matter_power(redshifts=[0.],kmax=30.);r=camb.get_results(p);s8=r.get_sigma8_0();kh,_,pk=r.get_matter_power_spectrum(minkh=1e-4,maxkh=25,npoints=400);pk=pk[0]
    N=128;Lb=100.;Om=.3153;rg=np.random.default_rng(7);H=lambda a:np.sqrt(Om/a**3+1-Om)
    from scipy.integrate import quad
    Dg=lambda a:H(a)*quad(lambda x:(x*H(x))**-3,1e-6,a)[0];D1=Dg(1.);D=lambda a:Dg(a)/D1;fg=lambda a:(np.log(D(a*1.001))-np.log(D(a/1.001)))/(2*np.log(1.001))
    k0=2*np.pi*np.fft.fftfreq(N,1/N);kz=2*np.pi*np.arange(N//2+1);KX,KY,KZ=np.meshgrid(k0,k0,kz,indexing='ij');K2=KX**2+KY**2+KZ**2;K2[0,0,0]=1;K=np.sqrt(K2)
    d=sf.rfftn(rg.normal(size=(N,)*3),workers=4)*np.sqrt(np.interp(K/Lb,kh,pk)*N**3/Lb**3);d[0,0,0]=0
    x8=K/Lb*8;w=3*(np.sin(x8)-x8*np.cos(x8))/x8**3;print('sigma8 theory %.3f, this box %.3f'%(s8[0] if np.ndim(s8) else s8,sf.irfftn(d*w).std()))
    psi=np.stack([sf.irfftn(1j*k/K2*d,workers=4) for k in(KX,KY,KZ)],-1).reshape(-1,3);g=np.stack(np.meshgrid(*[np.arange(N)/N]*3,indexing='ij'),-1).reshape(-1,3)
    ed=np.geomspace(.03,1,101);save=set(np.linspace(0,100,41).round().astype(int));a=ed[0];x=(g+D(a)*psi)%1;P=a**2*H(a)*fg(a)*D(a)*psi;out=[];den=[]
    def acc(x,a):
        rk=sf.rfftn(U.cic(x,N)-1,workers=4);ph=-1.5*Om/a*rk/K2;ph[0,0,0]=0;return U.interp(x,np.stack([-sf.irfftn(1j*k*ph,workers=4) for k in(KX,KY,KZ)]),N),rk
    kick=lambda a,b:quad(lambda s:1/(s*H(s)),a,b)[0];drift=lambda a,b:quad(lambda s:1/(s**3*H(s)),a,b)[0]
    ac,rk=acc(x,a);lo=(K<2*np.pi*3.5);lo[0,0,0]=False;p0=(np.abs(rk[lo])**2).sum()/D(a)**2
    for s in range(101):
        if s in save:
            rs=sf.irfftn(rk*np.exp(-K2/N**2*.6),workers=4);out.append((x%1*65535).astype(np.uint16));den.append(np.log10(np.clip(U.interp(x,rs[None],N)[:,0]+1,.05,None)).astype(np.float16))
        if s in(0,40,70,100):print('a=%.3f large-scale power / linear theory = %.3f'%(a,(np.abs(rk[lo])**2).sum()/D(a)**2/p0),flush=True)
        if s==100:break
        b=ed[s+1];m=np.sqrt(a*b);P+=ac*kick(a,m);x=(x+P*drift(a,b))%1;a=b;ac,rk=acc(x,a);P+=ac*kick(m,b)
    np.save('nb_x.npy',np.stack(out));np.save('nb_d.npy',np.stack(den));print('max log10 density',den[-1].max())
globals()[sys.argv[1]]()
