# lanes at the edge from the quantum equations: soft wall, strip in a strong field. H(k)= p_y^2/2 + (k+y)^2/2 + W(y)
import numpy as np
N=1400;Ly=30.;h=Ly/N;y=(np.arange(N)+.5)*h
from scipy.linalg import eigh_tridiagonal
W=lambda y:.5*(.62*np.maximum(9-y,0))**2*.35
def lv(k): return eigh_tridiagonal(1/h**2+(k+y)**2/2+W(y),-np.ones(N-1)/2/h**2,select='i',select_range=(0,4))
ks=np.linspace(-18,2,400);E=np.array([lv(k)[0] for k in ks])
out={}
for NL in(1,2,3,4):
    EF=NL+0.0;r=[]
    for n in range(NL):
        k=np.interp(EF,E[:,n],ks);v=np.interp(k,ks,np.gradient(E[:,n],ks));e,u=lv(k);d=u[:,n]**2/h;r.append((k,v,(d*y).sum()*h,d))
    out[NL]=r;print(NL,[(round(a[0],2),'speed',round(a[1],3),'pos',round(a[2],2),'electrons per length per energy 1/(2pi v)',round(1/2/np.pi/a[1],3),'product*2pi',round(a[1]/a[1],3)) for a in r])
np.savez('cache/lanes.npz',y=y,**{f'd{NL}_{n}':out[NL][n][3] for NL in out for n in range(NL)},**{f'v{NL}':[a[1] for a in out[NL]] for NL in out},**{f'p{NL}':[a[2] for a in out[NL]] for NL in out})
