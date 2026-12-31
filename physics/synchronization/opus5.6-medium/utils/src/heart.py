# a simple heart from smoothly joined blobs, as a triangle mesh (marching cubes)
import numpy as np
from skimage.measure import marching_cubes
n=110;L=1.7;a=np.linspace(-L,L,n);X,Y,Z=np.meshgrid(a,a,a,indexing='ij')
def ell(c,r,rot=0):
    x,y,z=X-c[0],Y-c[1],Z-c[2];cs,sn=np.cos(rot),np.sin(rot);x,y=cs*x+sn*y,-sn*x+cs*y;k=np.sqrt((x/r[0])**2+(y/r[1])**2+(z/r[2])**2);return (k-1)*min(r)
def cap(p,q,r):
    p,q=np.array(p),np.array(q);d=q-p;t=np.clip(((X-p[0])*d[0]+(Y-p[1])*d[1]+(Z-p[2])*d[2])/(d@d),0,1);return np.sqrt((X-p[0]-t*d[0])**2+(Y-p[1]-t*d[1])**2+(Z-p[2]-t*d[2])**2)-r
def su(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
d=ell((.12,-.35,0),(.62,.95,.58),-.5);d=su(d,ell((-.28,-.12,.18),(.52,.72,.48),-.35),.14);d=su(d,ell((-.55,.48,.05),(.36,.42,.36)),.10);d=su(d,ell((.48,.5,-.22),(.36,.32,.33)),.10)
d=su(d,cap((-.62,.6,-.05),(-.6,1.45,-.1),.15),.07);d=su(d,cap((-.6,.2,-.1),(-.62,-.5,-.25),.13),.05)
P=[(-.08,.35,0),(-.12,.95,.02),(0,1.2,-.02),(.22,1.28,-.12),(.42,1.1,-.25),(.46,.6,-.42)]
for i in range(5):d=su(d,cap(P[i],P[i+1],.185),.05)
for x in(-.06,.12,.28):d=su(d,cap((x,1.2,-.05),(x*1.2,1.6,-.05),.075),.05)
Q=[(-.02,.3,.3),(.16,.75,.26),(.38,.95,.05),(.75,1.0,-.12)]
for i in range(3):d=su(d,cap(Q[i],Q[i+1],.17),.05)
v,f,nn,_=marching_cubes(d,0,spacing=(2*L/(n-1),)*3);v-=L;nn=-nn if (nn*v).sum()<0 else nn
v.astype(np.float32).tofile('web/sim/heart_v.bin');nn.astype(np.float32).tofile('web/sim/heart_n.bin');f.astype(np.uint32).tofile('web/sim/heart_f.bin');print(v.shape,f.shape,v.min(0),v.max(0))
