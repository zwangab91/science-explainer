from eng import *
import lab as L,table as TB,cone as CN,ring as RG
TAU=2*np.pi;GOLD=np.array([1.,.62,.16]);BLU=np.array([.10,.55,1.]);tGO=(1.,.80,.45);tVI=(.80,.60,1.);LOW=False
def Q(id,i=0,e=0): return q(id,i,e)
def u01(t,a,b): return float(np.clip((t-a)/(b-a),0,1))
def e01(t,a,b): return float(ss(a,b,t))
ph=lambda t:8.*t
# ------------------------------------------------ overlays on the wave sheet
def swirl(cam,t,k,al=1.,ytop=.3,n=11):
    """lines of the vector potential: circles, strength 1/r; direction z->x for flux pointing up"""
    if k<.01: return
    rg=np.random.default_rng(5)
    for i,r in enumerate(np.linspace(.78,4.3,n)):
        m=int(2+r*1.6);om=1.9/r**1.35;ln=min(.62/r**.35,1.)
        for j in range(m):
            th=j*TAU/m+rg.uniform(0,.8)-om*t*(.35+.65*1);a=th+np.linspace(0,ln,22) # head at a[0]
            P=np.stack([r*np.cos(a),np.full(22,.06),L.CZ+r*np.sin(a)],1);v=L.vis(cam,P,ytop)*(np.abs(P[:,2])>.12)*ss(-3.2,-2.2,P[:,2])
            if P[:,2].min()<.1: # stay behind the plate from this side
                v=v*(P[:,2]>.1)
            xy,z=cam(P);b=k*min(1.,1.15/r)*al*v*np.linspace(1,0,22)**1.2
            line(xy,GOLD*b[:,None]*1.5,cam.px(z)*.018)
            if v[0]>0:
                d=xy[0]-xy[2];d/=np.linalg.norm(d)+1e-6;nn=np.array([-d[1],d[0]]);h=float(cam.px(z[0]))*.13;V=np.zeros((3,8));V[:,:2]=[xy[0]+d*h*1.2,xy[0]+nn*h*.62,xy[0]-nn*h*.62];V[:,2:5]=GOLD*b[0]*1.6;raw(V,0)
S0=np.array([0,-2.5]);SC=np.array([0,L.ZS-.05])
def route(sg,u):
    """common start -> opening -> middle of the screen (x,z), u 0..1 by distance"""
    A,B=S0,np.array([sg*L.D,0.]);l1=np.hypot(*(B-A));l2=np.hypot(*(SC-B));s=np.asarray(u)*(l1+l2);s=s[...,None]
    return np.where(s<l1,A+(B-A)*s/l1,B+(SC-B)*(s-l1)/l2)
def abph(sg,u,al):
    U=np.linspace(0,max(u,1e-4),60);p=route(sg,U);a=np.unwrap(np.arctan2(p[:,1]-L.CZ,p[:,0]));return al*(a[-1]-a[0])
def dial(x,y,r,an,col,k,lab=None):
    """hand of the clock: straight up = crest; turning clockwise with distance"""
    if k<.01: return
    dots([[x,y]],r*1.02,np.array([.012,.02,.035])*k,3,a=k*.88);c=np.linspace(0,TAU,60);line(np.stack([x+r*np.cos(c),y+r*np.sin(c)],1),np.array(col)*k*.9,max(r*.035,1.2),k)
    d=np.array([np.sin(an),-np.cos(an)]);arrow(np.array([x,y])-d*r*.45,d*r*1.28,np.array([1.,.98,.94])*k*1.25,max(r*.055,2.2),r*.5,k)
def pathline(cam,sg,u0,u1,col,k,ytop=.3,wd=.02):
    if u1-u0<1e-3 or k<.01: return
    p=route(sg,np.linspace(u0,u1,90));P=np.stack([p[:,0],np.full(90,.07),p[:,1]],1);v=L.vis(cam,P,ytop);xy,z=cam(P);line(xy,np.array(col)[None]*(k*v)[:,None],cam.px(z)*wd)
def meter(t,al,k,x=1440,y=950):
    if k<.01: return
    text('MAGNET',x,y-34,22,'im',tVI,k,tr=4);text('OFF' if al<.004 else 'ON',x+400,y-34,22,'ib',tW if al>.004 else tG,k,'r',tr=3)
    line(np.array([[x,y],[x+200,y],[x+400,y]],float),np.array([.05,.05,.075])*k,4);
    if al>.004: xx=np.linspace(x,x+400*min(al,1),20);line(np.stack([xx,np.full(20,float(y))],1),np.array([.62,.25,1.])*k*1.3,4)
