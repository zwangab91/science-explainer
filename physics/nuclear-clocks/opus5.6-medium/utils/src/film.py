import numpy as np,os,json
from gl3 import *
import sets as S
LOW=False;R_=json.load(open('results.json'));SV=np.load('cache/servo.npz')
VI=np.array([.55,.22,1.45]);tVI=(.80,.68,1.);RD=np.array([1.4,.16,.07]);tRD=(1.,.55,.42);GO=np.array([1.3,.72,.16]);tGO=(1.,.82,.45);tBL=(.60,.84,1.);BLU=np.array([.18,.55,1.2]);TIT=(1,.96,.90)
def pt(fn,z=1.):
    s=(960,540) if LOW else (1440,810);im,c=fn(*s,2 if LOW else None);put(im,z);fb.use();add();return c
SPP=lambda s,n:n if s is None else max(s,2)
def fd(t,a,b,i=.45,o=.35): return ss(a,a+i,t)*(1-ss(b-o,b,t))
BI=ctx.program(vertex_shader='#version 330\nin vec3 p;in vec4 c;out vec2 E;flat out vec4 C;void main(){E=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;C=c;vec2 u=p.xy+E*p.z;gl_Position=vec4(u.x/960.-1.,1.-u.y/540.,0,1);}',fragment_shader='''#version 330
in vec2 E;flat in vec4 C;out vec4 o;void main(){float r=length(E);if(r>1.)discard;float z=sqrt(1.-r*r);vec3 N=vec3(E.x,-E.y,z);float d=max(dot(N,normalize(vec3(-.5,.65,.6))),0.);float A=smoothstep(1.,.9,r)*C.a;vec3 k=C.rgb*(.10+.42*d+.55*pow(1.-z,2.5))+vec3(1)*pow(max(dot(reflect(vec3(0,0,-1),N),normalize(vec3(-.5,.65,.6))),0.),40.)*.4;o=vec4(k*A,A);}''')
bb=ctx.buffer(reserve=1<<20,dynamic=True);bva=ctx.vertex_array(BI,[(bb,'3f 4f /i','p','c')])
def balls(xy,r,col,a):
    xy=np.atleast_2d(xy);n=len(xy);v=np.concatenate([xy,np.broadcast_to(r,(n,))[:,None],np.broadcast_to(col,(n,3)),np.broadcast_to(a,(n,))[:,None]],1);bb.orphan();bb.write(v.astype('f4').tobytes());bva.render(moderngl.TRIANGLE_STRIP,4,instances=n)
def fmt(x): return f'{int(round(x)):,}'
def plate(x,y,w,h,a): # dark soft band behind words over pictures
    if a>.01: fill(np.array([[x-w/2,y-h/2],[x+w/2,y-h/2]],float),np.array([[x-w/2,y+h/2],[x+w/2,y+h/2]],float),(0,0,0),a)
# ------------------------------------------------ 1 crystal, title
def s_cry(t,f):
    a,b=0,q('b1')-.1;u=ss(-3,b,t);T=win(t,q('a2',1)+.25,b-.25,.9,.5);g=.15+.85*ss(q('a1',3)-.2,q('a1',4)+.6,t);g*=1+.10*np.sin(t*2.6)
    pt(lambda W,H,s:S.crystal_set(u,g*.72,W,H,SPP(s,5),f,0,1-.45*T))
    A=win(t,q('a1',1)+.1,q('a1',2)+2.2);text('Beijing’s crystal: 1.1 mm wide, 4.9 mm long',960,975,34,'i',tW,A,'m')
    text('wooden match',1500,450,30,'i',tW,A,'m')
    text('calcium fluoride with a trace of thorium',960,975,34,'i',tW,win(t,q('a1',3),q('a2')-.1),'m')
    text('glow added; real nuclear light is invisible ultraviolet',960,1035,24,'i',tG,win(t,q('a1',3),q('a2')-.1),'m')
    text('Nuclear Clocks',960,235,150,'cb',TIT,T,'m',2);return dict(expo=1.1,fade=ss(.1,1.4,t)*(1-ss(b-.35,b,t)))
# ------------------------------------------------ 2 pendulum. drawn slowed so that both periods can be compared
PA=.20
def pphase(t): # cold: one full swing in 2.6 s; hot: 4 % slower on screen (real: 0.006 %)
    h=q('b2',1)+.6;x=np.arange(q('b1')-1,t+.0001,1/240);w=2*np.pi/2.6*(1-.12*np.array(ss(h,h+1.5,x)));return float(w.sum()/240)
def s_pend(t,f):
    a,b=q('b1')-.1,q('c1')-.1;p0=pphase(t-1/60);p1=pphase(t);th=PA*np.sin(p1);h=ss(q('b2',1)+.3,q('b2',1)+2,t)
    pt(lambda W,H,s:S.pend_set(th,W,H,SPP(s,4),f,(t-a)/(b-a),PA*np.sin(p0)))
    n=int((p1-pphase(q('b1',1)+.6))/np.pi+.5) if t>q('b1',1)+.6 else 0
    A=win(t,q('b1',1)+.3,b-.2);text('swings',1590,470,34,'i',tG,A,'m');text(str(max(n,0)),1590,560,92,'im',tW,A,'m')
    B=win(t,q('b2',1)+.5,b-.2);text('10 °C warmer:',1590,680,30,'i',tRD,B,'m');text('5 seconds a day slow',1590,724,34,'im',tW,B,'m');text('steel rod; slowing exaggerated here',1590,766,24,'i',tG,B,'m')
    if h>.01: fill(np.array([[0,0],[1920,0]],float),np.array([[0,1080],[1920,1080]],float),np.array([.085,.022,.0])*h*.5,0.)
    return dict(expo=1.25,fade=fd(t,a,b))
# ------------------------------------------------ 3 light, atom, atomic clock
rgA=np.random.default_rng(3);NA=1500;_s=rgA.normal(size=(NA,3));_s/=np.linalg.norm(_s,axis=1)[:,None];_rr=rgA.gamma(6,1/6,NA);_w=rgA.normal(size=(NA,3));_w/=np.linalg.norm(_w,axis=1)[:,None]
def cloud(cx,cy,r,t,up=0.,ex=(0,0),a=1.,col=BLU): # electron cloud as moving dots; up: excited, swollen shape
    an=t*.9*(1.3-.3*_rr)+0;p=_s*np.cos(an)[:,None]+np.cross(_w,_s)*np.sin(an)[:,None];p=p*_rr[:,None];p=p*(1+up*np.array([-.12,.45,0]));xy=np.stack([cx+p[:,0]*r+ex[0]*_rr**2*r,cy-p[:,1]*r+ex[1]*_rr**2*r],1)
    c=col*(1-up)+np.array([1.2,.45,.25])*up;dots([[cx,cy]],r*2.3,c*.13*a,2);dots(xy,r*.034+2.2,c*(.30+.22*p[:,2:3])*a,2);dots([[cx,cy]],7,np.array([1.4,1.2,1.0])*a,2)
def wave(x0,x1,y,lam,ph,amp,col,wd=3.,a=1.):
    x=np.linspace(x0,x1,500);e=np.clip((x-x0)/120,0,1)*np.clip((x1-x)/30,0,1);c=np.asarray(col)*(e*a)[:,None];Y=y+amp*np.sin(2*np.pi*(x-x0)/lam-ph);line(np.stack([x,Y],1),c,wd);line(np.stack([x,Y],1),c*.12,wd*5)
def tune(t): # laser setting relative to the atoms' beat, in line widths: drifts, is tuned in, is held
    c0,c1=q('c2')-.1,q('c2',2)
    dr=-2.6+.9*np.sin(t*1.3)+.35*np.sin(t*2.9);x=kf(t,(c0,0),(c1+.2,0),(c1+1.5,1));y=dr*(1-x)
    hop=1-ss(c0+1.0,c0+1.6,t)*(1-ss(q('c2',1)+3.2,q('c2',1)+3.9,t));sw=kf(t,(c0,-2.6),(q('c2',1)+1.6,2.7),(q('c2',1)+4.2,-2.4));k=ss(c0,c0+.6,t)*(1-ss(c1-.3,c1+.2,t));return y*(1-k)+sw*k
