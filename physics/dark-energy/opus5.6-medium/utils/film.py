import numpy as np
from gfx import *
from phys import *
rng=np.random.default_rng(7)
tR=(1.,.55,.42)
def cap(s,t,a,b,y=985,sz=30,col=tG,x=960,anc='m',f='i'): text(s,x,y,sz,f,col,win(t,a,b),anc)
# ============ 1 ball
g1=1.75;T1=1.35;H1=4.4
def toss1(t):
    u=t-T1;v=np.sqrt(2*g1*H1);return .8+v*u-.5*g1*u*u
_ts=np.arange(6.55,18,.01)
def _acc(t): # pull, then a push that wins (illustration)
    return -1.6+1.6*ss(8.2,9.2,t)+ (0 if t<10.2 else .75*(np.exp((t-10.2)*.85)-1)*.8)
_v=[3.72];_y=[.8]
for a_ in _ts[1:]:_v.append(_v[-1]+_acc(a_)*.01);_y.append(_y[-1]+_v[-1]*.01)
_y=np.array(_y);_v=np.array(_v)
def toss2(t): return float(np.interp(t,_ts,_y)),float(np.interp(t,_ts,_v))
def pitchfor(y,d=6.,off=.0): return np.arctan2(y-1.15,d)-off
def follow(y,base,off=.15,w=.05): # camera tilt that keeps the ball a fixed angle above the frame centre once it climbs
    return base+w*np.logaddexp(0,(np.arctan2(y-1.15,6.)-off-base)/w)
def s_ball(t):
    if t<6.45:
        y=toss1(t);ys=np.mean([toss1(np.clip(t+q,T1,9)) if t>T1 else .5 for q in np.linspace(-.5,.5,9)]);p=follow(.35*ys+.65*y if t>T1 else ys,.085,.17);z=1478*1.12
        b=(.35,6.,y,.19) if t>T1-.1 else None;sky(p,z,0,t,b,t*3.2)
        return .0
    y,v=toss2(t);ys=np.mean([toss2(t+q)[0] for q in np.linspace(-.4,.4,9)]);p=follow(.35*ys+.65*y,.085,.21-.15*ss(10.8,13.,t))
    n=ss(11.2,13.8,t);sp=ss(13.6,15.6,t);z=1478*(1.12+.1*ss(7,11,t));b=sky(p,z,n,t,(.35,6.,y,.19),t*2.6,space=sp,bon=1-ss(14.6,15.4,t))
    if t>11.5:
        a=ss(11.8,13.2,t)*(1-ss(14.9,16.,t));add();x_,y_=b[0],1080-b[1];dots([[x_,y_]],[26+16*a],[np.array([1.6,.75,.35])*.8*a]);dots([[x_,y_]],[5],[np.array([3,2.,1.2])*a])
    return sp
# ============ 2 galaxies in stretching space
NN=850;GP3=rng.uniform(-1,1,(NN,3))*[26,15,26];GL=rng.integers(0,NG,NN);GR=rng.uniform(0,TH,NN);GSZ=rng.lognormal(0,.35,NN)*.62;GC=np.stack([rng.uniform(.8,1.1,NN),rng.uniform(.8,1.,NN),rng.uniform(.75,1.15,NN)],1)
HERO=np.array([2.1,.35,-3.]);
_k=np.linalg.norm(GP3-[0,0,20],axis=1)>5
def field(t,a,cam,k=1.,skip=None):
    P=GP3*a;xy,z=cam(P);fw=(P-cam.pos)@cam.R[2];s=GSZ*cam.f/np.maximum(z,.1);f=np.clip(fw/3-.3,0,1)*np.exp(-fw/34)*k*np.clip((190-s)/110,0,1)
    m=(fw>.5)&(f>.003);gals(xy[m,0],xy[m,1],s[m],GR[m],GC[m]*f[m,None]*1.5,GL[m])
def s_gal(t,k):
    a=.62*np.exp((t-14)*.030);c=Cam((0,0,19),(0,0,0),50);BG_(fb,k=1.6*k,seed=3.);field(t,a,c,k)
def s_title(t):
    A=q('a3',0,1)+.25;a=win(t,A,A+3.75,1.0,.8)
    if a>0:text('Dark Energy',960,560,150,'c',(1,.97,.92),a,'m',tr=3+2.2*(t-A))
