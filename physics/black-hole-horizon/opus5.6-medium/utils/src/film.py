import sys;sys.path.insert(0,'/root/bh/src')
import numpy as np,math,skia,os,pickle
from eng import *
import tl;from tl import *
from phys import connect,trace
R=math.radians
Q=float(os.environ.get('Q','1'));W=int(2560*Q);H=int(1440*Q)
D.update(W=W,H=H,ss=2)
GOLD=(255,206,120);BLUE=(110,170,255);TEAL=(120,232,214);WHITE=(240,243,250);RED=(255,96,72);DIM=(150,160,180)
FM=skia.FontMgr();_tf=FM.makeFromFile('/root/bh/dl/jost.ttf')
def tf(w):
    a=skia.FontArguments();c=skia.FontArguments.VariationPosition.Coordinates([skia.FontArguments.VariationPosition.Coordinate(int.from_bytes(b'wght','big'),w)])
    a.setVariationDesignPosition(skia.FontArguments.VariationPosition(c));return _tf.makeClone(a)
try: TF={w:tf(w) for w in(300,400,500,600)}
except Exception as e: print('font var',e);TF={w:_tf for w in(300,400,500,600)}
def cl(x,a=0,b=1):return a if x<a else b if x>b else x
def ss(a,b,x):
    t=cl((x-a)/(b-a));return t*t*(3-2*t)
def win(t,a,b,f=.4,g=.4):return ss(a,a+f,t)*(1-ss(b-g,b,t))
def key(t,ks):
    if t<=ks[0][0]:return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<=b:return x+(y-x)*ss(a,b,t)
    return ks[-1][1]
def col(c,a=1):return skia.Color(int(c[0]),int(c[1]),int(c[2]),int(255*cl(a)))
def pt(c,a=1,stroke=0,add=False,blur=0,cap=True):
    p=skia.Paint(AntiAlias=True,Color=col(c,a))
    if stroke:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(stroke);p.setStrokeCap(skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap)
    if add:p.setBlendMode(skia.BlendMode.kPlus)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
class Cv: # overlay canvas in 2560x1440 space over uint8 rgb
    def __init__(s,img):
        s.b=np.empty((H,W,4),np.uint8);s.b[...,:3]=img;s.b[...,3]=255
        s.sf=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),s.b,W*4);s.c=s.sf.getCanvas();s.c.scale(Q,Q)
    def out(s):s.sf.flushAndSubmit();return s.b[...,:3].copy()
    def text(s,x,y,t,size=54,c=WHITE,a=1,w=400,al='c',track=0,shadow=True):
        if a<=.003:return
        f=skia.Font(TF[w],size);f.setSubpixel(True);wd=[f.measureText(ch)+track for ch in t] if track else None
        L=sum(wd)-track if track else f.measureText(t);x0=x-(L/2 if al=='c' else L if al=='r' else 0)
        if shadow:s.c.drawString(t,x0,y,f,pt((0,0,0),a*.75,blur=size*.16)) if not track else None
        if track:
            xx=x0
            for ch,q in zip(t,wd):s.c.drawString(ch,xx,y,f,pt((0,0,0),a*.8,blur=size*.2));xx+=q
            for ch,q in zip(t,wd):s.c.drawString(ch,x0,y,f,pt(c,a));x0+=q
        else:s.c.drawString(t,x0,y,f,pt(c,a))
    def line(s,a,b,c,al=1,w=4,dash=None,**k):
        p=pt(c,al,w,**k)
        if dash:p.setPathEffect(skia.DashPathEffect.Make(dash,0))
        s.c.drawLine(*a,*b,p)
    def arrow(s,a,b,c,al=1,w=7,hd=None):
        dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy)
        if L<2 or al<=0:return
        hd=hd or min(w*3.4,L*.6);ux,uy=dx/L,dy/L;e=(b[0]-ux*hd*.8,b[1]-uy*hd*.8);s.line(a,e,c,al,w)
        P=skia.Path();P.moveTo(*b);P.lineTo(b[0]-ux*hd-uy*hd*.55,b[1]-uy*hd+ux*hd*.55);P.lineTo(b[0]-ux*hd+uy*hd*.55,b[1]-uy*hd-ux*hd*.55);P.close();s.c.drawPath(P,pt(c,al))
    def glow(s,x,y,r,c,a=1,core=.35):
        if a<=.003:return
        s.c.drawCircle(x,y,r*3,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial((x,y),r*3,[col(c,a*.75),col(c,a*.22),col(c,0)],[0,.3,1])))
        s.c.drawCircle(x,y,r*core,pt(tuple(cl(v*.35+170,0,255) for v in c),a,blur=max(.6,r*.08)))
    def path(s,P,c,a=1,w=4,**k):
        if len(P)<2:return
        p=skia.Path();p.moveTo(*P[0]);[p.lineTo(*q) for q in P[1:]];d=k.pop('dash',None);q=pt(c,a,w,**k)
        if d:q.setPathEffect(skia.DashPathEffect.Make(d,0))
        s.c.drawPath(p,q)