def s_atom(t,f):
    clear();a,b=q('c1')-.15,q('d1')-.1;c2=q('c2')-.1;m=float(ss(c2-.3,c2+.7,t));dl=float(tune(t)) if t<q('c3') else 0.;xs=np.arange(a,t,1/60);dd=np.array([float(tune(x)) for x in xs]) if len(xs)<1500 and t<c2+13 else np.zeros(1);ph=9.*(t-a)+.30*dd.sum()/60*9
    c3=q('c3',2);fld=float(ss(c3-.2,c3+.5,t));resp=1/(1+4*dl*dl)*m
    lam=(150*(1-m)+95*m)/(1+.11*dl);X1=1960*(1-m)+1170*m;y=440*(1-m)+350*m;off=1-ss(q('c3')-.3,q('c3')+.3,t)
    wave(-60,X1,y,lam,ph,(120*(1-m)+52*m),RD,3.6,off*(1-.0*m))
    text('light',300,y-200,40,'i',tRD,win(t,q('c1',1)-.1,c2),'m');text('429 trillion swings a second',960,760,46,'im',tW,win(t,q('c1',2)+.3,q('c1',3)-.1),'m');text('the red laser of a strontium clock; other clocks use other colors',960,815,28,'i',tG,win(t,q('c1',2)+.3,q('c1',3)-.1),'m');text('drifting',960,770,46,'i',tRD,win(t,q('c1',3)+.2,c2+.2),'m')
    if m>0:
        e=np.array([np.cos(t*1.1)*.10+.05*np.sin(t*2.7),np.sin(t*1.7)*.09])*fld;cloud(1330,350,105,t,resp*(.5+.5*np.sin(t*7)**2)*off if off>0 else 0,e,m)
        text('electrons',1500,190,30,'i',tBL,win(t,q('c2',1),q('c2',2)),'l');text('nucleus',1500,365,28,'i',tW,win(t,q('c3',1),c3),'l');text('electrons, on the outside',1500,190,30,'i',tBL,win(t,q('c3',1),c3-.1),'l')
        if fld>0:
            for i in range(9):
                xx=1040+i*75;yy=350+230*np.sin(i*1.9);an=t*.9+i*.35;arrow((xx-28*np.cos(an),yy-28*np.sin(an)),(56*np.cos(an),56*np.sin(an)),np.array([.45,.9,.35])*fld*.8,2.2,14)
            text('stray fields',1040,95,30,'i',(.65,.95,.55),fld*(1-ss(b-.5,b-.2,t)),'m')
        # dial
        cx,w,Y,h=760,560,800,190;P=np.linspace(-4,4,400);sh=(e[0]*2.6+.45*ss(q('c3',2)+2.0,q('c3',2)+2.7,t)) if fld>0 else 0.;x=cx+P/4*w;yv=Y-h/(1+4*(P-sh)**2)
        am=m;fill(np.stack([x,yv],1),np.stack([x,np.full_like(x,Y)],1),BLU*.10*am,0.);line(np.stack([x,yv],1),BLU*.9*am,2.4);line([[cx-w,Y],[cx+w,Y]],np.array([.25,.32,.42])*am,1.2)
        if fld>.01: x2=cx+P/4*w;line(np.stack([x2,Y-h/(1+4*P**2)],1),np.array([.3,.34,.4])*.5*fld,1.4)
        lx=cx+dl/4*w;line([[lx,Y+18],[lx,Y-h-24]],RD*.8*off*am,2.4);dots([[lx,Y-h*resp]],14,(RD+.3)*off*am,2)
        text('how strongly the atoms respond',cx,Y-h-48,28,'i',tBL,am*win(t,c2,q('c3')+30),'m');text('swings per second',cx,Y+50,28,'i',tG,am,'m');text('laser',lx+16,Y-h-2,28,'i',tRD,am*off*(1-ss(q('c2',2)+1.2,q('c2',2)+1.6,t)),'l')
        ct=q('c2',2)+2.9;u=np.clip((t-ct)/2.6,0,1);A=win(t,ct-.1,q('c3')+.2);text(fmt(429228004229873*u),1130,Y+155,64,'im',tW,A,'r');text('waves',1160,Y+155,40,'i',tG,A,'l');text('=  1 second',1290,Y+155,40,'i',tW,A*float(ss(ct+2.55,ct+2.8,t)),'l')
        text('strontium atoms',1330,615,28,'i',tG,win(t,c2+.6,q('c3')),'m')
        text('shifts hugely exaggerated',cx,Y+110,24,'i',tG,win(t,c3,b-.1),'m')
    return dict(fade=fd(t,a,b))
# ------------------------------------------------ 4 into the atom: density of a thorium atom from Slater's rules
def slater():
    g=[(1,1,2),(2,2,8),(3,3,8),(3,3,10),(4,3.7,8),(4,3.7,10),(4,3.7,14),(5,4,8),(5,4,10),(6,4.2,8),(6,4.2,2),(7,4.3,2)];grp=['sp','sp','sp','d','sp','d','f','sp','d','sp','d','sp'];r=np.geomspace(1e-15,2e-9,1400);rho=np.zeros_like(r)
    for i,(n,ns,N) in enumerate(g):
        s=(N-1)*(.30 if n==1 else .35)
        for j in range(i): s+=g[j][2]*(.85 if grp[i]=='sp' and g[j][0]==n-1 else 1.)
        z=(90-s)/ns/5.29177e-11;p=r**(2*ns-2)*np.exp(-2*z*r);p/=np.trapezoid(p*4*np.pi*r*r,r);rho+=N*p
    b=np.geomspace(1.2e-15,9e-10,700);I=[]
    for x in b: z=np.concatenate([[0],np.geomspace(x*1e-3,1.5e-9,700)]);I.append(2*np.trapezoid(np.interp(np.sqrt(x*x+z*z),r,rho),z))
    return b,np.array(I)
if not os.path.exists('cache/sl.npz'): _b,_I=slater();np.savez('cache/sl.npz',b=_b,I=_I)
_z=np.load('cache/sl.npz');SB,SI=_z['b'],_z['I'];st_=ctx.texture((700,1),1,np.log(SI).astype('f4').tobytes(),dtype='f4');st_.filter=(moderngl.LINEAR,)*2;st_.repeat_x=False
AT=Pass('''uniform sampler2D s;uniform float lh,top,k,tm;float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+1.),f.x),f.y);}
void main(){vec2 q=(uv-.5)*vec2(3.5556,2.);float r=max(length(q),1e-4);float lr=log(r)+lh;float u=(lr-(%f))/(%f);float v=texture(s,vec2(clamp(u,0.,1.),.5)).r;float d=exp((v-top)*.62);vec2 e=q/r;float g=.50+.55*n(e*3.2+vec2(lr*3.1,lr*2.3)+tm*.2)+.46*n(e*9.+vec2(lr*5.,-lr*4.))+.12*n(e*24.+vec2(-lr*10.,lr*12.));d=min(d,1.15)*g*smoothstep(-34.8,-28.,lh)*(.55+.45*smoothstep(.0,.9,r))*step(u,.998);vec3 c=mix(vec3(.05,.22,.62),vec3(.35,.80,1.25),clamp(d*.8,0.,1.));o=vec4(c*d*k,0);}'''%(np.log(SB[0]),np.log(SB[-1]/SB[0])))
def atomview(h,t,k=1.): # h: half height of the picture in metres
    fb.use();add();AT(fb,s=st_,lh=float(np.log(h)),top=float(np.interp(np.log(h*.42),np.log(SB),np.log(SI))),k=float(k*.42),tm=float(t))
UF=7.0/7.43 # scene units per femtometre
def nucview(h,t,f,ang,**k):
    D=h*1e15*UF/np.tan(np.radians(15));
    if D<700: pt(lambda W,H,s:S.nuc_set(ang,D,W,H,SPP(s,4),f,**k));return True
    clear();rp=7.43e-15/h*540;dots([[960,540]],max(rp*2.2,7),np.array([1.5,1.1,.8]),2);return False
