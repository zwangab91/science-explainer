import sys
from gl3 import *
GOLD=np.array([1.,.40,.055]);HOT=np.array([1.,.56,.16]);tA=(1.,.78,.44);tB=(.62,.86,1.);ICE=np.array([.35,.65,1.])
QR,QG,QB=(1.,.10,.07),(.10,.85,.22),(.12,.32,1.)
q0=lambda i,k=0:q(i,k,0);q1=lambda i,k=0:q(i,k,1);END=DUR
def cap(s,t,a,b,y=1022,col=(.76,.80,.86),sz=30,g=1.): text(s,960,y,sz,'i',col,win(t,a,b,.4,.4)*g,'m')
def orbit(tgt,d,yaw,el,fov=32): yaw,el=np.radians(yaw),np.radians(el);return Cam(np.array(tgt,float)+d*np.array([np.sin(yaw)*np.cos(el),np.sin(el),np.cos(yaw)*np.cos(el)]),tgt,fov)
_r=np.random.default_rng(12);mot=_r.uniform(0,1,(150,5))
def motes(cam,t,g,col=(1.,.8,.55),box=9.,cen=(0,1.5,0)):
    P=(mot[:,:3]+np.stack([.012*t*(mot[:,3]-.5),.01*t*mot[:,4],.012*t*(mot[:,4]-.5)],-1))%1.;P=(P-.5)*box*np.array([1.7,1.,1.])+cen;xy,z=cam(P);z_=np.maximum(z,.3)
    k=(z>.6);r=np.clip(14/z_*(1+1.2*mot[:,3]),1.6,16);dots(xy[k],r[k],(g*(.02+.10*mot[:,4:5]**2)*np.array(col)*np.clip(3/r,0.15,1)[:,None])[k])
# ---------------------------------------------------------------- closed loops of glue: smooth random closed curves held inside a ball
NL,NP=24,190;S=np.linspace(0,2*np.pi,NP)
_h=np.random.default_rng(41);HA=_h.normal(size=(NL,4,3))*np.array([1.,.85,.55,.30])[:,None];HB=_h.normal(size=(NL,4,3))*np.array([1.,.85,.55,.30])[:,None];HW=_h.uniform(.25,.6,(NL,4))*_h.choice([-1,1],(NL,4))
def loops(t,R=1.,wig=0.):
    k=np.arange(1,5);a=S[None,:,None]*k+t*HW[:,None,:];P=np.einsum('lnk,lkc->lnc',np.cos(a),HA)+np.einsum('lnk,lkc->lnc',np.sin(a),HB)
    Q=P.reshape(-1,3);m=Q.mean(0);w,V=np.linalg.eigh(np.cov((Q-m).T));P=(P-m)@(V/np.sqrt(w))@V.T   # same width in every direction
    r=np.linalg.norm(P,axis=-1,keepdims=True)+1e-9;return P/r*np.tanh(r/1.75)*1.08*R
_o=np.random.default_rng(7);OP=_o.uniform(-1,1,(NL,8))
def strands(t,x,L=4.2,amp=1.):
    """open wavy strands; even ones travel in from the left, odd ones from the right; x = distance of their middles from the centre"""
    s=np.linspace(-1,1,NP)[None];sg=np.where(np.arange(NL)%2==0,-1,1)[:,None];X=sg*x+s*L*.5*sg*-1.+OP[:,6:7]*.5
    y=OP[:,:1]*.75+amp*(.20*np.sin(5*s+3*OP[:,1:2]+t*1.7)+.10*np.sin(11*s+5*OP[:,2:3]-t*2.3));z=OP[:,3:4]*.7+amp*(.20*np.cos(4.4*s+3*OP[:,4:5]+t*1.3)+.10*np.sin(9*s+4*OP[:,5:6]+t*2.))
    return np.stack([X,y,z],-1)
def tangle(t,x,w,R=1.):
    """w 0 -> open strands, 1 -> closed loops; each point swings round while it goes home"""
    A=strands(t,x);B=loops(t,R);u=np.clip(w*1.5-.5*np.linspace(0,1,NL)[:,None],0,1);u=(u*u*(3-2*u))[...,None];P=A*(1-u)+B*u;an=(1-u[...,0])*u[...,0]*5.;c,s=np.cos(an),np.sin(an)
    return np.stack([P[...,0]*c-P[...,2]*s,P[...,1],P[...,0]*s+P[...,2]*c],-1)
def endfade(n=NP,k=1.): s=np.linspace(-1,1,n);return 1-k*np.clip((np.abs(s)-.8)/.2,0,1)**2*.92
GR_=np.random.default_rng(3).uniform(.55,1.25,(64,1))
def gluetube(sc,C,g=1.,r=.021,open_=0.,col=GOLD): sc.tube(C,r*endfade(k=open_)*GR_[:len(C)],col,HOT,flow=float(g))
def glow(cam,p,R,col): xy,z=cam(np.array(p,float));blob(xy[0],xy[1],R*cam.f/z*.5,R*cam.f/z*.5,np.array(col,float))
def hero(t,cam,g=1.,R=1.,p=(0,0,0),floor=None,spin=.18,sc=None,halo=1.,**k):
    s=sc or Scene(cam,tm=t,**k);C=loops(t*.8,R)@rot((.1,1,.05),t*spin).T+np.array(p,float);s.gl=[(p,R*1.5,GOLD*.10*g*halo),(p,R*.55,GOLD*.35*g*halo)];gluetube(s,C,g,.021*R)
    if sc is None: s.draw(floor,glows=s.gl)
    return s
# ---------------------------------------------------------------- A magnets
ML,MH=2.6,.42   # length, half thickness
mesh('mag',*boxgrid(ML/4,MH,MH,.05))
def magfield(P,g):
    """field of two uniformly magnetised bars, north faces towards each other, gap g: the four charged end faces (each 5x5 charges)"""
    e=np.linspace(-.8,.8,5)*MH;Y,Z=np.meshgrid(e,e);B=np.zeros(P.shape)
    for x,s in((-g/2-ML,-1),(-g/2,1),(g/2,1),(g/2+ML,-1)):
        d=P[...,None,:]-np.stack([np.full(25,x),Y.ravel(),Z.ravel()],-1);B+=s*(d/np.maximum((d**2).sum(-1,keepdims=True),.004)**1.5).sum(-2)/25
    return B
def fieldlines(g,n=110,naz=5):
    a0=[];az=np.radians(np.linspace(0,180,naz))
    for sx in(-1,1):
        for th_ in np.radians([14,34,58,88,122]):
            for a in az: a0.append([sx*(g/2+.02)+-sx*.30*np.cos(th_),MH*.98*np.sin(th_)*np.cos(a-np.pi/2+0) if 0 else (MH*.75+.0)*np.sin(th_)*np.sin(a),(MH*.75)*np.sin(th_)*np.cos(a)])
    P=np.array(a0);P[:,0]=np.clip(P[:,0],None,None);out=[P];h=.062
    for i in range(n-1):
        B=magfield(P,g);k=B/(np.linalg.norm(B,axis=-1,keepdims=True)+1e-9);m=P+.5*h*k;B=magfield(m,g);k=B/(np.linalg.norm(B,axis=-1,keepdims=True)+1e-9);sp=h*np.clip(.6+.5*np.linalg.norm(P,axis=-1,keepdims=True),.6,1.7);P=P+sp*k;out.append(P)
    P=np.stack(out,1);u=np.linspace(0,1,n);G=[]
    for c in P: # keep each line up to the far end face of its magnet, then space its points evenly
        x=np.abs(c[:,0]);e=(x>g/2+ML-.05)&(x<g/2+ML+.30)&(np.abs(c[:,1])<MH+.12)&(np.abs(c[:,2])<MH+.12);j=int(np.argmax(e)) or n;c=c[:max(j,4)];s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];G.append(np.stack([np.interp(u*s[-1],s,c[:,k]) for k in range(3)],-1))
    return np.array(G)
def gap(t): # pushed together, springing back a little each time
    a=q0('a1');return float(kf(t,(0,3.4),(a+.2,3.2),(a+1.5,1.15),(a+2.1,1.42),(a+2.9,.92),(a+3.5,1.25),(a+4.5,.86),(q0('a3'),.95)))+.012*np.sin(t*31)*float(win(t,a+1.2,q0('a2')+.5))
NF=50;_u=np.random.default_rng(5);LA=_u.normal(size=(NF,3,3))*np.array([1.,.7,.4])[:,None];LB=_u.normal(size=(NF,3,3))*np.array([1.,.7,.4])[:,None]
def lump(t,n,R=.8):
    s=np.linspace(0,2*np.pi,n);k=np.arange(1,4);a=s[None,:,None]*k+t*.5*np.array([1,-1,1]);P=np.einsum('lnk,lkc->lnc',np.broadcast_to(np.cos(a),(NF,n,3)),LA)+np.einsum('lnk,lkc->lnc',np.broadcast_to(np.sin(a),(NF,n,3)),LB);r=np.linalg.norm(P,axis=-1,keepdims=True)+1e-9;return P/r*np.tanh(r/1.9)*R*1.1