def black():return np.zeros((H,W,3),np.uint8)
def mix(a,b,k):
    if k<=0:return a
    if k>=1:return b
    return (a.astype(np.float32)*(1-k)+b.astype(np.float32)*k+.5).astype(np.uint8)
def dim(a,k):return a if k>=1 else (a.astype(np.float32)*max(k,0)+.5).astype(np.uint8)
def rtau(tau):return 2*(max(tau,1e-4)/HZ)**(2/3)
SKY=(0.4,0.9,0.5)
def pov(tv,**k):
    lib.set_skyrot(dp(np.ascontiguousarray(_mm)))
    if 'sky' not in k and (k.get('rain')==0 or k.get('r',0)>9):k['sky']=.040
    return frame(seed=int(tv*FPS)%997,**k)
import eng
def _sk(off=R(5),roll=R(35)):
    a=.17;v=np.array([math.cos(a),0,math.sin(a)]);n=np.array([-math.sin(a),0,math.cos(a)]);e=np.cross(n,v) # overhead basis
    g=np.array([math.cos(off),math.sin(off)*.5,math.sin(off)*.8]);g/=np.linalg.norm(g);k=np.array([0,0,1.]);u=k-g*(k@g);u/=np.linalg.norm(u);w=np.cross(u,g);u2=u*math.cos(roll)+w*math.sin(roll);w2=np.cross(u2,g)
    return np.outer(g,v)+np.outer(u2,n)+np.outer(w2,e)
_mm=_sk()
# ---------- 1 open
def s1(t):
    tau=HZ+TC1-t;r=rtau(tau)
    p=key(t,[(0,27),(TC1+3,33),(T1,52)]);f=key(t,[(0,90),(T1,104)])
    im=pov(t,r=r,lat=.17,pitch=R(p),roll=R(key(t,[(0,-5),(T1,5)])),fov=R(f),expo=key(t,[(0,1.25),(T1,1.0)]),t=tau*-.0472,fade=ss(0,1.6,t)*(1-ss(T1-.12,T1,t)))
    c=Cv(im)
    a=win(t,.35,4.9,.7,.8);c.text(1280,960,'FALLING INTO A BLACK HOLE',104,WHITE,a,400,track=15)
    a=win(t,S['a3']+1.0,T1-.5,.3)
    if a>0:
        c.text(W/Q/2,1270,'YOU CROSSED THE EDGE',30,DIM,a,500,track=6);c.text(W/Q/2,1345,f'{t-TC1:.1f} seconds ago',64,WHITE,a,400)
    return c.out()
# ---------- title + static beauty
def beauty(t,r0=70,r1=52,d=10,lat=.13,expo=1.5,fade=1,yaw=0,pitch=0,f=46,tt=None,roll=-7):
    r=r0+(r1-r0)*cl(t/d);return pov(t,r=r,lat=lat,rain=0,fov=R(f),yaw=R(yaw),pitch=R(pitch),expo=expo,t=(tt if tt is not None else t)*9,fade=fade,roll=R(roll))
def s_title(t):
    x=t-T_title;im=beauty(x,74,60,8,expo=2.3,fade=ss(.5,1.8,x)*(1-ss(6.2,6.9,x)),pitch=3.5);c=Cv(im);a=win(x,.9,4.7,.8,.6)
    c.text(1280,1195,'What would you actually see?',84,WHITE,a,400)
    return c.out()
# ---------- astronaut
def astro(c,x,y,h,a=1,sy=1,sx=1,rot=0,tint=0):
    # feet at y+h/2 ; h = unstretched height
    k=c.c;k.save();k.translate(x,y);k.rotate(rot);k.scale(sx,sy);k.scale(h/200,h/200)
    if a<1:k.saveLayerAlpha(skia.Rect(-120,-140,120,140),int(255*cl(a)))
    A=(226,231,240);B=(168,178,198);C=(118,128,150)
    rr=lambda x0,y0,w,hh,r,co:k.drawRoundRect(skia.Rect(x0,y0,x0+w,y0+hh),r,r,pt(co))
    rr(-38,-48,76,72,14,C)
    def limb(P,w,co):c.path(P,co,1,w)
    limb([(-13,30),(-17,62),(-16,86)],23,B);limb([(13,30),(17,62),(16,86)],23,A)
    rr(-31,84,29,15,7,C);rr(3,84,29,15,7,C)
    limb([(-27,-32),(-45,-6),(-42,20)],19,B);limb([(27,-32),(45,-6),(42,20)],19,A)
    rr(-30,-46,60,84,20,A);rr(-16,-18,32,22,5,B);k.drawCircle(-6,-7,3.2,pt(RED));k.drawCircle(4,-7,3.2,pt(TEAL))
    k.drawCircle(0,-70,30,pt(A));k.drawRoundRect(skia.Rect(-21,-86,21,-55),15,15,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(-20,-88),(20,-54)],[col((255,214,130)),col((120,62,30))])))
    c.path([(-13,-78),(-4,-82)],(255,250,235),.85,4)
    if a<1:k.restore()
    k.restore()
