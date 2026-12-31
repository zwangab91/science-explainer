from terr import *
from scipy.optimize import linear_sum_assignment as LSA
from sim import contacts
from scipy.ndimage import gaussian_filter1d
FPS=24
P2=np.array([.92,.20,.025]);N2=np.array([.045,.22,.80]);GL=np.array([.25,1.,.55]);PU=np.array([1.,.33,.06]);GO=np.array([1.,.72,.30])
tGL=(.62,1.,.76);tPU=(1.,.72,.46);tGO=(1.,.87,.62)
Z=np.load('cache/fis.npz');FIS=Z['fis'].astype(float);PRU=Z['pr'];GRP=Z['grp'];CUT=int(Z['cutf'])
u=lambda t,a,b:float(np.clip((t-a)/(b-a),0,1))
def ident(n,z,seed=1): p=np.zeros(n,bool);p[np.random.default_rng(seed).permutation(n)[:z]]=1;return p
B4=np.array([[1,1,1],[-1,-1,1],[-1,1,-1],[1,-1,-1]])*.62/np.sqrt(2);p4=np.array([1,1,0,0],bool)
B12,B16,B56=Z['b12'],Z['b16'],Z['b56'];p56=ident(56,26,3)
def rot(ax,a):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def cl(cam,X,pr,a=1.,emit=0.,col=None,r=.62,ao=True,c0=None,k=1.):
    X=np.atleast_2d(X);n=len(X);c=np.where(np.asarray(pr)[:,None],P2,N2) if col is None else np.broadcast_to(np.asarray(col,float),(n,3)).copy()
    if ao and n>3:
        d=X[:,None]-X[None];w=np.exp(-((d**2).sum(-1))/(4.5*(r/.62)**2));v=(d*w[...,None]).sum(1)/(r/.62);f=cam.pos-X.mean(0);f/=np.linalg.norm(f);s=.62+.075*(v@(f*.55+np.array(cam.R[1])*.7+cam.R[0]*-.25));c=c*np.clip(s,.30,1.15)[:,None]
    balls(cam,X,r,c*k,a=a,emit=emit,seed=np.arange(n)*.618%1)
def l3(cam,A,B,col,wd=2.,k=1.,n=2): # additive 3-D segments; A,B (m,3)
    A=np.atleast_2d(A);B=np.atleast_2d(B);t=np.linspace(0,1,n)[:,None];P=A[:,None]+(B-A)[:,None]*t;xy,_=cam(P);c=np.broadcast_to(np.asarray(col,float),(len(A),3))[:,None]*np.ones((1,n,1))*k;line(xy,c,wd)
def pairs(X,tol=1.12):
    d=np.linalg.norm(X[:,None]-X[None],axis=-1);return np.where(np.triu(d<1.24*tol,1))
def flash(cam,P,r,col=GO,k=1.):
    if k>.002: halo(cam,np.atleast_2d(P),r,np.asarray(col)*k)
def rays(cam,P,t,n=26,L=9.,col=GO,seed=0,k=1.): # light leaving a point
    if t<=0 or t>1.4: return
    r=np.random.default_rng(seed);d=r.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];s=r.uniform(.6,1.2,n)[:,None]*L;e=t/1.4;a=P+d*s*e**.7;b=P+d*s*max(0,e-.18)**.7;l3(cam,b,a,np.asarray(col)*(1-e)**1.3*1.6*k,2.)
def pr3(cam,P): xy,z=cam(np.atleast_2d(P));return xy[0]
def bg(t,k=1.,c0=(.010,.016,.040),c1=(.035,.035,.075),sw=.7): fog(t*.35,k,np.array(c0),np.array(c1),sw)
def cap(s,t,a,b,y=968,sz=34,col=tW,f='i'): text(s,960,y,sz,f,col,win(t,a,b,.45,.45),'m')
def note(s,t,a,b,x=1860,anc='r'): text(s,x,1045,25,'i',(.75,.79,.86),.95*win(t,a,b,.5,.5),anc)
q_=q
# ---------------------------------------------------------------- Sun
SUNP=Pass('''uniform sampler2D rk;uniform float R,t,k,ex;uniform vec2 c;void main(){vec2 s=(uv-.5)*vec2(1920,1080)-c;float r=length(s)/R;vec3 o3=vec3(0);
 if(r<1.02){float m=sqrt(max(1.-r*r,0.));vec3 n=vec3(s/R,m);vec2 a=vec2(atan(n.x,n.z)+t*.012,asin(clamp(n.y,-1.,1.)));vec4 g=texture(rk,a*1.9+vec2(t*.002,0)),g2=texture(rk,a*.6-vec2(0,t*.003)),g3=texture(rk,a*6.+vec2(.3,t*.006));float v=.10*g.z+.10*g2.w+.09*g3.z;float L=(.35+.65*pow(m+.001,.55))*(1.+v);
 o3=mix(vec3(1.5,.42,.06),vec3(2.6,1.45,.55),clamp(L+.2*v-.15,0.,1.))*L*1.15*smoothstep(1.004,.996,r);}
 if(r>.99){float a=atan(s.y,s.x);float w=texture(rk,vec2(a*.35+.1,.2+r*.05-t*.002)).w*.25+texture(rk,vec2(a*1.3,.6+r*.04)).w*.18;o3+=vec3(1.,.55,.24)*(.55*pow(r,-9.)+.16*pow(r,-3.2))*max(.6+w,0.)*smoothstep(.99,1.005,r);}
 o=vec4(o3*ex*k,k);}''')
def sunp(t,R,c=(0,0),k=1.,ex=1.): fb.use();add();SUNP(fb,rk=rk,R=float(R),t=float(t),k=float(k),ex=float(ex),c=c)
# ---------------------------------------------------------------- small pieces reused
def fisX(f): f=np.clip(f,0,len(FIS)-1.001);i=int(f);return FIS[i]*(1-(f-i))+FIS[i+1]*(f-i)
U235=np.arange(236)!=143 # drop one free neutron: 235 particles
def split_mini(cam,t,T0,O=(0,0,0),M=np.eye(3),k=1.,sp=60.,start=60,excl=None,s=1.):
    """uranium splitting; scission at time T0"""
    f=CUT+(t-T0)*sp;X=fisX(max(f,start))
    m=np.ones(236,bool) if excl is None else ~excl
    Y=(X@M.T)*s+O;cl(cam,Y[m],PRU[m],a=k,r=.62*s)
    e=t-T0
    if e>0: flash(cam,O,7*s,GO,k*1.1*np.exp(-e*2.6)*u(e,0,.05));rays(cam,np.array(O,float),e,seed=3,L=15*s,k=k)
    return Y
def join_mini(cam,t,T0,O=(0,0,0),M=np.eye(3),k=1.,far=5.5,s=1.,seed=3):
    """two protons and two neutrons snap together at T0"""
    e=T0-t;D=np.clip(e/2.6,0,1)**.62 if e>0 else 0;w=np.exp(-max(-e,0)*5)*np.sin(max(-e,0)*26)*.22 if e<0 else 0
    dirs=B4/np.linalg.norm(B4,axis=1)[:,None];Y=B4*(1+w)+dirs*far*D;R=rot((.2,1,.3),t*.5);Y=(Y@R.T@M.T)*s+O;cl(cam,Y,p4,a=k,r=.62*s)
    if e<0: flash(cam,O,4.2*s,GO,k*1.2*np.exp(e*2.8)*u(-e,0,.05));rays(cam,np.array(O,float),-e,seed=seed,L=9*s,k=k)
    return Y
def prog(t,k,mx=1.): return
# ================================================================= scenes
A2=q('a2');A3=q('a3');A4=q('a4');T1=q('a4',1,1)
def s_pellet(t):
    z=kf(t,(0,1.0),(A2-.4,1.16),(A2+1.5,7.));c=kf(t,(0,(.5,.5)),(A2-.4,(.475,.475)),(A2+1.3,(.4085,.325)));h=.5/z;c=np.clip(c,h,1-h)
    img('plate/coal.png',1.,z,tuple(c),.72)
    a=win(t,1.0,A2-.2);xy=lambda x,y:((x-c[0])*z*1920+960,540-(y-c[1])*z*1080)
    x,y=xy(.4085,.185);text('one uranium fuel pellet, about 8 grams',x,y+34,38,'im',tW,win(t,2.2,A2-.2),'m')
    x,y=xy(.47,.93);text('one ton of coal',x+520,y+110,42,'im',tW,win(t,q('a1',2)+2.2,A2-.2),'m')