# supernova: true flux ratio for z=0.5 : 0.82 (phys.py)
def s_sn(t):
    t0=q('b2');fd=ss(t0-.5,t0+.5,t);BG_(fb,k=1.4,seed=8.)
    r=np.random.default_rng(3);n=260;x=r.uniform(-60,1980,n);y=r.uniform(-60,1140,n);s=r.lognormal(1.9,.7,n)*1.3
    far=ss(q('b3')-.3,q('b3',1)+1.6,t) # hero galaxy found farther away
    zm=1+.018*(t-t0);x=960+(x-960)*zm;y=540+(y-540)*zm;gals(x,y,s*zm,r.uniform(0,6,n),np.stack([r.uniform(.8,1.2,n),r.uniform(.7,1,n),r.uniform(.6,1.1,n)],1)*.8,r.integers(0,NG,n))
    k=1.104 # distance ratio, same calculation
    S=330*zm/(1+(k-1)*far);cx,cy=960,520;gals(np.array([cx]),np.array([cy]),np.array([S]),np.array([.5]),np.array([[1.,.95,.9]])*1.35,np.array([1]))
    tb=q('b2',1)+.9;u=t-tb;L=np.where(u<0,0,np.where(u<1.0,ss(0,1.,u),1.)) # rises, held at peak brightness
    fl=L*(1-(1-.82)*far);p=np.array([[cx+S*.42,cy-S*.20]]);add()
    if fl>0:
        dots(p,[230],[np.array([.55,.68,1.])*.40*fl]);dots(p,[62],[np.array([.8,.9,1.])*2.2*fl]);dots(p,[17],[np.array([5,5.4,6.])*2*fl])
        for ang in(0,np.pi/2):
            d=np.array([np.cos(ang),np.sin(ang)])*150*fl;line(np.stack([p[0]-d,p[0],p[0]+d]),np.stack([np.zeros(3),np.array([.7,.85,1.])*1.2*fl,np.zeros(3)]),1.4)
    e=win(t,q('b3')+.2,q('b4')-.2)
    # brightness bars: expected vs seen
    x0,y0,w=1350,800,330;aa=e
    if aa>0:
        fill(np.array([[x0,y0],[x0+w,y0]]),np.array([[x0,y0+14],[x0+w,y0+14]]),np.array([.30,.32,.36])*aa,.8*aa);fill(np.array([[x0,y0+74],[x0+w*(1-.18*far),y0+74]]),np.array([[x0,y0+88],[x0+w*(1-.18*far),y0+88]]),np.array([.45,.85,1.3])*aa,.8*aa)
        text('brightness expected if space were slowing',x0,y0-14,24,'i',tG,aa);text('brightness seen: about one-fifth less',x0,y0+60,24,'i',tCY,aa)
    text('1998',120,150,54,'c',(1,.97,.92),win(t,t0+.2,q('b4')-.2))
    text('an exploding star, a “type 1a” supernova',120,195,26,'i',tG,win(t,tb+.3,q('b4')-.2))
    text('Typical case, light from about 5 billion years ago. Galaxy is an artist’s view.',960,1030,22,'i',tG,.8*win(t,tb+.3,q('b4')-.2),'m')
    return fd
def s_name(t):
    t0=q('b4');c=Cam((0,0,19-1.2*(t-t0)),(0,0,0),50);BG_(fb,k=1.5,seed=3.);field(t,1.0*np.exp((t-t0)*.05+max(0,t-t0-1.5)**2*.02),c,1.)
    text('dark energy',960,570,92,'c',(1,.97,.92),win(t,q('b4',1)-.15,q('c1')-.1,.6,.5),'m',tr=3)
# ============ 3 box
NM=54;MP=rng.uniform(-.44,.44,(NM,3));MPh=rng.uniform(0,TH,(NM,3));MR=rng.uniform(.030,.050,NM);MC=np.array([.95,.55,.20])*rng.uniform(.8,1.1,(NM,1))
def boxL(t): return .78*2**(ss(q('c2')+.2,q('c2',1,1)-.2,t)) # edge doubles -> volume x8
def s_box(t):
    L=boxL(t);t0=q('c1');v=(t-t0);an=.55+.018*v;mt=ss(q('c1',2)-.3,q('c1',2)+.9,t);gl=ss(q('c1',3)+.2,q('c1',3)+1.6,t);d=4.9;c=Cam((d*np.sin(an)+.0,1.55,d*np.cos(an)),(.66*np.cos(an),.62+.28*ss(q('c2'),q('c2',1,1),t),-.66*np.sin(an)),36)
    BOX(fb,cp=c.pos,cR=c.R,cf=float(c.f),L=float(L),glow=float(gl*.62),tm=float(t),ed=.62) if 0 else None
    camu(BOX.p,c);BOX(fb,L=float(L),glow=float(gl*.62),tm=float(t),ed=.62)
    P=(MP+.018*np.sin(MPh+t*np.array([.5,.4,.6])))*L;P[:,1]+=.16+L*.5
    if mt>0:grains(c,P,MR*mt,MC,gl*.9,-1,.16);grains(c,P,MR*mt,MC,gl*.9,1,1.)
    # meters
    a=win(t,q('c2')-.2,q('d1')-.3);x,y,w=1290,300,420
    if a>0:
        f=(.78/L)**3
        for yy,fr,cc,n in((y,f,AM,'matter in each cubic metre'),(y+130,1.,CY,'dark energy in each cubic metre')):
            fill(np.array([[x,yy],[x+w,yy]]),np.array([[x,yy+12],[x+w,yy+12]]),np.array([.05,.06,.08])*a,.7*a);fill(np.array([[x,yy],[x+w*fr,yy]]),np.array([[x,yy+12],[x+w*fr,yy+12]]),cc*1.1*a,.9*a);text(n,x,yy-16,27,'i',tAM if cc is AM else tCY,a)
    text('matter',590,215,30,'im',tAM,win(t,q('c1',2)+.3,q('c2')-.1),'m');text('dark energy',590,257,30,'im',tCY,win(t,q('c1',3)+.7,q('c2')-.1),'m')
    cap('Dark energy is really invisible. The glow only stands for it.',t,q('c1',3)+1.,q('c2')+2.,1020,24)
    cap('The rule: energy that thins out slowly enough, or not at all, makes space stretch faster.',t,q('c3',3)+.4,q('d1')-.3,1020,24)
