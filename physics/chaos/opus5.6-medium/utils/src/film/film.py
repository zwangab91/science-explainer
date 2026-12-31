import numpy as np,os,json
from gl3 import *
import pend as PD,ptlib as PT
from dp import run,tip,L1,L2,G
from PIL import Image,ImageDraw,ImageFont
LOW=False
_L={}
def lazy(n,f):
    if n not in _L:_L[n]=f()
    return _L[n]
HAIR=7e-5;TA=2.1
base=lambda:lazy('b',lambda:run(TA,TA,T=32,sub=120))
def twin(g): return lazy(('t',g),lambda:run(TA,TA,g/L1,T=32,sub=120))
def st(s,t): # state at time t>=0, 240 Hz table, linear in between
    x=np.clip(t,0,31.9)*240;i=int(x);u=x-i;return s[i]*(1-u)+s[i+1]*u
def gapof(A,B): return np.linalg.norm(tip(A)-tip(B),axis=-1)
# --------------------------------------------- photoreal pendulums
def pt(f,cam_,prim_at,W=None,H=None,k=1.,z=1.,spp=6,blur=.016,static=False):
    """prim_at(dt) -> prims; dt inside the shutter"""
    W,H=(960,540) if LOW else (W or 1600,H or 900);n=1 if static else (4 if LOW else spp)
    im=PD.shot(cam_,[prim_at(d) for d in (np.arange(n)/n*blur)],spp=4 if LOW else spp,seed=f,W=W,H=H,k=k);return im
def trail(c,s,ts,col,dur=1.1,w=2.6,x0=0.,zz=3.2,k=1.,rate=1.):
    """glowing path of the tip over the last dur seconds of simulated time"""
    a=max(0.,ts-dur)
    if ts<=.02: return
    u=np.linspace(a,ts,240);S=np.array([st(s,q_) for q_ in u]);p=tip(S)*100;P=np.stack([p[:,0]+x0,p[:,1],np.full(240,zz)],-1);x,y,z=PT.proj(c,P)
    e=np.clip((u-ts+dur)/dur,0,1)[:,None]**1.8;line(np.stack([x,y],-1),np.asarray(col)*e*k,w)
AMB=np.array([1.,.52,.14]);BLU=np.array([.12,.42,1.])
ZA,ZB=3.25,-2.25
FRONT=dict(pos=(20,-6,122),tg=(0,-13,0),fv=48)
def cmix(a,b,u,fvs):
    l=np.array([0,16*np.sin(np.pi*u)**1.0*(1-u),0]);return PT.cam(np.array(a[0])*(1-u)+np.array(b[0])*u+l,np.array(a[1])*(1-u)+np.array(b[1])*u+l,fvs[0]*(1-u)+fvs[1]*u,.45)
TIP0=np.array([51.8,30.3,2.5])
REL=q('a3')-.25
def s_open(t,f):
    A,B=base(),twin(HAIR);ts=t-REL
    u=ss(5.8,REL+.1,t) if t<REL+.2 else 1.
    c=cmix(((74,40,30),TIP0-(6,3,0)),(FRONT['pos'],FRONT['tg']),float(ss(3.2,10.9,t)),(30,48))
    d=.5*ss(REL+6,REL+11,t);
    put(pt(f,c,lambda dt:PD.pair(st(A,ts+dt),st(B,ts+dt)),static=ts<-.1));fb.use();add()
    trail(c,B,ts,BLU,k=1.1,zz=ZB);trail(c,A,ts,AMB,k=.9,zz=ZA)
    a=win(t,q('a2',1)+.3,REL-.2,.5,.5)
    text('start: a hair’s width apart, 0.07 mm',960,985,36,'im',tW,a,'m')
    a=win(t,q('a4',0,1)+.75,q('b1')-.2,.9,.7)
    text('Chaos',960,600,250,'cb',(1,.95,.86),a,'m',6)
    return dict(expo=1.12*(1-.35*a),fade=ss(.1,1.3,t))
# --------------------------------------------- rain on a certain day
def icon(x,y,k,s,a,t):
    if k==0: # sun
        dots([[x,y]],s*.42,AMB*1.3*a,3)
        for i in range(8): th=i*np.pi/4+t*.15;line(np.array([[x+np.cos(th)*s*.58,y+np.sin(th)*s*.58],[x+np.cos(th)*s*.8,y+np.sin(th)*s*.8]]),AMB*1.1*a,s*.035)
    else:
        g=np.array([.62,.70,.82])*a*(.9 if k==1 else .55)
        for dx,dy,r in((-.35,.0,.3),(0,-.18,.4),(.38,.02,.28)): dots([[x+dx*s,y+dy*s]],r*s,g*.0+g,3,a)
        fill(np.array([[x-.35*s,y],[x+.38*s,y]]),np.array([[x-.35*s,y+.3*s],[x+.38*s,y+.3*s]]),g,a)
        if k==2:
            for i in range(4):
                u=(t*1.6+i*.37)%1;X=x+(-.4+.26*i)*s;Y=y+(.36+.4*u)*s;line(np.array([[X,Y],[X-.05*s,Y+.17*s]]),CY*1.2*a*(1-u)*1.4,s*.03)
WK=[0,0,1,2,2,1,0,1,2,0]
def s_cal(t,f):
    clear((.004,.007,.014));z=q('b1')+.75;e=q('b2')-.1
    for d in range(91):
        w,dow=divmod(d,7);x=230+w*122;y=250+dow*96;ap=float(ss(z-.7+.022*d,z-.2+.022*d,t))*float(1-ss(e-.4,e+.3,t))
        if ap<=0: continue
        known=float(1-ss(8,12.5,d));tar=d==90
        cl=np.array([.018,.032,.055])*(1.4*known+.5);bx=lambda m:(np.array([[x-54+m,y-42+m],[x+54-m,y-42+m]]),np.array([[x-54+m,y+42-m],[x+54-m,y+42-m]]))
        fill(*bx(0),cl*ap,ap)
        if known>.05: icon(x,y,WK[min(d,9)],36,ap*known,t)
        if tar:
            p=.7+.3*np.sin(t*5);R=np.array([[x-54,y-42],[x+54,y-42],[x+54,y+42],[x-54,y+42],[x-54,y-42]],float)
            for i in range(4): line(R[i:i+2],AMB*p*ap*1.4,2.2)
        if known<.6: text('?',x,y+13,40,'im',tAM if tar else tG,ap*(1 if tar else .20+.5*(1-known)*.6),'m')
    a=win(t,z+.2,e,.6,.4);text('today',230-54,185,32,'im',tCY,a);text('three months from now',1748,925,32,'im',tAM,a,'r')
    return dict(expo=1.)
# --------------------------------------------- the globe
def img(n,sc=None):
    im=Image.open('a/'+n).convert('RGB')
    if sc: im=im.resize(sc,Image.LANCZOS)
    t=ctx.texture(im.size,3,np.asarray(im)[::-1].tobytes());t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);t.anisotropy=8.;t.repeat_x=True;return t