_bg={}
def starbg(expo=1.0,lon=0):
    kk=(expo,lon)
    if kk not in _bg:_bg[kk]=pov(0,r=400,rain=0,pitch=R(180),lat=.1,lon=lon,fov=R(60),disc=0,expo=expo,sky=.022,star=40)
    return _bg[kk]
def hole(c,x,y,r,a=1,rim=1,co=(255,196,130)):
    if r<1:return
    p=skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial((x,y),r*1.5,[col(co,0),col(co,.55*a*rim),col(co,.12*a*rim),col(co,0)],[.655,.675,.76,1]));c.c.drawCircle(x,y,r*1.5,p)
    c.c.drawCircle(x,y,r,pt((0,0,0),a));c.c.drawCircle(x,y,r*1.004,pt((255,232,205),a*rim*.9,max(2,min(6,r*.012))))
# ---------- 2 choose
def s2a(t): # small hole
    x=(t-Tb2)/(Tb3-Tb2);tt=t-Tb2
    im=pov(t,r=key(x,[(0,130),(1,62)]),rain=0,lat=.3,disc=0,fov=R(30),pitch=R(8.6),expo=1.3,sky=.035,fade=ss(0,.6,tt)*(1-ss(Tb3-Tb2-.4,Tb3-Tb2,tt)),lon=2.6);c=Cv(im)
    fa=ss(0,.6,tt)*(1-ss(Tb3-Tb2-.4,Tb3-Tb2,tt))
    p=ss(2.6,Tb3-Tb2-.6,tt);y=key(tt,[(0,250),(2.5,330),(Tb3-Tb2,560)]);st=1+5.0*p**2.6;sx=1/st**.5
    hh=230;top=y-hh*.5;ce=top+hh*st*.5
    gone=ss(.80,1,p)
    astro(c,1280,ce,hh,fa*(1-gone),st,sx)
    if gone>0:
        for i in range(90):
            u=((i*.618)%1);yy=top+hh*st*u+(i*37%23)*gone*6;c.glow(1280+math.sin(i*2.4)*22*sx*(1+gone),yy,5+3*(i%3),(235,225,215),fa*gone*(1-.6*ss(.93,1,p)),.5)
    al=fa*win(tt,2.2,9.4,.5,.6);g=1+5*p
    c.arrow((1420,top+30),(1420,top+30+34+26*p),TEAL,al,9);c.arrow((1420,top+hh*st-40),(1420,top+hh*st-40+60*g**.95),RED,al,13)
    c.text(1465,top+58,'pull on your head',42,TEAL,al,400,'l');c.text(1465,top+hh*st-10,'pull on your feet',42,RED,al,400,'l')
    b=fa*ss(.5,1.1,tt);c.text(2410,1305,'stretch not to scale',38,DIM,b*ss(3.5,4.2,tt),400,'r');c.text(150,1240,'10 SUNS',30,DIM,b,500,'l',track=6);c.text(150,1305,'59 km across',56,WHITE,b,400,'l')
    return c.out()
def s2b(t): # giant scale
    tt=t-Tb3;im=dim(starbg(1.2,.8),.55*ss(0,.5,tt));c=Cv(im)
    zz=S['b4']-Tb3
    z=ss(.2,2.2,tt);small=150*math.exp(-z*math.log(150/2.5));z2=ss(zz+.7,zz+2.8,tt)
    bx=1500+2600*(1-ss(.7,3.0,tt))**2;Rr=470*math.exp(z2*math.log(9000/470));top=230+(1120-230)*ss(.35,1,z2);bx+=(1280-bx)*z2;a0_=1-ss(T3-Tb3-.5,T3-Tb3,tt)
    for w,o in((.60,.05),(.32,.08),(.14,.14),(.05,.3)):
        w*=min(Rr,900);c.c.drawCircle(bx,top+Rr,Rr,pt((255,190,120),a0_*o,w,add=True,blur=w*.4))
    c.c.drawCircle(bx,top+Rr,Rr,pt((0,0,0),a0_));c.c.drawCircle(bx,top+Rr,Rr,pt((255,232,205),a0_,6))
    q=1-ss(zz+.4,zz+.9,tt);hole(c,430,700,small,q,1);c.text(430,790 if small<40 else 700+small+80,'10-sun hole',46,DIM,q)
    if 1:
        c.text(150,1240,'4 MILLION SUNS',30,DIM,win(tt,1.8,zz+.9),500,'l',track=6);c.text(150,1305,'25 million km across',56,WHITE,win(tt,1.8,zz+.9),400,'l')
        a=win(tt,2.8,zz+.9);rs=470/18.24
        c.glow(760,700,rs*1.5,(255,190,90),a*.8,.1);c.c.drawCircle(760,700,rs,pt((255,214,130),a));c.text(760,790,'our Sun',42,GOLD,a)
    a=ss(zz+2.4,zz+3.1,tt)*(1-ss(T3-Tb3-.5,T3-Tb3,tt))
    if a>0:
        fy=key(tt,[(zz+1.6,470),(T3-Tb3,640)]);astro(c,1280,fy,330,a)
        c.arrow((1470,fy-130),(1470,fy-40),TEAL,a,11);c.arrow((1470,fy+70),(1470,fy+160),RED,a,11)
        b=a*ss(zz+2.9,zz+3.5,tt);c.text(1520,fy-70,'head',46,TEAL,b,400,'l');c.text(1520,fy+130,'feet',46,RED,b,400,'l')
        c.text(1280,1300,'the edge',50,GOLD,a)
    return c.out()