TIT=q1('a4',1)+.25;B1=q0('b1')-.5
def hook(t):
    a2,a3,a4=q0('a2'),q0('a3'),q0('a4');sh=np.array([0,.62,0]);pu=ss(q0('a3')-1.2,q0('a3')+1.6,t)
    if t<TIT-2.7:
        cam=orbit((0,.55,0),7.2-1.6*ss(0,a2,t)-.6*pu,-24+t*1.7,24-9*pu,34);fade=1-ss(a2+.5,a2+2.6,t);g=gap(t);sc=Scene(cam,tm=t,kg=ss(.2,1.6,t)*(1-.75*ss(a2,a3,t)))
        w=ss(a3-1.0,a3+1.5,t);bu=max(t-(a4+.75),0.);P=fieldlines(g)
        if w>0: 
            u=np.clip(w*1.4-.4*np.linspace(0,1,NF)[:,None,None]**1.,0,1);u=u*u*(3-2*u);P=P*(1-u)+lump(t,P.shape[1])*u
        if bu>0: P=P*(1+bu*5.5)      # a lump of plain electric and magnetic field flies apart at the speed of light
        lg=ss(q0('a1')+.6,q0('a1')+2.4,t)*np.exp(-bu*2.3)
        if fade>.01:
            for sx in(-1,1):
                x=sx*(g/2+ML/4);x2=sx*(g/2+3*ML/4);sc.add('mag',M4((x,MH+.004,0)),(.62,.035,.03),ro=.22,al=fade if fade<1 else 1.,mt=.0);sc.add('mag',M4((x2,MH+.004,0)),(.50,.54,.60),ro=.28,mt=.75,al=fade if fade<1 else 1.)
        Y=P*np.array([1,1,1])+[0,MH+(sh[1]-MH)*pu+.25*w,0]
        if bu==0: Y[...,1]=np.maximum(Y[...,1],.02)
        k=np.ones(P.shape[:2])
        reach=np.clip((lg*1.15-np.linspace(0,1,P.shape[1]))*8,0,1);k=k*reach if lg<1 and bu==0 else k
        sc.tube(Y,(.0017*k+.00002)*np.linalg.norm(Y-cam.pos,axis=-1),ICE*.9,ICE*1.6,ns=6,flow=1.15*float(np.exp(-bu*2.3)) if lg>0 else .001)
        ao=[(sx*(g/2+ML/2),0,ML*.62,.62) for sx in(-1,1)] if fade>.02 else [];ao=[(a,b,c/max(fade,.05)**.0,d) for a,b,c,d in ao]
        if w>0: pass
        sc.draw(dict(ao=ao if fade>.5 else (),pool=(0,0,4.5),refl=.5),glows=[((0,.87,0),1.5+bu*4,ICE*.10*w*np.exp(-bu*3))]);motes(cam,t,.9*sc.u['kg'])
        if fade>.03 and sc.u['kg']>.05:
            for sx in(-1,1):
                for nm,x in(('N',g/2+.36),('S',g/2+ML-.36)): decal(cam,nm,(sx*x,MH+.004,MH+.006),(1,0,0),(0,1,0),.95,(.95,.95,.95) if nm=='N' else (.012,.014,.02),.85*fade*min(sc.u['kg']*1.2,1))
        cap('Field lines calculated for these two magnets',t,q0('a1')+2.2,a2+.8)
        a=float(1-ss(TIT-2.2,TIT-1.7,t));return min(1.,ss(0,1.,t))
    u=ss(TIT-2.4,TIT+1.8,t);cam=orbit((0,.72,0),6.3-.5*(t-TIT)/5,18+4*(t-TIT),7,34);w=ss(TIT-1.5,TIT+1.5,t);C=tangle(t,4.6*(1-ss(TIT-2.7,TIT+.9,t))**1.1,w)*.95@rot((.1,1,.05),t*.18).T+[0,1.12,0]
    g=1.*ss(TIT-2.7,TIT-1.5,t);sc=Scene(cam,tm=t,kg=.55*u);gluetube(sc,C,g,.021,1-w);sc.draw(dict(pool=(0,0,3.5),refl=.5,col=(.05,.032,.02)),glows=[((0,1.12,0),2.1,GOLD*.12*w),((0,1.12,0),.6,GOLD*.35*w)]);motes(cam,t,.8*u)
    a=win(t,TIT+.35,B1-.3,.9,.7);text('The Glueball',960,962,128,'cb',(1,.965,.90),a,'m')
    return 1-ss(B1-.4,B1,t)

# ---------------------------------------------------------------- B light ignores light, glue grabs glue
BEAM=Pass("""uniform vec3 cp;uniform mat3 cr;uniform float cf,g,t;uniform vec3 a[2],d[2],c[2];
float h(vec3 p){return fract(sin(dot(p,vec3(12.98,78.23,37.7)))*43758.5);}float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float r=0.;for(int k=0;k<8;k++){vec3 e=vec3(k&1,(k>>1)&1,k>>2);vec3 w=mix(1.-f,f,e);r+=w.x*w.y*w.z*h(i+e);}return r;}
void main(){vec2 q=(uv-.5)*vec2(1920,1080);vec3 D=normalize(cr[0]*q.x+cr[1]*q.y+cr[2]*cf);vec3 S=vec3(0);
 for(int i=0;i<2;i++){vec3 w=cp-a[i];float b=dot(D,d[i]),e=dot(D,w),f=dot(d[i],w),den=max(1.-b*b,1e-3);float s=(b*f-e)/den,u=(f-b*e)/den;if(s<0.)continue;vec3 p=cp+D*s,l=a[i]+d[i]*u;float r=.115+.007*max(u,0.);float x=length(p-l)/r;
  float fog=.75+.5*vn(l*1.6+vec3(t*.12,t*.05,0));float pk=0.;for(int k=0;k<4;k++){float z=mod(t*2.6+float(k)*3.2+float(i)*1.6,12.8);pk+=exp(-pow((u-z)/.20,2.));}
  float I=(exp(-x*x)*.55+exp(-x*x*.25)*.10)*smoothstep(-.02,.06,u)/sqrt(den)*fog*(.115/r)*(1.+1.1*pk)*1.5;S+=c[i]*I;}
 o=vec4(S*g,0);}""")
WARM=np.array([1.,.86,.62]);COOL=np.array([.42,.68,1.])
def beams(t,cam,g=1.,on=1.,y=.75):
    a=np.array([[-3.1,y,1.9],[3.1,y,1.9]]);d=np.array([[0,y,0.],[0,y,0.]])-a;d/=np.linalg.norm(d,axis=1,keepdims=True);c=np.array([WARM,COOL])
    sc=Scene(cam,tm=t,kg=.9*g)
    for i in(0,1):
        for r0,r1,rr in((-1.5,-.35,.19),(-.42,-.02,.27)): sc.rod(a[i]+d[i]*r0,a[i]+d[i]*r1,rr,(.34,.35,.38),mt=.8,ro=.35)
        sc.rod(a[i]-d[i]*.02,a[i]+d[i]*.005,.23,(.3,.3,.3),em=c[i]*3.*on)
    sc.draw(dict(pool=(0,0,4.),refl=.4,col=(.018,.016,.016)))
    for n,v in(('a',a),('d',d),('c',c)): BEAM.p[n].write(v.astype('f4').tobytes())
    fb.use();add();BEAM(fb,cp=cam.pos,cr=cam.R.T,cf=float(cam.f),g=float(g*on),t=float(t%200));return a,d
def light(t):
    cam=orbit((0,.35,.35),8.4-.8*ss(B1,B2,t),-8+1.4*(t-B1),36-4*ss(B1,B2,t),34);g=ss(B1,B1+.8,t);on=ss(q0('b1')+.7,q0('b1')+1.5,t)*(1-ss(q0('b1',4)+.9,q0('b1',4)+1.7,t));beams(t,cam,g,on);motes(cam,t,.6*g)
    cap('Light carries the electric and magnetic forces',t,q0('b1',1)+.3,q1('b1',1)+.3,960,(.9,.94,1.),34);cap('Each beam comes out just as it went in',t,q0('b1',3)-.2,q1('b1',4)+.2,960,(.9,.94,1.),34);return min(g,1-ss(B2-.35,B2,t))
B2=q0('b2')-.45;B3=q0('b3')-.45;C1=q0('c1')-.6
_n=np.random.default_rng(8);NU=[np.zeros(3)]
while len(NU)<14:
    p=_n.normal(size=3);p*=1.9*_n.uniform(.98,1.35)/np.linalg.norm(p)*(1.0 if len(NU)<12 else 1.45)
    if min(np.linalg.norm(p-k) for k in NU)>1.62: NU.append(p)
def quarks3(t,r=.42,cen=(0,0,0)): return [np.array(cen)+r*np.array([np.cos(a+t*.5),np.sin(a+t*.5)*np.cos(.4),np.sin(a+t*.5)*np.sin(.4)+.1*np.sin(t*1.1+i)]) for i,a in enumerate((.5,.5+2.094,.5+4.189))]
def ybond(Q,t,m=3,amp=.045):
    c=np.mean(Q,0);L=[];s=np.linspace(0,1,60)[:,None]
    for i,p in enumerate(Q):
        for j in range(m):
            e=np.sin(np.pi*s)*amp;a=2*np.pi*j/m;L.append(c*(1-s)+p*s+e*np.concatenate([np.cos(9*s+a+t*3+i),np.sin(9*s+a+t*3+i),np.cos(7*s+a-t*2.4)],-1))
    return np.array(L)
def proton(sc,p,R,t,g=1.,shell=1.,al=.07):
    Q=quarks3(t,.46*R,p)
    if g>.01:
        for k,c in zip(Q,(QR,QG,QB)): sc.ball(k,.17*R,np.array(c)*g,em=np.array(c)*.35*g,ro=.15,rim=.6*g)
        sc.tube(ybond(Q,t,amp=.05*R),.013*R,GOLD,HOT,ns=6,flow=1.2*g)
    if shell>.01: sc.ball(p,.95*R,np.array([.9,.62,.42])*shell,al=al*shell,ro=.12,rim=.5)
def quark(t):
    z=ss(B2,q0('b2',1)+.6,t);d=np.exp(np.log(30)*(1-z)+np.log(4.4)*z);ta=q0('b2',2)-.3;w=ss(ta,ta+1.6,t);cam=orbit((0,0,0),d-.6*w,(10+3*(t-B2))*(1-w),8*(1-w),34);g=ss(B2,B2+.5,t)
    sc=Scene(cam,tm=t,kg=.8*(1-w));op=ss(q0('b2',1)-.6,q0('b2',1)+.8,t);gl=[((0,0,0),13,np.array([.05,.13,.30])*.36*(1-ss(.2,.75,z)))]
    for i,p in enumerate(NU):
        al=1-ss(q0('b2',1)-1.0,q0('b2',1)+.4,t) if i else 1-.93*op
        if al>.01 and (i or w<1): sc.ball(p,.95,(np.array([.62,.16,.08]) if i%2==0 else np.array([.30,.32,.38])),em=GOLD*.10,al=min(al*(1-w if i==0 else 1),.999) if al<1 or w>0 else 1.,ro=.25,rim=.35)
    if op>0 and w<1: proton(sc,np.zeros(3),1.,t,op*(1-w),0)
    if op*(1-w)>.02: gl.append(((0,0,0),.9,GOLD*.14*op*(1-w)))
    if w>0: # two bundles of glue on their own: they pull together
        pl=ss(q0('b2',4)-.2,q1('b2',4)+.35,t);s=np.linspace(-1,1,NP)[None];L=[];sep=1.0-.86*pl**1.3
        for sg in(-1,1):
            j=np.arange(4)[:,None]*1.57;L.append(np.stack([s*5.2+0*j,sg*(sep*(1-.45*(1-s**2)*pl)*1.+.0)+.10*np.cos(7*s+j+t*2.2*sg)*(1+.8*pl)+.12*np.sin(3*s+t),.10*np.sin(7*s+j+t*2.2*sg)*(1+.8*pl)],-1))
        C=np.concatenate(L);
        gluetube(sc,C*np.array([1,.75,1]),w*1.1,.022,1.);gl.append(((0,0,0),1.3,GOLD*.12*w*(.4+pl)))
        if pl>.02:
            xs=np.linspace(-1.5,1.5,9);u=np.linspace(0,1,40)[None,:,None];A=np.stack([xs,0*xs+sep*.55*.75,0*xs],-1)[:,None];Bb=A*np.array([1,-1,1]);k=np.concatenate([.10*np.sin(9*u+xs[:,None,None]*4+t*4),0*u+0*xs[:,None,None],.10*np.cos(8*u-xs[:,None,None]*3-t*3)],-1)*np.sin(np.pi*u);sc.tube(A*(1-u)+Bb*u+k,.010,GOLD,HOT,ns=6,flow=1.6*float(pl))
    sc.draw(glows=gl);a=op*(1-w)*win(t,q0('b2',1)+1.2,ta+.5)
    if a>.01:
        Q=quarks3(t,.46);X=[cam(p)[0] for p in Q];i=int(np.argmin([x[0]*.3+x[1] for x in X]));xy=X[1];k=np.array([1560.,330.]);line(np.array([k+[-90,0],xy+[34,-8]]),np.array([.5,.55,.6])*a,1.2);text('quark',k[0]-74,k[1]+12,38,'im',tW,a,'l')
        xy,_=cam(Q[2]*.55);k=np.array([330.,760.]);line(np.array([k+[150,-10],xy]),np.array([.7,.5,.25])*a,1.2);text('gluons',k[0]+134,k[1],38,'im',tA,a,'r')
    cap('Atom, then its nucleus, then one proton. Not to scale.',t,B2+.6,q0('b2',1)+.4,1000)
    b=win(t,ta+1.4,B3-.2);text('gluons',300,300,36,'im',tA,b,'m');text('gluons',300,820,36,'im',tA,b*(1-ss(q0('b2',4),q0('b2',4)+.5,t)),'m')
    return min(g,1-ss(B3-.35,B3,t))
