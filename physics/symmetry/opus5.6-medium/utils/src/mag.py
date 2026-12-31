import numpy as np,json
from scipy.special import ellipk,ellipe
import contourpy
a,L=.34,1.25   # one half magnet
z=np.linspace(-11,11,1101); p=np.linspace(0,9,451); Z,P=np.meshgrid(z,p,indexing='ij')
def psi(z0):
    o=np.zeros_like(Z)
    for zc in np.linspace(-L/2,L/2,41)+z0:
        den=(a+P)**2+(Z-zc)**2+1e-4; k2=np.clip(4*a*P/den,0,1-1e-9)
        A=np.zeros_like(Z); ok=P>0
        A[ok]=(np.sqrt(den)*((1-k2/2)*ellipk(k2)-ellipe(k2)))[ok]; o+=A
    return o
dz=z[1]-z[0]; base=psi(0)
def shift(s): 
    i=s/dz; from_=np.arange(len(z))-i; f0=np.floor(from_).astype(int); w=(from_-f0)[:,None]
    g=lambda j: base[np.clip(j,0,len(z)-1)]
    return g(f0)*(1-w)+g(f0+1)*w
def res(c,n=128):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; u=np.linspace(0,d[-1],n); return np.c_[np.interp(u,d,c[:,0]),np.interp(u,d,c[:,1])]
out=[];G=40
P0=shift(-L/2)+shift(L/2); i0=len(z)//2
lev=[float(np.interp(x,p,P0[i0])) for x in (.42,.55,.75,1.0,1.35,1.85,2.6,3.8,5.6)]
for g in np.linspace(0,1.7,G):
    c=L/2+g/2; F=shift(-c)+shift(c); cg=contourpy.contour_generator(p,z,F); fr=[]
    for l in lev:
        ls=[q[:,::-1] for q in cg.lines(min(l,F[np.argmin(abs(z+c))].max()*.93))]   # (z,rho)
        two=[]
        for s in (-c,c):
            best=min(ls,key=lambda q:np.min(np.hypot(q[:,0]-s,q[:,1]-.15)))
            q=best[:-1] if np.allclose(best[0],best[-1]) else best
            # start: rho<a, nearest z=s
            inner=q[:,1]<a*1.02; j=np.argmin(np.abs(q[:,0]-s)+1e3*(~inner)); q=np.roll(q,-j,0); q=np.r_[q,q[:1]]
            if q[5,0]<q[0,0]: q=q[::-1]
            two.append(np.round(res(q),3).tolist())
        fr.append(two)
    out.append(fr)
json.dump(dict(a=a,L=L,gmax=1.7,frames=out),open('assets/mag.json','w')); print(np.array(out).shape)