GL_=Pass('''uniform sampler2D day,wat,sky,wx;uniform vec3 ctr;uniform mat3 R;uniform vec3 sun;uniform float mode,amb,clip0,clip1,skyk,vap;uniform vec4 sh;uniform vec4 mark;
const float PI=3.14159265;float hh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
void main(){vec2 p=(gl_FragCoord.xy-vec2(960,540));vec2 q=(p-ctr.xy)/ctr.z;float r2=dot(q,q);vec3 c=vec3(0);
 if(gl_FragCoord.x<clip0||gl_FragCoord.x>=clip1){discard;}
 vec2 g=floor(gl_FragCoord.xy/3.);float s=hh(g);if(s>.9988){vec2 d=fract(gl_FragCoord.xy/3.)-.5;c+=vec3(.8,.9,1.)*exp(-dot(d,d)*14.)*pow(hh(g+7.),4.)*.8;}
 float r=sqrt(r2);
 vec3 N0=vec3(q,sqrt(max(1.-r2,1e-4)));N0/=length(N0);vec3 W0=R*N0;vec2 u0=vec2(atan(W0.y,W0.x)/(2.*PI)+.5,asin(clamp(W0.z,-.99999,.99999))/PI+.5);vec2 dx=dFdx(u0),dy=dFdy(u0);
 if(r<1.){vec3 N=N0;vec3 W=W0;float la=asin(clamp(W.z,-1.,1.)),lo=atan(W.y,W.x);vec2 u=vec2(lo/(2.*PI)+.5,la/PI+.5);
  if(abs(dx.x)>.5)dx.x-=sign(dx.x);if(abs(dy.x)>.5)dy.x-=sign(dy.x);
  vec3 b=textureGrad(day,u,dx,dy).rgb;b=pow(b,vec3(2.2));float w=textureGrad(wat,u,dx,dy).r;if(mode<.5)b=b*1.1+w*vec3(.012,.060,.13);
  float sd=dot(W,sun);float L=amb+(1.-amb)*smoothstep(-.12,.35,sd)*(.35+.65*max(sd,0.));
  if(mode<.5){ // plain Earth with the Moon's shadow
   float th=acos(clamp(dot(W,sh.xyz),-1.,1.))*6371.;float dk=1.-.97*(1.-smoothstep(115.,180.,th))*step(.5,sh.w);float pen=clamp(th/3400.,0.,1.);dk*=mix(1.,.05+.95*pow(pen,.75),step(.5,sh.w));
   c=b*1.15*L*dk;vec3 hv=normalize(sun+vec3(R*vec3(0,0,1)));c+=vec3(1.,.5,.12)*sh.w*.9*exp(-pow((th-430.)/38.,2.))*step(0.,sd);}
  else{vec4 x=textureGrad(wx,vec2(u.x,u.y),dx,dy);
   vec3 land=b*.55+vec3(.004,.010,.020);c=land*(.55+.45*N.z);
   float v=clamp(x.g/62.,0.,1.);vec3 vc=mix(vec3(.02,.10,.30),vec3(.10,.62,.95),smoothstep(.1,.9,v));c=mix(c,vc*(.35+.65*N.z),vap*smoothstep(.12,.95,v)*.72);
   float cl=1.-exp(-max(x.r,0.)/190.);cl=smoothstep(.16,.88,cl);c=mix(c,vec3(.86,.90,.96)*(.30+.70*N.z),cl);
   if(mark.w>0.){float d=x.b;vec3 k=d>0.?vec3(1.,.36,.06):vec3(.15,.35,1.);c=mix(c,k*(.4+.6*N.z)*.9,mark.w*clamp(abs(d)/.7,0.,.85));}
  }
  float rim=pow(1.-N.z,3.);c+=vec3(.10,.30,.75)*rim*.22*(mode<.5?smoothstep(-.2,.4,sd):.8);}
 else {float a=exp(-(r-1.)*34.);float k=1.;if(mode<.5){vec3 N=vec3(q/r,0.);k=smoothstep(-.4,.4,dot(R*N,sun));}c+=vec3(.10,.30,.80)*a*.30*k;}
 o=vec4(c,1);}''')
def sph(la,lo): la,lo=np.radians(la),np.radians(lo);return np.array([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)])
def view(la,lo): # columns: screen x, screen y, toward viewer (earth frame)
    v=sph(la,lo);e=np.array([-np.sin(np.radians(lo)),np.cos(np.radians(lo)),0]);return np.stack([e,np.cross(v,e),v],1)
DAY=lambda:lazy('day',lambda:img('earth-blue-marble.jpg'));WAT=lambda:lazy('wat',lambda:img('earth-water.png'))
_wt=ctx.texture((512,256),3,dtype='f4');_wt.filter=(moderngl.LINEAR,)*2;_wt.repeat_x=True
def globe(cx,cy,rad,la,lo,mode=1.,sun=(1,0,0),amb=1.,clip=(0,1920),sh=(0,0,0,0),mark=(0,0,0,0),vap=1.):
    fb.use();ctx.disable(moderngl.BLEND);GL_(fb,day=DAY(),wat=WAT(),wx=_wt,ctr=(cx-960,540-cy,rad),R=view(la,lo),sun=sun,mode=mode,amb=amb,clip0=clip[0],clip1=clip[1],sh=sh,mark=mark,vap=vap);add()
def s_ecl(t,f):
    E=lazy('ecl',lambda:np.load('cache/ecl.npy'));t0=q('b2',1);e=q('b3',1,1)+.5
    h=float(np.interp(t,[t0-1.5,t0+7.5,e],[13.62,15.18,16.5]));on=float(ss(t0-1.2,t0-.2,t));v=np.array([np.interp(h,E[:,0],E[:,k]) for k in(1,2,3,4)])
    z=float(ss(t0-1,t0+9,t));clear();globe(1130,560+50*z,470+170*z,6,-66+14*z,0.,sph(v[2],v[3]),.012,sh=(*sph(v[0],v[1]),1.))
    hh=int(h);mm=int((h-hh)*60);a=win(t,t0+.3,e+.4,.6,.6)
    text('16 July 2186',110,140,54,'c',tW,a);text(f'{hh:02d}:{mm:02d} UTC',110,196,34,'im',tCY,a)
    text('longest total: 7 min 29 s',110,240,30,'i',tG,win(t,q('b2',1)+7.6,e+.4,.6,.6))
    text('the Moon’s shadow, calculated',110,985,28,'i',tG,a)
    a=win(t,q('b3',1),e+.4,.5,.4);text('And rain?',110,620,92,'c',tW,a)
    return dict(expo=1.15)
