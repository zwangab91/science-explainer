from space import *
FPS=24
Q=q
def E_(id,i): return q(id,i,1)
EB=ctx.texture(Image.open('../textures/earth-blue-marble.jpg').convert('RGB').size,3,Image.open('../textures/earth-blue-marble.jpg').convert('RGB').tobytes());EB.build_mipmaps();EB.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR)
EAR=Pass('''uniform sampler2D s;uniform float r,a;uniform vec2 c0;void main(){vec2 q=((uv-.5)*vec2(1.7778,1)-c0)/r;float d=length(q);vec3 L=normalize(vec3(-.7,.45,.55));vec3 c=vec3(0);
if(d<1.){vec3 n=vec3(q,sqrt(1.-d*d));float ti=.35;vec3 m=n;m.yz=mat2(cos(ti),sin(ti),-sin(ti),cos(ti))*m.yz;float lo=atan(m.x,m.z)+a,la=asin(clamp(m.y,-1.,1.));vec3 t=pow(textureLod(s,vec2(fract(lo/6.28318+.5),.5-la/3.14159),1.).rgb,vec3(2.2));float w=max(dot(n,L),0.);c=t*w*2.6+vec3(.25,.5,1.)*pow(1.-n.z,3.)*(w+.05)*.9;c+=vec3(1.,.9,.7)*pow(max(dot(reflect(-L,n),vec3(0,0,1)),0.),14.)*.05*smoothstep(.10,.03,t.r);}
float e=max(d-1.,0.);c+=step(1.,d)*vec3(.25,.5,1.)*exp(-e*28.)*.5*max(dot(normalize(vec3(q,.3)),L)+.25,0.);o=vec4(c,1);}''')
WH=(1,1,1)
# ------------------------------------------------ when each piece lands
LAND=dict(e=Q('b2',1)+.75,up=Q('b2',4)+.35,down=Q('b2',4)+1.25,g=E_('c1',1)-.35,ph=Q('c1',4)+.35,W=Q('d3',0)-.25,nue=Q('d3',0)+.45,Z=Q('d3',0)+1.75,mu=E_('e2',2)+.55,
 charm=Q('e3',1)+.7,strange=Q('e3',1)+1.25,num=Q('e3',1)+1.8,top=Q('e3',2)+.75,bottom=Q('e3',2)+1.4,tau=Q('e3',2)+2.05,nut=Q('e3',2)+2.7,H=E_('f3',1)+.55)
HEAVY=dict(top=1.,bottom=.7,tau=.6,charm=.5,mu=.4,strange=.3)
# when the apple lands each marble hops with its own timing. The film drew these numbers by chance (Python's hash()); they were recovered from its frames
HOP=dict(e=4,up=5,down=6,g=3,ph=0,W=6,nue=0,Z=1,mu=3,charm=3,strange=5,num=6,top=6,bottom=1,tau=5,nut=4,H=0)
def marbles(t,glow=None,shake=0.):
    o=[]
    for k,tl in LAND.items():
        if t<tl-.62: continue
        p=slot(k);spin=0.
        if t<tl: u=tl-t;p=p+[0,.5*150*u*u,0];spin=u*5
        else:
            u=t-tl;b=.16
            if u<2*b: p=p+[0,.38*(1-((u-b)/b)**2)*(1-.6*HEAVY.get(k,0)),0]
        if shake: p=p+[0,abs(shake*np.sin(t*40+HOP[k])),0]
        g=glow(k) if glow else 1.
        o.append((k,p,MR,g))
    return o
def T(t,pos,tgt,fov=30,**k):
    ms=k.pop('ms',None);return table(pos,tgt,fov,marbles(t) if ms is None else ms,time=t,**k)
def lerp(a,b,u): return np.asarray(a,float)+(np.asarray(b,float)-np.asarray(a,float))*u
def u_(t,a,b): return float(np.clip((t-a)/(b-a),0,1))
def lab(P,p,s,sz=34,col=tW,a=1.,dy=0,dx=0,f='im',anc='m'): xy,_=P(np.array([p],float));text(s,float(xy[0,0])+dx,float(xy[0,1])+dy,sz,f,col,a,anc)
cU,cD,cE=(1.,.62,.48),(.55,.74,1.),(1.,.82,.42)
cG,cW,cN=(.55,1.,.66),(.86,.66,1.),(.80,.95,.97)
# ------------------------------------------------ table shots
def s_open(t):
    a0,a1=Q('a2',0),Q('a2',1);u=float(ss(0.,a0+.3,t));v=float(ss(a0-.6,a0+3.4,t));w=float(ss(E_('a2',1)-.2,E_('a2',1)+3.,t))
    th=-.62+.42*u;c=np.array([-20.6,3.2,5.2]);R=17.5+7*u;p0=c+np.array([R*np.sin(th),4.6+3.2*u,R*np.cos(th)]);g0=c+np.array([1.6+2.*u,.2,0])
    p1=np.array([-3.5,27.,47.]);g1=np.array([-3.2,7.2,-2.]);p2=np.array([-3.6,21.,46.]);g2=np.array([-3.6,13.2,-6.])
    p=lerp(lerp(p0,p1,v),p2,w);g=lerp(lerp(g0,g1,v),g2,w);lid=1.86*float(ss(a0+.1,a0+2.6,t))
    T(t,p,g,30+6*v-2*w,lid=lid,ap=11*(1-v)+2.5,mx=20);return dict(fade=ss(.1,1.6,t))
def s_fill(t):
    a=Q('b1',0);b=Q('b1',1);e=E_('b1',1)+.12
    u=float(ss(a-.5,b+.2,t));v=u_(t,b+.1,e)**2.2
    p0=lerp([-3.6,21,46],[-6,19,33],u);g0=lerp([-3.6,13.2,-6],[-6,6,-1],u);A=np.array([-20.6,3.15,5.2])
    p1=A+np.array([.5,1.1,3.95]);z=float(ss(0,1,u_(t,b+.0,e-.5)));g=lerp(g0,A+[0,.35,0],z);p=lerp(p0,A+(np.array(p1)-A)*(1+7*(1-v)),z)
    T(t,p,g,34,ap=3+6*z,mx=18)
def cells(t,a,b):
    u=u_(t,a,b);CELL(fb,z=float(16*(.035)**u),k=.62,t=0.);fb.use();add()
rA=np.random.default_rng(12);ATM=rA.uniform(-1,1,(420,3))*[13,9,30];ATM=ATM[np.linalg.norm(ATM,axis=1)>2.6]
ATK=rA.uniform(size=len(ATM))
def atoms(t,a,b): # flight between atoms of apple flesh (mostly water: O, H, some C) to one carbon
    u=u_(t,a,b);z=26*(1-float(ss(-.35,1,u)))**1.35+9.;bg(t,b=(.010,.013,.032));P=cam((2.2*(1-u)**2,1.2*(1-u),z),(0,0,0),30)
    for p,k in zip(ATM,ATK):
        d=z-p[2]
        if d<1.2: continue
        f=np.exp(-d/26.)*min(1,(d-1.2)/3);R=.62 if k<.6 else .95;glow(P,p,R*.8,np.array([1.,.50,.09])*.30*f);glow(P,p,R*.13,np.array([1.,.8,.5])*.9*f)
    atom(P,t,1.,.62*.9)