def s_split1(t):
    bg(t,1.);T0=A3-.95;cam=Cam((22-1.5*u(t,A2,A3),3,2),(0,0,0),36);split_mini(cam,t,T0,start=70,sp=60)
    text('a uranium nucleus splitting',960,968,40,'i',tW,win(t,A2+1.35,A3+.1,.3,.3),'m')
def s_sun(t):
    k=ss(q('a3',1)+.1,q('a3',1)+1.2,t);begin_=0
    sunp(t,330+520*k**1.5,(0,0),1.,.72-.52*k)
    if k>.2:
        cam=Cam((15,2,0),(0,0,0),36);join_mini(cam,t,q('a3',1)+1.35,k=ss(.2,.8,k),far=4.2)
        text('hydrogen joining, in several steps, into helium',960,968,40,'i',tW,win(t,q('a3',1)+.6,A4-.05,.4,.3),'m')
def s_both(t):
    bg(t,1.);s=A4;cam=Cam((26,1.5,0),(0,0,0),36);per=3.35;tl=s+1.0
    for j in range(2):
        a=win(t,s-.2+j*per,s+per*(j+1)-.0 if j==0 else T1+.3,.35,.35)
        if a>0:
            split_mini(cam,t,s+1.55+j*per+.25*j,O=(0,0,7.2),k=a,s=.72,start=60,sp=52);join_mini(cam,t,s+1.75+j*per+.25*j,O=(0,0,-7.4),k=a,s=1.15,far=3.8,seed=5+j)
    l=win(t,s,T1+.35);line([[960,250],[960,830]],np.array([.25,.3,.4])*l,1.2)
    text('apart: energy out',480,900,36,'i',tPU,l,'m');text('together: energy out',1440,900,36,'i',tGL,l,'m')
def s_title(t):
    a=T1+.35;cam=C3(kf(t,(a,(128,-70,30)),(a+5,(116,-84,34))),kf(t,(a,(70,16,16)),(a+5,(74,14,15))),42);terrain(cam,t,star=1.,cut=-13.,sc=(1.7,.85,.40),amb=(.05,.08,.18))
    text('Fission and Fusion',960,500,132,'cb',(1,.97,.92),win(t,a+.35,q('b1')+.0,.7,.5),'m');text('why splitting and joining both release energy',960,580,38,'i',(.93,.94,.97),win(t,a+.9,q('b1')+.0,.7,.5),'m')
# ---- b: two forces
def s_forces(t):
    b1,b2,b3=q('b1'),q('b2'),q('b3');bg(t,1.)
    z=kf(t,(b1-.4,150.),(b1+3.4,15.5),(b2,14.6),(b3+6,13.2));an=.13*(t-b1);cam=Cam((z*np.cos(an),z*.16,z*np.sin(an)),(0,0,0),36)
    X=B56-B56.mean(0)
    if z>22: # electron haze
        k=ss(22,60,z);dots([[960,540]],520,np.array([.05,.13,.34])*k*1.1);dots([[960,540]],900,np.array([.03,.07,.2])*k)
    g=win(t,b2+.2,b3-.0,.5,.5);pp=win(t,b3+.2,q('c1')+.0,.5,.5);d=1-.55*max(g,pp)
    sel=int(np.argmax(X@np.array([np.cos(.13*(b2+3-b1)),.35,np.sin(.13*(b2+3-b1))])));c=np.where(p56[:,None],P2,N2)*d
    psel=[i for i in np.where(p56)[0]];ps=max(psel,key=lambda i:X[i]@np.array([.75,.3,-.9]))
    near=np.linalg.norm(X-X[sel],axis=1)<1.24*1.14
    if g>0: c[near]/=(1-.55*g);
    if pp>0: c[p56]/=(1-.55*pp)
    em=np.zeros(56);em[sel]+=.5*g;em[ps]+=.5*pp;cl(cam,X,p56,col=c,emit=em)
    if g>0:
        i,j=pairs(X);l3(cam,X[i],X[j],GL*.16,2.2,g);n=np.where(near)[0];n=n[n!=sel];pu=.8+.2*np.sin(t*7);l3(cam,np.repeat(X[sel][None],len(n),0),X[n],GL*1.5*pu,5.,g);halo(cam,X[sel],1.5,GL*.35*g)
    if pp>0:
        o=np.where(p56)[0];o=o[o!=ps];l3(cam,X[o],np.repeat(X[ps][None],len(o),0),PU*.55,2.2,pp)
        s=(t*.9+np.arange(len(o))*.137)%1;Q=X[ps]+(X[o]-X[ps])*s[:,None];xy,_=cam(Q);dots(xy,9,PU*1.6*pp);halo(cam,X[ps],1.7,PU*.5*pp)
    a=win(t,b1+3.2,b2-.0);text('proton',800,985,40,'im',tPU,a);text('neutron',1050,985,40,'im',(.6,.78,1.),a)
    dots([[775,971]],14,P2*a*1.3,3,a);dots([[1025,971]],14,N2*1.4*a,3,a)
    text('the glue',960,110,60,'c',tGL,g,'m');text('strong, but only between near neighbors',960,968,40,'i',tW,win(t,q('b2',2),b3,.4,.4),'m')
    text('the push',960,110,60,'c',tPU,pp,'m');text('every proton pushes every other, right across',960,968,40,'i',tW,win(t,q('b3',1),q('c1')+.0,.4,.4),'m')
# ---- c: small
def grow(XA,XB):
    d=np.linalg.norm(XA[:,None]-XB[None],axis=-1);i,j=LSA(d);o=[k for k in range(len(XB)) if k not in set(j)];return j,np.array(o)
XS=[B4,B12-B12.mean(0),B16-B16.mean(0),B56-B56.mean(0)];PS=[p4]
for a,b,zb in((0,1,6),(1,2,8),(2,3,26)):
    j,o=grow(XS[a],XS[b]);XS[b]=np.concatenate([XS[b][j],XS[b][o]]);need=zb-PS[a].sum();p=np.zeros(len(o),bool);p[np.random.default_rng(b).permutation(len(o))[:need]]=1;PS.append(np.concatenate([PS[a],p]))
