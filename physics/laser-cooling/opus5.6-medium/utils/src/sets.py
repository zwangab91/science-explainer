# path-traced sets. centimetres.
import numpy as np
from ptlib import *
ST=(.62,.62,.64);BK=(.012,.012,.014);BR=(.95,.62,.26);CU=(.95,.42,.20);NA=np.array([1.,.50,.035]);AU=(1.,.72,.32)
def axR(d):
    d=np.asarray(d,float);d=d/np.linalg.norm(d);u=np.array([0,1,0.]) if abs(d[1])<.9 else np.array([1,0,0.]);x=np.cross(u,d);x/=np.linalg.norm(x);return np.stack([x,np.cross(d,x),d],1)
def tube(c,ax,ri,ro_,hh,m=1,col=ST,ro=.22,ex=()): return prim(1,m,c,(ri,ro_,hh),col,ro,axR(ax),ex)
# ---------------- 1. burning glass
SPOT=np.array([0.,0.,0.])
def burn_set(k,W,H,spp,seed,az=0.):
    """k: 0..1 focus closing in"""
    L=np.array([2.5,17.,2.4])*(1.);n=np.array([-.30,-1.,-.30]);n/=np.linalg.norm(n);sun=-n
    hgt=6.6+3.2*k;C=SPOT-n*hgt/abs(n[1])
    P=[];R=axR(sun);rl=5.
    P.append(prim(3,2,C,(rl,0,0),R=R,ex=(12.,)));P[-1][14]=rl
    P.append(prim(1,1,C,(rl*.985,rl*1.075,.42),BR,.16,R));P.append(prim(1,1,C,(rl*.985,rl*1.045,.62),BR,.16,R))
    hd=np.array([.93,0,-.36]);hd=hd-sun*(hd@sun);hd/=np.linalg.norm(hd)
    P.append(tube(C+hd*7.0,hd,0,.38,1.8,1,BR,.16));P.append(tube(C+hd*8.7,hd,0,.62,.3,1,BR,.16));P.append(tube(C+hd*15.,hd,0,.72,6.2,3,(.05,.012,.006),.15))
    # shadow of the lens rim -> centre at the focus, ellipse
    sg=1.05-.86*k;setca(0,0,rl*1.0/abs(n[1])**0,0,0,sg,min(26.,.9*(1.05/sg)**2),.62*max(0,(k-.72)/.28)**1.5,abs(n[1]))
    D=900.;sr=30.;SU=sun*D;u=np.cross(sun,(0,0,1.));u/=np.linalg.norm(u);v=np.cross(sun,u);E=np.array([1.,.80,.56])*6.2*D*D/(4*sr*sr)
    LI=[light(SU,u*sr,v*sr,E),light((-60,50,-30),(0,18,0),(14,0,-26),(.9,1.15,1.6))]
    c=cam((-13+2*k+az,15.5-1.0*k,31-2.5*k),(1.6,5.0,0),32,.35,np.linalg.norm([12,15,29]))
    im=render(c,np.array(P),LI,[],(.05,.045,.04,.16,.20,.27),8,spp,seed,W,H);setca();return im,c
