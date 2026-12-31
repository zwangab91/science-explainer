import numpy as np,os
from gl3 import *
import sets as S,sea as SE
LOW=False;MC=dict(np.load('cache/mc.npz'));SIS=np.load('cache/sis.npy')
VR=.02946;GK=5.7708;TS=1103.   # m/s per photon; Gamma/k; us to stop
YE=np.array([1.,.52,.06]);HOT=np.array([1.35,.30,.10]);COLD=np.array([.25,.75,1.35]);tYE=(1.,.80,.42);tHOT=(1.,.56,.38);tRE=(1.,.45,.35);tBL=(.55,.80,1.)
def hue(s): # colour an atom would see; s=-1 redder .. 0 laser amber .. 1 bluer (exaggerated)
    X=[-1,-.5,0,.5,1];C=np.array([[1.25,.06,.03],[1.2,.24,.04],[1.,.52,.06],[.35,.95,.30],[.10,.55,1.35]]);return np.array([np.interp(s,X,C[:,i]) for i in range(3)])
def spd(v,v0,v1): u=np.clip((np.log(np.maximum(v,1e-6))-np.log(v0))/(np.log(v1)-np.log(v0)),0,1)[...,None];m=np.array([.85,.80,.95]);return np.where(u<.5,COLD*(1-2*u)+m*2*u,m*(2-2*u)+HOT*(2*u-1))
def pt(fn,z=1.):
    s=(960,540) if LOW else (1440,810);im,c=fn(*s,2 if LOW else None);put(im,z);fb.use();add();return c
SPP=lambda s,n:n if s is None else max(s,2)
def fd(t,a,b,i=.45,o=.35): return ss(a,a+i,t)*(1-ss(b-o,b,t))
# lit spheres, instanced, painter-sorted
BI=ctx.program(vertex_shader='#version 330\nin vec3 p;in vec4 c;out vec2 E;flat out vec4 C;void main(){E=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;C=c;vec2 u=p.xy+E*p.z;gl_Position=vec4(u.x/960.-1.,1.-u.y/540.,0,1);}',fragment_shader='''#version 330
in vec2 E;flat in vec4 C;out vec4 o;void main(){float r=length(E);if(r>1.)discard;float z=sqrt(1.-r*r);vec3 N=vec3(E.x,-E.y,z);float d=max(dot(N,normalize(vec3(-.5,.65,.6))),0.);float A=smoothstep(1.,.9,r)*C.a;vec3 k=C.rgb*(.10+.42*d+.55*pow(1.-z,2.5))+vec3(1)*pow(max(dot(reflect(vec3(0,0,-1),N),normalize(vec3(-.5,.65,.6))),0.),40.)*.4;o=vec4(k*A,A);}''')
bb=ctx.buffer(reserve=1<<20,dynamic=True);bva=ctx.vertex_array(BI,[(bb,'3f 4f /i','p','c')])
def balls(xy,r,col,a,z=None):
    n=len(xy);q=np.concatenate([xy,np.broadcast_to(r,(n,))[:,None],np.broadcast_to(col,(n,3)),np.broadcast_to(a,(n,))[:,None]],1)
    if z is not None: q=q[np.argsort(-z)]
    bb.orphan();bb.write(q.astype('f4').tobytes());bva.render(moderngl.TRIANGLE_STRIP,4,instances=n)
def seg(a,b,col,wd,tail=0.): # n segments with fading start
    a,b=np.asarray(a,float),np.asarray(b,float);xy=np.linspace(a,b,6,axis=1);k=np.linspace(tail,1,6)[None,:,None]**1.5;line(xy,np.asarray(col)[:,None]*k,np.asarray(wd)[:,None] if np.ndim(wd) else wd)
def photon(xy,d,col,s=17.,ph=0.,a=1.,nw=1.55):
    xy=np.atleast_2d(xy);n=len(xy);d=np.atleast_2d(d);col=np.atleast_2d(col)*np.broadcast_to(a,(n,))[:,None];k=d*nw/s*1.;packets(xy,s,k,np.broadcast_to(ph,(n,)),col*1.7,1.);dots(xy,s*2.6,col*.16,2)
def atom(x,y,r,col=(.42,.58,.85),a=1.,glow=0.):
    if glow>0: dots([[x,y]],r*3.2,YE*glow*.55,2)
    balls(np.array([[x,y]]),r,np.array(col)+YE*glow*.8,a)
def smoke(x,y,w,h,t,a,seed=0.):
    SM['r']=(x,y,w,h);SM['t']=t;SM['a']=float(a);SM['sd']=seed;smv.render(moderngl.TRIANGLE_STRIP,4)
SM=ctx.program(vertex_shader='#version 330\nuniform vec4 r;out vec2 u;void main(){u=vec2(gl_VertexID%2,gl_VertexID/2);vec2 p=vec2(r.x+(u.x-.5)*r.z,r.y-u.y*r.w);gl_Position=vec4(p.x/960.-1.,1.-p.y/540.,0,1);}',fragment_shader='''#version 330
in vec2 u;out vec4 o;uniform float t,a,sd;float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float f(vec2 p){return n(p)*.5+n(p*2.1+3.)*.27+n(p*4.3+7.)*.15+n(p*8.7)*.08;}
void main(){float y=u.y;vec2 p=vec2((u.x-.5)*3.,y*2.6-t*.62+sd);float bx=(f(vec2(sd,y*2.-t*.55))-.5)*1.5*y;float w=.035+.30*pow(y,.9);float x=(u.x-.5+bx*.30)/w;float d=exp(-x*x*1.4);float q=f(p*vec2(1.6,1.)+vec2(f(p*1.3+t*.1)*1.6,0));float s=smoothstep(.36,.72,q);float A=d*s*a*smoothstep(0.,.06,y)*pow(1.-y,1.3);o=vec4(vec3(.62,.60,.60)*A,A*.75);}''')
smv=ctx.vertex_array(SM,[])
# -------------------------------------------------- 1 burning glass
def s_burn(t,f):
    k=ss(.4,q('a1',2)+.15,t);cr=ss(q('a1',2)-.1,q('a2')+.5,t);c=pt(lambda W,H,s:S.burn_set(k,W,H,SPP(s,4),f,cr*.8));x,y,_=S.proj(c,(0,.1,0))
    sm=ss(q('a1',2)-.35,q('a1',2)+1.2,t)
    if sm>0: smoke(x,y,620,900,t,.85*sm)
    return dict(expo=1.0,fade=ss(.0,1.2,t)*(1-ss(q('a2')-.35,q('a2')-.05,t)))
# -------------------------------------------------- 2 chamber (title, prize card, ending)
def ch(t,f,az,el,d,sig=.22,br=1.8,beam=.06,tgt=(0,0,0),dim=1.,fov=27): return pt(lambda W,H,s:S.chamber_set(az,el,d,fov,sig,br,beam,W,H,SPP(s,3),f,tgt,dim))
def s_ch1(t,f):
    a,b=q('a2')-.1,q('b1');u=ss(a-2,b+1,t);T=win(t,q('a3',0,1)+.05,b-.3,.8,.5);w=1+.06*np.sin(t*1.7)+.03*np.sin(t*4.1)
    ch(t,f,.62-.42*u,.16-.08*u,58-31*u**.9,.21,1.8*w,.06*ss(a,a+1.6,t),(0,0,0),1-.55*T)
    text('Laser Cooling',960,300,150,'cb',(1,.95,.86),T,'m',2)
    text('sodium atoms',960,960,32,'i',tW,win(t,q('a2',1)+.5,q('a2',2)-.1),'m')
    return dict(expo=1.15,fade=fd(t,a,b-.05))
