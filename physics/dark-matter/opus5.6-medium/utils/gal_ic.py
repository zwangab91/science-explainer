# NGC 3198-like disc: masses from SPARC (Lelli+2016), speeds = measured rotation curve
import numpy as np
from scipy.optimize import least_squares
from scipy.special import i0,i1,k0,k1
G=4.30091e-6 # kpc km2/s2/Msun
d=np.genfromtxt('ngc3198.csv',delimiter=',',skip_header=2);R,V,E,Vg,Vd=d[:,:5].T
Vb2=.5*Vd**2+np.sign(Vg)*Vg**2
def expd(M,h,r): y=r/2/h;return 2*G*M/h*y*y*(i0(y)*k0(y)-i1(y)*k1(y))
f=lambda p:np.concatenate([(expd(10**p[0],p[1],R)**.5-.5**.5*Vd)[R>5],(expd(10**p[2],p[3],R)-np.sign(Vg)*Vg**2)[R>5]/60])
s=least_squares(f,[10.3,3.,10.1,12.]).x;Ms,hs,Mg,hg=10**s[0],s[1],10**s[2],s[3]
if __name__=='__main__':
    print('fit stars %.2e h=%.2f gas %.2e h=%.2f'%(Ms,hs,Mg,hg),'catalogue stars',.5*38.28e9,'gas',1.33*10.87e9)
    m=expd(Ms,hs,R)+expd(Mg,hg,R)
    for i in range(6,43,4): print(R[i],V[i],'vis data %.0f model %.0f need x%.1f'%(max(Vb2[i],0)**.5,m[i]**.5,V[i]**2/Vb2[i]))
    print('outer factor with M/L=.5: %.2f, with 1.0: %.2f, .7: %.2f'%tuple(V[-1]**2/(a*Vd[-1]**2+Vg[-1]**2) for a in(.5,1,.7)))
    rng=np.random.default_rng(3)
    def samp(n,h,rmax):
        r=np.linspace(0,rmax,4000);c=np.cumsum(r*np.exp(-r/h));return np.interp(rng.random(n)*c[-1],c,r),1-(1+rmax/h)*np.exp(-rmax/h)
    vc=lambda r:np.interp(r,np.r_[0,R],np.r_[0,np.maximum(V,1)])
    # smooth inner curve: visible matter sets a floor inside 5 kpc
    NS,NG,NT=14000,6000,300000
    out=[]
    for n,h,rm,kind in((NS,hs,22,0),(NG,hg,45,1),(NT,None,None,2)):
        if kind==2:
            a,_=samp(int(n*.8),hs*1.15,24);b,_=samp(n-len(a),9,42);r=np.r_[a,b]
        else: r,fr=samp(n,h,rm)
        th=rng.uniform(0,2*np.pi,n);v=vc(r)
        rr=np.linspace(.05,60,3000);v2=vc(rr);om=v2/rr;kap=np.sqrt(np.maximum(2*om/rr*np.gradient(rr*rr*om,rr),1e-3))
        sg=G*(Ms/(2*np.pi*hs**2)*np.exp(-r/hs)+Mg/(2*np.pi*hg**2)*np.exp(-r/hg))
        k=np.interp(r,rr,kap);sr=np.clip(1.5*3.36*sg/k,6,45);sr=np.minimum(sr,.35*np.maximum(v,8))
        if kind==1: sr=np.full(n,9.)
        st=sr*k*r/2/np.maximum(v,5);st=np.minimum(st,sr)
        va=np.sqrt(np.maximum(v**2-sr**2*(2*r/hs-1)*.5*(kind!=1),(.6*v)**2)) if kind!=1 else v
        vr=rng.normal(size=n)*sr;vt=va+rng.normal(size=n)*st;z0=.35 if kind!=1 else .15
        z=rng.normal(size=n)*z0;vz=rng.normal(size=n)*np.clip(sr*.4,4,18)
        m=np.full(n,{0:Ms,1:Mg,2:0}[kind]*(1 if kind==2 else fr)/n)
        out.append(np.c_[r*np.cos(th),r*np.sin(th),z,vr*np.cos(th)-vt*np.sin(th),vr*np.sin(th)+vt*np.cos(th),vz,m])
    P=np.concatenate(out).astype('f4');P.tofile('cache/ic.bin')
    # halo: spherical acceleration v2/r that makes up the difference
    rg=np.arange(0,2000)*.1;vb=expd(Ms,hs,np.maximum(rg,.05))+expd(Mg,hg,np.maximum(rg,.05))
    h2=np.maximum(vc(np.minimum(rg,44))**2-vb,0);h2[rg>44]=h2[440];h2*=np.clip(rg/3,0,1)**.5
    h2.astype('f4').tofile('cache/halo.bin');print(len(P))