# ============ 4 Earth and sand
def s_earth(t):
    t0=q('d1');u=t-t0;B=ss(q('d1',1)+1.0,q('d1',1)+2.0,t);S=ss(q('d1',1)+3.3,q('d1',1)+4.9,t);r=300;rb=r*(1-S)+5*S
    ex=960-400*ss(q('d1',1)-.4,q('d1',1)+1.4,t)-960;bx=430*(1-S)+430*S*.9
    earth((ex,20,r*(1+.01*u)),(bx,20,rb),.6+u*.03,min((r/rb)**1.3,30)*.7,t,1-ss(q('d1',1)+4.3,q('d1',1)+5.,t),B)
    a=win(t,q('d1',1)+1.3,q('d1',1)+3.6);text('a ball of space, same size',960+430,905,28,'i',tCY,a,'m')
    if S>.6:add();dots([[960+bx,520]],[70*S],[np.array([.4,1.5,2.2])*S]);
def s_sand(t):
    t0=q('d1',1)+4.7;z=1.0+.02*(t-t0);plate('sand',0,0,z,1.05)
    text('about 6 milligrams',960,905,46,'c',(1,.97,.92),win(t,t0+.4,q('d2')+.1),'m');text('Grains about 1 mm across. Calculated from today’s dark energy density.',960,955,24,'i',tW,win(t,t0+.6,q('d2')+.1),'m')
def s_seventy(t):
    t0=q('d2');u=t-t0;c=Cam((0,.5,19-.5*u),(0,0,0),55);BG_(fb,k=1.4,seed=5.);g=ss(t0+.8,q('d2',1)+1.5,t)
    add();r=np.random.default_rng(5)
    P=r.uniform(-1,1,(60,3))*[24,13,20];xy,z=c(P);dots(xy,6.*c.f/z,np.array([.05,.42,.62])*.020*g*(.5+.5*np.sin(P[:,:1]+t*.5)**2))
    field(t,1.,c,1.)
    a=win(t,q('d2',1)+1.2,q('e1')-.2);x,y,w=460,880,1000
    if a>0:
        k=ss(q('d2',1)+1.2,q('d2',1)+2.6,t);fill(np.array([[x,y],[x+w*.69*k,y]]),np.array([[x,y+16],[x+w*.69*k,y+16]]),CY*1.1*a,.9*a);fill(np.array([[x+w*.69,y],[x+w,y]]),np.array([[x+w*.69,y+16],[x+w,y+16]]),AM*.9*a*k,.9*a);text('dark energy, about 70%',x,y-22,32,'im',tCY,a);text('all matter, about 30%',x+w,y-20,32,'im',tAM,a,'r')
# ============ 5 tug of war  (constant-push model, Om=.311)
_a=np.geomspace(1e-3,1,700);_t=np.array([age(q_,.311,H0,one) for q_ in _a[::7]]+[age(1,.311,H0,one)]);_aa=np.r_[_a[::7],1.];TAGE=_t[-1]
_tt=np.linspace(0,TAGE,500);_at=np.interp(_tt,np.r_[0,_t],np.r_[0,_aa]);TX=float(np.interp((.311/2/.689)**(1/3),_aa,_t))
_i=np.argmin(abs(_tt-TX));_ad=(_at[_i+1]-_at[_i-1])/(_tt[_i+1]-_tt[_i-1]);NPt=np.linspace(TX,TAGE,200);NPa=[_at[_i]];_v2=_ad
for _ in NPt[1:]:
    _v2-=.5*.311*H0**2/NPa[-1]**2*(NPt[1]-NPt[0]);NPa.append(NPa[-1]+_v2*(NPt[1]-NPt[0]))
NPa=np.array(NPa);print('gravity alone today',NPa[-1])
def line_d(xy,col):
    for i in range(0,len(xy)-6,12):line(xy[i:i+7],col,1.8)
