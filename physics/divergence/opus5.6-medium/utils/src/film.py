import json
from eng import *
import field as F
_J=json.load(open(HERE+'cues.json')); DUR=_J['dur']; C={(c['id'],c['i']):(c['t0'],c['t1']) for c in _J['cues']}
q=lambda id,i=0,e=0:C[(id,i)][e]
def spline(t,K):
    if t<=K[0][0]: return np.asarray(K[0][1],'f8')
    for (a,x),(b_,y) in zip(K,K[1:]):
        if t<b_: return mix(x,y,ease(t,a,b_))
    return np.asarray(K[-1][1],'f8')
AMB=V(1.,.50,.10); BLU=V(.22,.55,1.); WHT=V(.85,.95,1.); GRN=V(.35,1.,.75)
tA=(1.,.76,.42); tB=(.55,.80,1.); tW=(.94,.96,.98); tG=(.70,.77,.82)
BED=Bed(); SUN=norm(V(.38,.42,.82)); D=F.D
rg=np.random.default_rng(5)
def _plants():
    A=[]
    for cx,cy,n,s in((-8.5,5.5,150,1.6),(-3.5,8.2,190,1.9),(4.2,7.6,200,1.8),(8.6,4.0,140,1.5),(9.5,-1.5,90,1.3),(-10,-1,110,1.4),(0.6,10.2,170,1.7),(6.2,10.5,150,1.8),(-7.6,10.4,150,1.7)):
        p=rg.normal(0,s*.55,(n,2))+[cx,cy]; h=rg.uniform(1.0,3.4,n)*(.6+.4*np.exp(-((p-[cx,cy])**2).sum(1)/s**2)); z=BED.z(p[:,0],p[:,1])-.05
        A.append(np.c_[p,z,h,rg.uniform(.035,.075,n),rg.uniform(0,6.28,n),rg.uniform(0,6.28,n),rg.uniform(.05,.4,n)])
    return Plants(np.vstack(A))
PL=_plants()
def pond(cam,t,**k):
    fr=Frame(cam,skyLo=(.05,.14,.15),skyHi=(.16,.40,.42),sunDir=SUN,sunCol=(.62,.82,.74),wat=1.,absb=(.15,.070,.066),scat=(.0022,.0155,.0215),time=t)
    fr.bed=(BED,k); fr.plants=PL; fr.vol=1.5; fr.ao=.35; fr.aor=.35; fr.expo=1.05; fr.vig=.95; fr.sh=(V(0,1,0),9.); fr.shSoft=.0025; fr.bloom=.7; return fr
_S=None
def sim():
    global _S
    if _S is None: z=np.load(HERE+'a/sim.npz'); _S=(z['O'],z['born'])
    return _S
def att(fr,P): return np.exp(-np.linalg.norm(P-fr.cam.eye,axis=-1)*.105)
def specks(fr,P0,P1,col=WHT,al=1.,r=.017,hz=None):
    """glowing specks with a short trail, dimmed by the water"""
    a=att(fr,P0)*al; m=a>.02; col=np.broadcast_to(col,P0.shape)[m]; rr=np.broadcast_to(r,(len(P0),))[m]; fr.G.add(P1[m],P0[m],rr*.5,col,a[m]*.55,r2=rr[:].mean() if np.ndim(r)==0 else rr); fr.G.pts(P0[m],rr*2.4,col,a[m]*.75)
def wire(fr,c,h,al=1.,col=WHT,draw=1.,r=.010,ghost=.0):
    """a wire frame box, half-sizes h; draw 0..1 grows the edges"""
    c=np.asarray(c,'f8'); h=np.broadcast_to(np.asarray(h,'f8'),(3,)); E_=[]
    for ax in range(3):
        u,v=[k for k in range(3) if k!=ax]
        for su in(-1,1):
            for sv in(-1,1): a=c.copy(); a[u]+=su*h[u]; a[v]+=sv*h[v]; a[ax]-=h[ax]; e=a.copy(); e[ax]+=2*h[ax]*draw; E_.append((a,e))
    if draw>.01:
        A=np.array([e[0] for e in E_]);B=np.array([e[1] for e in E_]); d=B-A; ln=np.linalg.norm(d,axis=1); M=np.zeros((12,4,4)); M[:,3,3]=1; M[:,:3,:3]=basis(d)*np.stack([np.full(12,r),np.full(12,r),ln],1)[:,None,:]; M[:,:3,3]=A
        fr.B.add(CYL,M,np.asarray(col)*.9,alpha=al,rough=.25,metal=.3,emit=.9); fr.B.add(SPH,np.array([xf(p,r*1.5) for p in np.vstack([A,B])]),np.asarray(col)*.9,alpha=al,rough=.25,emit=.7); fr.G.add(A,B,r*5,col,.13*al)
def tag(fr,p,txt,size,col,a,dx=0,dy=0,w=600,anchor='c',font='Inter'):
    x,y,z=fr.cam.proj(np.asarray(p,'f8')); fr.text(txt,x+dx/1920,y+dy/1080,size,col,a,font=font,w=w,anchor=anchor)
def scrim(fr,x,y,rx,ry,a): # soft dark patch behind words (pixels)
    if a>0.003: fr.G2.add(V(x-max(rx-ry,1),y,0),V(x+max(rx-ry,1),y,0),ry*1.6,(.004,.02,.025),a,world=0)
# --------------------------------------------------------------- one long take: opening, first box, drain box
B1=V(-3.4,.5,1.6); B2=V(D[0],D[1],.8); HB=.8
tb1=q('b1')+.2; tb3=q('b3',1,1); tmv=q('b4')-.6; tc2=q('b4',1)-.2; tEnd=q('s1')-.45
def boxpos(t): k=ease(t,tmv,tc2-.1); return mix(B1,B2,k)+V(0,0,.55)*np.sin(np.pi*k)
def inside(P,c): return (np.abs(P-c)<HB).all(-1)
def crossings(c,t0,t1):
    O,b=sim(); i0,i1=int(t0*24),int(t1*24); X=O[i0:i1+1]; I=inside(X,c); bb=b[i0+1:i1+1]; e=(I[1:]&~I[:-1])&~bb; x=(~I[1:]&I[:-1])&~bb; ke,ne=np.where(e); kx,nx=np.where(x)
    return dict(ti=(ke+1+i0)/24,pi=X[ke+1,ne],to=(kx+1+i0)/24,po=X[kx+1,nx],tag=np.unique(ne),ne=ne)
_cr={}
def cr(k):
    if k not in _cr: _cr[k]=crossings(B1,tb1,tb3+.3) if k==1 else crossings(B2,tc2,tEnd+.6)
    return _cr[k]
def counters(fr,c,t,a,n):
    ni=int((c['ti']<=t).sum()); no=int((c['to']<=t).sum()); fr.text('in',.075,.80,36,tB,a,w=500,anchor='l'); fr.text(str(ni),.075,.875,96,tB,a,font='Corm',w=600,anchor='l'); fr.text('out',.165,.80,36,tA,a,w=500,anchor='l'); fr.text(str(no),.165,.875,96,tA,a,font='Corm',w=600,anchor='l')
def s_long(t):
    K=[(0,V(-7.6,-5.6,1.15)),(q('h3',0,1)+1.,V(-5.6,-5.9,2.0)),(q('h4',2,1),V(-6.5,-4.5,2.35)),(tmv-.2,V(-5.4,-4.7,2.2)),(tc2+.6,V(-.6,-5.3,2.0)),(tEnd+1,V(.4,-5.2,2.35))]
    A=[(0,V(-1.0,3.5,1.7)),(q('h3',0,1)+1.,V(-1.5,2.5,.9)),(q('h4',2,1),V(-3.35,.6,1.42)),(tmv-.2,V(-3.35,.6,1.42)),(tc2+.6,V(1.25,-.7,.85)),(tEnd+1,V(1.3,-.8,.8))]
    s=V(.05*np.sin(t*.31),0,.04*np.sin(t*.43)); eye=spline(t,K)+s; at=spline(t,A)
    fr=pond(Cam(eye,at,42,near=.06,far=60),t); O,b=sim(); k=min(int(round(t*24)),len(O)-1); P=O[k]; j=max(k-3,0); P1=O[j].copy(); bad=np.linalg.norm(P1-P,axis=1)>2.5; P1[bad]=P[bad]
    if t<.2: P1=P-F.vel(P,0.)*3/24
    c=boxpos(t); bx=ease(t,q('h4')+.6,q('h4',1)+.9); I=inside(P,c)&(t>tb1-.6); col=np.where(I[:,None],V(1.,.93,.70),WHT*.85); near=np.linalg.norm(P-eye,axis=1); al=np.where(I,1.5,.5+.0*near)*np.clip((near-.5)/1.,0,1)
    if t<tmv+.2 or t>tc2-.1: rr=np.where(I,.023,.015)
    else: rr=np.full(len(P),.016)
    specks(fr,P,P1,col,al,rr)
    if bx>0: wire(fr,c,HB,draw=float(bx))
    for n,a0,a1 in((1,tb1,tb3+.1),(2,tc2,tEnd+.2)):
        w=win(t,a0,a1,.5)
        if w>0:
            Z=cr(n)
            for tt,pp,cc in((Z['ti'],Z['pi'],BLU),(Z['to'],Z['po'],AMB)):
                x=t-tt; m=(x>=0)&(x<.7)
                if m.any(): fr.G.pts(pp[m],.06+.22*x[m],cc,(1-x[m]/.7)**2*1.1*w)
            counters(fr,Z,t,w,n)
    a=win(t,q('b3',1)-.1,tb3+1.2,.5); tag(fr,B1+V(0,0,HB),'just passing through',44,tW,a,dy=-52)
    a=win(t,q('b5',1)+.4,tEnd+.1,.5); tag(fr,B2+V(0,0,HB),'something is missing',44,tB,a,dy=-52)
    fr.text('specks show the water moving, sped up 4 times',.98,.955,32,tW,.95*win(t,q('b1')+.2,q('b2')+.3,.5),w=400,anchor='r')
    ta=win(t,.5,5.9,1.); scrim(fr,960,215,560,150,.45*ta); fr.text('Divergence',.5,.19,150,(1,1,1),ta,font='Corm',w=600,track=.03)
    fr.fade=float(ease(t,0,1.2)); fr.fade=max(fr.fade,0.); fr.dof=(float(np.linalg.norm((c if bx>.3 else at)-eye)),3.5); fr.sh=(V(at[0],at[1],0)*.6+V(0,0,0),6.); return fr
