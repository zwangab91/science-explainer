from engine import *
import json
T=json.load(open('timing.json')); S=lambda i:T[i][0]; E=lambda i:T[i][1]
GOLD=V(1.,.62,.16); CYAN=V(.12,.78,1.); CORAL=V(1.,.27,.2); IVORY=V(.82,.76,.66)
gT=(1.,.77,.38); cT=(.45,.88,1.); wT=(.93,.95,1.)
def scrim(fr,y,a,r=300):
    r*=1.9; a*=.85
    if a>.01: fr.G2.add(V(660,y,0),V(1260,y,0),r,(.01,.015,.03),a,world=0)
def scrim2(fr,x,y,a):
    if a>.01: fr.G2.add(V(x*1920+80,y*1080,0),V(x*1920+330,y*1080,0),90,(.01,.02,.03),a,world=0)
def spline(t,keys):
    """smooth keyframes [(time,vec)]"""
    ts=[k[0] for k in keys]
    if t<=ts[0]: return np.asarray(keys[0][1],'f8')
    for (a,x),(b_,y) in zip(keys,keys[1:]):
        if t<b_: return mix(x,y,ease(t,a,b_))
    return np.asarray(keys[-1][1],'f8')
# =================================================================== STAIR
EL=np.radians(40); legs=[(V(1,0),6),(V(0,1),6),(V(-1,0),3),(V(0,-1),3)]
_p=[V(0,0)]
for d_,n_ in legs:
    for _ in range(n_): _p.append(_p[-1]+d_)
NS=len(_p)-1; HS=3*np.sqrt(2)*np.tan(EL)/NS
TILE=np.array([[*q,-i*HS] for i,q in enumerate(_p)]); SHIFT=TILE[0]-TILE[NS]
VD=V(np.cos(EL)/np.sqrt(2),np.cos(EL)/np.sqrt(2),-np.sin(EL)); CEN=V(2.6,2.6,-1.35)
FALLT=None
def sfun(t):
    x=max(t-1.,0); return 2.2*x+.055*x*x+.25*max(t-8,0)**2
_ts=np.linspace(0,30,30001); _ss=np.array([sfun(x) for x in _ts]); FALLT=float(np.interp(54,_ss,_ts))
hook_hits=[float(np.interp(k,_ss,_ts)) for k in range(1,55)]
RB=.27
def hop(s,shift):
    i=int(np.floor(s)); f=s-i; k=i%NS; a,b_=TILE[k].copy(),TILE[k+1].copy()
    if k==NS-1 and shift: a+=SHIFT;b_+=SHIFT
    p=mix(a,b_,f); p[2]=a[2]*(1-f)+b_[2]*f+4*.42*f*(1-f)+RB; return p
def stair(t,s,align,az,shift=True,fall=None,dist=1.,trail=True,el=None,col=GOLD,fovk=0.):
    fov=mix(2.2,30,fovk); D=4.0/np.tan(np.radians(fov)/2)*dist; e=EL if el is None else el; a=np.pi/4+az
    dirv=V(np.cos(e)*np.cos(a),np.cos(e)*np.sin(a),-np.sin(e)); eye=CEN-dirv*D
    fr=Frame(Cam(eye,CEN,fov,near=max(D-30,.5),far=D+60),skyLo=(.060,.055,.115),skyHi=(.035,.045,.10),sunDir=norm(V(-.62,.22,.66)),sunCol=(.98,.80,.60),fogC=(.05,.05,.1))
    M=np.array([xf((q[0],q[1],q[2]-.55),(.985,.985,1.1)) for q in TILE[:NS]]); fr.B.add(CUBE2,M,IVORY,rough=.55)
    if fall is not None and t>fall:
        x=t-fall; p=TILE[NS-1]+V(0,-2.2*x,RB+2.1*x-6.*x*x); P=[TILE[NS-1]+V(0,-2.2*y,RB+2.1*y-6.*y*y) for y in np.linspace(max(0,x-.35),x,14)]
    else:
        p=hop(s,shift); P=[hop(max(s-u,0),shift) for u in np.linspace(1.6,0,34)]
        for i in range(len(P)-1,0,-1):
            if np.linalg.norm(P[i]-P[i-1])>1: P=P[i:]; break
    P=np.array(P)
    fr.B.add(SPH,xf(p,RB),col,rough=.2,metal=.1,emit=2.6); fr.env.update(lampP=p+V(0,0,.25),lampC=col*1.5,lampR=3.5)
    if len(P)>1: fr.G.line(P,np.linspace(.03,.22,len(P)-1),col,np.linspace(0,.5,len(P)-1))
    fr.G.pts(p,.75,col,.35); fr.sh=(CEN,8.); fr.shK=mix(1.,.0,align); fr.shSoft=.006; fr.aor=.6; fr.ao=.9*(1-align*.45); fr.vig=1.
    rng=np.random.default_rng(3); Q=rng.uniform(-9,9,(120,3))+CEN; Q[:,2]+=np.sin(t*.2+Q[:,0])*.4; fr.G.pts(Q,.025,(.6,.6,1.),.35)
    return fr
# =================================================================== MOUNTAIN
from scipy.ndimage import gaussian_filter, map_coordinates
N_=1024; X_=(np.arange(N_)+.5)/N_*20-10; XX,YY=np.meshgrid(X_,X_); gs=lambda x,y,s,q=1.:np.exp(-(((XX-x)**2+((YY-y)*q)**2)/(2*s*s)))
def ridged(seed):
    o=np.zeros((N_,N_)); a=1.;w=1.
    for k in range(6):
        z=fnoise(N_,3.2,seed+k,1.5*2**k); r=1-np.abs(np.clip(z,-2,2))/1.; r=np.clip(r,-.6,1); o+=a*r*w; w=np.clip(r*1.2+.1,0,1); a*=.48
    return o
base=1.5*gs(1.2,1.4,2.3,.9)+1.35*gs(1.2,1.4,1.05)+1.35*gs(-3.4,3.2,1.7)+1.15*gs(4.8,-2.2,1.6)+.8*gs(-2.6,-2.6,1.8)+.55*gs(6,5,2)+.5*gs(-7,-3,2)
_r=ridged(21); _r=(_r-_r.mean())/_r.std()
MH=(base+(_r*.30+.05)*(.16+.84*np.clip(base,0,1.7)/1.7)); MH-=MH.min(); MH=MH.astype('f4')
MSM=gaussian_filter(MH,16); _gy,_gx=np.gradient(MSM,20/N_)
MH=MH*3.2/MH.max(); MSM=gaussian_filter(MH,16); _gy,_gx=np.gradient(MSM,20/N_)
def samp(A,p): p=np.atleast_2d(p); c=(p[:,:2]+10)/20*N_-.5; return map_coordinates(A,[c[:,1],c[:,0]],order=1,mode='nearest')
hz=lambda p:samp(MH,p); hsz=lambda p:samp(MSM,p)
def grad(p): return np.stack([samp(_gx,p),samp(_gy,p)],1)
MOON=norm(V(-.72,-.35,.52)); MT=Terrain(MH,10.,MOON)
SMM=np.unravel_index(np.argmax(MSM*(gs(1.2,1.4,2)>.3)),MSM.shape); SUM=V(X_[SMM[1]],X_[SMM[0]])
# hiker's path: steepest ascent from the foot
_q=[SUM+V(-3.1,-2.9)]
for _ in range(900): _q.append(_q[-1]+norm(grad(_q[-1])[0]+1e-9)*.006)
PATH=np.array(_q); PSL=gaussian_filter(np.linalg.norm(grad(PATH),axis=1),12.)
i0=60+int(np.argmin(PSL[60:300])); i1=i0+int(np.argmax(PSL[i0:i0+260]))
def gridpts(n,m,seed=1,jit=.0,ext=8.6):
    g=np.linspace(-ext,ext,n); A,B_=np.meshgrid(g,g*m); P=np.stack([A.ravel(),B_.ravel()],1); return P+np.random.default_rng(seed).uniform(-jit,jit,P.shape)