def s_tug(t):
    BG_(fb,k=1.2,seed=2.);X0,X1,Y0,Y1=250,1670,560,130;px=lambda T:X0+(X1-X0)*T/TAGE;py=lambda a:Y0+(Y1-Y0)*a
    e2=q('e2',1);tc=kf(t,(q('e1')+.6,.05),(q('e1',2,1),6.6),(e2+1.2,TX),(q('e2',1,1)+.2,TAGE)) if 0 else float(np.interp(t,[q('e1')+.4,q('e1',2,1),e2+1.6,q('e2',1,1)+.2],[.05,6.4,TX+.15,TAGE]))
    a=ss(q('e1')-.3,q('e1')+.5,t);k=_tt<=tc;x=px(_tt[k]);y=py(_at[k]);x=np.r_[x,px(tc)];ac=np.interp(tc,_tt,_at);y=np.r_[y,py(ac)];T=np.r_[_tt[k],tc]
    add();line([[X0,Y0],[X1,Y0]],np.array([.16,.19,.24])*a,1.2)
    m=ss(TX-.5,TX+.5,T)[:,None];col=(AM*(1-m)+CY*m)*a
    if len(x)>2:line(np.stack([x,y],1),col*.16,13);line(np.stack([x,y],1),col*1.2,3.2)
    if tc>TX:
        kk=(NPt<=tc);line_d(np.stack([px(NPt[kk]),py(NPa[kk])],1),AM*.8*a);text('with gravity alone',px(12.0),py(.79)+48,24,'i',tAM,ss(12.,12.9,tc)*a,'m')
    # ball
    bx,by=x[-1],y[-1];sl=0;dots([[bx,by]],[60],[(AM if tc<TX else CY)*.35*a]);dots([[bx,by]],[17],[np.array([.72,.06,.035])*a],3,a);dots([[bx-5,by-6]],[9],[np.array([.9,.45,.35])*.9*a],2)
    text('size of the universe',X0,Y1-18,27,'i',tW,a)
    # pull / push
    YB,YT=940,680;rm=.5*.311/np.maximum(_at,1e-3)**3;rl=.689;mx=2.6;yy=lambda v:YB-(YB-YT)*np.minimum(v,mx)/mx
    line([[X0,YB],[X1,YB]],np.array([.16,.19,.24])*a,1.2);kk=(_tt<=tc)&(rm<mx*1.0)
    if kk.sum()>2:line(np.stack([px(_tt[kk]),yy(rm[kk])],1),AM*1.1*a,3)
    k2=_tt<=tc
    if k2.sum()>2:line(np.stack([px(_tt[k2]),yy(np.full(k2.sum(),rl))],1),CY*1.1*a,3)
    b=ss(q('e1',1)+.6,q('e1',1)+1.6,t)*a;text('pull of matter',px(5.35),yy(1.95),27,'im',tAM,b*ss(5.2,6.2,tc));text('pull of matter: far off the top of this chart',px(.25),YT-6,27,'im',tAM,b*(1-ss(3.4,3.9,tc)));text('push of dark energy',px(.25),yy(rl)-16,27,'im',tCY,b)
    d=ss(e2+1.3,e2+2.1,t);
    if d>0:line([[px(TX),Y1+60],[px(TX),YB]],np.array([.5,.55,.62])*.5*d,1.);text('the push takes over',px(TX)+18,Y0-112,27,'im',tW,d);text('about 6 billion years ago',px(TX)+18,Y0-76,25,'i',tG,d)
    text('Big Bang',X0,YB+38,24,'i',tG,a,'m');text('today',X1,YB+38,24,'i',tG,a,'m')
    text('Calculated from Einstein’s equations, with 31% matter and 69% constant dark energy',960,1035,22,'i',tG,.85*a,'m')
# ============ 6 map
_c=299792.458;_cd=lambda z:np.array([quad(lambda q_:1/np.sqrt(.311*(1+q_)**3+.689),0,k)[0] for k in np.atleast_1d(z)])*_c/67.4*3.2616e-3 # Gly comoving
RB=147.1*3.2616e-3 # sound ruler, Gly
def mkmap():
    if os.path.exists('cache/map.npy'):return np.load('cache/map.npy')
    r=np.random.default_rng(12);n=200;L=20.;k=np.fft.fftfreq(n,L/n)*TH;kz=np.fft.rfftfreq(n,L/n)*TH;K=np.sqrt(k[:,None,None]**2+k[None,:,None]**2+kz**2);K[0,0,0]=1
    # coarse lognormal web (illustration of structure; correlation length set by a CDM-like turn-over)
    kh=K/3.2616e-3/1000*1000/1e3*3.2616e-3 if 0 else K*(1/3.2616)/.674*1e0/1e0*1e-0/1000*3.2616**0*1.0
    kG=K # 1/Gly
    P=kG/(1+(kG/14.)**2.0)**1.25*np.exp(-(kG/95.)**2);f=np.fft.irfftn(np.fft.rfftn(r.normal(size=(n,n,n)))*np.sqrt(P),(n,n,n));f/=f.std();w=np.exp(2.3*f-1.2);w[w>60]=60
    # wedge: x = depth, z lateral, y thin
    M=2600000;p=np.stack([r.uniform(0,18.6,M),r.uniform(-.55,.55,M),r.uniform(-14,14,M)],1);d=np.linalg.norm(p,axis=1);k_=(np.abs(np.arctan2(p[:,2],p[:,0]))<.62)&(d<18.6)&(np.abs(p[:,1])<.02+d*.05);p=p[k_];d=d[k_]
    i=((p+[0,10,14])/L*n).astype(int)%n;wt=w[i[:,0],i[:,1],i[:,2]];sel=np.interp(d,[0,4,7.5,10.5,12.5,15,18.6],[1.0,.85,.75,.48,.22,.10,.05]);keep=r.random(len(p))*22<wt*sel*5.5;p=p[keep];print('map points',len(p));np.save('cache/map.npy',p.astype('f4'));return p
