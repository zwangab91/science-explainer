import os,skia,sys
from eng import *
from tl import *
from physics import psi_out
Q=float(os.environ.get('Q','1'));W,H=int(1920*Q),int(1080*Q);r=math.radians
F_={k:skia.Typeface.MakeFromFile(R0+f'assets/{f}.ttf') for k,f in dict(f4='fraunces-latin-400-normal',f3='fraunces-latin-300-normal',f6='fraunces-latin-600-normal',i4='inter-latin-400-normal',i5='inter-latin-500-normal',i6='inter-latin-600-normal').items()}
WHITE=(240,244,250);DIM=(165,178,198);AMB=(255,184,84);BLUE=(140,192,255);RED=(255,120,60);VIO=(200,120,255);GREEN=(120,210,160)
def ss(a,b,x):
    x=min(max((x-a)/(b-a),0),1);return x*x*(3-2*x)
def win(t,a,b,f=.4,g=None):return ss(a,a+f,t)*(1-ss(b-(g or f),b,t))
def key(t,K):
    if t<=K[0][0]:return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b:return x+(y-x)*ss(a,b,t)
    return K[-1][1]
class Cv:
    def __init__(s,im):
        s.a=np.empty((H,W,4),np.uint8);s.a[...,:3]=im[...,::1];s.a[...,3]=255
        s.sf=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),s.a);s.c=s.sf.getCanvas();s.c.scale(Q,Q)
    def p(s,col,a=1,w=0,blur=0,dash=None,add=False):
        q=skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(255*min(max(a,0),1))))
        if w:q.setStyle(skia.Paint.kStroke_Style);q.setStrokeWidth(w);q.setStrokeCap(skia.Paint.kRound_Cap);q.setStrokeJoin(skia.Paint.kRound_Join)
        if blur:q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
        if dash:q.setPathEffect(skia.DashPathEffect.Make(dash,0))
        if add:q.setBlendMode(skia.BlendMode.kPlus)
        return q
    def text(s,x,y,t,size,col=WHITE,a=1,f='i5',al='c',track=0,sh=.7):
        if a<=.004:return
        ft=skia.Font(F_[f],size);ft.setEdging(skia.Font.Edging.kAntiAlias);ft.setSubpixel(True)
        w=ft.measureText(t)+track*(len(t)-1);x0=x-(w/2 if al=='c' else w if al=='r' else 0)
        for k in((1,0) if sh else (0,)):
            pt=s.p((0,0,0),a*sh,blur=9) if k else s.p(col,a)
            if track:
                xx=x0
                for ch in t:s.c.drawString(ch,xx,y,ft,pt);xx+=ft.measureText(ch)+track
            else:s.c.drawString(t,x0,y,ft,pt)
    def path(s,P,pt):
        if len(P)<2:return
        q=skia.Path();q.moveTo(*P[0])
        for z in P[1:]:q.lineTo(*z)
        s.c.drawPath(q,pt)
    def glow(s,P,col,a,w=3):
        s.path(P,s.p(col,a*.35,w*4,8,add=True));s.path(P,s.p(col,a*.6,w*2,3,add=True));s.path(P,s.p(tuple(int(c+(255-c)*.55) for c in col),a,w))
    def star(s,x,y,R,col,a=1):
        s.c.drawCircle(x,y,R*3,s.p(col,a*.4,blur=R*2,add=True));s.c.drawCircle(x,y,R*1.5,s.p(col,a*.8,blur=R*.6,add=True));s.c.drawCircle(x,y,R*.75,s.p((255,255,255),a))
    def out(s):s.sf.flushAndSubmit() if hasattr(s.sf,'flushAndSubmit') else s.sf.flush();return s.a[...,:3].copy()
def black():return np.zeros((H,W,3),np.uint8)
def shot(expo=1,bl=.15,fade=1,seed=0,tf=None,sm=False,**k):
    if fade<=0:return black()
    o=(raw2 if sm else raw)(W=W,H=H,**k)
    if tf:tf(o)
    return post(o,expo,bl,seed,fade)
def dim(im,f):return im if f>=.999 else (im*max(f,0)).astype(np.uint8)
SPIN=2*math.pi/61.44
GC=r(90)
def tag(c,x,y,t,a,col=DIM,al='c'):c.text(x,y,t,28,col,a,'i5',al,track=.6)
# ---------- 1 opening
def orbit(t,ang,rad,h,tx=0,ty=1.35,lift=0,**k):
    """camera on a circle round the figure, looking at a point beside it"""
    cx,cz=rad*math.sin(ang),rad*math.cos(ang);yaw=math.atan2(-cx,-cz)+tx;pit=math.atan2(ty-h,rad)+lift
    return dict(cx=cx,cz=cz,cy=h,yaw=yaw,pitch=pit,fig=1,**k)
