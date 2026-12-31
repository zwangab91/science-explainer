"""Closed field lines of a uniformly magnetised round bar (radius .42, length 2.4), summed from the current loops it is equivalent to. Saves a/mag.npz"""
import numpy as np, os
from scipy.interpolate import RegularGridInterpolator as RGI
from scipy.special import ellipk,ellipe
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
RM,LM=.42,1.2
def loopB(a,rho,z):  # field of a unit current loop, mu0=1. The bar is a stack of such loops (its surface current), so B is divergence-free everywhere, inside too
    b=np.sqrt((a+rho)**2+z*z); m=np.clip(4*a*rho/b**2,0,1-1e-9); K,E=ellipk(m),ellipe(m); d=(a-rho)**2+z*z; d=np.maximum(d,1e-6)
    Bz=(K+(a*a-rho*rho-z*z)/d*E)/(2*np.pi*b); Br=z/(2*np.pi*np.maximum(rho,1e-6)*b)*(-K+(a*a+rho*rho+z*z)/d*E); return Br,Bz
_g=(np.arange(400)+.5)/400*2*LM-LM
def B(rho,z):
    rho,z=np.asarray(rho,float),np.asarray(z,float); r,s=np.zeros_like(rho),np.zeros_like(rho)
    for z0 in _g: a,b=loopB(RM,rho,z-z0); r+=a; s+=b
    return r*(2*LM/400),s*(2*LM/400)
if __name__=='__main__':
    # Stokes flux function psi(rho,z)=int 2 pi rho Bz; lines are its level curves, so they close exactly
    lines=[]; rs=RM*np.sqrt((np.arange(6)+.5)/6.4)
    for r0 in rs:
        p=np.array([r0,0.]); path=[p]; 
        for k in range(40000):
            ds=.008+.012*np.hypot(p[0],max(abs(p[1])-LM,0)); f=lambda q:(lambda b:np.array(b)/np.hypot(*b))(tuple(float(v) for v in B(np.array(abs(q[0])+1e-9),np.array(q[1]))))
            a=f(p); b=f(p+a*ds/2); q=p+b*ds; path.append(q)
            if p[1]<0<=q[1] and k>20: break
            if q[1]<=0 and p[1]>0: break       # reached the mid-plane outside; mirror the rest
            p=q
        P=np.array(path); w=P[-2:]; t=w[0,1]/(w[0,1]-w[1,1]); P[-1]=w[0]+t*(w[1]-w[0]); M=P[::-1]*[1,-1]; lines.append(np.vstack([P,M[1:]])); print(r0,len(P),'outer radius',P[-1,0])
    np.savez(HERE+'a/mag.npz',*lines)
    # flux through a closed can around one pole
    n=4000; R=.95; z0,z1=.45,2.0; r=(np.arange(n)+.5)/n*R; side=(np.arange(n)+.5)/n*(z1-z0)+z0
    top=(B(r,np.full(n,z1))[1]*2*np.pi*r).sum()*R/n; bot=-(B(r,np.full(n,z0))[1]*2*np.pi*r).sum()*R/n; sd=B(np.full(n,R),side)[0].sum()*(z1-z0)/n*2*np.pi*R; print('can around one pole: top %.5f side %.5f cut through the magnet %.5f sum %.6f'%(top,sd,bot,top+sd+bot))
