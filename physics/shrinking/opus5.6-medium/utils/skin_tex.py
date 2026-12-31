# skin relief maps in the view plane (x right, y up; cm). L0 whole hand, L1 24 mm patch, L2 3 mm patch, L3 .8mm
import numpy as np,time,scipy.fft as sf
from scipy.ndimage import map_coordinates,gaussian_filter,distance_transform_edt
from scipy.spatial import cKDTree

H=np.load('cache/hand.npz');j=np.stack([H['j'][:,0],-H['j'][:,2],-H['j'][:,1]],1);nm=list(H['names']);J=lambda s:j[nm.index(s)][:2]
r=np.random.default_rng(3)
T=np.array([2.27,11.35])  # target on the index pad
N=3072;X0,Y0=-6.2,-3.2;S=17.2;px=S/N   # 56 um
x=X0+(np.arange(N)+.5)*px;y=Y0+(np.arange(N)+.5)*px;X,Y=np.meshgrid(x,y)
fing=['index-finger','middle-finger','ring-finger','pinky-finger','thumb']
th=np.zeros((N,N));best=np.full((N,N),1e9);crease=np.zeros((N,N));cs=np.zeros((N,N))
noise=lambda s,a:gaussian_filter(r.standard_normal((N//8,N//8)),s).repeat(8,0).repeat(8,1)*a
nz=gaussian_filter(r.standard_normal((N//8,N//8)),14);nz/=nz.std();nz=np.kron(nz,np.ones((8,8)));nz=gaussian_filter(nz,6)
for q in fing:
    P=[J(q+'-phalanx-proximal')]+([J(q+'-phalanx-intermediate')] if q!='thumb' else [])+[J(q+'-phalanx-distal'),J(q+'-tip')]
    d=P[-1]-P[-2];d/=np.linalg.norm(d);n=np.array([d[1],-d[0]]);tipc=P[-1]+d*.0 if q!='index-finger' else T
    u=(X-tipc[0])*n[0]+(Y-tipc[1])*n[1];v=(X-tipc[0])*d[0]+(Y-tipc[1])*d[1];z=u+1j*v
    k=dict(zip(fing,[(.10,.06),(.02,.2),(-.12,.05),(.1,.1),(.05,.18)]))[q]
    c1,c2=k[0]*.5+1j*k[1],-k[0]*.5-1j*k[1];d1,d2=.62-.75j,-.66-.82j
    a=.5*(np.angle((z-c1)/(z-d1))+np.angle((z-c2)/(z-d2)))
    a+=np.arctan2(n[1],n[0])
    base=P[0];ax=P[-1]-base;L=np.linalg.norm(ax);ax/=L;s=np.clip((X-base[0])*ax[0]+(Y-base[1])*ax[1],0,L);dist=np.hypot(X-base[0]-s*ax[0],Y-base[1]-s*ax[1])
    m=dist<best;th[m]=a[m];best[m]=dist[m]
    for i,p in enumerate(P[:-1]):
        for off,am in ((0,1.),(.12,.55),(-.16,.4)):
            uu=(X-p[0])*n[0]+(Y-p[1])*n[1];vv=(X-p[0])*d[0]+(Y-p[1])*d[1]+.05*np.sin(uu*4+i)+.05*nz-off-(.35 if i==0 and q!='thumb' else 0)
            g=am*np.exp(-(vv/.018)**2)*np.exp(-(dist/.75)**6);crease=np.maximum(crease,g);cs=np.maximum(cs,am*np.exp(-(vv/.06)**2)*np.exp(-(dist/.75)**6))
palm=np.clip((best-.75)/.5,0,1);th=th*(1-palm)+palm*(.5*nz+.3*np.sin(X*.6)+.35)
def curve(P,w,am):
    global crease,cs
    P=np.array(P,float);t=np.linspace(0,1,400);b=(1-t)[:,None]**3*P[0]+3*((1-t)**2*t)[:,None]*P[1]+3*((1-t)*t*t)[:,None]*P[2]+t[:,None]**3*P[3];b=b+.02*np.stack([np.sin(t*37),np.sin(t*53)],1)
    d,i=cKDTree(b).query(np.stack([X[::2,::2],Y[::2,::2]],-1).reshape(-1,2));d=d.reshape(N//2,N//2).repeat(2,0).repeat(2,1);tp=np.sin(np.pi*np.clip(t[i],.02,.98)).reshape(N//2,N//2).repeat(2,0).repeat(2,1)**.4
    crease=np.maximum(crease,am*tp*np.exp(-(d/w)**2));cs=np.maximum(cs,am*tp*np.exp(-(d/w/3)**2))
curve([(3.7,1.4),(1.5,1.6),(.6,-.6),(.9,-3.4)],.03,1);curve([(3.7,1.6),(1.5,1.7),(-1,.6),(-2.6,-.9)],.028,.9);curve([(-3.9,1.4),(-1.8,1.0),(-.2,2.0),(.9,3.0)],.028,.95)
# oriented Gabor iteration (SFinGe): ridge period .048 cm
per=.048/px;fx=sf.fftfreq(N);fy=fx[:N];FX,FY=np.meshgrid(sf.rfftfreq(N),fy);K=24
h=gaussian_filter(r.standard_normal((N,N)),1.);thm=np.mod(th,np.pi);filt=[]
f0=1/per;sg=1/(2*np.pi*per*.62)
for k in range(K):
    a=k*np.pi/K+np.pi/2;cx,cy=f0*np.cos(a),f0*np.sin(a);filt.append((np.exp(-((FX-cx)**2+(FY-cy)**2)/2/sg**2)+np.exp(-((FX+cx)**2+(FY+cy)**2)/2/sg**2)).astype('f4'))
kf=thm/np.pi*K;k0=np.floor(kf).astype(int)%K;w=(kf-np.floor(kf)).astype('f4');t0=time.time()
for it in range(9):
    F=sf.rfft2(h.astype("f4"),workers=4);o=np.zeros((N,N),'f4')
    for k in range(K):
        g=sf.irfft2(F*filt[k],s=(N,N),workers=4);o+=np.where(k0==k,(1-w)*g,0)+np.where((k0+1)%K==k,w*g,0)
    h=np.tanh(2.2*o/(np.std(o)+1e-9));print(it,round(time.time()-t0),flush=True)
o=o/np.std(o)
ridge=np.tanh(1.3*o)
np.savez('cache/ridge.npz',ridge=ridge.astype('f4'),crease=crease.astype('f4'),cs=cs.astype('f4'),nz=nz.astype('f4'),raw=o.astype('f4'))
from PIL import Image
Image.fromarray(((ridge*.5+.5)*(1-crease)*255).astype('u1')[::-1]).resize((1536,1536)).save('cache/r.png')
c=int((T[0]-X0)/px),int((T[1]-Y0)/px);Image.fromarray(((ridge*.5+.5)*255).astype('u1')[c[1]-215:c[1]+215,c[0]-215:c[0]+215][::-1]).resize((860,860)).save('cache/rt.png')