# ---------------- 2. steel chamber with yellow beams
Y0=19.
def chamber():
    P=[];c0=np.array([0,Y0,0.]);Z=(0,0,1)
    P.append(tube(c0,Z,5.4,7.2,3.0,ro=.24))
    for s in(1,-1):
        P.append(tube(c0+[0,0,s*3.5],Z,4.7,8.0,.55,ro=.2));P.append(tube(c0+[0,0,s*4.12],Z,4.55,5.6,.12,ro=.12));P.append(prim(1,2,c0+[0,0,s*3.8],(0,4.7,.22),R=axR(Z)))
        for k in range(16):
            a=(k+.5)*np.pi/8;P.append(tube(c0+[7.0*np.cos(a),7.0*np.sin(a),s*4.2],Z,0,.33,.2,ro=.3,col=(.5,.5,.52)))
    for k in range(8):
        a=k*np.pi/4;d=np.array([np.cos(a),np.sin(a),0]);dg=k%2
        if k==6: P.append(tube(c0+d*13.5,d,0,1.5,7.));continue
        ln=2.1 if dg else 1.6;P.append(tube(c0+d*(7.+ln),d,1.35,1.75,ln+.2));e=7.+2*ln
        P.append(tube(c0+d*(e+.3),d,1.3 if dg else 0,2.75,.5,ro=.2))
        for j in range(6):
            b=j*np.pi/3+.3;R=axR(d);P.append(tube(c0+d*(e+.95)+R[:,0]*2.15*np.cos(b)+R[:,1]*2.15*np.sin(b),d,0,.26,.18,ro=.3))
        if dg: P.append(prim(1,2,c0+d*(e+.6),(0,1.3,.2),R=axR(d)));P.append(prim(1,9,c0+d*5.37,(0,.95,.02),NA*2.2,.3,axR(d)))
        elif k==4: # pump line
            P.append(tube(c0+d*(e+1.3),d,0,2.75,.5,ro=.2));P.append(tube(c0+d*(e+9),d,0,1.7,7.5,ro=.25))
    # table optics
    rg=np.random.default_rng(4)
    def post(x,z,ang,h,kind,sz=1.5):
        R=np.stack([[np.cos(ang),0,-np.sin(ang)],[0,1,0],[np.sin(ang),0,np.cos(ang)]],1);U=(0,1,0)
        P.append(tube((x,(h-sz)/2,z),U,0,.62,(h-sz)/2,ro=.28));P.append(tube((x,.6,z),U,0,1.5,.6,3,BK,.4));q=np.array([x,h,z])
        if kind==0: P.append(prim(1,3,q,(sz,sz+.45,.55),BK,.32,R));P.append(prim(1,2,q,(0,sz,.18),R=R))
        elif kind==1: P.append(prim(0,3,q,(sz+.7,sz+.7,.45),BK,.35,R));P.append(prim(1,1,q+R[:,2]*.55,(0,sz,.12),(.8,.8,.85),.05,R))
        else: P.append(prim(0,3,q,(3.0,1.9,5.),(.02,.022,.03),.3,R))
    for x,z,a,h,k in((-20,-14,.6,19,1),(-27,-8,.9,12,0),(21,-15,-.7,19,1),(29,-9,-1.1,13,0),(-14,-26,.2,10,2),(12,-30,-.2,9,2),(33,-24,-.5,16,1),(-36,-24,.5,17,1),(3,-34,.1,14,0),(24,-34,.3,9,2),(-27,-38,.3,12,0)): post(x,z,a,h,k)
    return np.array(P)
CH=None
LC=[light((-14,46,16),(12,0,0),(0,0,5),(4.4,5.0,6.2)),light((34,26,-46),(0,8,0),(7,0,7),(1.0,2.2,5.2)),light((-46,26,-26),(0,10,0),(5,0,-7),(1.6,1.0,.6)),light((26,16,46),(8,0,-5),(0,5,0),(1.6,1.7,1.9)),light((-30,34,44),(12,0,8),(0,9,0),(2.6,2.9,3.5))]
def chamber_set(az,el,dist,fov,sig,br,beam,W,H,spp,seed,tgt=(0,0,0),dim=1.):
    global CH
    if CH is None: CH=chamber()
    c0=np.array([0,Y0,0.]);G=[]
    if br>0: G+=[glow(c0,(1,0,0),sig*1.2,sig,NA*br),glow(c0,(1,0,0),sig*.5,sig*.45,np.array([1,.8,.45])*br*1.6)]
    if beam>0:
        for a in((1,1,0),(1,-1,0),(0,0,1)): G.append(glow(c0,a,60 if a[2]==0 else 30,.42,NA*beam*(1 if a[2]==0 else .55)))
    d=np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)])*dist;t=c0+np.array(tgt);c=cam(t+d,t,fov,.35,dist);L=np.array(LC);L[:,9:12]*=dim
    return render(c,CH,L,G,np.array((.004,.005,.008,.012,.016,.026))*dim,7,spp,seed,W,H),c