# --------------------------------------------- not random: same start, same motion
def s_same(t,f):
    A=base();ts=t-(q('c1',2)+.15);c=PT.cam((0,-8,168),(0,-9,0),47,.4)
    A2=lazy('again',lambda:run(TA,TA,T=32,sub=120));assert np.array_equal(A,A2)
    def P(dt):
        L=[PD.WALL()]
        for x0,S in((-54,A),(54,A2)): PD.stand(L,x0,4.);PD.one(L,st(S,ts+dt),2.5,1,PD.BR,x0)
        return np.array(L)
    put(pt(f,c,P,static=ts<-.1));fb.use();add();trail(c,A,ts,AMB,1.6,x0=-54,zz=ZA);trail(c,A2,ts,AMB,1.6,x0=54,zz=ZA)
    a=win(t,q('c1',2)+.2,q('c2')-.3,.6,.5);text('first run',500,975,36,'im',tW,a,'m');text('second run',1420,975,36,'im',tW,a,'m');text('exactly the same start, calculated without friction',960,1035,28,'i',tG,a,'m')
    return dict(expo=1.12)
# --------------------------------------------- the gap multiplies
def simt(): 
    a,b,cc=q('c3')-.4,q('c3',1),q('c3',2);return [(a,0),(b+.9,3.42),(cc+1.1,3.93),(q('c3',3)+.6,4.7),(q('c4')+.2,6.6)]
def smap(t):
    from scipy.interpolate import PchipInterpolator
    p=lazy('sm',lambda:PchipInterpolator([k[0] for k in simt()],[k[1] for k in simt()]));k=simt();return float(p(np.clip(t,k[0][0],k[-1][0])))
def fmtg(g): # metres
    m=g*1000;return '%.2f mm'%m if m<.995 else '%.1f mm'%m if m<9.95 else '%.0f mm'%m if m<99.5 else '%.0f cm'%(m/10)