# -------------------------------------------------- 3 gas
RG=np.random.default_rng(5);NG=230;GX=RG.uniform(-1,1,(NG,3));GV=RG.normal(size=(NG,3))*np.sqrt(1.380649e-23*300/(22.98977*1.66054e-27))
def gfac(t): return float(np.exp(np.interp(t,[0,q('b2')+.1,q('b2',0,1)+.2,400],np.log([1,1,.012,.010]))))
GT=np.linspace(0,60,3000);GD=np.cumsum([gfac(x) for x in GT])*(GT[1]-GT[0])
def s_gas(t,f):
    clear();a,b=q('b1')-.1,q('c1')-.05;k=gfac(t);D=np.interp(t,GT,GD);hf=np.array([4.2,2.3,2.6]);sc=.0052
    p=GX*hf+GV*sc*D;per=4*hf;w=(p+hf)%per;ref=w>2*hf;p=np.where(ref,per-w,w)-hf;v=GV*np.where(ref,-1,1)*k
    az=-.32+.035*(t-a);c=Cam((9.6*np.sin(az),1.5,9.6*np.cos(az)),(0,-.12,0),36);sp=np.linalg.norm(v,axis=1)
    for i in range(3):
        for s1 in(-1,1):
            for s2 in(-1,1):
                e=np.array([[0.,0,0],[0,0,0]]);e[:,i]=[-hf[i],hf[i]];e[:,(i+1)%3]=s1*hf[(i+1)%3];e[:,(i+2)%3]=s2*hf[(i+2)%3];xy,z=c(e);line(np.linspace(xy[0],xy[1],8),np.array([.12,.24,.38])*(.9 if z.mean()<9.6 else .4),1.2)
    xy,z=c(p);x2,_=c(p-v*sc*.10);col=spd(sp,6,900);seg(x2,xy,col*.55*np.clip(9/z,.5,1.4)[:,None],56/z);balls(xy,np.clip(98/z,5,24),col*.9,np.clip((14-z)/4,.35,1),z)
    A=win(t,q('b1',2)+.2,b-.3);ms=np.sqrt(8/3/np.pi)*np.sqrt((GV**2).sum(1).mean())*k*0+526*k
    text('typical speed',720,985,30,'i',tG,A,'r');text('%d m/s'%round(ms) if ms>9.95 else '%.0f m/s'%ms,740,985,42,'im',tuple(np.clip(np.array(tHOT)*(1-ss(0,1,1+np.log(k)/4.4)*1)+0,0,1)) if 0 else tW,A)
    Tm=300*k*k;text('temperature',1240,985,30,'i',tG,A,'r');text('300 K (27 °C)' if k>.99 else ('%.0f K'%Tm if Tm>9.95 else '%.1f K'%Tm if Tm>.995 else '%.2f K'%Tm),1260,985,42,'im',tW,A)
    text('slow',930+0,1040,24,'i',tBL,A);text('fast',1010,1040,24,'i',tHOT,A)
    return dict(fade=fd(t,a,b))
# -------------------------------------------------- 4 bowling
def s_bowl(t,f):
    B=S.bowl_sim();a,b=q('c1')-.05,q('c2')-.1;tm=t-q('c1',2)+1.05;tm=max(tm,-9);
    x=np.interp(tm,np.arange(len(B['x']))/96,B['x'],left=None) if tm>=0 else 200*tm
    if tm<0: tm2=0
    cx=x+18;n=int(np.interp(max(tm,0),np.arange(len(B['n']))/96,B['n'])+1e-6);v=float(np.interp(max(tm,0),np.arange(len(B['v']))/96,B['v']))
    def fn(W,H,s): 
        if tm<0: return S.bowl_set(tm,cx,(t-a)/(b-a),W,H,SPP(s,8),f,pre=True)
        return S.bowl_set(tm,cx,(t-a)/(b-a),W,H,SPP(s,8),f)
    pt(fn);A=win(t,q('c1',2)-.2,b-.2)
    text('hits',600,985,30,'i',tG,A,'r');text(str(n),620,985,44,'im',tW,A);text('speed',1180,985,30,'i',tG,A,'r');text('%.2f m/s'%(max(v,0)/100),1200,985,44,'im',tW,A)
    text('simulated: 6 kg ball, 2.7 g ping-pong balls',960,1040,24,'i',tG,A,'m')
    return dict(expo=1.5,fade=fd(t,a,b))
# -------------------------------------------------- 5 one atom, head-on photons
HR=np.random.default_rng(12);H1=[q('c2',2)+1.05,q('c2',2)+2.75,q('c3',0)+1.3,q('c3',2)+.1,q('c3',3)+.25,q('c3',3)+1.0,q('c3',4)+.2,q('c3',4)+.75]
_d=HR.normal(size=(400,2));_d/=np.linalg.norm(_d,axis=1)[:,None];ED=_d;ED[0]=(-.45,-.89);ED[1]=(.62,.78);ED[2]=(-.8,.6);ED[3]=(.35,-.94);ED[4]=(-.55,.83);ED[5]=(.9,-.43);ED[6]=(-.2,-.98);ED[7]=(.5,.86)
C4a,C4b=q('c4')+.1,q('c4',1,1)-.45
_u=np.linspace(0,1,2000);_w=np.clip(_u/.25,0,1)**2*np.clip((1-_u)/.03,0,1)**.4;_N=np.cumsum(_w);_N/=_N[-1]
def nhit(t): return len(H1)+(33944-len(H1))*float(np.interp((t-C4a)/(C4b-C4a),_u,_N)) if t>C4a else sum(t>=h for h in H1)
BT=np.linspace(q('c2')-1,q('d1')+1,3000);BD=np.cumsum([max(1000-VR*nhit(x),0) for x in BT])*(BT[1]-BT[0])
def rail(t,dist,col=(.10,.17,.27),y=(330,760),k=1.):
    r=np.random.default_rng(9);n=90;X=r.uniform(0,2300,n);Y=r.uniform(30,840,n);dz=r.uniform(.3,1.2,n);x=(X-dist*dz)%2300-190;return x,Y,dz