rgS=np.random.default_rng(8);_n=9000;_u=rgS.random(_n)*2*np.pi;_k=np.floor(rgS.random(_n)*26)/25;STD=np.stack([(66+59*_k)*np.cos(_u),4+30*_k**1.25,(49+53*_k)*np.sin(_u)],1);SC_=np.where(rgS.random((_n,1))<.5,np.array([[.35,.55,1.]]),np.array([[1.,.72,.42]]))*rgS.uniform(.15,.7,(_n,1))
GB=rgS.uniform(-1,1,(9000,2));GH=rgS.uniform(.6,1.2,9000);GL=rgS.normal(size=(9000,2))*.35
def pitch(c,a):
    def L(P,w=.12):
        P=np.array(P,float);P=np.stack([P[:,0],P[:,0]*0,P[:,1]],1);n=60;s=np.linspace(0,len(P)-1,n*(len(P)-1));Q=np.stack([np.interp(s,np.arange(len(P)),P[:,i]) for i in range(3)],1);xy,z=c(Q);ok=z>.3
        if ok.sum()>2: line(xy[ok],np.array([.8,.9,.85])*a*.6,np.clip(w/2*c.f/z[ok],.8,60))
    L([[-52.5,-34],[52.5,-34],[52.5,34],[-52.5,34],[-52.5,-34]]);L([[0,-34],[0,34]]);an=np.linspace(0,2*np.pi,60);L(np.stack([9.15*np.cos(an),9.15*np.sin(an)],1))
    for s in(-1,1): L([[s*52.5,-20],[s*36,-20],[s*36,20],[s*52.5,20]])
def s_in(t,f):
    a,b=q('d1')-.15,q('e1')-.1;s0,s1=q('d1',1)-.2,q('d1',1,1)+.75
    if t<s0:
        clear();h=np.exp(kf(t,(a,np.log(2.7e-10)),(s0+.5,np.log(6e-11))));atomview(h,t);text('a thorium atom',960,985,34,'i',tW,win(t,a+.3,s0-.05),'m');text('electron cloud calculated with a simple model',960,1035,24,'i',tG,win(t,a+.3,s0-.05),'m')
        return dict(fade=ss(a,a+.45,t)*(1-ss(s0-.3,s0,t)))
    if t<s1:
        clear();D=float(np.exp(kf(t,(s0,np.log(330)),(s0+1.5,np.log(285)),(q('d1',1)+3.5,np.log(.27)))));el=.62;az=.5+.10*(t-s0);c=Cam((D*np.cos(el)*np.sin(az),D*np.sin(el),D*np.cos(el)*np.cos(az)),(0,.004,0),36)
        xy,_=c(np.array([[-60,0,-40],[60,0,-40],[60,0,40],[-60,0,40]],float))
        k=ss(2.,40,D)
        fill(np.array([[0,0],[1920,0]],float),np.array([[0,1080],[1920,1080]],float),np.array([.010,.040,.014])*(1-ss(5,60,D)),1.)
        if k>0:
            xy,z=c(STD);ok=z>1;dots(xy[ok],np.clip(.55*c.f/z[ok],2.4,30),SC_[ok]*k,2)
        pitch(c,1)
        if D<40: # painted centre spot, 22 cm wide
            an=np.linspace(0,2*np.pi,60);xy,z=c(np.stack([.11*np.cos(an),an*0,.11*np.sin(an)],1));o_,_=c(np.zeros((1,3)));fill(xy,np.broadcast_to(o_,xy.shape),(.42,.46,.44),1.)
        g=1-ss(1.2,4,D)
        if g>0:
            P=np.stack([GB[:,0]*.55,GB[:,0]*0,GB[:,1]*.55],1);T_=P+np.stack([GL[:,0]*.03,GH*.022,GL[:,1]*.03],1);x0,z0=c(P);x1,z1=c(T_);far=np.linalg.norm(P,axis=1)>.108;ok=(z0>.02)&(z1>.02)&far;wh=(np.linalg.norm(P,axis=1)<.11)[ok];col=np.where(wh[:,None],np.array([[.5,.55,.5]]),np.array([[.05,.21,.05]]))*(.5+.5*GH[ok])[:,None];line(np.linspace(x0[ok],x1[ok],4,axis=1),col[:,None]*np.linspace(.35,1,4)[None,:,None]*g,np.clip(.0011*c.f/z0[ok],.7,20)[:,None]*np.linspace(1,.4,4)[None],g*.8)
        p,z=c(np.array([[0,.0052,0]]));r=.0052*c.f/z[0]
        if r>3: dots(p+np.array([[r*.45,r*.75]]),r*1.9,(0,0,0),2,.75)
        if r>.6: balls(p,r,(.30,.62,.10),1.)
        elif D<300: dots(p,5,np.array([.4,1.2,.2])*1.2,2)
        text('the atom: a stadium, 250 meters long',960,985,36,'i',tW,win(t,s0+.2,q('d1',1)+2.0),'m');text('the nucleus: a pea, 1 centimeter',960,985,36,'i',tW,win(t,q('d1',1)+2.6,s1-.05),'m')
        return dict(fade=fd(t,s0,s1,.3,.3),bk=.07)
    h=float(np.exp(kf(t,(s1,np.log(3e-11)),(s1+2.0,np.log(1.75e-14)),(b,np.log(1.6e-14)))));z1=q('d2',1)+1.1;up=float(ss(z1+.9,z1+1.3,t));nucview(h,t,f,.25*(t-s1),orb=up,ph=t*2.6,hot=up*(.7+.3*np.sin(t*6)));atomview(h,t,.9*(1-ss(np.log(4e-14),np.log(3e-13),-np.log(1)+np.log(h))*0)*ss(np.log(2e-14),np.log(1.5e-13),np.log(h)))
    fl=win(t,s1+1.7,q('d2',1)+.2,.5,.5)
    if fl>.01: # outside field lines sweep past; the grip on the nucleus is thousands of times weaker
        for i in range(-5,6):
            x=np.linspace(-50,1970,120);y=540+i*105+26*np.sin(x/260+t*2.2+i*.7)+14*np.sin(x/140-t*3.1);line(np.stack([x,y],1),np.array([.25,.62,.18])*fl*.42,1.8)
        text('its magnetism is about 5,000 times weaker than an electron’s',960,1000,32,'i',(.72,.97,.62),fl,'m')
    A=win(t,z1-.3,b-.1)
    if t>z1-.6: k=ss(z1-.6,z1-.2,t)*(1-ss(z1+.9,z1+1.2,t));wave(-60,640,540,95,(t-z1)*22,46,VI,3.4,k)
    text('one neutron moves to a higher orbit (schematic)',960,1000,32,'i',tGO,win(t,z1+.9,b-.1),'m')
    text('thorium nucleus',960,70,32,'i',tW,win(t,s1+1.6,z1),'m')
    return dict(fade=ss(s1,s1+.35,t)*(1-ss(b-.35,b,t)),expo=1.1)