def tang(t,t0,g1,g3,e3,full=True):
    """strands from both sides, on the paths the beams took: g1 grab, g3 start closing, e3 closed"""
    x=4.6*(1-ss(t0-.8,g1+.2,t)**.8)+.15*(1-ss(g1,g3,t));w=.42*ss(g1-.15,g3,t)+.58*ss(g3,e3,t);C=tangle(t,x,w,1.);return C@rot((.1,1,.05),t*.18).T if 0 else C,w
def grab(t):
    g1,g3,e3=q0('b3',1),q0('b3',3),q1('b3',3);cam=orbit((0,.95+.40*ss(g3,e3,t),0),7.0-.9*ss(g1,e3,t)-.3*ss(e3,C1,t),-8+2.2*(t-B3),12-4*ss(g1,e3,t),34);C,w=tang(t,B3,g1,g3,e3);g=ss(B3,B3+.6,t)
    sc=Scene(cam,tm=t,kg=.5*g);C=C@rot((.1,1,.05),max(t-g3,0)*.16).T+[0,1.15,0];gluetube(sc,C,g*1.05,.021,1-ss(.5,.95,w));sc.draw(dict(pool=(0,0,3.5),refl=.5,col=(.05,.032,.02)),glows=[((0,1.15,0),2.2,GOLD*.13*w),((0,1.15,0),.6,GOLD*.35*w)]);motes(cam,t,.8*g)
    cap('A drawing: nobody has seen its shape',t,q0('b3',4)-.4,C1-.2,1000)
    text('Glueball',960,128,84,'cb',(1,.965,.90),win(t,q0('b4')+.35,C1-.2,.5,.5),'m');return min(g,1-ss(C1-.35,C1,t))
# ---------------------------------------------------------------- C the weight
mesh('base',*lathe([(0,.16),(.10,.16),(.55,.10),(.92,.07),(.95,.0),(0,0)]));mesh('dish',*lathe([(0,-.12),(.35,-.10),(.62,-.03),(.70,.03),(.72,.03),(.64,-.05),(.36,-.13),(0,-.15)]))
BR=(.86,.56,.20);BH,BL2=3.35,1.95
def balance(sc,th,g=1.):
    o=np.array([0,BH,0]);u=np.array([np.cos(th),-np.sin(th),0]);col=np.array(BR)*g;kw=dict(mt=1.,ro=.22)
    sc.add('base',M4((0,0,0),(1,1,1)),col,**kw);sc.rod((0,.1,0),(0,BH+.25,0),.055,col,**kw);sc.ball((0,BH+.30,0),.10,col,**kw);sc.rod(o-u*BL2,o+u*BL2,.045,col,**kw);sc.rod(o+[0,0,-.12],o+[0,0,.12],.09,col,**kw);P=[]
    v=np.array([np.sin(th),np.cos(th),0]);sc.rod(o,o-v*.75,.016,col,**kw)
    for s in(-1,1):
        e=o+u*BL2*s;c=e-[0,1.95,0];sc.ball(e,.075,col,**kw);sc.add('dish',M4(c),col,mt=1.,ro=.30)
        for a in(.5,2.6,4.7): sc.rod(e,c+[.70*np.cos(a),.03,.70*np.sin(a)],.008,col,mt=1.,ro=.3)
        P.append(c)
    return P  # left, right
