from core import *
from clock import ut,temp
TAU=2*np.pi
SA=np.load('cache/A.npz');PA,TR,UA,tSA=SA['P'],SA['T'],SA['u'],float(SA['t0'])
SB=np.load('cache/B.npz');PB,tB,DEC,T4,FL,GRP,FAILS=SB['P'],float(SB['t0']),SB['dec'],SB['T4'],SB['fl'],SB['grp'],SB['fails']
RGB=np.array([[1.,.16,.10],[.14,.95,.30],[.16,.38,1.]])
rg=np.random.default_rng(11)
def fin(t,a,b,i=.6,o=.6): return win(t,a,b,i,o)
def lab(s,x,y,k,sz=30,col=tW,f='im',anc='m',tr=0): text(s,x,y,sz,f,col,k,anc,tr)
# ---------------- HUD
def fmt(u):
    if u<1e-3: n=u*1e6;return f'{n:.0f} millionths of a second'
    if u<.95: return f'{u:.3f} second'
    if u<1.05: return '1 second'
    if u<59.5: return f'{u:.0f} seconds'
    if u<3600: s=int(round(u));return f'{s//60} min {s%60:02d} s'
    if u<3.156e7*1000: y=u/3.156e7;return f'{u/3600:.0f} hours' if u<172800 else f'{u/86400:,.0f} days' if y<2 else f'{y:,.0f} years'
    y=u/3.156e7;return f'{y/1e6:.0f} million years' if y>=1e6 else f'{float(f"{y:.2g}"):,.0f} years'
def fT(T):
    if T>=9.95e11:return f'{T/1e12:.1f} trillion °C'
    if T>=9.95e8:return f'{T/1e9:.0f} billion °C' if T>9.5e9 else f'{T/1e9:.1f} billion °C'
    return f'{round(T/1e7)*10:.0f} million °C'
def hud(t):
    k=win(t,q('b1',0)-.2,q('b2',0)-.05,.6,.1)+win(t,q('b3',0)+1.4,q('e1',2,1)+.6,.8,.6)+win(t,q('f1',0),q('h1',0)+.2,.6,.6)+win(t,q('i1',0),q('i1',4,1)+.6,.6,.6)
    if k<=0:return
    u=ut(t);text('TIME SINCE THE BIG BANG',90,92,20,'im',tG,k,tr=3);text(fmt(u),90,146,46,'im',tW,k)
    T=temp(u)
    if T>0:
        text('TEMPERATURE',1830,92,20,'im',tG,k,'r',tr=3);text(fT(T),1830,146,46,'im',tP,k,'r')
        f=np.clip((np.log10(T)-8.4)/(12.35-8.4),0,1);x0,x1=1530.,1830.;line(np.linspace([x0,172],[x1,172],4),np.array([.09,.09,.11])*k,2);xs=np.linspace(0,f,30);line(np.stack([x0+(x1-x0)*xs,0*xs+172],1),(PR*(1-xs[:,None])+HOT*1.6*xs[:,None])*k,2.6)
# ---------------- glass
DUST=rg.random((70,5))
def dust(t,k):
    x=(DUST[:,0]*1920+t*(6+14*DUST[:,2])*(1 if 1 else 1))%1920;y=(DUST[:,1]*1080-t*(3+9*DUST[:,3]))%1080;r=2+9*DUST[:,4]**3
    dots(np.stack([x,y],1),r,np.array([1.,.75,.5])[None]*(k*.10*(.3+.7*np.abs(np.sin(t*.5+DUST[:,2]*9))))[:,None]*(3/r[:,None])**.8,3)
WC=(.5,.50)
def s_glass0(t):
    d=q('a2',0)+.1;z=float(np.exp(kf(t,(0,0),(d-.2,np.log(1.09)),(d+1.9,np.log(9.)))))
    k=1-ss(d+1.0,d+1.8,t)
    if t>d+1.9:return
    c=(.5,.5-.045*(1-1/z));img('glass/wide.jpg',ss(0,1.2,t)*k,z,c);u=ss(2.2,3.4,z)*k
    if z>2.2: img('glass/x4.jpg',u,z/4,(.5,.5+(c[1]-.5)*4))
    dust(t,k*ss(0,1.5,t)*(1-ss(d,d+.8,t)))
# water molecules: real geometry (0.957 A, 104.5 deg)
NW=150;wp=(rg.random((NW,3))*2-1)*np.array([15,8.5,9.]);wp[:,2]-=2
for _ in range(60):
    d=wp[:,None]-wp[None];D=np.sqrt((d**2).sum(-1))+np.eye(NW)*9;wp+=(d/D[...,None]*np.maximum(3.0-D,0)[...,None]).sum(1)*.25
wax=rg.standard_normal((NW,3));wax/=np.linalg.norm(wax,axis=1,keepdims=True);wb=np.cross(wax,rg.standard_normal((NW,3)));wb/=np.linalg.norm(wb,axis=1,keepdims=True);wph=rg.random((NW,4))*TAU
wp[0]=(0,0,3.4)
def rot(v,ax,th): c,s=np.cos(th)[:,None],np.sin(th)[:,None];return v*c+np.cross(ax,v)*s+ax*(ax*v).sum(1,keepdims=True)*(1-c)
def s_water(t):
    a,b=q('a2',0)+1.0,q('a3',1)+.6;w=win(t,a,b,1.,.6)
    if w<=0:return
    th=.35*np.sin(t*.8+wph[:,0])*2+wph[:,1]+t*.25;e1=rot(wb,wax,th);e2=np.cross(wax,e1);h=np.radians(52.25)
    P=wp+.22*np.stack([np.sin(t*1.1+wph[:,1]),np.sin(t*.9+wph[:,2]),np.sin(t*1.3+wph[:,3])],1);P[0]=wp[0]
    H1=P+.957*(np.cos(h)*e1+np.sin(h)*e2);H2=P+.957*(np.cos(h)*e1-np.sin(h)*e2)
    zo=ss(q('a2',1)-.3,q('a2',1)+2.4,t);tg=P[0]*(1-zo)+H1[0]*zo
    pos=np.array([2.6*np.sin(t*.1-1),1.2,15.5])*(1-zo)+(H1[0]+np.array([.5,.25,2.1]))*zo;cam=Cam(pos,tg,38);foc=np.linalg.norm(pos-tg)
    fog(t*.6,.045*w,(.02,.10,.22),(.10,.32,.55))
    hi=ss(q('a2',0)+1.5,q('a2',0)+2.4,t)
    ALL=np.concatenate([P,H1,H2]);R=np.r_[np.full(NW,.70),np.full(2*NW,.48)];col=np.concatenate([np.tile([.75,.05,.04],(NW,1)),np.tile([.62,.68,.78],(2*NW,1))]);col[:NW]*=(1-.55*hi)
    em=np.r_[np.zeros(NW),np.full(2*NW,.35*hi)];sh=np.zeros(3*NW);sh[NW]=zo
    balls(cam,ALL,R,col,w,shell=sh,emit=em,focus=foc,ap=.05+.02*zo)
    if zo>.02: halo(cam,H1[0],.32,PR*.7*w*zo);balls(cam,H1[0],.032,PR,w*zo,emit=1.5)
    lab('HYDROGEN',960,930,fin(t,q('a2',0)+1.5,q('a2',1)+.2,.4,.4),34,tW,tr=6);lab('nucleus of a hydrogen atom: a proton',960,900,fin(t,q('a2',1)+2.2,q('a3',1)+.1),30,tP);lab('(drawn thousands of times too large)',960,942,fin(t,q('a2',1)+2.2,q('a3',1)+.1),22,tG,'i')