GP=gridpts(30,1.); GG=grad(GP); GS=np.linalg.norm(GG,axis=1)
# rain streamlines (descend smoothed height)
_rg=np.random.default_rng(5); RN=2600; _P=_rg.uniform(-8.5,8.5,(RN,2)); RST=[_P]
for _ in range(110): g_=grad(_P); _P=_P-g_/(np.linalg.norm(g_,axis=1,keepdims=True)+.12)*.05; RST.append(_P)
RST=np.array(RST); RZ=np.array([np.maximum(hz(p),hsz(p)) for p in RST])+.035; RPH=_rg.uniform(0,1,RN)
pawn=Mesh(lathe([(0,0),(.36,0),(.38,.05),(.2,.45),(.13,.72),(.17,.76),(.1,.8),(0,.8)],28))
def hiker(fr,p,sc,lamp=1.,t=0):
    z=float(hz(p)[0]); q=V(p[0],p[1],z-.01); fr.B.add(pawn,xf(q,sc),(.16,.20,.32),rough=.7); fr.B.add(SPH,xf(q+V(0,0,.93*sc),.17*sc),(.42,.34,.28),rough=.5)
    l=q+V(-.05*sc*4,-.09*sc*4,.62*sc); fr.B.add(SPH,xf(l,.085*sc),(1.,.7,.35),emit=7*lamp); fl=1+.05*np.sin(t*9)+.04*np.sin(t*23); fr.env.update(lampP=l+V(0,0,.09),lampC=V(1.,.62,.28)*.13*lamp*fl*(sc/.2)**2,lampR=9*sc); fr.G.pts(l,.55*sc*1.4,(1.,.6,.25),.38*lamp); return q
def mtn(cam,fogk=0.,t=0,**k):
    c=mix(V(.030,.042,.078),V(.040,.052,.082),fogk); fr=Frame(cam,skyLo=(.055,.08,.15),skyHi=(.008,.014,.04),sunDir=MOON,sunCol=(.98,1.1,1.42),stars=.9*(1-fogk),fogC=c,fogD=.014,fogH=.9,time=t); fr.terr.append((MT,k)); fr.shK=0; fr.ao=.5; fr.aor=.4; return fr
def garrows(fr,P,G,k,wave,z0=0.,zs=1.,col=GOLD,flip=1.,r=.022,mx=9.,lift=.06):
    """P points, G gradient; wave in 0..1 per point growth"""
    L=np.linalg.norm(G,axis=1); u=G/np.maximum(L,1e-6)[:,None]; ln=np.minimum(L*k,mx)*wave*abs(flip); dz=L*zs*np.sign(flip)
    D=np.stack([u[:,0]*np.sign(flip),u[:,1]*np.sign(flip),dz],1); D=norm(D)*ln[:,None]; z=(np.maximum(hz(P),hsz(P)))*zs+lift+z0; A=np.c_[P,z]
    c=np.asarray(col)*(.55+.45*np.clip(L[:,None]/.9,0,1)); fr.B.arrows(A-D*.0,D,r*(.6+.5*np.clip(L/.9,0,1)),c,emit=1.5,rough=.4,nofog=.6)
ARK=1.75
def drape(p,u,sl,g):
    L=ARK*sl; h=L/np.sqrt(1+sl*sl); b_=np.r_[p+u*.12,0]; x=p+u*np.linspace(.12,.12+h,12)[:,None]; zz=np.maximum(hz(x),hsz(x)); b_[2]=zz[0]+.09; sl2=max((zz[1:]+.09-b_[2])/(np.linspace(0,h,12)[1:])); return b_,norm(V(u[0],u[1],max(sl2,sl)))*L*g
def foot(t):
    k=spline(t,[(S('g3')+4.4,i0),(S('g4')+.3,i0),(E('g4')+.9,i1)]); return PATH[int(k)],k
def s_grad_close(t):
    p,k=foot(t); g=grad(p)[0]; sl=np.interp(k,np.arange(len(PSL)),PSL); u=norm(g); z=float(hz(p)[0]); q=V(*p,z)
    a0=np.arctan2(u[1],u[0]); ang=a0-1.75+(t-S('g1'))*.022; d=mix(3.6,1.75,ease(t,S('g1')-1.5,E('g1')+1)); hh=mix(1.5,.95,ease(t,S('g1')-1.5,E('g1')+1))
    eye=q+V(np.cos(ang)*d,np.sin(ang)*d,hh); ez=float(hz(eye)[0]); eye[2]=max(eye[2],ez+.35); at=q+V(*(u*.25),.16+.1*sl)
    fr=mtn(Cam(eye,at,34,near=.05),1.,t,reveal=mix(.9,1.25,ease(t,S('g3'),E('g3'))),focus=p); hiker(fr,p,.24,1.,t)
    # probe ring: feel the slope in every direction
    a=np.linspace(0,2*np.pi,24,endpoint=False)+a0; w=win(t,S('g2')-.2,E('g3')+.4,.7); lift=.05
    if w>0:
        cur=lin(t,S('g3')-.1,S('g3')+2.7)*24; R=.5
        for i in range(24):
            c=np.cos(a[i]-a0); f=ease(cur,i,i+3); e=p+V(np.cos(a[i]),np.sin(a[i]))*R; s_=p+V(np.cos(a[i]),np.sin(a[i]))*.17
            r_=np.linspace(0,1,9)[:,None]; Lp=s_+(e-s_)*r_; Lz=np.maximum(hz(Lp),hsz(Lp))+lift; col=mix(V(.35,.45,.65),GOLD,np.clip(c,0,1)**3*f); fr.G.line(np.c_[Lp,Lz],.012+.012*f*max(c,0)**3,col,(.35+.65*f*max(c,0)**3)*w)
            fr.G.pts(V(*Lp[-1],Lz[-1]),.03+.03*f*max(c,0)**4,col,(.4+.6*f)*w)
    gr=ease(t,S('g3')+3.9,S('g3')+5.3)
    if gr>0:
        b_,D=drape(p,u,sl,gr); fr.B.arrows(b_,D,.026,GOLD,emit=2.2,rough=.35); fr.G.add(b_,b_+D,.13,GOLD,.22*gr)
    fr.sh=(q,1.5); fr.shK=0; fr.bloom=.7; fr.dof=(np.linalg.norm(eye-q),14.); fr.expo=1.5; scrim(fr,250,win(t,S('g5')+.1,S('g6')-.2,.6)*.5)
    fr.text('gradient',.5,.2,120,gT,win(t,S('g5')+.35,S('g6')-.2,.6),font='Corm',w=600,track=.04); fr.text('the steepest way up, and how steep',.5,.295,34,wT,win(t,S('g5')+1.0,S('g6')-.2,.6))
    return fr