# ------------------------------------------------ 5 the stair and the tower. metres, 0.18 m = 8.356 eV
TW=R_['tower_2919keV_m']
def eiffel(X,Y,x0,k,a): # outline and lattice, 330 m
    hh=np.array([0,20,57,58,115,116,150,200,276,277,300,330.]);w=np.array([62.5,49,33,35,19,20.5,14,9,5,6,2,.6]);z=np.linspace(0,330,100);v=np.interp(z,hh,w);wd=np.clip(1.1*k,1.,3)
    for s in(-1,1): line(np.stack([X(x0+s*v),Y(z)],1),np.array([.9,.62,.36])*a*.8,wd)
    vi=np.interp(z,[0,40,57,115,130],[37,26,14,6,0]);ok=z<=130
    for s in(-1,1): line(np.stack([X(x0+s*vi[ok]),Y(z[ok])],1),np.array([.9,.62,.36])*a*.55,wd)
    for q0,q1 in zip(np.linspace(0,300,31)[:-1],np.linspace(0,300,31)[1:]):
        o0,o1=np.interp([q0,q1],hh,w);i0,i1=np.interp([q0,q1],[0,40,57,115,130],[37,26,14,6,0])
        for s in(-1,1):
            for A,B in(((o0,q0),(i1 if q1<=130 else -o1,q1)),((i0 if q0<130 else -o0,q0),(o1,q1))): line(np.stack([X(x0+s*np.linspace(A[0],B[0],4)),Y(np.linspace(A[1],B[1],4))],1),np.array([.9,.62,.36])*a*.30,1.)
    for z_ in(57,115,276): v_=np.interp(z_,hh,w)+2;line(np.stack([X(x0+np.linspace(-v_,v_,4)),Y(np.full(4,z_))],1),np.array([.9,.62,.36])*a*.9,wd*1.3)
def person(X,Y,x0,k,a):
    c=np.array([.35,.45,.60])*a
    if 1.7*k<4: return
    P=lambda pts,w:line(np.stack([X(x0+np.interp(np.linspace(0,len(pts)-1,20),range(len(pts)),[p[0] for p in pts])),Y(np.interp(np.linspace(0,len(pts)-1,20),range(len(pts)),[p[1] for p in pts]))],1),c,w*k,a)
    P([(-.09,0),(-.07,.45),(-.05,.88)],.065);P([(.09,0),(.08,.45),(.05,.88)],.065);P([(0,.88),(0,1.15),(0,1.40)],.15);P([(-.16,1.38),(-.21,1.1),(-.19,.82)],.042);P([(.16,1.38),(.21,1.1),(.19,.82)],.042);P([(0,1.4),(0,1.52)],.05);p=np.array([[float(X(x0)),float(Y(1.62))]]);dots(p,.125*k,c,3,a)
def s_stair(t,f):
    clear();a,b=q('e1')-.15,q('f1')-.1;z0=q('e1',2)+1.2;z1=q('e2')+.1
    H=float(np.exp(kf(t,(a,np.log(4.2)),(z0,np.log(3.6)),(z0+3.3,np.log(860)),(z1,np.log(880)),(z1+1.9,np.log(2.3)),(b,np.log(1.9)))));k=1080/H;X=lambda x:960+np.asarray(x)*k;Y=lambda y:960-np.asarray(y)*k
    e2=float(ss(q('e2',1)-.1,q('e2',1)+.5,t));T0=ss(a,a+.6,t)
    line([[-20,960],[1940,960]],np.array([.25,.33,.45]),1.6);fill(np.array([[0,960],[1920,960]],float),np.array([[0,1080],[1920,1080]],float),np.array([.012,.018,.03]))
    # tower: ground level 0, next level at 629 m; stands to the right of the stair
    wT=max(26.,.55*k*0+26.);xl=lambda m,px:float(X(m))+px
    TX=1.25;x0=float(X(TX)) if k>120 else 960+1.25*k+0;cT=np.array([.55,.22,1.3]);w_=min(.9*k,130);x0=max(x0,960+40);yt=float(Y(TW));y0=960.
    n=24;yy=np.linspace(max(yt,-60),y0,n);fill(np.stack([np.full(n,x0),yy],1),np.stack([np.full(n,x0+w_),yy],1),cT*.16*np.linspace(1.2,.7,n)[:,None]*(.45+.55*T0))
    for xx in(x0,x0+w_): line(np.stack([np.full(n,xx),yy],1),cT*.75,2.)
    if yt>-60: line([[x0-6,yt],[x0+w_+6,yt]],(cT+.4)*1.2,4.)
    # floors every 3 m close up, every 50 m from afar
    for st_z,lo in((3.,18),(50.,20)):
        g=float(ss(lo,lo*2.,st_z*k));
        if g>0:
            for z in np.arange(st_z,min(TW,1100/k+st_z),st_z): line([[x0,float(Y(z))],[x0+w_,float(Y(z))]],cT*.35*g,1.2)
    ea=float(ss(60,300,H))
    if ea>0:
        eiffel(X,Y,-150-30,k,ea);text('Eiffel Tower, 330 m',float(X(-180)),1010,30,'i',(1.,.80,.58),ea*(H>250),'m')
        line([[float(X(-235)),float(Y(330))],[x0+w_+0,float(Y(330))]],np.array([.9,.62,.36])*ea*.35,1.2)
        text('629 m',x0+w_+24,float(Y(TW))+22,54,'im',tVI,ea*(H>400));text('one nuclear step of thorium-229',x0+w_+24,float(Y(TW))+70,30,'i',tW,ea*(H>400));text('29,190 electronvolts',x0+w_+24,float(Y(TW))+110,26,'i',tG,ea*(H>400))
    s=float(ss(26,90,k))
    if s>0:
        # the stair a laser can climb (before e2 plain; after e2 it is the nucleus's own lowest step)
        sx,sy=float(X(-.55)),float(Y(.18));cc=np.array([.16,.60,.85])*(1-e2)+GO*e2;fill(np.array([[sx,sy],[float(X(.75)),sy]]),np.array([[sx,960],[float(X(.75)),960]]),cc*(.16+.22*e2)*s);line([[sx,960],[sx,sy],[float(X(.75)),sy]][1:],cc*1.2*s,3.4);line([[sx,960],[sx,sy]],cc*1.0*s,3.)
        person(X,Y,-1.15,k,s*(1-.55*e2));v=win(t,q('e1',1)+.7,z0+1.2)
        text('one stair, 18 cm: all a laser can lift',float(X(-.55)),float(Y(.18))-22,32,'i',tBL,s*v,'l')
        A=win(t,q('e2',2)-.2,b-.1);text('8.4 electronvolts',sx+18,sy-26,38,'im',tGO,A*s,'l');text('laser light',sx+18,sy-74,30,'i',tVI,win(t,q('e2',3)+1.8,b-.1),'l')
        if t>q('e2',3)+1.6:
            m=ss(q('e2',3)+1.6,q('e2',3)+2.1,t);u=float((t*.55)%1);px=float(X(.1));y_=960+(sy-960)*ss(.35,.7,u);balls([[px,y_-26]],26,(1.,.62,.12),m*np.clip(np.sin(u*np.pi)*4,0,1))
        text('thorium-229',640,110,44,'im',tGO,win(t,q('e2',1),b-.1));text('scale: 18 cm = 8.4 electronvolts of energy',640,155,26,'i',tG,win(t,q('e2',1),b-.1))
    return dict(fade=fd(t,a,b),bk=.075)