# ---------------- title
TF=np.random.default_rng(8).random(1400);st3=rg.standard_normal((1400,3));st3/=np.linalg.norm(st3,axis=1,keepdims=True)
def s_title(t):
    a=q('a3',1)+.4;e=q('b2',0)-.05;w=win(t,a,e+.03,.5,.05)
    if w<=0:return
    v=ss(a,a+2.2,t);rad=np.exp(-(t-a)*0)*(1.4+((np.arange(1400)*.618+ -(t-a)*.55)%1)*16);p=st3[:,:2]/np.abs(st3[:,2:3]+1e-3)*.0
    ang=np.arange(1400)*2.39996;f=(TF-(t-a)*(.32*(1-ss(a+2.0,e,t)*.4)))%1;r=1150*f**1.6+6;xy=np.stack([960+r*np.cos(ang),540+r*np.sin(ang)],1);r2=1150*np.minimum(f+.045,1.02)**1.6+6
    x2=np.stack([960+r2*np.cos(ang),540+r2*np.sin(ang)],1);c=np.array([.55,.68,1.])[None]*(w*(.05+.9*f)*np.minimum(1,(1-f)*8))[:,None]*.55;line(np.stack([xy,x2],1),np.stack([c,c*.0],1),.8)
    blob(960,540,60,60,HOT*w*(.10+.5*ss(e-1.2,e,t)))
    k=win(t,a+.7,q('b1',0,1)+.3,.8,.5);text('The First Three Minutes',960,560,128,'cb',tW,k,'m')
def s_glare(t):
    a=q('b2',0)-.05;k=float(ss(a,a+.10,t)*(1-ss(q('b3',0)+.1,q('b3',0)+2.6,t)))
    if k<=0:return
    raw(np.concatenate([np.array([[0,0],[1920,0],[0,1080],[0,1080],[1920,0],[1920,1080]],float),np.tile([.50*k,.76*k,1.*k*2.1,min(1,k*1.4),0,0],(6,1))],1),0)
# ---------------- quark soup -> threes -> antimatter
def atA(t): x=np.clip((t-tSA)*30,0,len(PA)-1.001);i=int(x);f=x-i;return PA[i]*(1-f)+PA[i+1]*f,UA[i]*(1-f)+UA[i+1]*f
NT=len(TR);cr=np.random.default_rng(5);isn=cr.permutation(NT)%2==1;anti=np.zeros(NT,bool)
_C0=atA(q('d1',1))[0][TR].mean(1);_o=np.argsort((_C0**2).sum(1));anti[_o[1::2]]=True
# annihilation pairs: same species preferred, nearest first
def pairs():
    m=[i for i in _o if not anti[i]];an=[i for i in _o if anti[i]];C=atA(q('d1',2)+2.2)[0][TR].mean(1);out=[]
    while an and len(m)>1:
        d=((C[m][:,None]-C[an][None])**2).sum(-1);i,j=np.unravel_index(d.argmin(),d.shape);out.append((m.pop(i),an.pop(j)))
    return out
PAIR=pairs();
for i,j in PAIR: isn[j]=isn[i]
hero=int(np.argmin([np.linalg.norm(atA(q('d1',2)+1.5)[0][TR[i]].mean(0)-np.array([0,0,1.5])) for i,j in PAIR]));PAIR.insert(0,PAIR.pop(hero))
Td=[q('d1',2)+2.7]+list(np.sort(q('d1',2)+3.6+rg.random(len(PAIR)-1)**1.0*3.4))
def rays(xy,k,L,n=2,seed=0,col=LI):
    r=np.random.default_rng(int(seed)+77);a=r.random()*TAU
    for i in range(n):
        d=np.array([np.cos(a+np.pi*i),np.sin(a+np.pi*i)]);line(np.linspace(xy+d*L*.25,xy+d*L,12),col[None]*k*np.sin(np.linspace(.1,3.04,12))[:,None],2.4)