def atom(P,t,k=1.,s=.9,dk=1.,nuc=1.,c=(0,0,0),pts=CARB,sz=.012):
    a=t*.10;Ry=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]);edots(P,(pts@Ry.T)[:9000],s,(1.,.52,.09),.95*k*dk,sz,t,c)
    glow(P,c,1.15*s,np.array([1.,.46,.07])*.085*k);glow(P,c,.38*s,np.array([1.,.52,.10])*.16*k)
    if nuc: glow(P,c,.040,np.array([1.,.75,.6])*3*nuc)
def s_atom(t):
    a=Q('b2',0)-1.2;bg(t);P=cam((0,.3,9-.5*u_(t,a,a+5)),(0,0,0),30);atom(P,t,1.,.62*.9+.10*float(ss(a,a+3,t)));k=win(t,Q('b2',0)+.9,Q('b2',1)-.05,.5,.3)
    text('a carbon atom',960,985,34,'im',tW,k,'m');text('each dot: a place an electron might be found',960,1026,24,'i',tG,k,'m')
def cs(kk,off=(4.5,8.5,14.),tg=(0,.6,0),fov=30):
    c=np.mean([slot(k) for k in kk],0);return c+np.array(off),c+np.array(tg)
def s_drop_e(t):
    a=Q('b2',1)-.2;p,g=cs(['e'],(5.5,9.5,13.5));T(t,p+[-.5*(t-a),0,-.35*(t-a)],g,30,ap=7,mx=16);plate_lab(t,['e'],P=None)
def plate_lab(t,kk,P=None): pass
NC=pk(12,3)
def nuc_cols(Z,N,seed=1):
    n=Z+N;i=np.random.default_rng(seed).permutation(n);c=np.zeros((n,3));c[:]=(.30,.48,.95);c[i[:Z]]=(1.,.30,.16);return c
def s_nuc(t): # through the cloud to the nucleus, then into one proton
    a=Q('b2',2)-.1;b=Q('b2',3);e=Q('b2',4)-.15;bg(t)
    u=float(ss(a+.3,b-.3,t));v=float(ss(b+.0,e-.4,t));z=9*(.05/9*1.)**0;W_=np.exp(lerp(np.log(8.6),np.log(.42),u));NR=.055
    P=cam((0,0,W_),(0,0,0),30);atom(P,t,1-.75*u,.62,1-.6*u,nuc=1-u)
    if u>.35:
        k=float(ss(.35,.75,u));cc=nuc_cols(6,6,4);i=int(np.argmax(NC[:,2]-9*(cc[:,0]<.5)));f=NC[i]
        zz=lerp(9.,3.05,v);c=f*v;P2=cam((c[0],c[1],zz+f[2]*0+f[2]*v),(c[0],c[1],c[2]),30) if 1 else 0
        s=1.;ao=aoc(NC,1.5);kk=k*(1-ss(.55,1.,v));q2=NC*(1+.0*v)
        sc=np.exp(lerp(np.log(.25),0,float(ss(.35,1.,u))));P2=cam((c[0],c[1],c[2]+zz/sc),(c[0],c[1],c[2]),30)
        if kk>.01: balls(P2,q2,.5,cc,ao,1.,kk)
        if v>.45:
            m=float(ss(.45,.95,v));w=t*.7;qs=[(np.array([np.cos(w+j*2.094),np.sin(w+j*2.094),.25*np.sin(w*1.3+j)])*.235+f) for j in range(3)]
            space(P2,[('up',qs[0],.125),('up',qs[1],.125),('down',qs[2],.125)],[(f,.5,(1.,.45,.25),.8)],k=m)
    text('the nucleus',960,985,34,'im',tW,win(t,b-1.6,b+.2,.4,.3),'m');text('not to scale: a real nucleus is tens of thousands of times narrower than its atom',960,1026,24,'i',tG,win(t,b-1.6,b+.2,.4,.3),'m')
    text('one proton',960,985,34,'im',tW,win(t,e-1.1,e+1,.4,.3),'m')
def s_drop_q(t):
    a=Q('b2',4)-.15;p,g=cs(['up','down'],(6.5,11.5,14.));T(t,p+[-.6*(t-a),0,-.4*(t-a)],g,32,ap=6,mx=15)
def tri(c,R,w,t): return [np.array(c,float)+np.array([np.cos(w+j*2.0944),np.sin(w+j*2.0944),.18*np.sin(t*1.7+j*2)])*R for j in range(3)]
def nucleon(P,c,t,kinds,open_=0.,R=1.42,r=.78,B=2.75,rgb=(1.,.45,.25),s=1.,w0=1.57,k=1.,gl=None):
    q3=tri(c,(R+open_*6)*s,w0+.25*t+open_*1.2,t);return [(kd,p,r*s,1. if gl is None else gl[j]) for j,(kd,p) in enumerate(zip(kinds,q3))],[(c,B*s,rgb,(1-min(open_*2,1))*k)] if open_<.5 else []
PRO,NEU=(1.,.45,.25),(.35,.58,1.)
def s_build(t):
    a,b,c,e=Q('b3',0),Q('b3',1),Q('b3',2),E_('b3',2)+.55;bg(t);P=cam((0,.4+.3*np.sin(t*.3),17),(0,0,0),30)
    o1=1-float(ss(a-.3,a+1.3,t));o2=1-float(ss(b-.1,b+1.4,t));z=float(ss(c-.1,c+1.0,t));s=1-.72*z
    c1=np.array([-3.9*(1-z)-.45*z,.35,0]);c2=np.array([3.9*(1-z)+.45*z,.35,0]);fade=1-float(ss(c+.6,c+1.1,t))
    m1,b1=nucleon(P,c1,t,['up','up','down'],o1**1.5,s=s);m2,b2=nucleon(P,c2+np.array([9.,0,0])*o2**1.5,t,['down','down','up'],o2**1.5,rgb=NEU,s=s,w0=1.57)
    ms=m1+(m2 if t>b-.25 else []);bs=(b1 if o1<.5 else [])+(b2 if t>b-.25 and o2<.5 else [])
    if fade>.01: space(P,ms,bs,k=fade)
    if t>c+.4:
        k=float(ss(c+.5,c+1.1,t));y=float(ss(c+.5,c+1.7,t));n=NC*(3.2-2.2*y)+[0,.25,0];r=.77*(1-.45*float(ss(c+1.5,c+2.8,t)));w=t*.3;Ry=np.array([[np.cos(w),0,np.sin(w)],[0,1,0],[-np.sin(w),0,np.cos(w)]])
        z2=float(ss(c+1.4,c+2.8,t));sz=1-.55*z2
        if z2>0: atom(P,t,z2,1.95,1.,0,(0,.25,0),sz=.022)
        balls(P,(NC@Ry.T)*(3.2-2.2*y)*1.5*sz+[0,.25,0],.75*sz,nuc_cols(6,6,4),aoc(NC,1.5),1.,k)
    q1=win(t,a+.9,c+.1,.4,.3);q2=win(t,b+1.,c+.1,.4,.3)
    lab(P,c1,'proton',44,cU,q1,dy=385*s+20);lab(P,c1,'up + up + down',28,tG,q1,dy=385*s+64,f='i');lab(P,c2,'neutron',44,cD,q2,dy=385*s+20);lab(P,c2,'down + down + up',28,tG,q2,dy=385*s+64,f='i')
    text('marbles are stand-ins: real quarks and electrons have no color, and no size anyone has measured',960,1036,23,'i',tG,win(t,a+.4,c-.2,.5,.4),'m')
    text('an atom',960,985,40,'im',tW,win(t,c+2.1,e+1,.4,.3),'m')