def s_grad_wide(t):
    p=PATH[i1]; g6=S('g6'); g7=S('g7'); g8=S('g8'); g9=S('g9')
    z=float(hz(p)[0]); top=V(*SUM,float(hz(SUM)[0])); a=np.radians(-118)+(t-g6)*.03
    c1=V(*p,z)+V(-.9,-1.5,1.0); c2=V(*SUM,0)+V(10.8*np.cos(a),10.8*np.sin(a),6.6); at1=V(*p,z+.2); at2=V(.4,.6,.7); a3=a+.35; c3=top+V(2.5*np.cos(a3),2.5*np.sin(a3),1.75); at3=top+V(0,0,-.12)
    c4=V(*SUM,0)+V(9.0*np.cos(a+.2),9.0*np.sin(a+.2),4.9); at4=V(.7,.9,.9); c5=V(.2,-4.6,12.2); at5=V(.2,.15,0)
    K=[(g6-.4,0),(g6+4.6,1),(g7-.5,1),(g7+2.0,2),(g8-.1,2),(g8+2.3,3),(g9-.6,3),(g9+2.4,4)]; k=float(spline(t,K)); i=min(int(k),3); f=k-i; C=[c1,c2,c3,c4,c5]; A=[at1,at2,at3,at4,at5]
    eye=mix(C[i],C[i+1],f); at=mix(A[i],A[i+1],f); fl=ease(t,g9-.3,g9+2.6); zs=mix(1.,.10,fl); cl=ease(t,g6-.2,g6+3.2)
    fr=mtn(Cam(eye,at,36,near=.08),1-cl,t,reveal=mix(1.25,42.,ease(t,g6-.3,g6+4.2)**1.6) if t<g6+4.3 else 1e3,focus=p,heat=fl,zs=zs)
    fr.env['fogD']*=1-fl; fr.env['stars']*=1-fl
    if fl>0: fr.env['fogC']=mix(fr.env['fogC'],V(.02,.02,.05),fl)
    if t<g9: hiker(fr,p,.24*mix(1,1.,cl),1.,t)
    dst=np.linalg.norm(GP-p,axis=1); wave=np.clip((ease(t,g6+.6,g6+5.4)*17-dst)/2.,0,1); wave=wave*wave*(3-2*wave)
    flip=float(spline(t,[(g8+.1,1.),(g8+1.5,-1.)])); col=mix(GOLD,V(.25,.55,1.),ease(-flip,0.,1.)); g10=S('g10')
    if t>g9-.2: flip=-1.+ease(t,g9-.2,g9+.9)
    if t>g9+1.: flip=float(ease(t,g9+3.1,g9+4.6)); col=V(1.,.95,.82); hold=win(t,g10-.3,g10+1.7,.6); flip*=1-hold
    near=np.linalg.norm(GP-SUM,axis=1); closef=win(k,1.3,2.7,.5); # finer arrows round the summit
    if closef>.5 or 1.5<k<2.6:
        m=near>1.5; garrows(fr,GP[m],GG[m],.55,wave[m],zs=zs,col=col,flip=flip)
        v=np.linspace(-1.4,1.4,9); Q=np.stack(np.meshgrid(v,v),-1).reshape(-1,2); Q=Q[np.linalg.norm(Q,axis=1)<1.5]+SUM; garrows(fr,Q,grad(Q),.55,np.full(len(Q),1.),zs=zs,col=col,flip=flip,r=.012,lift=.05)
    else: garrows(fr,GP,GG,.55,wave,zs=zs,col=col,flip=flip,r=.026)
    s7=win(t,g7+.8,g8-.1,.6)
    if s7>0: fr.G.pts(top+V(0,0,.09),.10+.02*np.sin(t*4),(1,.9,.7),.9*s7)
    rn=win(t,g8+.9,g9+.2,.9)
    if rn>0:
        u=((t-g8)*.42+RPH)%1.; I=u*(len(RST)-9); i_=I.astype(int); f_=(I-i_)[:,None]; r=np.arange(RN); P0=[]
        for o in (0,3,6): P0.append(np.c_[RST[i_+o,r]*(1-f_)+RST[i_+o+1,r]*f_, RZ[i_+o,r]*(1-f_[:,0])+RZ[i_+o+1,r]*f_[:,0]])
        al=np.clip(u*6,0,1)*np.clip((1-u)*5,0,1)*rn; fr.G.add(P0[0],P0[1],.018,(.3,.6,1.),al*.45); fr.G.add(P0[1],P0[2],.022,(.6,.85,1.),al*.95)
    if fl>.5:
        nb=win(t,g9+1.3,g9+3.7,.6)+win(t,g10-.1,g10+1.6,.5)
        if nb>0:
            for j,(x_,y_) in enumerate((x_,y_) for y_ in np.linspace(-5.6,6.4,7) for x_ in np.linspace(-8.4,8.4,11)):
                q=V(x_,y_); v=float(hsz(q)[0]); d=np.linalg.norm(q-SUM); a_=nb*(1. if t>g10-.2 else ease(t,g9+1.3+d*.09,g9+1.8+d*.09))
                x,y,_=fr.cam.proj(V(x_,y_,v*zs+.1)); fr.text(f'{int(round(v/3.0*30))}°',x,y,34,(1,1,1),a_*.95,w=600)
    fr.bloom=.55; fr.expo=mix(1.75,1.1,fl); return fr