# ---------------- 3. bowling ball against ping-pong balls (simulated)
RB=10.8;MB=6.0;RP=2.0;MP=.0027
def bowl_sim(T=11.,fps=96,rate=150.,seed=3):
    """cm, s. heavy ball rolls (+x) with 7/5 effective mass; balls fired at 12 m/s toward it, restitution .85 off the ball, .8 off the floor"""
    import os
    p='cache/bowl3.npz'
    if os.path.exists(p): return dict(np.load(p))
    r=np.random.default_rng(seed);dt=1/960;x,v=0.,200.;Pp=np.zeros((0,3));Pv=np.zeros((0,3));hit=np.zeros(0,int);n=0;O=[];ids=np.zeros(0,int);nid=0;tn=1.35;first=True;ang=0
    for i in range(int(T/dt)):
        t=i*dt
        if t>=tn and v>.0:
            sp=1200*r.uniform(.95,1.05);tgt=np.array([x+v*.14,RB+r.normal()*2.6,r.normal()*3.6]);src=tgt+np.array([170,16+r.normal()*7,r.normal()*13]);tf=np.linalg.norm(tgt-src)/sp;src[0]=src[0];d=(tgt-src)/tf;d[1]+=.5*981*tf
            Pp=np.vstack([Pp,src]);Pv=np.vstack([Pv,d]);hit=np.append(hit,0);ids=np.append(ids,nid);nid+=1
            tn=(2.45 if first else t+r.exponential(1/rate));first=False
        Pv[:,1]-=981*dt;Pp=Pp+Pv*dt;x+=v*dt;ang+=v*dt/RB
        fl=(Pp[:,1]<RP)&(Pv[:,1]<0);Pv[fl,1]*=-.8;Pp[fl,1]=RP;Pv[fl,0]*=.93;Pv[fl,2]*=.93
        q=Pp-np.array([x,RB,0]);D=np.linalg.norm(q,axis=1);c=np.where(D<RB+RP)[0]
        for j in c:
            nn=q[j]/D[j];rel=(Pv[j]-np.array([v,0,0]))@nn
            if rel<0:
                Me=1/(1/MP+nn[0]**2/(1.4*MB));J=-(1.85)*rel*Me;Pv[j]+=J/MP*nn;v-=J*nn[0]/(1.4*MB);n+=hit[j]==0;hit[j]+=1
            Pp[j]=np.array([x,RB,0])+nn*(RB+RP+.01)
        k=(np.abs(Pp[:,0]-x)<230)&(abs(Pp[:,2])<150);Pp,Pv,hit,ids=Pp[k],Pv[k],hit[k],ids[k]
        if v<0 and T-t>.01: v=0. if v>-3 else v;rate=0 if v==0 else rate
        if v==0: tn=1e9
        if i%(960//fps)==0:
            row=np.full((330,3),np.nan);row[ids%330]=Pp;O.append((x,v,ang,n,row))
    o=dict(x=np.array([q[0] for q in O]),v=np.array([q[1] for q in O]),a=np.array([q[2] for q in O]),n=np.array([q[3] for q in O]),P=np.array([q[4] for q in O],'f4'),fps=fps);np.savez_compressed(p,**o);return o
def bowl_set(tm,camx,u,W,H,spp,seed,pre=False):
    S=dict(bowl_sim());f=float(S['fps'])
    if pre: # still rolling in, before the first throw
        n=len(S['x']);S['x']=200*(tm+np.arange(n)/f-1);S['a']=S['x']/RB;S['P']=np.full((n,330,3),np.nan);tm=1.
    pr=[]
    vc=np.interp(tm+.02,np.arange(len(S['x']))/f,S['x'])-np.interp(tm-.02,np.arange(len(S['x']))/f,S['x'])
    for s in range(spp):
        off=vc/.04*(s/spp-.5)*.15/24
        fi=np.clip((tm+(s/spp-.5)*.15/24)*f,0,len(S['x'])-1.01);i=int(fi);w=fi-i;x=S['x'][i]*(1-w)+S['x'][i+1]*w;a=S['a'][i]*(1-w)+S['a'][i+1]*w;R=rot((0,0,1),-a)@rot((.3,1,.2),.7)
        row=[prim(2,10,(x-off,RB,0),(RB,0,0),(1,1,1),.05,R)]
        B=S['P'][i]*(1-w)+S['P'][i+1]*w
        for k in range(330): row.append(prim(2,3,B[k]-np.array([off,0,0]) if np.isfinite(B[k,0]) else (0,-500,0),(RP,0,0),(.86,.84,.80) if k%4 else (.95,.36,.05),.35))
        pr.append(row)
    pr=np.array(pr)
    gone=(pr[:,:,3]<-400).all(0);pr=pr[:,~gone]
    # loudspeaker-size far wall lights reflected in the lane
    LI=[light((camx+30,150,-10),(70,0,0),(0,0,26),(3.0,2.75,2.4)),light((camx-150,60,-160),(0,45,0),(50,0,0),(.9,1.9,3.6)),light((camx+230,50,-90),(0,35,0),(0,0,60),(4.2,1.9,.7)),light((camx+20,70,190),(60,0,0),(0,22,0),(1.5,1.5,1.6))]
    c=cam((camx+4-18*u,30-3*u,112-6*u),(camx+16,13.5,0),31,.9,114)
    return render(c,pr,LI,[],(.006,.006,.009,.012,.014,.022),9,spp,seed,W,H),c
# ---------------- 4. coffee in a yellow beam
def cup_set(u,W,H,spp,seed):
    U=(0,1,0);P=[tube((0,4.4,0),U,3.75,4.1,4.2,3,(.78,.76,.72),.12),tube((0,.35,0),U,0,3.9,.3,3,(.78,.76,.72),.12),tube((0,3.9,0),U,0,3.75,3.4,3,(.020,.0075,.003),.03),tube((0,.09,0),U,0,7.6,.09,3,(.78,.76,.72),.12),tube((0,.2,0),U,7.,7.7,.12,3,(.78,.76,.72),.12)]
    h=np.array([4.1,4.6,0]);
    for k in range(13):
        a=-1.35+2.7*k/12;P.append(prim(2,3,(4.3+1.95*np.cos(a),4.7+2.3*np.sin(a),0),(.42,0,0),(.78,.76,.72),.12))
        if k<12:
            a2=a+2.7/24;P.append(tube((4.3+1.95*np.cos(a2),4.7+2.3*np.sin(a2),0),(-1.95*np.sin(a2),2.3*np.cos(a2),0),0,.42,.27,3,(.78,.76,.72),.12))
    s=np.array([-.5,7.31,-1.3]);d=np.array([-.42,1,-.25]);d/=np.linalg.norm(d);G=[glow(s,d,60,.24,NA*.55),glow(s+[0,.05,0],(1,0,0),.45,.36,NA*1.6)]
    LI=[light((-30,34,-18),(0,10,0),(9,0,-14),(2.3,2.0,1.6)),light((34,24,-20),(0,9,0),(6,0,10),(.7,1.3,2.6)),light((6,40,34),(12,0,0),(0,0,5),(.95,1.0,1.1))]
    c=cam((-9+5*u,17.5-1.5*u,24-2*u),(.6,4.6,0),30,.3,29)
    return render(c,np.array(P),LI,G,(.008,.008,.01,.02,.022,.03),8,spp,seed,W,H),c
# ---------------- 5. atomic fountain (cut-away microwave cavity)
YL=14.;YC=44.;SX=0.
def fount():
    P=[];U=(0,1,0);c0=np.array([0,YL,0.])
    P.append(tube(c0,(0,0,1),4.6,6.2,2.6,ro=.24))
    for s in(1,-1):
        P.append(tube(c0+[0,0,s*3.],(0,0,1),4.0,7.,.5,ro=.2));P.append(prim(1,2,c0+[0,0,s*3.2],(0,4.,.2),R=axR((0,0,1))))
        for k in range(12): a=(k+.5)*np.pi/6;P.append(tube(c0+[5.6*np.cos(a),5.6*np.sin(a),s*3.65],(0,0,1),0,.3,.18,ro=.3))
    for a in(np.pi/4,3*np.pi/4,5*np.pi/4,7*np.pi/4,0,np.pi):
        d=np.array([np.cos(a),np.sin(a),0]);P.append(tube(c0+d*7.6,d,1.1,1.5,1.7));P.append(tube(c0+d*9.4,d,0,2.4,.45,ro=.2))
    P.append(tube((0,4,0),U,0,2.2,4.2));P.append(tube((0,21.6,0),U,2.6,3.0,1.8));P.append(tube((0,23.6,0),U,2.5,4.6,.5,ro=.2))
    P.append(prim(1,2,(0,33.,0),(2.55,2.8,8.9),R=axR(U)));P.append(prim(1,2,(0,90.,0),(2.55,2.8,42.),R=axR(U)))
    for s in(1,-1):
        P.append(tube((0,YC+s*2.6,0),U,1.3,6.4,.75,1,CU,.17));P.append(tube((0,YC+s*3.6,0),U,2.4,3.6,.35,1,CU,.2))
    for k in range(4): a=k*np.pi/2+.62;P.append(tube((5.4*np.cos(a),YC,5.4*np.sin(a)),U,0,.45,1.9,1,CU,.2))
    for x in(-12.,12.):
        P.append(tube((x,70,-8),U,0,.9,70,ro=.3))
        for y in(23.6,80,118): P.append(prim(0,1,(x*.62,y,-6.5),(4.6,.45,1.2),ST,.3,axR((x*.2,0,1))))
    return np.array(P)
FT=None
def fount_set(ball,sg,br,cy,flash,W,H,spp,seed,beam=0.,dist=70.,az=.35):
    global FT
    if FT is None: FT=fount()
    BL=np.array([.35,.75,1.25]);b=np.array([0,ball,0.]);G=[]
    if br>0: G+=[glow(b,(0,1,0),sg*1.1,sg,BL*br),glow(b,(0,1,0),sg*.5,sg*.45,np.array([1,1.1,1.3])*br*1.4)]
    if flash>0: G.append(glow((0,YC,0),(0,1,0),.9,3.6,np.array([1.,.55,.22])*flash))
    if beam>0:
        for a in((1,1,0),(1,-1,0),(0,0,1)): G.append(glow((0,YL,0),a,40,.35,BL*beam*.5))
    LI=[light((-40,cy+40,30),(12,0,0),(0,16,0),(5.5,6.,7.)),light((46,cy+10,-40),(0,26,0),(8,0,8),(1.0,1.9,3.9)),light((-46,cy-10,-34),(0,22,0),(6,0,-7),(2.2,1.1,.5)),light((10,cy+16,60),(16,0,0),(0,10,0),(1.6,1.6,1.8))]
    c=cam((dist*np.sin(az),cy+4,dist*np.cos(az)),(9.,cy,0),33,.3,dist)
    return render(c,FT,LI,G,(.004,.005,.008,.012,.016,.026),7,spp,seed,W,H),c