# --------------------------------------------------------------- halving
def reveal(fr,k):
    """the gravel over the drain opens on an iron grate"""
    if k<=0: return
    r=.30*k; fr.bed[1].update(pit=(D[0],D[1],r,0)); IR=V(.10,.11,.12); z=-.16
    fr.B.add(CYL,xf((D[0],D[1],-1.6),(.36,.36,.9)),(.01,.012,.015),rough=.9)
    a=np.linspace(0,2*np.pi,49); 
    for rr,w in((.27,.02),(.17,.012),(.08,.012)): fr.B.tube(np.c_[D[0]+rr*np.cos(a),D[1]+rr*np.sin(a),0*a+z],w,IR*1.6,rough=.4,metal=.8,emit=.25*k)
    for i in range(8): b_=i*np.pi/4; fr.B.tube(np.array([[D[0]+.03*np.cos(b_),D[1]+.03*np.sin(b_),z],[D[0]+.27*np.cos(b_),D[1]+.27*np.sin(b_),z]]),.012,IR*1.6,rough=.4,metal=.8,emit=.25*k)
    th=np.linspace(0,2*np.pi,65); fr.G.line(np.c_[D[0]+.31*k*np.cos(th),D[1]+.31*k*np.sin(th),0*th+.08],.03,BLU,.9*k)
S1=q('s1')
HALF=[((0-4,-3,0),(0,3,2.4)),((0,-3,0),(4,3,2.4)),((0,-3,0),(4,0,2.4)),((0,-3,0),(2,0,2.4)),((0,-1.5,0),(2,0,2.4)),((0,-1.5,0),(2,0,1.2)),((1,-1.5,0),(2,0,1.2)),((1,-1.5,0),(2,-.75,1.2)),((1,-1.5,0),(2,-.75,.6)),((1,-1.5,0),(1.5,-.75,.6)),((1.125,-1.125,0),(1.5,-.75,.6))]
s3=q('s3'); HT=[q('s1',1)+.1,q('s2',1)-.1,s3+.55,q('s3',1)+.1,q('s3',2)+.1]+[q('s3',2)+.85+.62*i for i in range(6)]
_fx={}
def hflux(i):
    if i not in _fx: lo,hi=HALF[i]; _fx[i]=-F.flux(lambda p:F.vel(p,HT[i]),lo,hi,400)/F.Q*F.Q_L
    return _fx[i]
def wallarrows(fr,lo,hi,t,al):
    lo,hi=V(*lo),V(*hi); s=hi-lo; m=s.min(); P=[];N=[]
    for ax in range(3):
        u,v=[k for k in range(3) if k!=ax]; nu,nv=max(2,min(5,int(round(s[u]/m*2)))),max(2,min(5,int(round(s[v]/m*2))))
        for sg,x in((-1,lo[ax]),(1,hi[ax])):
            if ax==2 and sg<0: continue
            for a in (np.arange(nu)+.5)/nu:
                for b_ in (np.arange(nv)+.5)/nv: p=V(0,0,0); p[ax]=x; p[u]=lo[u]+a*s[u]; p[v]=lo[v]+b_*s[v]; n=V(0,0,0); n[ax]=sg; P.append(p); N.append(n)
    P,N=np.array(P),np.array(N); vn=(F.vel(P,t)*N).sum(1); L=vn/np.abs(vn).max()*.40*min(m,1.6); A=np.where(L>0,1,0)[:,None]*0; dirn=N*L[:,None]; col=np.where((L>0)[:,None],AMB,BLU); tail=np.where((L>0)[:,None],P,P-dirn); ok=np.abs(L)>.03*m
    fr.B.arrows(tail[ok],dirn[ok],.026*min(m,1.2),col[ok],emit=1.1,alpha=al,nofog=1)
