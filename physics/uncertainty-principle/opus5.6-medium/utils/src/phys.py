# All physics tables used by the film. python3 phys.py laser|atom|c70|numbers
import numpy as np,sys
hb=1.054571817e-34;h=6.62607015e-34;me=9.1093837e-31;u_=1.66053907e-27
def laser():
    from scipy.fft import fft,ifft,fftfreq
    lam=532e-9;w=2e-3;L=2.0;N=2**17;dx=1e-6;x=(np.arange(N)-N/2)*dx
    A=np.geomspace(4.4e-3,30e-6,112);Z=(np.arange(64)+.5)/64*L
    f=fftfreq(N,dx);X=np.linspace(-60e-3,60e-3,1537);xc=(X[1:]+X[:-1])/2;b=np.digitize(x,X)-1;ok=(b>=0)&(b<1536);cnt=np.bincount(b[ok],minlength=1536)
    T=np.zeros((len(A),64,1536),np.float32);W=np.zeros((len(A),1536),np.float32);fw=[]
    H=[(np.exp(-1j*np.pi*lam*z*f**2)*np.clip((63e-3-abs(lam*z*f))/4e-3,0,1)).astype(np.complex64) for z in list(Z)+[L]]
    pk=[]
    for i,a in enumerate(A):
        u0=np.exp(-x**2/w**2)*np.clip((a/2-abs(x))/dx+.5,0,1);U=fft(u0.astype(np.complex64))
        for j,hh in enumerate(H):
            I=np.abs(ifft(U*hh,workers=4))**2
            if j==64:
                pk.append(I.max());g=I/I.max();q=np.where(g>=.5)[0];fw.append((q[-1]-q[0]+1)*dx)
                # Parseval / energy check
                if i%30==0: print('energy kept',I.sum()/(u0**2).sum())
            r=np.bincount(b[ok],I[ok],minlength=1536)/cnt
            if j==64: W[i]=r
            else: T[i,j]=r
    fw=np.array(fw);pk=np.array(pk)
    for i in range(0,112,8): print('gap %.3f mm  spot FWHM %.2f mm  Fraunhofer %.2f'%(A[i]*1e3,fw[i]*1e3,.886*lam*L/A[i]*1e3))
    print('min spot',fw.min()*1e3,'at gap',A[fw.argmin()]*1e3)
    np.savez('cache/laser.npz',A=A,W=(W/pk[:,None]).astype('f4'),T=(T/pk[:,None,None]).astype('f2'),fw=fw,pk=pk)
def atom():
    # hydrogen, l=0: u=r*psi; atomic units. Start: 1s compressed by s, then released (Crank-Nicolson)
    from scipy.linalg import solve_banded
    s=2.5;dr=.02;R=160.;r=np.arange(1,int(R/dr))*dr;dt=.01
    def run(dt,nt,every):
        u=(2*s**1.5*r*np.exp(-s*r)).astype(complex);V=-1/r-1j*np.where(r>110,((r-110)/50)**2*1.,0)
        d=1/dr**2+V;o=-.5/dr**2;ab=np.zeros((3,len(r)),complex);ab[0,1:]=1j*dt/2*o;ab[2,:-1]=1j*dt/2*o;ab[1]=1+1j*dt/2*d;out=[];g=2*r*np.exp(-r)
        for n in range(nt+1):
            if n%every==0: out.append(np.abs(u)**2);
            if n in(0,nt): 
                Hu=d*u;Hu[1:]+=o*u[:-1];Hu[:-1]+=o*u[1:];print('t',n*dt,'norm',(abs(u)**2).sum()*dr,'E eV',(u.conj()*Hu).sum().real*dr*27.2114,'overlap 1s',abs((g*u).sum()*dr)**2)
            b=(1-1j*dt/2*d)*u;b[1:]-=1j*dt/2*o*u[:-1];b[:-1]-=1j*dt/2*o*u[1:];u=solve_banded((1,1),ab,b)
        return np.array(out)
    P=run(dt,2400,10)
    print('theory E',13.6057*(s*s-2*s),'overlap',(2*np.sqrt(s)/(1+s))**6)
    # project density to 2-D column: S(b)=2 int rho dl,  rho=|u|^2/(4 pi r^2)
    b=np.linspace(0,14,420);l=np.linspace(0,40,1600);dl=l[1]-l[0];rr=np.sqrt(b[:,None]**2+l**2)
    S=np.array([2*np.interp(rr,r,p/(4*np.pi*r**2)).sum(1)*dl for p in P]);print(S.shape)
    b1=2*np.interp(rr,r,np.exp(-2*r)/np.pi).sum(1)*dl
    np.savez('cache/atom.npz',S=S.astype('f4'),b=b,dt=dt*10,s=s)