# ---------- 3 approach
def s3(t):
    x=(t-T3)/(T4-T3);r=62*(1-x)**1.0+11*x;r=62*math.exp(-x*math.log(62/10.5))
    fd=ss(0,1.0,t-T3)*(1-ss(T4-.5,T4,t))
    im=pov(t,r=r,lat=.135,rain=1,fov=R(key(x,[(0,52),(1,96)])),pitch=R(2),expo=key(x,[(0,2.3),(.6,1.7),(1,1.25)]),t=-r**1.5/2.12132,fade=fd,roll=R(key(x,[(0,-8),(1,-3)])))
    c=Cv(im)
    c.text(150,1335,'approach shown sped up',42,DIM,win(t,T3+1.5,T3+6,.6),400,'l')
    a=win(t,S['c2']+1.0,Tdg-.1,.4,.3)
    if a>0: c.text(1280,190,'What is this arch?',60,WHITE,a)
    a=win(t,S['c4']+.5,T4-.4,.5,.5)
    if a>0:
        ps=crit(r=r,rain=1);k=1280/math.tan(R(key(x,[(0,52),(1,96)]))/2);rad=k*math.tan(ps);cy=720+k*math.tan(R(2))
        c.text(1280,cy+16,'no light comes from here',46,DIM,a)
    return c.out()
_ray=None
def ray():
    global _ray
    if _ray is None:
        ro=17;al=R(180-8);lo,hi=5.2,16
        for _ in range(60):
            b=.5*(lo+hi);U,v=trace(b,ro,True,al,3000);u=U[-1] if len(U)==3001 else (9 if U[-1]>1 else -1)
            if u>1/11.: lo=b
            else: hi=b
        ph=R(8)+np.linspace(0,al,len(U));_ray=np.stack([np.cos(ph)/U,np.sin(ph)/U],1)
    return _ray
def s_dg(t):
    tt=t-Tdg;LN=Tdg2-Tdg;im=dim(starbg(1.0,2.0),.35);c=Cv(im);a=ss(0,.4,tt)*(1-ss(LN-.4,LN,tt));sc=74;ox,oy=1200,900
    X=lambda p:(ox+p[0]*sc,oy-p[1]*sc)
    for s in(-1,1):
        for w,o in((34,.12),(16,.3),(7,.95)):c.line(X((s*6,0)),X((s*15.5,0)),(255,170,90),a*o,w)
    c.c.drawCircle(ox,oy,2*sc,pt((0,0,0),a));c.c.drawCircle(ox,oy,2*sc,pt((255,225,190),a*.5,3))
    P=ray();E=X(P[0]);c.text(ox,oy+14,'black hole',36,DIM,a);c.text(X((-10.7,0))[0],oy+80,'gas behind the hole',42,(255,180,105),a);c.text(X((9.5,0))[0],oy+80,'gas in front',42,(255,180,105),a*.7)
    # eye
    ex,ey=E;c.c.drawCircle(ex+26,ey,24,pt(WHITE,a));c.c.drawCircle(ex+15,ey,11,pt((30,50,90),a));c.text(ex+26,ey-52,'you',46,WHITE,a)
    g=ss(.9,4.6,tt);n=len(P);i0=int((1-g)*(n-1));Q2=[X(p) for p in P[::-1][:max(2,n-i0)]][::12]+[X(P[i0])]
    if g>0:
        c.path(Q2,GOLD,a*.25,22,add=True);c.path(Q2,GOLD,a,6);h=X(P[i0])
        if g<1:c.glow(*h,20,GOLD,a)
    b=a*ss(4.7,5.6,tt)
    if b>0:
        d=P[0]-P[6];d=-d/np.hypot(*d);k=ss(4.7,6.0,tt)*17.5;q=P[0]+d*k;c.path([E,X(q)],WHITE,b*.9,5,dash=[18,16])
        if k>17:
            z=ss(5.9,6.5,tt)*a;h=X(P[0]+d*17.5);c.glow(*h,22,(255,170,90),z);c.text(h[0]-10,h[1]-56,'where it looks like it is',46,WHITE,z)
    return c.out()