def s_halve(t):
    i=max([j for j,h in enumerate(HT) if t>=h],default=-1); z=ease(t,q('s3',2)+.6,HT[-1]+.6); rv=ease(t,HT[-1]+.55,HT[-1]+1.7); d=(t-S1)*.05
    eye=mix(V(-1.6+d,-9.6,8.4),V(-.1+d*.3,-4.0,3.0),z); at=mix(V(.1,-.1,.4),V(1.3,-.85,.15),z); eye=mix(eye,V(.75,-3.0,2.6),rv*.8)
    fr=pond(Cam(eye,at,42,near=.06,far=60),t); fr.env['absb']=(.075,.035,.033); fr.vol=.5; fr.sh=(V(0,0,0),7.); fr.shSoft=.0015; fr.shK=.35; fr.plants=PL
    lo,hi=(V(-4,-3,0),V(4,3,2.4)) if i<0 else map(lambda a:V(*a),HALF[i])
    if i>=1:
        plo,phi=(V(-4,-3,0),V(4,3,2.4)) if i==1 else map(lambda a:V(*a),HALF[i-1]); zk=ease(t,HT[i],HT[i]+.35); a,b_=mix(plo,lo,zk),mix(phi,hi,zk); fr.bed[1].update(zone=(a[0],a[1],b_[0],b_[1]),zoneK=.85*float(ease(t,HT[1],HT[1]+.5))*(1-rv*.6))
    P=sim_h(t); I=(P[0]>=lo-1e-6).all(1)&(P[0]<=hi).all(1) if i>=0 else np.zeros(len(P[0]),bool)
    specks(fr,P[0],P[1],np.where(I[:,None],V(1.,.93,.70),WHT*.8),np.where(I,1.1,.38),np.where(I,.024,.016))
    out=ease(t,q('s1',1)-.8,q('s1',1)-.1)*(1-ease(t,HT[1]+.0,HT[1]+.6))*.55
    if out>0: wire(fr,(0,0,1.2),(4,3,1.2),al=1.,col=V(.45,.6,.65),r=.008,draw=1.) if out>.3 else None
    if i>=0:
        k=ease(t,HT[i],HT[i]+.32); m=min(hi-lo); wa,wb=(lo,hi) if i<1 else (a,b_); wire(fr,(wa+wb)/2,(wb-wa)/2*(1+.12*(1-k)*(i<1)),r=.007+.007*min(m,1.),col=WHT if i==0 else V(.75,.88,1.)); 
        if i<5 or t>HT[-1]+.3: wallarrows(fr,lo,hi,t,(float(k) if i<1 else float(ease(t,HT[i]+.3,HT[i]+.55)))*(1-.999*float(ease(t,HT[-1]+.9,HT[-1]+1.5))))
        f=abs(hflux(i)); a=win(t,HT[i]+(.5 if i<2 else .02),(HT[i+1] if i+1<len(HT) else q('d1')-1.)-.0,.35 if i<5 else .1); tp=V((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,hi[2]); 
        fr.text('missing',.07,.79,34,tG,a if i<1 else 1.*(t<q('s4',1,1)+.9),w=500,anchor='l'); fr.text(f'{f:.1f}',.07,.87,110,tB if f>.5 else tW,a if i<1 else 1.*(t<q('s4',1,1)+.9),font='Corm',w=600,anchor='l'); fr.text('liters a second',.07,.94,30,tG,a if i<1 else 1.*(t<q('s4',1,1)+.9),w=400,anchor='l')
    tag(fr,(0,0,2.4),'the search area',36,tW,win(t,q('s1',1)-.7,HT[0]+.9,.4),dy=-60)
    reveal(fr,float(rv)); fr.bed[1].update(glowB=(D[0],D[1],.45,.25*float(rv)),colB=(.25,.55,1.)); tag(fr,(D[0],D[1],.1),'the drain',44,tB,win(t,HT[-1]+1.4,q('d1')-.75,.5),dx=300,dy=-30)
    fr.dof=(float(np.linalg.norm(at-eye)),2.); return fr
_H=None
def sim_h(t):
    global _H
    if _H is None: z=np.load(HERE+'a/simh.npz'); _H=(z['O'],float(z['t0']))
    O,t0=_H; k=int(np.clip(round((t-t0)*24),0,len(O)-1)); P=O[k]; P1=O[max(k-3,0)].copy(); b_=np.linalg.norm(P1-P,axis=1)>2.5; P1[b_]=P[b_]; return P,P1
# --------------------------------------------------------------- a number at every spot
DG=np.array([(x,y,z) for z in(.45,1.5) for y in(-2.33,-.83,.67,2.17) for x in(-3.13,-1.63,-.13,1.37,2.87,4.37)]); IDR=int(np.argmin(np.linalg.norm(DG-V(1.37,-.83,.45),axis=1))); DG[IDR]=V(1.37,-.83,.02)
def s_dots(t):
    t0=q('d1')-.7; k=t-t0; eye=V(-3.0+.16*k,-6.6,2.5+.03*k); at=V(.55,0,1.0); fr=pond(Cam(eye,at,42,near=.06,far=60),t,dim=.6); fr.vol=.8; P=sim_h(t); specks(fr,P[0],P[1],WHT*.8,.33,.014); reveal(fr,1.)
    p=DG[1]*0+V(-1.63,-2.33,1.5); s=ease(t,q('d1')+.2,q('d1',0,1)+.2); h=.8*(1-s)+.0; 
    if h>.02: wire(fr,p,h,r=.004+.008*(1-s))
    g=ease(t,q('d1',0,1)-.1,q('d1',0,1)+.5); i1=int(np.argmin(np.linalg.norm(DG-p,axis=1))); d=np.linalg.norm(DG-p,axis=1); tt=q('d1',1,1)-1.9+d*.16
    for j,pp in enumerate(DG):
        a=g if j==i1 else float(ease(t,tt[j],tt[j]+.4))
        if a<=0: continue
        dr=j==IDR; dist=np.linalg.norm(pp-eye); z=np.exp(-dist*.05)*1.35; fr.G.pts(pp,.13 if not dr else .55,WHT if not dr else BLU,a*z*(.8 if not dr else 1.)); fr.G.pts(pp,.035 if not dr else .10,WHT if not dr else V(.6,.8,1.),a,hard=1)
        if not .03<fr.cam.proj(pp)[0]<.97: continue
        tag(fr,pp,'0' if not dr else '−',int(np.clip(330/dist,26,64)) if not dr else 110,tW if not dr else tB,a*min(z,1),dx=26*6/dist if not dr else 0,dy=-22*6/dist if not dr else -84)
    a=win(t,q('d2')+.3,q('d3')-.45,.5); scrim(fr,960,180,620,170,.6*a); fr.text('divergence',.5,.12,120,(1,1,1),a,font='Corm',w=600,track=.03); fr.text('what flows out, minus what flows in, for a box shrunk to a dot',.5,.205,34,tW,a,w=400)
    fr.text('(divided by the size of the box)',.5,.245,26,tG,a,w=400); fr.dof=(7.,1.5); return fr
# --------------------------------------------------------------- spring, drain, passing through
FN=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float)
def boxarrows(fr,c,h,kind,k,t):
    pul=.5+.5*np.sin(t*3.); L=.62*k
    for n in FN:
        if kind==0: s=1 if n[0]!=0 and n[0]>0 else -1 if n[0]<0 else 0
        else: s=kind
        if s==0: continue
        a=c+n*h; e=c+n*(h+L); d=n*L; o=.10*((t*.8)%1.)
        fr.B.arrows(a+n*.05 if s>0 else e+n*.05,d if s>0 else -d,.034,AMB if s>0 else BLU,emit=1.0,nofog=1)
def s_three(t):
    k=t-q('d3'); eye=V(-.4+.05*k,-9.0,2.9); at=V(0,0,1.62); fr=pond(Cam(eye,at,31,near=.06,far=60),t,dim=.42); fr.env['scat']=(.0012,.008,.0115); fr.vol=.35; fr.sh=None; P=sim_h(min(t,q('d3')+3)); specks(fr,P[0],P[1],WHT*.7,.12,.012)
    for x,kind,t0,l1,l2,c in((-3.1,1,q('d3')-.1,'more out than in','a spring',tA),(0,-1,q('d3',2)-.1,'more in than out','a drain',tB),(3.1,0,q('d3',4)-.1,'perfectly even','passing through',tW)):
        a=ease(t,t0,t0+.5)
        if a<=0: continue
        p=V(x,0,1.75); wire(fr,p,.5,r=.011,al=float(a)); boxarrows(fr,p,.5,kind,float(ease(t,t0+.15,t0+.7)),t)
        if kind: 
            col=AMB if kind>0 else BLU; fr.G.pts(p,.35,col,.9*a); fr.B.add(SPH,xf(p,.07*float(a)),col,emit=2.)
        X,_,_=fr.cam.proj(p); fr.text('+' if kind>0 else '−' if kind<0 else '0',X,.13,120,c,a,font='Inter',w=500); fr.text(l1,X,.80,36,tW,a,w=500); fr.text(l2,X,.865,58,c,ease(t,t0+1.2,t0+1.7),font='Corm',w=600)
    return fr
# --------------------------------------------------------------- air in a balloon
BZ=np.linspace(0,1,120); BR=4.6*np.interp(BZ,[0,.12,.30,.46,.62,.74,.84,.92,.97,1.],[.20,.38,.68,.88,1.,.985,.87,.65,.40,0.]); 
from scipy.interpolate import PchipInterpolator as _PC
_bz=np.linspace(0,np.pi,60); _pr=_PC([0,.10,.28,.46,.62,.75,.86,.94,.985,1.],np.array([.19,.36,.66,.90,1.,.95,.77,.50,.24,0.])*4.6); HB_=10.4
rad=lambda z:np.maximum(_pr(np.clip(z/HB_,0,1)),0.)
_zz=np.linspace(0,HB_,2001); _A=np.pi*rad(_zz)**2; _Vab=np.concatenate([np.cumsum(((_A[1:]+_A[:-1])/2*np.diff(_zz))[::-1])[::-1],[0]]); VOLB=_Vab[0]
T0C,T1C=60.,110.; RHO=lambda T:273.15/(273.15+T); KEEP=(273.15+T0C)/(273.15+T1C)     # share of the air still inside after heating at constant pressure
TB0=q('a1',1)+.9; TB1=q('a2',1,1)+.2; DV=np.log(1/KEEP)/(TB1-TB0)                     # the same divergence everywhere in the warming air
def _airsim():
    r=np.random.default_rng(12); n=2600; z=np.interp(r.uniform(0,1,n*1),1-_Vab[::1]/VOLB,_zz); a=r.uniform(0,6.283,n); rr=np.sqrt(r.uniform(0,1,n)); Zs=[z.copy()]; dt=1/24/4; ext=np.zeros(n); E=[ext.copy()]
    N_=int((TB1-TB0+3)*24)
    for k in range(N_):
        for _ in range(4):
            on=1. if k/24<TB1-TB0 else 0.; w=-DV*np.interp(z,_zz,_Vab)/np.maximum(np.interp(z,_zz,_A),1e-3)*on; o=z<=0; z=np.where(o,z,z+w*dt); vm=DV*VOLB/_A[0]; ext=np.where(o,ext+dt*vm*(.4+.6*on),ext)
        Zs.append(z.copy()); E.append(ext.copy())
    return np.array(Zs),np.array(E),a,rr
_air=None
GOR=16
def _gores():
    M=[]; zs=np.linspace(0,HB_,41); r_=rad(zs)
    def band(j0,j1,b0,b1):
        T=[]
        for j in range(j0,j1):
            for i in range(5):
                u0,u1=b0+(b1-b0)*i/5,b0+(b1-b0)*(i+1)/5; f=lambda u,k:(lambda rr:np.array([rr*np.cos(u),rr*np.sin(u),zs[k]]))(r_[k]*(1+.035*np.sin(np.pi*(u-b0)/(b1-b0)))); s=(r_[j+1]-r_[j])/(zs[1]-zs[0]); nn=lambda u:norm(V(np.cos(u),np.sin(u),-s)); c=[(f(u0,j),nn(u0)),(f(u1,j),nn(u1)),(f(u1,j+1),nn(u1)),(f(u0,j+1),nn(u0))]
                for q_ in(0,1,2,0,2,3): T.append(np.r_[c[q_][0],c[q_][1]])
        return np.array(T,'f4')
    w=2*np.pi/GOR; cols=[V(.80,.10,.06),V(.92,.62,.12),V(.85,.80,.68)]
    for j0,j1,c in((0,6,0),(6,14,1),(14,18,2),(18,28,0),(28,32,2),(32,38,1),(38,40,0)): M.append((Mesh(band(j0,j1,-w/2,w/2),64),c))
    return M,w,cols