def s_soup(t):
    w=win(t,q('b3',0)-.4,q('d2',0)+1.2,.4,1.2)
    if w<=0:return
    P,u=atA(t);sc=kf(t,(q('b5',0),.80),(q('b5',4,1),1.12));P=P*sc
    C=P[TR].mean(1)
    zoom=ss(q('b3',0),q('b3',0,1)+.6,t);dv=ss(q('d1',2)-.6,q('d1',2)+1.6,t)*(1-ss(q('d1',2)+3.2,q('d1',2)+5.2,t))
    a=.12*(t-30);pos=np.array([np.sin(a*.6)*3.2,1.2+.6*np.sin(a),15.5-4.3*zoom-1.2*ss(q('c1',0),q('c2',0),t)]);tg=np.array([0,0,0.]);
    # push in for the proton close-up
    zp=win(t,q('c2',0)-1.6,q('d1',1),1.7,1.4);hp=int(np.argmin(np.linalg.norm(atA(q('c2',0)+1)[0][TR].mean(1)*sc-np.array([1.,0,3.]),axis=1)+100*(isn|anti)));tg=tg*(1-zp)+C[hp]*zp;pos=pos*(1-zp)+(C[hp]+np.array([.5,.4,4.6]))*zp
    i0,j0=PAIR[0];M=(C[i0]+C[j0])/2;tg=tg*(1-dv)+M*dv;pos=pos*(1-dv)+(M+np.array([.2,.7,6.2]))*dv
    cam=Cam(pos,tg,40);foc=np.linalg.norm(pos-tg)
    cool=ss(q('b5',0),q('d1',0),t);fd=(.62*(1-cool)+.14*cool)*w*ss(q('b3',0),q('b3',0)+2,t)
    fog(t*1.2,fd,HOT*np.array([.16,.2,.3]),np.array([.42,.62,1.])*.9,1.+.2*cool,(a*.1,0))
    # positions of doomed pairs: drawn together before they vanish
    alive=np.ones(NT);S=C.copy();
    for (i,j),T in zip(PAIR,Td):
        k=ss(T-(2.6 if T==Td[0] else 1.1),T,t)**1.6;m=(C[i]+C[j])/2;S[i]=C[i]*(1-k)+m*k;S[j]=C[j]*(1-k)+m*k
        if t>=T:alive[i]=alive[j]=0
    dlt=S-C;P[TR]+=dlt[:,None];C=S
    av=ss(q('d1',1)+.5,q('d1',1)+1.3,t);base=np.where(isn[:,None],NE,PR);base=np.where(anti[:,None],base*(1-av)+AP*av,base)
    qa=np.repeat(1.,len(P));cq=RGB[np.arange(len(P))%3].copy();ub=np.zeros(len(P));ub[TR]=u[:,None];al=np.ones(len(P));al[TR]=alive[:,None]
    sh=ss(.25,1.,u)*alive
    allP=np.concatenate([P,C]);R=np.r_[.155-.055*ub,np.full(NT,.60)*(.8+.2*sh)];co=np.concatenate([cq,base]);hv=np.full(NT,1-.86*max(dv,zp*.72));hv[[i0,j0] if dv>.02 else [hp]]=1;hq=np.ones(len(P));hq[TR]=hv[:,None];A_=np.r_[al*w*hq,sh*w*.95*hv];se=np.r_[np.zeros(len(P)),np.ones(NT)];em=np.r_[np.full(len(P),.55),np.full(NT,.10)]
    halo(cam,P[al>0],np.where(ub>.5,.20,.42)[al>0],cq[al>0]*w*np.where(ub>.5,.55,.34)[al>0][:,None]*hq[al>0][:,None])
    balls(cam,allP,R,co,A_,shell=se,emit=em,focus=foc,ap=.035+.02*dv)
    for n,((i,j),T) in enumerate(zip(PAIR,Td)):
        if T<=t<T+1.1:
            xy,z=cam(((C[i]+C[j])/2)[None]);e=np.exp(-(t-T)*4.5);px=cam.f/z[0];dots(xy,px*(.9+.8*(t-T)),LI*e*w*3.);dots(xy,px*.30,LI*e*w*9);rays(xy[0],e*w*3,px*(1+9*(t-T)),2,n)
    k=fin(t,q('b4',4),q('b5',0)+.1);lab('QUARKS',960,930,k,34,tW,tr=6)
    k=fin(t,q('b5',3),q('c1',0)+.3);lab('Too hot: things break apart',960,890,k,38);lab('Cooler: things stick',960,945,fin(t,q('b5',4),q('c1',0)+.3),38,tP)
    k=fin(t,q('c1',2),q('c1',3,1)+.3,.4,.4);lab('PROTONS',820,930,k,34,tP,tr=5);lab('NEUTRONS',1110,930,fin(t,q('c1',3),q('c1',3,1)+.3,.4,.4),34,tN,tr=5)
    lab('PROTON',960,930,fin(t,q('c2',0),q('c2',1,1),.4,.4),34,tP,tr=6);lab('three quarks, locked together',960,975,fin(t,q('c2',0)+.4,q('c2',1,1),.4,.4),26,tG,'i')
    lab('ANTIMATTER',960,930,fin(t,q('d1',1)+.5,q('d1',2)+2.3,.4,.4),34,tA,tr=6)
# ---------------- the leftovers
NF=26000;ff=(rg.random((NF,3))*2-1)*np.array([30,17,26.]);fT0=rg.random(NF)**1.15;KEEP=np.array([[0,0,0.],[-7.5,3.2,-3],[6.8,-3.0,-5.],[8.2,4.2,-2.]])
def s_left(t):
    a=q('d2',0)-.2;w=win(t,a,q('d3',0,1)+.7,1.2,.7)
    if w<=0:return
    T0,T1=q('d2',0)+.7,q('d2',1)+2.3;x=(t-T0)/(T1-T0);z=ss(q('d3',0)-.4,q('d3',0,1)+.3,t);pos=np.array([1.5*np.sin(t*.12),.8,24+5*ss(a,T1,t)])*(1-z)+np.array([.1,.12,2.6])*z;cam=Cam(pos,(0,0,0),44)
    fog(t,.10*w*(1-ss(0,1,x)),HOT*.2,np.array([.7,.8,1.])*.8)
    al=fT0>x;ag=(x-fT0)*(T1-T0);xy,zz=cam(ff);dep=np.clip(26/zz,.4,2.2);col=np.where((np.arange(NF)%2==0)[:,None],PR,AP);k=al&(zz>1)
    dots(xy[k],2.3*dep[k],col[k]*w*(.75*np.minimum(dep[k],1.4))[:,None],3)
    f=(~al)&(ag<.35)&(zz>1);dots(xy[f],9*dep[f],LI*w*(np.exp(-ag[f]*9)*.85)[:,None])
    g=ss(T1-1.2,T1+.6,t);P=KEEP;halo(cam,P,.55+.3*z,PR*w*g*.8);balls(cam,P,.18+.3*z*np.array([1,0,0,0]),PR,w*g,shell=z,emit=.5*(1-z)+.1)
    if z>.2:
        th=t*2.;Q=np.array([[np.cos(th+i*2.09),np.sin(th+i*2.09)*.8,np.sin(th*1.3+i)*.6] for i in range(3)])*.2;halo(cam,Q,.2,RGB*w*z*.6);balls(cam,Q,.075,RGB,w*z,emit=.6)
    lab('1,000,000,000 pairs vanish',960,920,fin(t,q('d2',1),q('d3',0)-.1),36);lab('about 4 particles of matter are left',960,970,fin(t,T1-.5,q('d3',0)-.1),30,tP)