_ts=[None]
def titleshade(im,a):
    if a<=0:return im
    if _ts[0] is None:
        y,x=np.mgrid[0:im.shape[0],0:im.shape[1]];h,w=im.shape[:2];_ts[0]=np.exp(-(((x/w-.5)/.30)**2+((y/h-.325)/.15)**2)**1.5).astype(np.float32)[...,None]
    o=im.copy();o[...,:3]=(im[...,:3]*(1-.62*a*_ts[0])).astype(im.dtype);return o
def s1(t):
    a0=GC+math.pi;u=ss(0,1,(t-3.2)/(X['a3']+.3-3.2)) if t<X['a3']+.3 else 1
    x=min(max((t-2.5)/(X['a4']+1-2.5),0),1);ang=a0+r(8)+r(330)*(x*.86+.14*x*x*(3-2*x))+r(-6)*(1-ss(0,3.5,t))
    im=shot(fade=ss(0,1.4,t)*(1-ss(Tb-.45,Tb,t)),seed=int(t*24),expo=1.12,sky=key(t,[(0,.26),(3.6,.28),(5.5,.42)]),star=28,ground=.15,fexp=2.1,spin=SPIN*t,fov=r(74),**orbit(t,ang,key(t,[(0,3.6),(4,3.3),(X['a4'],3.0)]),key(t,[(0,1.15),(4,1.35),(X['a4'],1.0)]),tx=r(-13)*key(t,[(0,0),(4,1)]),lift=r(key(t,[(0,15),(4,10),(S['a4'],11),(X['a4']+.6,16)]))))
    a=win(t,.7,3.9,.7,.7);im=titleshade(im,a);c=Cv(im);c.text(960,300,'Standing on a',64,WHITE,a,'f3');c.text(960,412,'Neutron Star',128,WHITE,a,'f4');return c.out()
# ---------- 2 collapse and city
def s2a(t):
    u=t-Tb;tc=S['b1']+dur['b1']*.415;v=t-tc
    rad=.235 if v<0 else .235*(1-ss(0,.42,v))+.006;rad*=1+.012*math.sin(u*1.3)
    f=r(50);rc=1e8;R=rc*math.sin(math.atan(rad*2*math.tan(f/2)/1.0))
    hot=ss(-.2,.35,v);col=np.array([1.9,.62,.18],np.float32)*(1-hot)+np.array([1,1.2,1.35],np.float32)*hot
    def tf(o):
        m=o[...,3]<.99;yy,xx=np.nonzero(m);q=((xx+.5-W/2)**2+(yy+.5-H/2)**2)/(rad*W)**2;mu=np.sqrt(np.clip(1-q,0,1))[:,None].astype(np.float32);o[m,:3]=(o[m,:3].mean(1,keepdims=True)**1.6)*np.stack([col[0]*(.30+.70*mu[:,0]),col[1]*(.10+.90*mu[:,0]**1.5),col[2]*(.05+.95*mu[:,0]**2)],1)*(1.5+3*hot)
    im=shot(tf=tf,mode=1,R=R,rs=.01,cy=rc,fov=f,rot=u*.05,sptheta=.3,ground=1.1,sky=.10,star=28,spin=2.2,seed=int(t*24),bl=.22,fade=ss(0,.5,u)*(1-ss(Tcity-.3,Tcity,t)),expo=1)
    c=Cv(im)
    if v>.30:
        w=v-.30;fl=math.exp(-w*2.4);c.c.drawRect(skia.Rect.MakeWH(1920,1080),c.p((255,255,255),fl*.95*ss(0,.08,w)))
        for i,(sp,cl) in enumerate(((520,(255,150,70)),(410,(255,90,60)),(300,(120,170,255)))):
            R_=sp*w**.62;c.c.drawCircle(960,540,R_,c.p(cl,.42*math.exp(-w*.55),26+30*w,18+12*w,add=True))
        c.star(960,540,7,BLUE,ss(.1,.6,w))
    c.text(960,1048,'a giant star, not to scale',26,DIM,win(t,Tb+.6,tc-.1,.4)*.8,sh=.5)
    return dim(c.out(),1-ss(Tcity-.3,Tcity,t))