_gr=None
def _hills():
    n=1024; x=(np.arange(n)+.5)/n*2-1; X_,Y_=np.meshgrid(x,x); z=fnoise(n,2.1,21,2); return Terrain((z*1.6+np.clip(np.hypot(X_,Y_)-.25,0,1)*6*(.6+.4*fnoise(n,2.4,5,2))).astype('f4'),90.,norm(V(-.75,.55,.16)),1)
_hl=None
def s_balloon(t):
    global _air,_gr,_hl
    if _air is None: _air=_airsim(); _gr=_gores(); _hl=_hills()
    x=t-q('a1'); on=ease(t,TB0-.4,TB0+.2)*(1-ease(t,TB1-.1,TB1+.3)); an=np.radians(-96+1.1*x); eye=V(22.5*np.cos(an),22.5*np.sin(an),2.0+.05*x); at=V(1.7,0,3.15); sd=norm(V(-.75,.55,.13)); fl=(.85+.15*np.sin(t*31)*np.sin(t*17.3))*float(on)
    fr=Frame(Cam(eye,at,40,near=.2,far=400),skyLo=(.60,.30,.20),skyHi=(.012,.050,.19),sunDir=sd,sunCol=(1.5,.82,.42),fogC=(.23,.155,.19),fogD=.0075,fogH=.05,time=t,lampP=(0,0,1.6),lampC=tuple(V(2.6,1.15,.4)*fl),lampR=14.); fr.terr.append((_hl,dict(off=(0,0,-20.))))
    M,w,cols=_gr; dirc=np.arctan2(eye[1],eye[0])
    for i in range(GOR):
        ang=i*w; 
        if np.cos(ang-dirc)>.12: continue           # front cut away
        for j,(m,c) in enumerate(M): m_=xf(rot=rotz(ang)); fr.B.add(m,m_,cols[(c+(i%2 if c<2 else 0))%3 if c<2 else 2],rough=.8,emit=.015+.05*fl)
    zs=np.linspace(0,HB_,60)
    for sg in(-1,1):
        a_=dirc+sg*1.45; fr.B.tube(np.c_[rad(zs)*np.cos(a_),rad(zs)*np.sin(a_),zs],.035,V(.9,.8,.6),emit=.3)
    a_=np.linspace(0,2*np.pi,49); fr.B.tube(np.c_[rad(0)*np.cos(a_),rad(0)*np.sin(a_),0*a_],.04,V(.9,.8,.6),emit=.3)
    fr.B.add(CUBE,xf((0,0,-3.6),(1.5,1.2,1.05)),(.33,.19,.085),rough=.85); fr.B.add(CUBE,xf((0,0,-3.06),(1.6,1.3,.10)),(.16,.08,.04),rough=.7)
    for sx in(-1,1):
        for sy in(-1,1): fr.B.tube(np.array([[sx*.7,sy*.55,-3.05],[sx*.62,sy*.5,-1.5],[sx*.60,sy*.62,0]]),.022,V(.12,.11,.10))
    fr.B.add(CYL,xf((0,0,-1.55),(.22,.22,.35)),(.5,.52,.55),rough=.3,metal=.9); fr.B.tube(np.array([[-.62,-.5,-1.5],[.62,-.5,-1.5],[.62,.5,-1.5],[-.62,.5,-1.5],[-.62,-.5,-1.5]]),.03,V(.4,.4,.42),metal=.8,rough=.35)
    for px in(-.32,.30): fr.B.add(SPH,xf((px,-.1,-2.62),(.15,.15,.18)),(.42,.27,.19) if px<0 else (.62,.43,.33),rough=.7); fr.B.add(SPH,xf((px,-.1,-3.0),(.24,.2,.34)),(.08,.12,.22) if px<0 else (.35,.07,.06),rough=.8)
    if fl>0.02:
        for r_,c_,h_ in((.30,V(1.,.38,.07),2.6),(.17,V(1.,.75,.30),2.0),(.12,V(.35,.55,1.),.6)): zf=np.linspace(-1.2,-1.2+h_*(.9+.1*np.sin(t*23)),14); u=np.linspace(0,1,14); wb=.05*np.sin(t*19+u*6)*u; P_=np.c_[wb,wb*.6,zf]; fr.G.line(P_,r_,c_,1.1*fl*(1-u[:-1])**.6)
    Zs,E,a0,rr=_air; k=int(np.clip((t-TB0)*24,0,len(Zs)-1)); k1=max(k-2,0); 
    def pos(k):
        z=Zs[k]; o=z<=0; r=rr*rad(np.maximum(z,0))*.97; e=E[k]; r=np.where(o,r*(1+e*.33),r); zz=np.where(o,-e,z); jit=.05*np.sin(t*1.3+a0*7); return np.c_[r*np.cos(a0+.06*t),r*np.sin(a0+.06*t),zz+jit*(~o)],o,e
    P,o,e=pos(k); P1,_,_=pos(k1); al=np.where(o,np.clip(1-e/5.5,0,1),1.)*ease(t,q('a1')+.1,q('a1')+1.); fr.G.add(P1,P,.02,np.where(o[:,None],AMB,V(1.,.90,.62)),al*.5,r2=.05); fr.G.pts(P,.085,np.where(o[:,None],AMB,V(1.,.90,.62)),al*.85)
    a=win(t,TB0+.1,q('x1')-.6,.5); n=int(round(100*(1-(Zs[k]<=0).mean()))); T_=(T0C+273.15)/max((Zs[k]>0).mean(),.01)-273.15
    fr.G2.add(V(1500,490,0),V(1740,490,0),330,(.03,.025,.045),.40*a,world=0); fr.text('air left inside',.76,.375,34,tW,a,w=500,anchor='l'); fr.text(f'{n}%',.76,.455,110,tA,a,font='Corm',w=600,anchor='l'); fr.text(f'{int(round(T_))} °C inside',.76,.535,32,tW,a,w=400,anchor='l')
    b_=win(t,q('a2')-.1,q('x1')-.6,.5); tag(fr,(1.2,0,-.9),'out',46,tA,b_,dx=70); fr.text('front of the balloon cut away',.98,.955,26,tW,.75*win(t,q('a1')+.3,q('a2')-.2,.5),w=400,anchor='r')
    fr.ao=.35; fr.expo=.92; fr.bloom=.6; fr.sat=1.05; return fr
# --------------------------------------------------------------- the spring
S0=V(-4.4,-1.2,.05); QS=12.; DS=6.; RATE=QS*DS; _rs=np.random.default_rng(23); _sn=6000
def _hemi(n,r): z=r.uniform(.03,1,n); a=r.uniform(0,2*np.pi,n); s=np.sqrt(1-z*z); return np.c_[s*np.cos(a),s*np.sin(a),z]
_i=np.arange(_sn)+.5; _c=.03+.97*((_i*.7548776662)%1); _a=2*np.pi*((_i*.5698402910)%1); SDIR=np.c_[np.sqrt(1-_c*_c)*np.cos(_a),np.sqrt(1-_c*_c)*np.sin(_a),_c]; SJ=_rs.uniform(0,1,_sn)   # evenly spread directions
def rspec(age): return np.cbrt(3*QS/(2*np.pi)*np.maximum(age,0)+.12**3)
def spring_specks(t):
    """steady outflow: speck k leaves at (k+jitter)/RATE and rides the exact radial flow r^3 = 3Qt/2pi"""
    k1=int(t*RATE); k=np.arange(max(k1-_sn+1,0),k1); age=t-(k+SJ[k%_sn])/RATE; age=np.maximum(age,0); return k,age,SDIR[k%_sn]
AX=norm(V(.80,-.42,.42)); AU=norm(np.cross(V(0,0,1),AX)); AV=np.cross(AX,AU); HW_=.36; R1,R2=1.35,2.7
def cone(r,u,v): return S0+norm(AX+np.tan(HW_)*(np.asarray(u)[...,None]*AU+np.asarray(v)[...,None]*AV))*np.asarray(r)[...,None]
def incone(d): w=d@AX; return (w>0)&(np.abs(d@AU)<np.tan(HW_)*w)&(np.abs(d@AV)<np.tan(HW_)*w)
def coneframe(fr,k,r1=R1,r2=R2,r=.011,col=WHT):
    n=9; s=np.linspace(-1,1,n)
    for R_ in(r1,r2):
        for c in(-1,1): fr.B.tube(cone(np.full(n,R_),s,np.full(n,c)),r,col*.9,emit=.7,alpha=k); fr.B.tube(cone(np.full(n,R_),np.full(n,c),s),r,col*.9,emit=.7,alpha=k)
    for a in(-1,1):
        for b_ in(-1,1): fr.B.tube(cone(np.linspace(r1,r2,3),np.full(3,a),np.full(3,b_)),r,col*.9,emit=.7,alpha=k)
    for R_ in(r1,r2): 
        for c in(-1,1): fr.G.line(cone(np.full(n,R_),s,np.full(n,c)),.05,col,.13*k); fr.G.line(cone(np.full(n,R_),np.full(n,c),s),.05,col,.13*k)