# ------------------------------------------------ 6 the search: one continuous, true-to-scale zoom
F0=2020.407384335e12;eV=1.602176634e-19/6.62607015e-34
def s_hunt(t,f):
    clear();a,b=q('f1')-.15,q('f2')-.1;zz=q('f1',1)+2.6;ze=q('f1',2,1)-.1;lw=float(kf(t,(a,np.log(2.6e14)),(zz,np.log(2.2e14)),(ze,np.log(6e5)),(b,np.log(5.5e5))));Wd=np.exp(lw);pan=1-ss(np.log(6e12),np.log(2.4e14),lw);cen=F0-(1-pan)*1.4e13;X=lambda fr:960+(np.asarray(fr,float)-cen)/Wd*1920
    Y=640;line([[0,Y],[1920,Y]],np.array([.3,.38,.5]),1.6)
    # ticks: decades of the view
    d=10**np.floor(np.log10(Wd/3));o=(np.arange(-40,41))*d;x=960+o/Wd*1920+(F0-cen)/Wd*1920;g=1-ss(0,1,np.log10(Wd/3)-np.floor(np.log10(Wd/3)))
    for xx,i in zip(x,range(-40,41)):
        if -5<xx<1925: line([[xx,Y],[xx,Y+(20 if i%10==0 else 11)]],np.array([.3,.38,.5])*(1 if i%10==0 else .35+.65*g),1.3)
    for cE,sE,col,nm,yo in((8.28,.17,np.array([.20,.62,1.]),'2019',330),(8.338,.024,np.array([.25,.95,.75]),'2023',210)):
        x0,x1=np.clip(X((cE-sE)*eV),-20,1940),np.clip(X((cE+sE)*eV),-20,1940);vis=ss(4,40,x1-x0)*(1 if nm=='2019' else ss(np.log(1.2e14),np.log(6e13),lw)*0+(1-ss(np.log(5e13),np.log(1.2e14),lw)))
        fill(np.array([[x0,Y-yo],[x1,Y-yo]],float),np.array([[x0,Y],[x1,Y]],float),col*.11*vis,0.);line([[x0,Y],[x0,Y-yo]],col*.8*vis,2.);line([[x1,Y],[x1,Y-yo]],col*.8*vis,2.);line([[x0,Y-yo],[x1,Y-yo]],col*.5*vis,1.6)
        xm=np.clip((x0+x1)/2,360,1560) if x1-x0<900 else 330+max(x0,0);text('search range, '+nm,xm,Y-yo-18,30,'i',tuple(np.clip(col*.6+.45,0,1)),vis,'m')
    # target: line 100 kHz wide
    x=np.linspace(0,1920,900);fr=cen+(x-960)/Wd*1920/1920*1.;fr=cen+(x-960)/1920*Wd;Lr=1/(1+(2*(fr-F0)/1e5)**2);v=ss(np.log(3e7),np.log(3e6),lw)
    xt=float(X(F0));line([[xt,Y],[xt,Y-430]],GO*.55*(1-v),1.6);dots([[xt,Y]],16,GO*1.4*(1-v),2)
    if v>0: fill(np.stack([x,Y-430*Lr],1),np.stack([x,np.full(900,Y)],1),GO*.22*v,0.);line(np.stack([x,Y-430*Lr],1),GO*1.1*v,3.)
    text('the target: the beat of the nucleus',xt,Y-455,32,'i',tGO,win(t,q('f1',0)+.4,b-.1),'m')
    sec=Wd/1e5;u=f'{sec/3.15576e7:,.0f} years' if sec>6e7 else f'{sec/86400:,.0f} days' if sec>2e5 else f'{sec/3600:,.0f} hours' if sec>7200 else f'{sec/60:,.0f} minutes' if sec>120 else f'{sec:,.0f} seconds'
    wt=f'{Wd/1e12:,.0f} THz' if Wd>1e12 else f'{Wd/1e9:,.0f} GHz' if Wd>1e9 else f'{Wd/1e6:,.0f} MHz' if Wd>1e6 else f'{Wd/1e3:,.0f} kHz'
    A=win(t,a+.5,b-.1);line([[60,800],[1860,800]],np.array([.5,.55,.62])*A,1.6)
    for xx in(60,1860): line([[xx,786],[xx,814]],np.array([.5,.55,.62])*A,1.6)
    text('width of this view',940,860,30,'i',tG,A,'r');text(wt,965,862,44,'im',tW,A,'l')
    B=win(t,q('f1',2)-.1,b-.1);text('if the target were 1 second, this view is',940,918,30,'i',tG,B,'r');text(u,965,920,40,'im',tGO,B,'l');text('and the 2019 search range is',940,972,30,'i',tG,B,'r');text('26 years',965,974,40,'im',tBL,B,'l');text('frequency, true to scale',960,1035,24,'i',tG,A,'m')
    return dict(fade=fd(t,a,b))
# ------------------------------------------------ 7 the glow
def s_glow(t,f):
    a,b=q('f2')-.15,q('f3')-.1;hit=q('f2',0)+1.9;of=q('f2',1)+1.75;on=ss(a+.5,a+.7,t)*(1-ss(of,of+.08,t));T_=max(t-of,0)*190. # seconds of real time after switch-off
    g=(1-np.exp(-max(t-hit,0)*1.1)) if t<of else (1-np.exp(-(of-hit)*1.1))*np.exp(-T_/630.)
    pt(lambda W,H,s:S.lab_set(1.*on,.95*on,1.05*g,(t-a)/(b-a),7.6,W,H,SPP(s,4),f,.20-.05*(t-a)/(b-a),27))
    A=win(t,of,b-.15);text('laser off',800,905,32,'i',tG,A,'r');text('%d min'%int(T_/60),820,907,46,'im',tW,A,'l');text('glow left',1130,905,32,'i',tG,A,'r');text('%d %%'%round(100*np.exp(-T_/630.)),1150,907,46,'im',tVI,A,'l')
    text('first by teams in Germany and Austria, then in the United States',960,905,32,'i',tW,win(t,q('f2',0)+.5,of-.1),'m')
    text('the light is ultraviolet, invisible to the eye; shown violet. Setup simplified',960,1035,24,'i',tG,win(t,a+.4,b-.15),'m');return dict(expo=1.05,fade=fd(t,a,b))
# ------------------------------------------------ 8 not nuclear power
def s_calm(t,f):
    a,b=q('f3')-.15,q('g1')-.1;z=q('f3',3)+.55;z2=z+1.05;up=float(ss(z,z+.3,t)*(1-ss(z2,z2+.3,t)));pt(lambda W,H,s:S.nuc_set(.9+.22*(t-a),58,W,H,SPP(s,4),f,orb=up,ph=t*2.6,hot=up))
    if t>z-.7: wave(-60,640,540,95,(t-z)*22,46,VI,3.4,ss(z-.7,z-.4,t)*(1-ss(z,z+.2,t)))
    if t>z2: wave(1290,1980,540,95,(t-z2)*22,46,VI,3.4,ss(z2+.05,z2+.3,t)*(1-ss(b-.4,b,t)))
    text('no splitting, no explosion, no fuel',960,1000,34,'i',tW,win(t,q('f3',1)-.1,q('f3',2)-.05),'m');text('the Beijing crystal was grown from 1.4 millionths of a gram of thorium-229',960,1000,32,'i',tW,win(t,q('f3',2)+.1,q('f3',3)-.05),'m')
    text('step up',560,1000,36,'i',tGO,win(t,z,b-.1,.2),'m');text('step down',1360,1000,36,'i',tVI,win(t,z2,b-.1,.2),'m');return dict(fade=fd(t,a,b),expo=1.1)