def s2b(t):
    u=(t-Tcity)/(Tc-Tcity);cz=-60+7*u;cx=-15+7*u;cy=12.5;yaw=math.atan2(0-cx,0-cz)+r(1);k=(W*.5)/math.tan(r(29))
    o=city(W,H,cx,cy,cz,yaw,r(-1.5),r(58),0.,14.6,0.,12.,1.35,0.);im=post(o,1,.17,int(t*24),ss(0,.35,t-Tcity)*(1-ss(Tc-.35,Tc,t)));c=Cv(im)
    # width marker, true projected limb of the ball
    D=math.hypot(cx,cz);a=win(t,S['b1']+7.0,Tc-.2,.5);px=960+k/Q*math.tan(math.atan2(0-cx,0-cz)-yaw);hw=k/Q*12/math.sqrt(D*D+2.1**2-144);py=540-k/Q*math.tan(math.atan2(2.1,D)+r(1.5))
    e=ss(0,.9,t-S['b1']-7.0)*hw
    y=py-hw-46
    if y<70:y=py
    c.path([(px-e,y),(px+e,y)],c.p(WHITE,a,3));[c.path([(px+s*e,y-13),(px+s*e,y+13)],c.p(WHITE,a,3)) for s in(-1,1)]
    c.text(px,y-24,'24 km',54,WHITE,a,'f4',sh=.9)
    a=win(t,S['b2']+1.5,Tc-.2,.5);c.text(1580,230,'1 teaspoon',38,WHITE,a,'i5');c.text(1580,298,'2 billion tons',58,AMB,a,'f4')
    return c.out()
# ---------- 3 visit
def s3a(t):
    u=ss(-.25,1.0,(t-Tc)/(Tcoin-Tc));q=(t-Tc)/(Tcoin-Tc);h=130000*max(1-q,0)**2.3+700;rc=R12+h
    im=shot(mode=1,cy=rc,fov=r(62),ground=.9*(1-.78*ss(.45,1,q)),sky=.42,star=31,spin=1.1,rot=.2+.02*t,sptheta=.35,pitch=r(66)*ss(.42,1.0,q),yaw=r(-14)*(1-q),seed=int(t*24),bl=.17,fade=ss(0,.4,t-Tc)*(1-ss(Tcoin-.3,Tcoin,t)))
    c=Cv(im);a=win(t,S['c1']+3.3,Tcoin-.2,.5);c.text(960,880,'gravity',34,DIM,a);c.text(960,956,'160,000,000,000 × Earth',68,WHITE,a,'f4');return c.out()
t_rel=X['c2']+.35;FALL=2.35;G=1.594e12;HC=1.0
def s3b(t):
    f=(t-t_rel)/FALL;hit=t-t_rel-FALL;y=HC if f<0 else HC*(1-f*f) if f<1 else -1
    cam=dict(cx=-2.35,cz=.62,cy=.74,yaw=r(90),pitch=r(1.5),fov=r(66))
    gl=.15+ (2.6*math.exp(-hit*1.4) if hit>0 else 0)
    im=shot(fig=1,pose=1,coin=(.258,max(y,-1),.485,.35 if f<0 else .35*(1-min(f,1))),sky=.42,star=28,ground=gl,fexp=2.1,spin=1.1,fade=ss(0,.35,t-Tcoin),seed=int(t*24),expo=1.1,**cam)
    c=Cv(im);P=lambda yy:proj((.258,yy,.485),W=W,H=H,**cam)
    if y>0:
        x0,y0=(v/Q for v in P(HC));x1,y1=(v/Q for v in P(max(y,.002)))
        if f>0:c.path([(x0,y0),(x1,y1)],c.p(AMB,.55,5,5,add=True))
        c.c.drawCircle(x1,y1,26,c.p(AMB,.35,blur=14,add=True))
    a=win(t,Tcoin+.5,t_rel+FALL+2.4,.4)
    x0,y0=(v/Q for v in P(HC));x1,y1=(v/Q for v in P(0.));xx=x0-120
    b=win(t,Tcoin+.5,t_rel+FALL,.4,.15);c.path([(xx,y0),(xx,y1)],c.p(DIM,b*.9,2.5));[c.path([(xx-10,q),(xx+10,q)],c.p(DIM,b*.9,2.5)) for q in(y0,y1)];c.text(xx-24,(y0+y1)/2+10,'1 m',34,WHITE,b,al='r')
    T=1.12*min(max(f,0),1);c.text(1190,230,'time since you let go',30,DIM,a,al='l');c.text(1190,318,f'{T:.2f}',88,AMB if f>=1 else WHITE,a,'f4',al='l');c.text(1390,318,'millionths of a second',34,WHITE,a,al='l')
    if hit>0:
        fl=math.exp(-hit*1.9);c.c.drawOval(skia.Rect.MakeXYWH(x1-1500*min(1,hit*5+.1),y1-420*min(1,hit*5+.1),3000*min(1,hit*5+.1),840*min(1,hit*5+.1)),c.p((255,240,220),fl,blur=120,add=True));c.c.drawRect(skia.Rect.MakeWH(1920,1080),c.p((255,255,255),math.exp(-hit*3.6)))
        a=win(t,t_rel+FALL+.45,Tc4-.05,.4,.3);c.text(1190,410,'hits like a ton of TNT',42,WHITE,a,al='l',sh=.95)
    return dim(c.out(),1-ss(Tc4-.3,Tc4,t))
