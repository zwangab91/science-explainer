# ray-traced sets, centimetres
import numpy as np
from ptlib import *
from ptlib import render as _r
XAX=np.stack([[0,0,1.],[0,1,0],[-1,0,0]],1) # local z -> world -x
NB=(.62,.60,.60);CU=(.95,.42,.20);ST=(.60,.60,.63);BK=(.012,.012,.014);PB=(.30,.31,.35)
def tube(c,ri,ro,hh,m=1,col=ST,rough=.22,R=YUP,ex=()): return prim(1,m,c,(ri,ro,hh),col,rough,R,ex)
def sph(c,r,m=1,col=ST,rough=.2): return prim(2,m,c,(r,0,0),col,rough)
def box(c,d,m=3,col=BK,rough=.35,R=EYE): return prim(0,m,c,d,col,rough,R)
def torus(c,R_,r,m=1,col=CU,rough=.2,R=YUP): return prim(4,m,c,(R_,r,0),col,rough,R)
def R_(pr,c,L,E,mode,spp,seed,s,gl=()): return _r(c,np.array(pr),L,list(gl),np.array(E,'f4'),mode,spp,seed,*s)
# ---------- gravimeter: ball, two coils, simple frame (ball centre at y=6)
BY=6.
def ball_prims():
    P=[sph((0,BY,0),1.27,1,(.86,.85,.85),.10)]
    for y in(-.8,-2.5):
        P.append(tube((0,BY+y,0),1.93,2.17,.20,5,NB,.25,ex=(.055,)))
        for s in(-1,1): P.append(tube((0,BY+y+s*.235,0),1.90,2.27,.035,3,(.05,.05,.055),.3))
    for a in(.5,.5+2.094,.5+4.189):
        P.append(tube((2.45*np.cos(a),BY-2.55,2.45*np.sin(a)),0,.10,2.6,1,(.95,.70,.38),.2))
        for y in(-.8,-2.5): P.append(box((2.33*np.cos(a),BY+y,2.33*np.sin(a)),(.16,.05,.12),1,(.95,.70,.38),.25,rot((0,1,0),-a)))
    P.append(tube((0,BY-5.3,0),0,4.6,.18,1,(.95,.70,.38),.28));P.append(tube((0,BY-5.75,0),0,7.5,.25,1,ST,.3))
    # back shell of the cold can
    for k in range(9):
        a=np.pi*1.06+k*np.pi*.88/8;P.append(box((8.6*np.cos(a),BY,8.6*np.sin(a)),(.12,9,1.62),1,(.13,.14,.17),.36,rot((0,1,0),-a)))
    return P
BP_=ball_prims()
LB=[light((-7,15,7),(3.5,0,1),(0,1.5,-2.5),(7.5,8.2,9.6)),light((9,8,5),(0,3.5,0),(1.4,0,-2.4),(5.5,3.2,1.5)),light((0,1.6,7),(2.5,0,0),(0,.5,-1),(.7,.9,1.5))]
def ballcam(az,el,d,fov=26,tgt=(0,-.55,0)):
    t=np.array([0,BY,0])+tgt;return cam(t+np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)])*d,t,fov,.05,d)
def s_ball(c,s,spp,seed,dim=1.):
    L=np.array(LB);L[:,9:12]*=dim;return R_(BP_,c,L,np.array((.010,.012,.018,.03,.036,.05))*dim,-1,spp,seed,s)
# ---------- copper ring on a dark bench
def ring_prims():
    P=[torus((0,1.5,0),2.5,.2,1,CU,.16,YUP@rot((1,0,0),0))]
    for a in(.6,.6+2.094,.6+4.189): P.append(tube((2.5*np.cos(a),.62,2.5*np.sin(a)),0,.16,.62,3,(.6,.6,.58),.25));P.append(tube((2.5*np.cos(a),1.24,2.5*np.sin(a)),0,.26,.10,3,(.6,.6,.58),.25))
    return P
