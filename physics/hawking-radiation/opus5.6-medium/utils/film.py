import sys;sys.path.insert(0,'/home/user/hr/src')
import numpy as np,math,skia,os
import tl;from tl import *
import lake as K;from lake import LU,SG,RR,TH,ang
import eng
Q=float(os.environ.get('Q','1'));W=int(1920*Q);H=int(1080*Q);K.W=W;K.H=H;eng.D.update(W=W,H=H,ss=2 if Q>.6 else 1)
R=math.radians
GOLD=(255,206,120);BLUE=(120,176,255);WHITE=(240,243,250);DIM=(165,174,192);RED=(255,110,84)
_tf=skia.FontMgr().makeFromFile('/home/user/hr/dl/jost.ttf')
def tf(w):
    a=skia.FontArguments();c=skia.FontArguments.VariationPosition.Coordinates([skia.FontArguments.VariationPosition.Coordinate(int.from_bytes(b'wght','big'),w)]);a.setVariationDesignPosition(skia.FontArguments.VariationPosition(c));return _tf.makeClone(a)
FNT={w:tf(w) for w in(300,400,500,600)}
cl=lambda x,a=0,b=1:a if x<a else b if x>b else x
def ss(a,b,x):t=cl((x-a)/(b-a));return t*t*(3-2*t)
def win(t,a,b,f=.5,g=.5):return ss(a,a+f,t)*(1-ss(b-g,b,t))
def key(t,ks):
    if t<=ks[0][0]:return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<=b:return x+(y-x)*ss(a,b,t)
    return ks[-1][1]
def lin(t,ks):return float(np.interp(t,[k[0] for k in ks],[k[1] for k in ks]))
col=lambda c,a=1:skia.Color(int(c[0]),int(c[1]),int(c[2]),int(255*cl(a)))
def pt(c,a=1,stroke=0,add=False,blur=0):
    p=skia.Paint(AntiAlias=True,Color=col(c,a))
    if stroke:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(stroke);p.setStrokeCap(skia.Paint.kRound_Cap)
    if add:p.setBlendMode(skia.BlendMode.kPlus)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
class Cv:
    def __init__(s,img):
        s.b=np.empty((H,W,4),np.uint8);s.b[...,:3]=img;s.b[...,3]=255;s.sf=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),s.b,W*4);s.c=s.sf.getCanvas();s.c.scale(Q,Q)
    def out(s):s.sf.flushAndSubmit();return s.b[...,:3].copy()
    def text(s,x,y,t,size=44,c=WHITE,a=1,w=400,al='c',track=0,sh=.7):
        if a<=.003:return
        f=skia.Font(FNT[w],size);f.setSubpixel(True);wd=[f.measureText(ch)+track for ch in t];L=sum(wd)-track if track else f.measureText(t);x0=x-(L/2 if al=='c' else L if al=='r' else 0)
        if track:
            for p in(pt((0,0,0),a*sh,blur=size*.2),pt(c,a)):
                xx=x0
                for ch,q in zip(t,wd):s.c.drawString(ch,xx,y,f,p);xx+=q
        else:
            s.c.drawString(t,x0,y,f,pt((0,0,0),a*sh,blur=size*.2));s.c.drawString(t,x0,y,f,pt(c,a))
    def line(s,a,b,c,al=1,w=3,**k):s.c.drawLine(*a,*b,pt(c,al,w,**k))
    def glow(s,x,y,r,c,a=1):
        if a<=.003:return
        s.c.drawCircle(x,y,r*3,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial((x,y),r*3,[col(c,a*.75),col(c,a*.22),col(c,0)],[0,.3,1])));s.c.drawCircle(x,y,r*.35,pt(tuple(cl(v*.35+170,0,255) for v in c),a,blur=max(.6,r*.08)))
def mix(a,b,k):
    if k<=0:return a
    if k>=1:return b
    return (a.astype(np.float32)*(1-k)+b.astype(np.float32)*k+.5).astype(np.uint8)
def post(o,e=1,bl=.14,seed=0,fade=1,g=1.):
    if g!=1:o[...,:3]=np.maximum(o[...,:3]*e,0)**g;e=1
    return eng.postp(np.ascontiguousarray(o),e,bl,seed,fade)
def proj(k,p):
    C=np.array([k['cx'],k['cy'],k['cz']],float);F=np.array([k['tx'],k['ty'],k['tz']])-C;F/=np.linalg.norm(F);r=np.cross(F,[0,0,1]);r/=np.linalg.norm(r);u=np.cross(r,F);s=math.tan(k['fov']/2)*2/1920;d=np.array(p,float)-C;z=d@F
    return (d@r)/z/s+960,540-(d@u)/z/s
# ------------------------------------------------ lake helpers
LK=dict(dusk=.42,sky=2.0,skrot=1.2,foam=.55)
GEO=1/(1+RR/7)
def lk(tm,H_=None,E_=None,e=7.,fade=1,g=1.18,bl=.16,**k):
    d=dict(LK);d.update(k)
    if H_ is not None:d['rip']=1
    return post(K.lake(H_,E_,**d),e,bl,int(tm*FPS)%991,fade,g)