CN=[contacts(x).mean() for x in XS]
def s_small(t):
    c1,c2=q('c1'),q('c2');bg(t,1.);Tj=q('c1',2)+2.35
    if t<c2:
        z=kf(t,(c1-.4,8.),(q('c1',2)-.3,9.),(q('c1',2)+1,15.),(Tj,13.),(c2,10.));cam=Cam((z,z*.12,0),(0,0,0),36)
        e=Tj-t;dirs=B4/np.linalg.norm(B4,axis=1)[:,None];R=rot((.2,1,.3),(t-Tj)*.45)
        if e>0: D=np.array([ss(0,2.4,e)*6.5]*4);D[0]*=1;off=dirs@R.T*D[:,None];off[0]*=1;Y=B4@R.T+off;y0=np.zeros(3);k=ss(1.9,2.7,e);Y=Y-Y[0]*k; 
        else: w=np.exp(e*4)*np.sin(-e*24)*.25;Y=(B4*(1+w))@R.T
        al=np.ones(4);al[1:]=ss(q('c1',2)-.2,q('c1',2)+.4,t) ;cl(cam,Y,p4,a=al)
        if e<0: flash(cam,(0,0,0),4.2,GO,.8*np.exp(e*2.2)*u(-e,0,.05));rays(cam,np.zeros(3),-e,n=34,L=10);i,j=pairs(Y,1.4);l3(cam,Y[i],Y[j],GL*1.2,4.5,ss(.2,.8,-e))
        text('one proton: no neighbors, no glue',960,968,40,'i',tW,win(t,q('c1',1),q('c1',2)+.1,.4,.4),'m');text('energy out',960,968,40,'im',tGO,win(t,Tj+.15,c2+.0,.3,.4),'m')
    else:
        g=[q('c2',1)+.45,q('c2',1)+1.75,q('c2',2)+.35];i=sum(t>x for x in g);z=kf(t,(c2,10.),(g[0],10.5),(g[1],13),(g[2],14),(g[2]+1.6,17.));an=(t-c2)*.22;cam=Cam((z*np.cos(an),z*.14,z*np.sin(an)),(0,0,0),36)
        X=XS[i];p=PS[i]
        if i<3 and t>g[i]-.75: # newcomers arrive
            w=u(t,g[i]-.75,g[i]);n=len(XS[i]);XB=XS[i+1];O=XB[n:]/np.linalg.norm(XB[n:],axis=1)[:,None];X=np.concatenate([XS[i]*(1-w**3)+XB[:n]*w**3,XB[n:]+O*9*(1-w**.8)]);p=PS[i+1];al=np.r_[np.ones(n),np.full(len(O),ss(0,.4,w))]
        else: al=1.
        cl(cam,X,p,a=al)
        for x in g: e=t-x;flash(cam,(0,0,0),5.,GO,.42*np.exp(-max(e,0)*2.6)*(e>0));rays(cam,np.zeros(3),e,n=26,L=12,seed=int(x))
        bare=win(t,c2+1.6,g[0]-.4,.6,.4)
        if bare>0: # open sides: spokes that find nobody
            d=np.array([[a,b,c] for a in(-1,0,1) for b in(-1,0,1) for c in(-1,0,1) if (a,b,c)!=(0,0,0)],float);d/=np.linalg.norm(d,axis=1)[:,None]
            for x in XS[0]:
                m=[v for v in d if not any(np.dot(v,(y-x))>.62*np.linalg.norm(y-x) for y in X if np.linalg.norm(y-x)>.1)]
                if not m: continue
                m=np.array(m);pu=1.25+.12*np.sin(t*5);l3(cam,x+m*.66,x+m*pu,GL*.8,2.6,bare);xy,_=cam(x+m*pu);dots(xy,8,GL*1.*bare)
        ii,jj=pairs(X,1.13);l3(cam,X[ii],X[jj],GL*.55,2.6,.8*ss(c2,c2+.5,t))
        text('bare sides: nothing to hold on to',960,968,40,'i',tW,bare,'m')
        a=win(t,g[0]-.3,q('d1')-.05,.3,.4);n=len(XS[i]);text(f'{CN[i]:.0f}' if i in(0,) else f'{CN[i]:.1f}',960,915,64,'im',tGL,a,'m');text(f'neighbors touching each particle, on average ({n} particles)',960,985,36,'i',tW,a,'m');note('packed-ball model',t,g[0]-.3,q('d1')-.05)
# ---- d: giants
UX=FIS[0]-FIS[0].mean(0)
def s_big(t):
    d1,d2,d3=q('d1'),q('d2'),q('d3');bg(t,1.)
    Tc=q('d3',1)+2.15
    if t<d3:
        z=kf(t,(d1-.3,46.),(q('d1',1)+1.2,22.5),(d2,21.),(d3,21.));an=.10*(t-d1);cam=Cam((z*np.cos(an),z*.12,z*np.sin(an)),(0,0,0),36);f=cam.pos/np.linalg.norm(cam.pos)
        X=UX[U235];p=PRU[U235];deep=int(np.argmin(np.linalg.norm(X-np.array([.3,0,.2]),axis=1)))
        cut=win(t,q('d1',3)+.1,d2+.1,.9,.6);dep=X@f;nb=np.linalg.norm(X-X[deep],axis=1)<1.24*1.14
        al=np.where(dep>X[deep]@f+.25,1-cut,1.);al=np.where(nb&(dep>X[deep]@f+.25),np.maximum(al,1-.72*cut),al);c=np.where(p[:,None],P2,N2)*(1-.66*cut);c[nb]/=max(1-.66*cut,.1);em=np.zeros(235);em[deep]=.9*cut
        pp=win(t,d2+.15,d3+.2,.5,.4);pi=np.where(p)[0];ps=pi[np.argmax(X[pi]@np.array([np.cos(.10*(d2+2-d1))*.6,.55,np.sin(.10*(d2+2-d1))*.6+.5]))];c=c*(1-.6*pp);c[p]/=(1-.6*pp);em[ps]+=.7*pp
        cl(cam,X,p,a=al,col=c,emit=em)
        if cut>0: n=np.where(nb)[0];n=n[n!=deep];l3(cam,np.repeat(X[deep][None],len(n),0),X[n],GL*1.5,5,cut);halo(cam,X[deep],1.6,GL*.3*cut)
        if pp>0:
            o=pi[pi!=ps];k=int(round(91*ss(d2+.3,q('d2',1)+1.6,t)));order=np.argsort(np.linalg.norm(X[o]-X[ps],axis=1));o=o[order][:k]
            if k: l3(cam,X[o],np.repeat(X[ps][None],k,0),PU*.42,2.,pp);s=(t*.8+np.arange(k)*.137)%1;xy,_=cam(X[o]+(X[ps]-X[o])*s[:,None]);dots(xy,8,PU*1.3*pp);halo(cam,X[ps],1.8,PU*.6*pp)
            text(f'{k}',1610,560,120,'im',tPU,pp,'m');text('pushes on this',1610,625,36,'i',tW,pp,'m');text('one proton',1610,670,36,'i',tW,pp,'m')
        a=win(t,q('d1',1),q('d1',3)+.0);text('uranium-235',960,100,54,'c',tW,a,'m');text('92 protons',860,968,34,'i',tPU,win(t,q('d1',2),q('d1',3),.3,.3),'r');text('143 neutrons',940,968,34,'i',(.6,.78,1.),win(t,q('d1',2)+1.,q('d1',3),.3,.3),'l')
        text('its neighbor slots are already full',960,968,40,'i',tGL,cut,'m')
    else:
        # sim clock: neck forms slowly, parts at Tc
        f=float(kf(t,(d3-.1,84.),(q('d3',1)-.1,118.),(Tc,CUT)))+max(0,t-Tc)*26;an=.10*(d3-d1)*(1-ss(d3,d3+1.2,t));z=kf(t,(d3,20.),(Tc,21.),(Tc+3,33.),(q('e1'),40.));cam=Cam((z*np.cos(an),z*.10,z*np.sin(an)),(0,0,0),36)
        X=fisX(f);X=X-0;m=U235;cl(cam,X[m],PRU[m])
        g=win(t,q('d3',1)-.2,Tc+.5,.4,.45)
        if g>0:
            i,j=pairs(X,1.2);k=(GRP[i]!=GRP[j])&(np.isin(GRP[i],(0,1)))&(np.isin(GRP[j],(0,1)))
            if k.any(): l3(cam,X[i[k]],X[j[k]],GL*1.8,6,g)
        e=t-Tc
        if e>0: flash(cam,(0,0,0),8,GO,1.1*np.exp(-e*1.7)*u(e,0,.06));rays(cam,np.zeros(3),e,n=34,L=22)
        pk=win(t,q('d3',2)+.2,q('d3',3)+.4,.5,.6)
        if pk>0:
            ca,cb=X[GRP==0].mean(0),X[GRP==1].mean(0);d=(cb-ca)/np.linalg.norm(cb-ca);a_=pr3(cam,ca-d*4.3);b_=pr3(cam,cb+d*3.9);arrow(a_,(-100,0) if a_[0]<b_[0] else (100,0),PU*1.4*pk,5,30);arrow(b_,(100,0) if a_[0]<b_[0] else (-100,0),PU*1.4*pk,5,30)
        # bars, lengths in the ratio 171 : 344
        a=win(t,q('d3',2)-.1,q('e1')-.1,.5,.4);w1=171*1.9*ss(q('d3',2),q('d3',2)+.8,t);w2=344*1.9*ss(q('d3',2)+1.9,q('d3',2)+3.6,t)
        for y,w,c,s,tc in((872,w1,GL,'glue lost',tGL),(930,w2,PU,'push escaped',tPU)):
            if a>0 and w>1: fill(np.array([[760.,y],[760+w,y]]),np.array([[760.,y+30],[760+w,y+30]]),c*a*.55,a)
            text(s,740,y+26,30,'i',tc,a*(1 if y<900 else ss(q('d3',2)+1.6,q('d3',2)+2.,t)),'r')
        note('liquid-drop model estimate',t,q('d3',2),q('e1')-.1)
