import sys,numpy as np,scipy.fft as sf,json
def pars():
    import camb
    p=camb.set_params(H0=67.36,ombh2=.02237,omch2=.1200,mnu=.06,omk=0,tau=.0544,As=2.1e-9,ns=.9649,lmax=2600);return camb,p
def nbody():
    import numba as nb,sim_util as U
    camb,p=pars();p.set_matter_power(redshifts=[0.],kmax=30.);r=camb.get_results(p);s8=r.get_sigma8_0();kh,_,pk=r.get_matter_power_spectrum(minkh=1e-4,maxkh=25,npoints=400);pk=pk[0]
    N=160;Lb=100.;Om=.3153;rg=np.random.default_rng(7);H=lambda a:np.sqrt(Om/a**3+1-Om)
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
nbody()