def simple():
    def f():
        from dp import MB,MR
        Lr=L1+L2;I=MR*2*Lr**2/3+MB*Lr**2;M=(MR*2/2+MB)*G*Lr;n=38400;h=16/n;o=[]
        for a in(.45,.45+HAIR/Lr):
            w=0.;r=[]
            for i in range(n):
                if i%(n//3840)==0:r.append(a)
                w-=h*M/I*np.sin(a)/2;a+=h*w;w-=h*M/I*np.sin(a)/2
            o.append(r)
        o=np.array(o);z=np.where((o[0][:-1]<0)&(o[0][1:]>=0))[0];per=np.diff(z).mean()/240;return o,per
    return lazy('sp',f)
def gauge(x,y,w,h,T,g,Tmax,tc,a,col=AMB):
    """gap on a log scale against time; drawn up to now"""
    lo,hi=np.log10(3e-5),np.log10(1.3);Y=lambda v:y+h-(np.log10(np.maximum(v,1e-6))-lo)/(hi-lo)*h;X=lambda q_:x+w*q_/Tmax
    fill(np.array([[x-150,y-60],[x+w+40,y-60]]),np.array([[x-150,y+h+80],[x+w+40,y+h+80]]),np.array([.004,.008,.014])*a,.72*a)
    for v,s in((HAIR,'hair'),(.015,'fingertip'),(.18,'hand')): line(np.array([[x,Y(v)],[x+w,Y(v)]]),np.array([.10,.14,.2])*a,1.);text(s,x-18,Y(v)+10,29,'i',tG,a,'r')
    line(np.array([[x,y-10],[x,y+h],[x+w,y+h]])[:2],np.array([.2,.25,.32])*a,1.4);line(np.array([[x,y+h],[x+w,y+h]]),np.array([.2,.25,.32])*a,1.4)
    k=T<=tc
    if k.sum()>2: line(np.stack([X(T[k]),Y(g[k])],-1),col*1.5*a,3.)
    gn=np.interp(tc,T,g);dots([[X(tc),Y(gn)]],16,col*2.*a,2);dots([[X(tc),Y(gn)]],7,np.array([1,.95,.9])*a,3)
    text('gap',x,y-24,29,'im',tG,a);text(fmtg(gn),x+w,y-20,46,'im',tAM,a,'r');text('time',x+w,y+h+44,28,'i',tG,a,'r');return gn
def s_gap(t,f):
    A,B=base(),twin(HAIR);ts=smap(t);c=PT.cam((22,-8,140),(40,-11,0),47,.45);cv=float(q('c4')-.3)
    if t<cv+.3:
        sl=max(.1,(smap(t+.02)-smap(t-.02))/.04);put(pt(f,c,lambda dt:PD.pair(st(A,ts+dt*sl),st(B,ts+dt*sl)),static=ts<=0));fb.use();add();trail(c,B,ts,BLU,.8,zz=ZB);trail(c,A,ts,AMB,.8,zz=ZA)
        a=win(t,q('c2',1),cv+.3,.6,.4);T=np.arange(len(A))/240;gauge(1235,260,560,560,T,gapof(A,B),6.7,ts,a)
        text('slowed down',560,96,30,'i',tG,a*float(ts>0),'m');fd=1-ss(cv-.1,cv+.3,t)
    else:
        o,per=simple();rate=3.2;tr=max(0,t-(q('c4',1)-.7))*rate;tr=min(tr,10.6*per);i=lambda u:float(np.interp(u,np.arange(3840)/240,o[0]));j=lambda u:float(np.interp(u,np.arange(3840)/240,o[1]))
        put(pt(f,c,lambda dt:PD.pair((i(tr+dt*rate),0),(j(tr+dt*rate),0),kind=1),static=tr<=0));fb.use();add()
        a=win(t,cv+.4,q('d1')-.2,.5,.4);T=np.arange(3840)/240;d=.6*np.abs(o[0]-o[1]);env=np.maximum.accumulate(d);gauge(1235,260,560,560,T,env,10.6*per,tr,a)
        text(f'swings: {int(tr/per)}',560,96,38,'im',tW,a,'m');text('sped up',560,140,28,'i',tG,a,'m');fd=ss(cv+.3,cv+.7,t)*(1-ss(q('d1')-.35,q('d1')-.05,t))
    return dict(expo=1.12,fade=fd)
# --------------------------------------------- measure better
GAPS=[(7e-5,'a hair','0.07 mm','d1',2,0),(7e-8,'a virus','1,000× finer','d2',0,1),(1e-10,'an atom','700,000× finer','d3',0,2),(1.7e-15,'a proton','40 billion× finer','d4',0,3)]
def tpart(g): return lazy(('p',g),lambda:np.argmax(gapof(base(),twin(g))>.1)/240)
def s_better(t,f):
    A=base();clear((.003,.005,.009));w=450;hh=640;im=np.zeros((1080,1920,3),'f4');cs=[]
    c=PT.cam((8,-9,236),(0,-9,0),42,.3)
    for g,nm,sub,k,i,col in GAPS:
        t0=q(k,i)+(-.45 if col==3 else .05 if col else 0);ts=t-t0;x0=30+col*470;ap=float(ss(q('d1')-.05+.12*col,q('d1')+.5+.12*col,t));B=twin(g);tp=tpart(g);done=ts>tp
        lit=.32+.68*float(ss(-.5,.1,ts)) 
        sw,sh_=(225,320) if LOW else (w,hh)
        key=('pane',col)
        if ts<-.6 and key in _L: P=_L[key]
        else:
            P=PD.shot(c,[PD.pair(st(A,ts+dt),st(B,ts+dt)) for dt in np.arange(6)/6*.016],6,f*4+col if ts>-.6 else col,sw,sh_,1.)
            if LOW: P=np.asarray(np.repeat(np.repeat(P,2,0),2,1))
            if ts<-.6:_L[key]=P
        im[70:70+hh,x0:x0+w]=P*ap*lit;cs.append((t0,ts,x0,ap,B,tp,done,nm,sub,g,lit))
    put(im);fb.use();add()
    for t0,ts,x0,ap,B,tp,done,nm,sub,g,lit in cs:
        cx=x0+w/2;a=ap*(1-ss(q('e1')-.4,q('e1')-.1,t))
        fb.scissor=(x0,1080-70-hh,w,hh)
        if ts>0:
            for S,cl,zz in((B,BLU,ZB),(A,AMB,ZA)):
                u=np.linspace(max(0,ts-.7),ts,150);p=tip(np.array([st(S,v) for v in u]))*100;x,y,_=PT.proj(c,np.stack([p[:,0],p[:,1],np.full(150,zz)],-1),w,hh);line(np.stack([x+x0,y+70],-1),cl*(np.clip((u-ts+.7)/.7,0,1)[:,None]**1.8)*.9,2.)
        fb.scissor=None
        text(nm,cx,770,44,'c',tW,a*(.4+.6*lit),'m');text(sub,cx,812,28,'i',tG,a*(.4+.6*lit),'m')
        v=min(max(ts,0),tp);bw=360*v/16;line(np.array([[x0+45,850],[x0+405,850]]),np.array([.05,.07,.1])*a,5)
        if v>0: line(np.array([[x0+45,850],[x0+45+bw,850]]),(AMB if done else CY)*1.1*a,5)
        text('%.1f s'%v,cx,930,64,'im',tAM if done else tCY,a*(.35+.65*lit),'m')
        text('together for' if not done else 'then they part',cx,970,27,'i',tG,a*float(ss(-.2,.2,ts)),'m')
    a=win(t,q('d5',1)+.3,q('e1')-.2,.6,.4);text('ten times better  =  about one second more',960,1040,38,'im',tW,a,'m')
    return dict(expo=1.12,fade=1-ss(q('e1')-.35,q('e1')-.05,t))
# --------------------------------------------- Lorenz
def lor():
    def f():
        o=[]
        for x0 in(.506127,.506):
            s=np.array([x0,1.,20.]);r=[];h=.002
            F=lambda s:np.array([10*(s[1]-s[0]),s[0]*(28-s[2])-s[1],s[0]*s[1]-8/3*s[2]])
            for i in range(15000):
                if i%5==0:r.append(s[0])
                k1=F(s);k2=F(s+h/2*k1);k3=F(s+h/2*k2);k4=F(s+h*k3);s=s+h/6*(k1+2*k2+2*k3+k4)
            o.append(r)
        return np.array(o)
    return lazy('lor',f)
PW,PH=1900,1180
def paper_base():
    def f():
        r=np.random.default_rng(3);im=np.ones((PH,PW,3))*np.array([.80,.74,.62])
        for i in range(0,PH,96): im[i:i+48]*=np.array([.93,.985,.92])
        im*=1+.02*r.standard_normal((PH,PW,1));I=Image.fromarray((im*255).clip(0,255).astype('u1'));d=ImageDraw.Draw(I)
        for y in range(24,PH,48):
            for x in(26,PW-26): d.ellipse((x-9,y-9,x+9,y+9),fill=(40,28,20))
        ft=ImageFont.truetype('fonts/dejavu-mono.ttf',30);o=lor()[0]
        for i in range(21):
            y=66+i*48;v=o[i*28];s=(('%.3f'%v).replace('0.','.',1) if abs(v)<1 else '%.3f'%v) if i else '.506';d.text((80,y),'%3d'%(i*2),font=ft,fill=(58,48,44));d.text((190,y),s.rjust(7),font=ft,fill=(30,24,30))
        d.line((400,40,400,PH-40),fill=(120,110,95),width=2);d.line((470,PH//2,PW-70,PH//2),fill=(150,140,120),width=2);return I
    return lazy('pb',f)
def s_lor(t,f):
    o=lor();I=paper_base().copy();d=ImageDraw.Draw(I);n0=int(len(o[0])*.62);XX=lambda i:480+(PW-560)*i/n0;YY=lambda v:PH//2-v*22
    def curve(k,m,col,w):
        i=np.arange(0,max(m,2),4);d.line([(XX(a),YY(o[k][a])) for a in i],fill=col,width=w,joint='curve')
        return XX(i[-1]),YY(o[k][i[-1]])
    u1=float(np.clip((t-q('e1')-.2)/8.5,0,1));p=curve(0,int(n0*u1),(34,40,70),5)
    te=q('e2',2);u2=float(np.clip((t-te+.3)/3.6,0,1))
    if u2>0:p=curve(1,int(n0*u2),(196,52,22),5)
    if t>q('e1',2): a=int(255*ss(q('e1',2),q('e1',2)+.4,t));q0=Image.new('RGBA',I.size);ImageDraw.Draw(q0).ellipse((180,52,340,112),outline=(200,50,20,a),width=5);I.paste(q0,(0,0),q0)
    tx=(np.asarray(I)/255.).astype('f4')**2.2
    PH_=15.;pw=PH_*PW/PH
    pr=[PT.prim(0,6,(0,.1,0),(pw,.06,PH_),(1,1,1),.6,ex=(0.,1.))]
    # mug
    cx,cz=34.,-12.;pr+= [PT.prim(1,3,(cx,5,cz),(3.7,4.2,5),(.55,.60,.62),.12,PT.YUP),PT.prim(1,3,(cx,.4,cz),(0,4.2,.4),(.55,.60,.62),.12,PT.YUP),PT.prim(1,3,(cx,8.4,cz),(0,3.69,.05),(.030,.012,.005),.06,PT.YUP),PT.prim(1,3,(cx+5.3,5,cz),(2.0,2.8,.5),(.55,.60,.62),.12)]
    # pencil
    R=PT.rot((0,1,0),.5);pr.append(PT.prim(1,3,(-10,.55,19.5),(0,.42,8.5),(.60,.30,.03),.3,R@np.stack([[0,0,1.],[0,1,0],[-1,0,0]],1)));
    LI=[PT.light((-30,42,-26),(12,0,0),(0,6,10),(7.5,6.0,4.1)),PT.light((60,40,20),(0,14,0),(8,0,-14),(.7,1.0,1.5))]
    z=kf(t,(q('e1')-.5,0),(q('e1',3)+.3,1),(q('e2',1),1),(te-.1,2),(q('f1'),2.3));z=float(z)
    k0=((3,52,40),(4,0,1),40);k1=((-13,26,6),(-14.5,0,-10.5),30);k2=((9,50,24),(6,0,0),37);k3=((10,47,20),(7,0,0),36)
    K=[k0,k1,k2,k3];i=min(int(z),2);u=z-i
    if i==2:u/=.3 if u>0 else 1
    m=lambda a,b:np.array(a)*(1-u)+np.array(b)*u;c=PT.cam(m(K[i][0],K[i+1][0]),m(K[i][1],K[i+1][1]),float(m(K[i][2],K[i+1][2])),.35)
    W,H=(960,540) if LOW else (1600,900);im=PT.render(c,np.array(pr),LI,[],(.03,.028,.028,.05,.055,.07),8,4 if LOW else 6,f,W,H,tex=tx);put(im);fb.use();add()
    a=win(t,q('e1')+.4,q('e1')+2.7,.6,.5);text('Edward Lorenz, 1961',110,985,40,'c',tW,a)
    a=win(t,q('e1',3)-.1,q('e2',1)+.6,.3,.5);x=1120
    fill(np.array([[x-60,390],[x+640,390]]),np.array([[x-60,700],[x+640,700]]),np.array([.004,.006,.01])*a,.80*a)
    text('typed in',x,450,30,'i',tG,a);text('0.506',x,530,84,'im',tW,a)
    b=a*float(ss(q('e2')+1.6,q('e2')+2.1,t));text('inside the computer',x,590,30,'i',tG,b);text('0.506',x,670,84,'im',tW,b);text('127',x+font('im',84).getlength('0.506'),670,84,'im',tAM,b*float(ss(q('e2')+3.2,q('e2')+3.6,t)))
    a=win(t,te+.2,q('f1')-.2,.6,.4);text('curves recalculated with Lorenz’s simpler 1963 equations',960,1030,28,'i',tW,a*.85,'m')
    return dict(expo=1.1,fade=ss(q('e1')-.35,q('e1')+.1,t)*(1-ss(q('f1')-.45,q('f1')-.1,t)))
# --------------------------------------------- twin Earths
def wx(n): return lazy('wx'+n,lambda:np.load(f'../wx/{n}.npy',mmap_mode='r'))
LATG=np.degrees(np.arcsin(np.polynomial.legendre.leggauss(64)[0]))
def field(n,day,ks=(1,0)):
    """fields at a time, cubic in time; returned on a 512x256 regular grid, lon from -180"""
    from scipy.ndimage import map_coordinates
    D=wx(n);x=np.clip(day*8,1,len(D)-2.001);i=int(x);u=x-i;w=((-u**3+2*u*u-u)/2,(3*u**3-5*u*u+2)/2,(-3*u**3+4*u*u+u)/2,(u**3-u*u)/2)
    la=np.interp((np.arange(256)+.5)/256*180-90,LATG,np.arange(64));lo=((np.arange(512)+.5)/512*360-180)%360/360*128;o=[]
    for k in ks:
        F=sum(w[j]*D[i-1+j,k] for j in range(4)).T;F=np.concatenate([F[:,-6:],F,F[:,:6]],1);o.append(map_coordinates(F,np.meshgrid(la,lo+6,indexing='ij'),order=3,mode='nearest'))
    return np.stack(o,-1).astype('f4')
def pertf():
    def f():
        from scipy.ndimage import map_coordinates
        F=np.load('../wx/pert.npy').T;F=np.concatenate([F[:,-6:],F,F[:,:6]],1);la=np.interp((np.arange(256)+.5)/256*180-90,LATG,np.arange(64));lo=((np.arange(512)+.5)/512*360-180)%360/360*128
        return map_coordinates(F,np.meshgrid(la,lo+6,indexing='ij'),order=3,mode='nearest').astype('f4')
    return lazy('pf',f)
def setwx(n,day,p=False):
    F=np.maximum(field(n,day),0);_wt.write(np.ascontiguousarray(np.concatenate([F,(pertf() if p else 0*F[...,0])[...,None]],-1)).tobytes())
import datetime
WK5=None
def dayt(): 
    p=lazy('dt',lambda:(lambda I,K:I([k[0] for k in K],[k[1] for k in K]))(__import__('scipy.interpolate',fromlist=['x']).PchipInterpolator,[(q('f1')-1,0.13),(q('f3')-.9,.5),(q('f3')+.2,5.),(q('f3',0,1)+1.,6.),(q('f4')+.4,12.),(q('f4',0,1)+.9,12.9),(q('f5')+.9,19.35),(q('f5',0,1),19.47),(q('g1')+1,19.62)]))
    return p
VLA,VLO=42.,-35.
def s_twin(t,f):
    d=float(dayt()(t));clear();e=q('g1')-.1
    s=float(ss(q('f2')-.6,q('f2')+.9,t));am=float(ss(q('f2',2)+.3,q('f2',2)+1.2,t)*(1-ss(q('f3')-.5,q('f3')+.3,t)))
    la=VLA-14*(1-s);lo=VLO+(1-s)*22;r=470-55*s;cy=560+22*s
    if s<=0.001: setwx('a',d);globe(960,560,r,la,lo)
    else:
        x=480*s;setwx('a',d);globe(960-x,cy,r,la,lo,clip=(0,960 if s>.5 else 1920));setwx('b',d,True);globe(960+x,cy,r,la,lo,clip=(960+(1-s)*960,1920),mark=(0,0,0,am))
    dt=datetime.datetime(2026,1,1)+datetime.timedelta(days=d);a=win(t,q('f1',1),e,.6,.4)
    text(f'day {int(d)}',90,108,66,'c',tW,a);text(f'{dt.day} {dt.strftime("%B %Y")}',90,150,28,'i',tG,a)
    a2=win(t,q('f2')+.3,e,.6,.4);text('the model',480,1052,34,'im',tW,a2,'m');text('its twin',1440,1050,34,'im',tW,a2,'m')
    text('starting temperature: warmer / cooler by about 0.3 °C',960,1050,28,'im',tAM,am,'m')
    text('white: thick cloud   blue: moist air',1830,96,26,'i',tG,a*.8,'r')
    a=win(t,q('f5')+.8,e,.5,.4)
    if a>0:
        V=sph(40.7,-74.)@view(la,lo);x,y=V[0]*r,-V[1]*r;i,j=int((40.7+90)/180*256),int((180-74)/360*512)
        for cx,n in((480,'a'),(1440,'b')):
            T=field(n,d,(2,))[i,j,0]-273.15;th=np.linspace(0,2*np.pi,90);line(np.stack([cx+x+30*np.cos(th),cy+y+30*np.sin(th)],-1),AMB*1.6*a,2.6)
            line(np.array([[cx+x-24,cy+y+20],[cx-330,560+300]]),AMB*1.*a,1.8);hx=cx-330;fill(np.array([[hx-60,865],[hx+250,865]]),np.array([[hx-60,990],[hx+250,990]]),np.array([.004,.007,.013])*a,.78*a)
            text('New York',hx-40,905,29,'im',tW,a);text(('%+.0f °C'%T).replace('-','−'),hx-40,970,60,'im',tAM,a)
        text('air temperature about 1.5 km up',960,1050,28,'i',tG,a,'m')
    return dict(expo=1.15,fade=ss(q('f1')-.35,q('f1')+.4,t)*(1-ss(e-.35,e,t)))
# --------------------------------------------- butterfly
def wing():
    from PIL import ImageFilter
    S=1024
    def poly(pts,n=24): # closed Catmull-Rom
        P=np.array(pts,float);o=[]
        for i in range(len(P)):
            a,b,c,d=P[i-1],P[i],P[(i+1)%len(P)],P[(i+2)%len(P)]
            for u in np.linspace(0,1,n,endpoint=False): o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
        return [tuple(p) for p in o]
    fore=[(20,520),(150,330),(400,130),(700,28),(925,40),(990,130),(960,290),(860,430),(700,540),(420,585),(130,580)]
    hind=[(20,540),(200,540),(450,545),(690,560),(800,660),(800,800),(710,930),(560,1000),(380,1000),(230,900),(110,730)]
    out=np.zeros((S,S,4),'f4');r=np.random.default_rng(1)
    for pts,root in((hind,(20,575)),(fore,(20,560))):
        m=Image.new('L',(S,S));ImageDraw.Draw(m).polygon(poly(pts),fill=255);M=np.asarray(m.filter(ImageFilter.GaussianBlur(1.2)))/255.
        from scipy.ndimage import distance_transform_edt as edt
        D=edt(M>.5);y,x=np.mgrid[0:S,0:S];R=np.hypot(x-root[0],y-root[1]);an=np.arctan2(y-root[1],x-root[0])
        edge=np.clip((D-(26+60*(R/950)**2.2))/34,0,1);edge=edge*edge*(3-2*edge)
        vein=np.zeros((S,S))
        for th in np.linspace(an[M>.5].min()+.12,an[M>.5].max()-.1,9): vein=np.maximum(vein,np.exp(-((an-th-.05*np.sin(R/160))*R/(3.2))**2))
        cell=.88+.12*np.sin(R/9.+3*np.sin(an*6))
        blue=np.stack([.012+.04*(R/900),.16+.22*(R/900),.85+.1*np.cos(R/200)],-1)*cell[...,None]*(1-.72*vein[...,None])
        c=blue*edge[...,None]+np.array([.010,.008,.008])*(1-edge[...,None])
        # white spots in the dark border
        for th in np.linspace(an[M>.5].min()+.1,an[M>.5].max()-.08,11):
            k=(np.abs(an-th)<.03)&(M>.5)
            if k.any():
                rr=R[k].max()-26;px,py=root[0]+rr*np.cos(th),root[1]+rr*np.sin(th);c+=np.exp(-(((x-px)**2+(y-py)**2)/90.))[...,None]*np.array([.7,.7,.66])
        out[...,:3]=out[...,:3]*(1-M[...,None])+c*M[...,None];out[...,3]=np.maximum(out[...,3],M)
    return out
WP=ctx.program(vertex_shader='#version 330\nin vec3 p;in vec2 t;in vec3 n;in vec3 w;out vec2 u;out vec3 N;out vec3 Wp;void main(){u=t;N=n;Wp=w;gl_Position=vec4((p.x/960.-1.)*p.z,(1.-p.y/540.)*p.z,0.,p.z);}',
 fragment_shader='''#version 330
in vec2 u;in vec3 N;in vec3 Wp;out vec4 o;uniform sampler2D s;uniform vec3 eye;void main(){vec4 c=texture(s,u);if(c.a<.01)discard;vec3 V=normalize(eye-Wp),n=normalize(N);if(dot(n,V)<0.)n=-n;vec3 L=normalize(vec3(-.4,.9,.5));float d=.35+.75*max(dot(n,L),0.);float ir=pow(max(dot(n,normalize(L+V)),0.),6.);vec3 k=c.rgb/max(c.a,.01);k*=d;k+=k*vec3(.5,1.4,1.2)*ir*1.6;o=vec4(k*.62*c.a,c.a);}''')
wbf=ctx.buffer(reserve=6*44,dynamic=True);wva=ctx.vertex_array(WP,[(wbf,'3f 2f 3f 3f','p','t','n','w')])
BG=Pass('''uniform float t;float h(float n){return fract(sin(n)*43758.5);}
void main(){vec2 p=uv*vec2(1.777,1.);vec3 c=mix(vec3(.004,.014,.008),vec3(.02,.07,.03),uv.y);for(int i=0;i<46;i++){float k=float(i);vec2 q=vec2(h(k*1.7)*1.9-.05+.012*sin(t*.4+k),h(k*3.1+4.)*1.1-.05+.010*cos(t*.3+k*2.));float r=.035+.11*h(k*5.3);float d=length(p-q)/r;float e=smoothstep(1.,.86,d)*(.55+.45*smoothstep(.55,1.,d));vec3 cl=mix(vec3(.03,.16,.05),vec3(.30,.30,.08),h(k*7.7));c+=cl*e*(.05+.22*h(k*9.1)*h(k*9.1));}o=vec4(c,1);}''')
def s_fly(t,f):
    a0=q('g1')-.2;e=q('g2')-.1;clear();ctx.disable(moderngl.BLEND);BG(fb,t=t);add()
    def mk():
        w=wing();t_=ctx.texture((1024,1024),4,np.concatenate([w[...,:3]*w[...,3:],w[...,3:]],-1).astype('f4').tobytes(),dtype='f4');t_.filter=(moderngl.LINEAR,)*2;return t_
    T=lazy('wing',mk);u=(t-a0)/(e-a0)
    ph=(t-a0)*2*np.pi*1.25;fl=.62+.62*np.sin(ph);cam_=Cam((.9-.7*u,2.75,2.7-.4*u),(0,.10,.05),35);yaw=.5-.35*u;bob=.05*np.cos(ph)
    Ry=np.array([[np.cos(yaw),0,np.sin(yaw)],[0,1,0],[-np.sin(yaw),0,np.cos(yaw)]]);O=np.array([0,bob,0])
    def draw(sg):
        ax=np.array([sg*np.cos(fl),np.sin(fl),0]);U=np.array([[0,0],[1,0],[0,1],[0,1],[1,0],[1,1]],float);P=(U[:,:1]*ax+np.stack([np.zeros(6),np.zeros(6),(U[:,1]-.54)*1.22],-1))@Ry.T+O;n=np.cross(ax,(0,0,1.))@Ry.T;xy,z=cam_(P)
        v=np.concatenate([xy,z[:,None],U,np.tile(n,(6,1)),P],1).astype('f4');wbf.write(v.tobytes());T.use(0);WP['s']=0;WP['eye']=tuple(cam_.pos);wva.render(moderngl.TRIANGLES,6)
    for sg in sorted((-1,1),key=lambda s:(np.array([s*np.cos(fl)*.5,np.sin(fl)*.5,0])@Ry.T)@(cam_.pos/np.linalg.norm(cam_.pos))): draw(sg)
    for k in np.linspace(-.30,.34,40):
        w=.034*(1-((k-.02)/.36)**2)**.5*(1.25 if k<-.12 else 1);xy,z=cam_((np.array([[0,0.012,k]])@Ry.T)+O);r=w*cam_.px(z[0]);dots(xy,r,(.010,.010,.013),3,1.);dots(xy-[r*.3,r*.4],r*.5,(.02,.022,.03),2)
    for sg in(-1,1): s_=np.linspace(0,1,20);P=np.stack([sg*.17*s_,.02+.16*s_,-.31-.17*s_],-1)@Ry.T+O;xy,_=cam_(P);line(xy,(.008,.008,.010),2.4,1.);dots(xy[-1:],6,(.01,.01,.012),3,1.)
    return dict(expo=1.25,fade=ss(a0,a0+.45,t)*(1-ss(e-.35,e,t)))
# --------------------------------------------- the wall
def s_wall(t,f):
    clear((.003,.006,.011));e=q('h1')-.1;zz=float(ss(q('g2',LASTG)-.1,q('g2',LASTG)+1.5,t));span=20*(1-zz)+96*zz;X=lambda d:150+1640*d/span;y=600;A=win(t,q('g2')+.1,e,.6,.4)
    line(np.array([[150,y],[1790,y]]),np.array([.16,.2,.27])*A,1.6);stp=1 if zz<.35 else 10
    for d in range(0,100,1):
        x=X(d);k=A*(1 if d%10==0 else .7 if d%5==0 and zz<.6 else (1-ss(.1,.4,zz))*.5)
        if x<1795 and k>.02: line(np.array([[x,y],[x,y+(20 if d%10==0 else 10)]]),np.array([.3,.36,.45])*k,1.2)
        if x<1795 and d%10==0:text(str(d),x,y+58,30,'i',tG,A,'m')
    text('days ahead',1790,y+104,28,'i',tG,A,'r')
    def bar(d0,d1,col,a,hh=46):
        if d1<=d0 or a<=0:return
        x0,x1=X(d0),X(d1);fill(np.array([[x0,y-hh],[x1,y-hh]]),np.array([[x0,y-4],[x1,y-4]]),np.array(col)*a,.5*a);dots([[x1,y-hh/2]],46,np.array(col)*1.2*a,2)
    u=float(ss(q('g2',1),q('g2',1,1)-.2,t));bar(0,10*u,CY*.8,A);lab=1-float(ss(.15,.5,zz))
    text('good day-by-day forecasts today',X(5),y-80,32,'im',tCY,A*u*lab,'m')
    v=float(ss(q('g2',2)+1.2,q('g2',2,1)-.1,t));bar(10,10+5*v,GR*np.array([1,.55,1.6])*.5,A);text('measure ten times better',X(12.5),y+150,32,'im',(.6,.95,.72),A*v*lab,'m');line(np.array([[X(12.5),y+24],[X(12.5),y+112]]),np.array([.2,.5,.3])*A*v*lab,1.5)
    w=float(ss(q('g2',3)+.8,q('g2',3)+1.6,t));xw=X(14)
    if w>0:
        for k in range(26): blob(xw,y-150-300*(1-w)*0+0,9+k*.0,95,AMB*.05*A*w)
        line(np.array([[xw,y-330*w],[xw,y]]),AMB*1.2*A*w,3.4);text('about two weeks',xw,y-352,40,'im',tAM,A*w,'m');text('for day-to-day weather at middle latitudes',xw,y-406,26,'i',tG,A*w*lab,'m')
    h_=win(t,q('g2',LASTG-1)+.2,q('g2',LASTG)+.3,.5,.4)
    for i in range(9): arrow((xw+26+i*0,y-200),(150*h_,0),AMB*.12*h_,2.5,20)
    text('further?',xw+190,y-190,34,'ci',tAM,h_)
    text('three months',X(90),y-80,40,'im',tW,A*zz,'m');text('?',X(90),y-130,90,'c',tW,A*zz,'m')
    return dict(expo=1.05)
# --------------------------------------------- fifty worlds
ORD=np.random.default_rng(12).permutation(50)
def s_fifty(t,f):
    clear((.003,.006,.011));e=q('h2')-.1;A=win(t,q('h1')+.1,e,.5,.4);n=0
    for i in range(50):
        c,r=i%10,i//10;x=196+c*170;y=170+r*150;a=A*float(ss(q('h1')+.05+.07*i,q('h1')+.55+.07*i,t));rain=ORD[i]<35;b=float(ss(q('h1',2)-.2+.02*ORD[i],q('h1',2)+.2+.02*ORD[i],t))
        if a<=0: continue
        hi=np.array([.05,.09,.16])*(1-.45*b*rain)+np.array([.10,.09,.05])*b*(not rain);top,bot=hi*1.25,hi*.55
        fill(np.array([[x-76,y-62],[x+76,y-62]]),np.array([[x-76,y+62],[x+76,y+62]]),(top+bot)/2*a,a)
        blob(x,y+62,60,14,np.array([.02,.05,.04])*a)
        dr=np.random.default_rng(i);icon(x,y-10,2 if rain else 0,50,a*b,t+i*.37)
        if b<.99: # each world starts a little differently: a small swirl
            th=np.linspace(0,9,60);R_=4+3.4*th;q_=t*.6+.05*i;line(np.stack([x+R_*np.cos(th+q_),y+R_*.8*np.sin(th+q_)],-1),np.array([.3,.45,.6])*a*(1-b)*(th/9)[:,None],1.6)
        n+=rain and b>.6
    k=win(t,q('h1',2)-.1,e,.4,.4);text(f'rain in {n} of 50',960,975,50,'im',tCY,k,'m');text('=  70% chance of rain',960,1035,40,'im',tW,win(t,q('h1',2)+2.3,e,.4,.4),'m');text('an illustration of an ensemble forecast',1790,60,26,'i',tG,A*.8,'r')
    return dict(expo=1.1)
# --------------------------------------------- the crowd
NC=1000
def crowd(): return lazy('cr',lambda:np.load('cache/crowd.npy'))
BN=np.linspace(-62,42,27)
def hist(z): 
    h=np.histogram(z,BN)[0].astype(float);return np.convolve(np.pad(h,1,'edge'),[.25,.5,.25],'valid')
def s_crowd(t,f):
    D=crowd();e=q('i1')-.1;clear((.003,.005,.010));ts=max(0,t-(q('h2',1)+1.1));i=min(ts*48,D.shape[1]-2);k=int(i);S=D[:,k]*(1-(i-k))+D[:,k+1]*(i-k)
    cx,cy,sc=690,470,7.6;P0=np.array([cx,cy]);el=np.stack([L1*np.sin(S[:,0]),L1*np.cos(S[:,0])],-1)*100*sc+P0;tp=el+np.stack([L2*np.sin(S[:,1]),L2*np.cos(S[:,1])],-1)*100*sc
    A=win(t,q('h2')+.3,e,.6,.4);u=np.linspace(0,1,NC)[:,None];C_=CY*(1-u)+AMB*u;C_=C_[np.random.default_rng(2).permutation(NC)]
    g=.030+.0*ts;P=np.stack([np.tile(P0,(NC,1)),el,tp],1).astype(float);line(P[:,:2],np.repeat(C_[:,None],2,1)*g*A,1.);line(P[:,1:],np.repeat(C_[:,None],2,1)*g*A,1.)
    dots(tp,9,C_*.42*A,2);dots(tp,2.6,C_*.8*A,3)
    # one of them, singled out
    b=win(t,q('h3')+.1,q('h3',1)-.1,.4,.5)
    if b>0:
        j=int(np.argmin(np.abs(S[:,0]*0+D[:,:,0].std(1)-np.median(D[:,:,0].std(1)))));line(P[j,:2],np.array([1,1,1])*b,3.);line(P[j,1:],np.array([1,1,1])*b,3.);dots(tp[j:j+1],11,np.array([1.3,1.3,1.3])*b,3)
        text('which way next?',cx,1020,34,'i',tW,b,'m')
    a=win(t,q('h3',1)-.3,e,.7,.4);z=(cy-tp[:,1])/sc;h=hist(z);Z=lazy('ref',lambda:np.mean([hist(np.cos(D[:,m,0])*-L1*100-np.cos(D[:,m,1])*L2*100) for m in range(1000,D.shape[1],7)],0))
    x0=1330;yy=lambda v:cy-v*sc
    for m in range(26):
        y0,y1=yy(BN[m+1])+2,yy(BN[m])-2;fill(np.array([[x0,y0],[x0+h[m]*3.1,y0]]),np.array([[x0,y1],[x0+h[m]*3.1,y1]]),CY*.55*a,.4*a)
    ym=yy((BN[1:]+BN[:-1])/2);line(np.stack([x0+Z*3.1,ym],-1),AMB*1.4*a,3.);text('how many are at each height',x0,yy(BN[-1])-34,30,'im',tCY,a);text('the crowd’s long-run shape',x0+150,1020,30,'im',tAM,a)
    text('1,000 pendulums, all started within a millimetre',cx,70,30,'i',tG,win(t,q('h2',1),q('h3',1)-.2,.5,.5),'m')
    return dict(expo=1.1)
# --------------------------------------------- the planets
PL=[(.387,.2408,.24,(.75,.68,.6)),(.723,.6152,.45,(1.,.85,.55)),(1.,1.,.5,(.25,.55,1.)),(1.524,1.8808,.33,(1.,.36,.16))]
def s_plan(t,f):
    clear((.002,.003,.006));r=np.random.default_rng(3);e=q('j1')-.1;A=win(t,q('i1')-.1,e,.5,.4)
    dots(np.stack([r.uniform(0,1920,300),r.uniform(0,1080,300)],-1),r.uniform(1,2.4,300),np.array([.5,.6,.8])*(r.uniform(0,1,300)**3)[:,None]*A,3)
    u=(t-q('i1'))/(e-q('i1'));c=Cam((0,2.6-.3*u,4.4-.3*u),(.55,-.05,0),34);th=np.linspace(0,2*np.pi,240)
    xy,z=c([[0,0,0]]);blob(*xy[0],52,52,np.array([1,.6,.22])*.8*A);dots(xy,42,np.array([1.6,1.25,.8])*A,3)
    for a,T,s,cl in PL:
        X,_=c(np.stack([a*np.cos(th),0*th,a*np.sin(th)],-1));line(X,np.array(cl)*.22*A,1.5);p=-2*np.pi*(t-200)*.22/T+a*5
        for m in range(1): X,z=c([[a*np.cos(p),0,a*np.sin(p)]])
        tl=np.linspace(p+1.0,p,50);Y,_=c(np.stack([a*np.cos(tl),0*tl,a*np.sin(tl)],-1));line(Y,np.array(cl)*np.linspace(0,.9,50)[:,None]**2*A,2.5);dots(X,12+16*s,np.array(cl)*1.2*A,2);dots(X,5+11*s,np.array(cl)*1.1*A,3)
    x=1190;fill(np.array([[x-50,130],[1860,130]]),np.array([[x-50,560],[1860,560]]),np.array([.003,.006,.011])*A,.75*A)
    text('time for a small gap to grow ten times',x,190,30,'i',tG,A)
    for k,(n_,v,cl) in enumerate((('pendulum','about 1 second',tAM),('weather',WXTEN,tCY),('inner planets','about 10 million years',tW))):
        a=A*float(ss(q('i1',1)+.4*k if k<2 else q('i1',2)+1.6,q('i1',1)+.5+.4*k if k<2 else q('i1',2)+2.2,t));text(n_,x,275+k*105,32,'i',tG,a);text(v,x,320+k*105,46,'im',cl,a)
    return dict(expo=1.1)
WXTEN='about 5 days'
# --------------------------------------------- close
def s_end(t,f):
    A,B=base(),twin(HAIR);r0=q('j2',0,1)-3.9;ts=t-r0;u=float(ss(q('j1')+1,r0-.3,t))
    c=cmix(((68,38,34),TIP0-(3,1,0)),(FRONT['pos'],FRONT['tg']),u,(27,48))
    put(pt(f,c,lambda dt:PD.pair(st(A,ts+dt),st(B,ts+dt)),static=ts<-.1));fb.use();add();trail(c,B,ts,BLU,k=1.1,zz=ZB,dur=1.6);trail(c,A,ts,AMB,k=.9,zz=ZA,dur=1.6)
    return dict(expo=1.12,fade=ss(q('j1')-.35,q('j1')+.2,t)*(1-ss(DUR-2.,DUR-.3,t)))
LASTG=5
SC=[(0,s_open),(lambda:q('b1')-.05,s_cal),(lambda:q('b2')-.1+.3,s_ecl),(lambda:q('c1')-.15,s_same),(lambda:q('c2')-.12,s_gap),(lambda:q('d1')-.1,s_better),(lambda:q('e1')-.1,s_lor),(lambda:q('f1')-.2,s_twin),(lambda:q('g1')-.15,s_fly),(lambda:q('g2')-.1,s_wall),(lambda:q('h1')-.1,s_fifty),(lambda:q('h2')-.1,s_crowd),(lambda:q('i1')-.1,s_plan),(lambda:q('j1')-.1,s_end)]
def frame(t):
    f=int(round(t*24));s=[g for a,g in SC if t>=(a() if callable(a) else a)][-1]
    o=s(t,f) or {};finish(f,o.get('expo',1.),float(o.get('fade',1.)));flush();return read()