MAP=mkmap();MD=np.linalg.norm(MAP,axis=1)
MPR=ctx.program(vertex_shader='''#version 330
in vec3 p;in vec3 c;uniform vec3 cp;uniform mat3 cR;uniform float cf,k;out vec3 C;void main(){vec3 v=transpose(cR)*(p-cp);C=c*k*clamp(v.z*1.6,0.,1.)*clamp(9./v.z,.25,2.2);gl_PointSize=clamp(cf*.012/v.z,1.5,5.);gl_Position=vec4(v.x*cf/960.,v.y*cf/540.,0,v.z);}''',fragment_shader='#version 330\nin vec3 C;out vec4 o;void main(){vec2 d=gl_PointCoord-.5;o=vec4(C*exp(-dot(d,d)*7.),0);}')
_mc=np.stack([np.interp(MD,[0,5,10,18],q_) for q_ in((.55,.75,1.,1.),(.80,.75,.50,.22),(1.2,.75,.32,.12))],1)
MV=ctx.vertex_array(MPR,[(ctx.buffer(np.concatenate([MAP,_mc],1).astype('f4').tobytes()),'3f 3f','p','c')])
ZB=np.array([.295,.51,.706,.934,1.321,1.484,2.33]);DB=_cd(ZB);LB=np.array([TAGE-age(1/(1+z),.311,H0,one) for z in ZB]);AB=np.array([-.30,.22,-.12,.34,-.36,.10,-.05])
def s_map(t):
    t0=q('f1');BG_(fb,k=1.,seed=6.);u=t-t0
    P0=np.array([kf(t,(t0,(1.2,.10,0.)),(q('f1',2),(3.6,.35,.1)),(q('f2',1),(5.2,3.2,3.6)),(q('f3')+1.5,(7.6,14.5,8.5)))]).ravel();Tg=np.array([kf(t,(t0,(9.,.0,.8)),(q('f1',2),(11,0,-.5)),(q('f2',1),(8.2,0,-.2)),(q('f3')+1.5,(8.9,0,.55)))]).ravel()
    P0=P0+np.array([.06,0,.05])*u*.4;c=Cam(P0,Tg,46);camu(MPR,c);MPR['k']=.95*float(ss(t0-.2,t0+1,t));ctx.enable(moderngl.PROGRAM_POINT_SIZE);add();MV.render(moderngl.POINTS)
    r1=ss(q('f2',2)+2.6,q('f2',2)+4.,t);th=np.linspace(0,TH,90)
    for i in range(7):
        a=r1 if i==1 else ss(q('f3',1)+.25*i,q('f3',1)+.9+.25*i,t)
        if a<=0:continue
        cen=np.array([DB[i]*np.cos(AB[i]),0,DB[i]*np.sin(AB[i])]);ring=cen+RB*np.stack([np.cos(th),0*th,np.sin(th)],1);xy,z=c(ring);line(xy,np.array([1.2,1.1,.75])*a,2.);line(xy,np.array([.5,.42,.2])*a*.25,9)
        l=ss(q('f3',2)-.2+.12*i,q('f3',2)+.6+.12*i,t)
        if l>0:
            pr=np.array([-np.sin(AB[i]),0,np.cos(AB[i])])*RB*0+0;o,_=c(np.zeros((1,3)))
            for sg in(-1,1):
                e=cen+sg*RB*np.array([-np.sin(AB[i]),0,np.cos(AB[i])]);xe,_=c(e[None]);line(np.stack([o[0],o[0]+(xe[0]-o[0])*l]),np.array([1.,.9,.55])*.16*l,1.)
        ca,_=c(cen[None]);la=ss(q('f3',1)+.6+.2*i,q('f3',1)+1.4+.2*i,t);text(f'{LB[i]:.1f}',ca[0,0]+ (np.abs(xy[:,0]-ca[0,0]).max()+12),ca[0,1]+9,25,'im',(1.,.93,.75),la)
    text('about 500 million light-years',960,150,34,'im',(1.,.93,.75),win(t,q('f2',2)+4.,q('f3')+.2),'m');text('The effect is subtle, about 1% more galaxies at this distance. The ring shows the size. You could not see it by eye.',960,1030,23,'i',tG,win(t,q('f2',2)+4.2,q('f3')+.6),'m')
    o,_=c(np.zeros((1,3)));text('us',o[0,0]-14,o[0,1]+8,26,'im',tW,ss(q('f3')+1.,q('f3')+2.,t),'r')
    text('DESI, the Dark Energy Spectroscopic Instrument',960,110,32,'im',tW,win(t,q('f3')+.6,q('g1')-.3),'m');text('Numbers: how many billion years ago the light set out',960,152,25,'i',(1.,.93,.75),win(t,q('f3',1)+1.,q('g1')-.3),'m')
    text('Simulated map in the shape of the survey. Distances and rulers are to scale.',960,1030,23,'i',tG,win(t,q('f3')+1.,q('g1')-.3),'m')