RP=ring_prims();LR=[light((-9,14,-3),(4,0,0),(0,1.5,3),(6.5,7,8)),light((10,7,-6),(0,3,0),(2,0,2.5),(5,3.2,1.7)),light((0,9,12),(3,0,0),(0,1,-1),(1.2,1.3,1.6))]
def orb(t,az,el,d,fov,ap=.05): t=np.array(t,float);return cam(t+np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)])*d,t,fov,ap,d)
def s_ring(c,s,spp,seed): return R_(RP,c,LR,(.010,.012,.018,.03,.036,.05),8,spp,seed,s)
# ---------- superconducting coil (1963)
SP_=[tube((0,3.2,0),1.7,2.5,2.0,5,NB,.25,ex=(.10,))]+[tube((0,3.2+s*2.12,0),1.6,3.0,.12,3,(.42,.30,.14),.3) for s in(-1,1)]+[tube((0,.5,0),0,3.6,.5,1,ST,.3)]
def s_coil(c,s,spp,seed): return R_(SP_,c,LR,(.010,.012,.018,.03,.036,.05),-1,spp,seed,s)
# ---------- Leiden, 1911: seven mercury U-tubes in a glass flask
def leiden():
    P=[];y0=9.
    HG=(.80,.81,.83)
    for k in range(7):
        x=(k-3)*.62
        for s in(-1,1): P.append(tube((x+s*.14,y0,0),0,.075,2.6,1,HG,.05))
        P.append(torus((x,y0-2.6,0),.14,.075,1,HG,.05,EYE))
        P.append(tube((x+.31 if k<6 else x+.14,y0+2.7,0),0,.05,.35 if k==6 else .05,1,(.95,.5,.3),.2))
        if k<6: P.append(tube((x+.31,y0+2.62,0),0,.05,.17,1,(.95,.5,.3),.2,R=XAX))
    P.append(tube((0,y0-3.4+4.2,0),2.75,2.95,7.2,2));P.append(tube((0,y0-6.35,0),0,2.95,.12,2))
    P.append(tube((0,y0+8.3,0),0,3.5,.35,1,(.95,.68,.34),.18));P.append(tube((0,y0+6,0),0,.12,3.,1,(.95,.68,.34),.2))
    P.append(box((0,y0+2.95,-.02),(2.3,.10,.35),3,(.35,.2,.09),.4));P.append(tube((-1.2,y0+5.6,0),0,.07,2.6,1,ST,.2));P.append(tube((1.2,y0+5.6,0),0,.07,2.6,1,ST,.2))
    P.append(tube((0,1.2,0),0,3.6,1.2,3,(.10,.045,.02),.3));P.append(tube((0,2.5,0),0,3.2,.15,1,(.95,.68,.34),.2))
    for x in(-6.5,6.5): P.append(tube((x,9,-3),0,.28,9,1,(.95,.68,.34),.2))
    P.append(tube((0,17.6,-3),0,.22,6.7,1,(.95,.68,.34),.2,R=XAX))
    P.append(box((0,20,-24),(80,40,.5),3,(.34,.25,.16),.7))
    return P
LP_=leiden();LL=[light((-12,20,4),(3,0,2),(0,4,0),(9,7.4,5.2)),light((13,14,-8),(0,6,0),(3,0,3),(2.2,3.2,5.)),light((0,34,-10),(8,0,0),(0,3,5),(3.2,2.4,1.5))]
def s_leiden(c,s,spp,seed): return R_(LP_,c,LL,(.02,.015,.010,.03,.026,.024),8,spp,seed,s)
# ---------- lead bowl and bar magnet (brim at y=YB)
YB=3.6;_z0=3.4*np.cos(1.02);A_,L_=.3,2.2
def bowl_pr(h,yaw=0.,pit=0.):
    P=[prim(3,1,(0,YB+_z0,0),(3.4,3.7,np.cos(1.02)),PB,.27,YUP)]
    P.append(tube((0,YB+_z0-3.7-.35,0),0,1.0,.55,1,ST,.25));P.append(tube((0,.25,0),0,3.4,.25,1,ST,.3));P.append(tube((0,.9,0),0,.45,.8,1,ST,.25))
    R=rot((0,1,0),yaw)@rot((0,0,1),pit)
    for s,col in((-1,(.05,.12,.42)),(1,(.55,.035,.025))): P.append(prim(1,3,np.array([0,YB+h,0])+R@np.array([s*L_/4,0,0]),(0,A_,L_/4),col,.18,R@np.stack([[0,0,-1.],[0,1,0],[1,0,0]],1)))
    return P