T_C=q('x2',2)+.9; TX=q('x5')-.5
def spring_base(t,cam,dim=1.,sp=1.):
    fr=pond(cam,t,glowA=(S0[0],S0[1],.55,.35*dim),colA=(1.,.55,.18),dim=dim); fr.sh=(S0*1.,6.); fr.vol=1.0*dim; k,age,d=spring_specks(t); r=rspec(age); P=S0+d*r[:,None]; P1=S0+d*rspec(age-.10)[:,None]; fr.G.pts(S0+V(0,0,.1),.5,AMB,.55*dim); return fr,P,P1,d,r,age,k
def s_spring(t):
    x=t-q('x1'); z=ease(t,q('x2',1)-.3,q('x2',2,1)+.2); eye=mix(V(-7.6+.10*x,-7.6,2.1),V(-4.6+.03*x,-7.1,2.7),z); at=mix(V(-3.9,-.6,1.5),V(-2.9,-1.4,1.05),z)
    fr,P,P1,d,r,age,k=spring_base(t,Cam(eye,at,42,near=.06,far=60)); on=ease(t,q('x2',2),q('x2',2)+.9); I=incone(d)&(r>R1)&(r<R2)&(on>.5); fd=np.clip((7-r)/2.,0,1)
    specks(fr,P,P1,np.where(I[:,None],V(1.,.93,.70),WHT*.85),np.where(I,1.5,.55*(1-.35*on))*fd,np.where(I,.026,.017))
    pl=win(t,q('x2')+.2,q('x2',2)+.1,.4)
    if pl>0:
        for i in range(13): dd=SDIR[i*37]; rr=1.0+1.9*((i*.618)%1); p=S0+dd*rr; tag(fr,p,'+?',44,tA,pl*.9*np.exp(-.03*np.linalg.norm(p-eye)))
    if on>0:
        coneframe(fr,float(on)); u=np.array([-.55,.55,0,-.55,.55]); v=np.array([-.55,-.55,0,.55,.55])
        for R_,c,tt in((R1,BLU,q('x3')-.1),(R2,AMB,q('x3',1)-.1)):
            g=ease(t,tt,tt+.7)
            if g>0: P_=cone(np.full(5,R_),u,v); L=.88*(R1/R_)**2*g; dd=norm(P_-S0); fr.B.arrows(P_-dd*L if R_==R1 else P_,dd*L,.026,c,emit=1.0,nofog=1)
        a=win(t,T_C,TX-.1,.5); tr=3*0+2*np.pi/(3*QS); t1=(k+SJ[k%_sn])/RATE; ce=incone(d); 
        kk=np.arange(int((T_C-6)*RATE),int(t*RATE)+1); dd=SDIR[kk%_sn]; J=incone(dd); tb=(kk+SJ[kk%_sn])/RATE; ti=tb[J]+(R1**3-.12**3)*tr; to=tb[J]+(R2**3-.12**3)*tr; ni=int(((ti>T_C)&(ti<=t)).sum()); no=int(((to>T_C)&(to<=t)).sum())
        for tt,R_,cc in((ti,R1,BLU),(to,R2,AMB)):
            x_=t-tt; m=(x_>=0)&(x_<.5)&(tt>T_C)
            if m.any(): fr.G.pts(S0+dd[J][m]*R_,.05+.2*x_[m],cc,(1-x_[m]/.5)**2)
        fr.text('in',.075,.80,36,tB,a,w=500,anchor='l'); fr.text(str(ni),.075,.875,96,tB,a,font='Corm',w=600,anchor='l'); fr.text('out',.165,.80,36,tA,a,w=500,anchor='l'); fr.text(str(no),.165,.875,96,tA,a,font='Corm',w=600,anchor='l')
        tag(fr,cone(np.array(R1),0.,1.),'small side, fast',34,tB,win(t,q('x3')+.2,TX-.2,.5),dx=-60,dy=-46); tag(fr,cone(np.array(R2),0.,1.),'big side, slow',34,tA,win(t,q('x3',1)+.2,TX-.2,.5),dx=30,dy=-40)
        a=win(t,q('x3',3)-.1,q('x4',2)-.1,.4); tag(fr,cone(np.array(2.05),0.,-1.),'divergence 0',46,tW,a,dy=74)
        a=win(t,q('x4',2)+.1,TX-.1,.4); fr.G.pts(S0+V(0,0,.1),1.1,AMB,.5*a); tag(fr,S0,'+',120,tA,a,dy=-10,dx=-90)
    fr.text('sped up; the pond bed shapes the flow into half a ball',.98,.955,32,tW,.95*win(t,q('x1',1)+.2,q('x2')+1.5,.5),w=400,anchor='r'); fr.dof=(float(np.linalg.norm(at-eye)),2.); return fr
def shell(fr,r,a,col):
    if a<=0.01: return
    ph=np.linspace(0,2*np.pi,97)
    for el in np.radians([1,22.5,45,67.5]): fr.G.line(S0+r*np.c_[np.cos(el)*np.cos(ph),np.cos(el)*np.sin(ph),0*ph+np.sin(el)],.014,col,.55*a)
    e=np.linspace(0,np.pi/2,33)
    for p in np.arange(12)*np.pi/6: fr.G.line(S0+r*np.c_[np.cos(e)*np.cos(p),np.cos(e)*np.sin(p),np.sin(e)],.014,col,.55*a)
def patch(fr,r,a,div,col):
    n=9; s=np.linspace(-1,1,n)
    for c in np.linspace(-1,1,div+1): fr.B.tube(cone(np.full(n,r),s,np.full(n,c)),.013,col,emit=1.1,alpha=a); fr.B.tube(cone(np.full(n,r),np.full(n,c),s),.013,col,emit=1.1,alpha=a)
def s_shells(t):
    x=t-TX; eye=V(-4.4+.05*x,-8.3,3.3); at=V(-3.5,-1.3,1.25); fr,P,P1,d,r,age,k=spring_base(t,Cam(eye,at,42,near=.06,far=60),.62); fd=np.clip((7-r)/2.,0,1); specks(fr,P,P1,WHT*.85,.5*fd,.016)
    a1=ease(t,q('x5',1)-.1,q('x5',1)+.6); a2=ease(t,q('x5',1)+.9,q('x5',1)+1.7); ra,rb=1.35,2.7; shell(fr,ra*a1,a1,AMB); shell(fr,rb*a2,a2*.8,WHT)
    b_=ease(t,q('x6')+.2,q('x6')+.9); c_=ease(t,q('x6')+1.3,q('x6')+2.0)
    if b_>0: patch(fr,ra,float(b_),1,AMB)
    if c_>0: patch(fr,rb,float(c_),2,V(.9,.96,1.))
    tag(fr,cone(np.array(ra),0.,1.),'1 square',36,tA,b_,dy=-44,dx=-50); tag(fr,cone(np.array(rb),0.,1.),'4 squares',36,tW,c_,dy=-44,dx=10)
    g=ease(t,q('x6',1),q('x6',1)+.7)
    if g>0:
        p=cone(np.array(ra),0.,0.); dd=norm(p-S0); fr.B.arrows(p,dd*1.12*g,.045,AMB,emit=1.0,nofog=1)
        for u in(-.5,.5):
            for v in(-.5,.5): p=cone(np.array(rb),u,v); dd=norm(p-S0); fr.B.arrows(p,dd*.28*g,.03,V(.9,.96,1.),emit=1.,nofog=1)
        scrim(fr,960,1000,560,60,.6*ease(t,q('x6',1)+.5,q('x6',1)+1.1)); fr.text('twice as far: 4 × the area, ¼ the speed',.5,.925,52,tW,ease(t,q('x6',1)+.5,q('x6',1)+1.1),font='Corm',w=600)
    fr.dof=(float(np.linalg.norm(at-eye)),1.5); return fr
# --------------------------------------------------------------- electric charges
def dark(cam,t):
    fr=Frame(cam,skyLo=(.020,.026,.050),skyHi=(.006,.008,.018),sunDir=norm(V(-.5,-.6,.7)),sunCol=(1.1,1.1,1.2),time=t); fr.ao=0; fr.bloom=.8; fr.expo=1.15; return fr
def fib(n): i=np.arange(n)+.5; z=1-2*i/n; a=np.pi*(1+5**.5)*i; s=np.sqrt(1-z*z); return np.c_[s*np.cos(a),s*np.sin(a),z]
FB_=fib(26); CP,CM=V(-2.1,0,0),V(2.1,0,0)
def E2(P,k): 
    a=P-CP; b_=P-CM; return a/np.linalg.norm(a,axis=-1,keepdims=True)**3-k*b_/np.linalg.norm(b_,axis=-1,keepdims=True)**3
def elines():
    d=fib(48)@rotx(.3).T; p=CP+d*.33; path=[p.copy()]; al=np.ones(len(p),bool); T_=[al.copy()]
    for k in range(700):
        f=lambda x:norm(E2(x,1.)); st=.035*np.clip(np.minimum(np.linalg.norm(p-CP,axis=1),np.linalg.norm(p-CM,axis=1)),.6,4)[:,None]; m=p+f(p)*st/2; p=np.where(al[:,None],p+f(m)*st,p); al=al&(np.linalg.norm(p-CM,axis=1)>.33); path.append(p.copy())
    return np.array(path)
