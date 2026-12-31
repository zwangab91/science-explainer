# photoreal double pendulums. centimetres. pivot at PIV; exact motion from dp.py (metres)
import numpy as np
from ptlib import *
from dp import L1,L2
A1,A2=L1*100,L2*100
BR=(1.,.70,.30);BL=(.16,.42,.95);ST=(.72,.73,.76);DK=(.05,.05,.055)
PIV=np.array([0,0,0.])
def arm(P,a,b,z,w,th,col,ro=.24,mat=1,hole=True):
    """flat bar from a to b (xy), centred at depth z"""
    a=np.asarray(a,float);b=np.asarray(b,float);d=b-a;L=np.hypot(*d);u=d/L;R=np.array([[u[0],-u[1],0],[u[1],u[0],0],[0,0,1]],float);m=(a+b)/2
    P.append(prim(0,mat,(*m,z),(L/2,w,th),col,ro,R))
    for q in(a,b):P.append(prim(1,mat,(*q,z),(0,w,th*1.001),col,ro))
def disc(P,c,z,r,h,col,ro=.2,mat=1,ri=0): P.append(prim(1,mat,(*c,z),(ri,r,h),col,ro))
def one(P,s,z,sg,col,x0=0.,single=False,mw=3.1):
    """s=(th1,th2); z centre depth of upper arm; sg=+1 lower arm toward viewer"""
    p=np.array([x0,0.]);e=p+A1*np.array([np.sin(s[0]),-np.cos(s[0])]);t=e+A2*np.array([np.sin(s[1]),-np.cos(s[1])])
    if single: t=p+(A1+A2)*np.array([np.sin(s[0]),-np.cos(s[0])]);arm(P,p,t,z,.75,.17,ST)
    else:
        arm(P,p,e,z,.85,.2,ST);arm(P,e,t,z+sg*.75,.75,.17,ST)
        P.append(prim(1,5,(*e,z),(0,mw,.42),col,.2,ex=(.24,)));disc(P,e,z,mw*1.012,.14,col,.12);disc(P,e,z+sg*.5,.75,.62,ST,.15);disc(P,e,z+sg*.9,.42,.35,BR,.12)
    zz=z if single else z+sg*.75
    P.append(prim(2,1,(*t,zz),(2.5,0,0),col,.09));disc(P,t,zz,.5,2.62,ST,.15)
def stand(P,x0=0.,zf=3.):
    P.append(prim(1,1,(x0,0,(zf-14)/2),(0,.55,(zf+14)/2),ST,.18));disc(P,(x0,0),zf,.95,.35,BR,.14);disc(P,(x0,0),-13.2,4.2,.8,DK,.3,3);disc(P,(x0,0),-12.2,2.2,.6,BR,.2)
WALL=lambda:prim(0,3,(0,-10,-15),(260,160,1),(.070,.115,.135),.6)
def LIT(k=1.):
    a=np.array
    return [light((-60,75,80),(26,0,14),(0,20,-14),a((8.5,6.9,5.2))*k),light((95,30,60),(0,30,0),(12,0,-18),a((1.3,2.0,3.3))*k),light((0,-10,190),(130,0,0),(0,75,0),a((.13,.14,.17))*k),light((0,100,12),(60,0,0),(0,0,8),a((1.6,1.6,1.7))*k)]
ENVP=(.02,.022,.03,.05,.06,.085)
def pair(sA,sB,kind=0,zA=2.5,zB=-3.,x0=0.,both=True):
    P=[WALL()];stand(P,x0,zA+1.6)
    if both: one(P,sB,zB,1,BL,x0,kind==1)
    one(P,sA,zA,1,BR,x0,kind==1);return np.array(P)
def shot(c,frames,spp=5,seed=0,W=1920,H=1080,k=1.):
    """frames: list of prim arrays inside the shutter"""
    return render(c,np.stack(frames),LIT(k),[],ENVP,-1,spp,seed,W,H)