# ---------- 4 friend
FO=dict(r=30,rain=0,lat=.15,lon=0,yaw=R(5),pitch=R(3.5));FF=54;VA=R(125) # faller lon offset
def fdir():
    # unit vec to faller's radial line; observer radial
    f=lambda la,lo:np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)])
    B=f(.15,0);F=f(.45,VA);al=math.acos(B@F);e=F-B*(B@F);e/=np.linalg.norm(e);E1=np.array([0,1,0.]);E2=np.array([-math.sin(.15),0,math.cos(.15)]);return al,e@E1,e@E2
_tab=None
def tab():
    global _tab
    if _tab is None:
        fn='/root/bh/assets/fr2.pkl'
        if os.path.exists(fn):_tab=pickle.load(open(fn,'rb'))
        else:
            al,_,_=fdir();ds=np.concatenate([np.geomspace(2000,.02,90)]);o=[]
            for d in ds:
                r=2*((HZ+d)/HZ)**(2/3);b,ps,g=connect(r,30,al,2500);o.append((d,r,ps,g,-d/21.18+connect.dT))
            _tab=np.array(o);pickle.dump(_tab,open(fn,'wb'))
    return _tab
def fpos(d):
    T=tab();ld=np.log(T[::-1,0]);r,ps,g=[float(np.interp(math.log(d),ld,T[::-1,j])) for j in(1,2,3)]
    al,e1,e2=fdir();h=math.hypot(e1,e2);v=np.array([-math.cos(ps),math.sin(ps)*e1/h,math.sin(ps)*e2/h])
    P_=FO['pitch'];y=FO['yaw'];f=np.array([-math.cos(P_),0,math.sin(P_)]);u=np.array([math.sin(P_),0,math.cos(P_)]);rr=np.cross(f,u);ff=f*math.cos(y)+rr*math.sin(y);r2=rr*math.cos(y)-f*math.sin(y)
    # note axes (rad,E1,E2) right-handed
    k=1280/math.tan(R(FF)/2);z=v@ff;return 1280+k*(v@r2)/z,720-k*(v@u)/z,g
# blink schedule: (video time, seconds-before-crossing, gap label)
def blinks():
    t0=T4+.8;B=[]
    d2=S['d2'];
    for i,tt in enumerate(np.arange(T4+1.0,d2+2.2,1.0)):d=800*math.exp(-i*.12);B.append((tt,d,fpos(d)[2]))
    B.append((S['d3']-.05,58,2));B.append((S['d3']+1.2,50,2));B.append((S['d4']+.15,8.7,10));B.append((S['d5']+.35,.93,60));return B
BL=blinks()
def tarr(d):
    T=tab();return float(np.interp(math.log(d),np.log(T[::-1,0]),T[::-1,4]))
def tint(g):
    b=eng._k[4];T=6500/g;x=(math.log(max(T,200))-math.log(200))/(math.log(2e7)-math.log(200))*2047;c=b[int(x)];c=c/(c.max()+1e-9);c=np.clip(c,0,1)**(1/2.2);return tuple(255*c)
def friend(t,fade=1):
    k=dict(FO);td=(tarr(dcur(t)) if t<Td8 else tarr(1.0))+.5*max(0,t-S['d6']) if t<Td8 else tarr(1.0)+t-Td8;im=pov(t,fov=R(FF),expo=1.8,t=td,fade=fade,**k);return im
def dcur(t):
    if t<S['d3']:return key(t,[(T4,900)]+[(b[0],b[1]) for b in BL if b[0]<S['d3']])
    return math.exp(key(t,[(b[0],math.log(b[1])) for b in BL if b[0]>=S['d3']-.1]+[(S['d6']+2,math.log(.3))]))
