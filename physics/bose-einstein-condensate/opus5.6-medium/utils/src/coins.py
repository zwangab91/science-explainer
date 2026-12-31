# coin scenes: every coin is thrown (free fall + spin), lands, shivers and rests. centimetres.
import numpy as np
from ptlib import *
GOLD=np.array([1.,.66,.25]);SILV=np.array([.78,.82,.88]);RC=1.2;HC=.1
def ss(a,b,x): u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
def pose(t,t0,T,face,x,z,ax,turns,yaw=0.,g0=None,prev=1):
    """thrown at t0, first touch at t0+T. face 1=heads. returns pos, rot"""
    base=rot((0,1,0),yaw)@YUP
    def face_R(f): return base if f else rot((0,0,1),np.pi)@base
    if t<=t0: return np.array([x,HC,z]),face_R(prev)
    s=t-t0
    if s<T:
        u=s/T;y=HC+4*(9+0*T)*u*(1-u);n=turns+(0 if face==prev else .5);R=rot(ax,2*np.pi*n*(1-u))@face_R(face);return np.array([x,y,z]),R
    s-=T;A=.16*np.exp(-s*7);th=2*np.pi*(9*s+14*s*s);R=rot((np.cos(th),0,np.sin(th)),A if A>.0008 else 0)@face_R(face)
    y=HC+abs(np.sin(s*22))*.25*np.exp(-s*9)+RC*np.sin(A if A>.0008 else 0);return np.array([x,y,z]),R
def coin(p,R,k=0.,ro=.16): return prim(1,4,p,(0,RC,HC),GOLD*(1-k)+SILV*k,ro,R,ex=(9.,))
LI=[light((-4,36,-18),(34,0,0),(0,8,26),(.54,.46,.36)),light((40,24,4),(0,10,0),(0,0,16),(.28,.36,.52)),light((-6,34,22),(12,0,0),(0,0,5),(1.5,1.4,1.3)),light((-46,14,0),(0,7,0),(0,0,12),(1.6,.8,.32))]
ENV=(.012,.010,.009,.05,.05,.056)