# ------------------------------------------------ 9 the feedback loop. offsets in kHz from the nuclei's beat, line 100 kHz wide
LG=100.;PD=LG/np.sqrt(3)/2;LL=lambda x:1/(1+(2*np.asarray(x,float)/LG)**2)
G0=q('g1',2)-.4;G1=q('g1',3)-.1;N1,N2=q('g2',1)+.05,q('g2',2)+.1
def offs(t): return float(kf(t,(G0-1.,-150),(G0+1.7,0),(G0+3.0,150),(G1-.35,150),(G1+.55,0),(q('g2')+.35,0),(q('g2')+1.5,38),(N1,42),(N1+.45,12),(N1+.75,12),(N1+1.2,-2),(N2+.0,-34),(N2+.35,-8),(N2+.8,-6),(N2+1.1,1),(N2+1.6,22),(N2+1.85,3)))
def s_loop(t,f):
    a,b=q('g1')-.15,q('g3')-.1;o=offs(t);pr=float(ss(G1+.2,G1+.8,t));al=1 if np.sin(2*np.pi*t*1.15)>0 else -1;wob=np.tanh(3*np.sin(2*np.pi*t*1.15));fnow=o+pr*wob*PD;dip=LL(fnow);on=float(ss(q('g1',1)-.2,q('g1',1)+.4,t))
    pt(lambda W,H,s:S.lab_set(1.*on,on*(1-.72*dip),.55*dip*on,0,1.6,W,H,SPP(s,4),f,.10,33,.85))
    [fill(np.array([[0,y_],[1920,y_]],float),np.array([[0,y2],[1920,y2]],float),(.002,.003,.006),.86*al_) for y_,y2,al_ in [(480+i*6,486+i*6,float(ss(0,40,i))) for i in range(40)]+[(720,1080,1.)]]
    cx,w,Y,h=960,620,985,250;X=lambda k:cx+np.asarray(k,float)/170*w;x=np.linspace(-170,170,400);A=float(ss(q('g1',1)+.6,q('g1',1)+1.4,t));top=Y-h;c=np.array([.50,.24,1.25]);yv=top+h*.78*LL(x)
    line(np.stack([X(x),yv],1),c*A*1.1,2.8);fill(np.stack([X(x),yv],1),np.stack([X(x),np.full(400,Y)],1),c*.085*A,A);line([[cx-w,Y],[cx+w,Y]],np.array([.3,.36,.46])*A,1.4)
    text('light getting through',cx-w,top-18,28,'i',tVI,A);text('beat of the laser',cx+w,Y+42,28,'i',tG,A,'r');text('dip exaggerated: really less than 1 %',cx-w,Y+42,24,'i',tG,A)
    text('the nuclei’s beat',cx,Y+42,28,'i',tGO,A,'m');line([[cx,Y],[cx,Y-14]],GO*A,3)
    y1=float(top+h*.78*LL(o));sg=A*(1-pr)
    if sg>.01: line([[float(X(o)),Y],[float(X(o)),y1]],(VI*.6+.3)*sg,2.2);dots([[float(X(o)),y1]],22,(VI+.5)*sg,2)
    if pr>.01:
        for s,nm in((-1,'below'),(1,'above')):
            p=o+s*PD;yy=float(top+h*.78*LL(p));act=.45+.75*(np.clip(wob*s,0,1));dk=float(LL(p)-LL(o-s*PD));cc=np.array([1.2,.45,.18]) if dk>.12 else VI*.6+.35
            line([[float(X(p)),Y],[float(X(p)),yy]],cc*pr*act,2.6);dots([[float(X(p)),yy]],24,cc*1.5*pr*act,2);text(nm,float(X(p)),yy-22,30,'i',(1.,.68,.45) if dk>.12 else tW,pr,'m')
        line([[float(X(o)),Y+0],[float(X(o)),Y-26]],np.array([.9,.95,1.])*pr,3.)
    B=win(t,q('g2')+1.2,N1+.2);text('drifted: the lower side is darker',cx,628,36,'i',(1.,.72,.50),B,'m');text('nudge the laser down',cx,628,36,'i',tW,win(t,N1+.05,N2-.25,.25,.25),'m');text('check, nudge, check, nudge',cx,628,36,'i',tW,win(t,N2,b-.1,.3),'m')
    text('laser',330,62,30,'i',tW,win(t,q('g1',1)-.2,G1),'m');text('crystal',960,62,30,'i',tW,win(t,q('g1',1)-.2,G1),'m');text('light meter',1600,62,30,'i',tW,win(t,q('g1',1)-.2,G1),'m')
    return dict(fade=fd(t,a,b),expo=1.05)
# ------------------------------------------------ 10 simulated day
def s_day(t,f):
    clear();a,b=q('g3')-.15,q('h1')-.1;u=float(kf(t,(a+.2,0),(q('g3',0,1)-.2,.62),(b-.9,1)));n=len(SV['free']);m=max(int(n*u),2);h=np.arange(n)*float(SV['T'])/3600;x0,x1,y0,y1=260,1720,860,190;X=lambda z:x0+z/23*(x1-x0);Y=lambda k:y0-(k+20)/170*(y0-y1)
    fill(np.array([[x0,Y(12)],[x1,Y(12)]]),np.array([[x0,Y(-12)],[x1,Y(-12)]]),GO*.035);line([[x0,Y(0)],[x1,Y(0)]],GO*.35,1.4);line([[x0,y0],[x1,y0]],np.array([.3,.36,.46]),1.4);line([[x0,y0],[x0,y1]],np.array([.3,.36,.46]),1.4)
    for z in range(0,24,6): text(f'{z} h',float(X(z)),y0+42,26,'i',tG,1,'m');line([[X(z),y0],[X(z),y0+10]],np.array([.3,.36,.46]),1.4)
    for k in(0,50,100): text(f'{k}',x0-20,float(Y(k))+9,26,'i',tG,1,'r')
    text('kHz off',x0-20,y1-22,26,'i',tG,1,'r')
    line(np.stack([X(h[:m:6]) if m>12 else X(h[:2]),Y((SV['free'][:m:6] if m>12 else SV['free'][:2])/1e3)],1),RD*.9,3.2)
    k2=1.;L_=SV['lock'][:m]/1e3;i=np.arange(0,m,3);line(np.stack([X(h[i]),Y(L_[i])],1) if len(i)>2 else np.array([[x0,Y(0)],[x0+1,Y(0)]]),GO*.9,2.2);dots([[X(h[m-1]),Y(float(SV['free'][m-1])/1e3)]],20,RD*1.5,2);dots([[X(h[m-1]),Y(float(L_[-1]))]],20,GO*1.5,2)
    text('laser left alone',float(X(9.5)),float(Y(86)),34,'i',tRD,win(t,q('g3')+.9,b-.1),'r');text('laser steered by the nuclei',float(X(11.5)),float(Y(13)),34,'i',tGO,win(t,q('g3',1)-.1,b-.1),'m')
    text('simulation with the Vienna clock’s light level, line width and drift; the swing counts 2,020 trillion a second',960,1005,25,'i',tG,win(t,a+.3,b-.1),'m');return dict(fade=fd(t,a,b))
# ------------------------------------------------ 11 globe
LN=np.load('land.npz');_lo,_la=np.radians(LN['lon']),np.radians(LN['lat']);LV=np.stack([np.cos(_la)*np.sin(_lo),np.sin(_la),np.cos(_la)*np.cos(_lo)],1);_cv=lambda lo,la:np.array([np.cos(np.radians(la))*np.sin(np.radians(lo)),np.sin(np.radians(la)),np.cos(np.radians(la))*np.cos(np.radians(lo))])
def s_globe(t,f):
    clear();a,b=q('h1')-.15,q('i1')-.1;lo=np.radians(float(kf(t,(a,30),(q('h1',1)+1,62),(b,72))));la=np.radians(34);cx,cy,Rg=960,615,475
    e=np.array([np.cos(lo),0,-np.sin(lo)]);d=np.array([np.cos(la)*np.sin(lo),np.sin(la),np.cos(la)*np.cos(lo)]);n=np.cross(d,e);P=lambda v:(np.stack([cx+Rg*(v@e),cy-Rg*(v@n)],-1),v@d)
    dots([[cx,cy]],Rg*1.32,np.array([.015,.05,.12]),2);an=np.linspace(0,2*np.pi,240);line(np.stack([cx+Rg*np.cos(an),cy+Rg*np.sin(an)],1),np.array([.10,.26,.46]),1.6)
    xy,z=P(LV);k=z>0;dots(xy[k],3.6,np.array([.22,.52,.86])*(.18+.62*z[k])[:,None],2)
    for nm,sub,lo_,la_,ts,dx,anc in(('Vienna','TU Wien, with PTB (Germany) and partners',16.37,48.2,q('h1',1),-46,'r'),('Beijing','Tsinghua University and partners',116.33,40.0,q('h1',1)+1.05,46,'l'),('Hefei','University of Science and Technology of China',117.27,31.84,q('h1',3)+.5,46,'l')):
        A=win(t,ts,b-.1,.35);v=_cv(lo_,la_);p,_=P(v);pu=1+.25*np.sin(t*5);dots([p],46*pu,GO*A*.9,2);dots([p],9,np.array([1.6,1.3,.9])*A,2)
        yy=p[1]+(0 if nm!='Hefei' else 34);yy=yy-(26 if nm=='Beijing' else 0);x=p[0]+dx;text(nm,x,yy,46,'im',tGO,A,anc);text(sub,x,yy+36,26,'i',tW,A,anc)
    text('June 2026',960,70,44,'im',tW,win(t,q('h1',0)+.2,q('h1',2)-.05),'m');A=win(t,q('h1',2)+.2,q('h1',3)-.05);text('Vienna and Beijing: peer reviewed, Nature, October 2026',960,70,40,'im',tW,A,'m');text('Hefei: peer reviewed, Physical Review Letters, November 2026',960,70,40,'im',tW,win(t,q('h1',3)+.3,b-.1),'m')
    return dict(fade=fd(t,a,b))