BF=dict(col=(.034,.028,.026),pool=(0,0,4.5),refl=.45,ao=[(0,0,1.25,1.25)])
C2=q0('c2')-.4;C3=q0('c3')-.4;C4=q0('c4')-.35;C5=q0('c5')-.45;D1=q0('d1')-.45
def smallstrand(t,p,w,R=.5): # one wavy strand closing up into a ball
    s=np.linspace(-1,1,NP);j=np.arange(3)[:,None]*2.09;A=np.stack([s*.62+0*j,.05*np.cos(9*s+j+t*3)+.05,.05*np.sin(9*s+j+t*3)],-1);A=np.repeat(A,NL//3,0);B=loops(t*.8,R)@rot((.1,1,.05),t*.18).T+[0,R*.98,0];u=np.clip(w*1.4-.4*np.linspace(0,1,NL)[:,None,None],0,1);u=u*u*(3-2*u);return (A+[0,.10,0])*(1-u)+B*u+p
def weigh(t):
    c0=q0('c1',1);z=ss(c0-.7,c0+1.1,t);one=C2+.5;gh=1-ss(C2-.3,C2+.5,t);w=ss(q0('c2',1)+.2,q0('c2',1)+2.0,t);th=.0-.20*ss(q0('c2',1)+1.3,q0('c2',1)+3.0,t)*1.+.02*np.exp(-max(t-q0('c2',1)-3.0,0)*1.2)*np.sin(max(t-q0('c2',1)-3.0,0)*4)*(t>q0('c2',1)+3.0);th=th
    cam=Cam(np.array([-1.95+.6*np.sin((t-C1)*.06),2.45,4.2])*(1-z)+np.array([.9*np.sin((t-C1)*.05)+.2,2.75,8.6])*z,np.array([-1.95,2.0,0])*(1-z)+np.array([0,1.45,0])*z,34);g=ss(C1,C1+.6,t);cl=ss(q0('c2')-.2,q0('c2')+1.5,t)*(1-ss(q0('c2',2)-.3,q0('c2',2)+.8,t));tg=np.array([-1.0,1.65,0]);cam=Cam(cam.pos*(1-.38*cl)+tg*.38*cl,(np.array([-1.95,2.0,0])*(1-z)+np.array([0,1.45,0])*z)*(1-.7*cl)+tg*.7*cl,34)
    sc=Scene(cam,tm=t,kg=(.5+1.0*z)*g);L,R=balance(sc,th);gl=[]
    if gh>.01: C=loops(t*.8,.5)@rot((.1,1,.05),t*.18).T+L+[0,.50,0];gluetube(sc,C,.62*gh*g,.0105);gl.append((L+[0,.5,0],.8,GOLD*.12*gh*g))
    b=ss(C2+.3,C2+1.1,t)
    if b>0: gluetube(sc,smallstrand(t,L-[0,.02,0],w),1.1*b,.0105,1-w);gl+=[(L+[0,.45,0],1.0,GOLD*.16*w),(L+[0,.45,0],.3,GOLD*.3*w)]
    sc.draw(BF,glows=gl);motes(cam,t,.6*g);xy,_=cam(L+[0,1.25,0])
    text('1970s',1230,470,150,'cb',(1,.965,.90),win(t,q0('c1')+1.6,c0-.35,.6,.4),'l');text('a prediction on paper',1238,560,38,'i',tG,win(t,q0('c1')+1.6,c0-.35,.6,.4),'l')
    text('?',xy[0],xy[1]-10,120,'cb',(1,.965,.90),win(t,c0+.9,C2-.1),'m')
    text('one gluon: weighs nothing',1262,250,44,'im',tA,win(t,q0('c2')+.5,q0('c2',1)),'l');text('trapped energy: has weight',1262,250,44,'im',tA,win(t,q0('c2',1)+1.9,q0('c2',2)-.1),'l')
    a=win(t,q0('c2',2)+.3,C3-.1);text('E = mc²',960,985,96,'c',(1,.965,.90),a,'m');return min(g,1-ss(C3-.35,C3,t))
# lattice
_L=np.fromfile('../data/field.bin','f4').reshape(24,24,24,24,2)[...,0]; # t,z,y,x : energy density
def up2(a): # exact Fourier interpolation on the periodic block, 24 -> 48
    k=np.fft.rfftn(a);n=a.shape[0];K=np.zeros((2*n,2*n,n+1),complex);h=n//2;i=np.r_[0:h,-h+1:0];j=np.r_[0:h];K[np.ix_(i,i,j)]=k[np.ix_(i,i,j)];return np.fft.irfftn(K,(2*n,)*3)*8
LV=np.stack([up2(a) for a in _L]).astype('f4');_lo,_hi=np.percentile(LV,[55,99.7]);LV=np.clip((LV-_lo)/(_hi-_lo),0,1.6)
VT=ctx.texture3d((48,)*3,1,dtype='f4');VT.filter=(moderngl.LINEAR,)*2;VT.repeat_x=VT.repeat_y=VT.repeat_z=True;HV=tex(W//2,H//2);hv=ctx.framebuffer([HV])
VOL=Pass("""uniform sampler3D v;uniform vec3 cp;uniform mat3 cr;uniform float cf,g,fillv,rp,ra;uniform mat3 rt;
void main(){vec2 q=(uv-.5)*vec2(1920,1080);vec3 D=normalize(cr[0]*q.x+cr[1]*q.y+cr[2]*cf);vec3 O=cp;O=O*rt;D=D*rt;vec3 i=1./D,a=(-1.-O)*i,b=(1.-O)*i;vec3 l=min(a,b),h=max(a,b);float n=max(max(max(l.x,l.y),l.z),0.),f=min(min(h.x,h.y),h.z);if(f<=n){o=vec4(0);return;}
 const int N=72;float ds=(f-n)/float(N);float j=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))));vec3 S=vec3(0);float T=1.;
 for(int k=0;k<N;k++){vec3 p=O+D*(n+ds*(float(k)+j));float r=length(p);float e=texture(v,p*.5+.5).r;float gate=smoothstep(fillv,fillv-.25,(p.y+1.)*.5+.1*sin(p.x*3.+p.z*4.));e*=gate;float d=e*e;
  float rr=exp(-pow((r-rp)/.16,2.))*ra;vec3 c=mix(vec3(.55,.10,.012),vec3(1.,.52,.12),clamp(e,0.,1.));c=mix(c,vec3(1.,.85,.55),smoothstep(.9,1.5,e));S+=T*ds*(d*c*2.4*(1.-.45*min(ra,1.))+rr*(.35+1.6*e)*vec3(.55,.8,1.)*2.2);T*=exp(-ds*d*1.3);}
 o=vec4(S*g,1.-T);}""")
def lattice(cam,t,g=1.,fillv=2.,R=np.eye(3),rp=0.,ra=0.):
    s=(t*2.2)%24;i=int(s);u=s-i;u=u*u*(3-2*u);VT.write((LV[i]*(1-u)+LV[(i+1)%24]*u).astype('f4').tobytes());ctx.disable(moderngl.BLEND);VOL(hv,v=VT,cp=cam.pos,cr=cam.R.T,cf=float(cam.f),g=float(g),fillv=float(fillv),rt=np.asarray(R),rp=float(rp),ra=float(ra));fb.use();add();BLT(fb,s=HV,g=1.)
def cage(cam,g,R=np.eye(3),grid_=0.):
    P=lambda a: cam(np.asarray(a,float)@np.asarray(R).T)[0]
    for a in range(3):
        for s in(-1,1):
            for u in(-1,1):
                p=np.zeros((2,3));p[:,a]=(-1,1);p[:,(a+1)%3]=s;p[:,(a+2)%3]=u;line(P(p),np.array([.55,.65,.8])*g*.8,1.3)
    if grid_>0:
        k=np.linspace(-1,1,25)[1:-1]
        for a in range(3):
            # only the three far faces
            c=np.zeros(3);c[a]=1;c=c@np.asarray(R).T;sg=1 if (c@(cam.pos))<0 else -1
            for b in((a+1)%3,(a+2)%3):
                o=3-a-b;p=np.zeros((23,2,3));p[...,a]=sg;p[...,o]=k[:,None];p[:,0,b]=-1;p[:,1,b]=1;line(P(p),np.array([.35,.45,.62])*g*.22*grid_,.9)
HBC=6.582119569e-22;MPR=938.27208943
def chunk(t):
    side=ss(C4-.2,C4+1.0,t);yaw=20+5.5*(t-C3);cam=orbit((0,-.12,0),6.3+.3*side,yaw,17,34);cam.sh=0;g=ss(C3,C3+.6,t);gr=ss(q0('c3')+1.6,q0('c3')+3.2,t);fi=1.35*ss(q0('c3')+3.6,q1('c3')+.2,t);p1,p2=q0('c4')+1.0,q0('c4',1)-.15;T0=2.1
    def pul(t0,m): x=(t-t0)/T0;return (0.,0.) if x<0 or x>1.2 else (.12+.75*min(x*1.6,1.3),1.25*np.exp(-x*XT*1e-24/(HBC/(m*MPR)))*ss(0,.05,x))
    XT=1.4;rp,ra=pul(p1,2.5)
    if t>p2: rp,ra=pul(p2,1.)
    # slide the picture left by shifting the lens
    ox=int(-400*side);VPX=ox
    old=Cam.__call__
    lattice(cam,t,1.15*g,fi,rp=rp,ra=ra);cage(cam,g,grid_=gr*(1-.6*ss(q0('c3')+4,q1('c3'),t)))
    if side>0:
        cam2=cam;ctx.copy_framebuffer(mf,fb);fb.clear(0,0,0,0);SH(fb,s=MT,dx=float(ox/1920));fb.use();add()
        x0,x1,y0,y1=1080,1780,800,300;a=side;line(np.array([[x0,y1-20],[x0,y0],[x1+20,y0]]),np.array([.55,.6,.68])*a,1.6);text('size of the ripple',x0,y1-48,28,'im',tW,a,'l');text('time',x1+20,y0+44,28,'im',tW,a,'r')
        s=np.linspace(0,1,200)
        for p,m,col,tc,lb,lx in((p1,2.5,GOLD*1.3,tA,'dies fast: heavy',.52),(p2,1.,np.array([.35,.65,1.])*1.1,tB,'dies slowly: light',.30)):
            u=np.clip((t-p)/T0,0,1)
            if u>0:
                y=np.exp(-s*XT*1e-24/(HBC/(m*MPR)));k=s<=u;xy=np.stack([x0+s*(x1-x0),y0+(y1-y0)*y],-1)[k]
                if len(xy)>2: line(xy,col*a,3.);dots(xy[-1:],16,[col*2*a*(u<1)])
                yl=np.exp(-lx*XT*1e-24/(HBC/(m*MPR)));text(lb,x0+lx*(x1-x0)+18,y0+(y1-y0)*yl-14,30,'im',tc,ss(lx,lx+.2,u)*a,'l')
        cap('Curves calculated for 2.5 protons and for 1 proton',t,p1,C5-.1)
    cap('Energy of the gluon field in empty space, calculated for this film. Block: about 1.3 protons wide.',t,q0('c3')+4.2,q1('c3',1)+.35);return min(g,1-ss(C5-.35,C5,t))
SH=Pass('uniform sampler2D s;uniform float dx;void main(){vec2 q=uv-vec2(dx,0);o=q.x>1.||q.x<0.?vec4(0):texture(s,q);}')
def protonball(sc,p,t,g=1.,R=.40): proton(sc,np.array(p,float),R,t*.8+p[0]*3,g,g,.10)
def weigh2(t):
    g=ss(C5,C5+.6,t);t3=q0('c5')+3.3;dn=ss(t3-.55,t3,t);k=max(t-t3,0);th=-.16+(.16+.055)*ss(t3-.05,t3+1.1,t)+.03*np.exp(-k*1.3)*np.sin(k*5.)*(k>0)
    cam=Cam((-.5+.9*np.sin((t-C5)*.06),2.8,8.4-.05*(t-C5)),(0,1.38,0),34);sc=Scene(cam,tm=t,kg=1.5*g);L,R=balance(sc,th);gluetube(sc,loops(t*.8,.55)@rot((.1,1,.05),t*.18).T+L+[0,.52,0],1.1*g,.0115)
    for i,o in enumerate(((-.36,.38,.12),(.38,.38,.10),(.01,1.0,.02))):
        f=(1-dn)*4.2 if i==2 else 0
        if i<2 or dn>0: protonball(sc,R+np.array(o)+[0,f,0],t,g)
    sc.draw(BF,glows=[(L+[0,.5,0],1.1,GOLD*.16*g),(L+[0,.5,0],.35,GOLD*.3*g)]);motes(cam,t,.6*g)
    xy,_=cam(L+[0,1.25,0]);text('glueball',xy[0],xy[1],34,'im',tA,g*win(t,C5+.5,D1),'m');xy,_=cam(R+[0,1.62,0]);text('3 protons' if t>t3 else '2 protons',xy[0],xy[1],34,'im',tW,g*(1-win(t,t3-.7,t3+.35,.3,.3)),'m')
    a=win(t,q0('c5')+2.2,D1-.1);x0,x1=520,1400;X=lambda p:x0+(p-2)/(1.4)*(x1-x0);y=930;line(np.array([[x0,y],[x1,y]]),np.array([.5,.55,.62])*a,1.4)
    for p in(2,2.5,3): line(np.array([[X(p),y-9],[X(p),y+9]]),np.array([.6,.65,.72])*a,1.4);text(f'{p:g} protons',X(p),y+44,26,'im',tW,a,'m')
    r=a*ss(q0('c5')+2.4,q0('c5')+3.6,t);xx=X(2300/MPR)+(X(3000/MPR)-X(2300/MPR))*ss(q0('c5')+2.4,q0('c5')+3.8,t);line(np.array([[X(2300/MPR),y],[xx,y]]),GOLD*1.6*r,7.)
    text('Published calculations for this kind of glueball: 2.3 to 3.0 GeV. One proton: 0.94 GeV.',960,1036,29,'i',(.76,.80,.86),a,'m');return min(g,1-ss(D1-.35,D1,t))

# ---------------------------------------------------------------- D Beijing
D2=q0('d2')-.45;D3=q0('d3')-.45;E1=q0('e1')-.5
RR=5.0
def collider(t):
    a,b=q0('d1',1),q0('d1',2);hit=q0('d1',1)+3.9;z=ss(hit-1.6,hit+.1,t);die=b+2.25;g=ss(D1,D1+.6,t)
    if t<hit:
        yaw=-30+4*(t-D1);cam=orbit((0,-.6*(1-z),RR*1.0*z),13.5-10.5*z,yaw*(1-z)+0*z,24-10*z,34);sc=Scene(cam,tm=t,kg=.9*g);an=np.linspace(0,2*np.pi,181)
        for r_,h,c in((RR,.30,ICE),(RR-.42,.30,np.array([1.,.16,.10]))):
            sc.tube(np.stack([r_*np.sin(an),h+0*an,r_*np.cos(an)],-1)[None],.045,(.5,.55,.62),mt=.9,ro=.3,ns=8)
        for k in range(36):
            q_=k/36*2*np.pi
            if min(q_,2*np.pi-q_)<.26: continue
            for r_ in(RR,RR-.42): p=np.array([r_*np.sin(q_),.30,r_*np.cos(q_)]);sc.add('rod',M4(p,(.15,.42,.15),rot((0,1,0),q_)@rot((0,0,1),np.pi/2)),(.10,.30,.55) if k%2 else (.65,.28,.08),ro=.35)
        # detector: a drum around the crossing point
        x0=np.array([0,.30,RR-.21]);sc.add('rod',M4(x0,(.62,.95,.62),rot((0,0,1),np.pi/2)),(.62,.66,.72),mt=.6,ro=.35,al=float(np.clip(1-z*1.3,0,1)) if z>0 else 1.)
        sp=3.2;gl=[]
        for sgn,r_,c in((1,RR,ICE*2),(-1,RR-.42,np.array([1.,.16,.10])*2)):
            ph=(t-hit)*sp
            for m in range(4):
                q_=sgn*ph+m*np.pi/2;p=np.array([r_*np.sin(q_),.30,r_*np.cos(q_)]);k=.21*np.exp(-(((q_+np.pi)%(2*np.pi)-np.pi)/.10)**2);p[2]+=-k if r_==RR else k;s=np.linspace(0,-.5*sgn,24);T=np.stack([r_*np.sin(q_+s),.30+.075+0*s,r_*np.cos(q_+s)],-1);sc.tube(T[None],.03*np.linspace(1,.05,24),c*.5,em=c*.9,ns=6);sc.ball(p+[0,.075,0],.07,c*.5,em=c*2.);gl.append((p,.5,c*.35*g))
        fl=ss(hit-.12,hit,t);gl.append((x0,3.*fl+.01,np.array([1.,.9,.8])*2.5*fl))
        sc.draw(dict(pool=(0,0,8.),refl=.4,col=(.04,.042,.05)),glows=gl)
        w=win(t,a+.2,hit-1.3);text('Beijing Electron Positron Collider',960,130,56,'c',(1,.965,.90),w,'m');text('electrons',560,960,34,'im',tB,w,'r');text('and their opposites, positrons',600,960,34,'im',(1.,.62,.55),w,'l');cap('Ring about 240 meters around. Drawing, not to scale.',t,a+.2,hit-1.3,1030);return g
    cam=orbit((0,0,0),6.2,8+3*(t-hit),10,34);u=ss(die,die+.12,t);sc=Scene(cam,tm=t,kg=.6);gl=[];fl=np.exp(-(t-hit)*5.);k=max(t-die,0);w=ss(die+.05,die+1.6,t);out=ss(q1('d1',3)-.35,q1('d1',3)+.5,t)
    if t<die+.15:
        s=1-u;an=t*3.4;P=[.62*np.array([np.cos(an),.25*np.sin(an),np.sin(an)])*sg for sg in(1,-1)]
        for p,c in zip(P,((.05,.55,.60),(.60,.10,.45))): sc.ball(p,.26*s+.001,c,em=np.array(c)*.25,ro=.12,rim=.8)
        x=np.linspace(0,1,70)[:,None];L=[P[0]*(1-x)+P[1]*x+.11*np.sin(np.pi*x)*np.concatenate([np.cos(11*x+j+t*3),np.sin(11*x+j+t*3),np.cos(9*x+j-t*2)],-1) for j in np.arange(5)*1.257];sc.tube(np.array(L),.014,GOLD,HOT,flow=1.2*float(s));gl.append(((0,0,0),1.2,GOLD*.14*s))
    if k>0: # one photon out, the rest is glue
        C=loops(t*1.2,.25+.80*w)*(1+1.6*out)@rot((.1,1,.05),t*.3).T;gluetube(sc,C,1.25*(1-out),.020);gl+=[((0,0,0),2.2,GOLD*.15*(1-out)),((0,0,0),.7,GOLD*.35*(1-out))]
        fl2=np.exp(-k*5.);gl.append(((0,0,0),1.7,COOL*1.0*fl2))
    fw=ss(0,1,1-fl);sc.draw(glows=gl+[((0,0,0),6*1.,np.array([1.,.9,.8])*2.2*fl)]);motes(cam,t,.5,cen=(0,0,0))
    if 0<k<2.2: # wave packet flying off
        d=np.array([.93,.36]);n=np.array([-d[1],d[0]]);s=np.linspace(-150,150,240);c0=np.array([960,540])+np.array([d[0],-d[1]])*(k*900+60);e=np.exp(-(s/62)**2);d2=np.array([d[0],-d[1]]);n2=np.array([d[1],d[0]]);xy=c0+s[:,None]*d2+(26*e*np.sin(s*.16))[:,None]*n2;line(xy,(COOL*2.2)*e[:,None],3.5);dots([c0],110,[COOL*.35])
    text('J/ψ',960,220,84,'i',(1,.965,.90),win(t,hit+.9,die+.1,.5,.3),'m');text('a heavy quark and its opposite, held by glue',960,915,36,'im',tW,win(t,hit+1.1,die+.1,.5,.3),'m')
    text('one flash of light',1560,300,38,'im',tB,win(t,die+.35,die+2.6,.4,.6),'m');text('and pure glue',960,960,44,'im',tA,win(t,b+3.6,D2-.1),'m');return min(1.,1-ss(D2-.35,D2,t))
EV=json.load(open('../data/events.json'))
EV.sort(key=lambda e:abs(e['m']-2.359));EVM=EV[0]
def prep(e):
    """pieces of X: name, energy as seen riding along with X, and the path each piece takes in the detector's 1 tesla field"""
    P=[(k,q_,np.array(p),np.array(d)) for k,q_,p,d in e['T']];X=sum(p for k,q_,p,d in P[:-1]);M=np.sqrt(X[0]**2-X[1:]@X[1:]);O=[]
    for k,q_,p,d in P:
        en=(p@(X*[1,-1,-1,-1]))/M;phi=np.arctan2(p[2],p[1]);pt=np.hypot(p[1],p[2]);s=np.linspace(0,1.3,160)
        if q_: Rm=pt/(.29979*1.0);an=phi-q_*s/Rm;x=d[0]+Rm/q_*(-np.sin(an)+np.sin(phi));y=d[1]+Rm/q_*(np.cos(an)-np.cos(phi))
        else: x=d[0]+s*np.cos(phi);y=d[1]+s*np.sin(phi)
        r=np.hypot(x,y);lim=.94 if q_==0 else .94;n=int(np.argmax(r>lim)) or 160;O.append(dict(k=k,q=q_,e=en,xy=np.stack([x,y],-1)[:n],kink=np.hypot(*d[:2])>.004 and d))
    return M,O
PE=[prep(e) for e in EV[:5]]
_g=[np.linspace(0,2*np.pi,241)]
def detector(cx,cy,S_,g,t):
    an=_g[0];ci=lambda r,c,w=1.2: line(np.stack([cx+S_*r*np.cos(an),cy+S_*r*np.sin(an)],-1),np.array(c)*g,w)
    for r in np.linspace(.12,.79,12): ci(r,(.05,.075,.115),1.)
    ci(.063,(.30,.38,.5));ci(.81,(.30,.38,.5));ci(.93,(.32,.40,.52));ci(1.21,(.32,.40,.52))
    for k in range(60):
        a=k/60*2*np.pi;c,s=np.cos(a),np.sin(a);line(np.array([[cx+S_*.94*c,cy+S_*.94*s],[cx+S_*1.2*c,cy+S_*1.2*s]]),np.array([.10,.14,.2])*g,1.)
def cell(cx,cy,S_,p,e,g,col):
    a=np.arctan2(-p[1],p[0]);k=np.round(a/(2*np.pi)*60-.5)
    for j in(-1,0,1):
        u=np.linspace((k+j)/60,(k+j+1)/60,8)*2*np.pi;w=(1. if j==0 else .35)*g;f=lambda r:np.stack([cx+S_*r*np.cos(u),cy+S_*r*np.sin(u)],-1);fill(f(.945),f(.945+.25*min(.35+e*.7,1)*(1 if j==0 else .5)),np.array(col)*w*.9,0.)
PCOL=[np.array(c) for c in((1.,.42,.12),(1.,.65,.15),(.95,.22,.25),(1.,.35,.45),(.55,.85,.30),(.25,.8,.55),(.35,.65,1.),(.55,.5,1.))]
def events(t):
    g=ss(D2,D2+.5,t);s1=q0('d2',1);s4=q0('d2',4);cx,cy,S_=700.,520.,365.;detector(cx,cy,S_,g,t)
    if t<s1+.6: # quick ones
        dt=.62;i=int((t-D2-.3)/dt);u=(t-D2-.3)/dt-i;M,O=PE[1+max(i,0)%4];h=np.clip(1.6-u*1.7,0,1)*g*(t>D2+.3)*(1-ss(s1+.2,s1+.6,t));pr=np.clip(u*4,0,1)
    else: M,O=PE[0];t1=s1+2.6;pr=np.clip((t-t1)/1.0,0,1);h=g
    n=int(10087e6*ss(D2+.1,q1('d2')+.3,t));text(f'{n:,}',1230,250,84,'im',(1,.965,.90),win(t,D2+.2,s4-.3,.3,.5),'l');text('J/ψ particles made and recorded',1234,306,32,'i',(.76,.80,.86),win(t,D2+.2,s4-.3,.3,.5),'l')
    if t>s1+.5: # X itself: here and gone
        t1=s1+2.6;b=ss(s1+.6,s1+1.1,t)*(1-ss(t1-.15,t1+.25,t));C=loops(t*1.4,1.)@rot((.1,1,.05),t*.5).T;xy=np.stack([cx+C[...,0]*78,cy-C[...,1]*78],-1)
        for c in xy[:14]: line(c,GOLD*.55*b,1.6)
        blob(cx,cy,70,70,GOLD*.35*b);dots([[cx,cy]],260*ss(t1-.1,t1+.3,t)+1,[HOT*1.5*np.exp(-max(t-t1,0)*4)*(t>t1-.1)])
        text('4 trillionths of a trillionth of a second',1230,430,32,'im',tA,win(t,s1+1.6,q0('d2',3)+.2),'l')
        text('light goes about 0.7 of a proton’s width',1230,480,30,'i',(.76,.80,.86),win(t,s1+2.2,q0('d2',3)+.2),'l')
    j=0;y0=880.;Sx=1500.;SE=255.;tot=0;acc=0.
    for i,o in enumerate(O):
        xy=o['xy'];m=max(int(len(xy)*pr),2);p=np.stack([cx+S_*xy[:m,0],cy-S_*xy[:m,1]],-1);pho=o['q']==0;prm=o['k']=='ph0';c=COOL*1.1 if prm else PCOL[j%8];w=h*(.55 if prm else 1.)
        if pr>0 and h>0:
            if pho:
                for k in range(0,m-6,12): line(p[k:k+7],c*w*.9,1.6)
            else: line(p,c*w*1.25,2.4)
            if pr>=1 and pho: cell(cx,cy,S_,xy[-1],o['e'],w,c)
            elif pr>=1: dots(p[-1:],9,[c*w*2])
        if prm: continue
        if t>s4-.2: # stack the energies
            ts=s4+.15+j*.24;u=ss(ts,ts+.6,t);hh=o['e']*SE
            if u>0:
                src=np.array([cx+S_*xy[-1,0],cy-S_*xy[-1,1]]);yb=y0-acc*SE;dst=np.array([Sx,yb-hh/2]);q_=src*(1-u)+dst*u+[0,-120*np.sin(np.pi*u)];ww=(12+58*u);a=np.array([[q_[0]-ww,q_[1]-hh/2*max(u,.15)],[q_[0]+ww,q_[1]-hh/2*max(u,.15)]]);b=np.array([[q_[0]-ww,q_[1]+hh/2*max(u,.15)-2],[q_[0]+ww,q_[1]+hh/2*max(u,.15)-2]]);fill(a,b,c*.62,.9*0);tot+=o['e']*u
            acc+=o['e']
        j+=1
    if t>s4:
        a=win(t,s4+.1,D3-.05);line(np.array([[Sx-110,y0+3],[Sx+110,y0+3]]),np.array([.6,.65,.72])*a,1.6);text(f'{tot:.2f} GeV',Sx+100,y0-tot*SE+16,42,'im',(1,.965,.90),a,'l');b=win(t,s4+2.75,D3-.05);text(f'= {M*1000/MPR:.1f} protons',Sx+100,y0-tot*SE+66,40,'im',tA,b,'l');cap('Energies as seen riding along with the particle. Simulated breakup.',t,s4+.2,D3-.05)
    else: cap('Simulated breakups, end-on view of the detector',t,D2+.2,s4)
    return min(g,1-ss(D3-.35,D3,t))
HD=json.load(open('../data/bes3_kketa.json'));Hm=np.array(HD['m']);Hn=np.array(HD['n'],float);_k=(Hm>2)&(Hm<3.0);Hm,Hn=Hm[_k],Hn[_k];_z=np.random.default_rng(6);HU=[np.sort(_z.uniform(0,1,int(n))) for n in Hn]
def pile(t):
    x0,x1,y0,yt=250.,1710.,850.,210.;X=lambda m:x0+(np.asarray(m,float)-1.99)/(1.01)*(x1-x0);Y=lambda n:y0-np.asarray(n,float)/130*(y0-yt);g=ss(D3,D3+.6,t);u=np.interp(t,[D3+.5,q1('d3')+.6],[0,1.001]);u=u**1.6
    n=np.array([np.searchsorted(h,u) for h in HU],float);w=(X(Hm[1])-X(Hm[0]))/2-1.2;xg=ss(q0('d3',2)-.1,q0('d3',2)+.5,t);eg=win(t,q0('d3',1)+.2,q1('d3',2)+.2)
    line(np.array([[x0,y0],[x1,y0]]),np.array([.6,.65,.72])*g,1.6)
    for m,k in zip(Hm,n):
        if k<=0: continue
        r=np.exp(-((m-2.359)/.10)**4)*xg;e=(m>2.94)*eg;c=np.array([.10,.22,.42])*(1-r)*(1-e)+GOLD*.95*r+np.array([.35,.62,.95])*e;c=c*(1-.55*xg*(1-r));top=Y(k);xx=np.array([X(m)-w,X(m)+w]);fill(np.stack([xx,[top]*2],-1),np.stack([xx,[y0-1]*2],-1),np.stack([c,c])*g,0.);line(np.array([[X(m)-w,top],[X(m)+w,top]]),c*1.7*g,1.6)
    if 0<u<1: # falling blocks
        r_=np.random.default_rng(int(t*24));k=r_.choice(len(Hm),46,p=Hn/Hn.sum());v=r_.uniform(0,1,46);ys=yt-60+v*(Y(n[k])-yt+50);dots(np.stack([X(Hm[k]),ys],-1),5,np.array([.6,.85,1.3])*.8)
    for p in(2.25,2.5,2.75,3.0): xx=X(p*MPR/1000);line(np.array([[xx,y0],[xx,y0+12]]),np.array([.6,.65,.72])*g,1.6);text(f'{p:g}',xx,y0+50,32,'im',tW,g,'m')
    text('weight, in protons',960,y0+98,32,'im',tW,g,'m');text('number seen',x0-10,yt-40,30,'im',tW,g,'l')
    a=win(t,q0('d3',1)+.3,q1('d3',2)+.1);xx=float(X(2.984));text('already known',xx-14,Y(62)-44,34,'im',tB,a,'r');text('found in 1980',xx-14,Y(62)-6,28,'i',tG,a,'r')
    b=ss(q0('d3',2)+.1,q0('d3',2)+.6,t);xx=float(X(2.36));text('?',xx,Y(120)-22,96,'cb',(1,.965,.90),b*(1-ss(q0('d3',3),q0('d3',3)+.4,t)),'m');c=ss(q0('d3',3)+.4,q0('d3',3)+.9,t);text('X(2370)',xx,Y(120)-34,68,'cb',tA,c,'m')
    d=ss(q0('d3',4)+.2,q0('d3',4)+.8,t);xx=float(X(2.359));line(np.array([[xx,y0],[xx,Y(120)-10]]),HOT*1.6*d,2.);text('2.5 protons',xx+150,Y(120)-34,40,'im',(1,.965,.90),d,'l');text('other, broader particles',X(2.09),Y(100)-16,28,'i',tG,ss(q0('d3',2)+.6,q0('d3',2)+1.2,t),'m')
    cap('Real data: BESIII, published 2024. One way of breaking apart, pieces K K η′.',t,D3+.5,E1-.05,1030);return min(g,1-ss(E1-.35,E1,t))
# ---------------------------------------------------------------- E clues
E2=q0('e2')-.4;E3=q0('e3')-.45;E4=q0('e4')-.5;F1=q0('f1')-.6
def pair(sc,p,R,t,g=1.,cols=((.12,.45,1.),(1.,.45,.12)),k=2.6): # quark and antiquark
    an=t*k;P=[np.array(p)+.42*R*np.array([np.cos(an),.3*np.sin(an),np.sin(an)])*s for s in(1,-1)]
    for q_,c in zip(P,cols): sc.ball(q_,.23*R,np.array(c)*g,em=np.array(c)*.3*g,ro=.12,rim=.7*g)
    x=np.linspace(0,1,60)[:,None];sc.tube(np.array([P[0]*(1-x)+P[1]*x+.09*R*np.sin(np.pi*x)*np.concatenate([np.cos(9*x+j+t*3),np.sin(9*x+j+t*3),np.cos(8*x+j-t*2)],-1) for j in(0,2.1,4.2)]),.013*R,GOLD,HOT,ns=6,flow=1.1*g);return P
def shell(sc,p,R,col=(.75,.80,.9),al=.07,g=1.): sc.ball(p,R,np.array(col)*g,al=al*g,ro=.08,rim=.55)
def isglue(t):
    g=ss(E1,E1+.5,t);cam=orbit((0,1.12,0),7.4-.09*(t-E1),-6+2.5*(t-E1),10,34);sc=Scene(cam,tm=t,kg=.7*g);p=np.array([0,1.15,0]);c=q0('e1',1)-.1;q_=ss(q0('e1',2)-.2,q0('e1',2)+.6,t);fr=ss(c,c+.5,t);gl=fr*(1-q_);shell(sc,p,1.05,(1.,.78,.5),.10+.30*(1-fr))
    if gl>.01: gluetube(sc,loops(t*.9,.78)@rot((.1,1,.05),t*.2).T+p,1.1*gl,.017)
    if q_>.01: pair(sc,p,1.,t,q_)
    sc.draw(dict(pool=(0,0,4),refl=.5,ao=[(0,0,.9,.9)]),glows=[(p,1.6,GOLD*.12*g)]);motes(cam,t,.6*g);text('X(2370)',960,118,80,'cb',(1,.965,.90),g,'m')
    text('glue?',960,975,52,'im',tA,gl,'m');text('or quarks?',960,975,52,'im',tB,q_,'m');return min(g,1-ss(E2-.35,E2,t))
def flashes(t,t0,rate,seed): # flashes at an average rate (per second), never closer than .6 s and with a soft rise, so the screen never flickers fast
    if t<t0 or rate<=0: return 0.
    r_=np.random.default_rng(seed);T=t0+.15+np.cumsum(.6+np.minimum(r_.exponential(1/rate-.6,60),2*(1/rate-.6)));d=t-T[T<=t];return float((np.exp(-d*6)*np.clip(d/.125,0,1)*1.35).sum())
def shine(t):
    g=ss(E2,E2+.5,t);s2=q0('e2',4)-.35;fr=1-win(t,s2-.35,s2+.35,.35,.35)
    if t<s2:
        cam=orbit((0,.8,0),7.4,-4+1.1*(t-E2),10,34);A,B=np.array([-1.7,1.0,0]),np.array([1.7,1.0,0]);f=flashes(t,q0('e2',1)+1.2,1.4,4)*(1-.5*ss(q0('e2',2),q0('e2',2)+.6,t));b=ss(q0('e2',2)-.3,q0('e2',2)+.5,t);sc=Scene(cam,tm=t,kg=.7*g)
        P=pair(sc,A,1.,t,g);shell(sc,A,.98,g=g)
        if b>0: gluetube(sc,loops(t*.9,.72)@rot((.1,1,.05),t*.2).T+B,1.0*b,.016);shell(sc,B,.98,(1.,.8,.55),g=b)
        sc.draw(dict(pool=(0,0,4.5),refl=.5,ao=[(A[0],0,.85,.85),(B[0],0,.85*b+.01,.85*b+.01)] ),glows=[(A,2.2,COOL*.17*f),(A,1.,COOL*1.1*f),(B,1.3,GOLD*.10*b)]);motes(cam,t,.6*g);xy=cam(A)[0];yy=cam(B)[0]
        for s,q_ in zip('+−',P): z=cam(q_)[0];text(s,z[0],z[1]+14,44,'ib',(1,1,1),g,'m')
        text('quarks: electric charge, can shine',xy[0],930,36,'im',tB,win(t,q0('e2',1)+.4,s2),'m');text('gluons: no charge, dark',yy[0],930,36,'im',tA,win(t,q0('e2',2)+.2,s2),'m');text('Clue 1',960,150,70,'cb',(1,.965,.90),win(t,q0('e2')-.1,s2),'m');return min(g,fr)
    cam=orbit((0,.75,0),8.2,-2+.6*(t-s2),11,34);t0=q0('e2',4)+.1;xs=(-2.6,0,2.6);dat=((3.57,'3.6','η(1405)',5),(3.37,'3.4','X(1835)',6),(0.,'under 0.11','X(2370)',11));sc=Scene(cam,tm=t,kg=.7);gl=[];cy=ss(q0('e2',5)-.2,q0('e2',5)+.3,t)
    for (r_,v,nm,sd),x in zip(dat,xs):
        p=np.array([x,.92,0]);f=flashes(t,t0,r_*.33,sd)*(1-.35*cy);gd=nm=='X(2370)';sc.ball(p,.80,(.16,.19,.26) if not gd else (.42,.24,.08),em=COOL*1.3*min(f,1.3),ro=.12,rim=.35);gl+=[(p,1.9,COOL*.13*min(f,1.3))]+([(p,1.8,GOLD*.10*cy)] if gd else []);xy=cam(p)[0];text(nm,xy[0],250,46,'im',tA if gd else tW,1.,'m')
        a=ss(q0('e2',4)+.5,q0('e2',4)+1.,t) if not gd else ss(q0('e2',6)-.1,q0('e2',6)+.3,t);text(v,xy[0],905,62,'ib',tA if gd else tB,a,'m')
    sc.draw(dict(pool=(0,0,5),refl=.5,ao=[(x,0,.8,.8) for x in xs]),glows=gl);motes(cam,t,.6);cap('Shining breakups (light plus a φ particle) per million J/ψ. BESIII, 2025',t,s2+.4,E3-.05);return min(fr,1-ss(E3-.35,E3,t))
FC=((.15,.45,1.),(1.,.30,.12),(.25,.85,.35));FN=('up','down','strange')
def favor(t):
    g=ss(E3,E3+.5,t);s1=q0('e3',1);s2=q0('e3',2)-.3;s3=q0('e3',3)-.45
    if t<s3:
        k=ss(s2-.35,s2+.0,t)*(1-ss(s2,s2+.35,t));glu=t>=s2;cam=orbit((.25,.85,0),9.0,-2+.6*(t-E3),12,34);sc=Scene(cam,tm=t,kg=.75*g);S0=np.array([-2.9,1.25,0]);xb=[1.0,2.35,3.7];n=[0,0,0];r_=np.random.default_rng(2);gl=[]
        for i,x in enumerate(xb): sc.add('dish',M4((x,.19,0),(.85,1.2,.85)),np.array(FC[i])*.55,mt=.4,ro=.3)
        t0=(s2 if glu else s1)+.8;rt=.16;N=0 if t<t0 else int((t-t0)/rt)+1;pr=[1/3]*3 if glu else [.08,.07,.85];sq=[(0,1,2)[j%3] for j in range(60)] if glu else list(r_.choice(3,60,p=pr));sh=np.random.default_rng(9)
        for j in range(min(N,60)):
            i=sq[j];u=min((t-t0-j*rt)/.75,1.);e=np.array([xb[i],.22,0])+np.array([.26*np.cos(n[i]*2.4)*min(n[i]*.35,1.)**.5,.10+.115*(n[i]//5),.26*np.sin(n[i]*2.4)*min(n[i]*.35,1.)**.5]);n[i]+=1
            p=S0*(1-u)+e*u+[0,1.7*u*(1-u)*2,0];sc.ball(p,.105,FC[i],em=np.array(FC[i])*.25,ro=.2,rim=.4)
        if glu: gluetube(sc,loops(t*.9,.72)@rot((.1,1,.05),t*.2).T+S0,1.05*g,.016);shell(sc,S0,.95,(1.,.8,.55));gl=[(S0,1.4,GOLD*.12)]
        else: pair(sc,S0,1.,t,g,cols=(FC[2],(.15,.55,.25)));shell(sc,S0,.95,g=g)
        sc.draw(dict(pool=(0,0,5),refl=.45,ao=[(S0[0],0,.8,.8)]+[(x,0,.6,.6) for x in xb]),glows=gl);motes(cam,t,.5*g)
        for i,x in enumerate(xb): z=cam((x,0,.6))[0];text(FN[i],z[0],z[1]+62,38,'im',tuple(.35+.65*np.array(FC[i])),g*win(t,s1+.1,s3),'m')
        text('Clue 2',960,150,70,'cb',(1,.965,.90),g,'m');text('made of quarks: has a favorite' if not glu else 'made of glue: no favorite',960,990,40,'im',tB if not glu else tA,win(t,s1+1.6,s2-.3) if not glu else win(t,s2+.2,s3),'m');cap('Three flavors of quark. Illustration.',t,s1+.3,s3,1046,sz=26);return min(g,1-k,1-win(t,s3-.35,s3+.35,.35,.35))
    # measured ways of breaking apart; last lane is the one that needs a favourite
    L=(('K K π',3.25),('π π η',3.2),('π π η′',1.94),('K K η′',.39),('K*(892) K',0.));x0,x1=560.,1480.;gg=ss(s3,s3+.4,t);look_=ss(q0('e3',4)-.2,q0('e3',4)+.4,t);no=ss(q0('e3',5)-.1,q0('e3',5)+.3,t);C=loops(t*.9,1.)@rot((.1,1,.05),t*.25).T
    sc=Scene(Cam((0,0,9),(0,0,0),34),tm=t,kg=.8);cen=np.array([-3.55,0.05,0]);gluetube(sc,loops(t*.9,.72)@rot((.1,1,.05),t*.2).T+cen,1.05,.016);shell(sc,cen,.98,(1.,.8,.55));sc.draw(glows=[(cen,1.6,GOLD*.13)]);c0=sc.c(cen)[0]
    for i,(nm,v) in enumerate(L):
        y=205+i*160;s=np.linspace(0,1,80);sx=c0[0]+150+(x1-c0[0]-150)*s;e=ss(0,.42,s);yy=c0[1]*(1-e)+y*e;last=i==4;col=np.array([.18,.22,.30]) if not last else np.array([.62,.68,.80])*(.45+.55*look_)
        w_=26
        for sg in(-1,1):
            P=np.stack([sx,yy+sg*w_*(.35+.65*e)],-1)
            if last:
                for k in range(0,78,4): line(P[k:k+3],col*gg,1.5)
            else: line(P,col*gg,1.3)
        if v:
            r_=np.random.default_rng(i);N=int(v*44);ph=(r_.uniform(0,1,N)+t*.32)%1.;o=r_.uniform(-.8,.8,N);ee=ss(0,.42,ph);xx=c0[0]+150+(x1-c0[0]-150)*ph;y_=c0[1]*(1-ee)+y*ee+o*w_*(.35+.65*ee);dots(np.stack([xx,y_],-1),8,(HOT*1.2*gg*(1-.55*look_))*(np.clip(ph*8,0,1)*np.clip((1-ph)*10,0,1))[:,None])
        else: blob(1000,y,300,22,np.array([.35,.5,.9])*.10*look_*(.6+.4*np.sin(t*5)))
        text(nm,x1+34,y+14,40,'im',tW if not last else (1,.965,.90),gg,'l')
    text('needs a favorite',x1-20,205+4*160-52,32,'im',tB,ss(s3+1.2,s3+1.8,t),'r');text('0 found',1010,205+640+20,58,'ib',(1,.965,.90),no,'m')
    cap('More dots, more breakups seen. Last lane: none above background, under 1 for every 12 of K K π. BESIII, 2026.',t,s3+.3,E4-.05,1030,sz=28);return min(1.,gg,1-ss(E4-.35,E4,t))
def claim(t):
    g=ss(E4,E4+.5,t);cam=orbit((1.55,1.05,0),6.4-.1*(t-E4),-4+1.5*(t-E4),8,34);sc=Scene(cam,tm=t,kg=.6*g);p=np.array([0,1.2,0]);gluetube(sc,loops(t*.8)@rot((.1,1,.05),t*.18).T+p,1.05*g,.021);sc.draw(dict(pool=(0,0,3.8),refl=.5,col=(.05,.032,.02)),glows=[(p,2.2,GOLD*.13*g),(p,.6,GOLD*.35*g)]);motes(cam,t,.7*g)
    a=ss(q0('e4')+.9,q0('e4')+1.6,t);x=1000
    text('BESIII Collaboration, Beijing',x,360,34,'im',tB,a);text('“Lightest Glueball as',x,440,62,'cb',(1,.965,.90),a);text('Dominant Constituent',x,510,62,'cb',(1,.965,.90),a);text('of X(2370)”',x,580,62,'cb',(1,.965,.90),a);text('Preprint, July 2026. Title shortened.',x,650,32,'i',(.76,.80,.86),a);text('Not yet peer reviewed, as far as we could find.',x,696,32,'i',(.76,.80,.86),ss(q0('e4',1)-.3,q0('e4',1)+.4,t));return min(g,1-ss(F1-.35,F1,t))
# ---------------------------------------------------------------- F how settled
F2=q0('f2')-.45;F3=q0('f3')-.45;G1=q0('g1')-.6
def settled(t):
    g=ss(F1,F1+.4,t);text('How settled is it?',960,190,84,'cb',(1,.965,.90),g,'m')
    R_=(('Glueballs should exist','solid theory, backed by large computer calculations',1.,q0('f1')+.3,'solid'),('Something is there, near 2.5 protons','seen again and again since 2011',.86,q0('f1',2)-.1,'strong'),('It is mostly glue','claimed in 2026, disputed, not yet peer reviewed',.42,q0('f1',3)-.1,'open'))
    for i,(a,b,v,t0,l) in enumerate(R_):
        y=360+i*205;k=ss(t0,t0+.5,t)*g;u=ss(t0+.2,t0+1.2,t)*v;c=(np.array([.25,.8,.45]),np.array([.25,.8,.45]),GOLD*1.2)[i];text(a,300,y,52,'im',tW,k);text(b,302,y+50,32,'i',(.76,.80,.86),k)
        for j in range(5):
            x=1330+j*62;on=np.clip((5,4,2)[i]*ss(t0+.2,t0+1.1,t)-j,0,1);dots([[x,y+6]],22,[np.array([.10,.12,.16])*k],3,k);dots([[x,y+6]],22*on+.01,[c*1.1*k],3,k);
        text(l,1660,y+18,36,'im',tuple(np.clip(.35+.7*c,0,1)),k)
    cap('Dots are our own summary of the published papers',t,q0('f1',2),F2-.05);return min(g,1-ss(F2-.35,F2,t))
def rivals(t):
    g=ss(F2,F2+.5,t);s2=q0('f2',2)-.4;x=win(t,s2-.35,s2+.35,.35,.35)
    if t<s2:
        cam=orbit((0,1.05,0),7.6,-6+1.6*(t-F2),10,34);sc=Scene(cam,tm=t,kg=.75*g);d=1.02+.10*np.sin(t*2.4)+1.6*(1-ss(F2,F2+1.6,t));gl=[]
        for s,c in((-1,(.95,.55,.45)),(1,(.55,.62,.95))):
            p=np.array([s*d,1.15,0]);Q=quarks3(t*s*.9+s,.44,p);sc.ball(p,.95,np.array(c)*g,al=.09*g,ro=.10,rim=.55)
            for q_,k in zip(Q,(FC[0],FC[0],FC[2]) if s<0 else ((.55,.75,1.),(.55,.75,1.),(.65,1.,.7))): sc.ball(q_,.16,k,em=np.array(k)*.3,ro=.12,rim=.6)
            sc.tube(ybond(Q,t),.013,GOLD,HOT,ns=6,flow=1.1*g)
        sc.draw(dict(pool=(0,0,4.5),refl=.5,ao=[(-d,0,.8,.8),(d,0,.8,.8)]),glows=[((0,1.15,0),.9,GOLD*.12*g)]);motes(cam,t,.5*g)
        a=ss(F2+1.0,F2+1.6,t);text('Sigma',cam((-d,0,0))[0][0],222,42,'im',(1.,.8,.72),a,'m');text('anti-Sigma',cam((d,0,0))[0][0],222,42,'im',(.78,.84,1.),a,'m');text('Idea 1: a pair of particles, each made of three quarks',960,130,40,'im',tW,a,'m')
        text('together: 2.54 protons       X(2370): 2.51',960,945,42,'im',tA,ss(q0('f2',1)-.1,q0('f2',1)+.4,t),'m');cap('Ben, Yang and Zou, Physics Letters B 884 (2027)',t,F2+1.4,s2,1026);return min(g,1-x)
    x0,x1,y0=330.,1590.,800.;X=np.linspace(0,1,300);b1=.72*np.exp(-((X-.40)/.115)**2);b2=.66*np.exp(-((X-.60)/.125)**2);S3=b1+b2;H_=470.;sp=ss(s2+2.3,s2+3.6,t);a=ss(s2,s2+.5,t);sx=x0+X*(x1-x0);line(np.array([[x0,y0],[x1,y0]]),np.array([.6,.65,.72])*a,1.6)
    P=lambda y:np.stack([sx,y0-y*H_],-1);
    fill(P(b1),P(0*b1),np.array([.05,.13,.30])*sp,0.);fill(P(b2),P(0*b2),np.array([.05,.26,.20])*sp,0.);line(P(b1),np.array([.35,.65,1.])*sp*1.1,2.5);line(P(b2),np.array([.25,.85,.6])*sp*1.1,2.5);n=max(int(300*ss(s2+.2,s2+1.6,t)),3);line(P(S3)[:n],GOLD*1.7*a,3.5)
    text('Idea 2: bumps that overlap can fool you',960,130,40,'im',tW,a,'m');text('what you see',x0+.5*(x1-x0),y0-S3.max()*H_-34,36,'im',tA,ss(s2+1.2,s2+1.7,t),'m');text('what may be hiding underneath',960,y0+64,36,'im',tB,sp,'m');cap('Illustration. Argument from Dong, Ji, Küßner and Meißner, Physics Letters B 884 (2027)',t,s2+.4,F3-.05);return min(1-x,1-ss(F3-.35,F3,t))
def mixed(t):
    g=ss(F3,F3+.5,t);s1=q0('f3',1)-.3
    if t<s1+.0:
        cam=orbit((0,-.1,0),6.4,60+5*(t-F3),15,34);lattice(cam,t,1.1*g,2.);cage(cam,g);[cap(w,t,F3+.15,s1,y,(.90,.93,.96),34) for w,y in (('Most predictions come from a world of glue only, like this one.',988),('Early calculations with quarks give a similar weight.',1034))];return min(g,1-ss(s1-.35,s1,t))
    k=ss(s1,s1+.4,t);cam=orbit((0,1.0,0),6.6-.15*(t-s1),-5+3*(t-s1),9,34);sc=Scene(cam,tm=t,kg=.7);p=np.array([0,1.2,0]);sl=.5+.36*np.sin((t-s1)*1.9-.9);gq=np.clip(1.25-sl,.25,1);qq=np.clip(sl+.25,.25,1);gluetube(sc,(loops(t*.9,.9)@rot((.1,1,.05),t*.2).T+p)[:9],1.2*gq,.017);pair(sc,p,1.45,t,qq);shell(sc,p,1.08,(1.,.85,.65));sc.draw(dict(pool=(0,0,4),refl=.5,ao=[(0,0,.9,.9)]),glows=[(p,1.7,GOLD*.14*gq)]);motes(cam,t,.6)
    x0,x1,y=620,1300,945;line(np.array([[x0,y],[x1,y]]),np.linspace(1,0,2)[:,None]*GOLD+np.linspace(0,1,2)[:,None]*np.array([.2,.5,1.]),4.);xx=x0+sl*(x1-x0);dots([[xx,y]],17,[[1.3,1.25,1.15]],3,1.);text('all glue',x0-30,y+12,38,'im',tA,k,'r');text('all quarks',x1+30,y+12,38,'im',tB,k,'l');text('?',xx,y-34,52,'cb',(1,.965,.90),k,'m');cap('The mix has not been measured',t,s1+.4,G1-.05,1034);return min(k,1-ss(G1-.35,G1,t))
# ---------------------------------------------------------------- G recap
G2=q0('g2')-.4;G3=q0('g3')-.45
def recap(t):
    a,b,c=q0('g1',1)-.35,q0('g1',2)-.3,q0('g1',3)-.35;cut=lambda s:1-win(t,s-.28,s+.28,.28,.28)
    if t<a: cam=orbit((0,1.1,0),6.8-.3*(t-G1),6*(t-G1),7,34);hero(t,cam,ss(G1,G1+.5,t),p=(0,1.2,0),floor=dict(pool=(0,0,3.8),refl=.5,col=(.05,.032,.02)),kg=.6);motes(cam,t,.7);return min(ss(G1,G1+.5,t),cut(a))
    if t<b: cam=orbit((0,.35,.35),7.9,6-2*(t-a),33,34);beams(t,cam);return min(cut(a),cut(b))
    if t<c:
        e=c-.1;cam=orbit((0,1.0,0),6.4,-4+3*(t-b),10,34);C,w=tang(t+.0,b+.2,b+.45,b+.9,e);sc=Scene(cam,tm=t,kg=.55);gluetube(sc,C+[0,1.15,0],1.05,.021,1-ss(.5,.95,w));sc.draw(dict(pool=(0,0,3.5),refl=.5,col=(.05,.032,.02)),glows=[((0,1.15,0),2.2,GOLD*.13*w),((0,1.15,0),.6,GOLD*.35*w)]);return min(cut(b),1.)
    dn=ss(q1('g1',3)-1.7,q1('g1',3)-.7,t);th=-.02-.14*dn;z=ss(c,c+2.4,t);cam=Cam(np.array([-1.9,2.2,4.6])*(1-z)+np.array([.3,2.7,8.4])*z,np.array([-1.9,1.75,0])*(1-z)+np.array([0,1.6,0])*z,34);sc=Scene(cam,tm=t,kg=1.5);L,R=balance(sc,th);gluetube(sc,loops(t*.8,.55)@rot((.1,1,.05),t*.18).T+L+[0,.52,0],1.1,.0115)
    for o in((-.36,.38,.12),(.38,.38,.10)): protonball(sc,R+np.array(o),t)
    sc.draw(BF,glows=[(L+[0,.5,0],1.1,GOLD*.16),(L+[0,.5,0],.35,GOLD*.3)]);motes(cam,t,.6);k=ss(c+1.8,c+2.4,t);xy=cam(R+[0,1.05,0])[0];text('2 protons',xy[0],xy[1],36,'im',tW,k,'m');xy=cam(L+[0,1.25,0])[0];text('no matter inside',xy[0],xy[1],36,'im',tA,k,'m');return min(1.,1-ss(G2-.35,G2,t))
def maybe(t):
    g=ss(G2,G2+.45,t);yaw=-20+5*(t-G2);cam=orbit((0,-.25,0),13.-1.*(t-G2)/3,yaw,20,34);sc=Scene(cam,tm=t,kg=.75*g);an=np.linspace(0,2*np.pi,181)
    for r_ in(RR,RR-.42): sc.tube(np.stack([r_*np.sin(an),.30+0*an,r_*np.cos(an)],-1)[None],.045,(.5,.55,.62),mt=.9,ro=.3,ns=8)
    for k in range(36):
        q_=k/36*2*np.pi
        for r_ in(RR,RR-.42): p=np.array([r_*np.sin(q_),.30,r_*np.cos(q_)]);sc.add('rod',M4(p,(.15,.42,.15),rot((0,1,0),q_)@rot((0,0,1),np.pi/2)),(.10,.30,.55) if k%2 else (.65,.28,.08),ro=.35)
    p=np.array([0,1.75,0]);gluetube(sc,loops(t*.8,1.35)@rot((.1,1,.05),t*.18).T+p,1.05*g,.026);sc.draw(dict(pool=(0,0,7.),refl=.45,col=(.05,.036,.026)),glows=[(p,3.,GOLD*.12*g),(p,.9,GOLD*.3*g)]);text('maybe the first one',960,1006,64,'c',(1,.965,.90),win(t,q0('g2')+.9,G3-.05),'m');return min(g,1-ss(G3-.35,G3,t))
_c=np.array([(x,y,z) for x in range(-2,3) for y in range(-1,3) for z in range(-2,3)],float)*np.array([.95,.95,.95])
def final(t):
    g=ss(G3,G3+.6,t);s=q0('g3',1)-.2;o=ss(s-.5,s+1.0,t);cam=orbit((0,1.0,0),8.0-1.5*ss(s,END,t),-24+4*(t-G3),12-4*o,34);sc=Scene(cam,tm=t,kg=.85*g*(1-.45*o));p0=np.array([0,1.15,0]);p1=np.array([0,1.15,0])
    if o<.995:
        A=_c*.72*(1+.35*o)+[0,.98,0];r_=np.random.default_rng(1);A=A+.02*np.sin(t*6+r_.uniform(0,6,A.shape));al=1-o
        for i,a in enumerate(A): sc.ball(a,.20,(.60,.66,.74) if (round(_c[i].sum()/.95))%2 else (.78,.40,.24),em=(0,0,0),ro=.18,rim=.3,al=1. if o==0 else al*.99)
        if o==0 or al>.3:
            for i in range(len(_c)):
                for j in range(3):
                    d=_c[i].copy();d[j]+=.95;k=np.where(np.abs(_c-d).sum(1)<.01)[0]
                    if len(k): sc.rod(A[i],A[k[0]],.028,ICE*.5,em=ICE*(.55+.35*np.sin(t*4+i))*al,ro=.4)
    if o>0: gluetube(sc,loops(t*.8,1.)@rot((.1,1,.05),t*.18).T+p1,1.1*o,.021)
    sc.draw(dict(pool=(0,0,4.5),refl=.5,col=(.05,.036,.026)),glows=[(p1,2.3,GOLD*.13*o),(p1,.6,GOLD*.35*o)]);motes(cam,t,.7*g);text('matter, held together by force',960,985,44,'im',tB,win(t,q0('g3')+.6,s),'m');text('force, holding on to itself',960,985,44,'im',tA,ss(q0('g3',1)+.7,q0('g3',1)+1.4,t),'m');return min(g,1-ss(END-1.6,END-.15,t))
SC=[(0,hook),(B1,light),(B2,quark),(B3,grab),(C1,weigh),(C3,chunk),(C5,weigh2),(D1,collider),(D2,events),(D3,pile),(E1,isglue),(E2,shine),(E3,favor),(E4,claim),(F1,settled),(F2,rivals),(F3,mixed),(G1,recap),(G2,maybe),(G3,final)]
def hdr_clear(): fb.use();fb.clear(0,0,0,0);add()
def frame(t):
    f=[s for s in SC if s[0]<=t][-1][1];hdr_clear();v=f(t);v=1. if v is None else float(v);finish(int(t*24+.5),1.,v)
    for i,k in enumerate(QT): QT[i]=k[:6]+(k[6]*min(1.,max(v,0.)),)+k[7:]
    flush()