_el=None
def charge(fr,p,s,r=.30,a=1.):
    c=V(.95,.26,.12) if s>0 else V(.10,.32,.95); fr.B.add(SPH,xf(p,r*a+1e-4),c,rough=.3,emit=.35); fr.G.pts(p,1.0,c,.55*a); tag(fr,p,'+' if s>0 else '−',74,(1,1,1),a,w=500)
TE2=q('e2')-.5
def s_charge(t):
    global _el
    if _el is None: _el=elines()
    if t<TE2:
        x=t-q('e1'); an=np.radians(-75+2.2*x); eye=V(8.2*np.cos(an),8.2*np.sin(an),2.4); fr=dark(Cam(eye,V(0,0,0),40,near=.06,far=60),t); g0=ease(t,q('e1')+1.,q('e1')+2.4)
        w=1-ease(t,q('e1')+.7,q('e1')+2.2)
        if w>0: k,age,d=spring_specks(t); r=rspec(age); fd=np.clip((5-r)/2,0,1); fr.G.pts(d*r[:,None],.045,WHT,.5*fd*w)
        g=ease(t,q('e1')+2.0,q('e1')+3.1); charge(fr,V(0,0,0),1,a=float(ease(t,q('e1')+1.6,q('e1')+2.4)))
        for R_,L in((1.,1.0),(2.,.25),(3.,1/9)):
            gg=ease(t,q('e1')+2.0+R_*.25,q('e1')+2.8+R_*.25)
            if gg>0: P=FB_@rotz(R_).T*R_ if R_>1 else FB_*R_*.55; r_=R_ if R_>1 else .55; b0=1-.85*float(ease(t,q('e1',3)-.1,q('e1',3)+.5)); fr.B.arrows(FB_*R_,FB_*(L*.85*gg),.036 if R_<1.5 else .026,AMB*(.3+.7*b0),emit=.85*b0)
        b_=ease(t,q('e1',3)-.1,q('e1',3)+.6); u=norm(V(1,-.15,.12))
        if b_>0:
            p=u*1.; fr.B.arrows(p,u*.85*b_,.055,V(1.,.62,.18),emit=1.3); p2=u*2.; fr.B.arrows(p2,u*.2125*b_,.055,V(1.,.62,.18),emit=1.3); tag(fr,p+u*.4,'4',50,tA,b_,dy=-50); tag(fr,p2+u*.1,'1',50,tA,b_,dy=-50); fr.text('twice as far, ¼ the push',.5,.88,52,tW,b_,font='Corm',w=600)
        fr.text('arrows: the push on a small plus charge',.98,.955,26,tG,.9*win(t,q('e1')+2.8,TE2-.2,.5),w=400,anchor='r'); fr.fade=1-float(ease(t,TE2-.3,TE2)); return fr
    x=t-TE2; eye=V(-1.0+.10*x,-9.6,2.3); fr=dark(Cam(eye,V(0,0,0),40,near=.06,far=60),t); fr.fade=float(ease(t,TE2,TE2+.35)); charge(fr,CP,1); m=ease(t,q('e2')-.3,q('e2')+.4); charge(fr,CM,-1,a=1.)
    P=_el; 
    for i in range(P.shape[1]):
        Q_=P[:,i]; w=np.linalg.norm(Q_-CM,axis=1); end=int(np.argmax(w<=.34)) if (w<=.34).any() else len(Q_)-1; Q_=Q_[:end+1][::3]; u=np.clip((Q_[:,0]+2.6)/5.2,0,1)[:,None]; col=AMB*(1-u)+BLU*u; f=np.clip((7-np.linalg.norm(Q_,axis=1))/3,0,1); fr.G.line(Q_,.018,col,.45*f[:-1])
        ds=np.linalg.norm(np.diff(Q_,axis=0),axis=1); s=np.r_[0,np.cumsum(ds)]
        for z in(.8,2.0,3.4,5.):
            if z<s[-1]-.4:
                j=int(np.searchsorted(s,z)); 
                if j+1<len(Q_) and f[j]>.05: d=norm(Q_[min(j+1,len(Q_)-1)]-Q_[j-1]); fr.B.arrows(Q_[j],d*.30,.026,col[j],emit=.9)
    h=.62; K=[(q('e2')+.0,CP),(q('e2',1)-.35,CP),(q('e2',1)+.35,CM),(q('e2',2)-.45,CM),(q('e2',2)+.4,V(0,0,0))]; c=spline(t,K); c=c+V(0,0,1.0)*np.sin(np.pi*np.clip((c[0]+2.1)/4.2,0,1))*(t<q('e2',1)+.4); a=ease(t,q('e2')-.2,q('e2')+.4); wire(fr,c,h,r=.013,al=float(a))
    st=[(q('e2')+.7,q('e2',1)-.4,'spring','+',tA,CP),(q('e2',1)+.5,q('e2',2)-.5,'drain','−',tB,CM),(q('e2',2)+.6,q('m1')-.7,'divergence 0','',tW,V(0,0,0))]
    for t0,t1,s_,g,c_,p in st: w=win(t,t0,t1,.35); tag(fr,p+V(0,0,-h),s_,46,c_,w,dy=66)
    return fr
# --------------------------------------------------------------- a magnet
_mz=np.load(HERE+'a/mag.npz'); ML=[_mz[k] for k in _mz.files]; AZ=np.arange(6)*np.pi/3+.26
def _trough():
    M=[]; n=40; A=np.linspace(np.pi*.52,np.pi*1.72,n+1)
    for rr,s in((1.,1.),(.93,-1.)):
        for i in range(n):
            f=lambda a,z:np.r_[rr*np.cos(a),rr*np.sin(a),z,s*np.cos(a),s*np.sin(a),0]; q_=[f(A[i],0),f(A[i+1],0),f(A[i+1],1),f(A[i],1)]; M+=[q_[0],q_[1],q_[2],q_[0],q_[2],q_[3]]
    for a in(A[0],A[-1]):
        f=lambda rr,z:np.r_[rr*np.cos(a),rr*np.sin(a),z,-np.sin(a)*(1 if a==A[-1] else -1),np.cos(a)*(1 if a==A[-1] else -1),0]; q_=[f(.93,0),f(1,0),f(1,1),f(.93,1)]; M+=[q_[0],q_[1],q_[2],q_[0],q_[2],q_[3]]
    return Mesh(np.array(M,'f4'),64)
TRO=_trough()
def mline(L,a): return np.c_[L[:,1],L[:,0]*np.cos(a),L[:,0]*np.sin(a)]
MLN=[mline(L,a) for a in AZ for L in ML]          # each closes on itself; direction: north pole (+x) outward, back in through the south pole
def mcross(c,h):
    A=[];B=[]
    for L in MLN:
        I=(np.abs(L-c)<h).all(1); k=np.where(I[1:]!=I[:-1])[0]
        for j in k:
            lo,hi=L[j],L[j+1]; f=[]
            for ax in range(3):
                for s in(-1,1): w=c[ax]+s*h[ax]; d=hi[ax]-lo[ax]; u=(w-lo[ax])/d if abs(d)>1e-12 else -1; 
                p=None
            us=[(c[ax]+s*h[ax]-lo[ax])/(hi[ax]-lo[ax]) for ax in range(3) for s in(-1,1) if abs(hi[ax]-lo[ax])>1e-12]; us=[u for u in us if 0<=u<=1]; u=(min(us) if I[j] else max(us)) if us else .5; p=lo+(hi-lo)*u; (A if I[j+1] else B).append((p,norm(hi-lo)))
    return A,B