# ------------------------------------------------ 12 the ladder: how long until one second off
RW=[('a quartz watch',2/365.25,'about 2 days',BLU),('first cesium clock, 1955',300,'300 years',BLU),('Vienna nuclear clock, day to day',6.3e4,'60,000 years',GO),('best atomic clocks, compared in 2026',5.6e10,'tens of billions of years',BLU)]
def ladder(t,on,hi=None,dim=1.):
    x0,x1=640,1430;l0,l1=-3,11;X=lambda y:x0+(np.log10(y)-l0)/(l1-l0)*(x1-x0)
    for k in range(l0,l1+1): x=x0+(k-l0)/(l1-l0)*(x1-x0);line([[x,250],[x,860]],np.array([.05,.07,.10])*(1.7 if k in(0,3,6,9) else .7)*dim,1.)
    for k,nm in((0,'1 year'),(3,'1,000'),(6,'1 million'),(9,'1 billion')): text(nm,x0+(k-l0)/(l1-l0)*(x1-x0),900,26,'i',tG,dim,'m')
    for i,((nm,y,lb,c),ts) in enumerate(zip(RW,on)):
        k=float(ss(ts,ts+1.1,t));
        if k<=0: continue
        yy=320+i*150;xe=x0+(X(y)-x0)*k;xx=np.linspace(x0,xe,40);h=15;g=1. if hi is None or i in hi else .4;fill(np.stack([xx,np.full(40,yy-h)],1),np.stack([xx,np.full(40,yy+h)],1),c*(.25+.75*np.linspace(0,1,40)[:,None]**2)*g*.8);dots([[xe,yy]],34,c*1.3*g,2)
        text(nm,x0-30,yy+11,32,'i',tW if i!=2 else tGO,ss(ts-.1,ts+.3,t)*g,'r');text(lb,xe+30,yy+12,36,'im',tGO if i==2 else tW,ss(ts+.5,ts+1.,t)*g,'l')
    text('time to drift apart by one second',640,190,36,'i',tW,dim);text('each line: ten times longer',1430,945,24,'i',tG,dim,'r')
def s_lad(t,f):
    clear();a,b=q('i1')-.15,q('i2')-.1;ladder(t,(a+.4,99999,q('i1',3)+2.8,q('i1',4)+.6))
    text('watch: typical; nuclear clock: compared from day to day; atomic clocks: two compared with each other (their makers estimate a smaller error still)',960,1010,24,'i',tG,win(t,q('i1',4),b-.1),'m');return dict(fade=fd(t,a,b))
# ------------------------------------------------ 13 spots on the crystal: measured at Vienna (position in mm, shift in kHz)
SPT=[(0,0,1.09),(0,.5,-.65),(0,-.5,.62),(0,.5,-.58),(-1,0,.84)]
def s_spots(t,f):
    clear();a,b=q('i2')-.15,q('j1')-.1;cx,cy,k=620,500,250.;ts=np.array([q('i2',1)-.2+.62*i for i in range(5)])
    # crystal face, edges drawn soft because its outline is not published with the data
    r=np.random.default_rng(4);gx,gy=np.meshgrid(np.linspace(-1.7,1.0,55),np.linspace(-1.25,1.25,51));g=np.stack([gx.ravel(),gy.ravel()],1);jx=.02*np.sin(g[:,1]*4+1)+.018*np.sin(g[:,0]*5);jy=.022*np.sin(g[:,0]*4)+.02*np.sin(g[:,1]*6+2);e=np.clip((1.7+g[:,0])/.35,0,1)*np.clip((1.0-g[:,0])/.35,0,1)*np.clip((1.25-abs(g[:,1]))/.3,0,1);p=np.stack([cx+(g[:,0]+jx*2.2+.35)*k,cy-(g[:,1]+jy*2.2)*k],1);dots(p,5.5,np.array([.30,.26,.72])[None]*e[:,None]*.75,2)
    j=int((t>=ts).sum())-1
    x0,yy=1200,500;ys=lambda v:yy-v*170;A=win(t,ts[0]-.4,b-.1);line([[x0-40,yy],[x0+560,yy]],np.array([.35,.40,.5])*A,1.4);text('average',x0+575,yy+9,26,'i',tG,A)
    for i,(px,py,v) in enumerate(SPT):
        s=float(ss(ts[i]-.1,ts[i]+.25,t));
        if s<=0: continue
        c=np.array([1.2,.42,.22]) if v>0 else np.array([.25,.65,1.3]);P_=np.array([cx+(px+.35)*k,cy-py*k]);act=i==j;dots([P_],62 if act else 44,c*s*(1.1 if act else .45),2);dots([P_],12,(c+.5)*s,2);x=x0+i*125;line([[x,yy],[x,ys(v*s)]],c*.9,5.);dots([[x,ys(v*s)]],24,c*1.5*s,2);text(f'{v:+.1f}'.replace('-','−'),x,ys(v)+(-28 if v>0 else 48),32,'im',tuple(np.clip(c*.5+.5,0,1)),s,'m');text(str(i+1),x,yy+(34 if v>0 else -16),24,'i',tG,s,'m')
    text('crystal, seen along the beam',cx,170,32,'i',tVI,win(t,a+.3,b-.1),'m');text('shift of the beat, kHz',x0-40,170,32,'i',tW,A)
    text('0.5 mm',cx+1.62*k*1+50,cy+k*.25+9,24,'i',tG,A);line([[cx+1.62*k+30,cy],[cx+1.62*k+30,cy+k*.5]],np.array([.5,.55,.62])*A,1.6)
    text('measured in Vienna. Spots 2 and 4 are the same place, checked twice',960,935,30,'i',tW,win(t,ts[3],b-.1),'m');text('1 kHz is one part in two trillion of the beat. Strain in the crystal is the suspected cause, not proven',960,1000,26,'i',tG,win(t,ts[1],b-.1),'m')
    return dict(fade=fd(t,a,b))
# ------------------------------------------------ 14 solid, room temperature
def s_solid(t,f):
    a,b=q('j1')-.15,q('j2')-.1;u=(t-a)/(b-a);p=.6+.15*np.sin(t*2);pt(lambda W,H,s:S.lab_set(1.,.8,.45*p,u,8.2,W,H,SPP(s,4),f,-.42+.55*u,30-4*u))
    A=win(t,q('j1',1)+.6,b-.2);text('21.5 °C',960,150,80,'im',tW,A,'m');text('the Vienna crystal, without cooling',960,205,32,'i',tW,A,'m');text('today it still needs a table full of lasers and vacuum equipment',960,985,30,'i',tW,win(t,q('j1',2)-.1,b-.2),'m')
    return dict(fade=fd(t,a,b),expo=1.05)