def s3c(t):
    u=(t-Tc4)/(Td1-Tc4);g=key(t,[(Tc4,.17),(S['c5']-.1,.17),(S['c5']+1.1,3.2),(S['c5']+1.9,3.2),(S['c5']+3.4,.15)])
    im=shot(fig=1,figh=r(200),figx=.9,figz=5.2-1.2*u,cy=.16+.25*ss(.4,1,u),cz=-3+3*u,yaw=r(4),pitch=r(6),fov=r(66),ground=g,sky=.44,star=28*(1 if g<.3 else .3),fexp=2.0,spin=SPIN*t+2,seed=int(t*24),expo=1.1,bl=.15+.1*ss(.2,3,g),fade=ss(0,.35,t-Tc4)*(1-ss(Td1-.3,Td1,t)))
    c=Cv(im);c.text(1420,330,'tallest mountains',36,DIM,win(t,S['c4']+2.2,S['c5'],.4));c.text(1420,402,'less than 1 cm',64,WHITE,win(t,S['c4']+2.2,S['c5'],.4),'f4');return c.out()
# ---------- 4 why
def s4a(t):
    u=(t-Td1)/(Td-Td1);return shot(fade=ss(0,.35,t-Td1)*(1-ss(Td-.3,Td,t)),seed=int(t*24),sky=.40,star=31,ground=.15,fexp=2.2,spin=2.6+SPIN*t,fov=r(60),expo=1.12,**orbit(t,r(24)-r(8)*u,1.75-.15*u,1.25,tx=r(12),ty=1.62,lift=r(8)))
BX,BY,BR=960,800,300
_bg={}
def spacebg(e=.6):
    if e not in _bg:_bg[e]=post(raw(W=W,H=H,mode=1,cy=1e9,R=10.,rs=.001,fov=r(70),pitch=r(60),yaw=r(38),sky=.10,star=16,spin=.7),e,.12,3,1)
    return _bg[e]
import functools
@functools.lru_cache(None)
def path_in(R,rs,al,scale,ext=1200,sgn=-1):
    """exact light path that reaches the eye at the top of a ball of radius R (px = R*scale) at angle al from the vertical, eye first"""
    if rs<=0:
        s=np.linspace(0,ext/scale,300);return [(BX+sgn*math.sin(al)*q*scale,BY-(R+math.cos(al)*q)*scale) for q in s]
    u=1/R;v=-u*math.sqrt(1-rs/R)/math.tan(al);h=.004;p=0;P=[];n=0
    while n<4000:
        P.append((BX+sgn*math.sin(p)/u*scale,BY-math.cos(p)/u*scale))
        if 1/u*scale>ext or u>1.0002/R:break
        um=u+.5*h*v;vm=v+.5*h*(-u+1.5*rs*u*u);u+=h*vm;v+=h*(-um+1.5*rs*um*um);p+=h;n+=1
        if u<=1e-9:break
    return P
def person(c,x,y,s,a=1,look=-1):
    """small astronaut on the ball; eye height s"""
    c.c.save();c.c.translate(x,y);c.c.scale(s/100,s/100);w=c.p((236,240,247),a);g=c.p((150,163,185),a)
    for q in(-11,11):c.c.drawRoundRect(skia.Rect.MakeXYWH(q-8,-46,16,46),6,6,w);c.c.drawRoundRect(skia.Rect.MakeXYWH(q-9+look*3,-9,19,9),4,4,g)
    c.c.drawRoundRect(skia.Rect.MakeXYWH(-look*20-9,-86,18,36),6,6,g);c.c.drawRoundRect(skia.Rect.MakeXYWH(-19,-88,38,48),13,13,w)
    for q in(-1,1):c.c.save();c.c.rotate(-12*q);c.c.drawRoundRect(skia.Rect.MakeXYWH(q*22-6,-84,12,42),6,6,w);c.c.restore()
    c.c.drawCircle(0,-102,18,w);c.c.drawOval(skia.Rect.MakeXYWH(look*7-10,-112,20,20),c.p((205,140,45),a));c.c.restore()
def _earth(n=640):
    from PIL import Image
    T=np.asarray(Image.open(R0+'assets/earth-blue-marble.jpg').convert('RGB')).astype(np.float32);y,x=np.mgrid[0:n,0:n];x=(x+.5)/n*2-1;y=1-(y+.5)/n*2;q=x*x+y*y;z=np.sqrt(np.clip(1-q,0,1))
    ti=r(22);Y=y*math.cos(ti)+z*math.sin(ti);Z=-y*math.sin(ti)+z*math.cos(ti);la=np.arcsin(np.clip(Y,-1,1));lo=np.arctan2(x,Z)+r(12)
    h,w=T.shape[:2];o=T[np.clip(((.5-la/np.pi)*h).astype(int),0,h-1),(((lo/(2*np.pi)+.5)*w).astype(int))%w];o=o*(.35+.85*z[...,None]*np.clip(.75+.35*y-.25*x,0,1.3)[...,None])+np.array([30,60,110])*((1-z)**3)[...,None]
    A=np.clip((1-np.sqrt(q))*n/2,0,1);return np.dstack([np.clip(o,0,255)*1,A*255]).astype(np.uint8).copy()