def zero():return np.zeros((len(RR),len(TH)),np.float32)
def em(h,p=1.5,k=3.,kn=1.4):return np.maximum(h,0)**p*k+np.minimum(h,0)*kn
def torn(tau,t0,th0,w=.5,wa=.5,amp=1.): # one ripple astride the edge, exact stretching
    x=np.clip(LU-(tau-t0)/2-math.log(w),-40,4);a=SG*np.exp(x)*np.exp(-np.exp(2*x))*2.33
    return (a*GEO*amp)[:,None]*ang(th0,wa)[None]
def puls(tau,t0,th0,r0,wr=.16,wa=.3,amp=1.): # short light ripple aimed outward from r0
    s=1 if r0>1 else -1;l0=math.log(abs(math.sqrt(r0)-1))+(r0+2*math.sqrt(r0))/2;w=wr*.5/abs(1-r0**-.5);x=(LU-(tau-t0)/2-l0)/w
    return (np.where(SG==s,np.exp(-.5*x*x),0)*amp/(1+RR/14))[:,None]*ang(th0,wa)[None]
LAN=[(6.3,2.7),(8.2,.35),(9.5,4.0),(11,1.5),(12.5,5.5),(14.5,3.3),(16.5,.9),(19,2.1),(21,4.7),(24,1.2),(27,5.9),(30,.2)]
def lanterns(tau,op=1,flow=1,rh=1,pre=0.):
    o=[]
    for i,(r0,th) in enumerate(LAN):
        x=r0**1.5-1.5*(tau+pre)*flow
        if x<=.02:continue
        r=x**(2/3)*rh;q=r/rh
        z=-.42*op*rh/(q*q+1e-3)+.015*math.sin(tau*1.7+i*2);I=ss(.55,1.0,q)
        if I>.01:o.append((r*math.cos(th),r*math.sin(th),z,I,1.))
    return o
# ------------------------------------------------ black-hole helpers (units of M)
MW=(eng._k[0],eng._k[1]);CM=[np.load(eng.A+f+'.npy') for f in('cmb','cmbl')];_cur=[0]
def tex(i):
    if _cur[0]!=i:_cur[0]=i;a,b=(MW,CM)[i];eng.lib.set_tex(eng.fp(a),a.shape[1],a.shape[0],eng.fp(b),b.shape[1],b.shape[0])
def bh(tm,r=26,disc=0,sky=.055,star=60,fov=50,i=0,**k):
    tex(i);q=dict(eng.D);q.update(rain=0,r=r,disc=disc,sky=sky,star=star,fov=R(fov),lat=k.pop('lat',.13),t=tm*9);q.update(k);p=eng.P(**{a:b for a,b in q.items()});o=np.zeros((p.H,p.W,4),np.float32);eng.lib.render(eng.C.byref(p),eng.fp(o));return o
shR=lambda r,fov:math.tan(math.asin(5.19615*math.sqrt(1-2/r)/r))/math.tan(R(fov)/2)*960
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32);_xx=(_xx+.5)/Q-960;_yy=(_yy+.5)/Q-540
BB=eng._k[4]
def bbc(T):
    x=(math.log(cl(T,200,2e7))-math.log(200))/(math.log(2e7)-math.log(200))*2047;c=BB[int(min(2047,x))];return c/max(c.max(),1e-9)
# ================================================= scenes
def A(t):
    d=1-ss(S['a2']+4.2,S['a3']+1.0,t);r=lin(t,[(0,44),(TB+1,29)]);kw=dict(r=r,lat=.12,fov=46,roll=R(lin(t,[(0,-9),(TB,-4)])),pitch=R(1.2));o=0
    if d>0:o=bh(t,disc=1,discT=3900,sky=.05,**kw)*d
    if d<1:o=o+bh(t,sky=.10,star=100,**kw)*(1-d)
    c=Cv(post(o,1.35,.16,int(t*FPS)%997,ss(0,1.4,t)))
    a=win(t,TT,TT+3.6,.8,.6);c.text(960,900,'HAWKING RADIATION',92,WHITE,a,400,track=20)
    return c.out()
def camb(t):
    z=key(t,[(TB,2.1),(S['b3'],1.5),(S['b3']+7,.62),(TC-.5,.8)]);return dict(cx=lin(t,[(TB,-1),(TC,1.5)]),cy=-12,cz=z,tx=2,ty=0,tz=key(t,[(TB,1.7),(S['b3'],1.2),(S['b3']+7,-.35),(TC,.1)]),fov=R(50))
def B(t):
    a=.0016+.05*ss(S['b3']+1.5,S['b3']+7.5,t);k=camb(t)
    return lk(t,open=0,flow=0,foam=0,amb=a,ambE=.006*ss(S['b3']+4.8,S['b3']+8,t),t=t*.6,fade=ss(TB-.1,TB+1,t),**k)
VF=.55 # flow speed on screen, light-crossing units per second
def camc(t):
    s=[(TC,0),(TC+4.5,1)];f=lambda a,b:key(t,[(TC,a),(TC+5,b)])
    k=dict(cx=f(1.5,key(t,[(S['c3'],-3),(TD,1.2)])),cy=f(-12,key(t,[(S['c3'],-9.2),(S['c4']+3,-6.0)])),cz=f(.8,key(t,[(S['c3'],4.6),(S['c4']+3,4.4)])),tx=f(2,0),ty=f(0,.4),tz=f(.1,-.55),fov=R(f(50,48)));return k