def s_push(t,f):
    clear();a,b=q('c2')-.15,q('d1')-.1;n=nhit(t);v=max(1000-VR*n,0);D=np.interp(t,BT,BD)*.62;x,Y,dz=rail(t,D);ln=4+.085*v*dz;seg(np.stack([x+ln,Y],1),np.stack([x,Y],1),np.array([.10,.19,.32])[None]*dz[:,None],1.2,.1)
    cx,cy=760,455;R=66;fl=0.
    for i,h in enumerate(H1):
        s=t-h
        if -2.4<s<0: photon([[cx+R*.6-s*620,cy]],[-1,0],YE,20,-t*26,ss(-2.4,-2.0,s))
        g=.42
        if 0<=s<g: fl=max(fl,np.clip(s/.05,0,1))
        if s>=g: fl=max(fl,np.exp(-(s-g)*9));p=np.array([cx,cy])+ED[i]*(R*.8+(s-g)*620);photon([p],ED[i],YE*.8,20,-t*26,np.clip(1.6-(s-g),0,1))
    st=ss(C4a,C4a+.7,t)*(1-ss(C4b-.12,C4b+.25,t))
    if st>0:
        r=np.random.default_rng(f);m=70;xx=r.uniform(cx+R*.6,2000,m)if 0 else (cx+R*.7+(np.arange(m)*41.3-t*1500*1.)%1300);yy=cy+18*np.sin(np.arange(m)*2.4);photon(np.stack([xx,yy],1),[-1,0],YE*.55,17,-t*26,st*np.clip((2010-xx)/300,0,1))
        k=np.arange(120);h=(t*3.1+k*.6180339)%1;e=_d[(k*7+np.floor(t*3.1+k*.618)).astype(int)%400];photon(np.array([cx,cy])+e*(R*.8+h[:,None]*700),e,YE*.42,17,-t*26,st*(1-h));fl=max(fl,st)
    atom(cx,cy,R,glow=fl)
    text('laser light',1560,372,30,'i',tYE,win(t,q('c2')+.4,q('c3',2)-.2),'m')
    A=fd(t,q('c2',2)-.2,b-.1);sv_='%.2f'%v if t<C4a+.4 else '%d'%round(v)
    text('speed',600,905,30,'i',tG,A,'r');text((f'{v:,.2f}' if t<C4a+.35 else f'{int(round(v)):,}')+' m/s',620,908,54,'im',tW,A)
    text('hits',1190,905,30,'i',tG,A,'r');text(f'{int(n):,}',1210,908,54,'im',tYE,A)
    A2=win(t,q('c2',2)+1.3,q('c3',1)+.3);text('−0.03 m/s per hit',620,960,28,'i',tYE,A2)
    B=win(t,C4a+.3,b-.1);text('time',1190,960,28,'i',tG,B,'r');text('%.2f thousandths of a second'%(max(n-8,0)/33944*TS/1e3),1210,960,30,'im',tW,B)
    text('sodium, laser at full strength and kept in tune as the atom slows',960,1035,24,'i',tG,B,'m')
    return dict(fade=fd(t,a,b))
# -------------------------------------------------- 6 the problem: pushes from both sides
def flow(t,x0,x1,y,n,sp,d,col,a,s=17,seed=1,stop=None):
    r=np.random.default_rng(seed);L=abs(x1-x0);u=(r.uniform(0,1,n)+t*sp/L)%1;x=x0+(x1-x0)*u;yy=y+r.uniform(-1,1,n)*16;al=np.clip(u/.12,0,1)*np.clip((1-u)/.04,0,1);photon(np.stack([x,yy],1),[d,0],col,s,-t*26,a*al)
def s_prob(t,f):
    clear();a,b=q('d1')-.15,q('d3')-.1;cy=470
    bh=q('d1',1)+.2;both=q('d1',2)+.1;wn=q('d2')-.1
    # speed (illustrative): 1 -> pushed up -> constant
    V=lambda x:.35+.9*ss(bh,both+.4,x);D=sum(V(x)*.02 for x in np.arange(a,min(t,wn),.02))*900+(max(t-wn,0)*900)
    st=t<wn+.05
    if t<wn+.3:
        k=1-ss(wn-.2,wn+.2,t);x,Y,dz=rail(t,D);ln=6+60*V(t)*dz;seg(np.stack([x+ln,Y],1),np.stack([x,Y],1),np.array([.10,.19,.32])[None]*dz[:,None]*k,1.2,.1);cx=900
        flow(t,-60,cx-50,cy,15,620,1,YE,k*ss(bh-.7,bh,t),19,1);flow(t,1980,cx+50,cy,15,620,-1,YE,k*ss(both-.5,both+.2,t),19,2)
        atom(cx,cy,60,a=k,glow=k*.6*ss(bh,bh+.4,t));arrow((cx,cy+120),(70+170*V(t),0),np.array(tW)*k*.8,3,18);text('speed',cx,cy+170,28,'i',tW,k)
        text('from behind: speeds up',480,cy-80,32,'i',tYE,win(t,bh,both+.1)*k,'m');text('pushes cancel',960,cy+290,36,'i',tYE,ss(both+.5,both+1,t)*k,'m')
    if t>wn-.2: # what we want: a headwind, whichever way (wanted force, not yet explained)
        k=ss(wn,wn+.4,t);T0=q('d2',1)+1.0;ang=np.interp(t,[wn,T0,T0+.55,T0+1.3,T0+1.85,T0+2.5,T0+3.0],[0,0,1,1,1.62,1.62,2.35])*np.pi*.86;ang=np.mean([np.interp(t+d,[wn,T0,T0+.55,T0+1.3,T0+1.85,T0+2.5,T0+3.0],[0,0,1,1,1.62,1.62,2.35]) for d in np.linspace(-.12,.12,5)])*np.pi*.86;d=np.array([np.cos(ang),np.sin(ang)*.75]);d/=np.linalg.norm(d);nrm=np.array([-d[1],d[0]]);c0=np.array([960,cy])
        r=np.random.default_rng(4);n=110;u=(r.uniform(0,1,n)+t*1.15)%1;w=r.uniform(-1,1,n);p=c0+d[None]*(640-560*u)[:,None]+nrm[None]*(w*(150-100*u**2))[:,None];al=np.clip(u/.2,0,1)*np.clip((1-u)/.15,0,1)*k;seg(p+d*105,p,YE[None]*(.55*al)[:,None],2.2,0.)
        atom(*c0,60,a=k,glow=.35*k);arrow(c0+d*78,d*150,np.array(tW)*.85*k,3.5,22);text('headwind',*(c0+d*560+nrm*0+np.array([0,-0 if abs(d[1])>.3 else -190])),36,'i',tYE,k*(1-ss(T0-.3,T0,t)),'m')
    return dict(fade=fd(t,a,b))
# -------------------------------------------------- 7 boats
def bt(t): return t-q('d3')+1.2
def s_boats(t,f):
    a,b=q('d3')-.1,q('d4')-.1;tm=bt(t);mid=bt(q('d3',2)+1.9);x0=SE.VB*(tm-mid)-2.0;x1=-SE.VB*(tm-mid)+2.6;u=(t-a)/(b-a)
    c=Cam((0,4.7-.5*u,17.2-1.3*u),(0,.15,0),36);SE.sea(tm,c,x0,x1)
    t1=q('d3',1)+.4;n=[int(np.floor(SE.crest_phase(xf(tm),tm))-np.floor(SE.crest_phase(xf(bt(t1)),bt(t1)))) for xf in(lambda z:SE.VB*(z-mid)-2.0,lambda z:-SE.VB*(z-mid)+2.6)]
    A=win(t,t1,b-.2)
    for x,z,lab,k,col,qq in((x0,-1.6,'into the waves',n[0],(1.,.72,.62),2),(x1,1.9,'with the waves',n[1],(.72,.86,1.),3)):
        p,_=c([[x,3.75 if z<0 else 3.55,z]]);p=np.array(p)
        if z<0: o_,_=c([[x1,3.55,1.9]]);p[0,1]-=86*(1-ss(230,400,abs(p[0,0]-o_[0,0]))) # lift the far boat's label while the boats pass
        A1=A*(1 if t>q('d3',qq)-.3 else .75);text(lab,p[0,0],p[0,1]-30,28,'i',(1,1,1),A1,'m');text('1 wave' if k==1 else f'{max(k,0)} waves',p[0,0],p[0,1]+12,38,'im',col,A1,'m')
    text('wave count for each boat; same speed, opposite ways',960,1035,24,'i',(.95,.93,.9),A,'m')
    return dict(expo=.52,bk=.06,fade=fd(t,a,b))