EARTH=_earth()
def ballpic(c,R,ns,a=1):
    """ns 0 Earth-like, 1 neutron star"""
    c.c.drawCircle(BX,BY,R+4,c.p(BLUE,(.15+.5*ns)*a,blur=22+26*ns,add=True))
    def grad(c0,c1,al):
        q=c.p((255,255,255),al*a);q.setShader(skia.GradientShader.MakeRadial((BX-R*.2,BY-R*.35),R*1.5,[skia.Color(*c0,int(255*al*a)),skia.Color(*c1,int(255*al*a))]));c.c.drawCircle(BX,BY,R,q)
    grad((58,112,150),(10,26,52),1)
    if ns<1:
        n=EARTH.shape[0];c.c.drawImageRect(skia.Image.fromarray(EARTH,colorType=skia.kRGBA_8888_ColorType),skia.Rect.MakeXYWH(BX-R,BY-R,2*R,2*R),skia.SamplingOptions(skia.FilterMode.kLinear),c.p((255,255,255),a))
    if ns>0:grad((225,240,255),(96,146,214),ns)
KM=BR/12000.
EYE=26 # drawn eye height; rays end at the surface point to stay exact
def upto(P,f0,f1):
    n=len(P);return P[max(0,int(n*f0)):max(0,int(n*f1))]
def s4(t):
    c=Cv(spacebg());ns=ss(S['d3']+.7,S['d3']+2.6,t);lam=ns;zf=0
    ballpic(c,BR,ns);top=(BX,BY-BR);person(c,BX,BY-BR+1,56,1)
    a=win(t,Td+.3,S['d3']+.9,.5,.4);c.text(BX,BY+60,'Earth',46,WHITE,a*.9,'f4');a=win(t,S['d3']+2.2,Te-.2,.5);c.text(BX,BY+60,'Neutron star',46,(18,36,66),a,'f4',sh=0)
    # Earth: straight rays from evenly spread stars
    ea=win(t,Td+.6,S['d3']+.8,.5);
    if ea>0:
        for i,deg in enumerate(range(-80,81,20)):
            al=r(abs(deg));P=path_in(R12,0,max(al,1e-4),KM,760,1 if deg>0 else -1);u=ss(0,1.6,t-Td-.8-i*.06)
            c.glow(upto(P[::-1],0,u),BLUE,ea*.55,2);c.star(*P[-1],6,WHITE,ea)
        # below the horizon: blocked
        for sg in(-1,1):
            for deg in(108,128):
                d=(sg*math.sin(r(deg)),-math.cos(r(deg)));q=700;x,y=top[0]+d[0]*q,top[1]+d[1]*q
                # straight line star->eye enters the ball at chord point
                L_=-2*(-math.cos(r(deg)))*-1*BR;ch=2*BR*abs(math.cos(r(deg)));e=(top[0]+d[0]*ch,top[1]+d[1]*ch)
                b=ea*ss(S['d2']+2.6,S['d2']+3.2,t);u=ss(S['d2']+2.7,S['d2']+3.7,t);c.star(x,y,6,AMB,b);c.glow([(x,y),(x+(e[0]-x)*u,y+(e[1]-y)*u)],AMB,b*.7,2)
                z=b*ss(S['d2']+3.6,S['d2']+3.9,t)
                for s in(-1,1):c.path([(e[0]-9,e[1]-9*s),(e[0]+9,e[1]+9*s)],c.p(RED,z,4))
        z=ea*ss(S['d2']+6.0,S['d2']+6.6,t);c.path([(150,top[1]),(BX-70,top[1])],c.p(DIM,z,2,dash=[10,9]));c.path([(BX+70,top[1]),(1770,top[1])],c.p(DIM,z,2,dash=[10,9]));tag(c,1650,top[1]-18,'horizon',z)
    # neutron star: exact bent paths
    na=ss(S['d3']+2.6,S['d3']+3.4,t)*(1-.75*ss(S['d4']-.3,S['d4']+.4,t));lib.table(R12,R12,RS)
    if na>0:
        for i,psi in enumerate((15,40,65,90,108,118)):
            for sg in(-1,1):
                P=path_in(R12,RS,lib.q_inv(r(psi)),KM,860,sg);u=ss(0,1.7,t-S['d3']-2.8-i*.07);cl=AMB if psi>90.5 else BLUE;c.glow(upto(P[::-1],0,u),cl,na*.55,2);c.star(*P[-1],6,cl if cl==AMB else WHITE,na)
    # the one star
    ha=ss(S['d4']-.1,S['d4']+.5,t)
    if ha>0:
        al=lib.q_inv(r(104));P=path_in(R12,RS,al,KM,900,-1);R_=P[::-1];c.star(*P[-1],10,AMB,ha);u=ss(0,1,(t-S['d4']-1.6)/3.4);c.glow(upto(R_,0,u),AMB,ha,4)
        if 0<u<1:c.star(*R_[min(len(R_)-1,int(u*len(R_)))],7,(255,220,160),1)
        tag(c,P[-1][0]+20,P[-1][1]+56,'where the star really is',ha,AMB,'l')
        h0=ss(S['d4']+.6,S['d4']+1.2,t)*.8;c.path([(80,top[1]),(BX-50,top[1])],c.p(DIM,h0,2,dash=[10,9]));tag(c,300,top[1]-16,'horizon',h0)
        g=ss(0,1,(t-S['d5']-2.6)/1.8)
        if g>0:
            n=880*g;e=(BX-math.sin(al)*n,top[1]-math.cos(al)*n);c.path([(BX-math.sin(al)*40,top[1]-math.cos(al)*40),e],c.p(WHITE,.95,3,dash=[14,11]))
            z=ss(.85,1,g);c.star(BX-math.sin(al)*880,top[1]-math.cos(al)*880,10,WHITE,z);tag(c,BX-math.sin(al)*880-30,top[1]-math.cos(al)*880-40,'where you see it',z,WHITE,'l')
    return dim(c.out(),ss(0,.35,t-Td)*(1-ss(Te-.35,Te,t)))
