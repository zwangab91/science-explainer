# the vacuum cell: glass box, copper coils, optics. centimetres.
import numpy as np
from ptlib import *
rg=np.random.default_rng(4)
def build():
    P=[];CU=(.95,.42,.20);ST=(.62,.62,.64);BK=(.012,.012,.014);AU=(1.,.72,.32);y0=11.
    b=lambda c,d,m=3,col=BK,ro=.35,R=EYE:P.append(prim(0,m,c,d,col,ro,R));cy=lambda c,ri,ro_,hh,m=1,col=ST,ro=.22,R=YUP,ex=():P.append(prim(1,m,c,(ri,ro_,hh),col,ro,R,ex))
    X=np.stack([[0,0,1.],[0,1,0],[-1,0,0]],1)
    # glass cell: outer + inner box
    P.append(prim(0,2,(0,y0,0),(6,1.25,1.25)));P.append(prim(0,2,(0,y0,0),(5.8,1.02,1.02)))
    # metal flange and tube on the left
    cy((-6.55,y0,0),0,1.9,.5,R=X);cy((-7.5,y0,0),0,3.4,.45,R=X);cy((-8.45,y0,0),0,3.4,.45,R=X,ro=.18);cy((-14,y0,0),0,1.9,5.2,R=X,ro=.25)
    for k in range(8):
        a=k*np.pi/4+.39;cy((-6.95,y0+2.75*np.cos(a),2.75*np.sin(a)),0,.36,.22,R=X,ro=.3)
    # coils above and below
    for s in(-1,1):
        cy((0,y0+s*3.1,0),2.3,4.3,.85,5,CU,.26,ex=(.2,))
        cy((0,y0+s*4.15,0),2.0,4.7,.18,3,BK,.3);cy((0,y0+s*2.08,0),2.25,4.4,.10,3,BK,.3)
        for a in(.6,2.54,3.74,5.68): cy((4.35*np.cos(a),y0+s*4.45,4.35*np.sin(a)),0,.22,.15)
    for a in(-2.3,-.84): cy((5.1*np.cos(a),y0/2+2.2,5.1*np.sin(a)),0,.42,y0/2+2.2,ro=.3)
    # optics around the table
    def post(x,z,ang,h=y0,kind=0,sz=1.27):
        R=np.stack([[np.cos(ang),0,-np.sin(ang)],[0,1,0],[np.sin(ang),0,np.cos(ang)]],1)
        cy((x,(h-sz)/2-.3,z),0,.62,(h-sz)/2-.3,ro=.28);cy((x,.6,z),0,1.4,.6,3,BK,.4)
        if kind==0: cy((x,h,z),sz,sz+.45,.55,3,BK,.32,R);P.append(prim(1,2,(x,h,z),(0,sz,.18),R=R))
        elif kind==1: b((x,h,z),(sz+.7,sz+.7,.45),R=R);cy(np.array([x,h,z])+R[:,2]*.5,0,sz,.12,1,AU,.05,R)
        else: b((x,h,z),(2.2,1.6,3.2),3,(.02,.022,.03),.3,R)
    for x,z,a,k in((9,-9,-.785,0),(13.5,-13.5,-.785,1),(-10,-12,.785,0),(-15,-17,.785,1),(18,-6,-1.2,1),(3,-24,.2,2),(-6,-22,.1,0),(11,-24,.5,1),(24,-18,-.9,2),(-22,-9,1.,1),(20,-26,-.4,0),(-16,-28,.4,2),(28,-9,-1.3,0)): post(x,z,a,kind=k,h=y0+(0 if k<2 else rg.uniform(-4,-1)))
    return np.array(P),y0
PR,Y0=build();CEN=np.array([0,Y0,0])
LI=[light((-8,34,6),(9,0,0),(0,0,4),(5.2,5.8,7.0)),light((26,20,-34),(0,7,0),(5,0,5),(1.4,2.6,5.0)),light((-34,18,-26),(0,8,0),(4,0,-5),(5.0,2.2,.9)),light((14,22,26),(5,0,-3),(0,4,0),(1.0,1.1,1.3))]
ENV=(.004,.005,.008,.012,.016,.026)
RED=np.array([1.,.16,.07])
def glows(sig,bright,beam):
    G=[]
    if bright>0: G.append(glow(CEN,(1,0,0),sig*1.35,sig,RED*bright));G.append(glow(CEN,(1,0,0),sig*.6,sig*.45,np.array([1,.5,.25])*bright*1.3))
    if beam>0:
        for ax in((1,0,-1),(-1,0,-1),(0,1,0)): G.append(glow(CEN,ax,14,.2,RED*beam))
    return G
def frame(az,el,dist,fov,sig,bright,beam,spp=5,seed=0,ap=.28,tgt=(0,0,0),W=1920,H=1080,dim=1.):
    d=np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)])*dist;t=CEN+np.array(tgt);c=cam(t+d,t,fov,ap,dist)
    L=np.array(LI);L[:,9:12]*=dim
    return render(c,PR,L,glows(sig,bright,beam),np.array(ENV)*dim,7,spp,seed,W,H),c