# ---------------- ball to Sirius (true positions of nearby stars)
STARS=[('Alpha Centauri',14.66,-60.8,4.37,1),("Barnard's Star",17.96,4.7,5.96,0),('',10.94,7.0,7.86,0),('',11.06,35.97,8.31,0),('Sirius',6.752,-16.72,8.60,1),('',1.65,-17.95,8.73,0),('',18.83,-23.8,9.69,0),('',23.7,44.2,10.3,0),('',3.55,-9.46,10.5,0),('',23.1,-35.85,10.7,0),('Procyon',7.655,5.22,11.46,1),('',21.1,38.75,11.4,0),('Tau Ceti',1.73,-15.9,11.9,0),('',11.8,.8,11.0,0),('',22.05,-56.8,11.9,0),('',8.5,26.8,11.7,0),('',18.7,59.6,11.5,0)]
SP3=np.array([[d*np.cos(np.radians(de))*np.cos(ra*TAU/24),d*np.sin(np.radians(de)),-d*np.cos(np.radians(de))*np.sin(ra*TAU/24)] for _,ra,de,d,_ in STARS])
bg=rg.standard_normal((1500,3));bg/=np.linalg.norm(bg,axis=1,keepdims=True)
nx=rg.standard_normal((9000,3));nx/=np.linalg.norm(nx,axis=1,keepdims=True);nx*=(rg.random(9000)**(1/3))[:,None]*9.05;nb_=rg.random(9000)**3
BALL=Pass('''uniform vec2 c;uniform float R,k,t;
float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
void main(){vec2 p=(vec2(gl_FragCoord.x,1080.-gl_FragCoord.y)-c)/R;float d=length(p);if(d>1.25)discard;float e=1.-smoothstep(.992,1.,d);float z=sqrt(max(0.,1.-d*d));vec3 n=vec3(p,z);
float f=ns(n*3.+t*.12)*.6+ns(n*7.-t*.1)*.4;float g=e*(.10+.26*z*f+.75*pow(1.-z,3.))+(1.-e)*.45*exp(-(d-1.)*26.);o=vec4(vec3(.42,.62,1.)*g*k*1.25,e*k*.35);}''')
def s_ball(t):
    w=win(t,q('d3',0,1)+.5,q('f1',0)+.4,.7,.7)
    if w<=0:return
    a=1.0+.05*(t-98);# view so that Sirius lies to the right
    s=SP3[4]/8.6;up=np.array([0,1.,0]);side=np.cross(s,up);side/=np.linalg.norm(side);v=side*np.cos(a-1.0)+s*np.sin(a-1.0)*.9+up*.28;v/=np.linalg.norm(v);cam=Cam(v*kf(t,(97,30.),(104,38.),(108,39.)),(0,0,0),42)
    xy,z=cam(bg*400);k=(bg@cam.R[2])>0;dots(xy[k],1.3,np.array([.6,.7,1.])*(w*.35*(.3+nb_[:1500][k])[:,None]),3)
    b=ss(q('e1',2)+.2,q('e1',2)+2.6,t);R=9.05*b
    if b>.01: BALL(fb,c=(960.,540.),R=float(cam.f*R/np.sqrt(np.linalg.norm(cam.pos)**2-R*R)),k=float(w),t=t);xy,z=cam(nx*b);dots(xy,1.1,np.array([.7,.85,1.])*(w*.22*nb_)[:,None],3)
    add();xy,z=cam(SP3);nr=ss(q('e1',2)-.6,q('e1',2)+.6,t)*w;sz=np.array([4.5+3*x[4] for x in STARS]);sz[4]=9
    sz_=sz*28/z;dots(xy,sz_*3.5,np.array([1.,.85,.7])*nr*.5);dots(xy,sz_*.8,np.array([1.,.95,.88])*nr*1.6,3)
    o,_=cam(np.zeros((1,3)));dots(o,34,np.array([1.,.8,.35])*w*.9);dots(o,8,np.array([1.,.9,.6])*w*2,3);lab('Sun',o[0,0],o[0,1]+52,nr,28,tP)
    lab('Sirius',xy[4,0]+24,xy[4,1]-20,nr,34,tW,anc='l');lab('8.6 light-years away',xy[4,0]+24,xy[4,1]+14,nr,22,tG,'i','l')
    kl=ss(q('e1',2)+4.2,q('e1',2)+5.2,t)*w
    if kl>0: line(np.linspace(o[0],xy[4],20),np.array([.8,.85,1.])*kl*.6,1.3)
    lab("Everything we can see today, one second after the Big Bang",960,985,fin(t,q('e1',2)+1.6,q('f1',0)),30)
# ---------------- neutron's race: close-up
def nucleon(cam,P,col,w=1.,r=.62,foc=None,ap=.0,t=0,sd=0):
    P=np.asarray(P,float);th=t*2.1+sd;Q=P+np.array([[np.cos(th+i*2.09),np.sin(th*.9+i*2.09)*.85,np.sin(th*1.2+i*2.09)*.6] for i in range(3)])*r*.42
    halo(cam,P,r*2.0,np.asarray(col)*.16*w);halo(cam,Q,r*.34,RGB*.5*w);balls(cam,np.r_[Q,P[None]],[r*.16]*3+[r],np.r_[RGB,np.asarray(col)[None]],w,shell=np.r_[0,0,0,1.],emit=np.r_[.55,.55,.55,.12],focus=foc,ap=ap)
FB=(rg.random((46,3))*2-1)*np.array([15,8,6])+np.array([0,0,-9.])
def bgnuc(cam,t,w,foc):
    P=FB+.8*np.stack([np.sin(t*.5+FB[:,1]*3),np.cos(t*.43+FB[:,0]*2),0*FB[:,0]],1);balls(cam,P,.6,np.where((np.arange(46)%5==0)[:,None],NE,PR)*.6,.75*w,shell=.55,emit=.05,focus=foc,ap=.32)