# ---------- 5 bending switched on
def slider(c,lam,a,x=960,y=1010):
    c.path([(x-150,y),(x+150,y)],c.p(DIM,a*.6,5));c.path([(x-150,y),(x-150+300*lam,y)],c.p(AMB,a,5));c.c.drawCircle(x-150+300*lam,y,12,c.p(WHITE,a));c.text(x-176,y+10,'light bending',28,WHITE,a,al='r');c.text(x+176,y+10,'off' if lam<.02 else 'real' if lam>.98 else '',28,DIM if lam<.02 else AMB,a,al='l')
def s5(t):
    t0=S['e2']+.9;lam=ss(t0,S['e3']+2.6,t);u=(t-Te)/(Te4-Te)
    im=shot(rs=RS*lam+1e-3,fig=1,figx=5.4,figz=1.5,figh=GC,cy=1.55,yaw=GC+r(-6+9*u),pitch=r(13),fov=r(82),sky=.66-.16*lam,star=38-3*lam,ground=.13,fexp=2.1,reflect=.12,tint=.92*ss(t0-.2,t0+.3,t),spin=0,seed=int(t*24),expo=1.12,fade=ss(0,.35,t-Te)*(1-ss(Te4-.35,Te4,t)))
    c=Cv(im);slider(c,lam,win(t,S['e1']+2.0,Te4-.2,.4),640);c.text(960,96,'gold: sky that is behind the ground',34,AMB,win(t,S['e3']+1.2,Te4-.2,.5));return c.out()
def s5b(t):
    lam=ss(S['e5']-.1,S['e5']+1.6,t)
    im=shot(rs=RS*lam+1e-3,proj=1,pitch=r(89.99),yaw=GC,cy=1.7,fov=r(352),sky=.62-.12*lam,star=26,ground=.045,tint=.92,dash=.9*lam,reflect=0,spin=.35+.02*(t-Te4),seed=int(t*24),expo=1.15,fade=ss(0,.35,t-Te4)*(1-ss(Tf-.35,Tf,t)))
    c=Cv(im);a=win(t,Te4+.4,Tf-.2,.5);tag(c,960,70,'looking straight up, all directions at once',a,DIM)
    b=win(t,S['e4']+2.2,S['e5']-.05,.35,.25);c.text(1690,520,'1/2',120,WHITE,b,'f4');c.text(1690,580,'of the sky',34,DIM,b);b=win(t,S['e5']+.7,Tf-.2,.5);c.text(1690,520,'3/4',120,AMB,b,'f4');c.text(1690,580,'of the sky',34,DIM,b);slider(c,lam,a);return c.out()
# ---------- 6 from outside
RCF=160000.
def s6(t):
    lam=ss(S['f1']+3.9,S['f1']+6.0,t);k=dict(mode=1,cy=RCF,rs=RS*lam+1e-3,fov=r(23.5),rot=.35+.10*(t-Tf),sptheta=0)
    im=shot(ground=1.15,grid=.5,poles=.95,sky=.34,star=24,spin=1.1,seed=int(t*24),bl=.13,fade=ss(0,.35,t-Tf)*(1-ss(Tf2-.35,Tf2,t)),**k);c=Cv(im);slider(c,lam,win(t,Tf+.6,Tf2-.2,.4))
    for v,n,cl,s,ts in(((0,0,1),'north pole',RED,-1,S['f1']+5.9),((0,0,-1),'south pole',VIO,1,S['f1']+7.0)):
        a=win(t,ts,Tf2-.2,.4);p=proj(v,W=W,H=H,**k)
        if p and a>0:x,y=p[0]/Q,p[1]/Q;c.path([(x+60,y),(x+330,y)],c.p(cl,a,2.5));c.text(x+346,y+12,n,38,cl,a,al='l')
    return c.out()