ELM=[('Carbon',6,6,3),('Iron',26,30,5),('Gold',79,118,6)]
def s_elem(t):
    a=Q('b4',0)-.45;bg(t);P=cam((0,.3,17),(0,-.25,0),30);T_=[Q('b4',1)-.05,Q('b4',2)-.05,Q('b4',3)-.05,E_('b4',3)+.35];i=sum(t>=x for x in T_[1:3]);nm,Z,N,sd=ELM[i];t0=[a,T_[1],T_[2]][i];g=float(ss(0,.4,t-T_[i])) if i else 1.
    n=pk(Z+N,sd);w=t*.35;Ry=np.array([[np.cos(w),0,np.sin(w)],[0,1,0],[-np.sin(w),0,np.cos(w)]]);r=.62*(.8+.2*g)*(.45/.62*1.5 if i==0 else 1)*(1.0 if i<2 else .86);R=(Z+N)**(1/3)
    glow(P,(0,.3,0),3.4,np.array([1.,.46,.07])*(.05+.022*i));edots(P,(CARB if i==0 else CARB*.8)@Ry.T,1.95 if i==0 else 2.3,(1.,.52,.09),.8+.3*i,.024,t,(0,.3,0));balls(P,(n@Ry.T)*r*1.0+[0,.3,0],r*.5,nuc_cols(Z,N,sd+1),aoc(n,R*.55),1.,1.)
    k=float(ss(0,.25,t-T_[i]));text(nm,960,935,64,'c',tW,k,'m')
    x=960;kk=k;text(f'{Z} protons     {N} neutrons     {Z} electrons',960,990,30,'im',tG,kk,'m')
def s_recipe(t):
    a=E_('b4',3)+.35;b=Q('b4',5);u=u_(t,a,a+7);T(t,[-25.5+2.2*u,9.6,23-1.5*u],[-13.6,5.2,1.6],33,ap=6,mx=16)
    k=win(t,b-.35,Q('c1',0)-.1,.5,.4)
    if k>0:
        panel(1235,120,1850,470,.62*k);x=1275;text('one 200-gram apple',x,185,40,'c',tW,k)
        for j,(n,s,c) in enumerate((('up quarks','190 trillion trillion',cU),('down quarks','170 trillion trillion',cD),('electrons','67 trillion trillion',cE))):
            kk=k*float(ss(0,.3,t-b-.15-.35*j));y=262+j*72;text(n,x,y,30,'im',c,kk);text(s,x+225,y,30,'im',tW,kk)
PAN=[]
def panel(x0,y0,x1,y1,a): PAN.append((x0,y0,x1,y1,a))
def cord(P,a,b,t,k,seed=0,n=60,bow=0.):
    u=np.linspace(0,1,n)[:,None];a=np.array(a);b=np.array(b);p=a+(b-a)*u;e=np.sin(np.pi*u[:,0])
    for j in range(5):
        f=e*(.10*np.sin(u[:,0]*9+t*7+j*1.9+seed)+.07*np.sin(u[:,0]*17-t*9+j*2.7));g=e*.10*np.cos(u[:,0]*11+t*6+j*2.3+seed);q_=p+np.stack([f,g,0*f],1);xy,z=P(q_);line(xy,np.array([.05,.85,.28])*(.55*k),P.F*540/z*.030)
    xy,z=P(p);line(xy,np.array([.05,.9,.3])*.055*k,P.F*540/z*.26)
def s_gluon(t):
    a,b=Q('c1',0)-.45,Q('c1',1);bg(t);P=cam((0,-.35,15.5),(0,-.35,0),30);d=.55*float(ss(a+.4,b-.1,t))*(1-float(ss(b+.0,b+.5,t)));pull=float(ss(b+1.0,b+1.7,t))*(1-float(ss(b+1.95,b+2.2,t)))
    c=np.array([0,.2,0]);q3=tri(c,1.55+d*3.2,1.57+.25*t,t);q3[0]=q3[0]+np.array([2.6,1.1,0])*pull;k=float(ss(b-.2,b+.4,t));Y=np.mean(q3,0)
    for j in range(3): cord(P,q3[j],Y,t,k,j)
    if k: glow(P,Y,.5,np.array([.05,.8,.25])*.16*k)
    space(P,[('up',q3[0],.85),('up',q3[1],.85),('down',q3[2],.85)],[(c,2.95,PRO,(1-min(d*2.6,1))*(1-pull*.7))] )
    text('gluons',960,985,40,'im',cG,win(t,b+.4,b+9,.4,.3),'m')
def s_drop_g(t): a=E_('c1',1)-1.0;p,g=cs(['g'],(-4.5,9.5,14.));T(t,p+[.5*(t-a),0,-.4*(t-a)],g,30,ap=6,mx=15)
def s_elec(t):
    a=Q('c1',2);bg(t);P=cam((0,.3,10.5),(0,0,0),30)
    for j in range(9):
        r=((t*.55+j/9)%1);R=3.6*(1-r);th=np.linspace(0,2*np.pi,120);kk=np.sin(np.pi*r)**1.;xy,z=P(np.stack([R*np.cos(th),R*np.sin(th),0*th],1));line(xy,np.array([1.,.86,.55])*.10*kk,1.4)
    atom(P,t,1.,.80,1.);balls(P,NC*.16,.085,nuc_cols(6,6,4),aoc(NC,1.5));text('the electric force',960,985,40,'im',(1.,.93,.78),win(t,a+.3,E_('c1',3)+3,.4,.3),'m')
def s_photon(t):
    a=Q('c1',3)-.1;L=LAND['ph'];d=float(ss(a-.2,a+.9,t));b=float(ss(L,L+.5,t));w=float(ss(Q('c1',5),Q('c1',5)+1.,t))
    p0,g0=cs(['ph'],(-4.,8.5,14.));u=float(ss(L+.3,Q('d1',0)-.2,t));p=lerp(p0,[-3,20,30],u*.6);g=lerp(g0,[-1,6,-.5],u*.6)
    T(t,p,g,30+4*u,key=.10+.90*(1-d),amb0=1-.8*d,ap=5,mx=14,ms=marbles(t,lambda k:(1.2+4.5*b+4.*w) if k=='ph' else .35))
def s_sun(t):
    a=Q('d1',0)-.35;e=Q('d1',1)+1.5;u=u_(t,a,e);v=float(ss(.55,1,u));SUN(fb,t=t,r=float(.22+.06*u+1.6*v**2.5),k=.50,c0=(0.,0.));fb.use();add()
def prot(P,c,t,kinds,rgb,w0,s=1.,gl=None): return nucleon(P,c,t,kinds,0.,R=1.05,r=.60,B=2.05,rgb=rgb,s=s,w0=w0,gl=gl)
import copy
def mixk(a,b,u):
    A,B=KIND[a],KIND[b];return dict(a=tuple(lerp(A['a'],B['a'],u)),b=tuple(lerp(A['b'],B['b'],u)),g=A['g']+1.2*np.sin(np.pi*u),n=3,cl=1.)