# -------------------------------------------------- 8 Doppler shift of light
def s_dopp(t,f):
    clear();a,b=q('d4')-.1,q('e1')-.1;cy=430;turn=q('d4',3)-.35;vs=ss(q('d4',1)-.2,q('d4',1)+.6,t)*(1-ss(turn-.5,turn,t))-ss(turn,turn+.6,t)
    vv=lambda x:ss(q('d4',1)-.2,q('d4',1)+.6,x)*(1-ss(turn-.5,turn,x))-ss(turn,turn+.6,x)
    X=sum(vv(x) for x in np.arange(a,t,.02))*.02*130;cx=620+X;lam=120.;c_=300.
    ph=lambda x:(x+c_*(t-a))/lam   # crests move left
    xs=np.arange(-200,2100,lam);x0=xs-(c_*(t-a))%lam
    for x in x0:
        if x<-20:continue
        y=np.linspace(-1,1,24);bulge=0;cc=YE*(.50 if x>cx else .22);line(np.stack([np.full(24,x),cy+y*230],1),cc[None]*(1-y[:,None]**2)**.8,2.4)
        line(np.stack([np.full(24,x),cy+y*230],1),cc[None]*.12*(1-y[:,None]**2),13)
    e=ph(cx)%1;sh=vs*.95;col=hue(sh);fl=np.exp(-e*5)
    dots([[cx,cy]],150,col*(.18+.35*fl),2);atom(cx,cy,54,col=np.array([.35,.42,.55])+col*.35*fl)
    if abs(vs)>.05: arrow((cx+np.sign(vs)*70,cy),(np.sign(vs)*110*abs(vs),0),np.array(tW)*.9,3.4,20)
    A=win(t,q('d4')+.2,b-.2);text('light',1700,cy-262,30,'i',tYE,A,'m')
    # strip: colour the atom sees
    Y=865;n=60;xx=np.linspace(560,1360,n);wv=np.linspace(560,1360,300);k=2*np.pi/lam*(1+.43*vs);
    text('what the light is',540,Y-62,28,'i',tG,A,'r');line(np.stack([wv,Y-72+20*np.sin(2*np.pi*(wv+c_*(t-a))/lam)],1),YE*.9,3)
    phs=2*np.pi*sum((1+.43*vv(x)) for x in np.arange(a,t,.02))*.02*c_/lam;text('what the atom sees',540,Y+38,28,'i',tW,A,'r');line(np.stack([wv,Y+28+20*np.sin(k*wv+phs)],1),col*1.0,3.4)
    text('bluer',1390,Y+38,34,'im',tBL,A*ss(.4,.9,vs));text('redder',1390,Y+38,34,'im',tRE,A*ss(.4,.9,-vs))
    text('shift hugely exaggerated',960,1035,24,'i',tG,win(t,q('d4',2)-.2,b-.2),'m')
    return dict(fade=fd(t,a,b))
# -------------------------------------------------- 9 tuning (real Monte Carlo events)
EA,EB=MC['A'],MC['B'];PX=np.arange(-7,7.001,.02)
QA=(q('e2',3)-.1,q('e2',5,1)+.7);QB=(q('e3')+1.0,q('e3',1,1)+.9);NA_=int(np.argmax(np.abs(EA[:,1])<2.15));NB_=int(np.argmax(np.abs(EB[:,1])<2.15))
def tmap(Q,E,n): return lambda ev:Q[0]+(ev/E[n,0])*(Q[1]-Q[0])
def dial(t,cx,cy,w,h,dl,dr,a,al,ar,show=1.,labels=True):
    """atom's response against colour as the atom sees it (units: natural width). dl,dr = light from left / right"""
    X=lambda d:cx+d/7*w;L=1/(1+4*PX**2);x=X(PX);y=cy-h*L*show;c=np.array([hue(p/3.4) for p in PX])
    fill(np.stack([x,y],1),np.stack([x,np.full_like(x,cy)],1),c*.20*a*(.12+L[:,None]),0.);line(np.stack([x,y],1),c*.95*a,2.2);line([[cx-w,cy],[cx+w,cy]],np.array([.25,.32,.42])*a,1.2)
    for d,k,up in((dl,al,1),(dr,ar,1)):
        if k>.01: L1=1/(1+4*d*d);line([[X(d),cy+16],[X(d),cy-h*1.12]],hue(d/3.4)*k*a*.8,2.);dots([[X(d),cy-h*L1*show]],13,hue(d/3.4)*1.6*k*a+.25*k*a,2);dots([[X(d),cy-h*L1*show]],5,np.array([1,1,1.])*k*a,3)
    return X
