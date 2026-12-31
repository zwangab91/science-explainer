"""Neutrino oscillation, derived from the Schrodinger equation i dpsi/dL = H psi with
H = U diag(0,d21,d31)/2E U^+ + diag(V,0,0).  Units: km, eV^2, GeV."""
import numpy as np, json
s12,s23,s13,dcp=0.3036,0.470,0.02215,np.radians(212)   # s12: JUNO 2026; rest NuFIT 6.0 (NO, IC24+SK)
d21,d31=7.388e-5,2.513e-3
def U(s12=s12,s23=s23,s13=s13,d=dcp):
    a,b,c=[np.sqrt(1-x) for x in(s12,s23,s13)];p,q,r=map(np.sqrt,(s12,s23,s13));e=np.exp(1j*d)
    return np.array([[1,0,0],[0,b,q],[0,-q,b]])@np.array([[c,0,r/e],[0,1,0],[-r*e,0,c]])@np.array([[a,p,0],[-p,a,0],[0,0,1]])
K=2*1.26693          # phase = K*dm2*L/E (rad)
def H(E,ne=0,anti=False):   # E GeV, ne in mol/cm3 ; returns rad/km
    u=U();u=u.conj() if anti else u
    h=u@np.diag([0,d21,d31])@u.conj().T*K/E
    V=3.8632e-4*ne       # sqrt2 GF ne : 7.6324e-14 eV * ne[mol/cc] -> /hbar c (1.97327e-10 eV km)
    h[0,0]+=(-V if anti else V);return h
def prob(E,L,a,ne=0,anti=False):
    w,v=np.linalg.eigh(H(E,ne,anti));L=np.atleast_1d(L)
    A=np.einsum('bi,li,i->lb',v,np.exp(-1j*np.outer(L,w)),v.conj()[a]);return abs(A)**2
if __name__=='__main__':
    out={}
    # T2K: crust density 2.6 g/cc, Ye .5
    L=np.linspace(0,1200,1201)
    for E in(.55,.6,.65):
        P=prob(E,L,1,1.3);print('T2K E=%.2f at 295 km (e,mu,tau)'%E,P[295].round(3),' first min',L[:700][P[:700,1].argmin()],'returns to',P[300:900,1].max().round(3),'at',300+P[300:900,1].argmax(),'km; vacuum',prob(E,295,1)[0].round(3))
    P=prob(.6,L,1,1.3);out['t2k']=P[:1201:5].round(4).tolist()
    # JUNO-type
    for E in(.002,.003,.004):print('reactor E=%d MeV 180 km'%(E*1e3),prob(E,180,0,1.3,True)[0].round(3),'min dist',np.linspace(1,400,4000)[np.argmin([prob(E,x,0,0,True)[0,0] for x in np.linspace(1,400,4000)])])
    # Sun
    r=np.linspace(0,1,2001);ne=245*np.exp(-10.54*r);ne[r<.1]=np.minimum(ne[r<.1],102.)  # Bahcall fit; central ~102 mol/cc
    f=np.exp(-((r-.046)/.026)**2)*r  # 8B production, peak ~0.045 R (approx)
    f=np.where(r<.15,r**2*np.exp(-(r/.044)**2),0);f/=f.sum();print('mean 8B radius',(f*r).sum())
    def adiab(E,mean=True):
        w0=[];Ps=np.zeros((len(r),3));
        VV=np.array([np.linalg.eigh(H(E,n))[1] for n in ne]);W=(abs(VV)**2)  # r,flav,i
        # production-weighted share of each matter state (phases averaged)
        wt=(f[:,None]*W[:,0,:]).sum(0);return W@wt,wt
    for E in(.0003,.00086,.005,.008,.010,.012):
        P,wt=adiab(E);print('Sun E=%.2f MeV: nu_e at centre %.3f, surface %s ; mass-state weights %s'%(E*1e3,P[0,0],P[-1].round(3),wt.round(3)))
    P,wt=adiab(.010);out['sun']=dict(r=r[::20].round(3).tolist(),P=P[::20].round(4).tolist(),ne=ne[::20].round(3).tolist())
    R=6.957e5;i=[int(np.argmin(abs(P[:,0]-q))) for q in(.9,.5,.35)];print('nu_e falls to .9,.5,.35 at r=',r[i],' -> seconds',r[i]*2.32)
    # direct integration as a check of the adiabatic result, start at r=.045
    E=.010;psi=np.array([1,0,0],complex);x=.045*R;hs=[];n=0
    while x<R:
        q=x/R;h=H(E,min(102,245*np.exp(-10.54*q)));dx=20.;w,v=np.linalg.eigh(h);psi=v@(np.exp(-1j*w*dx)*(v.conj().T@psi));x+=dx;n+=1
        if n%50==0:hs.append((x/R,*abs(psi)**2))
    hs=np.array(hs);m=hs[:,0]>.9;print('direct integration, 10 MeV, from .045R: mean P(e) r>.9:',hs[m,1:].mean(0).round(3),' ripple',hs[m,1].min().round(3),hs[m,1].max().round(3))
    # Homestake
    n37=615e6/165.83*4*6.022e23*.2424;print('Cl-37 atoms %.2e; atoms/day per SNU %.3f; 2.56 SNU=%.2f, 7.6=%.2f, 8.46=%.2f'%(n37,n37*1e-36*86400,*[n37*1e-36*86400*z for z in(2.56,7.6,8.46)]))
    print('SNO CC/NC',1.76/5.09);print('beam depth km',295**2/8/6371,'time ms',295/299.792);print('mass ratio >',510999/.45,'sqrt d31',np.sqrt(d31))
    u=U(s13=1e-12,d=0);v=u[:,1].real;print('pendulum v2',v,'P min',1-4*v[0]**2*(1-v[0]**2));out['v2']=v.tolist()
    json.dump(out,open('/root/w/phys/osc.json','w'))