# closed walk on the mountain
_a=np.linspace(0,2*np.pi,721); LOOP=SUM+V(-1.15,-.75)+np.stack([1.95*np.cos(_a)*(1+.12*np.sin(3*_a)),1.55*np.sin(_a)*(1+.1*np.cos(2*_a+1))],1); LZ=np.maximum(hz(LOOP),hsz(LOOP)); LHS=gaussian_filter(LZ[:-1],7,mode='wrap'); LHS=np.r_[LHS,LHS[0]]
LOOP=np.roll(LOOP[:-1],-430,0); LZ=np.roll(LZ[:-1],-430); LHS=np.roll(LHS[:-1],-430); LOOP=np.vstack([LOOP,LOOP[:1]]); LZ=np.r_[LZ,LZ[0]]; LHS=np.r_[LHS,LHS[0]]
def s_loop(t):
    t2=S('t2'); a=np.radians(-128)+(t-t2)*.022; c=V(*(SUM+V(-.3,-1.3)),1.35); k=ease(t,S('t4')-.7,S('t4')+1.6)
    eye=c+V(7.0*np.cos(a),7.0*np.sin(a),4.6); q=SUM+V(-1.9,-1.95); qz=float(hz(q)[0]); e2=V(*q,qz)+V(2.7*np.cos(a),2.7*np.sin(a),1.9)
    fr=mtn(Cam(mix(eye,e2,k),mix(c+V(0,0,-.25),V(*q,qz+.25),k),36,near=.08),0.,t); fr.expo=1.7
    s=float(ease(t,t2+.5,E('t2')-.7))*.35+.65*lin(t,t2+.5,E('t2')-.4); I=int(s*720); L3=np.c_[LOOP,LZ+.05]
    fr.G.line(L3,.028,(.8,.85,1.),.35*(1-k))
    if I>1:
        dh=np.gradient(LHS)[:I]; u=(dh>0)[:,None]; fr.G.line(L3[:I+1],.05,np.where(u,GOLD,V(.2,.5,1.)),1.*(1-.6*k))
    if k<1: hiker(fr,LOOP[I],.26,1.,t)
    g3=ease(t,S('t3'),S('t3')+1.2)
    if g3>0:
        J=np.arange(0,720,24); G=grad(LOOP[J]); garrows(fr,LOOP[J],G,.4,np.full(len(J),g3*(1-k)),r=.03,lift=.09)
    if k>0:
        v=np.linspace(-1.9,1.9,11); Q=np.stack(np.meshgrid(v,v),-1).reshape(-1,2)+q; garrows(fr,Q,grad(Q),.4,np.full(len(Q),k),r=.014,lift=.07)
        n=norm(V(*(-grad(q)[0]),1)); wheel(fr,V(*q,float(hsz(q)[0])+.16*k+2*(1-k)),.36,.6,axis=n,z=0)
    # height read-out
    g=win(t,t2+.1,S('t4')-.3,.6)
    if g>0:
        x0,x1,y0,y1=1250,1740,905,745; xs=np.linspace(x0,x1,721); lo,hi=LHS.min(),LHS.max(); ys=y0-(LHS-lo)/(hi-lo)*(y0-y1); PP=np.c_[xs,ys,0*xs]
        fr.G2.add(V(1330,815,0),V(1660,815,0),165,(.015,.022,.045),.72*g,hard=1,world=0)
        yy=ys[0]; fr.G2.add(V(x0,yy,0),V(x1,yy,0),1.4,(.6,.65,.8),.6*g,hard=1,world=0)
        if I>1: fr.G2.line(PP[:I+1],3.6,np.where(u,V(1.,.72,.28),V(.35,.65,1.)),g,hard=1,world=0)
        fr.G2.pts(PP[I],10,(1,1,1),g,hard=1,world=0); fr.text('height',(x0-8)/1920,(y1-34)/1080,30,wT,g*.9,anchor='l'); fr.text('back to the start',(x1+4)/1920,(yy+30)/1080,26,wT,g*win(t,E('t2')-.5,S('t4'),.5),anchor='r')
    w=win(t,S('t4')+.5,S('t5')-.4,.6); scrim(fr,140,.38*w,230); fr.text('a gradient never curls',.5,.13,84,gT,w,font='Corm',w=600,track=.02); return fr
# =================================================================== WATER
HW=3.; UU=4.5; ufun=lambda y:UU*np.maximum(1-np.asarray(y)**2/HW**2,0); om=lambda y:UU*y/HW**2   # wheel turns at half the curl (check_physics.py); shown at true speed relative to the water
BN=1024; bx=(np.arange(BN)+.5)/BN*36-18; BX,BY=np.meshgrid(bx,bx); _bn=ridged(77); _bn=(_bn-_bn.mean())/_bn.std(); _d=np.abs(BY)-HW-.10*gaussian_filter(_bn,10)
BH=(np.where(_d<0,np.maximum(_d*1.2,-1.),1.5*(1-np.exp(-np.maximum(_d,0)*.55))+.05*np.maximum(_d,0))+np.clip(_d,0,1)*.13*_bn).astype('f4')
DUSK=norm(V(.62,.42,.42)); BT=Terrain(BH,18.,DUSK,1)
PAD=Mesh(rbox(.02));
def wheel(fr,p,r,ang,axis=V(0,0,1),z=.12,axle=0.,em=.25):
    R=basis(axis)@rotz(ang) if abs(axis[2])<.95 else rotz(ang); p=np.asarray(p,'f8')+norm(axis)*z; M=lambda q,s,R2=np.eye(3):xf(p+R@np.asarray(q,'f8'),s,R@R2)
    fr.B.add(CYL,M((0,0,-.18*r),(.075*r,.075*r,.75*r)),(.85,.7,.45),rough=.3,metal=.7); fr.B.add(CYL,M((0,0,-.05*r),(.2*r,.2*r,.36*r)),(.9,.85,.75),rough=.4)
    for i in range(6):
        a=i*np.pi/3; c=CORAL if i==0 else V(.92,.88,.8); fr.B.add(PAD,M((np.cos(a)*.55*r,np.sin(a)*.55*r,.12*r),(.86*r,.055*r,.42*r),rotz(a)),c,rough=.45,emit=.9 if i==0 else em*.4)
        if i==0: fr.B.add(SPH,M((np.cos(a)*r*.99,np.sin(a)*r*.99,.12*r),.13*r),CORAL,emit=1.3)
    if axle>.01:
        A=p+norm(axis)*.55*r; fr.B.arrows(A,norm(axis)*axle,.05*r*1.6,CYAN,emit=1.8); fr.G.add(A,A+norm(axis)*axle,.16,CYAN,.2)
def water(cam,t,mode=0,**k):
    fr=Frame(cam,skyLo=(.42,.30,.30),skyHi=(.07,.10,.22),sunDir=DUSK,sunCol=(2.3,1.45,.85),fogC=(.23,.18,.20),fogD=.012,fogH=.15,time=t); fr.water=dict(mode=mode,U=UU if mode==0 else GAM,hw=HW,wext=(18,18),deep=(.012,.07,.085)); fr.water.update(k)
    if mode==0: fr.terr.append((BT,{}))
    fr.shSoft=.005; fr.ao=.45; fr.aor=.5; fr.expo=1.05; fr.sat=1.1; return fr
_rr=np.random.default_rng(8); FP=np.c_[_rr.uniform(-18,18,900),np.sign(_rr.uniform(-1,1,900))*HW*_rr.uniform(0,.97,900)]
def tracers(fr,t,al=1.):
    u=ufun(FP[:,1]); x=(FP[:,0]+u*t+18)%36-18; A=np.c_[x,FP[:,1],0*x+.03]; B=A.copy(); B[:,0]-=u*.083+.01; f=np.clip((18-np.abs(x))/3,0,1); fr.G.add(A,B,.028,(.75,.92,1.),al*.55*f,r2=.008)
RG=np.stack(np.meshgrid(np.arange(-16,16.1,1.3),np.linspace(-2.62,2.62,9)),-1).reshape(-1,2)
def rarrows(fr,g,skip=None,x0=None,wv=1.):
    u=ufun(RG[:,1]); D=np.c_[u*.22,0*u,0*u]*np.clip((g*30-(RG[:,0]+12))/3,0,1)[:,None]; A=np.c_[RG,0*u+.12]; A[:,0]-=D[:,0]/2
    if skip is not None: m=np.linalg.norm(RG-skip[:2],axis=1)>skip[2]; A,D=A[m],D[m]
    fr.B.arrows(A,D,.028,CYAN,emit=1.1)