def s_tune(t,f):
    clear();a,b=q('e1')-.1,q('f1')-.1;cx,cy=960,310;R=56
    e2=q('e2',1)+.2;m=ss(q('e1',1)+.3,q('e1',1)+1.9,t)*(1-ss(e2,e2+1.1,t));lz=-5.19*0+5.19*m*(-1)
    red=ss(e2,e2+1.1,t);d0=lz-1.0*red
    phase2=t>QA[1]+.75;E,Q,n_=(EB,QB,NB_) if phase2 else (EA,QA,NA_);i=int(np.interp(t,Q,[0,n_])+1e-9)
    v0=E[0,1]*(ss(QA[0]-2.4,QA[0]-1.2,t) if not phase2 else ss(QB[0]-1.0,QB[0]-.35,t));v=float(E[i,1]) if t>Q[0] else v0
    if not phase2: v*=1-ss(QA[1]+.35,QA[1]+.75,t)
    # scenery slides past at the atom's velocity
    if not hasattr(s_tune,'c'):
        ts=np.arange(a,b+1,1/24);vs=[]
        for tt in ts:
            p2=tt>QA[1]+.75;E_,Q_,m_=(EB,QB,NB_) if p2 else (EA,QA,NA_);k_=int(np.interp(tt,Q_,[0,m_])+1e-9);vv=E_[k_,1] if tt>Q_[0] else E_[0,1]*(ss(QA[0]-2.4,QA[0]-1.2,tt) if not p2 else ss(QB[0]-1.0,QB[0]-.35,tt))
            if not p2: vv*=1-ss(QA[1]+.35,QA[1]+.75,tt)
            vs.append(vv)
        s_tune.c=(ts,np.cumsum(vs)/24)
    D=np.interp(t,*s_tune.c)*62;x,Y,dz=rail(t,D);Y=Y*.62;ln=np.clip(v*9*dz,-90,90);seg(np.stack([x+ln,Y],1),np.stack([x,Y],1),np.array([.10,.19,.32])[None]*dz[:,None],1.2,.1);dots(np.stack([x,Y],1),2.2,np.array([.10,.19,.32])[None]*dz[:,None],2)
    SP=900.;on=ss(a+.3,a+1.,t);fl=0.;two=ss(e2-.6,e2+.3,t)
    # hits: every event of the simulation is one absorbed photon
    if t>Q[0]-1.2:
        T=Q[0]+np.arange(1,n_+1)/n_*(Q[1]-Q[0]);s=t-T;d=E[1:n_+1,3]
        w=(s<0)&(s>-1.15);xx=cx-d*(R*.6-s*SP);yy=cy+12*np.sin(np.arange(len(T))*2.399);cl=np.where(d[:,None]>0,hue((d0-v/GK)/3.4),hue((d0+v/GK)/3.4));photon(np.stack([xx,yy],1)[w],np.stack([d,d*0],1)[w],YE[None]*np.ones((w.sum(),1)),16,-t*26,.62*np.clip((s[w]+1.15)/.2,0,1)) if w.any() else 0
        o=(s>=0)&(s<.55);e=E[1:n_+1,4:6]/(np.linalg.norm(E[1:n_+1,4:6],axis=1)[:,None]+1e-6)
        if o.any(): photon((np.array([cx,cy])+e*(R*.8+s[:,None]*SP*.8))[o],e[o],YE[None]*.6*np.ones((o.sum(),1)),15,-t*26,(1-s[o]/.55)*.8)
        fl=float(np.exp(-np.where(s>=0,s,9)*14).sum()*.5)
    # light that is not absorbed goes past, both sides
    pas=on*(1. if t<Q[0] else 1.);hitk=1/(1+4*d0**2)*(t<e2)*0
    def through(dr,a_,sd):
        r=np.random.default_rng(sd);n=26;u=(r.uniform(0,1,n)+t*SP/2300)%1;x=(-190+2300*u) if dr>0 else (2110-2300*u);y=cy+r.choice([-1,1],n)*r.uniform(26,48,n);photon(np.stack([x,y],1),[dr,0],YE*.26,14,-t*26,a_)
    abv=1/(1+4*d0**2) if t<e2-.3 else 0
    res=(1-m)*(1-ss(q('e2')-.1,q('e2')+.3,t)) if t<q('e2')+.4 else 0
    through(1,on*(1-.85*res),3)
    if two>0: through(-1,two,7)
    if res>.02 and t<q('e2'): # in tune: absorbed
        flow(t,-60,cx-40,cy,20,SP,1,YE,res*on,16,5);k=np.arange(40);h_=(t*2.1+k*.618)%1;e=_d[(k*7+np.floor(t*2.1+k*.618)).astype(int)%400];photon(np.array([cx,cy])+e*(R*.8+h_[:,None]*420),e,YE*.5,15,-t*26,res*on*(1-h_));fl=max(fl,res*on)
    atom(cx,cy,R,glow=min(fl,1.1))
    if abs(v)>.3 and t>QA[0]-2.4: arrow((cx+np.sign(v)*(R+14),cy),(v*27,0),np.array(tW)*.9,3.4,20)
    Av=win(t,QA[0]-1.9,b-.2);text('%.1f m/s'%abs(v),cx,cy-R-34,32,'im',tW,Av,'m')
    # dial
    A=ss(q('e1')+.2,q('e1')+.9,t)*(1-ss(b-.35,b,t));al=1.;dl,dr=d0-v/GK*(two>0),d0+v/GK*(two>0);X=dial(t,960,905,640,215,dl,dr,A,1.,two*(1 if True else 0))
    text('redder',330,960,28,'i',tRE,A);text('bluer',1590,960,28,'i',tBL,A,'r');text('color, as the atom sees it',960,968,26,'i',tG,A,'m')
    A1=win(t,q('e1')+.6,q('e2')+.2);text('the one color this atom absorbs',1010,700,30,'i',tW,A1)
    A2=win(t,q('e1',1)+2.0,q('e2')-.1);
    if A2>0: line([[X(-5.19),855],[X(0),855]],np.array(tG)*.7*A2,1.3);text('off by one part in ten million',X(-2.75),840,26,'i',tW,A2,'m');text('laser',X(-5.19),655,28,'i',tYE,A2,'m')
    A3=win(t,e2+.3,QA[0]-1.9);text('lasers set slightly too red',X(-1)-24,690,30,'i',tYE,A3,'r')
    sp_=abs(v)/GK;Al=win(t,QA[0]-1.2,QA[1]+.4)+win(t,QB[0]-.1,b-.25)
    if Al>.01:
        s_=np.sign(v) if abs(v)>.2 else 1;dn,up=d0-abs(v)/GK,d0+abs(v)/GK;k=ss(.12,.4,sp_)
        text('light ahead: in tune' if up>-.55 else 'light ahead',max(X(up)+22,1030),712,30,'im',tW,Al*k);text('light behind: out of tune',X(dn)-18,790,28,'i',tRE,Al*k,'r')
        nl=int((E[1:i+1,3]>0).sum());nr=int((E[1:i+1,3]<0).sum())
        text('hits from the left',110,150,28,'i',tG,Al);text(str(nl),110,205,48,'im',tYE,Al);text('hits from the right',1810,150,28,'i',tG,Al,'r');text(str(nr),1810,205,48,'im',tYE,Al,'r')
    text('simulated hit by hit for sodium; colors exaggerated',960,1035,24,'i',tG,win(t,QA[0],b-.2),'m')
    return dict(fade=fd(t,a,b))
# -------------------------------------------------- 10 optical molasses, 3-D Monte Carlo
MX,MV,MT,DT=MC['X'],MC['V'],MC['T'],float(MC['DT'])
def beams3(c,al,R=.55,L=3.6):
    for ax in range(3):
        d=np.zeros(3);d[ax]=1;p=np.array([-d*L,d*L]);xy,z=c(p)
        if (z<.3).any(): p[np.argmin(z)]=d*(1 if z[1]<z[0] else -1)*.0+p[np.argmax(z)]*-.45;xy,z=c(p)
        w=c.f*R/z*.62;s=np.linspace(0,1,40)[:,None];zz=1/((1-s)/z[0]+s/z[1]);pp=xy[0]+(xy[1]-xy[0])*s;ww=(c.f*R*.62/zz)[:,0];fa=np.clip(np.minimum(s,1-s)*5,0,1)
        for k in np.linspace(.06,1.35,26): line(pp,YE[None]*.0125*np.exp(-k*k*1.6)*al*fa,ww*k)
def molstate(tu): i=tu*1e-6/DT;i=min(max(i,0),len(MX)-1.01);j=int(i);w=i-j;return j,MX[j]*(1-w)+MX[j+1]*w,MV[j]
def shade(y0,y1,a=.8):
    for i in range(24): u=i/24;fill(np.array([[0.,y0+(y1-y0)*u],[1920,y0+(y1-y0)*u]]),np.array([[0.,1080],[1920,1080]]),(0,0,0),1-(1-a)**(1/24))
def draw_mol(t,tu,c,al=1.,zoom=1.,trail=26,tr_a=.5,beam=1.,r0=1.,xf=None):
    j,x,v=molstate(tu);U=4e3*zoom;beams3(c,beam);xy,z=c(x*U);sp=np.linalg.norm(v,axis=1);col=spd(sp,.35,7.)
    ks=np.linspace(max(j-trail,0),j,14).astype(int);P=np.concatenate([MX[ks],x[None]])*U;pp,zz=c(P);pp=pp.transpose(1,0,2);ok=(zz.min(0)>.4);k=np.linspace(0,1,15)[None,:,None]**1.6;line(pp[ok],col[ok][:,None]*k*tr_a*al*np.clip(6/z[ok],.3,1.2)[:,None,None],1.4)
    ok&=(np.abs(xy[:,0]-960)<1100);balls(xy[ok],np.clip(62*r0/z[ok],3.,30),col[ok]*.95,al*np.clip(z[ok]-.5,0,1)*(1 if xf is None else np.clip((xf-xy[ok][:,0])/160,0,1)),z[ok]);return j