def ringA(t):return .30*ss(S['c4']+.6,S['c4']+2,t)
def C_(t):
    op=ss(S['c1']+.3,S['c1']+3.4,t);tau=max(0,t-S['c1']-.8)*VF;h=zero();a3=S['c3'];a4=S['c4'];T=lambda x:(x-S['c1']-.8)*VF*1.5;tw=tau*1.5
    for s,th,r0,am in((a3+1.0,-1.9,1.9,1),(a3+1.9,-.6,2.1,1),(a3+2.8,-2.8,2.0,1),(a3+3.9,-1.3,1.9,1),(a3+4.9,.5,2.0,1),(a4+.2,-1.45,1.022,1.),(a4+5.6,-2.2,.93,1),(a4+6.1,1.2,.93,1),(a4+6.4,-.7,.94,1)):
        if t>s and t<s+9:h+=puls(tw,T(s),th,r0,.10 if r0>1.1 else .02,.24,am*ss(s,s+.4,t))
    k=camc(t);E=np.maximum(h,0)*2.2;im=lk(t,h*.10,E,open=op,flow=VF*op,amb=.05,ambE=.010*(1-op*.6),t=tau/VF,tw=t*.6,foam=.55*op,ring=ringA(t),lan=[(*l[:3],l[3]*ss(TC+.1,TC+1.6,t),l[4]) for l in lanterns(tau,op)],**k)
    c=Cv(im);a=win(t,a4+2.6,TD+.1,.6,.4)
    if a>0:x,y=proj(k,(1,0.15,-.42));c.line((x+14,y-8),(x+150,y-74),GOLD,a*.8,2);c.text(x+162,y-68,'the edge',42,GOLD,a,400,al='l')
    return c.out()
def tauD(t):return lin(t,[(S['d1'],0),(S['d2']+.3,.12),(S['d2']+7.6,5.2),(S['d3']+2,8.6),(TE,26),(TE+13,41)])
EVD=[(6.2,.6,.45,.45,.9),(8.4,2.6,.5,.5,.9),(10.8,-2.6,.5,.5,1),(13.2,-.5,.5,.5,1),(15.4,1.5,.5,.5,1),(17.6,-1.9,.5,.5,1),(20.,3.1,.5,.5,1),(22.,.1,.5,.5,1),(24.3,-1.2,.5,.5,1),(26.6,2.0,.5,.5,1),(29,-2.7,.5,.5,1),(31,.8,.5,.5,1),(33.4,-1.0,.5,.5,1),(36,2.7,.5,.5,1),(38,-.2,.5,.5,1)]
def fieldD(t):
    tau=tauD(t);h=torn(tau,0,-1.45,.5,.42,ss(S['d1']-.1,S['d1']+1.6,t))
    for t0,th,w,wa,am in EVD:
        if tau>t0-2 and tau<t0+34:h=h+torn(tau,t0,th,w,wa,am*ss(t0-2,t0,tau))
    return h
def camd(t):
    f=lambda *v:key(t,list(zip((TD-.5,S['d2'],S['d2']+7.6,S['d3']+7,TE+1,TF),v)))
    return dict(cx=f(1.2,.5,.8,3,5,9),cy=f(-6.,-4.3,-6.4,-15,-19,-24),cz=f(4.4,3.0,3.6,6.6,7.5,6.0),tx=0,ty=f(.4,-.35,-1.0,0,0,2),tz=-.4,fov=R(46))
def Dd(t):
    h=fieldD(t);k=camd(t);tl_=lin(t,[(TD-1,-.55),(TE,9),(TF+1,15)])
    c=Cv(lk(t,h*.30,em(h,1.5,2.0,1.5),open=1,flow=1,amb=.05,ambE=.006,t=tauD(t)*.8+40,tw=t*.6,ring=lin(t,[(TD,.30),(TE,.2)]),lan=lanterns(tauD(t)*.55,1,1),**k))
    a=win(t,S['d4']+1.8,TE+.2,.7,.5);c.text(960,960,'Hawking radiation',60,WHITE,a,400)
    return c.out()
def F1(t):
    r=44;fov=40;o=bh(t,r=r,fov=fov,lat=.1,yaw=0,sky=.11,star=110);q=ss(S['f2']+.2,S['f2']+1.6,t);c=Cv(post(o,1.35,.14,int(t*FPS)%997));Rr=shR(r,fov);g=1-.72*q
    for i in range(48):
        s=S['f1']+1.5+i*.24;x=(t-s)/2.6
        if x<=0 or x>=1:continue
        th=(i*2.399)%6.283;n=np.array([math.cos(th),math.sin(th)]);m=np.array([-n[1],n[0]]);p0=n*(Rr+16);sp=20*math.sin(min(1,x*2.2)*math.pi/2);y=max(0,x-.30)/.7;al=min(1,x*7)*(1-y**2)*g
        o1=p0+m*sp*(1-y)+n*(420*y**1.4);o2=p0-m*sp*(1-y)-n*(y**1.2*(Rr*.75))
        c.glow(960+o1[0],540+o1[1],13,GOLD,al);c.glow(960+o2[0],540+o2[1],13,BLUE,al)
    c.text(960,130,'THE POPULAR PICTURE',30,DIM,win(t,S['f1']+.8,TF3+.2),500,track=7)
    a=win(t,S['f2']+1.8,TF3+.2);c.text(960,930,'“heuristic only and should not be taken too literally”',46,WHITE,a,400);c.text(960,985,'Stephen Hawking, 1975',30,DIM,a,400)
    return c.out()
