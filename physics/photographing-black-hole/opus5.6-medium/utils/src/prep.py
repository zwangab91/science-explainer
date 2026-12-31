import sys,numpy as np;sys.path.insert(0,'/root/w/src')
from img import *
n=48;D='/root/w/data/r_';Is=[np.load(D+f'101_{c}.npz')['I'] for c in('blob','disc','two')]
from scipy.ndimage import shift,gaussian_filter
s=Imager(load('101'),48,110)
# line the three up on their ring centres (absolute position is not measured), then average
def rc(I):
    b=None
    from scipy.ndimage import map_coordinates
    th=np.linspace(0,2*np.pi,120,endpoint=False);r=np.linspace(8,40,120);c0=23.5;px=110/48
    for cy in np.arange(-14,14.1,.5):
        for cx in np.arange(-14,14.1,.5):
            P=map_coordinates(I,[c0+(cy+np.outer(r,np.sin(th)))/px,c0+(cx+np.outer(r,np.cos(th)))/px],order=1);q=r[P.argmax(0)];k=q.std()/q.mean()
            if q.mean()>12 and P.argmax(0).min()>0 and (b is None or k<b[0]):b=(k,cx/px,cy/px,2*q.mean())
    return b
A=[]
for I in Is: b=rc(I);print(b);A.append(np.maximum(shift(I/I.sum(),(-b[2],-b[1]),order=3),0))
av=np.mean(A,0);av*=.6/av.sum();print('mean image ring',ring(s,av.ravel()),'chi before selfcal',end=' ')
s.gains(av.ravel());M=s.A@av.ravel();print((abs(M-s.Vc)**2/s.sv**2).mean())
st={'AA':0,'AP':1,'AZ':2,'JC':3,'LM':4,'PV':5,'SM':6}
row=[(r[2],st[r[3]],st[r[4]],r[5],r[6],V.real,V.imag,abs(e)) for r,V,e in zip(s.o,s.Vc,s.sv)]
row=np.array(sorted(row));np.savez('/root/w/film/cache/eht.npz',av=av,A=np.array(A),row=row,off=np.array([rc(I)[1:3] for I in Is]))
print(row.shape,row[:,0].min(),row[:,0].max());bl=np.hypot(row[:,3],row[:,4])/1e9
for a,b in((2,4),(0,4),(0,5),(3,5),(0,3),(2,3)): k=(row[:,1]==a)&(row[:,2]==b)|(row[:,1]==b)&(row[:,2]==a);print(a,b,k.sum(),bl[k][:3],'fringe uas',206.265/bl[k][:1]/1e0)