def s_fuse(t):
    a=Q('d1',1)+1.2;c2=Q('d1',2);c3=Q('d1',3);c4=Q('d1',4);w1=Q('d2',1);w2=Q('d2',2);w3=Q('d2',3);end=Q('d3',0)-.75
    PL(fb,t=float(t),k=.20);fb.use();add();z=float(ss(c4-.3,c4+1.,t))*(1-float(ss(w3-.1,w3+1.2,t)));cx=2.4*z
    P=cam((cx,.3,18-7.*z),(cx,0,0),30)
    # approach, touch, bounce back; second approach stays close
    x=float(kf(t,(a,9.),(c2+.15,2.0),(c2+1.5,3.9),(c3+.2,3.6),(c4,2.6),(w3+.2,2.6),(w3+1.6,1.75)))
    y=.15*np.sin(t*1.1);L=np.array([-x,y,0]);Rr=np.array([x,-y,0]);T0=w2+1.05
    u=float(ss(T0-.10,T0+.45,t));rgb=tuple(lerp(PRO,NEU,u))
    m1,b1=prot(P,L,t,['up','up','down'],PRO,1.2);pul=.5+.5*np.sin(t*7);hl=float(ss(c4+.1,c4+.6,t))*(1-u)
    kd=['up','down','up'];m2,b2=prot(P,Rr,t,kd,rgb,.3,gl=[1.+hl*7*pul,1,1]);qpos=m2[0][1]
    ms=m1+m2
    if u>0: ms[3]=(mixk('up','down',u),qpos,.60)
    ap_=float(ss(w2+.55,T0,t));dq=float(ss(T0+.75,T0+1.0,t));wp=qpos+np.array([.55,1.25,.8])*float(ss(w2+.4,T0+.4,t))
    fl=np.exp(-((t-T0)/.16)**2)+.7*np.exp(-((t-T0-.95)/.13)**2)
    if ap_>0 and dq<1: glow(P,wp,1.1,np.array([.55,.10,1.])*.6*ap_*(1-dq));ms.append(('W',wp,.62*ap_*(1-dq)+1e-3,2.5))
    if fl>.01: glow(P,wp,1.15,np.array([.8,.55,1.])*fl*.8)
    out=t-(T0+.95)
    if out>0:
        s=min(out/.25,1);d=min(out,1.0)*2.2+max(out-1.0,0)*.55;pe=wp+np.array([-.75,.75,.35])*d*.62;pn=wp+np.array([.88,.42,.2])*d*.72
        ms.append((dict(KIND['e'],a=(.95,.25,.45),b=(1.,.8,.85),g=.3),pe,.5*s));ms.append(('nue',pn,.42*s,3.))
        k=win(t,w3+.3,end+1,.4,.3);lab(P,pe,'anti-electron',32,(1.,.75,.82),k,dy=-78);lab(P,pn,'neutrino',32,cN,k,dy=-70)
    space(P,ms,b1+b2)
    k=win(t,a+.6,c4-.1,.4,.3);lab(P,L,'proton',34,cU,k,dy=290)
    lab(P,Rr,'proton',34,cU,k,dy=290);k=float(ss(w3+.5,w3+1.3,t));lab(P,L,'proton',34,cU,k,dy=300);lab(P,Rr,'neutron',34,cD,k,dy=300)
    k=win(t,c4+.2,T0+.1,.3,.2);lab(P,qpos,'up',38,cU,k,dy=138);lab(P,qpos,'down',38,cD,win(t,T0+.25,w3+.2,.25,.3),dy=138);lab(P,wp,'W',50,cW,win(t,T0-.35,T0+.9,.25,.2),dy=-150)
def s_drop_w(t):
    a=Q('d3',0)-.9;p,g=cs(['nue','Z','W'],(-3.,14.5,18.));u=t-a;T(t,p+[.55*u,-.25*u,-.45*u],g+[0,-.2,0],34,ap=3,mx=12)
def s_dark(t):
    a=Q('d3',1)-.1;b=Q('d3',1)+2.35;c=Q('d4',0)-.35;off=float(ss(b,b+1.1,t))*(1-float(ss(c-.3,c+.8,t)));u=float(ss(a,c,t));v=float(ss(c-.3,Q('e1',0)+1.,t))
    p=lerp(lerp([-22,14,40],[-17,13,37],u),[-6.5,24.,24.],v);g=lerp([-9,7.5,0],[-3.6,5.2,-.3],v)
    k=1-off;T(t,p,g,32,key=.012+.988*k,amb0=.10+.90*k,ap=2.5,mx=10,ms=marbles(t,lambda q_:.06+.94*k))
    text('8 of 17',960,1000,46,'im',tW,win(t,Q('d4',0)+.1,Q('e1',0)-.3,.4,.4),'m')
def streaks(P,t,rate,seed,k,x0=(-34,30),only=None,oc=1.):
    g=np.random.default_rng(seed);n=int(60*rate);ts=np.sort(g.uniform(0,60,n));fb.use();add()
    for tt in ts:
        a=t%60-tt;tx,tz=g.uniform(*x0),g.uniform(-26,12);dx=g.normal()*.22;dz=g.normal()*.15
        if -.02<a<.55:
            f=np.exp(-max(a,0)/.13)*k;p=np.array([[tx+dx*y,y,tz+dz*y] for y in np.linspace(60,.05,40)]);v=((p-P.p)@P.R)[:,2]<-1
            if v.sum()>3: xy,z=P(p[v]);line(xy,np.array([.62,.80,1.])*1.3*f,2.2);line(xy,np.array([.25,.45,1.])*.22*f,10)
            if v[-1]: dots([P(p[-1:])[0][0]],26,np.array([.6,.8,1.])*.8*f)
def s_rain(t):
    a=Q('e1',0)-.4;b=Q('e1',1);u=t-a;d=float(ss(b+.6,b+1.6,t));c=float(ss(b+.2,b+2.4,t));P=T(t,lerp([5,18,25],[-4,12.5,46],c)+np.array([.4*u,0,0]),lerp([2.6,5,-.5],[-4,11,-3],c),32,key=1-.80*d,amb0=1-.6*d,ap=2.5,mx=10,ms=marbles(t,lambda q_:1-.7*d))
    streaks(P,t,9.,5,d);text('cosmic rays, 1936',960,985,36,'im',tW,win(t,b+1.5,E_('e1',1)+.2,.4,.3),'m')
def s_mu(t):
    a=Q('e1',2)-.15;bg(t);u=t-a;P=cam((0,.2,11-.5*u),(0,.1,0),30);s=float(ss(-.1,.35,u));glow(P,(0,.2,0),2.4,np.array([1.,.55,.1])*.10*s);space(P,[('mu',(0,.2,0),1.6*(.85+.15*s),1.5,t*.5)],k=s);text('muon',960,930,60,'c',cE,s*win(t,a,a+9),'m')
def balance(P,tilt,y0=0.):
    c,s=np.cos(tilt),np.sin(tilt);A=np.array([-5.4*c,3.+y0+5.4*s,0]);B=np.array([5.4*c,3.+y0-5.4*s,0]);L=5.1;pa=A-[0,L,0];pb=B-[0,L,0]
    return [(A,B,.10),((0,-4.4,-.4),(0,3.5+y0,-.4),.17),(A,pa+[-1.9,0,-.6],.028),(A,pa+[1.9,0,-.6],.028),(B,pb+[-1.9,0,-.6],.028),(B,pb+[1.9,0,-.6],.028),('d',pa,2.3),('d',pb,2.3)],pa,pb