# ---- e: curves become a valley
CAMF=((92,-152,50),(86,6,15),36)
SA=lambda A:17.8*A**(-1/3);zst=lambda A:A/2/(1+.711/(4*23.7)*A**(2/3));PC=lambda A:.711*zst(A)*(zst(A)-1)/A**(4/3)+23.7*(1-2*zst(A)/A)**2
AG=np.linspace(9,238,160);SUM=SA(AG)+PC(AG);SM=SUM.min()
def s_curves(t,k=1.,kb=1.):
    e0,e1=q('e1'),q('e1',1);f1=q('f1');cam=C3(*CAMF);x=xs(AG);y=np.zeros_like(x)
    def P(h): return cam(np.stack([x,y,h],1))[0]
    n1=int(2+158*ss(e0+1.9,e0+3.,t));n2=int(2+158*ss(e0+2.7,e0+3.9,t));sh=ss(e1+1.75,e1+2.85,t);fd=1-ss(e1+1.4,e1+1.8,t)
    g=SA(AG)*SH;p=PC(AG)*SH;ax=win(t,e0+.1,f1+.5,.5,.8)
    b=cam(np.array([[xs(1),0,0],[xs(238),0,0.]]))[0];line(b,np.array([.35,.4,.5])*ax*kb,1.4)
    if t>e0+1.9: line(P(g)[:n1],GL*.9*fd*k,3.5)
    if t>e0+2.7: line(P(p)[:n2],PU*1.1*fd*k,3.5)
    s=(SA(AG)+PC(AG)-SM*sh)*SH
    if t>e1-.15: line(P(s),np.array([1.,.92,.75])*1.3*ss(e1-.15,e1+.25,t)*k,4.5)
    q1=P(g)[14];text('missing glue, per particle',q1[0]+40,q1[1]-26,32,'i',tGL,fd*win(t,e0+2.2,f1,.4,.4));q2=P(p)[-1];text('push, per particle',q2[0]+20,q2[1]-30,32,'i',tPU,fd*win(t,e0+3.2,f1,.4,.4),'r')
    a=win(t,e0+.3,f1+.0);text('small nuclei',b[0][0]+20,b[0][1]+52,28,'i',tG,a);text('giant nuclei',b[1][0],b[1][1]+52,28,'i',tG,a,'r')
    q3=P(s)[80];text('the two costs added together',q3[0],q3[1]-60,32,'i',tW,win(t,e1-.05,e1+1.8,.3,.35),'m');note('liquid-drop model',t,e0+1.9,f1)
def s_e(t): bg(t,1.);s_curves(t)
# ---- valley helpers
def gp(x,y=0.,r=0.): return np.array([x,y,hz(x,y)+r])
def mini(cam,P,n,z,s,t,a=1.,emit=.35,seed=0,spin=None): # little nucleus standing on the ground
    X={1:np.zeros((1,3)),4:B4}.get(n)
    if X is None: X=B12 if n<14 else B16 if n<30 else B56 if n<80 else UX[GRP==1] if n<120 else UX[GRP==0] if n<200 else UX
    X=X-X.mean(0);p={1:np.ones(1,bool),4:p4}.get(n)
    if p is None: p=ident(len(X),max(1,int(round(len(X)*z/n))),7)
    R=rot((0,1,.2),spin if spin is not None else t*.3);Y=X@R.T*s;h=np.abs(Y[:,2]).max()+.62*s;C=np.asarray(P,float)+[0,0,h];cl(cam,Y+C,p,a=a,emit=emit,r=.62*s);return C
def beads(cam,a=1.,upto=238,r=.26,pulse=None):
    m=np.arange(len(BEAD))<upto;P=BEAD+[0,0,.25];k=vis(cam,P,.3)&m;c=np.array([1.,.60,.20])*np.ones((len(P),1));e=np.full(len(P),.55)
    if pulse is not None: e=e+pulse*2.2
    d=np.linalg.norm(P-cam.pos,axis=1);rr=np.maximum(r,2.0*d/cam.f);balls(cam,P[k],rr[k],c[k],a=a,emit=e[k])
    if pulse is not None: halo(cam,P[k],1.6,c[k]*(pulse[k]*.5)[:,None])
def tag(cam,P,s,s2,a,dy=-60,col=tW,dx=0):
    if a<=.003:return
    x,y=pr3(cam,P);line([[x,y-6],[x+dx*.8,y+dy+14]],np.array([.6,.65,.75])*a*.7,1.3,0.);text(s,x+dx,y+dy,40,'im',col,a,'m')
    if s2: text(s2,x+dx,y+dy-40,24,'i',tG,a,'m')
Hy,He,Fe,Ur=pos(1,1),pos(4,2),pos(56,26),pos(235,92)
def s_v1(t): # f1: overview
    f1,f2=q('f1'),q('f2');s=ss(q('f1')+2.6,f2+1,t);cam=C3(np.array(CAMF[0])*(1-s)+np.array((104,-128,36))*s,np.array(CAMF[1])*(1-s)+np.array((84,8,16))*s,36);terrain(cam,t)
    beads(cam,1.,int(238*ss(f1-.2,f1+2.6,t)))
    k=1-ss(f1-.1,f1+1.0,t)
    if k>0: x=xs(AG);line(cam(np.stack([x,0*x,(SUM-SM)*SH],1))[0],np.array([1.,.92,.75])*1.3*k,4.5)
    tag(cam,Hy,'hydrogen','',win(t,q('f1',1),f2+.1),-70);tag(cam,Ur,'uranium','',win(t,q('f1',2),f2+.1),-90,dx=-110)
    a=win(t,q('f1',3)+.2,f2+.3)
    if a>0:
        x=1835;arrow((x,770),(0,-470),np.array([1.,.8,.5])*a,3.5,26);text('heavier',x,268,28,'i',tGO,a,'m');text('per particle',x,816,28,'i',tGO,a,'m')
    note('gold line: measured nuclear masses, Atomic Mass Evaluation 2020',t,f1+.4,q('f1',3)+3.5)
def s_v2(t): # f2: a nucleus grows on its way down and sheds weight as light
    f2,g1=q('f2'),q('g1');r0=q('f2',2);steps=[(12,6),(16,8),(28,14),(56,26)];T=[r0-9,r0+.9,r0+2.4,r0+4.0]
    i=sum(t>=x for x in T)-1;w=0 if i==3 else ss(T[i+1]-.9,T[i+1],t);a,b=steps[i],steps[min(i+1,3)];X0_=pos(*a)*(1-w)+pos(*b)*w;X0_=gp(X0_[0],0)
    cx=float(kf(t,(f2-.4,66.),(r0,68),(r0+4.4,92),(g1,93)));cam=C3((cx+14,-38,17-.0*cx),(cx-1,4,4.6),38);terrain(cam,t);beads(cam,.9)
    s={12:.95,16:.95,28:.95,56:.72}[a[0] if w<.98 else b[0]];C=mini(cam,X0_,a[0],a[1],s,t,spin=-X0_[0]*.5)
    for k,x in enumerate(T[1:]): e=t-x;flash(cam,C,6,GO,1.0*np.exp(-max(e,0)*2.2)*(e>0));rays(cam,C,e,n=36,L=17,seed=k)
    A=win(t,q('f2',1)+.1,r0-.1);x,y=pr3(cam,C);A2_=win(t,q('f2',1)+1.2,r0-.1);text('each particle in this carbon nucleus',x+40,y-190,36,'i',tW,A2_,'m');text('0.9997',x+40,y-110,68,'im',tGL,A2_,'m')
    d=cam.R[2]*cam.f+cam.R[0]*430-cam.R[1]*-20;Pp=cam.pos+d/np.linalg.norm(d)*38
    if A>0: balls(cam,Pp[None],1.05,P2,a=A,emit=.45);halo(cam,Pp,2.6,PU*.35*A);px,py=pr3(cam,Pp);text('a proton alone',px,py-150,36,'i',tW,A,'m');text('1.0073',px,py-72,68,'im',tPU,A,'m')
    note('weights in atomic mass units; a neutron alone is 1.0087',t,q('f2',1)+.1,r0-.1)
    text('E = mc²',960,300,120,'c',tGO,win(t,q('f2',3)+.2,g1-.0,.4,.4),'m');text('weight lost leaves as energy',960,968,40,'i',tGO,win(t,r0+1.6,q('f2',3)+.2,.4,.3),'m')