LAM=13.8
def F3(t):
    s=t-TF3;lr=np.log(RR);w=2*np.pi/LAM;Xc=4-2.1*max(0,S['f3']+3.6-t)**1.25*.8;wave=np.cos(w*(RR-Xc))*np.clip((RR-1.2)/4,0,1)*(1/(1+RR/28));h=(wave)[:,None]*(1+.25*np.cos(TH-2.2)[None])*(RR>1)[:,None]
    k=dict(cx=0,cy=key(t,[(TF3-.5,-17),(TF3+3.5,-33)]),cz=key(t,[(TF3-.5,12),(TF3+3.5,36)]),tx=0,ty=key(t,[(TF3,0),(TF3+3.5,-3.5)]),tz=0,fov=R(46))
    c=Cv(lk(t,h*.9,np.maximum(h,0)**1.6*2.6,open=1,flow=1,amb=.04,t=t*.8,tw=t*.6,foam=.25,ring=.3,**k))
    a=win(t,S['f3']+3.6,TG+.1,.5,.4)
    if a>0:
        f=lambda x,y:proj(k,(x,y,0));xs=4.;D_=LAM/7
        for i in range(7):
            u=ss(S['f3']+3.6+i*.22,S['f3']+4.0+i*.22,t)*a;X=[f(xs+(i+.5)*D_+D_/2*math.cos(q),D_/2*math.sin(q)) for q in np.linspace(0,2*np.pi,49)];p=skia.Path();p.moveTo(*X[0]);[p.lineTo(*z) for z in X[1:]];c.c.drawPath(p,pt((0,0,0),u*.6));c.c.drawPath(p,pt(WHITE,u,2.5))
        P0=f(xs,-2.2);P1=f(xs+LAM,-2.2);c.line(P0,P1,(0,0,0),a*.6,6);c.line(P0,P1,WHITE,a,3)
        for P in(P0,P1):c.line((P[0],P[1]-13),(P[0],P[1]+13),(0,0,0),a*.6,6);c.line((P[0],P[1]-13),(P[0],P[1]+13),WHITE,a,3)
        c.text(960,960,'one wave: about 7 black holes wide',50,WHITE,a,400)
    return c.out()
def rhG(t):
    r=1.
    for i in range(7):r-=.075*ss(TG+4.2+i*2.0,TG+5.4+i*2.0,t)
    return r
_qg=np.concatenate([np.linspace(.14,1,60),1+np.geomspace(1e-3,300,1500)])
def unmap(x,rh): # table radius -> true radius when the hole has shrunk to rh
    u=np.clip((_qg-1)/15,0,1);return np.interp(x,np.maximum.accumulate(_qg*rh**(u*u*(3-2*u))),_qg*rh)
def G_(t):
    tau=(t-TG)*1.35+2;h=zero();ks=[-1.3,-2.5,.2,-1.8,-.5,-2.9,-1.2,.4,-2.1,-.8];lab=[]
    for i,th in enumerate(ks):
        t0=-.5+i*3.7
        if tau>t0-1.5:h+=torn(tau,t0,th,.5,.42,ss(t0-1.5,t0,tau));lab.append((t0,th))
    rh=rhG(t);k=dict(cx=lin(t,[(TG,-2),(TH_,1.5)]),cy=-10.5,cz=5.2,tx=0,ty=-.6,tz=-.4,fov=R(46))
    c=Cv(lk(t,h*.28,em(h,1.5,2.2,2.6),open=1,flow=1,rh=rh,amb=.05,t=t*.8,tw=t*.6,ring=.32,lan=lanterns((t-TG)*.55,1,1,rh,6),**k))
    g=win(t,S['g2']+.4,TH_)
    for t0,th in lab:
        x=tau-t0
        if x<4.6:continue
        r=float(unmap(K.rofu(x,.36),rh));a=g*ss(4.6,5.6,x)*(1-ss(9.5,11.5,x));X=proj(k,(r*math.cos(th),r*math.sin(th),.25));c.text(X[0],X[1]+10,'+',58,(255,236,200),a,500)
    X=proj(k,(0,.25*rh,-.75*rh));c.text(X[0],X[1]+18,'−',70,(200,220,255),g,500)
    a=win(t,S['g2']+3.4,TH_+.1);x0=1500
    c.text(x0,150,'black hole’s weight',34,DIM,a,400,al='l');c.c.drawRoundRect(skia.Rect(x0,172,x0+300,186),7,7,pt((60,70,90),a*.8));c.c.drawRoundRect(skia.Rect(x0,172,x0+300*rh,186),7,7,pt(GOLD,a))
    return c.out()