P207=pk(207,2);P197=pk(197,6)
def s_bal(t):
    a=Q('e1',3)-.1;u=t-a;bg(t);P=cam((-.8+.35*u,2.9,24.5),(0,-.1,0),32);n=np.clip(u/ (E_('e1',3)-.9-a),0,1);N=int(round(207*n**1.0));th=.115*(1-2*0)*(1-N/207)
    th=.20*(N/207-1);caps,pa,pb=balance(P,th*1.0)
    space(P,[('mu',pa+[0,1.32,0],1.3,1.2)],[],caps)
    q_=P207-[0,P207[:,1].min(),0];o=np.argsort(q_[:,1]+.25*np.linalg.norm(q_[:,[0,2]],axis=1));q_=q_[o][:max(N,1)];
    if N: 
        z=q_*.60+pb+[0,.32,0];ag=(np.arange(N)[::-1])*(1/ max(207/ (E_('e1',3)-.9-a),1));z[:,1]+=np.clip(.22-ag,0,1)*18;balls(P,z,.30,np.tile((1.,.60,.05),(N,1)),aoc(P207[o][:N],2.6)*.5+.5)
    lab(P,pa,'1 muon',38,cE,win(t,a+.3,a+20,.4,.3),dy=78);lab(P,pb,f'{N} electrons',38,cE,win(t,a+.3,a+20,.4,.3),dy=78)
def s_applemu(t):
    a=Q('e2',0)-.2;u=t-a;P=T(t,[-31+.9*u,8.5,24-.5*u],[-19.6,4.6,4.5],30,key=.42,amb0=.6,ap=9,mx=18)
    g=np.random.default_rng(3)
    for tt in (a+.62,a+1.70,a+2.55):
        x,z=g.uniform(-1.8,1.8,2);dx,dz=g.normal(size=2)*.16;v=t-tt
        if -.02<v<.7:
            f=np.exp(-max(v,0)/.17);c=np.array([-20.6+x,3.1,5.2+z]);y=np.linspace(40,.05,60);p=c+np.stack([dx*(y-3),y-3.1,dz*(y-3)],1);v_=((p-P.p)@P.R)[:,2]<-1;xy,zz=P(p[v_]);fb.use();add();line(xy,np.array([1.,.72,.25])*2.6*f,3.);line(xy,np.array([1.,.5,.12])*.34*f,14);dots([P(c[None]+[0,2.4,0])[0][0]],42,np.array([1.,.7,.3])*1.0*f)
def s_rabi(t):
    a=Q('e2',1)-.15;b=Q('e2',2);bg(t);u=t-a;P=cam((0,.2,12-.3*u),(0,-.55,0),30);space(P,[('mu',(0,.35,0),1.25,1.2,t*.5)]);k=float(ss(b-.1,b+.25,t))
    text('“Who ordered that?”',960,850,96,'ci',tW,k,'m');text('I. I. Rabi, as the story is told',960,915,30,'i',tG,k,'m')
def s_copy(t):
    a=E_('e2',2)-.1;u=t-a;b=Q('e3',2)-.1;v=float(ss(b-.6,b+1.,t));w=float(ss(Q('e3',0),Q('e3',1)+.6,t));p=lerp(lerp([-2.5,16.5,18.5],[-6.,22.,21.],w),[-1.5,22.5,21.],v);g=lerp(lerp([-6.,5.4,.8],[-6.2,5.2,-.4],w),[-4.2,5.2,-.4],v)
    T(t,p,g,34,ap=2.5,mx=10)
def s_top(t):
    a=Q('e4',0)-.2;u=t-a;bg(t);P=cam((.8-.2*u,2.9,24.5),(0,-.1,0),32);r=float(ss(a+.1,a+1.2,t));f=float(ss(a+1.7,a+3.,t));th=(.20*(1-f)-.032*f+.03*f*np.exp(-(t-a-3)*1.2)*np.sin((t-a-3)*5)*(t>a+3))
    caps,pa,pb=balance(P,-th);z=P197*.72;z=z-[0,z[:,1].min(),0]+pb+[0,.38+16*(1-f),0]
    caps2=caps;space(P,[('top',pa+[0,1.32,0],1.3,1.5)],[],caps2);cl=z.mean(0);glow(P,cl,4.2,np.array([1.,.46,.07])*.10*f);balls(P,z,.36,nuc_cols(79,118,7),aoc(P197,2.8))
    lab(P,pa,'1 top quark',38,cU,float(ss(a+.3,a+.8,t)),dy=78);lab(P,pb,'1 gold atom',38,(1.,.84,.5),f,dy=78)
    k=win(t,Q('e4',0)+4.0,Q('e4',1)-.15,.4,.3);text('no size ever measured',960,985,32,'i',tG,k,'m')
DEC=[('top',0.,[('bottom',(-1.,.2)),('mub',(1.,.9)),('num',(1.2,-.5))],'top quark','gone in 0.0000000000000000000000005 seconds')]
def s_decay(t):
    a=Q('e4',1)-.1;bg(t);P=cam((0,0,17),(0,-.3,0),30);fb.use();u=t-a;ms=[]
    for j,(k0,x,out,n,c) in enumerate((('top',-5.,['up','down','up','e','nue'],'top quark',cU),('mu',5.,['e','nue','num'],'muon',cE))):
        T0=1.35+.9*j;v=u-T0;c0=np.array([x,.5,0]);
        if v<0: 
            sh=max(0,1+v*2.5)*.06;ms.append((k0,c0+np.array([np.sin(t*70),np.cos(t*83),0])*sh,1.25,1.5+3*max(0,1+v*3)))
        else:
            glow(P,c0,1.6,np.array([1.,.75,.45])*1.5*np.exp(-v/.12)*.45)
            for i,o in enumerate(out): th=.5+i*2*np.pi/len(out)+j;d=2.6*(1-np.exp(-v*2.2));ms.append((o,c0+np.array([np.cos(th),np.sin(th),.3*np.sin(i*3)])*d,.46*min(v/.12,1),1.5))
        text(n,960+x*103,850,40,'im',c,win(t,a+.2,a+9,.3,.3),'m')
        text(('lasts half a trillionth of a trillionth of a second','lasts 2 millionths of a second')[j],960+x*103,895,27,'i',tG,win(t,a+.4,a+9,.3,.3),'m')
    space(P,ms)
def s_apple3(t):
    a=Q('e4',2)-.15;u=t-a;T(t,[-29+.8*u,8.,21-.5*u],[-18.8,4.2,3.6],30,ap=8,mx=18)
def s_why(t):
    a=Q('e4',3)-.15;u=t-a;P=T(t,[-5.4+.2*u,28.5,19.],[-5.4,5.2,.4],36,ap=1.,mx=6)
    for i in range(3): lab(P,(CX[i],6.,9.75),'set %d'%(i+1),36,tW,float(ss(0,.3,u-.35*i)))