def s_v3(t): # g1: the cliff
    g1,g2=q('g1'),q('g2');T0=q('g1',1)+.7;T2=T0+1.9;cam=C3(kf(t,(g1-.4,(72,-46,48)),(T0,(66,-50,46)),(T2,(64,-50,36)),(g2,(62,-46,32))),kf(t,(g1-.4,(27,2,37)),(T0,(29,2,34)),(T2,(35,1,20)),(g2,(35,1,19))),38);terrain(cam,t);beads(cam,.9)
    if t<T0:
        k=ss(T0-1.1,T0,t);o=np.array([[-3.,-.6],[-1.,-.2],[1.,-.6],[3.,-.2]])*(1.3*(1-k)+.42)*[1.25,.8]
        for j,(a,b) in enumerate(o): mini(cam,gp(24+a*.6,b),1,1,1.35,t)
    else:
        w=u(t,T0,T2)**1.7;x=24+(38.1-24)*(1-(1-w)**1.6) if w<1 else 38.1;P=gp(x,0);C=mini(cam,P,4,2,1.25,t,spin=(x-38.1)*1.1+.75)
        e=t-T0;flash(cam,C,5.5,GO,1.*np.exp(-e*1.6)*u(e,0,.05)+.5*(w<1));rays(cam,C,e,n=40,L=20)
        if 0<w: X=np.linspace(24,x,40);l=np.stack([X,0*X,hz(X,0*X)+1.2],1);line(cam(l)[0],GO*np.linspace(0,1,40)[:,None]*1.2*(1-ss(T2,T2+2,t)),5)
        e=t-T2;flash(cam,C,6,GO,1.1*np.exp(-max(e,0)*1.8)*(e>0));rays(cam,C,e,n=40,L=20,seed=4)
    tag(cam,Hy+[0,0,2.5],'hydrogen','',win(t,g1+.2,g2),-60);tag(cam,He+[0,0,3],'helium','',win(t,T2+.2,g2),-50,dx=150)
    a=win(t,q('g1',2)+.2,g2+.1)
    if a>0:
        p=pr3(cam,(31.5,-2.6,Hy[2]));b=pr3(cam,(31.5,-2.6,He[2]));arrow(p,b-p,np.array([1.,.75,.4])*1.2*a,4,28);text('0.7% lighter',p[0]-32,(p[1]+b[1])/2,54,'im',tGO,a,'r')
    text('this is what the Sun runs on',960,1000,40,'i',tW,win(t,q('g1',3),g2,.3,.3),'m')
def s_v4(t): # g2,g3: uranium side
    g2,g3,g4=q('g2'),q('g3'),q('g4');T0=q('g2',1)+.75;T2=T0+1.7;Ba,Kr=pos(141,56),pos(92,36)
    cam=C3(kf(t,(g2-.4,(158,-58,30)),(T0,(146,-54,25)),(g3-.2,(134,-50,22)),(g3+1.2,(120,-40,15)),(g4,(118,-38,14))),kf(t,(g2-.4,(134,4,6)),(T0,(132,2,5)),(g3-.2,(124,1,3)),(g3+1.2,(116.5,-4,3)),(g4,(116.5,-4,2.6))),36);terrain(cam,t,cut=-13.);beads(cam,.9)
    if t<T0: C=mini(cam,gp(Ur[0],0),235,92,.46+.02*np.sin(t*9)*ss(T0-1,T0,t),t)
    else:
        w=ss(T0,T2,t);r1=q('g3',0)+1.3
        for (A,Zi,Zf),P,lab in(((141,56,59),Ba,'barium'),((92,36,40),Kr,'krypton')):
            n=Zf-Zi;k=np.clip((t-r1)/(3.4/n),0,n-1e-6) if t>r1 else 0;i=int(k);fr=ss(.35,1,k-i);y=(1-fr)*(Zi+i-Zs[A])/A*KY+fr*(Zi+i+1-Zs[A])/A*KY
            q0=np.array([P[0],y,hz(P[0],y)]);X=Ur*(1-w)+q0*w;X[2]=hz(X[0],X[1])+4*np.sin(np.pi*w)*(w<1);C=mini(cam,X,A,Zi,.46,t,spin=y*.6+w*3)
            if t>r1:
                for j in range(n):
                    e=t-(r1+(j+.8)*3.4/n)
                    if 0<e<1.2: flash(cam,C,3.4,CY,.8*np.exp(-e*3.5));d=np.array([np.cos(j*2.1+A),-.4,1.1+.3*np.sin(j)]);l3(cam,C+d*e*14,C+d*(e*14+2.2),CY*(1-e/1.2)*2,3)
            else: tag(cam,C+[0,0,2],lab,'',win(t,T2,g3+.9,.3,.4),-55)
        e=t-T0;flash(cam,Ur+[0,0,2],8,GO,1.2*np.exp(-e*1.7)*u(e,0,.05));rays(cam,Ur+[0,0,2],e,n=40,L=20,seed=6)
    tag(cam,Ur+[0,0,4.5],'uranium','',win(t,g2+.2,T0+.1),-60)
    text('fission: about 1/8 of the energy of hydrogen fusion, per pound',960,980,40,'i',tW,win(t,q('g2',2)+.3,g3-.1,.4,.3),'m')
    text('radioactive decay: neutrons turn into protons, and electrons fly out',960,980,40,'i',tW,win(t,g3+1.4,g4-.05,.4,.3),'m')
