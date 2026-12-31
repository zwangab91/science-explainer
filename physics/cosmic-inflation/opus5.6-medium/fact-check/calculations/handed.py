# Is the sky map in the film the real sky, and is it the right way round?
# Compares the six cube faces with a printed WMAP 9-year picture (a different satellite), trying all 48 axis orders and signs.
# usage: python handed.py <folder with px,nx,py,ny,pz,nz.png> <wmapV_9yr.png>
import sys,itertools,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
F={k:gf(np.array(Image.open(f'{sys.argv[1]}/{k}.png').convert('L')).astype(float),14) for k in('px','nx','py','ny','pz','nz')}
im=np.array(Image.open(sys.argv[2]).convert('RGB')).astype(float); s=im.sum(2)+1; sig=(im[...,0]+im[...,1]-im[...,2])/s
M=np.array([[-0.0548755604,-0.8734370902,-0.4838350155],[0.4941094279,-0.4448296300,0.7469822445],[-0.8676661490,-0.1980763734,0.4559837762]])
V=[];S=[]
for cx,ra0 in((139.5,0.),(410.,180.)):
    r=133.;y,x=np.mgrid[0:343,0:550];X=(x-cx)/r;Y=-(y-171.5)/r;ok=(X**2+Y**2<.80)&(s>90)
    g=gf(np.where(ok,sig,0),2.)/np.maximum(gf(ok*1.,2.),.2)
    X,Y,g=X[ok],Y[ok],g[ok];Z=np.sqrt(1-X*X-Y*Y)          # east is to the left: +X is toward smaller RA
    d=np.stack([Z,-X,Y],1); a=np.radians(ra0);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
    v=(d@R.T)@M.T;k=np.abs(v[:,2])>.45;V.append(v[k]);S.append(g[k]-g[k].mean())
V=np.concatenate(V);S=np.concatenate(S)
def samp(D):   # OpenGL cube lookup, the same convention as the film's renderer
    x,y,z=D.T;a=np.abs(D);m=a.argmax(1);o=np.zeros(len(D))
    for ax,sg,n in((0,1,'px'),(0,-1,'nx'),(1,1,'py'),(1,-1,'ny'),(2,1,'pz'),(2,-1,'nz')):
        k=(m==ax)&(np.sign(D[:,ax])==sg);A=a[k,ax]
        sc={'px':-z,'nx':z,'py':x,'ny':x,'pz':x,'nz':-x}[n][k]/A;tc={'px':-y,'nx':-y,'py':z,'ny':-z,'pz':-y,'nz':-y}[n][k]/A
        o[k]=F[n][((tc+1)/2*1023).astype(int),((sc+1)/2*1023).astype(int)]
    return o
res=[]
for p in itertools.permutations(range(3)):
    for sg in itertools.product((1,-1),repeat=3):
        Q=np.zeros((3,3));Q[range(3),p]=sg;res.append((np.corrcoef(samp(V@Q.T),S)[0,1],round(np.linalg.det(Q)),p,sg))
res.sort(reverse=True)
for r in res[:4]:print('correlation %.2f  %s  axes %s signs %s'%(r[0],'as seen on the sky' if r[1]>0 else 'MIRRORED',r[2],r[3]))
# Control: is the printed WMAP picture read the right way round? The bright Milky Way band must fall at galactic latitude 0.
for name,e in(('east to the left (as read above)',-1),('east to the right',1)):
    B=[];C=[]
    for cx,ra0 in((139.5,0.),(410.,180.)):
        y,x=np.mgrid[0:343,0:550];X=(x-cx)/133.;Y=-(y-171.5)/133.;ok=(X**2+Y**2<.80)&(s>90);X,Y,g=X[ok],Y[ok],sig[ok];Z=np.sqrt(1-X*X-Y*Y)
        a=np.radians(ra0);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);v=(np.stack([Z,e*X,Y],1)@R.T)@M.T;B.append(v[:,2]);C.append(g)
    b=np.abs(np.concatenate(B));g=np.concatenate(C);print('control, %s: mean colour index within 5 deg of the plane %.2f, elsewhere %.2f'%(name,g[b<.087].mean(),g[b>.3].mean()))