LW=[light((-8,15,5),(3.5,0,1),(0,1.5,-2.5),(8,8.8,10.2)),light((10,8,-5),(0,3.5,0),(2,0,2.4),(5.5,3.4,1.8)),light((3,10,12),(2.5,0,0),(0,1,-1),(1.6,1.7,2.0))]
def s_bowl(c,h,s,spp,seed,yaw=0.,pit=0.): return R_(bowl_pr(h,yaw,pit),c,LW,(.010,.012,.018,.03,.036,.05),7,spp,seed,s)
# ---------- MRI scanner
def mri():
    W=(.80,.81,.83);P=[tube((0,11,-9),4.2,10.5,8,3,W,.22,EYE),tube((0,11,-.85),4.2,5.4,.35,3,(.55,.62,.72),.2,EYE),tube((0,11,-.75),10.2,10.7,.3,3,(.62,.64,.68),.2,EYE)]
    P+=[box((0,7.0,4),(2.6,.35,13),3,(.75,.76,.79),.3),box((0,7.55,4),(2.3,.3,12.5),3,(.10,.16,.26),.5),box((0,3.2,8),(1.9,3.5,5.5),3,W,.3),box((0,3.2,8),(2.05,.12,5.7),3,(.1,.35,.6),.3),box((0,11,-30),(60,40,.5),3,(.32,.36,.40),.6)]
    return P
MP=mri();LM=[light((-16,34,10),(9,0,0),(0,0,7),(3.6,4.0,4.6)),light((18,34,0),(5,0,0),(0,0,9),(3.0,3.0,3.1)),light((0,20,34),(12,0,0),(0,4,0),(.5,.6,.8)),light((0,11,-17.2),(3.4,0,0),(0,3.4,0),(1.5,1.9,2.4))]
def s_mri(c,s,spp,seed): return R_(MP,c,LM,(.05,.055,.065,.11,.12,.14),8,spp,seed,s)
# ---------- atoms in the metal
rg=np.random.default_rng(3);AT=[]
# body-centred cubic, front layers cut away so that the channel (y,z)=(0,1) faces the camera
for i in range(-8,9):
    for j in range(-3,4):
        for k in(0,-1,-2): AT.append((i*2.,j*2.,k*2.))
        for k in(0,-1,-2):
            if i<8 and j<3: AT.append((i*2.+1,j*2.+1,k*2.+1.))
AT=np.array(AT);_ph=rg.uniform(0,6.283,(len(AT),3,2));_w=rg.uniform(3.2,5.2,(len(AT),3,2))
FL=int(np.argmin(np.linalg.norm(AT-np.array([3,1,1.]),axis=1))) # the flaw: one foreign atom
def jig(t,A): return A*np.sin(_w*t+_ph).sum(-1)/2
LA=[light((-14,20,14),(6,0,0),(0,3,-4),(4.2,4.6,5.6)),light((18,4,10),(0,7,0),(3,0,-4),(2.6,1.5,.7)),light((0,-18,6),(9,0,0),(0,0,6),(.3,.4,.7))]
NB=(.40,.425,.47) # niobium: grey, and its atoms do sit in this body-centred pattern
def s_atoms(c,X,s,spp,seed,gl=(),flash=None,flaw=1.,pos=None,dim=1.,base=(.50,.27,.16)):
    P=[]
    for i,x in enumerate(X):
        col=np.array(base);r=.50
        if i==FL and flaw>0: col=col*(1-flaw)+np.array((.05,.22,.20))*flaw;r=.5+.16*flaw
        P.append(prim(2,3,x,(r,0,0),col*np.exp((AT[i,2]-1)*.38),.22))
    L=np.array(LA);L[:,9:12]*=dim
    return R_(P,c,L,np.array((.008,.010,.018,.016,.022,.040))*dim*1.35,-2,spp,seed,s,gl)