def s4(t):
    fd=ss(0,.7,t-T4)*(1-ss(Td8-.35,Td8,t));c=Cv(friend(t,fd));d=dcur(t);x,y,g=fpos(d)
    late=ss(S['d7']+.2,S['d7']+dur['d7']-.8,t);co=tint(min(1+(g-1)*.10,2.6)*(1+late*1.6));br=(1/(1+.012*g))*(1-late)
    a=fd*br*ss(.3,.9,t-T4)
    c.glow(x,y,13,co,a*.7,.6)
    last=None
    for b in BL:
        if b[0]<=t:last=b
    if last:
        z=math.exp(-(t-last[0])/.22);bx,by,_=fpos(last[1]);c.glow(x,y,14+60*z,co,a*z,.3)
        if z>.02:c.c.drawCircle(x,y,20+260*(t-last[0]),pt(co,a*z*.6,4))
    la=fd*win(t,T4+1.4,S['d3']-.4,.5);c.text(x+36,y-34,'you',50,WHITE,la,400,'l')
    c.text(2410,1345,'time-lapse: not every blink is shown',40,DIM,fd*win(t,T4+2.5,S['d3']+.2,.6),400,'r')
    # HUD
    h=fd*ss(S['d2']+1.6,S['d2']+2.4,t)*(1-ss(S['d7']-.1,S['d7']+.5,t))
    if h>0:
        c.text(150,1180,"YOUR FRIEND'S CLOCK",30,DIM,h,500,'l',track=6);c.text(150,1235,'time since the last blink',46,WHITE,h,400,'l')
        nx=[b for b in BL if b[0]>t]
        if last is None:v=0
        elif nx:u=(t-last[0])/(nx[0][0]-last[0]);v=nx[0][2]*u
        else:
            u=t-last[0];v=60 if False else (math.exp(u*2.05)-1)
        ff=[b for b in BL if b[0]<=t];hold=ff and len(ff)>1 and t-last[0]<.75 and last[0]>=S['d3']-.1
        if hold and nx or (hold and last is BL[-1]):v=last[2]
        if v<100:s=f'{v:.1f} s' if v<9.95 else f'{v:.0f} s'
        elif v<3600:s=f'{v/60:.0f} min'
        elif v<86400*2:s='1 hour' if v<5400 else f'{v/3600:.0f} hours'
        elif v<3.15e7:s=f'{v/86400:.0f} days'
        else:s=f'{v/3.15e7:,.0f} years'
        c.text(150,1345,s,96,GOLD if (hold) else TEAL,h,400,'l')
    m=fd*win(t,S['d7']+.8,Td8,.6);c.text(x+60,y-70,'the last anyone sees of you',44,DIM,m)
    return c.out()
def s4b(t):
    tt=t-Td8;tau=HZ+2.0-tt;r=rtau(tau);im=pov(t,t=-tau*.0472,r=r,lat=.17,pitch=R(16),roll=R(3),fov=R(92),expo=1.1,fade=ss(0,.35,tt)*(1-ss(T5-.4,T5,t)));c=Cv(im)
    a=win(tt,.2,T5-Td8-.3,.3);c.text(150,1240,'YOUR WATCH',30,DIM,a,500,'l',track=6);c.text(150,1335,f'{12*0+tt:04.1f} s',88,WHITE,a,400,'l');c.text(150+300,1335,'still ticking normally',46,DIM,a,400,'l');return c.out()
# ---------- 5 river
SC=112.;CX,CY=900,740
rng=np.random.default_rng(2);NPp=3400;SM=24**1.5;s0=rng.random(NPp)*SM;pa=rng.random(NPp)*2*math.pi;pw=rng.random(NPp)
VR=1.55 # M per second of video
def proj(x,y,zoom=1):
    k=1/(1+y*-.022);return CX+x*SC*k*zoom,CY-y*SC*.62*k*zoom
def rfall(r,dT):
    s=r**1.5-1.5*math.sqrt(2)*dT;return s**(2/3) if s>0 else 0
_gr=None
def rbg():
    global _gr
    if _gr is None:
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32);x=(xx/Q-1000)/1700;y=(yy/Q-CY)/1100;d=np.sqrt(x*x+y*y);g=np.exp(-d*1.6)[...,None]
        _gr=np.clip(np.array([3,6,16])+g*np.array([14,40,92])+np.random.default_rng(0).normal(0,.7,(H,W,1)),0,255).astype(np.uint8)
    return _gr
_tg=np.arange(T5-1,END+1,1/96.);_rt=np.array([VR*(1-.5*win(x,S['e7']-.3,S['e8']-.2,.8,.8)) for x in _tg]);_Tg=np.concatenate([[0],np.cumsum((_rt[1:]+_rt[:-1])/2/96.)])
def RT(t):return float(np.interp(t,_tg,_Tg))
def ltr(t0,r0,t): # outward light in river: dr/dT=1-beta
    r=r0;n=max(1,int((t-t0)*60));h=(RT(t)-RT(t0))/n
    for _ in range(n):
        r+=h*(1-math.sqrt(2/max(r,.05)))
        if r<.15:return 0
    return r
def light(c,r,a,ang=0,lab=None):
    if r<=.2 or a<=0:return
    x,y=proj(r*math.cos(ang),r*math.sin(ang));c.path([(x-86,y),(x-8,y)],GOLD,a*.35,10,add=True);c.glow(x,y,21,GOLD,a)
    c.path([(x+24,y-13),(x+39,y),(x+24,y+13)],GOLD,a,6)
    if lab:c.text(x,y-60,lab,54,GOLD,a)
def rcam(t):
    global SC,CX
    SC=key(t,[(S['e1'],100),(S['e2'],125),(S['e3']-1.2,135),(S['e3']+.6,250),(S['e8']-.6,265),(S['e8']+1.4,150),(T6,140)]);CX=key(t,[(S['e2'],900),(S['e3']-1.2,800),(S['e3']+.6,760),(S['e8']-.6,760),(S['e8']+1.4,420)])
    if t>T7:SC=250;CX=1280-SC*.9