FT0,FT1=q('f1')-.1,q('g1')-.1
def ftime(t): return float(np.interp(t,[FT0,q('f1',1)+.4,q('f2')-.2,q('f2',0,1)+.3,FT1+.2],[0,18,62,190,520]))
def fmtT(T): return '%.0f thousandths of a degree'%(T*1e3) if T>9.95e-3 else '%.1f thousandths of a degree'%(T*1e3) if T>.995e-3 else '%d millionths of a degree'%(round(T*1e5)*10)
def tsm(j): return float(MT[max(j-6,0):j+7].mean()) if j<500 else float(MT[j-200:j+200].mean())
def s_mol(t,f):
    clear();a,b=FT0,FT1;tu=ftime(t);az=.62+.028*(t-a);d=kf(t,(a,7.6),(q('f2')+1,6.2),(b,4.7));c=Cam((d*np.sin(az)*.93,d*.40,d*np.cos(az)*.93),(0,-.12*d/6,0),36);bm=ss(a+.2,a+1.6,t)
    j=draw_mol(t,tu,c,beam=bm);shade(880,1010);A=win(t,q('f1',1)+.2,b-.2)
    T=tsm(j);text('temperature',470,985,30,'i',tG,A,'r');text(fmtT(T),490,985,38,'im',tCY,A)
    text('time',1420,985,30,'i',tG,A,'r');text('%d millionths of a second'%round(tu),1440,985,34,'im',tW,A)
    text('slow',330,1040,24,'i',tBL,A);text('fast',400,1040,24,'i',tHOT,A);text('simulated with light everywhere in view; beams drawn narrow',1690,1040,24,'i',tG,A,'r')
    text('optical molasses',960,130,66,'ci',(1.,.97,.90),win(t,q('f2',2)+.7,b-.2),'m')
    return dict(fade=fd(t,a,b),bk=.075)
# -------------------------------------------------- 11 where the heat goes
def s_heat(t,f):
    clear();a,b=q('g1')-.1,q('g2')-.1;cx,cy=960,400;R=70;P=2.55;t0=q('g1',1)-.75;fl=0;done=0
    for i in range(7):
        h=t0+P*i;s=t-h
        if s<-1.6: break
        g=.38;out=ED[[3,5,7,3,5,3,7][i]]*np.array([1 if i%2 else 1,1]);out=np.array([abs(out[0])*(1 if i%2==0 else -1),out[1]]);
        if s<0: photon([[cx+R*.6-s*640,cy]],[-1,0],hue(-.30),28,-t*24,ss(-1.6,-1.2,s))
        elif s<g: fl=np.clip(s/.05,0,1)
        else:
            fl=max(fl,np.exp(-(s-g)*8));e=out/np.linalg.norm(out);photon([np.array([cx,cy])+e*(R*.8+(s-g)*430)],e,hue(.42),28,-t*24,np.clip(2.-(s-g),0,1),1.9)
            done=i+ss(g,g+.7,s) if s<P else i+1
    v=1-.115*done;x,Y,dz=rail(t,np.interp(t,[a,b],[0,4200]));Y=Y*.8;ln=70*v*dz;seg(np.stack([x+ln,Y],1),np.stack([x,Y],1),np.array([.10,.19,.32])[None]*dz[:,None],1.2,.1)
    atom(cx,cy,R,glow=fl);arrow((cx+R+16,cy),(200*v,0),np.array(tW)*.9,3.6,22)
    A=win(t,q('g1',2)+.2,b-.2);y=850;e0,e1=360,430
    for y,w,h_,s_ in((840,e0,-.30,'energy each photon brings'),(905,e1,.42,'energy each photon takes away')):
        k=ss(q('g1',2 if h_<0 else 3)-.1,q('g1',2 if h_<0 else 3)+.7,t);text(s_,860,y+10,30,'i',tW,A,'r');fill(np.array([[890.,y-16],[890+w*k,y-16]]),np.array([[890.,y+16],[890+w*k,y+16]]),hue(h_)*.75*A,A)
    k=win(t,q('g1',4)-.1,b-.2)
    if k>0: fill(np.array([[890.+e0,889],[890+e1,889]]),np.array([[890.+e0,921],[890+e1,921]]),np.array([.9,1.,1.])*.9*k,k);text('comes from the atom’s motion',890+e1+24,915,30,'im',tCY,k)
    text('on average; difference hugely exaggerated',960,1035,24,'i',tG,A,'m')
    return dict(fade=fd(t,a,b))
def s_cup(t,f):
    a,b=q('g2')-.1,q('h1')-.1;u=(t-a)/(b-a);c=pt(lambda W,H,s:S.cup_set(u,W,H,SPP(s,4),f))
    x,y,_=S.proj(c,(0,7.4,-.6));smoke(x,y,760,760,t,.75*ss(a,a+1.4,t),4.);return dict(expo=1.2,fade=fd(t,a,b))
# -------------------------------------------------- 12 how cold
def thermo(t,x,y0,y1,A,mark,marks):
    lo,hi=np.log10(1e-5),np.log10(1000.);Y=lambda T:y0+(y1-y0)*(np.log10(T)-lo)/(hi-lo)
    for w,c in((17,np.array([.10,.15,.22])),(12.5,np.array([.012,.018,.028]))): line([[x,y0+12],[x,y1]],c*A,w,A)
    line([[x,y0+12],[x,Y(mark)]],np.array(tCY)*.7*A,8);dots([[x,y0+34]],27,np.array(tCY)*.7*A,3,A)
    for e in range(-5,4): line([[x+22,Y(10.**e)],[x+34,Y(10.**e)]],np.array(tG)*.6*A,1.1)
    for T,s,c,k in marks:
        if k>.01: line([[x+22,Y(T)],[x+62,Y(T)]],np.array(c)*.8*A*k,1.8);text(s,x+76,Y(T)+10,30,'i',c,A*k)
    return Y
def s_limit(t,f):
    clear();a,b=q('h1')-.1,q('h2')-.1;tu=np.interp(t,[a,b],[560,1090]);az=.9+.02*(t-a);c=Cam((4.*np.sin(az),1.5,4.*np.cos(az)),(1.0*np.cos(az),-.1,-1.0*np.sin(az)),36)
    draw_mol(t,tu,c,trail=50,beam=.75,xf=1190,tr_a=.0);mk=10**float(kf(t,(a,np.log10(300)),(a+.5,np.log10(300)),(q('h1',1)+2.6,np.log10(235e-6)),(b,np.log10(235e-6))))
    A=win(t,a+.3,b-.2);Y=thermo(t,1220,930,190,A,mk,[(300,'room temperature',tHOT,1),(2.7,'outer space',tW,1),(235e-6,'240 millionths: the predicted limit',tYE,ss(q('h1',2)+.3,q('h1',3)+.2,t))])
    text('each mark: ten times colder',1220,1015,24,'i',tG,A,'m')
    B=win(t,q('h1',4)+.3,b-.2);text('Bell Labs, 1985',1296,Y(235e-6)+66,44,'c',tW,B);text('measured: about 240',1296,Y(235e-6)+108,28,'i',tG,B)
    return dict(fade=fd(t,a,b),bk=.075)