def s_race(t):
    w=win(t,q('f1',0)-.3,q('g1',0)-.1,.7,.6)
    if w<=0:return
    cam=Cam((.6*np.sin(t*.25),.35,9.4),(0,0,0),38);foc=9.4;fog(t*.8,.17*w,HOT*.16,np.array([.6,.75,1.])*.7);bgnuc(cam,t,w,foc)
    td=q('f1',2)+2.6;wb=lambda s:np.array([.10*np.sin(t*1.7+s),.10*np.cos(t*1.3+s),0]);s1=1-ss(q('f1',3,1)-.1,q('f2',1)-.1,t)
    e0=q('f1',0)+.2
    if t<q('f1',3):
        k=1-ss(q('f1',3)-.6,q('f1',3),t);nucleon(cam,np.array([-2.2,0,0])+wb(0),PR,w*k,1.0,foc,.03,t)
        if t<td: nucleon(cam,np.array([2.2,0,0])+wb(2)+np.array([.05*np.sin(t*40)*ss(td-1.3,td,t),0,0]),NE,w*k,1.0,foc,.03,t,1)
        else:
            x=t-td;nucleon(cam,np.array([2.2,0,0])+wb(2),PR,w*k,1.0,foc,.03,t,1);P0=np.array([2.2,0,0]);xy,_=cam(P0);dots(xy,420,LI*np.exp(-x*5)*w*.9)
            for d,c,n in((np.array([.75,.62,.25]),np.array([.35,.9,1.]),'electron'),(np.array([.5,-.85,.2]),np.array([.75,.75,.8]),'antineutrino')):
                T=np.linspace(max(0,x-.5),x,14)[:,None]*d*2.6+P0;XY,_=cam(T);line(XY,c[None]*w*k*np.linspace(0,1,14)[:,None],2.4);dots(XY[-1],26,c*w*k*.8);dots(XY[-1],7,c*w*k*2,3);lab(n,XY[-1,0]+22,XY[-1,1]+8,fin(x,.25,1.9,.2,.4)*k,24,tuple(np.minimum(c+.25,1)),anc='l')
        y=880;lab('PROTON',960-cam.f*2.2/9.4,y,fin(t,q('f1',1)-.2,q('f1',3)-.1),32,tP,tr=5);lab('lasts practically forever',960-cam.f*2.2/9.4,y+44,fin(t,q('f1',1)+.6,q('f1',3)-.1),26,tG,'i')
        lab('NEUTRON',960+cam.f*2.2/9.4,y,fin(t,q('f1',1)-.2,td,.5,.15),32,tN,tr=5);lab('alone, lasts about 15 minutes',960+cam.f*2.2/9.4,y+44,fin(t,q('f1',2)+.6,td+.1,.5,.2),26,tG,'i');lab('now a proton',960+cam.f*2.2/9.4,y,fin(t,td+.35,q('f1',3)-.1),30,tP)
        return
    # stick, then get smashed apart by light: three times
    tj=q('f1',3)+2.35;ev=[(tj,q('f2',0)+.35),(q('f2',2),q('f2',3)+1.0),(q('f2',4)+.35,q('f2',4)+1.05),(q('f2',5)+.05,q('f2',5)+.8)]
    sep=3.4;prev=None
    for a,b in ev:
        if t<a: sep=min(sep if prev is None else 9,3.4 if prev is None else 9);break
        prev=(a,b)
    nxt=next((e for e in ev if t<e[0]),None);last=next((e for e in reversed(ev) if t>=e[0]),None);J=.97
    def out(x): return J+2.4*(1-np.exp(-x*2.6))
    if last is None: sep=J+3.0*(1-ss(q('f1',3)-.2,nxt[0],t))**1.2
    elif t<last[1]: sep=J+.05*np.sin((t-last[0])*30)*np.exp(-(t-last[0])*6)
    elif nxt is None: sep=out(t-last[1])
    else: sep=J+(out(t-last[1])-J)*(1-ss(last[1]+.25,nxt[0],t))
    an=.35+.22*np.sin(t*.7);d=np.array([np.cos(an),np.sin(an)*.6,.15]);k=w*ss(q('f1',3)-.3,q('f1',3)+.5,t);nucleon(cam,-d*sep,PR,k,1.0,foc,.03,t);nucleon(cam,d*sep,NE,k,1.0,foc,.03,t,1)
    for a,b in ev:
        if b-.55<t<b+.7:
            x=t-b;dr=np.array([-.72,.69]);c0,_=cam(np.zeros(3))
            if x<0: wavepk(c0,-dr,x*1300,85,44,46,LI*w*2.2,5.,-t*30)
            e=np.exp(-max(x,0)*6)*(x>=0);dots(c0,250,LI*e*w*2.6);dots(c0,70,LI*e*w*8);
        if a<=t<a+.5: c0,_=cam(np.zeros(3));dots(c0,230,LI*np.exp(-(t-a)*8)*w*.35)
    lab('light',520,690,fin(t,q('f2',3)+.35,q('f2',3)+1.3,.2,.3),28,(1,.93,.75),'i');lab('STUCK',960,900,fin(t,q('f2',2),q('f2',3)+.9,.15,.1),36,tW,tr=6);lab('BROKEN',960,900,fin(t,q('f2',3)+1.0,q('f2',4)+.3,.1,.3),36,(1,.6,.5),tr=6);lab('STILL TOO HOT',960,900,fin(t,q('f2',5),q('g1',0)-.1,.3,.3),36,(1,.75,.5),tr=6)
def wavepk(p0,d,c,L,lam,amp,col,wd=2.4,ph=0):
    d=np.array(d,float);d/=np.linalg.norm(d);n=np.array([-d[1],d[0]]);s=np.linspace(-2.6*L,2.6*L,260);e=np.exp(-s**2/2/L**2);line(np.array(p0)+d*(c+s)[:,None]+n*(amp*e*np.cos(TAU*s/lam+ph))[:,None],np.array(col)*e[:,None],wd*(.4+.6*e))
# ---------------- the rush
def atB(t): x=np.clip((t-tB)*30,0,len(PB)-1.001);i=int(x);f=x-i;return PB[i]*(1-f)+PB[i+1]*f
def s_rush(t):
    w=win(t,q('g1',0)-.5,q('h1',0)+.3,.7,.9)
    if w<=0:return
    P=atB(t);a=.6*np.sin((t-147)*.075);z=win(t,q('g4',0)+1.5,q('g6',0)+.6,3,3.5);j=6;C=P[GRP[j]].mean(0);foc_=(C*z)
    ff_=win(t,150.2,159.2,1.8,1.6);r_=14.6-5.6*z-3.2*ff_;pos=foc_+np.array([np.sin(a)*r_,1.3-.4*z,np.cos(a)*r_]);cam=Cam(pos,foc_,40)
    fog(t*.5,.10*w*(1-.55*ss(q('g3',0),q('g6',0),t)),HOT*.16,np.array([.6,.75,1.])*.7)
    n=np.zeros(160,bool);n[:24]=True
    for k,T in enumerate(DEC): n[k]=t<T
    col=np.where(n[:,None],NE,PR);he=np.zeros(160)
    for g,T in zip(GRP,T4): he[g]=ss(T-.05,T+.5,t)
    done=he>0
    gh=win(t,q('g2',1),q('g4',0)+1.5,.8,1.)
    halo(cam,P,1.0,col*w*((np.where(n,.10+.14*gh,.02))*(1-.75*win(t,150.2,159.2,1.8,1.6)*(~np.isin(np.arange(160),GRP[j]))))[:,None])
    hc=np.array([P[g].mean(0) for g in GRP]);hk=np.array([he[g[0]] for g in GRP]);halo(cam,hc,1.5,np.array([1.,.62,.22])[None]*(hk*.30*w*np.where(np.arange(10)==j,1,1-.7*ff_))[:,None])
    rs=ss(q('g3',0),q('g4',1),t);hg=np.isin(np.arange(160),GRP[j])&(t>150.2);nd=n|done|hg;dm=np.where(nd,1,1-.62*rs)
    hv=np.full(160,1-.80*ff_);hv[GRP[j]]=1
    balls(cam,P,.50,col*dm[:,None]*(np.where(np.isin(np.arange(160),GRP[j]),1+.35*ff_,1))[:,None],w*hv,near=2.6,shell=np.where(nd,.05,.05+.40*rs),emit=np.where(nd,.10+.10*gh,.05)+.10*he,focus=np.linalg.norm(pos-foc_),ap=.05+.05*z)
    for f in FL:
        x=t-f[0]
        if 0<=x<1:
            xy,zz=cam(f[1:4]);px=cam.f/zz;e=np.exp(-x*(7 if f[4]==0 else 3.5));pp=np.minimum(px*(1.3 if f[4]==0 else 1.9 if f[4]==1 else 1.),150);dots(xy,pp,LI*e*w*(1. if f[4]!=2 else .6));dots(xy,pp*.3,LI*e*w*3);
            if f[4]==1: rays(xy,e*w,px*(1+7*x),1,int(f[0]*100))
    for k,T in enumerate(DEC):
        x=t-T
        if 0<=x<1.2:
            p0=atB(T)[k];xy,zz=cam(p0);dots(xy,min(float(cam.f/zz),75.),np.array([.4,.9,1.])*np.exp(-x*4)*w*.8);an=k*2.1+.4;XY=xy+np.linspace(max(0,x-.25),x,12)[:,None]*np.array([np.cos(an),np.sin(an)])*620;line(XY,np.array([.35,.9,1.])*w*np.linspace(0,1,12)[:,None]*(1-ss(.7,1.2,x)),2.)
    kk=win(t,q('g1',0),q('h1',0)-.2)
    nh=int(sum(t>=T for T in T4));nf=int(n.sum()-2*nh)
    dots([[108,968]],15,NE*1.0*kk+.02,3);text(f'{nf}',140,980,40,'im',tN,kk);text('neutrons not yet in helium',200,979,26,'i',tG,kk)
    k2=kk*ss(T4[0]-.4,T4[0]+.2,t);dots([[1500,962],[1516,962]],9,PR*k2,3);dots([[1500,978],[1516,978]],9,NE*k2,3);text(f'{nh}',1545,980,40,'im',tW,k2);text('helium nuclei',1605,979,26,'i',tG,k2)
    lab('HELIUM',960,900,fin(t,q('g5',4)-.1,q('g6',0)+1.8,.2,.5),40,tW,tr=8);lab('1 neutron for every 7 protons',960,900,fin(t,q('g3',1),q('g4',0)+.4),34)