# ------------------------------------------------ A hook
def al_a(t): return kf(t,(Q('a4')+.55,0),(Q('a4',0,1)+2.9,.5))
def on_a(t): return float(kf(t,(Q('a1',1)-.1,0),(Q('a1',1)+.7,1),(Q('a3',0)-.1,1),(Q('a3',0)+.8,0),(Q('a4')+.45,0),(Q('a4')+1.,1.)))
def s_a(t):
    T1=Q('a2',0)-.35;T2=Q('a3',0)-.2
    if t<T1+.5: # close on the coil
        w=e01(t,0,1.6)*(1-e01(t,T1-.3,T1+.5));cam=Cam(kf(t,(0,(-3.9,2.3,4.6)),(9.5,(-3.3,1.9,3.2))),kf(t,(0,(.35,1.05,.95)),(9.5,(.1,.95,.95))),36)
        L.live(t,lambda x:0.,0.,1);L.draw(cam,w,0.,0.,on_a(t),t=t,sheet=0.,scr=.05,amb=1.05)
    if t>T1-.3 and t<T2+.5: # one electron, many times
        w=e01(t,T1-.3,T1+.5)*(1-e01(t,T2-.3,T2+.5));per=3.6;tt=t-T1+.2;u=.10+.80*(tt%per)/per;kp=win(tt%per,-.2,per,.35,.35)
        cam=Cam(kf(t,(T1,(-4.4,3.5,-4.3)),(T2,(-3.7,3.7,-3.9))),(.1,-.2,3.8),41);n=int(max(tt-per*.93,0)//per+1) if tt>per*.93 else 0
        g=((tt-per*.93)%per);L.build(n,1.6,5.,6*np.exp(-g*3) if n else None)
        L.draw(cam,w,.5,14*t,on_a(t),t=t,sheet=kp,pkt=(.5,u),scr=1.);al=al_a(t)
    if t>T2-.3: # stripes
        w=e01(t,T2-.3,T2+.5)*(1-e01(t,DB[0]-.4,DB[0]+.4));cam=Cam(kf(t,(T2,(-3.9,3.0,-2.9)),(DB[0],(-3.2,2.3,-1.0))),kf(t,(T2,(.3,-.1,4.8)),(DB[0],(.55,.0,6.))),41)
        L.live(t,al_a);L.draw(cam,w,al_a(t),ph(t),on_a(t),t=t)
        meter(t,al_a(t)*2 if al_a(t)>0 else 0,win(t,T2+.4,DB[0]-.2))
    k=win(t,.9,4.75,.9,.6);text('The Aharonov–Bohm Effect',960,905,104,'cb',tW,k,'m')
DB=(Q('b1')-.3,Q('c1')-.25);DC=Q('d1')-.3;DD=Q('e1')-.3;DE_=Q('f1')-.3;DF=Q('f5',2)-.2;DG=Q('g1')-.25
# ------------------------------------------------ B compasses
def Lf(t): return float(np.exp(kf(t,(Q('b2',1)-.1,np.log(2.6)),(Q('b2',1,1)+.2,np.log(6.5)),(Q('b2',2,1),np.log(17.)),(Q('b2',3,1)+.6,np.log(64.)))))
ND=TB.Needles(Lf,DB[0]-.5,DB[1]+.6)
def s_b(t):
    w=e01(t,DB[0]-.4,DB[0]+.4)*(1-e01(t,DB[1]-.4,DB[1]+.4));cam=Cam(kf(t,(DB[0],(0,7.6,-6.6)),(DB[1],(0,9.0,-6.9))),(0,0,-.1),43)
    sw=kf(t,(Q('b2')+.3,-1.4),(Q('b2',0,1)-.3,1.5));sw=99 if sw>1.45 else sw
    TB.draw(cam,w,t,Lf(t),sw,1. if t>Q('b2') else 0.,e01(t,Q('b2',4)-.6,Q('b2',4)+.3),ND(t),la=e01(t,Q('b1',2)-.4,Q('b1',2)+.8))
# ------------------------------------------------ C two openings
def nb(t):
    T=Q('c2',1)-.2
    if t<T: return max(0,int((t-Q('c2',0)+.2)*4.5))
    return min(9000,10*np.exp((t-T)*2.35))
def s_c(t):
    T1=Q('c2')-.35;T2=Q('c3',0)-.2;T3=Q('c4')-.3
    if t<T1+.5:
        w=e01(t,DB[1]-.4,DB[1]+.4)*(1-e01(t,T1-.3,T1+.5));per=2.4;tt=t-DB[1]+.3;u=.10+.80*(tt%per)/per;kp=win(tt%per,-.2,per,.3,.3);n=int(max(0,(tt+.07*per)//per))
        cam=Cam(kf(t,(DB[1],(-4.6,3.4,-4.6)),(T1,(-3.8,3.3,-4.1))),(.1,-.2,3.6),41);L.build(n,1.6,5.);L.draw(cam,w,1.1,14*t,0,t=t,sheet=kp,pkt=('nc',u),ybot=30.)
    if t>T1-.3 and t<T2+.5:
        w=e01(t,T1-.3,T1+.5)*(1-e01(t,T2-.3,T2+.5));n=nb(t);cam=Cam(kf(t,(T1,(-.9,.5,3.7)),(T2,(-.5,.6,2.9))),(0,-.05,8.4),40)
        L.build(n,float(np.interp(np.log(n+1),[0,3,9.1],[2.2,1.8,.34])),float(np.interp(np.log(n+1),[0,3,9.1],[4.,3.2,1.5])),1.5 if n<40 else 0.)
        L.draw(cam,w,1.1,0,0,t=t,sheet=0,ybot=30.)
        text(f'{int(n):,} electrons',960,985,34,'i',tW,win(t,T1+.5,T2))
    if t>T2-.3 and t<T3+.6:
        w=e01(t,T2-.3,T2+.5)*(1-e01(t,T3-.3,T3+.6));cam=Cam(kf(t,(T2,(-4.0,4.6,-4.4)),(T3,(-2.4,5.4,-3.2))),(0,-.4,3.9),42)
        L.live(t,lambda x:1.1);L.draw(cam,w,1.1,ph(t),0,t=t,ybot=30.,reveal=kf(t,(T2,-1.),(Q('c3',1)+.2,1.),(Q('c3',1,1)-.4,9.5)),scr=float(ss(Q('c3',1,1)-1.3,Q('c3',1,1),t))*.95+.05)
    if t>T3-.3:
        w=e01(t,T3-.3,T3+.6)*(1-e01(t,DC-.4,DC+.4));cam=Cam(kf(t,(T3,(-.9,2.7,2.7)),(DC,(-.6,2.45,3.1))),(.1,.42,8.2),36)
        L.live(t,lambda x:1.1);L.draw(cam,w,1.1,ph(t),0,t=t,ybot=30.)
        for x0,s,k in((0.,'crest meets crest',win(t,Q('c4')+.1,DC-.2)),(XDK,'crest meets trough',win(t,Q('c4',1)+.1,DC-.2))):
            p,_=cam([x0,1.38,8.4]);o_=-190 if x0==XDK*0 else 190
            o_=190 if x0==0 else -190
            line(np.array([p,p+[0,-34],p+[o_*.25,-60]]),np.array([.7,.8,.9])*k*.7,1.4);text(s,p[0]+o_*.25,p[1]-78,34,'i',tCY if x0==0 else tG,k,'l' if o_>0 else 'r')
_pk=lambda I,a,b:L.xs[(L.xs>a)&(L.xs<b)][np.argmax(I[(L.xs>a)&(L.xs<b)])]
XDK=_pk(-L.INC,.15,.65)
# ------------------------------------------------ D coil goes in, stripes slide
def al_d(t): return float(kf(t,(Q('d3')+.1,0),(Q('d3',1,1)+.6,.5),(Q('d4',2),.5),(Q('d4',2)+1.2,.25),(Q('d4',3)+1.,.25),(Q('d4',3,1),.6),(Q('d5')+.6,.6),(Q('d5',0,1)-.6,1.)))
def on_d(t): return float(ss(Q('d3')+.0,Q('d3')+.7,t))
_aa=np.linspace(0,1,101);_px=[0.]
for a in _aa[1:]: _px.append(_pk(L.inten(min(a,.9999)) if a<1 else L.IA[10],_px[-1]-.12,_px[-1]+.12))
XPK=np.array(_px)
def s_d(t):
    T1=Q('d2')-.45;w0=e01(t,DC-.4,DC+.4)
    if t<T1+.6:
        w=w0*(1-e01(t,T1-.3,T1+.6));dr=e01(t,Q('d1',1)+.1,Q('d1',1)+1.9);yb=6.5*(1-dr) if dr<1 else 0;yb=-30. if dr>=1 else 6.5-8.3*dr
        cam=Cam(kf(t,(DC,(-3.6,4.4,-4.6)),(T1,(-3.4,3.8,-3.2))),kf(t,(DC,(0,.3,3.2)),(T1,(.1,-.1,3.4))),42)
        x=e01(t,Q('d1',1)+1.2,Q('d1',1)+2.1);L.live(t,lambda x:1.1 if x<Q('d1',1)+1.6 else 0.)
        if x<1: L.draw(cam,w*(1-x),1.1,ph(t),0,t=t,ybot=yb)
        if x>0: L.draw(cam,w*x,0.,ph(t),0,t=t,ybot=yb,cutw=e01(t,Q('d1',1)+2.2,Q('d1',1)+3.4))
    if t>T1-.3:
        T2=Q('d4')-.2;w=e01(t,T1-.3,T1+.6)*(1-e01(t,DD-.4,DD+.4));al=al_d(t)
        cam=Cam(kf(t,(T1,(-3.5,2.6,-1.6)),(T2,(-3.3,2.3,-.9)),(T2+2.2,(-2.7,1.5,1.0)),(DD,(-2.5,1.6,.8))),kf(t,(T1,(.4,-.1,5.6)),(T2,(.4,.0,6)),(T2+2.2,(-.3,.5,8.)),(DD,(-.3,.5,8.))),40)
        L.live(t,al_d);L.draw(cam,w,al,ph(t),on_d(t),t=t);meter(t,al,win(t,T1+.3,DD-.2))
        k=win(t,Q('d4',1)-.2,Q('d5')+.6)
        if k>.01: # fixed outline of the whole patch, moving stripes inside
            X=L.xs[::12];f=lambda I:np.stack([X,1.5+I[::12]*.95,np.full(len(X),8.4)],1);o1,_=cam(f(L.ENV/L.ENV.max()));o2,_=cam(f(L.inten(al)/L.ENV.max()));b,_=cam(f(L.xs*0))
            fill(o2,b,BLU*.16*k,.25*k);line(o2,np.array([.35,.8,1.])*k*.9,1.8);line(o1,np.array([1.,.95,.85])*k*1.1,2.2)
            p=o1[len(o1)*24//100];text('the whole patch',p[0]+26,p[1]-62,30,'i',tW,k);text('stays put',p[0]+26,p[1]-26,30,'i',tW,k)
            p=o1[-1];text('the stripes',p[0]-20,p[1]-60,30,'i',tCY,k,'r');text('slide',p[0]-20,p[1]-24,30,'i',tCY,k,'r')
        k=win(t,Q('d5')+.7,DD-.3)
        if k>.01:
            for x in(XPK[0],XPK[-1]):
                p,_=cam([[x,1.36,8.4],[x,1.75,8.4]]);line(np.linspace(p[0],p[1],5),np.array([.6,.65,.7])*k,1.5)
            x=float(np.interp(al,_aa,XPK));p,_=cam([x,1.50,8.4]);V=np.zeros((3,8));V[:,:2]=[p+[0,16],p+[-13,-10],p+[13,-10]];V[:,2:5]=np.array([.3,.85,1.])*1.5*k;raw(V,0);text('one stripe',p[0],p[1]-78,28,'i',tCY,k,'m')
# ------------------------------------------------ E potential and arrows
TOP=((-.6,9.3,-4.1),(.0,-.2,2.95))
def al_e(t): return float(kf(t,(Q('e1',1),.5),(Q('e3',0)-.6,.5),(Q('e3',0)+.2,0),(Q('e5')+.1,0),(Q('e5',0,1)+.3,.5)))
U1=(Q('e4')+.1,Q('e4',0,1)-.5);U2=(Q('e5',1)-.1,Q('e5',3)-.1)
def s_e(t):
    w=e01(t,DD-.4,DD+.4)*(1-e01(t,DE_-.4,DE_+.4));al=al_e(t);cam=Cam(kf(t,(DD,(-2.2,6.6,-4.4)),(Q('e1',3),TOP[0]),(DE_,(.2,9.2,-4.0))),kf(t,(DD,(0,-.2,3.)),(Q('e1',3),TOP[1])),43)
    onn=al*2;L.live(t,al_e);sh=kf(t,(Q('e1',3)-.5,1.),(Q('e1',3)+.5,.45),(Q('e4',0),.45),(Q('e4',0)+.8,.55),(Q('e6'),.55),(Q('e6')+.8,.9))
    L.draw(cam,w,al,ph(t),onn,t=t,ytop=.3,sheet=sh)
    ks=float(kf(t,(Q('e1',3),0),(Q('e1',4)+.4,1.),(Q('e2',1)-.1,1.),(Q('e2',1)+.8,.45),(Q('e3')-.4,.45),(Q('e3')+.3,0),(Q('e5')+.2,0),(Q('e5')+1.2,.9),(Q('e6'),.9),(Q('e6')+1.,.4)));add();swirl(cam,t,ks*w)
    p,_=cam([.62,.3,.95]);k=win(t,Q('e1',0)+.8,Q('e1',3)-.1);line(np.array([p,p+[60,-34],p+[150,-34]]),np.array([.7,.4,1.])*k,1.4);text('magnetic field: only in here',p[0]+165,p[1]-24,32,'i',tVI,k)
    k=win(t,Q('e1',3)+.3,Q('e3')-.4);p,_=cam([4.5,.05,2.6]);text('the potential',p[0]-20,p[1],38,'i',tGO,k,'r')
    # one large clock
    k=win(t,Q('e3')+.3,Q('e4')-.1,.6,.5)
    if k>.01:
        an=float(kf(t,(Q('e3')+.3,-1.2),(Q('e3',1)-.2,-1.)))
        an+= np.interp(t,[Q('e3',1)-.2,Q('e3',2)+.1],[0,TAU*2+1.]);an+=np.pi*e01(t,Q('e3',3)-.1,Q('e3',3)+.6);dial(330,560,135,an,BLU*1.3,k)
        c=win(t,Q('e3',2)-.1,Q('e4')-.1);text('crest',330,392,36,'i',tW,c,'m');c=win(t,Q('e3',3)+.2,Q('e4')-.1);text('trough',330,756,36,'i',tW,c,'m')
    for (a,b),end,ab in((U1,Q('e5')+.1,0.),(U2,Q('e6',1)+.6,.5)):
        k=win(t,a-.3,end,.4,.5)
        if k<.01: continue
        u=float(np.clip((t-a)/(b-a),0,1));u=u*u*(3-2*u)*.985
        base=TAU*5*u-(0 if ab==0 else 0)
        for sg,col in((1,BLU*1.2),(-1,np.array([1.,.42,.06]))):
            pathline(cam,sg,0,u,col,k*.95)
            p=route(sg,np.array(u));xy,z=cam([p[0],.07,p[1]]);x=xy[0]+(-1 if sg>0 else 1)*62*ss(0,.12,u) if 1 else 0
            # screen-left is +x: keep the two clocks side by side when they meet
            an=base*1.0/.985+abph(sg,u,ab)+(np.pi/2*e01(t,b-.2,b+.6) if ab else 0)
            dial(x,xy[1]-8,50,an,col,k)
        if ab==0: text('in step',x+70,xy[1]+4,38,'i',tW,win(t,b,end))
        else: text('half a turn apart',x+70,xy[1]+4,38,'i',tW,win(t,b+.2,end))
# ------------------------------------------------ F paper cone
def s_f(t):
    w=e01(t,DE_-.4,DE_+.4)*(1-e01(t,DF-.4,DF+.4));sA=float(kf(t,(Q('f2')+1.45,1.),(Q('f2',1)+.6,.75)));cam=Cam(kf(t,(DE_,(0,7.2,-3.4)),(Q('f2'),(-.6,6.4,-4.4)),(Q('f3'),(.4,8.1,-2.7)),(Q('f3',1)+.3,(.4,7.9,-2.9)),(Q('f4',0)+.4,(-.1,6.0,-4.5)),(DF,(-.15,5.7,-4.7))),kf(t,(DE_,(0,.0,.0)),(Q('f2',1),(0,.4,-.2)),(DF,(0,.55,-.35))),kf(t,(DE_,40),(Q('f2',1),38),(Q('f4'),33)))
    cut=1. if t>Q('f2')+.35 else 0.;wed=e01(t,Q('f2')+.4,Q('f2')+1.6);wg=win(t,Q('f2')-.3,Q('f2')+.8,.3,.5)+win(t,Q('f4',1)-.1,DF,.4)*0
    psa=float(kf(t,(Q('f3',0)+.8,.13),(Q('f4',0)+.2,2.215)));k=e01(t,Q('f3')-.3,Q('f3')+.4);ka=e01(t,Q('f3',1)-.3,Q('f3',1)+.3);mv=float(ss(Q('f3',0)+.8,Q('f3',0)+1.4,t)*(1-ss(Q('f4',0)-.4,Q('f4',0)+.2,t)))
    CN.draw(cam,w,t,sA,cut,wed,psa,ka,k,.01+mv if k>0 else 0.,wg)
    def arc(R_,kk):
        # wedge angle in paper coordinates, drawn on the cone: from arrow 1 to arrow 2 across the seam
        c0=np.array([0,1.02]);
        return
    k2=win(t,Q('f2')-.1,Q('f2')+1.3,.3,.4);xy,_=cam([0,.03,-1.45]);text('90°',xy[0],xy[1]+14,46,'i',(.25,.12,.02),k2,'m')
    k2=win(t,Q('f4',1)-.2,DF-.1)
    if k2>.01:
        # the two arrows seen in the locally flat paper either side of the seam: directions differ by the wedge
        cA=np.sqrt(1-sA*sA);hA=CN.RM*cA+.02
        def surf(s,ps): f=ps/sA;return np.array([s*sA*np.sin(f),hA-s*cA+.02,s*sA*np.cos(f)])
        c=surf(1.02,np.pi-CN.DEL/2);e1=np.array([0,cA,sA]);e2=np.array([1.,0,0]) # up-slope and sideways at the seam
        an=np.linspace(-np.pi/4,np.pi/4,30);P=c+.50*(np.cos(an)[:,None]*e1+np.sin(an)[:,None]*e2)-0*e1;P=P-.0;xy,_=cam(P);line(xy,np.array([.10,.05,.01])*k2,3,k2);m=cam(c+.70*e1)[0];text('90°',m[0],m[1]+12,40,'i',(.20,.09,.02),k2,'m')
# ------------------------------------------------ F2 back round the coil
def s_f2(t):
    w=e01(t,DF-.4,DF+.4)*(1-e01(t,DG-.4,DG+.4));cam=Cam(kf(t,(DF,(-.3,8.8,-4.3)),(DG,(.2,9.3,-4.0))),(0,-.2,2.95),43)
    L.live(t,lambda x:.5);L.draw(cam,w,.5,ph(t),1.,t=t,ytop=.3,sheet=.6);add();u=e01(t,DF+.3,Q('f5',2,1)-.8)
    for sg,col in((1,BLU*1.2),(-1,np.array([1.,.42,.06]))):
        pathline(cam,sg,0,u,col,w*1.2,wd=.028);p=route(sg,np.array(u));xy,z=cam([p[0],.07,p[1]]);dots([xy],26,col*w*1.6)
# ------------------------------------------------ G history and ring
def ink(P,k,col=(.75,.85,.95),wd=1.8):
    P=np.asarray(P,float);n=len(P);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];
    if k<=0: return
    u=np.linspace(0,s[-1]*min(k,1),max(8,n));line(np.stack([np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])],1),np.array(col)*INKW,wd)
def s_g1(t):
    global INKW
    T2=Q('g2')-.2;w=e01(t,DG-.4,DG+.4)*(1-e01(t,T2-.3,T2+.5))
    if w<.003: return
    cam=Cam((-3.3+.1*(t-DG),2.0,3.6),(.9,1.0,.95),33);L.live(t,lambda x:0.,0,1);L.draw(cam,w*.6,0,0,.9,t=t,sheet=0,scr=-1.,wall=0.)
    INKW=w;a=DG+.3;k=lambda d,l=.9:float(ss(a+d,a+d+l,t));x0,y0=1210,740
    # drawing of the proposal, bottom to top: source, two ways round a coil, meeting again
    ink([(x0,y0),(x0-170,y0-190)],k(0));ink([(x0,y0),(x0+170,y0-190)],k(0));ink([(x0-170,y0-190),(x0,y0-430)],k(.8));ink([(x0+170,y0-190),(x0,y0-430)],k(.8))
    c=np.linspace(0,TAU,50);ink(np.stack([x0+44*np.cos(c),y0-200+44*np.sin(c)],1),k(1.4),(.8,.45,1.),2.6);ink([(x0-230,y0-430),(x0,y0-430),(x0+230,y0-430)],k(1.8,.6),wd=2.6)
    dots([[x0,y0]],9,np.array([.7,.85,1.])*w*k(0,.3),3)
    text('electrons',x0+22,y0+30,28,'i',tG,w*k(.2));text('magnet',x0+195,y0-182,28,'i',tVI,w*k(1.7)) ;text('screen',x0+245,y0-422,28,'i',tG,w*k(2.2))
    k1=win(t,Q('g1')+.0,T2+.2);text('1959',1010,865,60,'cb',tW,k1);text('Yakir Aharonov and David Bohm',1140,848,32,'i',tW,k1);text('“Significance of Electromagnetic Potentials in the Quantum Theory”',1140,884,21,'i',tG,k1)
    k1=win(t,Q('g1',1)+.1,T2+.2);text('1949',1010,965,60,'cb',tG,k1);text('Werner Ehrenberg and Raymond Siday',1140,948,32,'i',tG,k1);text('“The Refractive Index in Electron Optics and the Principles of Dynamics”',1140,984,21,'i',tG,k1)
_nd9=TB.Needles(lambda t:7.,0,.05)(0)
def s_g2(t):
    a=Q('g2')-.2;b=Q('g3')-.2;w=e01(t,a-.3,a+.5)*(1-e01(t,b-.3,b+.5))
    if w<.003: return
    cam=Cam((kf(t,(a,1.),(b,2.2)),6.0,-5.6),(1.4,0,-.1),42);TB.draw(cam,w,t,7.,99,1.,0,_nd9,la=.25+.95*e01(t,Q('g2',1),Q('g2',2)+.2))
def s_g3(t):
    a=Q('g3')-.2;b=Q('g4')-.2;c_=Q('g4',3)-.4
    if t<b+.5:
        w=e01(t,a-.3,a+.5)*(1-e01(t,b-.3,b+.5));th=kf(t,(a,-.95),(b,-.35));cam=Cam((6.4*np.sin(th),kf(t,(a,1.6),(b,2.3)),-6.4*np.cos(th)),(1.15,.0,0),34)
        n1=e01(t,Q('g3',1)-.1,Q('g3',1)+1.2);n2=e01(t,Q('g3',2)-.1,Q('g3',2)+1.2);RG.draw(cam,w,t,n1,n2,1.)
        X=170
        text('MAGNET',X,400,24,'im',tVI,win(t,Q('g3')+3.6,b),tr=3);text('SUPERCONDUCTOR',X,470,24,'im',(.62,.76,.98),win(t,Q('g3',1)+.2,b),tr=3);text('keeps the field in',X,506,28,'i',tG,win(t,Q('g3',1)+1.4,b));text('COPPER',X,570,24,'im',(1.,.72,.50),win(t,Q('g3',2)+.2,b),tr=3);text('keeps the electrons out',X,606,28,'i',tG,win(t,Q('g3',2)+1.6,b))
        k=win(t,Q('g3')+5.3,b);text('about 6 thousandths of a millimeter across',X,870,28,'i',tW,k)
        text('Tonomura and colleagues, Hitachi, 1986',X,300,30,'i',tW,win(t,Q('g3')+1.6,b))
    if t>b-.3 and t<c_+.6:
        w=e01(t,b-.3,b+.5)*(1-e01(t,c_-.3,c_+.6));cam=Cam(kf(t,(b,(-5.4,4.4,-5.0)),(c_,(-3.8,5.6,-5.2))),(0,-.1,.5),40);RG.draw(cam,w,t,1,1,0,ph=ph(t),sheet=1.,rev=kf(t,(b,-3.6),(b+3.6,6.)))
    if t>c_-.3:
        d=Q('h1')-.3;w=e01(t,c_-.3,c_+.6)*(1-e01(t,d-.4,d+.4));z=kf(t,(c_,-17.),(d,-15.4));cam=Cam((0,0,z),(0,0,0),20);ho=e01(t,Q('g5')-.1,Q('g5')+.5)
        RG.draw(cam,w,t,1,1,0,pl=1.,hole=ho);add();f=cam.f/(-z+.6);k=win(t,Q('g4',3)+.5,d,.7,.5);k*=1-.55*e01(t,Q('g5',1)+3.,Q('g5',1)+3.8)*0
        for n in(-1,0,1): # where the outside stripes would continue
            y=540-n*.62*f
            for x in np.arange(-.80,.80,.115): line(np.array([[960+x*f,y],[960+(x+.03)*f,y],[960+(x+.065)*f,y]]),np.array([1.,.80,.45])*k*1.0,2.2,.0)
        text('expected',960+1.0*f*0+0,540+2.5*f,30,'i',tGO,k*(1-e01(t,Q('g5')-.2,Q('g5')+.3)),'m')
        text('found: shifted by half a stripe',960,540+2.5*f,32,'i',tCY,win(t,Q('g5')+.4,d),'m')
# ------------------------------------------------ H meaning
def s_h(t):
    a=Q('h1')-.3;b=Q('h2')-.3;c_=Q('h3')-.3
    if t<b+.5:
        w=e01(t,a-.4,a+.4)*(1-e01(t,b-.3,b+.5));cam=Cam(kf(t,(a,(-1.8,6.4,-4.2)),(b,(1.2,6.8,-4.0))),(0,-.1,3.),43);L.live(t,lambda x:.5)
        L.draw(cam,w,.5,ph(t),1.,t=t,ytop=.3,sheet=.65);add();swirl(cam,t,w*win(t,Q('h1',2)-.2,Q('h1',3)+.1)*.95)
        k=w*win(t,Q('h1',3)-.1,Q('h1',4)+.2,.5,.5) # action at a distance: faint threads from coil to each half of the wave
        if k>.01:
            u=.5+.12*np.sin(t*.7)
            for sg in(1,-1):
                p=route(sg,np.array(.36));s=np.linspace(0,1,40);P=np.stack([p[0]*s,.3-.24*s+.5*s*(1-s),.95+(p[1]-.95)*s],1);xy,z=cam(P);line(xy,np.array([.7,.35,1.])[None]*(k*(.35+.65*(np.sin(s*22-t*7)>.2)))[:,None],2.2);dots([xy[-1]],30,np.array([.5,.8,1.])*k*1.5)
    if t>b-.3 and t<c_+.5:
        w=e01(t,b-.3,b+.5)*(1-e01(t,c_-.4,c_+.4));cam=Cam(kf(t,(b,(-3.3,2.0,1.4)),(c_,(-2.7,1.5,2.6))),(-.2,.05,8.),41)
        L.live(t,lambda x:.5);L.draw(cam,w,.5,ph(t),1.,t=t)
    if t>c_-.4:
        w=e01(t,c_-.4,c_+.4)*(1-e01(t,DUR-1.7,DUR-.35));T0=c_-.2;u=.08+.80*np.clip((t-T0)/5.4,0,1);hit=T0+5.4*.957
        cam=Cam(kf(t,(c_,(-3.4,3.9,-3.9)),(DUR,(-2.2,4.7,-3.0))),kf(t,(c_,(.0,-.1,2.4)),(DUR,(.1,-.1,4.0))),42);g=t-hit
        L.build(1 if g>0 else 0,1.8,6.,7*np.exp(-max(g,0)*2.2));L.draw(cam,w,.5,14*t,1.,t=t,sheet=1-e01(t,hit-.25,hit+.35),pkt=(.5,u))
        text('The Aharonov–Bohm Effect',960,965,72,'cb',tW,win(t,Q('h3',1,1)+1.6,DUR-.5,.9,.8),'m')
SC_=[(s_a,0,DB[0]+.5),(s_b,DB[0]-.5,DB[1]+.5),(s_c,DB[1]-.5,DC+.5),(s_d,DC-.5,DD+.5),(s_e,DD-.5,DE_+.5),(s_f,DE_-.5,DF+.5),(s_f2,DF-.5,DG+.5),(s_g1,DG-.5,Q('g2')+.5),(s_g2,Q('g2')-.6,Q('g3')+.5),(s_g3,Q('g3')-.6,Q('h1')+.5),(s_h,Q('h1')-.8,DUR)]
def frame(t):
    L.begin();add()
    for f,a,b in SC_:
        if a<=t<=b: add();f(t)
    finish(int(t*30),fade=1.);flush()