# -------------------------------------------------- 13 drop test (free flight, real gravity)
RD=np.random.default_rng(31);ND=2600;DU=RD.normal(size=(ND,3));D0=RD.normal(size=(ND,3))*np.array([1.4,1.4,1.4]) # mm
RL=q('h2',1)+1.2;MU=q('h3',1);RL2=q('h3',2)+.25
def s_drop(t,f):
    clear();a,b=q('h2')-.1,q('h4')-.1;g=9.81
    pr=ss(MU-.1,MU+1.0,t);py=12-24*pr;az=.35+.012*(t-a);c=Cam((46*np.sin(az),3.4,46*np.cos(az)),(0,-1.6,0),43)
    lt=1-ss(RL-.1,RL+.05,t)
    def cloud(tt,s,k,colr,sel=None,hl=True):
        x=D0+DU*s*tt*1e3;x=x.copy();x[:,1]-=.5*g*tt*tt*1e3;vy=DU[:,1]*s-g*tt;xy,z=c(x);near=np.exp(-((x[:,1]-py)/.35)**2)*(np.abs(x[:,0])<9)*(np.abs(x[:,2])<9) if hl else np.zeros(ND)
        dots(xy,np.clip(150/z,2.4,6),(colr[None]*.55+0*near[:,None])*k,2);w=near>.05
        if w.any(): dots(xy[w],13,YE[None]*2.2*near[w][:,None]*k,2)
        return x,near
    # light sheet
    th=np.array([[-9,-9],[9,-9],[9,9],[-9,9]],float);p,z=c(np.stack([th[:,0],np.full(4,py),th[:,1]],1));sh=ss(a+.6,a+1.4,t);v=np.zeros((6,8));
    for i,k in enumerate((0,1,2,0,2,3)): v[i,:2]=p[k];v[i,2:5]=YE*.075*sh
    raw(v,0);line(np.concatenate([p,p[:1]]),YE*.5*sh,1.6)
    if t<MU+1.05: # first try: probe above, 40 uK atoms; real time slowed
        R3=q('h3')-.25;tt=(max(t-R3-.3,0) if t>R3-.03 else max(t-RL,0))*.0125;cloud(tt,.1203,ss(a,a+.5,t)*(1-ss(R3-.35,R3-.05,t)+ss(R3-.02,R3+.25,t))*(1-ss(MU+.3,MU+.9,t)),np.array([.35,.75,1.2]) if t>RL else np.array([1.,.62,.12]))
        # what the predicted limit would do
    if t>MU+.9:
        tt=max(t-RL2,0)*.026;cloud(tt,.1203,ss(MU+.95,MU+1.4,t),np.array([.35,.75,1.2]))
    if lt>0:
        xy,_=c([[0,0,0]]);dots(xy,170,YE*.55*lt*ss(a,a+.5,t),2)
    shade(930,1040);q0,_=c([[9,py,9]]);text('thin laser beam',q0[0,0]+22,q0[0,1]+8,30,'i',tYE,sh*(1-ss(b-.4,b-.1,t)))
    d1,_=c([[-10.5,0,0],[-10.5,12,0]]);A=win(t,a+1.2,MU-.2);line(d1,np.array(tG)*.6*A,1.3);text('12 mm',d1[0,0]-16,(d1[0,1]+d1[1,1])/2+10,30,'i',tW,A,'r')
    text('light off: the atoms fly free',960,985,34,'i',tW,win(t,RL-.2,q('h2',2)+.1),'m')
    text('simulated flight, %s'%('80 times slower than life' if t<MU+.5 else '40 times slower than life'),960,1035,24,'i',tG,win(t,RL,b-.2),'m')
    text('atoms seen: 0',1560,300,40,'im',tW,win(t,q('h2',2)-.1,MU+.2),'m')
    return dict(fade=fd(t,a,b))
def s_40(t,f):
    clear();a,b=q('h4')-.1,q('h5')-.1;tu=np.interp(t,[a,b],[700,900]);az=1.0+.02*(t-a);c=Cam((4.*np.sin(az),1.5,4.*np.cos(az)),(1.0*np.cos(az),-.1,-1.0*np.sin(az)),36);beams3(c,.6)
    x=D0[:500]*.26+np.cumsum(np.zeros(1))[0];r=DU[:500]*.025*np.sin(t*.9+D0[:500]*3);xy,z=c(x+r);balls(xy,np.clip(56/z,3,24),COLD*.95,1,z)
    mk=10**float(kf(t,(a,np.log10(235e-6)),(a+.35,np.log10(235e-6)),(a+1.7,np.log10(40e-6))));A=win(t,a+.1,b-.2);Y=thermo(t,1220,930,190,A,mk,[(300,'room temperature',tHOT,1),(2.7,'outer space',tW,1),(235e-6,'the predicted limit',tYE,1),(40e-6,'measured, 1988: 40 millionths',tCY,ss(a+1.,a+1.7,t))]);text('each mark: ten times colder',1220,1015,24,'i',tG,A,'m')
    return dict(fade=fd(t,a,b),bk=.075)
# -------------------------------------------------- 14 hills of light
HA,HB=q('h5',1)+.6,q('h5',4,1)+1.1
def s_hills(t,f):
    clear();a,b=q('h5')-.1,q('h6')-.1;T=SIS[:,0];ks=np.where(SIS[:,5]>0)[0];tend=T[ks[4]]+.14
    ts=np.interp(t,[a,HA,HB,b],[0,0,tend,tend+.15]);ts0=np.interp(t,[HA,HB],[.42,tend]);ts=ts0 if t>HA else .42
    i=min(int(np.searchsorted(T,ts)),len(T)-1);z,s,U=SIS[i,1],SIS[i,3],SIS[i,4];Us=lambda x,s_:-s_*np.cos(2*x)
    zc=np.interp(t,HTX,HTZ);W=1.55;c=Cam((zc+.6,2.9,8.6),(zc+.75,-.15,0),36);sc=W/1.;pz=lambda x:x
    x=np.linspace(zc-9,zc+10,420);H=.95
    for s_,col,zz in((1,np.array([.10,.55,1.1]),0.),(-1,np.array([1.,.42,.12]),0.)):
        act=.5+.5*(s==s_);y=Us(x,s_)*H
        for w in np.linspace(-1.2,1.2,13): P=np.stack([x,y,np.full_like(x,w)],1);xy,zq=c(P);line(xy,col[None]*act*(.30 if abs(w)>1.15 else .10)*np.clip(1.2-abs(x-zc-.6)/8,0,1)[:,None],1.3)
        for xx in np.arange(np.floor(zc-9),zc+10,.2618*.5):
            P=np.array([[xx,Us(xx,s_)*H,-1.2],[xx,Us(xx,s_)*H,1.2]]);xy,zq=c(P);line(np.linspace(xy[0],xy[1],5),col*act*.10*np.clip(1.2-abs(xx-zc-.6)/8,0,1),1.)
    ap=ss(HA-.9,HA-.2,t);yb=Us(z,s)*H+.16
    # drop: glow streak just after a pumping event
    for k in ks:
        if T[k]<.42 or T[k]>ts: continue
        ta=np.interp(T[k],[.42,tend],[HA,HB]);dtm=t-ta
        if dtm<.9:
            z0=SIS[k,1];y0=Us(z0,-SIS[k,3])*H+.16;y1=Us(z0,SIS[k,3])*H+.16;xy,_=c([[z0,y0,0],[z0,y1,0]]);line(np.linspace(xy[0],xy[1],6),YE*1.3*np.exp(-dtm*4),4.);e=ED[int(k)%300]*[1,-1];e=np.array([e[0],-abs(e[1])-.3]);e/=np.linalg.norm(e);photon([xy[0]+e*(20+dtm*620)],e,hue(.35),19,-t*24,np.clip(1-dtm/.9,0,1))
    xy,zq=c([[z,yb,0]]);r=c.f*.16/zq[0];atom(xy[0,0],xy[0,1],r,col=(.75,.85,1.),a=ap,glow=0.)
    sp=abs(SIS[i,2])/30.;A=win(t,HA-.3,b-.2);text('speed',820,935,30,'i',tG,A,'r');fill(np.array([[840.,910],[840+420*sp,910]]),np.array([[840.,938],[840+420*sp,938]]),np.array(tCY)*.7*A,A);line([[840,942],[1260,942]],np.array(tG)*.4*A,1.)
    text('blue and orange: the same atom in two different states',960,995,24,'i',tG,win(t,q('h5',3)-.2,b-.2),'m');text('hills of light, a fraction of a thousandth of a millimeter apart (simplified model, height exaggerated)',960,1035,24,'i',tG,win(t,q('h5',1)+.3,b-.2),'m')
    return dict(fade=fd(t,a,b))