def s_slot(t):
    a=Q('f1',0)-.45;u=t-a;P=T(t,[4.5+.7*u,13.5-.6*u,16.5-.7*u],[8.6,5.4,-.3],30,ap=5,mx=14)
    k=.5+.5*np.sin(t*3.);fb.use();add();glow(P,(9.7,5.0,-.1),1.0,np.array([.75,.85,1.])*.10*(.5+k)*win(t,a+.3,a+20,.5,.3))
def sheet(P,t,A,k,c=(0,0,0),n=46,ext=15.,y0=-2.2,flat=1.):
    fb.use();add();x=np.linspace(-ext,ext,n);z=np.linspace(-ext*1.4,ext*.55,n);xx=np.linspace(-ext,ext,160);zz=np.linspace(-ext*1.4,ext*.55,160)
    def h(X,Z): r=np.hypot(X-c[0],Z-c[2]);return y0+.05*np.sin(X*.9+t*1.1)*np.cos(Z*.7-t*.8)+A*np.cos(r*1.9-t*4.2)*np.exp(-r*.32)
    for q_,sw in((x,0),(z,1)):
        if sw==0: X=np.repeat(x[:,None],160,1);Z=np.repeat(zz[None],n,0)
        else: X=np.repeat(xx[None],n,0);Z=np.repeat(z[:,None],160,1)
        H_=h(X,Z);p=np.stack([X,H_,Z],-1);xy,d=P(p);f=np.exp(-np.maximum(d-10,0)/11.)*np.clip((d-3)/4,0,1);b=.30+1.6*np.clip((H_-y0)*1.0,-.15,1.2);line(xy,np.array([.62,.72,1.])*(k*.33*f*b)[...,None],1.2)
    return h
def s_field(t):
    a=Q('f1',2)-.15;u=t-a;bg(t);P=cam((0,2.2-.1*u,13),(0,-.9,0),34);A=.95*float(ss(.4,1.8,u));h=sheet(P,t,A,1.);y=h(0,0)+1.35;space(P,[('H',(0,y,0),1.05*float(ss(.6,1.4,u))+1e-3,2.)]);glow(P,(0,y,0),1.7,np.array([.6,.72,1.])*.10*float(ss(.6,1.4,u)))
    text('the Higgs boson: a ripple',960,975,34,'im',(.86,.90,1.),win(t,a+.9,a+9,.4,.3),'m');text('the Higgs field: everywhere, even in empty space',960,1020,28,'i',tG,win(t,a+1.4,a+9,.4,.3),'m')
gL=np.random.default_rng(8);LAT=np.stack(np.meshgrid(np.arange(-9,10),np.arange(-5,6),np.arange(-6,3)),-1).reshape(-1,3).astype(float)*1.25+gL.normal(size=(19*11*9,3))*.16
def field_dots(P,t,k,near=None,link=0.,col=(.60,.72,1.)):
    fb.use();add();p=LAT+.07*np.sin(t*1.3+LAT[:,[1,2,0]]*2.);xy,z=P(p);f=np.exp(-np.maximum(z-8,0)/9.);dots(xy,np.clip(.055*P.F*540/z,1.3,16),np.array(col)*(k*.55*f)[:,None])
    if near is not None and link>0:
        d=np.linalg.norm(p-near,axis=1);i=np.where((d<2.7)&(d>.3))[0];a_=np.repeat(P(near[None])[0],len(i),0);w=(np.clip(1-d[i]/2.7,0,1)**.8*link)[:,None,None];s=np.linspace(0,1,8)[None,:,None];line(a_[:,None]*(1-s)+xy[i][:,None]*s,np.array(col)*(w*.9)*np.ones((1,8,1)),1.5)
def s_feel(t):
    a=Q('f1',3)-.15;b=Q('f1',4)-.1;bg(t);P=cam((0,.3,13),(0,.1,0),34)
    if t<b:
        c=np.array([-3.4+(t-a)*1.1,.3,0]);field_dots(P,t,1.,c,1.);space(P,[('e',c,.85,1.6,t)]);s,sub,k,cc=('electron','feels the field: has mass',win(t,a+.2,b,.4,.25),cE)
    else:
        c=np.array([-8.5+(t-b)*7.8,.3,0]);field_dots(P,t,1.);fb.use();add();x=np.linspace(0,7,40)[:,None];xy,z=P(c-np.array([1,0,0])*x);line(xy,np.array([1.,.85,.5])*(.9*np.exp(-x*.5)),6);glow(P,c,1.0,np.array([1.,.88,.6])*.22);space(P,[('ph',c,.75,1.2)]);s,sub,k,cc=('photon','does not feel it: no mass',win(t,b+.1,b+9,.3,.25),(1.,.95,.8))
    text(s,960,955,46,'im',cc,k,'m');text(sub,960,1005,32,'i',tW,k,'m')
def s_off(t):
    a=Q('f2',0)-.35;b=Q('f2',0)+.75;bg(t);P=cam((0,.2,12),(0,0,0),34);off=float(ss(b,b+1.6,t));field_dots(P,t,1-off);m=max(1-float(ss(b+.3,E_('f2',2)-.2,t))**.8,.012);s=.72/m
    k=min(1.,m**.45);edots(P,CARB,s,(1.,.52,.09),1.1*k,.016*min(1/m,3.)**.5,t);glow(P,(0,0,0),1.15*s,np.array([1.,.46,.07])*.085*m**1.3)
    d=float(ss(Q('f2',2)-.1,E_('f2',2)+1.2,t));balls(P,NC*.30,.15,nuc_cols(6,6,4),aoc(NC,1.5))
    text('Higgs field: on',960,985,36,'im',(.80,.87,1.),win(t,a+.2,b+.3,.3,.3),'m');text('Higgs field: off',960,985,36,'im',(1.,.55,.45),win(t,b+.6,a+30,.4,.3),'m')
    text('electron mass: %d%%'%(round(100*(m if m>.013 else 0))),960,1028,27,'i',tG,win(t,b+.3,a+30,.4,.3),'m')
def s_pred(t):
    a=E_('f2',2)+1.15;b=Q('f3',1);bg(t);u=t-a;P=cam((0,2.,13),(0,-.9,0),34);f=float(ss(b-.2,b+.7,t));h=sheet(P,t,.10+.8*f,.75);y=h(0,0)+1.35
    space(P,[('H',(0,y,0),1.05,.6+1.4*f)],k=f) if f>.01 else None
    if f<1:
        th=np.linspace(0,2*np.pi,60);c,z=P(np.array([[0,-.8,0]]));r=1.05*P.F*540/z[0]
        for i in range(0,60,2): line(c[0]+r*np.stack([np.cos(th[i:i+2]),np.sin(th[i:i+2])],1),np.array([.7,.8,1.])*.8*(1-f)*float(ss(0,.5,u)),1.6)
    text('predicted 1964',960,975,40,'im',tG,win(t,Q('f3',0)+1.3,b-.05,.4,.25),'m');text('found 2012',960,975,40,'im',(.88,.92,1.),win(t,b+.2,b+9,.3,.3),'m')