def c70():
    from scipy.spatial import ConvexHull;from scipy.optimize import minimize
    p=(1+5**.5)/2;V=[]
    for a in((0,1,3*p),(1,2+p,2*p),(p,2,2*p+1)):
        for sg in np.ndindex(2,2,2):
            v=np.array(a)*(1-2*np.array(sg))
            for k in range(3): V.append(np.roll(v,k))
    V=np.unique(np.round(V,6),axis=0)*.71;assert len(V)==60
    ax=np.array([0,1,p]);ax=ax/np.linalg.norm(ax);
    e1=np.cross(ax,[1,0,0]);e1/=np.linalg.norm(e1);e2=np.cross(ax,e1);Q=V@np.array([e1,e2,ax]).T
    z=Q[:,2]
    top=Q[z>1e-3]
    if len(top)!=30: raise SystemExit(('half',len(top),sorted(np.round(z,2))))
    lo=top[np.argsort(top[:,2])[:10]];ph=np.arctan2(lo[:,1],lo[:,0]);rad=np.hypot(lo[:,0],lo[:,1]).mean()
    T=top+[0,0,1.25];B=T*[1,1,-1];belt=np.c_[rad*1.04*np.cos(ph),rad*1.04*np.sin(ph),0*ph];P=np.r_[T,B,belt]
    # bonds: known topology from distances in halves + belt links
    E=[(i,j) for i in range(30) for j in range(i) if np.linalg.norm(T[i]-T[j])<1.6];E+=[(i+30,j+30) for i,j in E]
    li=np.argsort(top[:,2])[:10];
    for k,i in enumerate(li): E+=[(60+k,i),(60+k,30+i)]
    o=np.argsort(ph)
    # belt atoms pair across the gaps that the ring above leaves open
    ring={tuple(sorted((a,b))) for a,b in E}
    for k in range(10):
        a,b=o[k],o[(k+1)%10]
        if tuple(sorted((li[a],li[b]))) not in ring: E.append((60+a,60+b))
    E=np.array(E);deg=np.bincount(E.ravel());assert (deg==3).all() and len(E)==105,(deg,len(E))
    nb=[set() for _ in range(70)]
    for a,b in E: nb[a].add(b);nb[b].add(a)
    ang=np.array([(a,b) for c in range(70) for a in nb[c] for b in nb[c] if a<b])
    def f(q):
        q=q.reshape(-1,3);g=np.zeros_like(q);e=0
        for prs,d0,k in((E,1.42,1.),(ang,2.43,.25)):
            d=q[prs[:,0]]-q[prs[:,1]];n=np.linalg.norm(d,axis=1);e+=k*((n-d0)**2).sum();gg=(2*k*(n-d0)/n)[:,None]*d;np.add.at(g,prs[:,0],gg);np.add.at(g,prs[:,1],-gg)
        return e,g.ravel()
    q=minimize(f,P.ravel(),jac=True,method='L-BFGS-B').x.reshape(-1,3);bl=np.linalg.norm(q[E[:,0]]-q[E[:,1]],axis=1)
    print('C70 bonds',bl.min(),bl.max(),'length',np.ptp(q[:,2]),'width',np.ptp(q[:,0]),'(expt 7.96 x 7.12 A)')
    np.savez('cache/c70.npz',q=q,E=E)
def slitmodel():
    # Nairz 2002: beam width at detector. S1=10um, L1=1.13 m, L2=1.33 m, detector 10um FWHM + 3.5um, thermal beam 900 K
    m=840*u_;kT=1.380649e-23*900;v=np.linspace(40,500,120);fv=v**3*np.exp(-m*v**2/2/kT);x=np.linspace(-150,150,6001)*1e-6;out={}
    for a in(1.4e-6,.07e-6):
        s1=np.linspace(-5e-6,5e-6,81);q=np.zeros_like(x)
        cl=np.zeros_like(x)
        for s in s1: c=-s*1.33/1.13;cl+=(abs(x-c)<=a/2*(1+1.33/1.13))
        for vv,ff in zip(v,fv): q+=ff*np.sinc(a*x/(h/m/vv*1.33))**2/(h/m/vv)
        # quantum spread, classical shadow, detector
        g=lambda F:np.exp(-4*np.log(2)*(x/F)**2)
        y=cl/cl.sum()
        for z in(q,g(10e-6),g(3.5e-6)): y=np.convolve(y,z/z.sum(),'same')
        y/=y.max();o=np.where(y>.5)[0];F=(x[o[-1]]-x[o[0]])*1e6;print('slit %.2f um -> width %.1f um'%(a*1e6,F));out[a]=y
    np.savez('cache/slit.npz',x=x*1e6,a=out[1.4e-6],b=out[.07e-6])
def numbers():
    d=1e-10;T=13.8e9*3.156e7;v=hb/2/.058/d;print('tennis ball v',v,'m/s drift since Big Bang um',v*T*1e6);print('electron km/s',hb/2/me/d/1e3)
    for s in(.5,.06,.004,.0003): print('tone sd',s,'s -> pitch sd',1/(4*np.pi*s),'Hz')
for a in sys.argv[1:]: globals()[a]()