INC=r(30);PER=5.2
@functools.lru_cache(None)
def curve():
    A=np.linspace(1e-3,math.pi/2,400);ps=np.array([psi_out(R12,RS,a) for a in A]);ph=np.linspace(0,1,241)
    cs=np.cos(r(50))*math.sin(INC)+np.sin(r(50))*math.cos(INC)*np.cos(2*np.pi*ph);p=np.arccos(cs)
    ca=np.cos(A);dd=np.gradient(ca,np.cos(ps));f=np.where(p<ps[-1],np.interp(p,ps,ca)*np.interp(p,ps,dd),0);g=np.maximum(cs,0);return ph,f/f.max(),g/g.max()
def s7(t):
    ph=(t-Tf2)/PER+.62;k=dict(mode=1,cy=RCF,fov=r(27),yaw=r(6));rot=2*math.pi*ph+math.pi/2-math.pi
    im=shot(ground=.5,grid=.5,spot=1.35,sky=.30,star=21,spin=1.1,seed=int(t*24),bl=.17,rot=rot+math.pi,sptheta=-INC,fade=ss(0,.35,t-Tf2)*(1-ss(Tg-.35,Tg,t)),**k);c=Cv(im)
    a=win(t,S['f2']+1.6,Tg-.2,.5);x0,x1,y0,y1=1190,1790,700,420;P,f,g=curve();c.path([(x0,y0),(x1,y0)],c.p(DIM,a*.8,2));c.text(x0,y1-70,'X-ray brightness of the spot',32,WHITE,a,al='l')
    X_=lambda q:x0+(x1-x0)*q
    s=np.linspace(0,1,300);pv=(ph-1+s)%1;F=np.interp(pv,P,f);N=np.interp(pv,P,g);b=a*ss(S['f2']+3.0,S['f2']+3.6,t)
    c.path([(X_(q),y0-(y0-y1)*z) for q,z in zip(s,N)],c.p(DIM,b*.75,3,dash=[9,9]));c.glow([(X_(q),y0-(y0-y1)*z) for q,z in zip(s,F)],AMB,a,4);c.star(x1,y0-(y0-y1)*F[-1],8,AMB,a)
    c.path([(x0,y0+52),(x0+52,y0+52)],c.p(AMB,a,4));c.text(x0+68,y0+62,'with bent light: never goes dark',27,WHITE,a,al='l');c.path([(x0,y0+98),(x0+52,y0+98)],c.p(DIM,b,3,dash=[9,9]));c.text(x0+68,y0+108,'without: vanishes on every turn',27,DIM,b,al='l')
    return c.out()
# ---------- 7 time
def sg(t):
    u=t-Tg;D=Th-Tg;sp=lambda q:SPIN*q+1.15*max(q-1.2,0)**1.35*.26
    im=shot(sky=.52,star=31,ground=.15,fexp=2.1,spin=sp(u)+3.4,dspin=sp(u+.0208)-sp(u-.0208),nblur=28,fov=r(80),expo=1.12,seed=int(t*24),fade=ss(0,.35,u)*(1-ss(Th-.35,Th,t)),**orbit(t,GC+r(170),3.6+.4*u/D,.95,tx=r(0),ty=1.35,lift=r(17)))
    c=Cv(im);a=win(t,S['g2']-.6,Th-.2,.5);y=10*ss(0,1,(t-S['g2']+.1)/3.3)
    for x,n,v,cl in((430,'here',y,BLUE),(1490,'back home',y*1.2352,AMB)):c.text(x,630,n,36,WHITE,a);c.text(x,730,f'{v:.1f}',104,cl,a,'f4');c.text(x,782,'years',32,DIM,a)
    c.text(1490,1010,'sky sped up',26,DIM,win(t,Tg+1.5,Th-.2,.4)*.8);return c.out()
