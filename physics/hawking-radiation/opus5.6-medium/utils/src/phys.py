# First-principles checks: greybody factors (Regge-Wheeler), emitted power, lifetimes, stretched vacuum spectrum.  rs=1 => M=1/2
import numpy as np, json
from paths import ROOT
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
G,c,hb,kB=6.67430e-11,299792458.,1.054571817e-34,1.380649e-23
mP=np.sqrt(hb*c/G);tP=np.sqrt(hb*G/c**5);Ms=1.98841e30;yr=3.15576e7
def gamma(s,l,w,M=1.):
    # transmission through V=f(l(l+1)/r^2+2M(1-s^2)/r^3); start at horizon ingoing, integrate in r
    V=lambda r:(1-2*M/r)*(l*(l+1)/r**2+2*M*(1-s*s)/r**3)
    f=lambda r:1-2*M/r
    r0=2*M*(1+1e-5);r1=max(400*M,60/w)
    def rhs(r,y):
        psi,p=y[0]+1j*y[1],y[2]+1j*y[3]          # p=dpsi/dr*
        d=p/f(r);e=(V(r)-w*w)*psi/f(r);return [d.real,d.imag,e.real,e.imag]
    S=solve_ivp(rhs,(r0,r1),[1,0,0,-w],method='DOP853',rtol=1e-9,atol=1e-11);psi=S.y[0,-1]+1j*S.y[1,-1];p=S.y[2,-1]+1j*S.y[3,-1]
    # match to asymptotic WKB-corrected waves
    k=np.sqrt(w*w-V(r1));Ain=.5*(psi+1j*p/k)
    return w/(k*abs(Ain)**2)
if __name__=='__main__':
    out={};W=np.linspace(.01,1.2,120)   # M w
    for s,name in((1,'photon'),(2,'graviton')):
        P=np.zeros_like(W)
        for l in range(s,s+5):
            g=np.array([gamma(s,l,w) if w>.02*(l) else 0 for w in W]);P+=2*(2*l+1)*g*W/(2*np.pi)/np.expm1(8*np.pi*W)
            if l==s:l0=g
        tot=np.trapezoid(P,W);pk=W[P.argmax()];mean=np.trapezoid(P,W)/np.trapezoid(P/W,W)
        out[name]=dict(P=tot,peak=pk,mean=mean,lam_over_diam=2*np.pi/pk/4,lam_mean_over_diam=2*np.pi/mean/4);print(name,out[name])
        np.save(ROOT+f'/assets/spec_{name}.npy',np.stack([W,P]))
    Pt=out['photon']['P']+out['graviton']['P']
    print('Page: photon 3.3638e-5 graviton 0.3836e-5')
    T=lambda M:hb*c**3/(8*np.pi*G*M*kB);R=lambda M:2*G*M/c**2
    life=lambda M,a:(M/mP)**3/(3*a)*tP
    print('Sun T',T(Ms),'life yr',life(Ms,Pt)/yr,'R',R(Ms));print('30 Msun',life(30*Ms,Pt)/yr)
    print('T=2.725 mass',T(1)/2.725,'kg moon=7.35e22 ; R',R(T(1)/2.725))
    for x in(800,1000,3000,6000):
        M=T(1)/x;print(x,'K: M',M,'R nm',R(M)*1e9)
    A=(45*8.183+13.5*3.3638+7.44+.3836)*1e-5
    for tau in(1,.1):
        M=mP*(tau/tP*3*A)**(1/3);print('last',tau,'s M kg',M,'E J',M*c*c,'Mt',M*c*c/4.184e15,'T',T(M),'R',R(M))
    # still-shining-today mass w/ standard f~1.9..2 (e+-,3nu,photon,grav,some mu,pi/quarks): MacGibbon et al 5.1e14 g
    M=5.1e11;print('PBH',R(M),T(M))
    # vacuum stretched through the horizon : field modes regular in U; outgoing packet late.  Symmetrised spectrum -> (1/2)coth(pi w/kappa)
    rng=np.random.default_rng(1);kap=.5
    # expected number by direct Bogoliubov integral of sampled vacuum: C(u,u')=-1/(4pi) ln (U-U')^2 -> dphi spectrum
    n=4096;du=.05;u=(np.arange(n)-n/2)*du
    d=np.arange(1,n)*du
    C=-kap**2/(16*np.pi)*1/np.sinh(kap*d/2)**2   # <d_u phi d_u' phi> symmetrised, from U=-exp(-kap u)
    Cv=-1/(4*np.pi)/d**2                              # same in ordinary vacuum
    wt=np.linspace(.05,3,40);diff=2*np.array([np.sum((C-Cv)*np.cos(w*d))*du+.5*du*kap**2/(48*np.pi) for w in wt])
    N=2*diff/wt    # S=(w/2)(n+1/2)
    pl=1/np.expm1(2*np.pi*wt/kap);print('stretched vacuum vs Planck n(w):',[(round(a,3),round(b,5),round(q,5)) for a,b,q in zip(wt[::3],N[::3],pl[::3])][:6])
    json.dump(out,open(ROOT+'/assets/phys.json','w'))