# ============ 7 the hint
_s=np.random.default_rng(1).multivariate_normal([W0,WA],[[.05**2,-.887*.05*.195],[-.887*.05*.195,.195**2]],6000)
_ga=np.linspace(.49,1,120);T0W=age(1,OM,H0,X);_gb=np.array([T0W-age(q_,OM,H0,X) for q_ in _ga]);_gx=X(_ga)*100;_lo,_hi=np.percentile(np.stack([X(q_,_s[:,0],_s[:,1]) for q_ in _ga])*100,[16,84],axis=1)
def s_hint(t):
    BG_(fb,k=1.2,seed=4.);X0,X1,YB,YT=330,1600,860,230;px=lambda b:X1-(X1-X0)*np.asarray(b)/8.;py=lambda v:YB-(YB-YT)*(np.asarray(v)-90)/25.
    a=ss(q('g1')+.2,q('g1')+1.2,t);add()
    for v in(90,95,100,105,110,115):line([[X0,py(v)],[X1,py(v)]],np.array([.05,.06,.08])*a,1.);text(f'{v}%',X0-18,py(v)+8,24,'i',tG,a,'r')
    for b in(8,6,4,2,0):text('today' if b==0 else f'{b}',px(b),YB+42,25,'i',tG,a,'m')
    text('billion years ago',(X0+X1)/2,YB+84,25,'i',tG,a,'m');text('Dark energy in each box of space, compared with today',X0,YT-50,30,'im',tW,a)
    f=ss(q('g2')+.2,q('g2',0,1),t)
    if f>0:
        xs=np.linspace(X0,X0+(X1-X0)*f,60)
        for i in range(0,60,2):line(np.stack([xs[i:i+2],np.full(2,py(100))],1),np.array([.75,.80,.9])*(.9-.3*ss(q('g2',1),q('g2',2),t)),2.)
    text('constant push',X0+20,py(100)+36,27,'i',tW,f)
    g=np.interp(t,[q('g2',1),q('g2',1,1)+.2,q('g2',2)+1.9,q('g2',3)+.2,q('g2',3)+3.],[8,6.9,4.37,4.2,0]) if t>q('g2',1) else 8.
    k=(_gb<=8)&(_gb>=g)
    if k.sum()>2:
        B=_gb[k];b_=ss(q('g2',1)+.3,q('g2',1)+1.2,t);fill(np.stack([px(B),py(_hi[k])],1),np.stack([px(B),py(_lo[k])],1),CY*.10*b_,0.)
        xy=np.stack([px(B),py(_gx[k])],1);line(xy,CY*.16,12);line(xy,CY*1.3,3.4);dots([xy[0]],[34],[CY*.7]);dots([xy[0]],[9],[np.array([2,2.4,2.6])])
    e=ss(q('g2',2)+2.,q('g2',2)+2.8,t)
    if e>0:line([[px(4.54),py(100)],[px(4.54),py(110.4)]],np.array([.5,.55,.62])*.45*e,1.);text('Earth forms',px(4.54),py(110.4)-14,27,'im',tW,e,'m')
    s=ss(q('g2',3)+2.6,q('g2',3)+3.4,t)
    if s>0:
        yk=py(_gx.max());line([[px(4.2),yk],[px(-.25),yk]],CY*.4*s,1.);arrow((px(-.17),yk),(0,(py(100)-yk)*s),CY*1.2,2.6,16);text('8% less',px(-.17)+18,(yk+py(100))/2+10,34,'im',tCY,s)
    text('Line: best fit to DESI, exploding stars, galaxy shapes and the oldest light (Dark Energy Survey, 2026). Band: 68% range. Scale starts at 90%.',960,1035,22,'i',tG,.9*win(t,q('g2',1)+.3,q('h1')-.2),'m')