def s_drop_h(t):
    a=E_('f3',1)-.15;u=t-a;v=float(ss(LAND['H']+.3,Q('g1',0)+.6,t));w=float(ss(Q('g1',0)+.2,Q('g1',1)+2.,t));p=lerp(lerp([5.5,13,16.],[-1.5,26,24],v),[-3.6,21,48],w);g=lerp(lerp([8.8,5.6,-.3],[-.6,5,-.6],v),[-3.6,12.4,-5.],w);b=np.exp(-max(t-LAND['H'],0)/.9)*(t>LAND['H'])
    T(t,p,g,31+3*w,ap=5*(1-v)+1.5,mx=14,ms=marbles(t,lambda k:1+3*b if k=='H' else 1+2.0*b))
    text('17 of 17',960,1020,46,'im',tW,win(t,Q('g1',0)-.05,Q('g1',1)+.2,.3,.4),'m')
DG='1.001159652180';DM='1.001159652181'
def s_mag(t):
    a=Q('g1',2)-.15;b=Q('g1',3);c=Q('g1',4);e=E_('g1',4);bg(t);v=float(ss(b-.5,b+.4,t));P=cam((0,.2,12.5),(0,-.2-1.35*v,0),34);R=1.0;fb.use();add()
    for L in(1.7,2.5,3.6,5.2,7.5):
        th=np.linspace(np.arcsin(np.sqrt(R/L)),np.pi-np.arcsin(np.sqrt(R/L)),90);r=L*np.sin(th)**2
        for j in range(8):
            f=j*np.pi/4+t*.25;xy,z=P(np.stack([r*np.sin(th)*np.cos(f),r*np.cos(th),r*np.sin(th)*np.sin(f)],1));w=.5+.5*np.sin(np.linspace(0,14,90)*1.-t*5);line(xy,np.array([1.,.66,.22])*(.10+.22*w[:,None])*(1-.55*v*0)*.9,1.4)
    space(P,[('e',(0,0,0),R,1.4,t*2.)])
    panel(292,735,1330,925,.62*float(ss(b-.1,b+.3,t)))
    for i,(s,t0,y,n,cc) in enumerate(((DG,b+.3,800,'theory',tW),(DM,c+.35,900,'measurement',cE))):
        k=float(ss(t0-.2,t0+.1,t));text(n,560,y,34,'im',tG,k,'r')
        N=int(np.clip((t-t0)/.09,0,len(s)));x=610
        for j,ch in enumerate(s):
            w=19 if ch=='.' else 42
            if j<N: text(ch,x+w/2,y,66,'im',cc if j<len(s)-1 else (1.,.55,.42),1.,'m')
            x+=w+(14 if j in(4,7,10) else 0)
    k=win(t,e+.6,e+9,.4,.3);text('the same, to about one part in a trillion',960,985,38,'im',(1.,.90,.68),k,'m')
def s_earth(t):
    a=Q('g2',0)-.25;u=t-a;ctx.disable(moderngl.BLEND);EAR(fb,s=EB,r=.33,a=float(1.9+.05*u),c0=(0.,.06));fb.use();add();g=np.random.default_rng(2);dots(g.uniform(0,1,(260,2))*[1920,1080]*1.,g.uniform(1,2.2,260),np.array([.8,.85,1.])*.0+.0)
    k=float(ss(.5,3.,u));th=np.linspace(-np.pi*.5,-np.pi*.5+2*np.pi*k,200);R=.33*1080*1.10;c=np.array([960,540-.06*1080]);line(c+np.stack([R*np.cos(th),R*np.sin(th)],1),np.array([1.,.72,.25])*1.3,2.2)
    text('40,000 kilometers around',960,955,38,'im',tW,win(t,a+1.2,a+20,.4,.3),'m');text('off by less than 0.05 millimeters',960,1008,38,'im',cE,win(t,a+3.4,a+20,.4,.3),'m')
FALL=E_('h1',0)+.35
def apple_y(t): # held up, released, real gravity slowed three times
    h0=11.;g=980/9.;d=t-FALL
    if d<0: return h0
    tf=np.sqrt(2*h0/g);
    if d<tf: return h0-.5*g*d*d
    d-=tf;v=13.
    for _ in range(4):
        tb=2*v/g
        if d<tb: return v*d-.5*g*d*d
        d-=tb;v*=.34
    return 0.
HITT=FALL+np.sqrt(2*11/(980/9.))
def s_fall(t):
    a=Q('h1',0)-.35;u=t-a;y=apple_y(t);s=max(0,1-(t-HITT)/.5)*(t>HITT);k=.10*s*np.array([np.sin(t*61),np.sin(t*47),0]);AP=np.array([-20.6,3.15+y,5.2]);T(t,np.array([-13+.5*u,12.5,43-.6*u])+k,np.array([-11,10.8,0])+k,38,AP=tuple(AP),AR=.0+.3*min(max(t-FALL,0),1.2),ap=3,mx=12,ms=marbles(t,None,.12*s))
def s_nograv(t):
    a=Q('h2',1)-.25;u=t-a;T(t,[-9+3.4*u,19.5,20.5],[-5+3.1*u,5.2,-.4],32,ap=3,mx=10)
gG=np.random.default_rng(21);_n=26000;_r=gG.gamma(2.,1.45,_n);_a=gG.integers(0,2,_n)*np.pi+np.log(np.maximum(_r,.2))*2.6+gG.normal(size=_n)*(.42+.25*(gG.uniform(size=_n)<.35)*4);GAL=np.stack([_r*np.cos(_a),gG.normal(size=_n)*.10*(1+1.8*np.exp(-_r)),_r*np.sin(_a)],1);GC=np.where(gG.uniform(size=_n)[:,None]<np.clip(np.exp(-_r/2.)[:,None]+.15,0,1),(1.,.72,.42),(.50,.66,1.))*gG.exponential(size=_n)[:,None].clip(.2,4)
def s_gal(t):
    a=Q('h2',2)-.1;u=t-a;b=a+2.7;bg(t,a=(.001,.001,.003),b=(.004,.005,.012));P=cam((0,7.2+.15*u,17.5),(0,-.5,0),34);k=float(ss(b,b+1.4,t));v0=1.
    w=np.clip(.30/np.maximum(_r,.6),0,.5)*u+.6;c,s=np.cos(w),np.sin(w);p=np.stack([GAL[:,0]*c+GAL[:,2]*s,GAL[:,1],-GAL[:,0]*s+GAL[:,2]*c],1);xy,z=P(p)
    for R,f in((7.2,.05),(4.6,.06),(2.8,.07)): glow(P,(0,0,0),R*.62,np.array([.20,.30,.95])*f*k*1.35)
    dots(xy,np.full(len(xy),2.6),GC*.20);glow(P,(0,0,0),.75,np.array([1.,.78,.5])*.55)
    text('ordinary matter: about 1/6',960,955,36,'im',tW,win(t,b+.3,a+30,.4,.3),'m');text('dark matter: about 5/6',960,1005,36,'im',(.58,.70,1.),win(t,b+.7,a+30,.4,.3),'m')
def s_drawer(t):
    a=Q('h3',0)-.35;b=Q('h3',1)+.15;u=t-a;o=float(ss(b,b+2.2,t));v=float(ss(a+.6,b+1.6,t))
    p=lerp([-4,18,31],[-7.5,11.5,30.],v);g=lerp([-.5,6,0],[0,3.2,9.],v);T(t,p,g,34-2*v,drw=3.4*o,ap=4,mx=12,key=1-.35*o,amb0=1-.3*o)