# wheel history on the river
_wt=np.arange(S('c4')-1,S('c10')+12,1/240); WK=[(S('c5b')+1.6,1.5),(E('c5b')+.6,2.4),(S('c7')-.2,2.4),(S('c7')+.6,2.),(E('c7')+.3,2.),(S('c8')+1.7,0.)]
WY=np.array([float(spline(x,WK)) for x in _wt]); WON=np.array([ease(x,S('c4')+1.9,S('c4')+3.2) for x in _wt]); WA=np.cumsum(om(WY)*WON)/240
wy=lambda t:float(np.interp(t,_wt,WY)); wa=lambda t:float(np.interp(t,_wt,WA)); RW_=.55
def s_river(t):
    c1,c2,c4,c6,c7,c8=[S(i) for i in('c1','c2','c4','c6','c7','c8')]; y=wy(t); w=V(0,y,0)
    K=[(c1-1.2,0),(c2+1.5,1),(c4-.4,1),(c4+2.6,2),(c6-.8,2),(c6+2.4,3),(c7+1.,3)]; C=[V(-13,-.9,.75),V(-7.6,-4.6,4.2),V(-2.7,-.95,2.3),V(-.95,-1.7,5.7)]; A=[V(-3,.3,.45),V(.6,.1,0),V(.15,1.6,.42),V(-.95,1.05,0)]
    k=float(spline(t,K)); i=min(int(k),2); f=k-i; dr=V((t-c1)*.05,0,0); eye=mix(C[i],C[i+1],f)+dr*(1-ease(t,c6-1,c6+2)); at=mix(A[i],A[i+1],f)+V(0,.55,.3)*max(0,y-1.5)*win(k,1.5,2.9,.6)
    fr=water(Cam(eye,at,40,near=.08),t); tracers(fr,t); g=ease(t,c2+.2,c2+3.6)*.98; onw=t>c4+.6; pr=ease(t,c7+.6,c7+2.2)*(1-ease(t,E('c8')+1.4,E('c8')+2.)); rarrows(fr,g*(1-pr) if pr>.02 else g,(0,y,.95) if onw else None) if pr<.98 else None
    if onw:
        x=t-(c4+.75); h=max(0,3.2*(1-x/1.0)) if x<1.0 else -.09*np.exp(-(x-1)*3.)*np.cos((x-1)*9); a=wa(t); sp=float(np.interp(t,_wt,WON))*om(y); ax=ease(t,S('c5b')-.1,S('c5b')+1.2)*sp*1.0*(1-ease(t,c6-.2,c6+1.2))
        wheel(fr,V(0,y,h),RW_,a,axle=ax)
        if x>1.0:
            for q in range(3):
                rr=(x-1.0)*1.1-q*.28
                if 0<rr<2.4: th=np.linspace(0,2*np.pi,60); fr.G.line(np.c_[rr*np.cos(th),y+rr*np.sin(th),0*th+.03],.035,(.8,.95,1.),.5*(1-rr/2.4)**2)
    if pr>0:
        ys=np.linspace(-HW*.985,HW*.985,61); X0=-3.1; L=ufun(ys)*.51*pr; fr.G.line(np.c_[X0+L,ys,0*ys+.2],.035,CYAN,1.); yy=np.linspace(-2.6,2.6,13); u=ufun(yy)*.51*pr; fr.B.arrows(np.c_[0*yy+X0,yy,0*yy+.16],np.c_[u,0*u,0*u],.03,CYAN,emit=1.2); fr.G.line(np.c_[0*ys+X0,ys,0*ys+.1],.018,(.7,.9,1.),.5)
        for sg in(-1,1):
            yy=y+sg*RW_*.92; u=float(ufun(yy))*.378*pr; fr.B.arrows(V(-.35-u,yy,.42),V(u,0,0),.06,V(1.,.95,.85),emit=1.6)
    scrim(fr,230,.62*win(t,S('c5')+.8,S('c5b')+.1,.6))
    fr.text('curl',.5,.17,130,cT,win(t,S('c5')+1.0,S('c5b')+.1,.6),font='Corm',w=600,track=.05); fr.text('curl = 2 × how fast a tiny wheel spins, right here',.5,.27,34,wT,win(t,S('c5')+1.6,S('c5b')+.1,.6))
    fr.text('idealised river: fastest in the middle, zero speed at the bank',.5,.95,28,wT,.8*win(t,c7+1.6,E('c7')+.6,.5)); a8=win(t,c8+2.2,E('c8')+2.1,.5); X,Yy,_=fr.cam.proj(V(.95,0,.3)); scrim2(fr,X,Yy,.6*a8); fr.text('no spin, no curl',X+.02,Yy,44,cT,a8,anchor='l',w=600)
    fr.sh=(V(0,y if onw else 0,0),4.5); fr.dof=(np.linalg.norm(eye-(w if k>1 else at)),5.) if k<2.5 else None; return fr
GAM=3.1; CORE=.62; RV=2.45
def s_vortex(t,split=False):
    c9=S('c9'); a=GAM/RV**2*(t-c9+.8)*1.9-2.2; k=(t-c9)*.03; eye=V(-1.2+k,-6.2,5.0) if not split else V(0,-5.2,7.4)
    fr=water(Cam(eye,V(0,-.25,-.1),40 if not split else 44,near=.1,asp=None if not split else W/2/H),t*1.9,mode=1,dip=1.9,core=CORE,foam=.7); r=np.sqrt(_rr2[:,0]); om_=GAM/np.maximum(r,CORE)**2; th=_rr2[:,1]+om_*t*1.9; zf=lambda r:-1.9*np.where(np.asarray(r)<CORE,1-.5*(np.asarray(r)/CORE)**2,.5*(CORE/np.maximum(r,1e-6))**2)+.03
    n=5; R=np.repeat(r,n); TH=np.repeat(th,n)-np.tile(np.arange(n),len(r))*np.repeat(np.minimum(om_*.06,.12),n); A=np.c_[R*np.cos(TH),R*np.sin(TH),zf(R)].reshape(len(r),n,3); al=np.linspace(1,.15,n-1)*.5
    fr.G.add(A[:,:-1].reshape(-1,3),A[:,1:].reshape(-1,3),.024,(.75,.92,1.),np.tile(al,len(r)))
    p=V(RV*np.cos(a),RV*np.sin(a),zf(RV)-.03); wheel(fr,p,.5,.5); q=np.linspace(max(a-5.2,-2.2-.0) if not split else a-5.2,a,90); fr.G.line(np.c_[RV*np.cos(q),RV*np.sin(q),0*q+zf(RV)+.04],.03,CYAN,np.linspace(0,.8,90))
    d=V(np.cos(.5),np.sin(.5),0); fr.B.arrows(p+d*.62+V(0,0,.2),d*.7,.03,CORAL,emit=1.5)
    if not split: scrim(fr,130,.5*win(t,E('c9')-1.4,E('c9')+2.0,.5),200); fr.text('circling, but never turning: no curl',.5,.12,46,cT,win(t,E('c9')-1.4,E('c9')+2.0,.5),w=600)
    for g in range(1,4):
        b_=a-g*.95
        if (split or b_>-2.2+.2) : fr.B.arrows(V(RV*np.cos(b_),RV*np.sin(b_),zf(RV)+.2),d*.55,.018,CORAL*(.75-.17*g),emit=.8)
    fr.sh=(p,3.5) if not split else None; return fr