def Hh(t):
    r=44;fov=44;c1=ss(TH2+.2,TH2+3,t);cool=1-ss(S['h3']+.4,S['h3']+4.6,t);st=1-ss(S['h3']+.6,S['h3']+5,t)
    L=lin(t,[(TH_,.03),(TI,.10)]);o=0
    if c1<1:o=bh(t,r=r,fov=fov,lat=L,sky=.11,star=110,yaw=R(lin(t,[(TH_,1),(TI,-1)])),pitch=R(-1.5))*(1-c1)
    if c1>0 and cool>.002:o=o+bh(t,r=r,fov=fov,lat=L,i=1,star=0,sky=.62,yaw=R(lin(t,[(TH_,1),(TI,-1)])),pitch=R(-1.5))*np.array([1,cool**.5*.6+.4,cool,1],np.float32)*(c1*cool)
    if np.isscalar(o):o=np.zeros((H,W,4),np.float32)
    if t>S['h3']:o=o+bh(t,r=r,fov=fov,lat=L,star=90,sky=.05,yaw=R(lin(t,[(TH_,1),(TI,-1)])),pitch=R(-1.5))*(1-cool)*(.25+.75*st)
    c=Cv(post(np.ascontiguousarray(o,np.float32),1.35,.12,int(t*FPS)%997));a=win(t,S['h1']+4.4,S['h3']+.5,.6)
    y0=900;c.text(960 if t<TH2+1 else 960,120,'A black hole as heavy as the Sun',40,WHITE,win(t,S['h1']+1.7,S['h3']+.4),400)
    m=ss(TH2+.6,TH2+1.8,t);x=960-430*m;c.text(x,y0,'0.00000006°',72,BLUE,a,400);c.text(x,y0+52,'the black hole',32,WHITE,a,400);c.text(960,y0+112,'degrees above absolute zero',30,WHITE,a*.85,400)
    b=win(t,TH2+1.8,S['h3']+.5);c.text(1390,y0,'2.7°',72,GOLD,b,400);c.text(1390,y0+52,'space today',32,WHITE,b,400)
    z=t-(S['h3']+4.6)
    if z>0:
        n=int(cl(z/2.2)*67);s='1'+'0'*n;full='1'+'0'*67;a=win(t,S['h3']+4.6,TI+.15,.2,.4);f=skia.Font(FNT[300],64);cw=f.measureText('0')+2;i=0;gx=26
        rows=[(0,17),(17,35),(35,53),(53,68)]
        for ri,(p,q) in enumerate(rows):
            Wd=(q-p)*cw+((68-p-1)//3-(68-q)//3)*gx;xx=960-Wd/2
            for j in range(p,q):
                if j<len(s):c.text(xx,775+ri*66,s[j],64,WHITE,a,300,al='l')
                xx+=cw+(gx if (67-j)%3==0 else 0)
        c.text(960,1040,'years',42,WHITE,a,400)
    return c.out()
# --- evaporation, computed.  mass -> temperature, size, time left
Msun=1.98841e30;TK_=1.2269007e23;RS=1.485232e-27;mP=2.176434e-8;tP=5.391247e-44
def alpha(T): # power in Planck units * M^2: photon+graviton, then neutrinos, e, mu, then quarks/gluons...
    s=lambda a:1/(1+math.exp(-(math.log10(T)-math.log10(a))*6));f=8.183e-5;v=3.3638e-5
    return v+.3836e-5+3*f*s(300)+2*f*s(1.2e9)+2*f*s(2.4e11)+f*36*s(6e11)+8*v*s(6e11)+2*f*s(4e12)+3.5*v*s(3e14)+7.4e-5*s(4e14)*1
def life(M):return (M/mP)**3/(3*alpha(TK_/M))*tP
def fmt(x):
    e=int(math.floor(math.log10(x)));return e
SUP=str.maketrans('0123456789-','⁰¹²³⁴⁵⁶⁷⁸⁹⁻')
def rd(x,n=2):
    e=math.floor(math.log10(x));p=10.**(e-n+1);return round(x/p)*p
def num(x):
    x=rd(x);return f'{x:,.0f}' if x>=10 else f'{x:.1f}'
def dia(M):
    d=2*RS*M
    for u,n in((1e3,'km'),(1,'m'),(1e-3,'mm'),(1e-6,'micrometers'),(1e-9,'nanometers')):
        if d>=u*.95:return num(d/u)+' '+n
    if d>1.7e-10:return num(d/1e-9)+' nanometers'
    if d>1.7e-15:return 'smaller than an atom'
    return 'smaller than a proton'
def temp(T):
    if T<1:return f'{T:.{max(1,1-math.floor(math.log10(T)))}f}°'
    if T<1e6:return num(T)+'°'
    for u,n in((1e15,'million billion'),(1e12,'trillion'),(1e9,'billion'),(1e6,'million')):
        if T>=u*.95:return num(T/u)+' '+n+'°'
def wt(M):
    if M>5e28:return num(M/Msun)+' Suns' if M/Msun>1.05 else ('1 Sun' if M/Msun>.95 else f'{M/Msun:.2f} Suns')
    if M>9e23:return num(M/5.972e24)+' Earths' if M>5.6e24 else f'{M/5.972e24:.2f} Earths'
    t=M/1e3
    for u,n in((1e18,'billion billion'),(1e15,'million billion'),(1e12,'trillion'),(1e9,'billion'),(1e6,'million')):
        if t>=u*.95:return num(t/u)+' '+n+' tons'
    return num(t)+' tons'
LM=[(TI2,math.log(Msun)),(S['i3']-.2,math.log(1.36e20)),(S['i3']+dur['i3'],math.log(1.16e20)),(S['i4']+.35,math.log(2.6e19)),(S['i4']+1.1,math.log(1.0e19)),(S['i4']+2.0,math.log(3e15)),(S['i4']+3.2,math.log(8e11)),(S['i5']+1.2,math.log(1.342e6))]
SL0=S['i5']+1.2
def Mt(t):
    if t<SL0:
        x=t;ks=LM
        for (a,u),(b,v) in zip(ks,ks[1:]):
            if x<=b:
                y=cl((x-a)/(b-a));return math.exp(u+(v-u)*(y*y*(3-2*y)*.6+y*.4))
        return math.exp(ks[-1][1])
    return 1.342e6*max(1e-9,1-(t-SL0)/(TFL-SL0))**(1/3)
def Rpx(t):return key(t,[(TI,150),(TI2,150),(S['i3'],170),(S['i4'],120),(S['i5'],70),(SL0,62),(TFL,40)])*(1 if t<SL0 else max(.02,(1-(t-SL0)/(TFL-SL0)))**(1/3))
def I_(t):
    dr=t-TI;r=26;sk=bh(t,r=4000,fov=62,lat=.1,star=60,sky=.035,yaw=R(-1-dr*.12),pitch=R(5),disc=0,ss=1) if t>S['i3']+1.5 else None
    M=Mt(max(t,TI2));T=TK_/M;g=ss(math.log(550),math.log(1100),math.log(T))*ss(193.2,194.0,t);Rp=Rpx(t)
    if g<1:
        fov=2*math.degrees(math.atan(960/Rp*math.tan(math.asin(5.19615*math.sqrt(1-2/r)/r))));base=bh(t,r=r,fov=fov,lat=.1,star=60,sky=.035,yaw=R(-1-dr*.12),pitch=0)
    else:base=0
    if sk is not None:
        m=ss(S['i3']+1.5,S['i3']+3,t);base=base*(1-m)+sk*m if not np.isscalar(base) else sk
        # the far hole itself is hidden behind its own glow
    o=np.array(base,np.float32,copy=True)
    if t<TFL+.02:
        rr=np.sqrt(_xx**2+_yy**2);c=bbc(max(T,650));L=np.interp(math.log10(T),[2.7,3.1,3.8,4.4,8,11,17],[0,1.0,3.6,6,9,13,20]);
        if t>=SL0:L*=max(.02,1-(t-SL0)/(TFL-SL0))**(-.45)
        s=Rp*1.12;G=np.exp(-(rr/s)**2)+.045*np.exp(-(rr/(2.0*s))**1.2)+.004/(1+(rr/(4*s))**2)
        wv=.5+.5*np.cos(2*np.pi*(rr/(13.8*Rp*.95)-t*.9));G=G+(.010+.02*ss(SL0-1,SL0+2,t))*np.exp(-rr/(9*Rp))*wv**3
        o[...,:3]+=(L*g)*G[...,None]*c*(1+.05*math.sin(t*23)*math.sin(t*37))
    x=t-TFL
    if x>=0:
        rr=np.sqrt(_xx**2+_yy**2);o[...,:3]+=(60*math.exp(-x*9)*np.exp(-rr/(260+900*x))+16*math.exp(-x*11)+.05*math.exp(-x*3))[...,None]*(np.array([.86,.93,1.],np.float32)*(1-ss(0,.7,x))+np.array([.16,.42,1.],np.float32)*ss(0,.7,x))
        q=x*950;o[...,:3]+=(2.6*math.exp(-x*1.7)*np.exp(-((rr-q)/(26+90*x))**2))[...,None]*np.array([.6,.8,1.],np.float32)
    c=Cv(post(o,1.35,.2,int(t*FPS)%997,1-ss(TJ-.6,TJ,t)))
    a=win(t,TI2+.2,TFL,.5,.15)
    if a>0 and t<SL0:
        lf=life(M);yr=lf/3.15576e7
        if yr>1e6:e=math.floor(math.log10(yr));q=('10'+str(e).translate(SUP)+' years',e)
        elif yr>1:q=(num(yr)+' years',None)
        elif lf>86400*2:q=(num(lf/86400)+' days',None)
        elif lf>60:q=(num(lf/3600)+' hours' if lf>7200 else num(lf/60)+' minutes',None)
        else:q=(num(max(lf,1))+' seconds',None)
        for i,(lab,v) in enumerate((('temperature',temp(T)),('width',dia(M)),('weight',wt(M)),('time left',q))):
            X=270+i*460;c.text(X,985,lab,28,DIM,a,400)
            if isinstance(v,tuple):
                if v[1] is None:c.text(X,940,v[0],40,WHITE,a,400)
                else:
                    f=skia.Font(FNT[400],40);w1=f.measureText('10');f2=skia.Font(FNT[400],25);w2=f2.measureText(str(v[1]));w3=f.measureText(' years');x0=X-(w1+w2+w3)/2;c.text(x0,940,'10',40,WHITE,a,400,al='l');c.text(x0+w1+1,922,str(v[1]),25,WHITE,a,400,al='l');c.text(x0+w1+w2+2,940,' years',40,WHITE,a,400,al='l')
            else:c.text(X,940,v,40,WHITE,a,400)
    elif a>0:
        fr=max(0,1-(t-SL0)/(TFL-SL0));c.text(960,900,f'{fr:.2f} seconds left',62,WHITE,a,400);c.text(960,955,num(max(1,Mt(t)/1e3))+' tons left   ·   slow motion',32,DIM,a,400)
    return c.out()
def J1(t):
    x=(t-TJ)/(TJ2-TJ);k=dict(cx=lin(x,[(0,-26),(1,-14)]),cy=-20,cz=lin(x,[(0,7.2),(1,8.6)]),tx=6,ty=40,tz=lin(x,[(0,22),(1,16)]),fov=R(58));fl=np.zeros(1024,np.float32)
    for q in range(9):
        a0=TJ+.7+q*1.35;y=t-a0
        if 0<y<1:
            g=np.random.default_rng(q+5);jc,ic=g.integers(4,11),g.integers(-3,5)
            for j in range(14):
                for i in range(-11,12):fl[j*64+i+32]+=1.0*math.exp(-((j-jc)**2+(i-ic)**2)/2.2)*math.exp(-y*6)*min(1,y*24)
    o=K.tanks(t=t,flash=fl,haze=.0012,sky=2.3,dusk=.34,skrot=2.3+.01*(t-TJ),**k)
    c=Cv(post(o,5.6,.12,int(t*FPS)%997,ss(TJ-.1,TJ+.9,t),1.22));a=win(t,S['j1']+5.2,TJ2+.1);c.text(960,975,'Gamma-ray observatories: no final flash found so far',40,WHITE,a,400);return c.out()
# --- atoms: 8,000 rubidium atoms flowing over a step (speeds from the 2019 experiment, mm/s)
vo,ci,vi,co=.23,.31,.90,.52;_X=np.linspace(-1,1,4001);_V=vo+(vi-vo)*(.5+.5*np.tanh(_X/.035));_T=np.concatenate([[0],np.cumsum(.5*(1/_V[1:]+1/_V[:-1])*np.diff(_X))]);_CC=co+(ci-co)*(.5+.5*np.tanh(_X/.035))
_rg=np.random.default_rng(8);NA=8000;_u=_rg.random(NA);_ra=np.sqrt(-np.log(1-_rg.random(NA)*.985))*.5;_ph=_rg.random(NA)*6.283;_zz=_rg.normal(size=NA)
i0=int(np.argmin(abs(_V-_CC)));_sp=_CC-_V # outgoing sound speed (up the stream positive)
_kap=abs(np.gradient(_sp,_X)[i0]);_xs=np.zeros(4001);_g=np.where(np.abs(_X-_X[i0])<.0004,np.nan,1/np.where(np.abs(_sp)<1e-9,1e-9,_sp))
_ts=np.zeros(4001);_ts[:i0-1]=-np.flip(np.cumsum(np.flip(np.abs(1/_sp[:i0-1]))))*(-1)*(_X[1]-_X[0]);_ts[:i0-1]=_ts[:i0-1][0]-_ts[:i0-1]-_ts[0]*0;_ts[i0+2:]=np.flip(np.cumsum(np.flip(np.abs(1/_sp[i0+2:]))))*(_X[1]-_X[0]);_ts[i0+2:]=_ts[i0+2]-_ts[i0+2:]
# _ts: time for sound to travel from beside the edge to x (both sides)
_om=np.linspace(.25,3.2,26)*_kap/(2*np.pi)*1.0;_amp=np.sqrt(_om/np.expm1(2*np.pi*_om/_kap));_amp/=np.sqrt((_amp**2).sum()/2);_pj=_rg.random(26)*6.283
def snd(t):
    s=t*.12;f=(_amp[:,None]*np.cos(_om[:,None]*2.2*(s-_ts[None])*3+_pj[:,None])).sum(0);f[max(0,i0-2):i0+3]=0;return np.where(np.arange(4001)<i0,f,-f*.8)
def J2(t):
    s=t-TJ2;f=snd(t);adv=s*.12;tt=(_u*_T[-1]+adv)%_T[-1];x=np.interp(tt,_T,_X);am=ss(S['j3']+3.0,S['j3']+4.5,t);x0=x.copy();fx=np.interp(x,_X,f);gr=np.gradient(f,_X);br=1+am*.42*fx
    zoom=key(t,[(TJ2,1.),(S['j3'],1.12),(TK,1.2)]);sx=lin(t,[(TJ2,900),(TK,900)])*zoom;th=.18*s*.25;rad=78*zoom*(1+.10*np.tanh(-x/.05))
    a=_ph+0*th;yy=np.cos(a)*_ra*rad;zz=np.sin(a)*_ra;ed=np.clip((1-np.abs(x))/.12,0,1)
    X=((x*sx)+960)*Q;Y=(540-40+yy+np.sin(t*1.3+_ph*9)*1.2)*Q;I=ed*np.maximum(br,.06)
    o=np.zeros((H,W,4),np.float32);from scipy.ndimage import gaussian_filter as gf
    C0=np.array([.16,.62,1.]);C1=np.array([.30,.95,.85])
    for lay,(sg_,m) in enumerate(((1.25*Q+.2,zz>-.25),(2.6*Q,zz<=-.25))):
        q=np.histogram2d(Y[m],X[m],bins=(H,W),range=((0,H),(0,W)),weights=I[m])[0].astype(np.float32);g=gf(q,sg_,truncate=3)*(2*np.pi*sg_**2);h=gf(q,16*Q,truncate=2.5)*(2*np.pi*(16*Q)**2)
        o[...,:3]+=(g[...,None]*(.55 if lay==0 else .3)+h[...,None]*.012)*C0
    # light sheet marking the step + the sound edge
    xe=(_X[i0]*sx);L=.05*np.exp(-np.maximum(0,-(_xx-xe))/520.)*(_xx<xe)*np.exp(-((_yy+40)/150)**2);o[...,2]+=L;o[...,0]+=L*.32;o[...,1]+=L*.12
    e=ss(S['j2']+7.4,S['j2']+8.6,t);o[...,:3]+=(e*.9*np.exp(-((_xx-xe)/2.2)**2)*np.exp(-((_yy+40)/135)**4))[...,None]*np.array([1,.8,.5])
    c=Cv(post(o,1.25,.2,int(t*FPS)%997,ss(TJ2-.1,TJ2+.7,t)));Xe=960+xe
    c.text(960,150,'A cloud of about 8,000 ultracold atoms',38,DIM,win(t,S['j2']+1.6,TK+.1),400)
    c.text(960-520*zoom,700,'flowing slower than sound',34,BLUE,win(t,S['j2']+3.6,S['j3']+2.8),400);c.text(960+480*zoom,700,'flowing faster than sound',34,BLUE,win(t,S['j2']+4.6,S['j3']+2.8),400);c.text(Xe,330,'the edge, for sound',34,GOLD,e*(1-ss(TK-.3,TK+.1,t)),400)
    b=win(t,S['j3']+3.6,TK+.1)
    if b>0:
        pth=skia.Path();on=False
        for i in range(0,i0-6,8):
            X_,Y_=960+_X[i]*sx,800-f[i]*42*ss(S['j3']+3.6,S['j3']+5,t)*cl((1+_X[i])/.1)
            (pth.lineTo if on else pth.moveTo)(X_,Y_);on=True
        c.c.drawPath(pth,pt(GOLD,b*.9,3));c.text(960-520*zoom,935,'sound waves leaving the edge',32,GOLD,b,400)
    return c.out()
def camk(t):
    f=lambda *v:key(t,list(zip((TK-.4,TK2+4,S['k3']-.5,S['k3']+5,END),v)))
    return dict(cx=f(-5,-2,1,3,3.5),cy=f(-17,-8.5,-13,-15,-16),cz=f(3.4,4.0,4.6,2.6,1.7),tx=0,ty=f(3,-.4,0,3,6),tz=f(.6,-.4,-.3,.9,1.6),fov=R(46))
def Kk(t):
    tau=(t-TK2-2.2)*1.35;h=zero();rh=1-.62*ss(TK2+5,S['k3']+1.5,t);cz=ss(S['k3']+1.6,S['k3']+3.9,t)
    for i,th in enumerate((-1.35,-2.6,.1,-1.9,-.7,2.0,-1.4,-2.7,.3)):
        t0=0+i*2.1
        if tau>t0-1.6:h+=torn(tau,t0,th,.5,.42 if i<7 else .9,ss(t0-1.6,t0,tau)*(1-ss(S['k3']+1.2,S['k3']+2.6,t0/1.35+TK2+2.2)))
    op=1-cz;s=t-(S['k3']+3.7);rr=unmap(RR,rh)
    m_=np.clip((RR-1.2)/6,0,1);m_=m_*m_*(3-2*m_);h=h*(1-ss(-.5,.4,s)*(1-m_))[:,None]
    if s>0:h=h*(1-ss(0,2.5,s))+(np.exp(-((rr-s*4.2)/1.1)**2)*.9/(1+rr/16))[:,None]*np.ones_like(TH)[None]*ss(0,.4,s)
    fl=max(op,0);k=camk(t);amb=lin(t,[(TK,.05),(S['k3']+3,.04),(END,.006)])
    E=em(h,1.5,2.3,1.6);c=lk(t,h*.28,E,open=max(op,0),flow=1 if op>.02 else 0,rh=rh,amb=amb,ambE=.005,t=t*.8,tw=t*.6,foam=.55*op,ring=(.32+1.4*ss(S['k3']+1.2,S['k3']+3.4,t))*(1-ss(S['k3']+3.3,S['k3']+4.0,t)),lan=lanterns((min(t,S['k3']+2.5)-TK)*.35,op,1,1,0) if True else (),fade=ss(TK-.2,TK+.6,t)*(1-ss(END-1.7,END-.1,t)),**k)
    if s>-.5 and s<1.6:
        cv=Cv(c);x,y=proj(k,(0,0,0));ga=ss(-.5,.05,s)*(1-ss(.15,1.6,s));rg=200+260*ss(-.5,.3,s);cv.c.drawCircle(x,y,rg,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial((x,y),rg,[col((255,226,170),ga),col((255,205,130),ga*.35),col((255,190,110),0)],[0,.25,1])));c=cv.out()
    return c