# ---------- 8 squeeze
def s8(t):
    c=Cv(spacebg());q=ss(S['h1']+.7,S['h2']+1.3,t);R=12000+(1.5*RS-12000)*q;z=1+.75*ss(S['h2']+.3,S['h2']+2.4,t);sc=KM*z
    global BY;by=BY;BY=BY-150*ss(S['h2']+.3,S['h2']+2.4,t)
    ballpic(c,R*sc,1);person(c,BX,BY-R*sc+1,56*(1+.25*(z-1)/.75))
    a=win(t,Th+.4,Th3-.2,.4);c.text(BX,BY+22,f'{2*R/1000:.0f} km',58,(18,36,66),a,'f4',sh=0)
    # rays on the way in, for the current size
    b=win(t,Th+.3,S['h2']+1.2,.4,.6);R2=round(R/60)*60
    if b>0:
        lib.table(float(R2),float(R2),RS)
        for al in(25,50,72,88):
            for s in(-1,1):c.glow(path_in(float(R2),RS,r(al),round(sc,5),1100,s),BLUE,b*.45,2)
    u=(t-S['h2']-2.1)/2.6;b=ss(0,.05,u)*(1-ss(Th3-.35,Th3,t))
    if u>0:
        up=min(u,1);h=66*(1+.25*(z-1)/.75);rr=R*sc+h*.98
        A=np.linspace(0,2*math.pi*up,int(260*up)+2);P=[(BX+math.sin(v)*rr,BY-math.cos(v)*rr) for v in A];c.glow(P,AMB,b,4)
        if up<1:c.star(*P[-1],8,(255,220,160),b)
        c.text(BX,BY+82,'light circles the star',28,(18,36,66),b,sh=0)
    BY=by;return dim(c.out(),ss(0,.35,t-Th)*(1-ss(Th3-.35,Th3,t)))
def s9(t):
    x=key(t,[(Th3,1.62),(S['h3']+3.6,1.5),(X['h3']-.6,1.10),(S['h4']+.4,1.016)]);w=ss(S['h4']+.3,S['h5']+.4,t);x=1+(x-1)*(1-w)**2.2+1.6e-4;R=x*RS;g=1/math.sqrt(1-1/x)
    pit=key(t,[(Th3,12),(S['h3']+3.4,14),(X['h3']-.4,58),(S['h4']+.5,90)]);ex=(1.73/g)**1.25
    f=1-ss(S['h6']-.05,S['h6']+.55,t)
    im=shot(sm=True,R=R,rs=RS,cy=1.7,yaw=GC,pitch=r(min(pit,89.98)),fov=r(96),sky=.5*ex,star=31*ex,ground=.10*f+1e-5,grid=.55*f,reflect=0,spin=.2,seed=int(t*24),expo=1.12,bl=.15,fade=ss(0,.35,t-Th3)*(1-ss(S['h6']+.2,S['h6']+.65,t)))
    c=Cv(im);a=win(t,S['h3']+2.4,S['h4']-.1,.5);c.text(330,990,f'{2*R/1000:.1f} km across',40,WHITE,a,al='l');c.text(330,1036,'imagined: something holds the ground still',28,WHITE,a*.9,al='l');b=win(t,S['h5']+2.2,S['h6']-.1,.4);c.text(960,990,'a star this heavy cannot hold itself up below 9.3 km across',38,WHITE,b);return c.out()
def s9b(t):
    u=(t-Tbh)/(Ti-Tbh);im=shot(sm=True,mode=1,R=RS*1.0005,rs=RS,cy=RS*(13-1.2*u),fov=r(58),ground=0,sky=.95,star=30,spin=1.1+.05*u,roll=r(24),yaw=r(-3+6*u),seed=int(t*24),bl=.15,expo=1.1,fade=ss(0,.7,t-Tbh)*(1-ss(Ti-.4,Ti,t)));return im
# ---------- 9 end
def s10(t):
    u=t-Ti;D=END-Ti;k=dict(sky=.52,star=31,ground=.15,fexp=2.1,spin=SPIN*u+1.2,fov=r(76),expo=1.12,seed=int(t*24))
    q=u/D;im=shot(fade=ss(0,.9,u)*(1-ss(END-1.0,END-.1,t))*(1-.45*ss(TE,TE+.8,t)),**orbit(t,GC+r(196)-r(26)*q,3.4+4.6*ss(.1,1,q),1.2+.5*ss(.15,1,q),tx=r(-11)*(1-.6*q),ty=1.25,lift=r(13)),**k)
    c=Cv(im);a=win(t,TE+.3,END-.15,.7,.7)
    c.text(960,900,'Every sky view was computed from Einstein’s equations',38,WHITE,a,'f4');c.text(960,950,'for a star of 1.4 Suns, 24 km wide, under Earth’s night sky. The ground’s look is artistic.',28,DIM,a)
    c.text(960,1026,'Milky Way photo: ESO/S. Brunier (CC BY 4.0), processed   ·   Stars: HYG database',22,DIM,a*.85);return c.out()
CUT=[(Tb,s1),(Tcity,s2a),(Tc,s2b),(Tcoin,s3a),(Tc4,s3b),(Td1,s3c),(Td,s4a),(Te,s4),(Te4,s5),(Tf,s5b),(Tf2,s6),(Tg,s7),(Th,sg),(Th3,s8),(Tbh,s9),(Ti,s9b),(9e9,s10)]
def frame(t):
    for e,f in CUT:
        if t<e:return f(t)
if __name__=='__main__':
    from PIL import Image
    for a in sys.argv[2:]:Image.fromarray(frame(float(a))).save(f'{sys.argv[1]}_{float(a):07.2f}.png')