def s_mag(t):
    x=t-q('m1'); an=np.radians(-80+1.0*x); eye=V(.5+8.4*np.cos(an),8.4*np.sin(an),2.5); at=V(.35,0,0); fr=dark(Cam(eye,at,40,near=.06,far=60),t)
    Rm=np.array([[0,0,1.],[1.,0,0],[0,1.,0]])
    for x0,c in((0.,V(.80,.08,.07)),(-1.2,V(.70,.74,.80))): fr.B.add(TRO,xf((x0,0,0),(.42,.42,1.2),Rm),c,rough=.35,metal=.15,emit=.16)
    fl=ease(t,q('m1')+.3,q('m1',1)+.2)
    for L in MLN:
        Q_=L[::3]; r=np.linalg.norm(Q_-V(0,0,0),axis=1); ins=(np.abs(Q_[:,0])<1.2)&(np.hypot(Q_[:,1],Q_[:,2])<.42); f=np.clip((6.5-r)/3,0,1); ph=.75+.25*np.sin(np.arange(len(Q_))*.35-t*0); fr.G.line(Q_,.016,V(.40,.70,1.),(.42*f*fl*np.where(ins,1.25,1.))[:-1])
        ds=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]
        for z in(2.0,3.6):
            j=int(np.searchsorted(ds,z)); 
            if ds[-1]>z+1.2 and np.linalg.norm(L[j])<4.5: fr.B.arrows(L[j],norm(L[j+1]-L[j-1])*.28*fl,.024,V(.35,.62,1.),emit=.7)
    c1=V(1.25,0,0); K=[(q('m1',1)-.3,c1),(q('m2',1)-.2,c1),(q('m2',1)+.8,V(-1.25,0,0)),(q('m2',2)-.25,V(-1.25,0,0)),(q('m2',2)+.6,V(.3,0,1.3)),(q('m2',3)+.4,V(.3,0,1.3)),(q('m2',3)+1.3,V(2.9,-.3,.6))]; c=spline(t,K); h=V(.8,.8,.8); b_=ease(t,q('m1',1)-.2,q('m1',1)+.5); wire(fr,c,h,r=.013,al=float(b_))
    A,B=mcross(c,h); go=ease(t,q('m1',2)-.1,q('m1',2)+.8); gi=ease(t,q('m1',3)-.1,q('m1',3)+1.2)
    if t>q('m1',2)-.2:
        for S_,g,col in((B,go,AMB),(A,gi,BLU)):
            if g>0 and S_: p=np.array([s[0] for s in S_]); d=np.array([s[1] for s in S_]); fr.G.pts(p,.11,col,.5*g); fr.B.arrows(p if col is AMB else p-d*.34*g,d*.34*g,.026,col,emit=1.0)
        fr.text('out',.075,.80,36,tA,go,w=500,anchor='l'); fr.text(str(int(round(len(B)*float(go)))),.075,.875,96,tA,go,font='Corm',w=600,anchor='l'); fr.text('in',.165,.80,36,tB,gi,w=500,anchor='l'); fr.text(str(int(round(len(A)*float(gi)))),.165,.875,96,tB,gi,font='Corm',w=600,anchor='l'); fr.text('magnetic lines through the walls',.075,.935,26,tG,go,w=400,anchor='l')
    a=win(t,q('m2')-.1,q('m2',1)-.1,.3); tag(fr,c1+V(0,0,-.8),'divergence 0',46,tW,a,dy=70); a=win(t,q('m2',2)-.0,q('f1')-.7,.4); fr.text('always 0',.5,.90,56,tW,a,w=600); fr.text('magnet cut open to show the lines inside',.98,.955,26,tG,.9*win(t,q('m1')+.6,q('m1',3)+.5,.5),w=400,anchor='r')
    return fr
# --------------------------------------------------------------- the three together
_pt=[]
def panel(k):
    while len(_pt)<=k: pass