SC=[(0,A),(TB,B),(TC-.05,C_),(TD-.05,Dd),(TF,F1),(TF3,F3),(TG,G_),(TH_,Hh),(TI,I_),(TJ,J1),(TJ2,J2),(TK,Kk)]
X_=.6 # crossfade
def frame_at(t):
    i=max(j for j,(a,_) in enumerate(SC) if t>=a);im=SC[i][1](t)
    if i>0 and t<SC[i][0]+X_ and SC[i][1] not in(C_,J1,B):im=mix(SC[i-1][1](t),im,ss(SC[i][0],SC[i][0]+X_,t))
    return im
if __name__=='__main__':
    import time
    from PIL import Image
    from multiprocessing import Pool
    ts=[float(x) for x in sys.argv[2:]]
    global go
    def go(t):
        a=time.time();im=frame_at(t);return Image.fromarray(im),time.time()-a
    with Pool(4) as p:r=p.map(go,ts,1)
    n=3 if len(ts)>4 else 2;w=640 if n==3 else 960;h=w*9//16;c=Image.new('RGB',(w*n,h*((len(ts)+n-1)//n)))
    for i,(im,d) in enumerate(r):c.paste(im.resize((w,h),Image.LANCZOS),(w*(i%n),h*(i//n)));print(ts[i],round(d,2),end='  ')
    c.save(sys.argv[1])