# ------------------------------------------------ 15 two towers that nearly cancel (same scale: 0.18 m = 8.4 eV)
HT=R_['cancel_tower_m']
def s_tow(t,f):
    clear();a,b=q('j2')-.15,q('j3')-.1;z=q('j2',2)+2.3;w0=q('j2',3)+.1;am=float(ss(w0,w0+.5,t));H=float(np.exp(kf(t,(a,np.log(1300)),(q('j2',2)+1.4,np.log(1240)),(q('j2',2)+3.7,np.log(1.25)),(b,np.log(1.05)))));k=1080/H
    dh=HT*1e-4*np.sin((t-w0)*2.6)*am;hA,hB=HT+.18+dh,HT;foc=1-ss(np.log(3),np.log(1100),np.log(H));cy=float(560*(1-foc)+0) ;yc=(HT+.12)*foc+(HT*.5-40)*(1-foc);Y=lambda y:540-(np.asarray(y,float)-yc)*k
    # columns keep a readable width on screen
    for x0,h_,c,nm in((560,hA,np.array([1.2,.36,.18]),'electric push'),(1010,hB,np.array([.22,.55,1.3]),'nuclear pull')):
        wd=350;yt=float(Y(h_));yb=min(float(Y(0)),1100.);n=30;yy=np.linspace(yt,yb,n);fill(np.stack([np.full(n,x0),yy],1),np.stack([np.full(n,x0+wd),yy],1),c*.17);[line(np.stack([np.full(n,xx),yy],1),c*.6,1.8) for xx in(x0,x0+wd)];line([[x0,yt],[x0+wd,yt]],(c+.3)*1.2,4.)
        for sz in(100.,10.,1.,.1):
            g=float(ss(22,60,sz*k)*(1-ss(500,1400,sz*k)))
            if g>0:
                for z_ in np.arange(np.ceil(max(yc-600/k,0)/sz),np.floor(min(yc+600/k,h_)/sz)+1)*sz:
                    if 0<z_<h_: line([[x0,float(Y(z_))],[x0+wd,float(Y(z_))]],c*.22*g,1.1)
        text(nm,x0+wd/2,yb-24 if yb<1090 else 1000,34,'i',tuple(np.clip(c*.45+.5,0,1)),win(t,a+.5,b-.1),'m')
    text('1 kilometer',500,float(np.clip(Y(HT*.5),100,900)),36,'im',tW,win(t,q('j2',2)-.1,q('j2',2)+2.0),'r')
    s=float(ss(60,300,k));y0,y1=float(Y(hB)),float(Y(hA))
    if s>0:
        line([[910,y1],[1010,y1]],GO*.5*s,1.4);fill(np.array([[1010,min(y0,y1)],[1360,min(y0,y1)]]),np.array([[1010,max(y0,y1)],[1360,max(y0,y1)]]),GO*.20*s);line([[1390,y0],[1390,y1]],GO*1.2*s,3.);text('the step',1415,(y0+y1)/2-4,38,'im',tGO,s);text('8.4 electronvolts',1415,(y0+y1)/2+36,26,'i',tG,s*(1-am))
        if am>0: text(f'tower {dh/HT*100:+.4f} %'.replace('-','−'),735,200,40,'im',(1.,.72,.60),am,'m');text(f'step {dh/.18*100:+.0f} %'.replace('-','−'),1185,200,40,'im',tGO,am,'m')
    plate(960,1043,1920,74,.72)
    text('best estimate, from the nucleus’s shape: in proportion, the step changes about 6,000 times more, give or take 40 %',960,1050,25,'i',tG,win(t,w0,b-.1),'m')
    text('simplified: only the electric part is estimated here',960,1050,24,'i',tG,win(t,q('j2',1)+.5,w0),'m');return dict(fade=fd(t,a,b),bk=.07)
# ------------------------------------------------ 16 the search for a wobble
def s_dm(t,f):
    clear();a,b=q('j3')-.15,q('k1')-.1;xx=np.linspace(-40,1960,160)
    for i in range(13):
        y=60+i*78;z=y+17*np.sin(xx/230-t*1.5+i*.5)+9*np.sin(xx/410+t*.9+i);line(np.stack([xx,z],1),np.array([.20,.12,.42])*win(t,q('j3',1)-.2,b,1.)*.55,2.2)
    x0,x1,yy=260,1660,560;X=lambda h:x0+h/23*(x1-x0);A=win(t,a+.2,b-.1);line([[x0,yy],[x1,yy]],np.array([.28,.34,.44])*A,1.2);g=np.linspace(0,23,400);w=win(t,q('j3',0)+1.4,b-.1)
    line(np.stack([X(g),yy-150*np.sin(2*np.pi*g/5.75)],1),np.array([.62,.40,1.3])*.55*w,2.6);text('what a wobble would look like',float(X(1.45)),yy-178,32,'i',tVI,w,'m')
    u=float(ss(q('j3',2)-.1,q('j3',2)+2.4,t));L_=SV['lock'];m=45;d=L_[:len(L_)//m*m].reshape(-1,m).mean(1)/1e3;h=(np.arange(len(d))+.5)*m*20/3600;n=int(len(d)*u)
    if n>1: line(np.stack([X(h[:n]),yy-d[:n]*60],1),GO*.8,2.4);dots(np.stack([X(h[:n]),yy-d[:n]*60],1),9,GO*1.1,2);dots([[X(h[n-1]),yy-d[n-1]*60]],24,GO*1.6,2)
    for z in(0,6,12,18): text(f'{z} h',float(X(z)),850,26,'i',tG,A,'m')
    text('nuclear clock against an atomic clock',float(X(11.5)),yy+212,32,'i',tGO,win(t,q('j3',2),b-.1),'m')
    text('gold: simulated data with the noise of the real 23-hour run, which found nothing',960,960,26,'i',tG,win(t,q('j3',2)+.3,b-.1),'m');text('how much this rules out depends on the estimated sensitivity',960,1005,26,'i',tG,win(t,q('j3',4)-.3,b-.1),'m')
    return dict(fade=fd(t,a,b))
# ------------------------------------------------ 17 how far along
def s_lad2(t,f):
    clear();a,b=q('k1')-.15,q('k2')-.1;ladder(t,(-9,q('k1')+1.0,q('k1',2)-.1,q('k1',1)+.4),hi=(1,3) if t<q('k1',2)-.1 else (2,));return dict(fade=fd(t,a,b))
# ------------------------------------------------ 18 close
EN=q('k2',2,1)+.55
def s_end(t,f):
    a=q('k2')-.15
    if t<EN:
        h=float(np.exp(kf(t,(a,np.log(3.0e-10)),(q('k2',2)-.5,np.log(2.4e-10)),(q('k2',2)+1.35,np.log(1.9e-14)),(EN,np.log(1.75e-14)))));z=q('k2',2)+1.2;up=float(.5+.5*np.sin((t-z)*5))*float(ss(z,z+.3,t));nucview(h,t,f,.3*(t-a),orb=0,ph=t*2.6,hot=up);p=.75+.25*np.sin(t*5) if t<q('k2',2) else 1.;atomview(h,t,(.9*p if t>q('k2',1) else .75)*ss(np.log(2e-14),np.log(1.5e-13),np.log(h)))
        text('atomic clock: the electrons outside',960,985,36,'i',tBL,win(t,q('k2',1)+.4,q('k2',2)-.2),'m');text('nuclear clock: the nucleus inside',960,985,36,'i',tGO,win(t,q('k2',2)+.9,EN-.05),'m');return dict(fade=fd(t,a,EN,.45,.3),expo=1.1)
    T=win(t,EN+.6,DUR+3,1.);g=.85*(1+.15*np.sin(t*2.6));pt(lambda W,H,s:S.crystal_set(1-.35*ss(EN-1,DUR,t),g*.72,W,H,SPP(s,5),f,.3,.62));text('Nuclear Clocks',960,235,120,'cb',TIT,T,'m',2);return dict(expo=1.1,fade=ss(EN,EN+.4,t)*(1-ss(DUR-1.6,DUR-.2,t)))
SC=[(0,s_cry),(q('b1')-.1,s_pend),(q('c1')-.15,s_atom),(q('d1')-.15,s_in),(q('e1')-.15,s_stair),(q('f1')-.15,s_hunt),(q('f2')-.15,s_glow),(q('f3')-.15,s_calm),(q('g1')-.15,s_loop),(q('g3')-.15,s_day),(q('h1')-.15,s_globe),(q('i1')-.15,s_lad),(q('i2')-.15,s_spots),(q('j1')-.15,s_solid),(q('j2')-.15,s_tow),(q('j3')-.15,s_dm),(q('k1')-.15,s_lad2),(q('k2')-.15,s_end)]
def frame(t,seed=None):
    f=int(round(t*24));QT.clear();s=[fn for a,fn in SC if t>=a-1e-6][-1];o=s(t,f) or {};finish(f,o.get('expo',1.),1.,o.get('bk',.085));flush()
    k=float(o.get('fade',1.));a=read();return a if k>.999 else (a.astype('f4')*k).astype('u1')