def _hz():
    T=SIS[:,0];ks=np.where(SIS[:,5]>0)[0];tend=T[ks[4]]+.14;tt=np.arange(q('h5')-1,q('h6')+1,1/24);ts=np.interp(tt,[HA,HB],[.42,tend]);z=np.interp(ts,T,SIS[:,1]);k=np.hanning(31);k/=k.sum();return tt,np.convolve(np.pad(z,15,mode='edge'),k,'valid')
HTX,HTZ=_hz()
def s_prize(t,f):
    a,b=q('h6')-.1,q('i1')-.1;u=(t-a)/(b-a);ch(t,f,-.55+.12*u,.10,50-3*u,.20,1.7,.055,(9,1,0),.62)
    A=win(t,a+.4,b-.3);text('Nobel Prize in Physics, 1997',1210,330,38,'i',tYE,A)
    for i,(n,k) in enumerate((('Steven Chu',.3),('William D. Phillips',.75),('Claude Cohen-Tannoudji',1.2))): text(n,1210,430+92*i,62,'c',tW,A*ss(a+k,a+k+.5,t))
    return dict(expo=1.12,fade=fd(t,a,b))
# -------------------------------------------------- 15 fountain
FA=round(q('i1',2)-7.485,3);SL=5.6;TF=2*np.sqrt(2*1.0/9.81)
def fy(t): s=(t-FA)/SL;v0=np.sqrt(2*9.81);s=np.clip(s,0,TF*.9995);return S.YL+100*(v0*s-.5*9.81*s*s)
FYT=np.arange(q('i1')-1,q('j1')+2,1/24);_fk=np.hanning(29);_fk/=_fk.sum();FYC=np.convolve(np.pad([np.clip(fy(x),S.YL+6,110) for x in FYT],14,mode='edge'),_fk,'valid')
def s_fount(t,f):
    a,b=q('i1')-.1,q('j1')-.1;y=fy(t);cy=float(np.interp(t,FYT,FYC));s=(t-FA)/SL;v0=np.sqrt(2*9.81);tc=[(v0-np.sqrt(v0**2-2*9.81*.30))/9.81,(v0+np.sqrt(v0**2-2*9.81*.30))/9.81];fl=sum(np.exp(-((s-x)*SL/.16)**2) for x in tc)
    air=np.clip((y-S.YL-3)/4,0,1);pt(lambda W,H,sp:S.fount_set(y,.62+.25*np.clip(s,0,1),1.7,cy,.55*fl,W,H,SPP(sp,4),f,.085*(1-air),70,.35+.05*(t-a)/(b-a)))
    text('a cloud of cold atoms',1200,560,34,'i',tCY,win(t,q('i1')+.6,FA-.1));text('about one meter up',1200,560,34,'i',tCY,win(t,FA+2.0,FA+4.2))
    for x,n in zip(tc,('first check','second check')): text(n,1200,575,34,'i',tYE,win(t,FA+x*SL-.15,FA+x*SL+1.5,.2,.5))
    B=win(t,q('i1',2)+.2,b-.2);text('off by less than',1200,430,34,'i',tG,B);text('1 second',1200,500,72,'im',tW,B);text('in 100 million years',1200,560,42,'i',tW,B)
    text('cesium fountain clock, simplified and cut away; flight slowed %.1f times'%SL,960,1035,24,'i',tG,win(t,a+.5,b-.2),'m')
    return dict(expo=1.2,fade=fd(t,a,b))
# -------------------------------------------------- 16 recap, ending
def s_recap(t,f):
    clear();a,b=q('j1')-.1,q('j2')-.05;c1=q('j1',2)-.1;c2=q('j1',3)-.1
    if t<c2:
        cx,cy=960,500;k=1-ss(c2-.3,c2,t);v=ss(c1,c1+.8,t);on=ss(q('j1',1)-.6,q('j1',1)+.1,t);x,Y,dz=rail(t,(t-a)*420);seg(np.stack([x+44*dz,Y],1),np.stack([x,Y],1),np.array([.10,.19,.32])[None]*dz[:,None]*k,1.2,.1)
        flow(t,1980,cx+50,cy,22,760,-1,YE,k*on,19,2);r=np.random.default_rng(7);n=20;u=(r.uniform(0,1,n)+t*.36)%1;yy=cy+r.choice([-1,1],n)*r.uniform(70,110,n);photon(np.stack([-190+2300*u,yy],1),[1,0],YE*.5,17,-t*26,k*v)
        h=(t*2.2+np.arange(34)*.618)%1;e=_d[(np.arange(34)*7+np.floor(t*2.2+np.arange(34)*.618)).astype(int)%400];photon(np.array([cx,cy])+e*(50+h[:,None]*430),e,YE*.5,16,-t*26,k*on*(1-h));atom(cx,cy,64,a=k,glow=on*k*.9);arrow((cx+80,cy),(170-60*on,0),np.array(tW)*.9*k,3.6,22)
        text('light ahead pushes',1480,cy-70,34,'i',tYE,k*win(t,c1+.4,c2+1),'m');text('light behind slips by',440,cy-150,34,'i',tG,k*win(t,c1+1.0,c2+1),'m');return dict(fade=ss(a,a+.45,t))
    tu=np.interp(t,[c2,q('j2',0)+1.6,q('j2')+4],[4,70,240]);az=-.7+.05*(t-c2);d=6.6-.15*(t-c2);c=Cam((d*np.sin(az)*.93,d*.40,d*np.cos(az)*.93),(0,0,0),36);draw_mol(t,tu,c,beam=1.);return dict(fade=ss(c2,c2+.4,t)*(1-ss(RE-.35,RE,t)),bk=.075)
RE=q('j2',1)-.12
def s_end(t,f):
    u=ss(RE-3,DUR,t);T=win(t,q('j2',2,1)+.7,DUR+3,1.2);ch(t,f,.02+.30*u,.07+.04*u,24+13*u,.19,1.8*(1+.05*np.sin(t*1.7)),.06,(0,0,0),1-.45*T)
    text('Laser Cooling',960,250,110,'cb',(1,.95,.86),T,'m',2);return dict(expo=1.15,fade=ss(RE,RE+.4,t)*(1-ss(DUR-1.7,DUR-.2,t)))
SC=[(0,s_burn),(q('a2')-.1,s_ch1),(q('b1')-.1,s_gas),(q('c1')-.05,s_bowl),(q('c2')-.15,s_push),(q('d1')-.15,s_prob),(q('d3')-.1,s_boats),(q('d4')-.1,s_dopp),(q('e1')-.1,s_tune),(q('f1')-.1,s_mol),(q('g1')-.1,s_heat),(q('g2')-.1,s_cup),(q('h1')-.1,s_limit),(q('h2')-.1,s_drop),(q('h4')-.1,s_40),(q('h5')-.1,s_hills),(q('h6')-.1,s_prize),(q('i1')-.1,s_fount),(q('j1')-.1,s_recap),(RE,s_end)]
def frame(t,seed=None):
    f=int(round(t*24));QT.clear();s=[fn for a,fn in SC if t>=a-1e-6][-1];o=s(t,f) or {};finish(f,o.get('expo',1.),1.,o.get('bk',.085));flush()
    k=float(o.get('fade',1.));a=read();return a if k>.999 else (a.astype('f4')*k).astype('u1')