G3=['up','down','e'];G4=['g','ph','W','Z']
def s_recap(t):
    a=Q('i1',0)-.45;t3,t4,t1,tr,tg=Q('i1',1),Q('i1',2),Q('i1',3),Q('i1',4),Q('i1',5);e=E_('i1',5)
    grp=0 if t<t3 else 1 if t<t4-.1 else 2 if t<t1-.1 else 3 if t<tg-.1 else 4 if t<tg+1.0 else 5
    def lit(k):
        i=1 if k in G3 else 2 if k in G4 else 3 if k=='H' else 4 if k=='nue' else 5;s=[None,t3,t4-.1,t1-.1,tg-.1,tg+1.0][i];en=[None,t4-.1,t1-.1,tg-.1,tg+1.,e+.6][i]
        return win(t,s,en+.15,.25,.25),i
    d=float(ss(t3-.4,t3+.2,t))*(1-float(ss(e+.3,e+1.4,t)));w=float(ss(e+.2,e+2.6,t));v=float(ss(a,t3,t))
    def gl(k):
        l,i=lit(k);base={'ph':.55}.get(k,1.);n=KIND[k]['g'];return (1-d)+d*(.25*base+l*(.55/n if k!='ph' else 2.2))
    p=lerp(lerp([-3,25.5,24.5],[-.4,27.,22.5],v),[-4.6,18.,52.],w);g=lerp([-.4,5,-.9],[-4.6,10.4,-3.],w)
    AP_=(-20.6,3.15,5.2);P=T(t,p,g,32+3*w,key=1-.72*d,amb0=1-.55*d,ap=1.5,mx=8,ms=marbles(t,gl),drw=3.4*0)
    for i,s,c,x in((1,'3 build everything you can touch',cE,0),(2,'4 carry the forces',cG,0),(3,'1 comes from the field that gives mass',(.86,.91,1.),0),(4,'1 ghost',cN,0),(5,'8 copies nobody ordered',cU,0)):
        s0=[None,t3,t4-.1,t1-.1,tg-.1,tg+1.0][i];en=[None,t4-.1,t1-.1,tg-.1,tg+1.,e+.7][i]
        panel(560 if i in(1,3) else 660,962,1360 if i in(1,3) else 1260,1034,.55*win(t,s0,en+.1,.25,.25));text(s,960,1012,42,'im',c,win(t,s0,en+.1,.25,.25),'m')
    text('usual count: antimatter twins, W⁺ and W⁻, and the 8 kinds of gluon are not counted separately'.replace('W⁺ and W⁻','the two charges of W'),960,1064,22,'i',tG,win(t,t4,e+.6,.5,.4),'m')
    return dict(fade=1-ss(DUR-1.3,DUR-.1,t))
# ------------------------------------------------ edit list: start, scene, dissolve seconds
def build():
    L=[(0,s_open,0),(Q('b1',0)-.5,s_fill,0),(E_('b1',1)+.05,lambda t:cells(t,E_('b1',1)-.05,Q('b1',3)+.35),.3),(Q('b1',3)-.05,lambda t:atoms(t,Q('b1',3)-.35,Q('b2',0)-.2),.35),(Q('b2',0)-.2,s_atom,.4),(Q('b2',1)-.2,s_drop_e,0),(Q('b2',2)-.1,s_nuc,0),(Q('b2',4)-.15,s_drop_q,0),
    (Q('b3',0)-.35,s_build,0),(Q('b4',0)-.35,s_elem,0),(E_('b4',3)+.35,s_recipe,0),(Q('c1',0)-.45,s_gluon,0),(E_('c1',1)-1.0,s_drop_g,0),(Q('c1',2)-.12,s_elec,0),(Q('c1',3)-.1,s_photon,0),(Q('d1',0)-.35,s_sun,0),(Q('d1',1)+1.2,s_fuse,.45),(Q('d3',0)-.9,s_drop_w,0),(Q('d3',1)-.1,s_dark,0),
    (Q('e1',0)-.4,s_rain,0),(Q('e1',2)-.15,s_mu,0),(Q('e1',3)-.1,s_bal,0),(Q('e2',0)-.2,s_applemu,0),(Q('e2',1)-.15,s_rabi,0),(E_('e2',2)-.0,s_copy,0),(Q('e4',0)-.2,s_top,0),(Q('e4',1)-.1,s_decay,0),(Q('e4',2)-.15,s_apple3,0),(Q('e4',3)-.15,s_why,0),
    (Q('f1',0)-.45,s_slot,0),(Q('f1',2)-.15,s_field,0),(Q('f1',3)-.15,s_feel,0),(Q('f2',0)-.35,s_off,0),(E_('f2',2)+1.15,s_pred,0),(E_('f3',1)-.0,s_drop_h,0),(Q('g1',2)-.15,s_mag,0),(Q('g2',0)-.25,s_earth,0),(Q('h1',0)-.35,s_fall,0),(Q('h2',1)-.25,s_nograv,0),(Q('h2',2)-.1,s_gal,0),(Q('h3',0)-.35,s_drawer,0),(Q('i1',0)-.45,s_recap,0)]
    return L
EDL=build()
snap=tex(W,H);snapf=ctx.framebuffer([snap]);idp=Pass('uniform sampler2D s;void main(){o=vec4(texture(s,uv).rgb,1);}');ovk=Pass('uniform sampler2D s;uniform float k;void main(){o=vec4(texture(s,uv).rgb*k,k);}')
PP=ctx.program(vertex_shader='#version 330\nin vec2 p;out vec2 v;void main(){v=p;gl_Position=vec4(p.x/960.-1.,1.-p.y/540.,0,1);}',fragment_shader='#version 330\nin vec2 v;out vec4 o;uniform vec4 r;uniform float a;void main(){vec2 q=abs(v-.5*(r.xy+r.zw))-.5*(r.zw-r.xy)+16.;float d=length(max(q,0.))+min(max(q.x,q.y),0.)-16.;o=vec4(vec3(.012,.016,.03)*a,a)*smoothstep(1.,-1.,d);}')
pbuf=ctx.buffer(reserve=48,dynamic=True);pva=ctx.vertex_array(PP,[(pbuf,'2f','p')])
def frame(t):
    i=max(j for j,x in enumerate(EDL) if t>=x[0]-1e-6);t0,f,dv=EDL[i];QT.clear();PAN.clear();r={}
    ctx.disable(moderngl.BLEND);fb.use();fb.clear()
    if dv and t<t0+dv:
        EDL[i-1][1](t);QT.clear();PAN.clear();ctx.disable(moderngl.BLEND);idp(snapf,s=hdr);r=f(t) or {};fb.use();add();ovk(fb,s=snap,k=float(1-ss(0,dv,t-t0)))
    else: r=f(t) or {}
    fd=float(r.get('fade',1.));finish(seed=int(t*FPS),expo=.92,fade=fd,bk=.05)
    out.use();add()
    for x0,y0,x1,y1,a in PAN:
        if a>.003: pbuf.write(np.array([x0,y0,x1,y0,x0,y1,x0,y1,x1,y0,x1,y1],'f4').tobytes());PP['r']=(x0,y0,x1,y1);PP['a']=float(a);pva.render(moderngl.TRIANGLES,6)
    if fd<1: QT[:]=[(*q_[:6],q_[6]*fd,*q_[7:]) for q_ in QT]
    flush()