# ============ 8 luck
def s_luck(t):
    k0=q('h2');rk=ss(k0+3.2,k0+4.6,t);a,b,cc,d=q('h2')+2.8,q('h2',1)+3.4,q('h3')+2.6,q('h4')+1.2
    lg=np.log(np.array([37465,728,370,1744278.]));y=lambda n:np.log(n)
    N=np.exp(kf(t,(q('h1'),lg[0]),(q('h2',1)+1.6,lg[0]),(q('h2',1)+4.2,lg[1]),(q('h3')+1.,lg[1]),(q('h3')+3.2,lg[2]),(q('h4')+.3,lg[2]),(q('h4')+3.6,lg[3]))[()]) if 0 else float(np.exp(kf(t,(q('h1'),lg[0]),(q('h2',1)+1.6,lg[0]),(q('h2',1)+4.2,lg[1]),(q('h3')+1.,lg[1]),(q('h3')+3.2,lg[2]),(q('h4')+.3,lg[2]),(q('h4')+3.6,lg[3]))))
    nx=max(int(round(np.sqrt(N*1.9))),2);nz=max(int(round(N/nx)),2);red=(nx//2+0,nz//2)
    s=np.sqrt(N);dr=(t-q('h1'));z0=kf(t,(q('h1'),.22),(q('h2')+.5,1.),(q('h4')+5,1.));D=s*.98*z0+2.5;c=Cam((D*.06*np.sin(dr*.1),D*.62,D*.95),(0,0,-s*.02*z0),42)
    p=beads(c,nx,nz,red,rk)
    t1=[('1 in 37,000','early 2025, strongest combination',q('h2')+2.9,q('h2',1)+1.6),('1 in 700','late 2025, exploding stars rechecked',q('h2',1)+3.5,q('h3')+1.),('1 in 370','2026, Dark Energy Survey, six years of data, with DESI and the oldest light',q('h3')+2.6,q('h4')+.3),('1 in 1.7 million','the usual bar for a discovery',q('h4')+2.4,q('h4',1)-.15)]
    for n,m,u,v in t1:e=win(t,u,v,.5,.4);text(n,960,170,84,'c',(1,.97,.92),e,'m');text(m,960,222,28,'i',tG,e,'m')
    text('The chance that luck alone would look this strong, if the push were constant',960,1030,24,'i',tG,win(t,q('h2')+.5,q('h4',1)-.1),'m')
    text('a hint',960,190,92,'c',(1,.97,.92),win(t,q('h4',1)+.1,q('i1')-.2,.5,.4),'m')
# ============ 9 futures : calculated light cones
FU={n:np.load(n+'.npz') for n in('const','fade','coll')}
C_G=1. # light: 1 Gly per Gyr
class LC:
    def __init__(s,n):
        d=FU[n];s.t,s.a,s.t0=d['t'],d['a'],float(d['t0']);k=s.a>0;s.t,s.a=s.t[k],s.a[k];e=np.concatenate([[0],np.cumsum(np.diff(s.t)*.5*(1/s.a[1:]+1/s.a[:-1]))]);s.e=e+3.35*(s.a[0]/.01)**.5*0+2*s.t[0]/s.a[0]*1.5 # conformal time, matter era start
    def see(s,T,chi):
        """T Gyr from now -> (angular distance Gly, 1+z)"""
        to=min(s.t0+T,s.t[-1]);eo=np.interp(to,s.t,s.e);ao=np.interp(to,s.t,s.a);em=eo-chi;ae=np.interp(em,s.e,s.a);vis=em>s.e[0]*1.6;return ae*chi,ao/ae,vis
LCS={n:LC(n) for n in FU}
r_=np.random.default_rng(21);NF_=2100;FC=.16+30*r_.random(NF_)**.62;FX=r_.uniform(0,960,NF_);FY=r_.uniform(0,1080,NF_);FLy=r_.integers(0,NG,NF_);FRt=r_.uniform(0,TH,NF_);FS=r_.lognormal(0,.3,NF_)
_near=[(.16,250,330,1),(.22,700,560,0),(.27,300,760,9),(.35,620,200,6),(.42,130,560,4),(.40,830,800,8),(.5,480,430,2),(.62,850,330,5),(.7,90,170,7)]
for i,(c_,x_,y_,l_) in enumerate(_near):FC[i],FX[i],FY[i],FLy[i],FS[i]=c_,x_,y_,l_,1.15
FC[len(_near):]=np.maximum(FC[len(_near):],.8);_n9=len(_near);FC[_n9:_n9+46]=r_.uniform(.45,2.6,46)
def zcol(z1): # colour of a sunlike spectrum shifted by 1+z (Planck 5800 K bands at 450, 550, 620 nm), brightness compressed
    lam=np.array([620.,550.,455.])*1e-9;T=5800./z1[:,None];B=lam**-5/(np.exp(np.minimum(.014388/(lam*T),600))-1);T0=5800.;B0=lam**-5/(np.exp(.014388/(lam*T0))-1);r=B/B0;L=r.max(1);h=r/np.maximum(L[:,None],1e-300);return h**.95*np.clip(L,1e-300,60)[:,None]**.33
def panel(lc,T,x0,w,seed=0,gain=1.):
    D,z1,vis=lc.see(T,FC);s=np.maximum(95.*(.3/D)**.66*FS,2.6);col=zcol(z1)*np.where(vis,1,0)[:,None]*np.clip(.55+s[:,None]/40,.55,1.35)*gain
    # points smaller than a pixel lose light with distance (compressed the same way)
    sm=np.minimum(30./D*FS*.92/2.6,1.)**.35*(1-.72*(1-ss(190,290,FY)))*(1-.6*ss(930,1000,FY));col=col*sm[:,None];sx=w/960.;x=x0+FX*sx
    o=np.argsort(-D);gals(x[o],FY[o]-20,s[o],FRt[o],col[o]*1.6,FLy[o],(int(x0),0,int(w),H));return z1
_fs=np.random.default_rng(9);SX=_fs.uniform(0,1920,900);SY=1080-np.abs(_fs.normal(0,.16,900))*1080*(1+.0*SX);SB=_fs.pareto(1.7,900).clip(0,9)*.10+.05;SCo=np.stack([_fs.uniform(.85,1.2,900),_fs.uniform(.75,1,900),_fs.uniform(.6,1.1,900)],1)
def home(k=1.): # our own galaxy, always with us
    add();blob(960,1130,640,62,np.array([.20,.155,.12])*k);blob(960,1100,900,130,np.array([.05,.045,.05])*k);dots(np.stack([SX,SY],1),2.2+SB*2.2,SCo*(SB*1.5+.12)[:,None]*k)
def s_fut(t):
    BG_(fb,k=.5,seed=9.);T=float(np.interp(t,[q('i1',4)+.2,q('i2')+.4,q('i2',1)-.3,q('i2',1)+1.8,q('i2',1,1)+.3,q('i2',2)+4.8,q('i2',2)+5.2],[0,5,20,46,78,150,150]))
    a=ss(q('i1')-.1,q('i1')+.8,t);panel(LCS['const'],T,0,960,gain=a);panel(LCS['fade'],T,960,960,gain=a);home(a*.8)
    add();line([[960,205],[960,1005]],np.array([.35,.38,.42])*a,1.2)
    text('the push stays constant',480,92,38,'im',tCY,ss(q('i1',2),q('i1',2)+.6,t),'m');text('the push fades away',1440,92,38,'im',tAM,ss(q('i1',3),q('i1',3)+.6,t),'m')
    h=win(t,q('i1',4)-.3,q('i4')-.1)
    if h>0:text(f'{T:.0f} billion years from now' if T>=.5 else 'today',960,170,44,'c',(1,.97,.92),h,'m')
    text('our own galaxy',960,1000,25,'i',tW,win(t,q('i1',1)+1.4,q('i1',4)) + win(t,q('i2',2)+4.3,q('i3')-.1),'m')
    text('Distance, colour and dimming of each galaxy calculated. Galaxies enlarged, shrinking and dimming toned down, aging of stars left out. Right: one worked example.',960,1052,22,'i',tW,.9*win(t,q('i1',3)+.5,q('i4')-.1),'m')
def s_coll(t):
    BG_(fb,k=.5,seed=9.);lc=LCS['coll'];Te=lc.t[-1]-lc.t0;t0=q('i4');u=np.clip((t-t0-.4)/(q('i4',0,1)+.45-t0-.4),0,1);T=Te*(1-(1-u)**1.9)*.9992
    D,z1,vis=lc.see(T,FC*1.);s=np.maximum(30./D*FS*1.5,2.3).clip(0,900);r=np.random.default_rng(4);x=(FX+960*(FLy%2>0)*1.);x=np.where(np.arange(NF_)<9,FX*1.9+40,x);col=zcol(z1)*np.where(vis,1,0)[:,None]*np.minimum(30./D*FS/2.3,1.)[:,None]**.5*1.5*np.clip((700-s)/500,.1,1)[:,None];o=np.argsort(-D);gals(x[o],FY[o]-20,s[o],FRt[o],np.minimum(col[o],9),FLy[o]);home(.8)
    n=text(f'{T:.0f} billion years from now' if T>=.5 else 'today',960,170,44,'c',(1,.97,.92),win(t,t0+.2,q('j1')-.9),'m');text('if the push turned into a pull',960,92,38,'im',tR,win(t,t0+.4,q('j1')-.9),'m')
    text('One published model (Luu, Qiu and Tye, 2025), recalculated. Not a prediction.',960,1052,23,'i',tW,win(t,t0+.6,q('j1')-.9),'m')
    return u
# ============ 10 close
def s_recap(t):
    t0=q('j1');L=.8*2**ss(t0+2.4,q('j1',2)+1.5,t);an=-.50-.02*(t-t0);d=5.0;c=Cam((d*np.sin(an),1.6,d*np.cos(an)),(0,.85,0),36);camu(BOX.p,c);BOX(fb,L=float(L),glow=.62,tm=float(t),ed=.62);P=(MP+.018*np.sin(MPh+t*np.array([.5,.4,.6])))*L;P[:,1]+=.16+L*.5;grains(c,P,MR,MC,.9,-1,.16);grains(c,P,MR,MC,.9,1,1.)
def s_end(t):
    t0=q('j2')-.3;u=t-t0;y=2.6+.24*u+.0105*u**2.45;p=follow(y,.10,.15);z=1478*1.08;n=.72+.28*ss(4,14,u);b=sky(p,z,n,t*1.+300,(.0,6.,y,.19),t*1.6)
    gl=ss(9,15,u);add();dots([[b[0],1080-b[1]]],[30],[np.array([1.2,.6,.3])*.5*gl])
# ============ timeline
CUT=[]
def mixfade(f1,f2,t,a,b): pass
def fade2(t,a,d=.45): return ss(a-d,a,t)*1.
def frame(t):
    QT.clear();fd=1.;ex=1.;bk=.085
    ed=[('ball',0,15.7),('gal',15.7,q('b2')-.25),('sn',q('b2')-.25,q('b4')-.15),('name',q('b4')-.15,q('c1')-.15),('box',q('c1')-.15,q('d1')-.2),('earth',q('d1')-.2,q('d1',1)+4.8),('sand',q('d1',1)+4.8,q('d2')+.35),('seventy',q('d2')+.35,q('e1')-.2),('tug',q('e1')-.2,q('f1')-.25),('map',q('f1')-.25,q('g1')-.1),('hint',q('g1')-.1,q('h1')-.2),('luck',q('h1')-.2,q('i1')-.2),('fut',q('i1')-.2,q('i4')-.05),('coll',q('i4')-.05,q('j1')-.25),('recap',q('j1')-.25,q('j2')-.2),('end',q('j2')-.2,DUR+1)]
    for n,a,b in ed:
        if a<=t<b:break
    d=.32;fd=1.
    if n not in('ball','gal'):fd=min(fd,ss(a,a+d,t))
    if n not in('ball','fut') :fd=min(fd,1-ss(b-d,b,t))
    if n=='ball':
        sp=s_ball(t);fd=ss(0,.8,t);ex=1.12
        if t>13.7:
            pass
        g=ss(14.0,15.7,t)
        if g>0:a_=.62*np.exp((t-14)*.030);field(t,a_,Cam((0,0,19),(0,0,0),50),g)
    elif n=='gal':s_gal(t,1.);s_title(t);text('galaxies drawn far larger than life',960,1030,23,'i',tG,win(t,q('b1')+.5,q('b1',2)),'m')
    elif n=='end':s_end(t);ex=1.12;fd=min(fd,1-ss(DUR-1.6,DUR-.1,t))
    elif n=='coll':
        u=s_coll(t);
        if u>.93:ex=1+9*ss(.93,1.,u)
    else:globals()['s_'+n](t)
    if n=='sand':bk=.05
    if n in('gal','name','seventy','fut'):bk=.05
    if n=='box' or n=='recap':ex=1.15
    finish(int(t*24),ex,1,bk);flush()
    r=read()
    return (r*float(fd)).astype('u1') if fd<1 else r