def river(t,amt=1,fade=1,ring=0):
    rcam(t);c=Cv(rbg());zs=(SC/112)**.6;T=RT(t);k=1.5*math.sqrt(2)
    for br in range(3):
        P=[skia.Path() for _ in range(3)]
        for i in range(br,NPp,3):
            s=(s0[i]-k*T)%SM;r=s**(2/3)
            if r<.35:continue
            r2=(s+k*.36)**(2/3);ca,sa=math.cos(pa[i]),math.sin(pa[i]);q=P[0 if r<2.6 else 1 if r<7 else 2];q.moveTo(*proj(r*ca,r*sa));q.lineTo(*proj(r2*ca,r2*sa))
        for j,(q,o) in enumerate(zip(P,(.85,.6,.34))):c.c.drawPath(q,pt((150,200,255) if j==0 else BLUE,o*(.6+.25*br)*amt,(2.2+br*.9)*zs,add=True))
    x,y=proj(0,0);c.c.save();c.c.translate(x,y);c.c.scale(1,.62);c.c.drawCircle(0,0,1.25*SC,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((0,0),1.25*SC,[col((0,0,0),1),col((0,0,0),.95),col((0,0,0),0)],[0,.45,1])));c.c.restore()
    if ring>0:
        n=[proj(2*math.cos(u),2*math.sin(u)) for u in np.linspace(-math.pi*ring,math.pi*ring,140)];c.path(n,(255,240,220),.25,20,add=True);c.path(n,WHITE,1,5)
    return c
def s5(t):
    ring=ss(S['e4']+.1,S['e4']+1.8,t);c=river(t,ring=ring);fd=ss(0,.8,t-T5)*(1-ss(T6-.6,T6,t))
    # current arrows
    a=win(t,S['e1']+2.4,S['e2']+.2,.6)
    for r,l in((11.5,'slow'),(6.6,'faster'),(3.3,'faster still')):
        d=a*ss(S['e1']+2.4+(11.5-r)*.33,S['e1']+3.0+(11.5-r)*.33,t);v=math.sqrt(2/r);x,y=proj(r,0);c.arrow((x+140*v,y),(x-140*v,y),WHITE,d,9);c.text(x,y-48,l,54,WHITE,d)
    e=S['e2'];a=win(t,e+.9,S['e3']-.1,.4)
    light(c,ltr(e+.9,5.2,t),a,0,'light')
    e=S['e3'];a=win(t,e-.1,S['e4']-.1,.4);light(c,ltr(e-.1,2.32,t),a,0,'light')
    e=S['e4'];a=win(t,e+.4,S['e6']-.1,.5)
    if a>0:
        light(c,2+.012*math.sin(t*9),a,0);x,y=proj(2,0);q=a*ss(e+2.2,e+2.9,t);c.arrow((x+100,y+90),(x+250,y+90),GOLD,q,9);c.text(x+275,y+106,'light, outward',54,GOLD,q,400,'l');q=a*ss(e+1.0,e+1.7,t);c.arrow((x+250,y+170),(x+100,y+170),(170,210,255),q,9);c.text(x+275,y+186,'river, inward',54,(170,210,255),q,400,'l')
    q=win(t,S['e5']+.7,S['e7']+2.5,.5);x,y=proj(0,2);c.text(x,y-60,'EVENT HORIZON',54,WHITE,q,500,track=8)
    e=S['e6'];a=win(t,e+.0,S['e7']+.2,.3,.3);light(c,ltr(e+.35,1.66,max(t,e+.35)),a,0)
    # drifting astronaut
    e=S['e7'];t0=e+.4;tcr=e+5.0
    k=1.5*math.sqrt(2);sp=.55
    if t>t0 and t<S['e8']+.3:
        s=2**1.5+k*(RT(tcr)-RT(t));r=s**(2/3) if s>0 else 0;an=.0
        if r>.5:
            x,y=proj(r,0);a=win(t,t0,S['e8']+.2,.5,.4)*ss(.5,1.1,r);astro(c,x,y-40,250*cl(.55+.45*ss(.3,2.2,r)),a,1,1,rot=-8+t*3%360*0)
            z=win(t,tcr-.05,tcr+1.9,.25,.5);c.text(x+40,y+190,'nothing special here',56,WHITE,z)
    # e8 : flashes, friend
    e=S['e8'];a=win(t,e,T6,.5)
    if a>0:
        fx,fy=proj(12.4,0);c.c.drawCircle(fx+26,fy,24,pt(WHITE,a));c.c.drawCircle(fx+15,fy,11,pt((20,70,70),a));c.text(fx+20,fy-52,'your friend',44,TEAL,a)
        for i,r0 in enumerate((5.4,3.3,2.55,2.2,2.07,2.02)):
            r=ltr(e,r0,t);f=a*(1-ss(11.4,12.2,r));light(c,r,f*(1-.08*i),0)
    return dim(c.out(),fd)
