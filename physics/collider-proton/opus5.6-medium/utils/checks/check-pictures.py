# independent checks of what the shaders draw (brute-force light travel, no shared code)
import sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+"/../src");sys.path.insert(0,".")
import numpy as np
from sc import *
from scipy.optimize import brentq
# 1 ball: for surface points of a sphere moving at be, solve emission time on the light cone, project; silhouette vs render
for be,xw in((.5,.8),(.95,-1.2)):
    ga=1/np.sqrt(1-be*be);cam=Cam((0,1.6,11.),(0,0,0),30);r=np.sqrt(xw**2+1.6**2+121);tt=xw/be+r
    fb.use();fb.clear(0,0,0,0);rball(cam,be,1,tt,g=1.);im=np.frombuffer(hdr.read(),'f2').reshape(H,W,4)[::-1,:,3]>.5
    R=np.random.default_rng(0);n=R.standard_normal((20000,3));n/=np.linalg.norm(n,axis=1,keepdims=True)
    pts=[]
    for u in n[:4000]:
        f=lambda te:(tt-te)-np.linalg.norm(np.array([u[0]/ga+be*te,u[1],u[2]])-cam.pos)
        te=brentq(f,tt-60/(1-be),tt);pts.append([u[0]/ga+be*te,u[1],u[2]])
    xy,_=cam(np.array(pts));ys,xs=np.where(im);print('ball',be,'render x',xs.min(),xs.max(),'y',ys.min(),ys.max(),'| brute x',xy[:,0].min().round(1),xy[:,0].max().round(1),'y',xy[:,1].min().round(1),xy[:,1].max().round(1))
    fb.use();fb.clear(0,0,0,0);rball(cam,be,0,xw/be,g=1.);ys,xs=np.where(np.frombuffer(hdr.read(),'f2').reshape(H,W,4)[::-1,:,3]>.5);print('  measured w/h',(np.ptp(xs)+1)/(np.ptp(ys)+1),'1/gamma',1/ga)
# 2 aberration: Lorentz transform of photon 4-momenta vs the formula used
for g in(3,7247.36):
    b=np.sqrt(1-1/g**2)
    for tl in(.3,1.5708,2.8):
        E=1;pz=-np.cos(tl);px=-np.sin(tl)  # photon arriving from lab angle tl off the flight direction +z
        E2=g*(E-b*pz);pz2=g*(pz-b*E);th=np.arctan2(-px,-pz2);print('g',g,'lab',tl,'own angle',th,'formula',2*np.arctan(np.tan(tl/2)/(g*(1+b))),'shift',E2,g*(1+b*np.cos(tl)))
# 3 brightness of the dot: visible luminance integral over angle for 20 K (and 5 K) walls, relative to the Sun
from scipy.interpolate import interp1d
Y=interp1d(np.log(bT),np.log(bY+1e-300),fill_value='extrapolate')
for T0 in(5,20):
    g=7247.36;th=np.linspace(1e-7,.01,40001);T=T0*2*g/(1+(g*th)**2);L=np.where(T>320,np.exp(Y(np.log(np.maximum(T,320)))),0);I=np.sum(L*2*np.pi*th)*(th[1]-th[0]);sun=np.pi*.004652**2
    c=np.cumsum(L*th);r=th[np.searchsorted(c,c[-1]*.5)];print(T0,'K: peak luminance / Sun',L[0].round(1),'total light / sunlight',I/sun,'half-light diameter deg',np.degrees(2*r))
