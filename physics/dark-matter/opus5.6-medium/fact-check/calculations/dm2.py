import sys
import json
import numpy as np
from scipy.ndimage import gaussian_filter
S=json.load(open(sys.argv[1]));s=int(round(S['s1']))
L=np.loadtxt(sys.argv[2]+'/cl_log.txt')[s];print('snapshot',s,'log',L)
B=sys.argv[2]+'/'
n=828//12;G=np.memmap(B+'cl_gas.f32','f4','r',shape=(69,300,1000,3))[s];P=np.memmap(B+'cl_pos.f32','f4','r',shape=(69,28330,3))[s]
D=6.;Zg=-3000+(np.arange(1000)+.5)*D;Rg=(np.arange(300)+.5)*D
rho=np.array(G[...,0]);T=np.array(G[...,1])
# projections on (z,y) plane, 12 kpc cells
yy=np.arange(-1200,1201,12.);ll=np.arange(6,1790,12.)
em=np.zeros((len(yy),1000));sg=np.zeros_like(em)
for i,y in enumerate(yy):
    r=np.hypot(y,ll);m=r<1790;j=np.clip((r[m]/D).astype(int),0,299)
    em[i]=(rho[j]**2*np.sqrt(np.maximum(T[j],0))).sum(0)*24;sg[i]=rho[j].sum(0)*24
zb=np.arange(-3000,3001,12.);w=np.where(np.arange(28000)<20000,1.5e5/20000,1.5e4/8000)
H,_,_=np.histogram2d(P[:28000,1],P[:28000,2],bins=(np.arange(-1206,1207,12.),zb),weights=w)
dm=gaussian_filter(H/144.,60/12)
zc=.5*(zb[1:]+zb[:-1]);sgc=sg[:,:].reshape(len(yy),500,2).mean(2);emc=em.reshape(len(yy),500,2).mean(2)
mid=len(yy)//2
def pk(M,lo,hi): 
    k=(zc>lo)&(zc<hi);a=np.where(k,M[mid-8:mid+9].mean(0),-1);return zc[a.argmax()]
split=.5*(L[2]+L[3])
lo,hi=sorted((L[2],L[3]))
print('BCG A,B z:',P[28000,2],P[28260,2],' DM centres(log)',L[2],L[3],' circles at',L[4],L[5])
for nm,M in(('dark',dm),('gas column',gaussian_filter(sgc,3)),('X-ray',gaussian_filter(emc,1))):
    print(nm,'peak near A',pk(M,L[2]-400,L[2]+400),'near B',pk(M,L[3]-300,L[3]+300))
Y,Zz=np.meshgrid(yy,zc,indexing='ij')
gz=pk(gaussian_filter(emc,1),L[2]-400,L[2]+400)
cell=144.
for nm,z0,r in(('A circle 250',L[4],250),('B circle 170',L[5],170),('A 100',L[2],100),('X-ray peak A 100',gz,100),('B 100',L[3],100),('mid 100',split,100)):
    k=np.hypot(Y,Zz-z0)<r;print(nm,'dark %.2e gas %.2e 1e10Msun  ; share of X-ray light %.2f'%(dm[k].sum()*cell,sgc[k].sum()*cell,emc[k].sum()/emc.sum()))
print('axis profile z: dark, gas, xray (norm)')
a=dm[mid-4:mid+5].mean(0);b=sgc[mid-4:mid+5].mean(0);c=emc[mid-4:mid+5].mean(0)
for q in range(-900,901,60):
    i=np.argmin(abs(zc-q-L[2]*0));print(int(zc[i]),'%.3f %.4f %.2f'%(a[i],b[i],c[i]/c.max()),end=' | ')
g=np.memmap(B+'gal0.f16','f2','r',shape=(91,320000,3));print('\nzero snapshots gal0',[i for i in range(0,91,5) if not g[i,20000:20100].any()])
g=np.memmap(B+'gal1.f16','f2','r',shape=(91,320000,3));print('gal1',[i for i in range(0,91,5) if not g[i,20000:20100].any()])