# ---------- 6 real time
def s6(t):
    tau=max(T7-t,1/48.);r=rtau(tau);u=t-TC2
    p=key(u,[(-7,24),(-1,28),(3.4,33),(6.0,152),(8.8,158),(13.2,74),(20,79),(28,90)])
    f=key(u,[(-7,88),(0,92),(6,96),(10,96),(14,106),(20,112),(28.2,122)])
    # eye adapts: dimmer sky overhead inside
    ex=key(u,[(-7,1.2),(3.6,1.05),(6.0,15),(8.8,16),(12.6,1.3),(20,1.1),(26,1.0),(27.8,1.1),(28.2,3.5)])
    im=pov(t,r=r,lat=.17,pitch=R(p),fov=R(f),roll=R(key(u,[(-7,-4),(4,0),(14,-7),(28,3)])),expo=ex,t=-tau*.0472,fade=ss(0,1.0,t-T6))
    if u>HZ-.5: # last instants: overexpose
        pass
    c=Cv(im);g=1
    if u<0:
        a=ss(-5.5,-4.9,u);c.text(1280,1262,'REAL TIME',30,DIM,a,500,track=6);c.text(1280,1345,f'edge in {max(-u,0):.1f} s',64,WHITE,a)
    else:
        c.text(1280,1262,'TIME LEFT',30,GOLD if u<1 else DIM,1,500,track=6);c.text(1280,1352,f'{max(tau,0):.1f} s',80,GOLD if u<1.2 else WHITE,1)
    a=win(u,5.4,9.6,.6);c.text(1280,180,'looking back the way you came',48,WHITE,a)
    return c.out()
# ---------- 7 end
def s7(t):
    c=Cv(black());a=0
    if t<T8:return c.out()
    if t<S['g2']-.5:
        tt=t-T8;f=ss(0,2.0,tt)*(1-ss(S['g2']-1.0,S['g2']-.5,t));im=beauty(tt,26,30,9,lat=.10,f=60,expo=1.0,fade=f*.8);c=Cv(im);c.text(1280,752,'?',110,WHITE,win(t,S['g1']+1.4,S['g2']-.6,.8)*.9,300);return c.out()
    if t<S['g3']-.2:
        tt=t-S['g2']+.5;return beauty(tt,60,66,6,lat=.16,fade=ss(0,.6,tt)*(1-ss(S['g3']-.6,S['g3']-.2,t)),expo=1.5,pitch=0,f=50)
    if t<S['g4']-.35:
        g=S['g3'];sp=g+2.35
        if t<sp-.0:
            tau=HZ+1.3-(t-g+.2);im=pov(t,t=-tau*.0472,r=rtau(tau),lat=.17,pitch=R(18),fov=R(92),expo=1.15,fade=ss(-.2,.3,t-g));c=Cv(im);c.text(150,1335,'what you see',56,WHITE,win(t,g,sp,.4,.2),400,'l');return c.out()
        im=friend(t,ss(0,.3,t-sp)*(1-ss(S['g4']-.7,S['g4']-.35,t)));c=Cv(im);x,y,_=fpos(1.0);q=1-ss(sp+.8,S['g4']-.8,t);c.glow(x,y,20,tint(1.9+1.4*(1-q)),q*ss(0,.3,t-sp),.5);c.text(150,1335,'what your friend sees',56,TEAL,win(t,sp,S['g4']-.4,.3,.3),400,'l');return c.out()
    g=S['g4'];e=g+dur['g4']
    if t<e+.3:
        c=river(t,ring=1);T0=g+1.0;
        r=2+0.0*t;light(c,2+.012*math.sin(t*9),ss(g+.2,g+.8,t),0);x,y=proj(0,2);c.text(x,y-60,'THE POINT OF NO RETURN',44,WHITE,win(t,g+2.6,e+.3,.5,.3),500,track=8)
        return dim(c.out(),ss(-.35,.2,t-g)*(1-ss(e-.1,e+.3,t)))
    tt=t-e-.3;f=ss(0,1.0,tt)*(1-ss(END-1.0,END-.05,t));im=beauty(tt,52,60,6,fade=f*.9,pitch=4.5);c=Cv(im)
    a=ss(.8,1.6,tt)*(1-ss(END-1.0,END-.1,t));c.text(1280,1175,'Every view of the black hole was computed ray by ray from Einstein’s equations.',42,WHITE,a);c.text(1280,1240,'Simplified: a black hole that doesn’t spin, a calm, visible disc of gas, the night sky as seen from Earth, and no deadly radiation.',36,DIM,a);return c.out()
def frame_at(t):
    if t<T1:return s1(t)
    if t<Tb2:
        return s_title(t)
    if t<Tb3:return s2a(t)
    if t<T3:return s2b(t)
    if t<Tdg:
        return s3(t)
    if t<Tdg2:return s_dg(t)
    if t<T4:return s3(t)
    if t<Td8:return s4(t)
    if t<T5:return s4b(t)
    if t<T6:return s5(t)
    if t<T7:return s6(t)
    return s7(t)