def s_trio(t):
    fr=dark(Cam(V(0,-6.2,1.2),V(0,0,-.05),40,near=.06,far=60,asp=640/1080),t); fr.vp=(1280*W//1920,0,W-1280*W//1920,H); a=ease(t,q('f1',3)-.2,q('f1',3)+.5); fr.env['skyLo']=tuple(V(*fr.env['skyLo'])*a); fr.env['skyHi']=tuple(V(*fr.env['skyHi'])*a)
    if a>0: wire(fr,(0,0,0),.72,r=.014,al=float(a))
    fs=[fr]; s1=ease(t,q('f1',3,0)+1.2,q('f1',3)+1.8)
    if a>0:
        out=1-ease(t,q('f1',3)+1.75,q('f1',3)+2.15); in_=ease(t,q('f1',3)+2.05,q('f1',3)+2.45); g=ease(t,q('f1',3)+.2,q('f1',3)+.8)
        dd=fib(14)@rotx(.4).T
        if out>0: fr.B.add(SPH,xf((0,0,0),.10),AMB,emit=2.2); fr.G.pts(V(0,0,0),.6,AMB,.8*g*out); fr.B.arrows(dd*.35,dd*.85*g*out,.034,AMB,emit=1.4)
        if in_>0: fr.B.add(SPH,xf((0,0,0),.10),BLU,emit=2.2); fr.G.pts(V(0,0,0),.6,BLU,.8*in_); fr.B.arrows(dd*1.2,-dd*.85*in_,.034,BLU,emit=1.4)
    fr.clip=[(int((t-q('f1',1)+.6)*24),0,ease(t,q('f1',1)-.3,q('f1',1)+.4)),(int((t-q('f1',2)+.6)*24),1,ease(t,q('f1',2)-.3,q('f1',2)+.4))]
    for x,s_,sub,c,k in((1/6,'gradient','the steepest way up',(1.,.80,.42),q('f1',1)),(.5,'curl','where it spins',(.45,.88,1.),q('f1',2)),(5/6,'divergence','where it begins and ends',tA,q('f1',3))): g=ease(t,k,k+.6); fr.text(s_,x,.12,84,c,g,font='Corm',w=600,track=.03); fr.text(sub,x,.90,36,tW,ease(t,k+.5,k+1.1),w=500)
    fr.vp=(1280*W//1920,0,W-1280*W//1920,H); return [fr]
# --------------------------------------------------------------- any flow, from two maps
import helm as Hm
_hz=np.load(HERE+'a/helm.npz'); HN=Hm.N; HR=Hm.R
SHFS=COMMON+SHADE+'''
in vec3 P; in vec2 uv; uniform sampler2D ht,cm; uniform float mapK,gridK,alpha; uniform vec3 colP,colN; uniform vec2 slope; layout(location=0) out vec4 o; layout(location=1) out vec4 g;
void main(){ vec3 q=texture(ht,uv).rgb; vec3 N=normalize(vec3(-q.gb*slope.x,1)); float m=texture(cm,uv).r; vec3 alb=vec3(.020,.030,.052); vec3 c=lit(P,N,alb,.42,0.,shad(P,N),1.); float a=clamp(abs(m),0.,1.); c+=(m>0.?colP:colN)*pow(a,.8)*mapK; float hh=q.r*9.; float w=fwidth(hh); float ln=1.-smoothstep(0.,1.3*w,.5-abs(fract(hh)-.5)); c+=vec3(.35,.45,.6)*ln*gridK*.35; vec2 e=min(uv,1.-uv); float ed=smoothstep(0.,.09,min(e.x,e.y)); c=mix(sky(normalize(P-eye),.35),c,ed*alpha); o=vec4(c,1); g=vec4(1./gl_FragCoord.w,a*mapK,0,1);}'''
shtP=Prog(TVS,SHFS)
class Sheet:
    def __init__(s,h,m):
        gy,gx=np.gradient(h,Hm.h); s.t=ftex(np.stack([h,gx,gy],-1)); s.m=ftex(m)
_sh=None
def bil(F_,x,y):
    from scipy.ndimage import map_coordinates as mc; c=[(np.asarray(y)+HR)/Hm.h-.5,(np.asarray(x)+HR)/Hm.h-.5]; return np.stack([mc(F_[...,k],c,order=1,mode='nearest') for k in range(F_.shape[-1])],-1) if F_.ndim==3 else mc(F_,c,order=1,mode='nearest')
HA,HBv=_hz['A'].astype('f8'),_hz['B'].astype('f8'); HILL=_hz['hill'].astype('f8'); PSI=_hz['psi']; ZS=2.3
_g1=np.linspace(-3.6,3.6,13); GA=np.stack(np.meshgrid(_g1,_g1),-1).reshape(-1,2); AR,BR=bil(HA,*GA.T),bil(HBv,*GA.T)
def _paths(F_,n=700,seed=6,T=34):
    r=np.random.default_rng(seed); p=r.uniform(-4.1,4.1,(n,2)); O=[p.copy()]
    for k in range(T): v=bil(F_,*p.T); m=p+v*(1/48)*.9; p=p+bil(F_,*m.T)*(1/24)*.9; O.append(p.copy())
    return np.array(O),r.uniform(0,1,n)
_pp={}
def flowspecks(fr,name,F_,ctr,s,t,al,col,hill=None):
    if al<=.01: return
    if name not in _pp: _pp[name]=_paths(F_)
    O,ph=_pp[name]; T=len(O)-1; k=((t*24/T+ph)%1)*T; i=np.minimum(k.astype(int),T-1); f=(k-i)[:,None]; r=np.arange(O.shape[1]); P=O[i,r]*(1-f)+O[i+1,r]*f; j=np.maximum(i-10,0); P0=O[j,r]; e=np.clip(np.minimum(k,T-k)/7,0,1)*np.clip((4.2-np.abs(P).max(1))/.8,0,1)
    zf=lambda p:(bil(HILL,*p.T)*ZS*hill if hill is not None else 0*p[:,0])+.05; w=lambda p:np.c_[p*s,zf(p)*s]+ctr; fr.G.add(w(P0),w(P),.012*s,col,al*e*.8,r2=.035*s); fr.G.pts(w(P),.075*s,col,al*e*.8)
def flowarrows(fr,Vv,ctr,s,g,col,hill=0.,k=.30,tail=None,ord_=None):
    L=np.linalg.norm(Vv,axis=1); D_=Vv*k*np.minimum(1,.95/(k*np.maximum(L,1e-6)))[:,None]; z=bil(HILL,*GA.T)*ZS*hill+.10; e=bil(HILL,*(GA+D_*.0+D_).T)*ZS*hill+.10; T_=np.c_[GA-D_*0,z]; G_=np.c_[D_,e-z]; g=np.broadcast_to(g,(len(GA),)); m=(g>.02)&(L*k>.03); fr.B.arrows((T_*s+ctr)[m],(G_*s*g[:,None])[m],.046*s,col,emit=.8)
def drawsheets(L):
    def f(fr,e):
        for S_,ctr,s,hill,mapK,cp,cn,gk,al in L:
            if al<=.01: continue
            S_.t.use(0); S_.m.use(1); shtP.set(**e).set(ht=0,cm=1,ext=HR*s,zs=ZS*s*hill,off=tuple(ctr),mapK=float(mapK),gridK=float(gk),alpha=float(al),colP=tuple(cp),colN=tuple(cn),slope=(ZS*hill,0.)); _va.render()
    return f
_va=ctx.vertex_array(shtP.p,[(GV,'2f','p')],GI)
CG,CV=V(.12,.95,.55),V(.75,.25,1.)
def s_helm(t):
    global _sh
    if _sh is None: d=_hz['div'];c=_hz['cur']; _sh=(Sheet(_hz['hill'],d/np.abs(d).max()*1.),Sheet(PSI*0,c/np.abs(c).max()*1.),Sheet(PSI*0,PSI*0))
    f2=q('f2',2); t3=q('f3'); f4=q('f4'); x=t-q('f2'); an=np.radians(-92+.35*x); up=ease(t,f4-.3,f4+1.8)*(1-ease(t,q('f4',2)+.3,q('f4',2)+2.)); R_=13.6; el=np.radians(58-26*float(up)); fr=dark(Cam(V(R_*np.cos(an)*np.cos(el),R_*np.sin(an)*np.cos(el),R_*np.sin(el)),V(0,-.35,.1+.75*float(up)),33,near=.1,far=80),t); fr.sh=(V(0,0,0),8.); fr.shK=.7
    split=ease(t,f2-.2,f2+1.3); join=ease(t,q('f4',2)-.1,q('f4',2)+1.5); sep=split*(1-join); s=1-.27*float(split)*(1-float(join)); X_=3.75*float(sep); cL,cR=V(-X_,0,.004),V(X_,0,-.004)
    m1=ease(t,q('f2',3)-.1,q('f2',3)+.9); m2=ease(t,q('f2',4)-.1,q('f2',4)+.7); gone=ease(t,t3+.3,q('f3',0,1)+.5); hi=ease(t,f4+.2,f4+1.7)*(1-join); dn=ease(t,f4+1.7,f4+2.9); sp=ease(t,q('f4',1)+.1,q('f4',1)+1.4); keep=1-ease(t,q('f4',2)+.9,q('f5')+.2); mk=1-.0*join
    orig=1-gone; fin=ease(t,q('f4',2)+1.4,q('f5')+.3)
    L=[(_sh[0],cL,s,float(hi),m1*(1-fin)*(1-.62*dn),V(1.,.50,.12)*1.5,V(.12,.38,1.)*1.7,float(hi),1.)]
    if sep>.004: L.append((_sh[1],cR,s,0.,m2*(1-fin)*(1-.62*sp),CG*1.2,CV*1.4,0.,1.))
    fr.extra=drawsheets(L)
    full=AR+BR; WA=V(.80,.90,1.)
    if orig>0:
        blow=np.clip(1-(gone*2.2-(GA[:,0]+4)/8*1.2),0,1)
        for c_ in((cL,cR) if split>0 else (V(0,0,0),)): flowarrows(fr,full,c_,s,blow*ease(t,q('f2')+.0,q('f2')+1.0),WA); flowspecks(fr,'full',HA+HBv,c_,s,t,.7*orig,WA)
    if dn>0 and fin<1: flowarrows(fr,AR,cL,s,dn*(1-fin),V(1.,.62,.20),hill=float(hi)); flowspecks(fr,'A',HA,cL,s,t,.8*dn*(1-fin),V(1.,.75,.4),hill=float(hi))
    if sp>0 and fin<1: flowarrows(fr,BR,cR,s,sp*(1-fin),V(.25,1.,.60)); flowspecks(fr,'B',HBv,cR,s,t,.8*sp*(1-fin),V(.5,1.,.8))
    if fin>0: flowarrows(fr,full,V(0,0,0),1.,fin,WA); flowspecks(fr,'full',HA+HBv,V(0,0,0),1.,t,.8*fin,WA)
    lab=lambda s_,x,y,sz,c,a,**k:fr.text(s_,x,y,sz,c,a,**k); en=q('f4',2)
    lab('where it springs or drains',.29,.10,44,tA,m1*(1-ease(t,f4-.2,f4+.3)),font='Corm',w=600); lab('where it spins',.71,.10,44,(.55,1.,.78),m2*(1-ease(t,q('f4',1)-.2,q('f4',1)+.3)),font='Corm',w=600)
    lab('hills and pits, water running down',.29,.10,44,tA,win(t,f4+.4,en+.7,.4),font='Corm',w=600); lab('whirls',.71,.10,44,(.55,1.,.78),win(t,q('f4',1)+.4,en+.7,.4),font='Corm',w=600); lab('+',.5,.42,110,tW,win(t,q('f4',1)+1.2,en+.5,.3),w=500)
    lab('divergence',.29,.165,30,tG,m1*(1-ease(t,f4-.2,f4+.3)),w=400); lab('curl',.71,.165,30,tG,m2*(1-ease(t,q('f4',1)-.2,q('f4',1)+.3)),w=400); lab('gradient',.29,.165,30,tG,win(t,f4+.4,en+.7,.4),w=400)
    ah=win(t,q('f5')+.2,q('c1')-.6,.5); scrim(fr,960,1014,760,62,.75*ah); fr.text('Helmholtz’s theorem: true for any smooth flow that dies away far from the center',.5,.945,35,(1,1,1),ah,w=500)
    fr.fade=1.; return fr
# --------------------------------------------------------------- the end
def s_end(t):
    t0=q('c1')-.7; k=ease(t,q('c2')-1.2,DUR-1.); eye=mix(V(-.3,-4.1,1.75),V(-3.4,-9.2,3.4),k)+V(.02*(t-t0),0,0); at=mix(V(1.25,-.7,.7),V(.4,2.5,1.4),k); fr=pond(Cam(eye,at,42,near=.06,far=60),t); O,b=sim(); i=min(int((t-t0)*24)+100,len(O)-1); P=O[i]; P1=O[i-3].copy(); bad=np.linalg.norm(P1-P,axis=1)>2.5; P1[bad]=P[bad]
    c=V(D[0],D[1],.62); h=.6; I=inside_(P,c,h); near=np.linalg.norm(P-eye,axis=1); specks(fr,P,P1,np.where(I[:,None],V(1.,.93,.70),WHT*.85),np.where(I,1.5,.5)*np.clip((near-.5),0,1),np.where(I,.023,.015)); wire(fr,c,h,r=.010+.004*k); reveal(fr,1.); fr.bed[1].update(glowB=(D[0],D[1],.45,.22),colB=(.25,.55,1.))
    a=win(t,q('c1',1)-.1,q('c2')-.4,.5); scrim(fr,960,168,480,120,.55*a); fr.text('divergence = out − in',.5,.12,84,(1,1,1),a,font='Corm',w=600); fr.text('for a tiny box, divided by its size',.5,.195,36,(1,1,1),a,w=500)
    fr.text('Don’t look for the drain. Count what’s missing.',.5,.13,62,(1,1,1),win(t,q('c2'),DUR+2,.7),font='Corm',w=600); fr.dof=(float(np.linalg.norm(c-eye)),3.); fr.sh=(V(.6,0,0),7.); fr.fade=1-float(ease(t,DUR-1.7,DUR-.2)); return fr
def inside_(P,c,h): return (np.abs(P-c)<h).all(-1)
SHOTS=[(0,s_long),(q('s1')-.45,s_halve),(q('d1')-.7,s_dots),(q('d3')-.45,s_three),(q('a1')-.6,s_balloon),(q('x1')-.6,s_spring),(TX,s_shells),(q('e1')-.6,s_charge),(q('m1')-.6,s_mag),(q('f1')-.6,s_trio),(q('f2')-.6,s_helm),(q('c1')-.7,s_end)]
SOFT={1}                                              # cut without a dip to black
def frame(t):
    i=max(j for j,(a,_) in enumerate(SHOTS) if t>=a-1e-6); f=SHOTS[i][1](t); k=1.
    if i>0 and i not in SOFT: k*=float(ease(t,SHOTS[i][0]-.02,SHOTS[i][0]+.32))
    if i+1<len(SHOTS) and i+1 not in SOFT: k*=1-float(ease(t,SHOTS[i+1][0]-.28,SHOTS[i+1][0]))
    for g in (f if isinstance(f,list) else [f]): g.fade*=k
    return f