_rr2=np.c_[np.random.default_rng(4).uniform(.12,38,1100),np.random.default_rng(6).uniform(0,2*np.pi,1100)]
def s_split(t):
    a=S('c10'); fr=water(Cam(V(-.2,-3.1,5.6),V(0,.95,0),44,near=.1,asp=W/2/H),t); tracers(fr,t); rarrows(fr,1.,(0,1.7,.9)); wheel(fr,V(0,1.7,0),RW_,om(1.7)*(t-a)); fr.vp=(0,0,W//2,H)
    g=s_vortex(t,True); g.vp=(W//2,0,W-W//2,H);
    for f,x,u,v,s_ in((fr,.25,'straight flow','it twists the wheel: curl',S('c10')+.4),(g,.75,'circling flow','no twist: no curl',S('c10')+1.2)):
        fr.text(u,x,.085,46,wT,ease(t,s_,s_+.6),w=600); fr.text(v,x,.145,36,cT,ease(t,s_+1.4,s_+2.),w=500)
    fr.G2.add(V(960,0,0),V(960,1080,0),2,(.02,.03,.05),1.,hard=1,world=0); return [fr,g]
# =================================================================== GENERATOR
RINGM=Mesh(torus(1.5,.075)@np.block([[np.array([[0,0,1.],[1,0,0],[0,1,0]]).T.T.T if False else np.array([[0,1.,0],[0,0,1.],[1.,0,0]]),np.zeros((3,3))],[np.zeros((3,3)),np.array([[0,1.,0],[0,0,1.],[1.,0,0]])]]))
OMG=2.6; T_FZ=S('p3')+.2; T_UF=S('p5')-.7
_gt=np.arange(S('p1')-3,S('r1')+3,1/240); _sp=np.array([ease(x,S('p1')-.2,S('p1')+2.2)*(1-ease(x,T_FZ-.9,T_FZ+.5)+ease(x,T_UF,T_UF+1.6)) for x in _gt]); _th=np.cumsum(_sp)*OMG/240
_ref=float(np.interp(T_FZ+1,_gt,_th)); _th+=np.pi/2-(_ref%np.pi)   # freeze where the push is greatest
if np.sin(np.interp(T_FZ+1,_gt,_th))<0: _th+=np.pi
_el=np.cumsum(np.sin(_th)*_sp)/240*2.2
def ringp(a,r=1.5): a=np.asarray(a); return np.stack([0*a,-r*np.sin(a),r*np.cos(a)],-1)     # anticlockwise about +x = direction of E when -dPhi/dt>0 (check_physics.py). Arrows show E; beads and marble show conventional current / a positive charge, which follow E
def ringt(a): a=np.asarray(a); return np.stack([0*a,-np.cos(a),-np.sin(a)],-1)
def dip(P,m):  # planar dipole field direction, for line tracing
    r=np.linalg.norm(P,axis=1,keepdims=True); u=P/r; return norm(3*(u@m)[:,None]*u-m)
_L=[]
for s0 in np.r_[np.linspace(.12,1.15,6),-np.linspace(.12,1.15,6)]:
    for side in(1,-1):
        p=np.array([[.82,0]])+0.; p=np.array([[.8*np.cos(s0*.9),.8*np.sin(s0*.9)]]); p[0,0]*=side; q=[p[0]]
        for _ in range(150):
            p=p+side*dip(p,V(1,0))*.05
            if np.linalg.norm(p)<.75 or np.linalg.norm(p)>4.5: break
            q.append(p[0])
        _L.append(np.array(q))
MX=2.05
def turbine(fr,z,th,kind,t,al):
    fr.B.add(CYL,xf((MX,0,z-.45),(.3,.3,.9)),(.5,.52,.56),rough=.3,metal=.9); fr.B.add(CYL,xf((MX,0,z-.55),(1.5,1.5,.07)),(.3,.33,.38),rough=.45,metal=.3)
    for i in range(12): a=th+i*np.pi/6; R=rotz(a)@rotx(0.); fr.B.add(PAD,xf(V(MX,0,z)+R@V(.9,0,0),(1.15,.06,.8),R@rotz(.35)),(.62,.66,.72),rough=.4,metal=.35)
    rg=np.random.default_rng(2); n=900; u=(rg.uniform(0,1,n)+t*.75)%1; y=rg.normal(0,1,(n,2)); cols=[V(.25,.6,1.),V(.85,.95,1.),V(1.,.55,.28)]
    for c,w,rad in zip(cols,kind,(.05,.03,.11)):
        if w<.01: continue
        x=np.linspace(0,1,1); s=u*2; A=[]
        for o in(0,.02): v=np.clip(s-o,0,2); inb=np.minimum(v,1); ex=np.maximum(v-1,0); ph=-np.pi/2+ex*2.6; X=np.where(v<1,MX-6*(1-inb),MX+(1.25+ex*1.2)*np.cos(ph)); Y=np.where(v<1,-1.25,(1.25+ex*1.2)*np.sin(ph)); A.append(np.c_[X+y[:,0]*.03,Y+y[:,0]*.16*(1+ex),z+y[:,1]*.2*(1+ex*2)])
        fr.G.add(A[0],A[1],rad*(1+np.maximum(s-1,0)),c,w*al*.55*np.clip(s*6,0,1)*np.clip((2-s)*2,0,1)*(.35 if rad>.1 else 1))
def s_gen(t,tease=False):
    th=float(np.interp(t,_gt,_th)); emf=float(np.sin(th)); el=float(np.interp(t,_gt,_el)); sp=float(np.interp(t,_gt,_sp)); fz=ease(t,T_FZ-.6,T_FZ+.6)*(1-ease(t,T_UF,T_UF+.8)); p5=S('p5'); act=max(fz,min(sp,1.))
    if tease: th=np.pi/2+.25*(t-S('h5')-1.5); emf,fz,act=1.,1.,1.   # turning through its strongest moment, same sense as the marble
    k=float(spline(t,[(S('p2')-.5,0),(S('p2')+2.5,.35),(T_FZ-.6,.35),(T_FZ+2.8,1),(T_UF-.2,1),(p5+2.4,2)])) if not tease else 1.
    a=np.radians(222)+(t-(S('p1') if not tease else S('h5')))*.016; e0=V(MX*.5,0,0)+V(6.9*np.cos(a),6.9*np.sin(a),1.7); a1=np.radians(196)+(t-T_FZ if not tease else t-S('h5'))*.035; e1=V(.1,0,0)+V(6.3*np.cos(a1),6.3*np.sin(a1),.9); e2=V(-4.8,-9.2,.5)
    eye=mix(e0,e1,k) if k<=1 else mix(e1,e2,k-1); at=mix(V(MX*.5,0,0),V(.1,0,0),min(k,1)) if k<=1 else mix(V(.1,0,0),V(MX*.55,0,-1.5),k-1)
    fr=Frame(Cam(eye,at,40,near=.1),skyLo=(.055,.06,.11),skyHi=(.012,.016,.04),sunDir=norm(V(-.55,-.5,.7)),sunCol=(1.7,1.65,1.7),time=t); fr.ao=.6
    g=abs(emf)*act; COP=V(.95,.5,.26); fr.B.add(RINGM,np.eye(4),COP,rough=.24,metal=1.,emit=.04+.22*g)
    if not tease or True:
        d=1-.75*fz; R=rotz(th); C=V(MX,0,0)
        for s_,c in((1,V(.85,.12,.12)),(-1,V(.72,.76,.82))): fr.B.add(CUBE,xf(C+R@V(s_*.375,0,0),(.75,.46,.46),R),c,rough=.32,metal=.25,emit=.12)
        zt=-3.6-3.*(1-float(ease(t,T_UF-.3,T_UF+1.6))); fr.B.add(CYL,xf((MX,0,zt),(.085,.085,-.2-zt)),(.6,.62,.66),rough=.25,metal=.95)
        for q in _L:
            
            for tilt in(0,np.pi/3,2*np.pi/3):
                Q=np.c_[q,0*q[:,0]]@(R@rotx(tilt)).T+C
                f=np.exp(-np.linalg.norm(q,axis=1)*.45); fr.G.line(Q,.016,(.62,.45,1.),f[:-1]*.7*d)
        if t>T_UF-.3 and not tease:
            fl=[win(t,p5+2.0,p5+4.55,.35),win(t,p5+4.4,p5+5.3,.3),ease(t,p5+5.15,p5+5.5)]; turbine(fr,zt,th,fl,t,1.)
    n=26; an=np.arange(n)*2*np.pi/n; ea=an+el*1.1+(t*.0); P=ringp(ea); fr.G.pts(P,.17,CYAN,.75*act+.25); fr.B.add(SPH,np.array([xf(p,.088) for p in P]),(.5,.9,1.),emit=1.6)
    af=ease(t,S('p2')+1.6,S('p2')+3.)*(1-ease(t,T_UF,T_UF+1.)) if not tease else .0
    if af>.01:
        m=14; b_=np.arange(m)*2*np.pi/m; L=.62*emf*af; col=mix(CYAN,V(.6,.95,1.),.3); rr=1.5+.36
        if abs(L)>.03: fr.B.arrows(ringp(b_,rr)-ringt(b_)*L/2,ringt(b_)*L,.036,col,emit=1.7)
    p4=S('p4')
    if (t>p4-.4 and t<T_UF+.8) or tease:
        x=t-p4+.2 if not tease else t-S('h5')+1.5; f=ease(t,p4-.4,p4+.3)*(1-ease(t,T_UF,T_UF+.8)) if not tease else 1.; s=.5+.75*x+.17*x*x; R_=1.5; tr=np.linspace(s-min(1.1+.25*x,2.6),s,46); Q=ringp(tr,R_); fr.G.line(Q,np.linspace(.04,.26,45),GOLD,np.linspace(0,.9,45)*f); fr.B.add(SPH,xf(ringp(s,R_),.17*f+.001),GOLD,emit=3.); fr.G.pts(ringp(s,R_),.6,GOLD,.6*f)
    fr.text('beads: electric current, motion exaggerated',.985,.96,26,wT,.8*win(t,S('p1')+1.,S('p2')+2.,.5) if not tease else 0,anchor='r')
    lb=0 if tease else win(t,S('p2')+1.9,p4-.2,.5); scrim2(fr,.77,.48,lb*.5); fr.text('electric field',.875,.40,50,cT,lb,w=600); fr.text('arrows: the push on',.875,.455,28,wT,lb*.95); fr.text('a positive charge',.875,.49,28,wT,lb*.95); fr.text('its curl is not zero',.875,.565,42,cT,0 if tease else win(t,E('p2')-1.0,p4-.2,.5),w=600); fr.text('the push is forward everywhere on the loop',.5,.962,40,wT,win(t,S('p3')+1.6,p4-.2,.5) if not tease else 0,w=500)
    fr.sh=(V(MX*.5,0,-.3),3.4) if k<1.2 else (V(MX*.5,0,-1.8),5.2); fr.shK=.8; fr.bloom=.75; fr.expo=1.15; return fr
# =================================================================== CITY
_cr=np.random.default_rng(12); CN=26000; _cx=_cr.normal(0,1,(CN,2))*V(9.5,7.5); _st=_cr.uniform(0,1,CN); _q2=np.round(_cx/1.1)*1.1; _cx=np.where((_st<.42)[:,None],np.c_[_q2[:,0],_cx[:,1]],np.where((_st<.84)[:,None],np.c_[_cx[:,0],_q2[:,1]],_cx)); _dc=np.hypot(_cx[:,0]/1.2,_cx[:,1])
_cz=np.where(_st>.84,_cr.exponential(.45,CN)*np.exp(-_dc/5)*2.6,.03); _cc=np.where((_cr.uniform(0,1,CN)<.72)[:,None],V(1.,.62,.28),np.where((_cr.uniform(0,1,CN)<.5)[:,None],V(.75,.88,1.),V(1.,.88,.7)))*_cr.uniform(.35,1.2,(CN,1)); _riv=np.abs(_cx[:,1]-3.2-2.2*np.sin(_cx[:,0]*.16))>.75
_bb=[];
for x in np.arange(-24,24.1,1.1):
    for y in np.arange(-20,20.1,1.1):
        d=np.hypot(x/1.2,y)
        if abs(y+.55-3.2-2.2*np.sin((x+.55)*.16))<1.2: continue
        for ox,oy in((.33,.33),(.77,.33),(.33,.77),(.77,.77)): h=.10+(.25+_cr.gamma(2.,.5))*np.exp(-(d/4.6)**1.5)*2.3+.12*_cr.uniform()*np.exp(-d/14); _bb.append((x+ox,y+oy,h))
_bb=np.array(_bb)[:6000]; BM=np.zeros((len(_bb),4,4)); BM[:,0,0]=BM[:,1,1]=.36; BM[:,2,2]=_bb[:,2]; BM[:,3,3]=1; BM[:,:2,3]=_bb[:,:2]; BM[:,2,3]=_bb[:,2]/2
_w=[]
for x,y,h in _bb:
    for zz in np.arange(.1,h-.03,.1):
        for s_ in range(3):
            if _cr.uniform()<.34*np.exp(-np.hypot(x,y)/16): _w.append((x-.13+.13*s_,y-.186,zz));
            if _cr.uniform()<.34*np.exp(-np.hypot(x,y)/16): _w.append((x-.186,y-.13+.13*s_,zz))
_w=np.array(_w); _wc=np.where((_cr.uniform(0,1,len(_w))<.75)[:,None],V(1.,.7,.36),V(.8,.9,1.))*_cr.uniform(.3,1.,(len(_w),1)); _wd=np.hypot(_w[:,0]/1.2,_w[:,1])
_sg=[(np.r_[x,y],np.r_[x+dx,y+dy]) for x in np.arange(-24.2,24.3,1.1) for y in np.arange(-19.8,19.9,1.1) for dx,dy in((1.1,0),(0,1.1))]
_sa=np.array([np.r_[a,.03] for a,_ in _sg]); _sb=np.array([np.r_[b_,.03] for _,b_ in _sg]); _sm=(_sa+_sb)/2; _sd=np.hypot(_sm[:,0]/1.2,_sm[:,1]); _sr=(np.abs(_sm[:,1]-3.2-2.2*np.sin(_sm[:,0]*.16))>1.)*_cr.choice([.4,.7,1.3],len(_sm))
def s_city(t,t0,on=True):
    a=(t-t0)*.35; fr=Frame(Cam(V(-7+a,-15.5+a*.8,5.0),V(0,0,1.35),38,near=.2),skyLo=(.075,.07,.14),skyHi=(.008,.012,.035),sunDir=MOON,sunCol=(.25,.3,.45),stars=1.,fogC=(.05,.05,.1),fogD=.016,fogH=.12,time=t)
    fr.B.add(CUBE2,xf((0,0,-.5),(400,400,1)),(.02,.022,.03),rough=.9); fr.B.add(CUBE,BM,(.05,.055,.075),rough=.5)
    f=ease(t,t0-.2,t0+2.6)*30 if on else 40.; tw=.85+.15*np.sin(t*3+_st*60); l=np.clip((f-_dc)/2.,0,1)*tw*_riv; m=l>.01; fr.G.pts(np.c_[_cx,_cz][m],.065,_cc[m],l[m]*1.9); l=np.clip((f-_wd)/2.,0,1); m=l>.01; fr.G.pts(_w[m][:32000],.034,_wc[m][:32000],l[m][:32000]*1.7); l=np.clip((f-_sd)/2.,0,1)*np.exp(-_sd/9)*_sr; m=l>.01; fr.G.add(_sa[m],_sb[m],.10,(1.,.55,.2),l[m]*.55); fr.ao=0; fr.bloom=1.; fr.expo=1.2; return fr
# =================================================================== PAIR (gradient | curl)
def s_pair(t,ta,tb,la,lb,big=True):
    asp=W/2/H; p=PATH[i1]; z=float(hz(p)[0]); g=grad(p)[0]; u=norm(g); sl=np.linalg.norm(g); a0=np.arctan2(u[1],u[0]); an=a0-1.75+(t-ta)*.02; q=V(*p,z); fa=ease(t,ta-.6,ta+.4); fb=ease(t,tb-.5,tb+.5)
    f=mtn(Cam(q+V(2.5*np.cos(an),2.5*np.sin(an),1.45),q+V(u[0]*.2,u[1]*.2,.42),40,near=.05,asp=asp),0.,t); hiker(f,p,.24,1.,t); b_,D=drape(p,u,sl,1.); f.B.arrows(b_,D,.032,GOLD,emit=2.2); f.G.add(b_,b_+D,.15,GOLD,.22); f.vp=(0,0,W//2,H); f.expo=1.5
    v=np.linspace(-1.3,1.3,9); Q=np.stack(np.meshgrid(v,v),-1).reshape(-1,2); Q=Q[np.linalg.norm(Q-u*.35,axis=1)>.55]+p; garrows(f,Q,grad(Q),.4,np.full(len(Q),.8),r=.01)
    y=1.9; w=water(Cam(V(-2.1,-1.2,2.5),V(.1,y,.62),42,near=.1,asp=asp),t); tracers(w,t); rarrows(w,1.,(0,y,.95)); wheel(w,V(0,y,0),RW_,om(y)*(t-tb),axle=.62*ease(t,tb+.3,tb+1.4)); w.vp=(W//2,0,W-W//2,H)
    for (x,tx,col,s_,sub) in((.25,'gradient',gT,ta,la),(.75,'curl',cT,tb,lb)): f.text(tx,x,.12,92,col,ease(t,s_+.1,s_+.8),font='Corm',w=600,track=.04); f.text(sub,x,.205,32,wT,ease(t,s_+.7,s_+1.4)) if sub else None
    if la:
        for x in(480,1440): f.G2.add(V(x-150,170,0),V(x+150,170,0),330,(.01,.015,.03),.55*ease(t,(ta if x<960 else tb),(ta if x<960 else tb)+.8),world=0)
    # curtains
    for c,k in((480,fa),(1440,fb)):
        if k<1: f.G2.add(V(c,-10,0),V(c,1090,0),482,(.004,.005,.01),1-k,hard=1,world=0)
    f.G2.add(V(960,0,0),V(960,1080,0),2,(.02,.03,.05),1.,hard=1,world=0); f.dof=None; f.expo=1.5; return [f,w]
# =================================================================== EDIT
END=E('r3')+5.2
h4=S('h4');h5=S('h5');h6=S('h6'); CITY0=h5+3.6; TS=S('t5')-.35; RS0=S('r3')-.9
def sfin(t): x=t-RS0; return 1.5+3.0*x+.12*x*x
CUTS=[(0,'hook'),(h5-.5,'tease'),(CITY0,'city0'),(h6+1.35,'pair0'),(S('g1')-1.2,'gclose'),(S('g6')-.4,'gwide'),(S('c1')-1.2,'river'),(S('c9')-1.0,'vortex'),(S('c10')-.7,'split'),(S('t1')-1.3,'loop'),(TS,'gap'),(S('p1')-.9,'gen'),(S('p6')-.5,'city'),(S('r1')-.15,'pair'),(RS0,'final'),(END,'x')]
HARD={'city0','vortex'}   # cuts without a dip
def frame(t):
    i=max(j for j,c in enumerate(CUTS[:-1]) if t>=c[0]); t0,n=CUTS[i]; t1=CUTS[i+1][0]
    if n=='hook':
        k=ease(t,h4-.1,h4+3.6); f=stair(t,sfun(t),1-ease(t,h4-.1,h4+1.),mix(0.,-1.02,k),shift=t<h4-.1,fall=FALLT,el=mix(EL,np.radians(24),k),fovk=k**2*.8); f.fade=float(ease(t,0,1.2))
        ta_=win(t,.5,5.6,.9); w1,w2,w3=[ttex(x,104,'Corm',600,.03)[1]-2*int(104*SS*.6)/W for x in('Gradient','and','Curl')]; g_=.016; x_=.5-(w1+w2+w3+2*g_)/2
        for x,w_,c in(('Gradient',w1,gT),('and',w2,wT),('Curl',w3,cT)): f.text(x,x_+w_/2,.085,104,c,ta_,font='Corm',w=600,track=.03); x_+=w_+g_
        f.fade=max(f.fade,float(ta_)) if t<1.2 else f.fade
    elif n=='tease': f=s_gen(t,True)
    elif n=='city0': f=s_city(t,CITY0-1.4)
    elif n=='pair0': f=s_pair(t,h6+2.0,h6+3.0,'','')
    elif n=='gclose': f=s_grad_close(t)
    elif n=='gwide': f=s_grad_wide(t)
    elif n=='river': f=s_river(t)
    elif n=='vortex': f=s_vortex(t)
    elif n=='split': f=s_split(t)
    elif n=='loop': f=s_loop(t)
    elif n=='gap': x=t-TS; f=stair(t,2.+3.2*x,1.-ease(t,TS+1.1,TS+2.2),mix(0.,-1.02,ease(t,TS+1.1,TS+3.6)),shift=t<TS+1.1,el=mix(EL,np.radians(24),ease(t,TS+1.1,TS+3.6)),fovk=ease(t,TS+1.1,TS+3.6)**2*.8)
    elif n=='gen': f=s_gen(t)
    elif n=='city': f=s_city(t,S('p6'))
    elif n=='pair': f=s_pair(t,S('r1')+.6,S('r2')-.1,'points the steepest way up','how hard the flow spins a tiny wheel')
    else:
        k=ease(t,RS0,RS0+3.0); f=stair(t,sfin(t),ease(t,RS0+2.2,RS0+3.),mix(-1.02,0.,k),shift=k>=1,el=mix(np.radians(24),EL,k),fovk=(1-k)**2*.8,col=mix(GOLD,CYAN,ease(t,RS0+2.,RS0+4.2)),dist=1.); f.text('If it curls, there was never a hill.',.5,.9,58,wT,win(t,S('r3')+.4,END+1,.8),font='Corm',w=600,track=.01); f.fade=1-float(ease(t,END-1.6,END-.15))
    fs=f if isinstance(f,list) else [f]; dip_=1.
    if i>0 and n not in HARD: dip_*=ease(t,t0-.02,t0+.4)
    if CUTS[i+1][1] not in HARD and n!='final' and CUTS[i+1][1]!='gwide': dip_*=1-ease(t,t1-.35,t1)
    if n=='gwide' : dip_=1-ease(t,t1-.35,t1)
    for q in fs: q.fade*=float(dip_)
    return f