def s_v5(t): # g4: iron
    g4,h1=q('g4'),q('h1');cam=C3(kf(t,(g4-.4,(112,-42,17)),(h1+.4,(97,-33,10))),(91.8,1,3.4),38);terrain(cam,t);beads(cam,.9);C=mini(cam,gp(Fe[0],0),56,26,.95,t)
    flash(cam,C,7,(1.,.55,.2),.22);tag(cam,C+[0,0,3],'iron','',win(t,g4+.7,h1),-60)
    for s,l,a,x1 in((-1,'splitting: uphill',win(t,q('g4',1)+.1,h1),pos(26,12)[0]),(1,'joining iron to iron: uphill',win(t,q('g4',2)+.1,h1),106.)):
        X=np.linspace(Fe[0]+s*5,x1,40);n=max(2,int(40*ss(0,1,a)));L=cam(np.stack([X,0*X-1,gaussian_filter1d(hz(X,0*X),5)+3.2],1))[0]
        if a>0: line(L[:n],np.array([1.,.32,.16])*1.5*a,4.5);d=L[n-1]-L[max(n-3,0)];arrow(L[n-1]-d*.2,d/np.linalg.norm(d)*34,np.array([1.,.32,.16])*1.5*a,4.5,30);xy=L[len(L)//2+4];text(l,xy[0],xy[1]-60,42,'im',(1.,.68,.55),a,'m')
    text('nuclear ash',960,968,40,'i',tW,win(t,q('g4',3)+.3,h1,.4,.3),'m')
# ---- h: barriers
def tr(b,v0,n=1200): # real two-body Coulomb path (relative coordinate), units: contact distance = 1.24, turn-round set by v0
    dt=.01;x=np.array([14.,b]);v=np.array([-v0,0.]);o=[]
    for _ in range(n): r=np.linalg.norm(x);a=x/r**3*9.;v=v+a*dt;x=x+v*dt;o.append(x.copy())
    return np.array(o)
TR=tr(.22,2.5)
_rm=np.linalg.norm(TR,axis=1);IM=int(_rm.argmin())
def hill(rr,x0,y0,sx,sy,a,upto=None): # push hill with a drop into the glue at touching distance
    rr=np.asarray(rr,float);V=np.where(rr>1.24,1.24/rr,0);w=ss(1.05,1.45,rr);V=np.where(rr<1.45,(1.24/1.45)*w-1.1*(1-w),V);return np.stack([x0+rr*sx,y0-V*sy],-1)
def s_push(t):
    h1,h2=q('h1'),q('h2');bg(t,1.,(.02,.012,.03),(.09,.035,.05));cam=Cam((16,1,0),(0,-.8,0),36)
    Ts=q('h1',1)+.3;per=2.75;j=int(max(0,(t-Ts)//per));tt=max(0,t-Ts-j*per) if t>Ts else 0;i=int(np.clip(IM-(1.35-tt)*(330),0,len(TR)-1)) if t>Ts else max(0,IM-445)
    x=TR[i];x=x*np.array([1,(-1)**j]);al=1.
    Y=np.array([[0,x[1]/2+1.6,x[0]/2],[0,-x[1]/2+1.6,-x[0]/2]]);cl(cam,Y,[1,1],ao=False,a=ss(h1-.2,h1+.6,t));r=np.linalg.norm(x);k=min(1,(2.2/r)**2)
    d=(Y[0]-Y[1])/r;arrow(pr3(cam,Y[0]+d*.8),(cam(Y[0]+d*(.8+3*k))[0]-cam(Y[0]+d*.8)[0]),PU*1.5,5,26);arrow(pr3(cam,Y[1]-d*.8),(cam(Y[1]-d*(.8+3*k))[0]-cam(Y[1]-d*.8)[0]),PU*1.5,5,26)
    a=win(t,Ts-.2,h2+.2);G=np.linspace(.5,13.5,300);x0,y0,sx,sy=420,880,82,230;L=hill(G,x0,y0,sx,sy,a);line(L,np.array([.75,.8,.95])*a*.8,3.2);fill(L,np.stack([L[:,0],np.full(300,1080.)],-1),np.array([.020,.022,.045])*a,.86*a)
    p=hill(np.array([min(r,13.4)]),x0,y0,sx,sy,a)[0];dots([[p[0],p[1]-15]],15,PU*a*1.6,3,a);dots([[p[0],p[1]-15]],55,PU*a*.4)
    text('the push: a hill to climb',L[60][0]+70,L[60][1]-70,30,'i',tPU,a);text('glue',x0+1.0*sx-20,y0+150,28,'i',tGL,a,'m');text('distance between the two protons',x0+7.8*sx,y0+130,26,'i',tG,a,'m')
def s_core(t):
    h2,h3=q('h2'),q('h3');k=ss(h2-.2,h2+.6,t);Tf=q('h2',1)+2.95
    fog(t*1.6,.34,(.55,.13,.02),(1.5,.72,.22),1.);r=np.random.default_rng(5);n=70;P=r.uniform(-1,1,(n,3))*[9,9,15];V=r.normal(size=(n,3))*8;L=np.array([10,10,16.])
    X=((P+V*(t-h2)+L)%(2*L))-L;X=X[(np.linalg.norm(X[:,1:],axis=1)>2.6)|(X[:,0]<-3)];cam=Cam((17,0,0),(0,-1.6,0),36);cl(cam,X,np.ones(len(X),bool),ao=False,k=.8)
    e=Tf-t;d=1.24+ (abs(e)*3.2 if e>.42 else 1.35 if e>0 else 0);d=min(d,14)
    if e<=.42 and e>0: d=2.6
    zz_=np.array([[0,0,d/2],[0,0,-d/2]]);gh=1. if e>0 else 1.
    halo(cam,zz_,2.2,np.array([1.,.75,.4])*.8);cl(cam,zz_,np.array([1,1 if e>0 else 0],bool),ao=False,emit=.25+.5*(0<e<.42))
    if 0<e<.42: c=np.array([[0,0,1.24/2],[0,0,-1.24/2]]);balls(cam,c,.62,P2,a=.25+.35*np.sin(t*40)**2,emit=.6)
    if e<0: flash(cam,(0,0,0),5,(1,.85,.6),1.0*np.exp(e*2.)*u(-e,0,.05));rays(cam,np.zeros(3),-e,n=44,L=14)
    text('the core of the Sun: 15 million °C',960,120,42,'im',tW,win(t,h2+.2,h3-.2),'m');text('quantum tunnelling: a tiny chance to slip through the hill',960,190,40,'i',tW,win(t,q('h2',1)+1.75,Tf+.1,.4,.3),'m');text('one of them turns into a neutron, and they stick',960,190,40,'i',tW,win(t,Tf+.35,h3+.1,.3,.3),'m')
    a=win(t,h2+.3,h3-.0);x0,y0,sx,sy=420,900,82,230;G=np.linspace(.5,13.5,300);L=hill(G,x0,y0,sx,sy,a);fill(L,np.stack([L[:,0],np.full(300,1080.)],-1),np.array([.018,.010,.010])*a,.93*a);line(L,np.array([1.,.85,.6])*a*.8,3.2)
    rt=2.6;yt=y0-1.24/rt*sy
    if e>=.42: p=hill(np.array([min(d,13.4)]),x0,y0,sx,sy,a)[0]
    elif e>0: v=1-e/.42;p=np.array([x0+(rt+(1.12-rt)*v)*sx,yt])
    else: v=ss(0,.35,-e);p=np.array([x0+1.0*sx-10,yt+(1062-yt)*v])
    b=win(t,Tf-1.6,h3,.4,.4)
    for k in range(6): xa=x0+(1.2+(rt-1.2)*(k+.15)/6)*sx;line([[xa,yt],[xa+(rt-1.2)/6*sx*.6,yt]],GL*b*1.3,2.6)
    dots([p-[0,15]],15,PU*a*1.7,3,a);dots([p-[0,15]],55,PU*a*.5)
    text('through the hill, not over it',x0+rt*sx+40,yt-50,34,'i',tGL,b);note('hill not to scale: the real one is far taller',t,h2+.4,h3)
NK=np.array([141,142,143])
def s_chain(t):
    h3=q('h3');bg(t,1.);Tn=q('h3',1)+1.5;Tc=q('h3',2)+2.25;E=q('i1')
    # neutron arrives, joins (index 143 is the visitor)
    zc=kf(t,(h3-.4,24.),(Tn,22.),(Tc,22.),(Tc+1.2,44.),(Tc+3.,105.),(E,150.));cam=Cam((zc,zc*.10,0),(0,0,0),36)
    f=60.*0+float(kf(t,(Tn,0),(Tn+.01,0))) if t<Tn else (t-Tn)*(CUT/(Tc-Tn)) if t<Tc else CUT+(t-Tc)*42
    if t<Tc+.0 or True:
        m=np.arange(236)!=143 if t<Tn else np.ones(236,bool);X=fisX(f);cl(cam,X[m],PRU[m])
    if t<Tn: S=np.array([1.2,1.5,4.9]);d=FIS[0][143]*0+np.array([2.6,1.4,3.]);w=u(t,q('h3',1)-.1,Tn);p=S*3*(1-w)+d*w;balls(cam,p[None],.62,N2*1.2,emit=.5,a=ss(0,.1,w));halo(cam,p,1.8,N2*.9*ss(0,.1,w));l3(cam,p,p+(S*3-d)/np.linalg.norm(S*3-d)*3,N2*1.4,3,ss(0,.1,w));_n=pr3(cam,p);text('slow neutron',_n[0],_n[1]-62,36,'i',(.6,.78,1.),win(t,q('h3',1)+.05,Tn-.05,.25,.25),'m')
    e=t-Tn
    if 0<e: flash(cam,FIS[0][143],3,CY,.8*np.exp(-e*3))
    e=t-Tc
    if e>0:
        flash(cam,(0,0,0),9,GO,1.3*np.exp(-e*1.7)*u(e,0,.05));rays(cam,np.zeros(3),e,n=40,L=24)
        # chain: each split sends 3 neutrons; those that meet a nucleus split it
        a0=ss(.5,1.6,e)
        for (g,P0,P1,M,s) in CH:
            t0=Tc+.12+g*1.05;t1=t0+1.05;w=u(t,t0,t1)
            if t<t1+.0: cl(cam,(FIS[0]@M.T)+P1,PRU,a=a0)
            else: split_mini(cam,t,t1+.12,O=P1,M=M,start=100,sp=60)
            if 0<w<1: p=P0*(1-w)+P1*w;balls(cam,p[None],.8,N2*1.3,emit=.8);halo(cam,p,4,N2*1.1);l3(cam,p,p-(P1-P0)*.12*(w>.12),N2*1.6,3)
        text('chain reaction',960,170,54,'c',tW,win(t,q('h3',4)-.1,E-.0,.4,.3),'m')
    note('spacing not to scale: real nuclei sit tens of thousands of widths apart',t,Tc+1.2,E-.1)
def _tree():
    r=np.random.default_rng(12);out=[];used=[np.zeros(3)];front=[(np.zeros(3),None)]
    for g in range(3):
        nf=[]
        for P0,_ in front:
            k=0;tries=0
            while k<(3 if g==0 else 2) and tries<4000:
                tries+=1;d=r.normal(size=3)*[.35,1,1.4];d/=np.linalg.norm(d)
                if g and d@P0/np.linalg.norm(P0)<.25: continue
                P=P0+d*r.uniform(22,28)*(1+.12*g);P[0]=np.clip(P[0],-22,8)
                if min(np.linalg.norm((P-u_)*[.5,1,1]) for u_ in used)<14: continue
                used.append(P);a=r.normal(size=3);out.append((g,P0,P,rot(a,r.uniform(0,6)),0));nf.append((P,None));k+=1
        front=nf
    return out
CH=_tree()
# ---- i: who carried it up
def s_star(t):
    i1=q('i1',2);E=q('i2');Tc=q('i1',3)+.55;bg(t,.8);c=ss(Tc-.05,Tc+.55,t);k=1-ss(Tc+.8,Tc+1.4,t);R0_=430
    if k>0:
        ps=1+.008*np.sin(t*5)
        sunp(t*2,R0_*ps*(1-.10*c),(0,0),k,.22)
        cen=[[960,540]]
        for r_,col in((.86,(.20,.030,.006)),(.70,(.36,.075,.010)),(.55,(.55,.16,.02)),(.42,(.75,.34,.06)),(.31,(.80,.62,.30))): dots(cen,R0_*r_*ps*(1-.35*c),np.array(col)*k,3,k)
        rc=R0_*.20*(1-.86*c);X=B56/np.linalg.norm(B56,axis=1).max();dots(cen,rc*1.25,np.array([.012,.012,.02])*k,3,k);cam=Cam((10,0,0),(0,0,0),36);s=rc/540*10*np.tan(np.radians(18))
        balls(cam,np.zeros((1,3)),s*1.15,np.array([.17,.145,.16])*(1+3*c),a=k,emit=.15+.8*c,seed=.4)
        if c>0: 
            for j in range(3): a=np.linspace(0,6.2832,90);rr=R0_*(1.0-.75*((t-Tc)*1.6+j/3)%1*1.);line(np.stack([960+rr*np.cos(a),540+rr*np.sin(a)],-1),np.array([1.,.8,.5])*.6*k*(1-abs(1-2*((t-Tc)*1.6+j/3)%1)),2.5)
        text('a giant star, near its end',960,120,44,'c',tW,win(t,i1+.2,Tc),'m');text('iron core',1130,720,30,'i',tW,win(t,i1+.8,Tc-.0,.4,.2));line([[1122,706],[1010,590]],np.array([.7,.75,.85])*win(t,i1+.8,Tc,.4,.2),1.4)
        text('cutaway, not to scale',1860,1045,25,'i',(.75,.79,.86),.95*win(t,i1+.3,Tc),'r')
    b=1-k
    if b>0: # iron nuclei broken into loose particles
        T0=Tc+1.75;cam=Cam((26,2,0),(0,0,0),36);r=np.random.default_rng(2);fog(t,.12*b*(1+1.2*np.exp(-max(t-T0,0)*2)*(t>T0)),(.25,.10,.30),(.9,.55,.35),1.);e=max(0,t-T0)
        for O,sd in(((0,0,0),1),((-9,4.5,9),2),((-7,-5,-9.5),3),((-13,5.5,-7),4),((-12,-6.5,7),5)):
            d=np.random.default_rng(sd).normal(size=(56,3))*.6+B56*.7;X=B56@rot((sd,1,.3),t*.6+sd).T+O+d*e*2.4;cl(cam,X,p56,a=b)
        flash(cam,(0,0,0),12,(1.,.8,.6),.45*np.exp(-e*2)*(e>0));text('iron, smashed into protons and neutrons',960,968,40,'i',tW,win(t,T0+.1,E,.3,.3),'m')
def s_up(t): # back up the cliff
    a=q('i1',3)+3.55;E=q('i2');cam=C3(kf(t,(a-.3,(104,-60,24)),(E+.3,(78,-64,44))),kf(t,(a-.3,(66,2,12)),(E+.3,(42,2,26))),40);terrain(cam,t);w=ss(a+.1,E-.35,t);pu=np.exp(-((np.arange(238)-55*(1-w)**2.2)/(2+8*(1-w)))**2);beads(cam,.9,pulse=pu)
    x=Fe[0]*(1-w)+24*w;r=np.random.default_rng(1)
    for j in range(9): xx=max(24.,min(91.8,x+3.2*(j-4)*(1-w)+.7*(j-4)*w)) ;P=gp(max(18,xx),(-1)**j*(j%3)*1.1);C_=P+[0,0,.55];balls(cam,C_[None],.55,P2 if j%2 else N2,emit=.5)
    tag(cam,Fe,'iron','',win(t,a,E),-60);text('gravity pays the bill',960,980,40,'i',tW,win(t,a+.6,E,.3,.3),'m')
def s_ns(t): # neutron-star collision, then neutrons pile up
    i2=q('i2');E=q('i3');Tm=i2+3.1;bg(t,.7)
    ST=np.random.default_rng(3);sxy=ST.random((260,2))*[1920,1080];a=win(t,i2-.3,Tm+1.7,.5,.5);dots(sxy,ST.uniform(1.5,3.2,260),np.array([.8,.85,1.])*ST.random(260)[:,None]**3*a*1.4)
    if a>0:
        D=250*np.clip((Tm-t)/3.4,0,1)**.25 if t<Tm else 0;ph=-26*np.clip(Tm-t,0,9)**.625;c=np.array([960,520.]);v=np.array([np.cos(ph),.42*np.sin(ph)])*D
        if t<Tm:
            for s in(1,-1):
                p=c+s*v;dots([p],150,np.array([.25,.42,1.])*.5*a);dots([p],40,np.array([.75,.86,1.])*1.5*a,3,a);
                ph2=ph-np.linspace(0,1.1,30);line(np.stack([c[0]+s*np.cos(ph2)*D,c[1]+s*.42*np.sin(ph2)*D],-1),np.array([.35,.55,1.])*np.linspace(.8,0,30)[:,None]*a,8*np.linspace(1,.2,30))
        else:
            e=t-Tm;r=np.random.default_rng(8);n=900;d=r.normal(size=(n,2));d/=np.linalg.norm(d,axis=1)[:,None];s=r.uniform(.15,1,n)**.7;P=c+d*(s*e**.75*520)[:,None]*[1,.8];dots(P,r.uniform(6,26,n),np.stack([np.full(n,1.),.35+.3*s,.12+.6*s],1)*.55*np.exp(-e*.9)*a);dots([c],760,np.array([1.,.55,.35])*.9*np.exp(-e*2.2)*a);dots([c],300,np.array([.7,.8,1.])*1.5*np.exp(-e*1.2)*a)
        text('two dead stars collide',960,130,44,'c',tW,win(t,i2+1.6,Tm+1.5),'m');text('artist’s view, not to scale',1860,1045,25,'i',(.75,.79,.86),.95*win(t,i2+1.6,Tm+1.5),'r')
    b=ss(Tm+1.3,Tm+1.9,t)
    if b>0:
        T0,T1_=Tm+1.5,E-1.5;w=u(t,T0,T1_);n0=56;n=int(56+179*w**1.2);o=np.argsort(np.linalg.norm(UX,axis=1));z=17+5*w;cam=Cam((z,2,0),(0,0,0),36);X=UX[o][:n];cl(cam,X,PRU[o][:n],a=b)
        m=o[n:min(n+26,235)]
        if len(m): h=np.linspace(0,1,len(m));dirs=UX[m]/np.linalg.norm(UX[m],axis=1)[:,None];Y=UX[m]+dirs*(h[:,None]*9+.4);cl(cam,Y,np.zeros(len(m),bool),a=b*(1-h)**.5,ao=False)
        text('loose neutrons pile on; some then turn into protons',960,968,40,'i',tW,win(t,Tm+2.0,E-.9,.4,.3),'m')
def s_stuck(t): # uranium stuck partway, then finishing the fall
    a=q('i2',0,1)-1.5;i3=q('i3');J=q('j1');T0=i3+1.55
    if t<i3+2.9:
        cam=C3(kf(t,(a,(166,-62,34)),(i3+3,(140,-60,24))),kf(t,(a,(120,4,6)),(i3+3,(118,2,4))),38);terrain(cam,t,cut=-13.);beads(cam,.9)
        if t<T0: mini(cam,gp(Ur[0],0),235,92,.62,t)
        else:
            w=u(t,T0,T0+2.2)
            for A,s in((141,1),(92,-1)): P=pos(141,59) if A==141 else pos(92,40);w_=ss(0,1,w);X=Ur*(1-w_)+P*w_;y=(-5*s if A==141 else -2)*np.sin(np.pi*w_)*.6;mini(cam,gp(X[0],y),A,60,.62,t,spin=X[0]*.5)
            e=t-T0;flash(cam,Ur+[0,0,2],8,GO,1.2*np.exp(-e*1.7)*u(e,0,.05));rays(cam,Ur+[0,0,2],e,n=40,L=20,seed=6)
        tag(cam,Ur+[0,0,6],'uranium, stuck partway down','',win(t,a+.3,T0),-60,dx=-90)
def s_pellet2(t):
    a=q('i3')+2.6;z=float(kf(t,(a-.4,6.2),(q('j1')+.6,3.6)));h=.5/z;c=np.clip((.4085,.325),h,1-h);img('plate/coal.png',1.,z,tuple(c),.80)
    text('this uranium is older than the Earth',960,985,40,'i',tW,win(t,a+.5,q('j1')+.1,.5,.4),'m');return
    k=.5+.5*np.sin(t*2);x,y=960+(.4085-c[0])*z*1920,540-(.32-c[1])*z*1080;blob(x,y,95,120,np.array([1.,.55,.22])*.30*win(t,a,q('j1')+.4,.8,.5))
# ---- j: recap
def s_end(t):
    j1,j2=q('j1'),q('j2');s1=q('j1',1);s2=q('j1',2);cam=C3(kf(t,(j1-.4,(88,-132,38)),(j2,(94,-118,33)),(DUR,(98,-104,29))),kf(t,(j1-.4,(84,8,14)),(DUR,(88,8,13))),36);terrain(cam,t)
    n=np.arange(238);p=np.zeros(238);c0=55.
    for T,s in((s1+2.2,0),(s2+2.2,1),(j2+1.6,2)):
        for r in range(1 if s<2 else 4):
            w=(t-T-r*1.6)/1.9
            if 0<w<1:
                e=ss(0,1,w);xl=xs(1)+(Fe[0]-xs(1))*e;xr=xs(235)+(Fe[0]-xs(235))*e;X=BEAD[:,0];f=np.sin(np.pi*w)**.4
                if s in(0,2): p+=f*np.exp(-((X-xl)/2.6)**2)
                if s in(1,2): p+=f*np.exp(-((X-xr)/2.6)**2)
    beads(cam,.95,pulse=np.clip(p,0,1.2))
    C=mini(cam,gp(Fe[0],0),56,26,.8,t);flash(cam,C,8,(1.,.6,.25),.18+.35*ss(j2+3,j2+5,t))
    o=1-ss(DUR-1.8,DUR-1.,t)*0
    x,y=560,250;L=win(t,s1,j2+3.9,.5,.8);text('small: short of glue',x,y-40,48,'im',tGL,L,'m');text('joining releases energy',x,y+12,36,'i',tW,win(t,s1+2.2,j2+3.9,.5,.8),'m')
    x,y=1500,330;L=win(t,s2,j2+3.9,.5,.8);text('giant: too much push',x,y-40,48,'im',tPU,L,'m');text('splitting releases energy',x,y+12,36,'i',tW,win(t,s2+2.2,j2+3.9,.5,.8),'m')
    tag(cam,C+[0,0,3],'iron','',win(t,j2+1.,DUR-.6,.5,.6),-60)
# ================================================================= timeline: (start, end, scene, fade-in, fade-out)
Q=q;up=Q('i1',3)+3.55
TL=[(0,A2+1.35,s_pellet,.8,.45),(A2+.95,A3+.15,s_split1,.4,.4),(A3-.2,A4+.05,s_sun,.45,.4),(A4-.3,T1+.5,s_both,.4,.4),(T1+.2,Q('b1')+.15,s_title,.6,.6),(Q('b1')-.35,Q('c1')+.05,s_forces,.5,.4),
(Q('c1')-.3,Q('d1')+.1,s_small,.4,.4),(Q('d1')-.25,Q('e1')+.05,s_big,.4,.5),(Q('e1')-.3,Q('f1')+.35,s_e,.4,.9),(Q('f1')-.55,Q('f2')+.35,s_v1,.9,.6),(Q('f2')-.25,Q('g1')+.05,s_v2,.6,.5),(Q('g1')-.4,Q('g2')+.05,s_v3,.5,.5),(Q('g2')-.4,Q('g4')+.05,s_v4,.5,.5),(Q('g4')-.4,Q('h1')+.15,s_v5,.5,.5),
(Q('h1')-.3,Q('h2')+.2,s_push,.5,.5),(Q('h2')-.25,Q('h3')+.05,s_core,.5,.5),(Q('h3')-.35,Q('i1')+.35,s_chain,.4,.6),(Q('i1')-.1,Q('i1',2)+.15,None,.5,.4),(Q('i1',2)-.2,up+.1,s_star,.4,.3),(up-.2,Q('i2')+.15,s_up,.4,.5),(Q('i2')-.3,Q('i2',0,1)-1.1,s_ns,.4,.4),(Q('i2',0,1)-1.5,Q('i3')+2.95,s_stuck,.4,.5),(Q('i3')+2.5,Q('j1')+.2,s_pellet2,.5,.5),(Q('j1')-.3,DUR+1,s_end,.6,.1)]
def s_hillq(t): # question on the slope
    a=Q('i1')-.1;cam=C3(kf(t,(a,(158,-56,20)),(a+4.5,(150,-60,24))),(126,2,7),40);terrain(cam,t);beads(cam,.9);C=mini(cam,gp(Ur[0],0),235,92,.62,t);text('gravity',960,200,64,'c',tW,win(t,Q('i1',1)+.05,a+4.2,.3,.3),'m')
TL=[(a,b,s or s_hillq,c,d) for a,b,s,c,d in TL]
XF=Pass('uniform sampler2D s;uniform float k;void main(){o=vec4(texture(s,uv).rgb*k,1);}');_a=tex(W,H);_af=ctx.framebuffer([_a])
def frame(t):
    act=[x for x in TL if x[0]<=t<x[1]] or [TL[-1]];W_=[max(.001,min(ss(a,a+fi,t) if a>0 else ss(-.01,fi,t),1-ss(b-fo,b,t))) for a,b,_,fi,fo in act];tot=max(sum(W_),1.) if len(act)>1 else 1.
    if len(act)>1: tot=sum(W_)
    first=True;Qs=[]
    ctx.disable(moderngl.BLEND);_af.use();ctx.clear(0,0,0,1)
    for (a,b,s,fi,fo),w in zip(act,W_):
        QT.clear();begin();s(t);k=w/tot;Qs+=[(*x[:6],x[6]*(k if len(act)>1 else w)**.8,*x[7:]) for x in QT]
        _af.use();ctx.enable(moderngl.BLEND);ctx.blend_func=(moderngl.ONE,moderngl.ONE);XF(_af,s=hdr,k=float(k if len(act)>1 else w))
    ctx.disable(moderngl.BLEND);XF(fb,s=_a,k=1.);QT.clear();QT.extend(Qs)
    fo=1-ss(DUR-1.3,DUR-.1,t);finish(int(t*FPS),1.,fo);[QT.__setitem__(i,(*x[:6],x[6]*fo,*x[7:])) for i,x in enumerate(QT)];flush()