# ---------------- counting
GX=np.array([[(i%4-1.5),(1.5-i//4)] for i in range(16)],float)
def s_count(t):
    w=win(t,q('h1',0)-.2,q('h3',0)+.1,.8,.6)
    if w<=0:return
    sp_=1.5;st_=rg_c;ap_=ss(q('h1',0)-.1,q('h1',1)+.4,t);p=np.c_[GX*sp_,np.zeros(16)];nn=[0,5];pr=[1,4];p0=p.copy()
    p[0],p[2]=p0[0],p0[2]
    H=[0,1,4,5];kj=ss(q('h1',2)+.3,q('h1',2)+1.9,t);c=p0[H].mean(0);q_=np.array([[-.5,.5,0],[.5,.5,.15],[-.5,-.5,.15],[.5,-.5,0]])*.86
    # start: the two neutrons apart in the grid
    s0=p0.copy();s0[[5,11]]=s0[[11,5]];u=ss(q('h1',2)-.1,q('h1',2)+1.2,t);p=s0*(1-u)+p0*u
    for m,i in enumerate(H): p[i]=p[i]*(1-kj)+(c+q_[m])*kj
    p=p*(1+.0)+ (1-ap_)*st_*7
    p+=.05*np.stack([np.sin(t*1.3+np.arange(16)*2.),np.cos(t*1.1+np.arange(16)*3.),0*p[:,0]],1)
    cam=Cam((1.2*np.sin((t-174)*.10),.3,13.2),(1.9*ss(q('h2',0)-.6,q('h2',0)+.6,t),0,0),38);fog(t*.4,.045*w,HOT*.12,np.array([.35,.5,.9])*.6)
    col=np.tile(PR,(16,1));col[nn]=NE;hl=ss(q('h2',0),q('h2',0)+.8,t);dimm=np.ones(16);dimm[[i for i in range(16) if i not in H]]=1-.45*hl
    halo(cam,p,1.25,col*w*.16*dimm[:,None]);
    if kj>.5: halo(cam,c,2.6,np.array([1.,.85,.55])*w*(kj-.5)*.35)
    balls(cam,p,.55,col*dimm[:,None],w,shell=.10,emit=.15)
    xg=960-cam.f*1.9/13.2*ss(q('h2',0)-.6,q('h2',0)+.6,t)
    lab('2 neutrons',760,985,fin(t,q('h1',1)-.1,q('h1',2)+.1),34,tN);lab('14 protons',1160,985,fin(t,q('h1',1)+1.6,q('h1',2)+.1),34,tP)
    lab('1 helium',760,985,fin(t,q('h1',2)+2.,q('h2',0)-.2),34,tW);lab('12 hydrogen',1160,985,fin(t,q('h1',3)+.2,q('h2',0)-.2),34,tP)
    k=w*ss(q('h2',0),q('h2',0)+.6,t);lab('4 of 16',1240,480,k,64,tW,anc='l');k=w*ss(q('h2',1),q('h2',1)+.6,t);lab('= one quarter',1240,565,k,64,tP,'im','l');lab('of the weight is helium',1240,625,k,32,tG,'i','l')
rg_c=np.random.default_rng(2).standard_normal((16,3))
# ---------------- measured
gs=np.random.default_rng(21);NG=5200
_cl=gs.standard_normal((16,2))*np.array([.33,.18])+np.array([.02,0]);_ci=gs.integers(0,16,NG//2);gx=np.r_[_cl[_ci]+gs.standard_normal((NG//2,2))*(gs.random(16)[_ci]*.055+.012)[:,None],gs.standard_normal((NG//2,2))*np.array([.42,.21])];gm=gs.random(NG)**7;gc=np.where((gs.random(NG)<.78)[:,None],np.array([.55,.72,1.]),np.array([1.,.72,.45]))
NEB=Pass('''uniform float k,t;uniform vec2 c;uniform float s;
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float ns(vec2 x){vec2 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*ns(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
void main(){vec2 p=(vec2(gl_FragCoord.x,1080.-gl_FragCoord.y)-c)/s;float e=exp(-dot(p*vec2(2.1,3.9),p*vec2(2.1,3.9)));vec2 w=vec2(fb(p*3.+7.),fb(p*3.+19.));float f=fb(p*4.+w*2.4);float r=pow(1.-abs(2.*f-1.),5.);
o=vec4((vec3(1.,.22,.30)*r*1.0+vec3(.25,.55,.85)*pow(f,3.)*.9+vec3(.30,.36,.55)*.16)*e*k,0);}''')
LINES=[(4102,.26,0),(4340,.47,0),(4861,1.,0),(6563,2.86,0),(4471,.037,1),(5876,.10,1),(6678,.028,1),(4959,.67,2),(5007,2.,2)]
def wl(l): # approximate visible colour of a wavelength
    x=l/10;r=np.exp(-((x-610)/52)**2)+.35*np.exp(-((x-430)/24)**2);g=np.exp(-((x-545)/45)**2);b=np.exp(-((x-455)/30)**2);return np.stack([r,g,b],-1)
def s_meas(t):
    w=win(t,q('h3',0)-.2,q('i1',0)+.1,.7,.8)
    if w<=0:return
    m=ss(q('h3',2)-.6,q('h3',2)+.6,t);cx,cy=960-60*(t-190)*.02,470-150*m;s=float((900+6*(t-184))*(1-.42*m));k=ss(q('h3',0)+.2,q('h3',1)+1.2,t)*w
    x=bg[:,:2]*1300+960;x[:,1]=bg[:,1]*900+540;dots(x,1.2,np.array([.8,.85,1.])*(w*.35*nb_[:1500])[:,None],3)
    NEB(fb,k=float(k*1.3),t=t,c=(cx,cy),s=s);add();th=-.35;R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]);xy=gx@R.T*s*np.array([1,1])+[cx,cy];dots(xy,(1.+2.6*gm)*s/900,gc*(k*(.10+1.5*gm))[:,None],3);b=gm>.45;dots(xy[b],16*gm[b],gc[b]*(k*.35*gm[b])[:,None])
    lab('A small galaxy that has made very few stars (artist’s view)',960,985,fin(t,q('h3',1)+1.,q('h3',2)-.3),26,tG,'i')
    a=ss(q('h3',2)-.2,q('h3',2)+.9,t)*w
    if a>0:
        x0,x1=260.,1660.;X=lambda l:x0+(np.asarray(l)-3950.)/(6850-3950)*(x1-x0);y0,y1=660.,790.;L_=np.linspace(3950,6850,200);g=wl(L_)*.035*a*ss(0,1,(L_-3950)/400)[:,None]*(1-ss(6500,6850,L_))[:,None];xs=X(L_);fill(np.stack([xs,0*xs+y0],1),np.stack([xs,0*xs+y1],1),g)
        for l,I,sp in LINES:
            c=wl(l);c=c/c.max();b=(I/2.86)**.38*a*(1 if sp!=1 else 1.15);xx=float(X(l));line(np.array([[xx,y0],[xx,(y0+y1)/2],[xx,y1]]),c*b*1.7,2.2);blob(xx,(y0+y1)/2,7,45,c*b*.10)
        text('Light from its gas',x0,y0-22,24,'i',tG,a)
        for l in(5876,4471,6678):
            xx=float(X(l));line(np.array([[xx,y1+8],[xx,y1+30.]]),np.array([1.,.85,.5])*a,1.4)
        lab('helium',float(X(5876)),y1+58,a,26,tP);lab('helium',float(X(4471)),y1+58,a,26,tP);lab('helium',float(X(6678)),y1+58,a,26,tP)
        k=ss(q('h4',0)-.1,q('h4',0)+.4,t)*w;lab('Measured: 24.5%',610,945,k,58,tW);lab('Predicted: 24.7%',1310,945,k,58,tP);lab('share of helium by weight, before stars added more',960,1000,k,24,tG,'i')
# ---------------- the cooking stops
th=np.random.default_rng(9);TP_=(th.random((150,3))*2-1)*np.array([9,5,7.]);tk_=th.random(150)<.083;hs_=th.random((2600,3))*2-1
def s_stop(t):
    w=win(t,q('i1',0)-.6,q('j1',0)-.1,.8,.6)
    if w<=0:return
    x=t-q('i1',0);e=np.exp(.42*max(0,x)+.10*max(0,x-1.8)**1.6);cam=Cam((.8*np.sin(t*.1),.5,15),(0,0,0),42);d=1-ss(2,8,x);fog(t*.4,.06*w*d,HOT*.12,np.array([.45,.6,1.])*.6)
    P=TP_*e*.8;f=np.clip(1.25-.10*x,.25,1)*w*(1-.5*ss(7,9,x))
    he=np.where(tk_)[0];balls(cam,P[~tk_],.42,PR,f,shell=.1,emit=.12);tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])*.24
    for i in he: balls(cam,P[i]+tet,.42,np.array([PR,PR,NE,NE]),f,shell=.1,emit=.2)
    s=q('i1',4)+2.2;y=t-s
    if t>q('i1',4)-.3:
        g=ss(q('i1',4)-.3,q('i1',4)+2.5,t)*w;k=1-ss(q('i1',4)+.5,s+1,t)*.55;h=hs_*np.array([16,9,3]);h=h*(1-.35*g*np.exp(-(h[:,:2]**2).sum(1)/16)[:,None]);xy,_=cam(h);dots(xy,34,np.array([.16,.20,.42])*g*k*.05);dots(xy,1.3,np.array([.5,.6,1.])*g*.25,3)
        c,_=cam(np.zeros(3))
        if y>0: b=ss(0,1.4,y)*w;dots(c,820,np.array([.30,.45,1.])*b*.13);dots(c,190,np.array([.45,.65,1.])*b*.8);dots(c,46,np.array([.9,.95,1.])*b*9);line(np.linspace(c-[420,0],c+[420,0],40),np.array([.6,.75,1.])*b*np.exp(-np.linspace(-3,3,40)**2)[:,None],1.4);line(np.linspace(c-[0,420],c+[0,420],40),np.array([.6,.75,1.])*b*np.exp(-np.linspace(-3,3,40)**2)[:,None],1.4)
        lab('the first stars',960,900,fin(t,s+.3,q('j1',0)-.1),30,tG,'i')
    lab('thinner than air',960,930,fin(t,q('i1',1)+.8,q('i1',2)-.1),34)
    lab('no carbon',820,930,fin(t,q('i1',2),q('i1',4)-.1,.3),34,tG);lab('no oxygen',1100,930,fin(t,q('i1',3),q('i1',4)-.1,.3),34,tG)
# ---------------- back to the glass
def s_glass1(t):
    a=q('j1',0)-.1;b=q('j2',0)+.2;w=win(t,a,b,.7,.8)
    if w>0:
        z=1.0+.035*(t-a)+.9*ss(b-1.4,b,t);img('glass/wide.jpg',w,z,(.5,.5-.045*(1-1/z)));dust(t,w)
        k=fin(t,q('j1',1),b-.5);text('Oxygen',1240,520,56,'c',(1,.62,.55),k);text('made in stars',1240,566,28,'i',tW,k*.8);k=fin(t,q('j1',2),b-.5);text('Hydrogen',1240,680,56,'c',tP,k);text('made in the first moments',1240,726,28,'i',tW,k*.8)
    a=q('k2',0)-.9;w=ss(a,a+1.0,t)*(1-ss(DUR-2.0,DUR-.4,t))
    if w>0: z=1.10-.012*(t-a);img('glass/low.jpg',w,z,(.5,.5-.045*(1-1/z)));dust(t,w)
# one in 6,000: 107 x 60 = 6,420 hydrogens, one of them heavy (ocean water: 1 in 6,420)
gX,gY=np.meshgrid(np.arange(107)-53,np.arange(60)-29.5);HG=np.stack([gX.ravel(),-gY.ravel(),0*gX.ravel()],1).astype(float);SPC=int(np.argmin(np.abs(HG-np.array([19,6.5,0])).sum(1)))
def s_grid(t):
    a=q('j2',0)-.3;w=win(t,a,q('k1',0)+.2,.8,.7)
    if w<=0:return
    z=ss(q('j2',0)+3.2,q('j2',1)+.9,t);c=HG[SPC];cam=Cam(np.array([0,0,79.])*(1-z)+(c+np.array([0,0,4.6]))*z,c*z,42);
    pos=c+np.exp(np.log(79)*(1-z)+np.log(4.6)*z)*np.array([0,0,1.])+np.array([-c[0],-c[1],0])*(np.exp(np.log(79)*(1-z)+np.log(4.6)*z)-4.6)/(79-4.6);cam=Cam(pos,pos-np.array([0,0,1.]),42)
    ap_=ss(0,1,(t-a)*1.0-(np.abs(HG[:,0])/53)*.6);m=np.ones(len(HG),bool);m[SPC]=False;zz=pos[2]
    if zz>22:
        xy,_=cam(HG[m]);dots(xy,cam.f/zz*.27,PR*(w*.26*ap_[m])[:,None],3)
    else:
        n=m&(np.abs(HG-pos)[:,:2]<[zz*.8,zz*.5]).all(1);balls(cam,HG[n],.27,PR*.8,w,shell=.1,emit=.12)
    hl=ss(q('j2',0)+2.4,q('j2',0)+3.2,t);D=np.array([[-.24,.06,0],[.24,-.06,.05]])*1.;halo(cam,c,.5+1.6*(1-z)*hl*1.5,NE*w*(.25+.5*hl)*ap_[SPC]);balls(cam,c+D,.27,np.array([PR,NE]),w,shell=.1,emit=.2+.5*hl*(1-z))
    lab('1 in about 6,000',960,1010,fin(t,q('j2',0)+2.4,q('j2',1)-.2),40)
    k=fin(t,q('j2',1)+.9,q('k1',0)-.1);xy,_=cam(c+D);r=cam.f*.27/zz
    lab('proton',xy[0,0]-20,xy[0,1]-r-34,k,32,tP);lab('neutron, stuck since minute four',xy[1,0]+20,xy[1,1]+r+58,k,32,tN)
# ---------------- recap
def s_recap(t):
    w=win(t,q('k1',0)-.2,q('k2',0)-.5,.7,.6)
    if w<=0:return
    hot=1-ss(q('k1',2)-.1,q('k1',2)+1.3,t);fog(t*(.6+.6*hot),(.42*hot+.06)*w*(1-.9*ss(q('k1',5),q('k1',5,1),t)),HOT*np.array([.16,.2,.3]),np.array([.42,.62,1.])*.8)
    cam=Cam((0,0,12),(0,0,0),38);X=[-4.6,0,4.6];ks=[ss(q('k1',2)+.2,q('k1',2)+1.4,t),ss(q('k1',3)+.4,q('k1',3)+1.2,t),ss(q('k1',4)+.9,q('k1',4)+1.7,t)]
    rr=np.random.default_rng(4);U=rr.standard_normal((12,3));ph=rr.random((12,3))*6
    free=1-ks[0];Q=np.stack([np.sin(t*2.3*(1+.3*U[:,0])+ph[:,0])*6.6,np.sin(t*2.9*(1+.3*U[:,1])+ph[:,1])*3.0,np.sin(t*2.1+ph[:,2])*1.5],1)
    # twelve quarks -> 4 nucleons -> one helium
    grp=np.arange(12)//3;NC=np.array([[-3.6,1.2,0],[3.5,1.4,0],[-3.2,-1.6,0],[3.7,-1.3,0]]);HC=np.array([[-.55,.55,0],[.55,.5,.3],[-.5,-.55,.3],[.55,-.55,0]])*1.15;C=NC*(1-ks[2])+HC*ks[2]+.10*np.stack([np.sin(t*1.2+np.arange(4)),np.cos(t*1.4+np.arange(4)*2),0*np.arange(4)],1);co=np.array([PR,NE,NE,PR])
    off=np.array([[np.cos(t*2+i*2.09+g),np.sin(t*2+i*2.09+g)*.85,.4*np.sin(t*2.6+i)] for g in range(4) for i in range(3)])*.36;P=Q*free+(C[grp]+off)*ks[0]
    fd=1-.65*ss(q('k1',5),q('k1',5,1),t);halo(cam,P,.5,RGB[np.arange(12)%3]*w*.42*fd)
    if ks[2]>.5: halo(cam,np.zeros(3),4.2,np.array([1.,.85,.55])*w*(ks[2]-.5)*.5*fd)
    halo(cam,C,1.9,co*(w*.16*ks[0]*fd));balls(cam,np.r_[P,C],[.15]*12+[.92]*4,np.r_[RGB[np.arange(12)%3],co],np.r_[np.full(12,w*fd),np.full(4,ks[0]*w*fd)],shell=np.r_[np.zeros(12),np.full(4,.85)],emit=np.r_[np.full(12,.5),np.full(4,.12)])
    lab('Too hot to stick',960,930,fin(t,q('k1',1),q('k1',2)+.1),38);lab('Quarks into protons and neutrons',960,930,fin(t,q('k1',3),q('k1',4)+.1),36,tP);lab('Protons and neutrons into helium',960,930,fin(t,q('k1',4)+.6,q('k1',5)+.3),36)
SC=[s_water,s_glass0,s_title,s_soup,s_glare,s_left,s_ball,s_race,s_rush,s_count,s_meas,s_stop,s_grid,s_recap,s_glass1]
def frame(t):
    begin()
    for s in SC: s(t)
    hud(t) if 1 else 0
    for s,x,y,sz,f,c_,a_,anc,tr in QT:
        if t<18.6 and sz>100: continue
        L=len(s)*(sz*.52+tr);X=x+(L/2 if anc=='l' else -L/2 if anc=='r' else 0);sk=min(a_,1)*(.80 if sz>21 else .5);blob(X,y-sz*.34,L*.42+18,sz*.62+8,(0,0,0),sk)
    finish(int(t*30),1,1-ss(DUR-1.4,DUR-.3,t),.085);flush()
