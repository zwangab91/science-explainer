from eng import *
from scipy.ndimage import gaussian_filter1d
import eng
S=RT+'/sim/'
def rel(t,id,i=0): return t-q(id,i)
# ---------------- glass scenes
def pv(d,f,n): f=int(min(max(f,0),n-1));return vol(f'{S}{d}{"" if d.startswith("rings") else "/"}{f:04d}.gz')
NP,NP2,NS=945,660,215 # recorded frames: pour and pour2 (288 a second of real time), stir (48)
T0=3.0 # milk enters
Tp=1.25
def streampos(T): ph=T*9;c=.4375;return .8*np.sin(ph*1.3)*c,.8*np.sin(ph+1)*c
def pourargs(T): # width of the falling stream follows the simulated inflow
    a=float(min(1,max(0,(T+.04)/.05))*min(1,max(0,(Tp-T)/.25)))**.5;x,y=streampos(T);return dict(stream=a,sx=x,sy=y,srr=2.5,tp=T)
def gl(v,cam,seed,sig=1.5,w=1440,h=810,spp=2,**k): return up(glass(v,cam,w,h,spp,seed,sig,**k))
def s_open(t,n):
    if t<10.55:
        T=(t-T0)/4;v=pv('pour',T*288,NP) if T>=0 else None;c=kf(t,(0,(16,-350,90,0,0,58,25)),(5,(8,-310,80,0,0,60,22.5)),(10.6,(-20,-275,72,0,0,58,20.5)))
        k=pourargs(T) if T>-.055 else {}
        if -.06<T<0: pass
        a=gl(v,c,n,**k);im=tone(a,n,expo=1-.24*win(t,7.8,10.6,.8,.1)-.18*float(ss(10.2,10.5,t)),fade=.7+.3*ss(0,.9,t))
        al=win(t,8.0,10.75,.7,.3);text(im,'Turbulence',W/2,470,150,'cb',(1,.985,.95),al,'m',2,sh=.75);text(im,'Why is stirred milk still unsolved?',W/2,545,40,'c',(1,.95,.86),win(t,8.5,10.75,.7,.3),'m',.5,sh=.8)
        text(im,'Computed flow, slowed down 4 times',60,1032,24,'i',tG,win(t,4.4,7.8))
        return im
    u=t-10.55;T=(10.55-T0)/4+u/12;v=pv('pour',T*288,NP);e=q('b1')-.35-10.55
    if u<9: c=kf(u,(0,(-60,-190,60,0,0,46,15.5)),(9,(-105,-165,64,0,0,44,14.5)))
    else: c=kf(u,(9,(90,-200,74,0,0,48,16)),(e,(60,-214,68,0,0,44,17)))
    a=gl(v,c,n,**(pourargs(T)));im=tone(a,n,expo=.76,fade=1-ss(e-.5,e,u))
    [text(im,l,24,1000+32*i,24,'i',tG,win(t,10.9,13.7),sh=.8) for i,l in enumerate(('Slowed down','12 times'))];al=win(t,q('a2',1)+1.2,q('a2',2)-.1);text(im,'“…that is very old, and that has not been solved.”',W/2,190,46,'ci',(1,.95,.86),al,'m',sh=.9);text(im,'Richard Feynman, The Feynman Lectures on Physics, 1963',W/2,238,24,'i',tG,al,'m',sh=.9)
    return im
# ---------------- pipe
D=84;LX=D*9;NFS,NFP=200,640
def pipe_layer(v,cam,seed,w=1280,h=720,col=((1.35,.22,.10),)*2,sig=.55): return up(dye(v,None,cam,w,h,col=col,light=(-.2,-.5,.85),sig=sig,amb=.30,step=.6,seed=seed))
def pipe_glass(cam,yc=44.,zc=44.,R=42.,Rw=4.):
    """thin glass pipe standing in water: soft bright edges, seen by the camera (1/z perspective)"""
    o=np.array(cam[:3]);f=np.array(cam[3:6])-o;f/=np.linalg.norm(f);r=np.cross(f,(0,0,1));r/=np.linalg.norm(r);u=np.cross(r,f);k=2*np.tan(np.radians(cam[6]/2))/H
    X=(_xx-W/2)*k;Y=(_yy-H/2)*k;d=[f[i]+r[i]*X-u[i]*Y for i in range(3)];dl=np.sqrt(d[0]**2+d[1]**2+d[2]**2);d=[x/dl for x in d]
    oy,oz=o[1]-yc,o[2]-zc;A=d[1]**2+d[2]**2;B=oy*d[1]+oz*d[2];b=np.sqrt(np.maximum(oy*oy+oz*oz-B*B/A,0));t=-B/A;up_=(oz+t*d[2])>0;x=o[0]+t*d[0]
    e=lambda c,s:np.exp(-((b-c)/s)**2);inside=1-ss(R+Rw-.4,R+Rw+.4,b)
    I=e(R+Rw*.75,.9)*1.0+e(R+.2,.8)*.55+.10*ss(R*.6,R+Rw,b)*inside
    I=I*np.where(up_,1.,.45)+np.where(up_,e(R*.80,2.6)*.35,0)*(.75+.25*np.sin(x*.01))
    return I,inside,x
from eng import _xx,_yy
def waterbg(t=0):
    g=np.exp(-(((_xx-W*.5)/900)**2+((_yy-H*.42)/420)**2))[...,None];return F_(.010,.020,.034)+g*F_(.045,.095,.13)
BG=waterbg()
def pipe_scene(v,cam,n,dim=1.):
    I,ins,x=pipe_glass(cam);l=pipe_layer(v,cam,n);bg=BG*(1+.35*ins[...,None]);a=bg*(1-l[...,3:])+l[...,:3];return a+I[...,None]*F_(.55,.80,1.)*.42*dim
def pf(d,f): return pv(d,f,NFS if d=='pipeslow' else NFP)
def s_pipe(t,n):
    b1,b2,b3,b4,c1=q('b1'),q('b2'),q('b3'),q('b4'),q('c1');A=b1-.35;tq=q('b2',0,1)-.1
    if t<tq+.25:
        u=t-A;c=kf(t,(A,(150,-330,120,250,44,44,33)),(q('b1',2),(300,-420,96,370,44,44,33)),(tq,(380,-400,80,390,44,44,33)))
        v=pf('pipeslow',max(0,(t-(b1+1.6))*24));im=tone(pipe_scene(v,c,n),n,fade=ss(A,A+.6,t))
        text(im,'Osborne Reynolds’s experiment, 1883',W/2,150,38,'c',(1,.96,.9),win(t,q('b1',1)+.3,q('b1',1)+5.8),'m');text(im,'Slow',W/2,900,44,'cb',tCY,win(t,q('b1',2),tq+.2),'m')
        text(im,'Computed flow in a pipe. The slow flow is shown sped up.',60,1032,24,'i',tG,win(t,q('b1',1)+.3,q('b1',2)+3))
        return im
    if t<b4-.3:
        c=kf(t,(tq,(250,-400,80,300,44,44,33)),(b3,(420,-400,96,420,44,44,31)),(b4,(470,-330,110,470,44,44,31)))
        v=pf('pipe',(t-tq)*24);im=tone(pipe_scene(v,c,n),n);text(im,'Fast',W/2,900,44,'cb',tAM,win(t,tq+.3,b3+.2),'m');text(im,'Same water, same pipe, 9 times the speed',W/2,900,36,'c',(1,.96,.9),win(t,b3+.1,b4-.4),'m');return im
    # tug of war: both pipes, one balance
    im=np.zeros((H,W,3),f4);c=(LX/2,-930,44,LX/2,44,44,31);k=(H/2)/np.tan(np.radians(15.5))/1194
    hv=float(kf(t,(q('b4',1),0),(q('b4',2),1),(q('b4',3),1),(q('b4',3)+1,-1),(q('b4',6)-.1,-1),(q('b4',6)+1,1)))
    a=BG*.55;fr=(t-tq)*24
    for d,y,f in(('pipeslow',-262,190),('pipe',40,fr)):
        I,ins,x=pipe_glass(c);l=pipe_layer(pf(d,f),c,n,1920,1080);I=I*ss(-40,30,x)*(1-ss(LX-30,LX+40,x))
        lit=.55+.45*((hv<0)==(d=='pipeslow'))*abs(hv) if t>q('b4',4)-.3 else .8
        R_=lambda z:np.roll(z,y,0);a=a*(1-R_(l[...,3:])*lit)+(R_(l[...,:3])+R_(I)[...,None]*F_(.55,.80,1.)*.40)*lit
    fo=ss(c1-.5,c1-.12,t);im=tone(a,n,fade=ss(b4-.3,b4+.2,t)*(1-fo));al=win(t,b4,c1-.2)
    y=880;x0,x1=560,1360;xk=(x0+x1)/2+hv*330;cl=np.array(tCY)*(1-hv)/2+np.array(tAM)*(1+hv)/2
    def g(d,s,m): d.rounded_rectangle(s(x0,y-4,x1,y+4),4*m,fill=rgba((.35,.42,.5),al*.8));d.line(s((x0+x1)/2,y-16,(x0+x1)/2,y+16),fill=rgba((.8,.85,.9),al*.8),width=2*m);d.ellipse(s(xk-17,y-17,xk+17,y+17),fill=rgba(cl,al))
    draw(im,g,500,840,1420,920);text(im,'Stickiness',x0-34,y+13,42,'cb',tCY,al*(.55+.45*max(0,-hv)),'r');text(im,'Momentum',x1+34,y+13,42,'cb',tAM,al*(.55+.45*max(0,hv)),'l')
    text(im,'In a pipe, the balance tips at a “Reynolds number” of about 2,000',W/2,962,28,'i',tG,win(t,q('b4',7)-.6,c1-.3),'m')
    text(im,'slow',96,288,34,'c',tCY,al);text(im,'fast',96,590,34,'c',tAM,al);text(im,'Both pipes have the same bump on the wall near the start.',60,1032,24,'i',tG,win(t,q('b4',4),c1-.3))
    return im
# ---------------- crashing rings
RN=320;RZ=128;NR=360
def ringf(t): # film time -> recorded frame
    a=q('c1',1)+.4;t0=q('c1')-.1;return (t-a)*24 if t>a+1 else 24*(t-t0)/(a+1-t0)
def s_rings(t,n):
    c1,c3=q('c1'),q('c3');f=ringf(t);a,b=lerp('rings/a',f,NR),lerp('rings/b',f,NR);c=RN/2
    p=kf(t,(c1-.3,(78,0,.05,20)),(q('c1',1)+4.5,(62,.35,.30,24)),(q('c2',2),(50,.8,.55,33)),(q('c2',3)+2.4,(18,1.15,.85,24)));d=430.;el=np.radians(p[0]-0.);az=p[1]
    el=np.radians(kf(t,(c1-.3,4.),(q('c1',1)+4.5,12.),(q('c2',2),52.),(q('c3'),38.)));tgt=kf(t,(q('c2',1),(c,c,RZ/2)),(c3,(c+28,c-52,RZ/2)));cam=(tgt[0]+d*np.cos(el)*np.sin(az),tgt[1]-d*np.cos(el)*np.cos(az),tgt[2]+d*np.sin(el),*tgt,float(p[3]))
    l=up(dye(a,b,cam,1440,810,sig=.42,amb=.16,light=(-.55,-.35,.75),step=.6,seed=n));bg=BG*.38;im=tone(bg*(1-l[...,3:])+l[...,:3]*1.02,n,fade=ss(c1-.3,c1+.2,t)*(1-ss(c3-.45,c3-.1,t)))
    text(im,'Computed flow, after ring-crash experiments at Harvard',60,1032,24,'i',tG,win(t,q('c1',1)+.8,q('c2')-.2));return im
# ---------------- the turbulence box
BN=224;NB=300
def lerp(d,f,n): # recorded frames blended, for slow playback
    f=float(np.clip(f,0,n-1));i=int(f);w=f-i;a=pv(d,i,n);return a if w<.02 else a*np.float32(1-w)+pv(d,i+1,n)*np.float32(w)
def bx(f,cam,w=1152,h=648,**k): return up(box(lerp('box',f,NB),cam,w,h,**k))
def flycam(x,yaw,pitch=-.12,fov=42,roll=0): return (*x,x[0]+np.sin(yaw)*np.cos(pitch),x[1]+np.cos(yaw)*np.cos(pitch),x[2]+np.sin(pitch),fov)
VB=np.exp(-(((_xx-W*.5)/1000)**2+((_yy-H*.5)/620)**2))[...,None]*F_(.012,.030,.050)+F_(.004,.007,.014)
def boxbg(t,n,x0,v,yaw,yv=0,rate=1.,f0=0,**k):
    u=t-f0[1] if isinstance(f0,tuple) else t;fr=(f0[0] if isinstance(f0,tuple) else f0)+u*24*rate;x=np.array(x0)+np.array(v)*u;k={**dict(step=.8),**k};l=bx(fr,flycam(x,yaw+yv*u),seed=n,**k);return VB*.6*(1-l[...,3:])+l[...,:3]
def s_whirl(t,n):
    c3,c4,d1=q('c3'),q('c4'),q('d1');u=t-c3
    a=boxbg(t,n,(40,-30,140),(1.2,5.0,-1.),.15,.012,.6,(0,c3-.1),far=300,thr=kf(t,(c3,.33),(d1,.26)),hot=.62,gain=1.6)
    im=tone(a,n,fade=ss(c3-.1,c3+.35,t)*(1-ss(d1-.45,d1-.1,t)));A=win(t,q('c3',1)-.1,c4-.1)
    L1=[('Big whirls have little whirls',q('c3',1)),('that feed on their velocity,',q('c3',1)+1.75),('and little whirls have lesser whirls,',q('c3',2)),('and so on to viscosity.',q('c3',2)+2.1)]
    for i,(s,z) in enumerate(L1): text(im,s,W/2,430+i*74,58,'ci',(1,.96,.88),A*ss(z,z+.4,t),'m',sh=1.)
    text(im,'Lewis Fry Richardson, 1922',W/2,762,26,'i',tG,A*ss(q('c3',2)+2.4,q('c3',2)+3,t),'m',sh=1.)
    text(im,'Viscosity = stickiness',W/2,930,40,'c',(1,.96,.88),win(t,c4,c4+3.2),'m',sh=1.);text(im,'Computed turbulence. Bright threads are where the water spins fastest.',60,1032,24,'i',tG,win(t,c4+.6,d1-.4));return im
# ---------------- the rule
def arrow(d,s,m,x0,y0,x1,y1,col,w=5,hd=20):
    v=np.array([x1-x0,y1-y0],float);l=np.hypot(*v)
    if l<4: return
    u=v/l;p=np.array([-u[1],u[0]]);e=np.array([x1,y1]);b=e-u*min(hd,l*.7);d.line(s(x0,y0,*b),fill=col,width=int(w*m));d.polygon(s(*e,*(b+p*hd*.5),*(b-p*hd*.5)),fill=col)
def s_rule(t,n):
    d1,d2,d3=q('d1'),q('d2'),q('d3')
    if t<d2-.2:
        a=boxbg(t,n,(150,60,60),(3.,2.,1.),.9,.02,.5,(60,d1-.1),far=240,thr=.30,hot=.65,gain=.50,w=960,h=540);im=tone(a,n,fade=ss(d1-.1,d1+.35,t)*(1-ss(d2-.55,d2-.2,t)))
        A=ss(d1+1.3,d1+1.9,t);cy=640;R=92
        # one bit of water and its neighbours
        A2=ss(q('d1',3)-.2,q('d1',3)+.5,t)
        def g(d,s,m):
            for i,j in((0,0),(1,0),(-1,0),(0,1),(0,-1)):
                al=A2*(1 if (i,j)==(0,0) else .55);x,y=W/2+i*250,cy+j*216;c_=(.30,.75,1.) if (i,j)==(0,0) else (.25,.45,.62);d.rounded_rectangle(s(x-R,y-R,x+R,y+R),18*m,fill=rgba(c_,al*.38),outline=rgba(c_,al),width=3*m)
                if (i,j)!=(0,0):
                    pu=.5+.5*np.sin(t*3+i+2*j);r0=250 if i else 216;L=(r0-2*R-14)*(.6+.4*pu);ux,uy=-i,-j;xs,ys=x+ux*(R+7),y+uy*(R+7);arrow(d,s,m,xs,ys,xs+ux*L,ys+uy*L,rgba(tAM,A2),6,18)
        draw(im,g,W/2-380,cy-330,W/2+380,cy+330)
        text(im,'$ρ (∂u/∂t + u·∇u) = −∇p + μ∇²u',W/2,205,62,'c',(1,.97,.9),A*(1),'m',sh=1.);text(im,'The Navier–Stokes equation, 1822 to 1845',W/2,262,26,'i',tG,A,'m',sh=1.);return im
    a=boxbg(t,n,(200,-20,200),(-2.5,6.,-3.),-.25,-.02,.8,(95,d2-.2),far=300,thr=.27,hot=.6,gain=1.6);im=tone(a,n,fade=ss(d2-.2,d2+.25,t)*(1-ss(d3-.4,d3-.05,t)));return im
# ---------------- how many points
def boxes(sz,xs,cam,cols,al,wd=1440,ht=810):
    """lit cubes standing on a floor (exact perspective)"""
    o=np.array(cam[:3],float);f=np.array(cam[3:6],float)-o;f/=np.linalg.norm(f);r=np.cross(f,(0,0,1));r/=np.linalg.norm(r);u=np.cross(r,f);k=2*np.tan(np.radians(cam[6]/2))/ht;ss2=2;w,h=wd*ss2,ht*ss2
    X,Y=np.meshgrid((np.arange(w)+.5)/ss2-wd/2,(np.arange(h)+.5)/ss2-ht/2);d=f+r*(X*k)[...,None]-u*(Y*k)[...,None];d/=np.linalg.norm(d,axis=-1,keepdims=True);D_=np.linalg.norm(o)
    img=np.zeros((h,w,3));tb=np.full((h,w),1e30);tf=np.where(d[...,2]<-1e-5,-o[2]/np.minimum(d[...,2],-1e-5),1e30);P=o+d*tf[...,None];g=np.exp(-(np.hypot(P[...,0],P[...,1])/(D_*1.1))**2)*(tf<1e29);img+=g[...,None]*np.array((.030,.045,.065))
    for s_,x,c,a in zip(sz,xs,cols,al):
        if a<=0: continue
        # contact shadow
        dx=np.maximum(np.abs(P[...,0]-x)-s_/2,0);dy=np.maximum(np.abs(P[...,1])-s_/2,0);img*=(1-.7*a*np.exp(-np.hypot(dx,dy)/(s_*.22))*(tf<1e29))[...,None]
    for s_,x,c,a in zip(sz,xs,cols,al):
        if a<=0: continue
        lo=np.array((x-s_/2,-s_/2,0));hi=np.array((x+s_/2,s_/2,s_));iv=1/np.where(np.abs(d)<1e-9,1e-9,d);a_,b_=(lo-o)*iv,(hi-o)*iv;n_=np.minimum(a_,b_);t0=n_.max(-1);t1=np.maximum(a_,b_).min(-1);hit=(t1>t0)&(t0>0)&(t0<tb);ax=n_.argmax(-1);p=o+d*t0[...,None];q_=(p-lo)/s_
        L_=np.array((.42,.72,1.))[ax];uv=np.stack([np.where(ax==0,q_[...,1],q_[...,0]),np.where(ax==2,q_[...,1],q_[...,2])],-1);ed=np.minimum(uv,1-uv).min(-1);pw=t0*k/s_;edge=np.exp(-(ed/np.maximum(.006,pw*.9))**2)
        N_=10;gr=np.abs(((uv*N_+.5)%1)-.5).min(-1)/N_;fine=np.exp(-(gr/np.maximum(.0022,pw*.6))**2)*np.clip(1-pw*30,0,1);cc=np.array(c)
        col=cc*(L_*(.30+.25*uv[...,1]))[...,None]+cc*(edge*.9+fine*.22)[...,None];m=(hit*a)[...,None];img=img*(1-m)+col*m;tb=np.where(hit,t0,tb)
    return img.reshape(ht,2,wd,2,3).mean((1,3)).astype(f4)
CS=(1.,35000**(1/3),1e7**(1/3)) # side of a cube holding 1e9, 3.5e13 and 1e16 points
def s_count(t,n):
    d3,e1=q('d3'),q('e1');xs=(0,-52.,150.);z=kf(t,(d3-.1,np.log(1.9)),(q('d3',1)+.5,np.log(1.)),(q('d3',2)+.1,np.log(1.05)),(q('d3',2)+2.4,np.log(CS[2]*1.02)),(e1,np.log(CS[2]*1.08)))
    s=float(np.exp(z));m=float(ss(q('d3',2)+.1,q('d3',2)+2.4,t));cx=150*(s/CS[2])**1.15*.55*m;cam=(cx-1.0*s,-3.1*s,1.35*s,cx,0,.42*s,32)
    al=(float(ss(d3+.1,d3+.7,t)),float(ss(q('d3',3)-.1,q('d3',3)+.6,t)),float(ss(q('d3',2)-.1,q('d3',2)+.5,t)))
    a=up(boxes(CS,xs,cam,((1.0,.86,.62),(.25,.75,1.0),(1.,.42,.12)),al))
    im=tone(a+BG*.12,n,fade=ss(d3-.05,d3+.35,t)*(1-ss(e1-.4,e1-.05,t)))
    o=np.array(cam[:3]);f=np.array(cam[3:6])-o;f/=np.linalg.norm(f);r=np.cross(f,(0,0,1));r/=np.linalg.norm(r);u_=np.cross(r,f);k=H/2/np.tan(np.radians(16))
    def pr(p): v=np.array(p)-o;zz=v@f;return W/2+v@r/zz*k,H/2-v@u_/zz*k
    A=al[0]*(1-ss(q('d3',2)-.1,q('d3',2)+.4,t));text(im,'One stirred glass',W/2,104,46,'cb',(1,.93,.8),A,'m');text(im,'about 1,000,000,000 points',W/2,152,32,'i',tW,A,'m')
    A=float(ss(q('d3',2)+2.2,q('d3',2)+2.8,t));x,y=pr((150,0,CS[2]));text(im,'The air around an airliner',x,max(70,y-112),44,'cb',tAM,A,'m');text(im,'about 10,000,000,000,000,000 points',x,max(118,y-66),30,'i',tW,A,'m')
    A=al[1]*A;x,y=pr((-52,0,CS[1]));text(im,'Biggest turbulence',x-46,y-158,38,'cb',tCY,A,'m');text(im,'simulation so far (2026)',x-46,y-118,38,'cb',tCY,A,'m');text(im,'35,000,000,000,000 points',x-46,y-76,28,'i',tW,A,'m')
    A2=float(ss(q('d3',3)+1.2,q('d3',3)+1.8,t));x,y=pr((0,-.5,0));
    def g(d,s_,m_): d.line(s_(x+4,y+62,x+1,y+12),fill=rgba(tAM,A2*.9),width=3*m_)
    if A2>0: draw(im,g,x-60,y,x+60,y+80);text(im,'one stirred glass',x-14,y+100,28,'c',(1,.93,.8),A2,'m')
    text(im,'Rough estimates. Each cube’s volume shows the number of points.',60,1032,24,'i',tG,win(t,q('d3',1)+.5,e1-.5));return im
# ---------------- twice the same pour; the average
@lru_cache(2)
def meancloud(f):
    """swirls averaged away: mean over all directions round the glass, both pours and nearby moments"""
    a=0
    for d in('pour','pour2'):
        for g in range(-18,19,6): a=a+vol(f'{S}{d}/{int(np.clip(f+g,0,NP2-1)):04d}.gz')
    a=a/14;n=a.shape[1];c=n/2-.5;y,x=np.mgrid[0:n,0:n];r=np.hypot(x-c,y-c);k=np.minimum(r.astype(int),n//2);fr=np.minimum(r-k,1);cnt=np.bincount(k.ravel(),minlength=n//2+2)
    P=np.array([np.bincount(k.ravel(),q_.ravel(),minlength=n//2+2)/np.maximum(cnt,1) for q_ in a]) # height by radius
    P[:,-4:]=P[:,-5:-4];P=np.c_[P[:,20:0:-1],P];P=gaussian_filter1d(gaussian_filter1d(P,7,0,mode='nearest'),3.5,1,mode='nearest')[:,20:]
    return (P[:,k]*(1-fr)+P[:,np.minimum(k+1,n//2+1)]*fr).astype(f4)
def split(vs,cam,n,ks,seam=True):
    o=[]
    for j,(v,k) in enumerate(zip(vs,ks)): o.append(up(glass(v,cam,720,810,2,n*2+j,1.5,**k),960,1080))
    a=np.concatenate(o,1);a[:,956:964]=F_(.002,.003,.005);return a
def s_twice(t,n):
    e1,e2,e3=q('e1'),q('e2'),q('e3');ta=q('e1',1)-.3
    if t<e2-.25:
        T=(t-ta)/4-.03;f=T*288;c=(0,-330,78,0,0,60,23.5);v=[pv(d,f,NP2) if T>=0 else None for d in('pour','pour2')];k=[pourargs(T) if T>-.05 else {} for _ in v]
        if k[1]: k[1]=dict(k[1],sx=k[1]['sx']+.22)
        im=tone(split(v,c,n,k),n,fade=ss(e1-.05,e1+.35,t));A=win(t,ta+.2,e2-.3);text(im,'First pour',480,985,36,'c',(1,.95,.86),A,'m',sh=.9);text(im,'Second pour, moved 0.2 mm',1440,985,36,'c',(1,.95,.86),A,'m',sh=.9);return im
    f=500+(t-e2)*17;m=ss(q('e2',2)-.2,q('e2',2)+1.2,t);v=lerp('pour',f,NP2);b=lerp('pour2',f,NP2);g=int(f//4)*4;w=np.float32((f-g)/4)
    if m>0: b=b*np.float32(1-m)+(meancloud(g)*(1-w)+meancloud(g+4)*w)*np.float32(m)
    c=(0,-330,78,0,0,60,23.5);k={}
    im=tone(split([v,b],c,n,[{},{}]),n,fade=1-ss(e3-.45,e3-.05,t));text(im,'What the milk really does',480,985,36,'c',(1,.95,.86),win(t,q('e2',2),e3-.2),'m',sh=.9);text(im,'The average',1440,985,36,'c',(1,.95,.86),win(t,q('e2',2),e3-.2),'m',sh=.9);text(im,'Estimated from both pours and all directions',1440,1032,24,'i',tG,win(t,q('e2',2)+.6,e3-.2),'m',sh=.9);return im
# ---------------- one answer short
def s_trap(t,n):
    e3,e4,f1=q('e3'),q('e4'),q('f1');a=boxbg(t,n,(60,120,30),(2.,1.5,2.),2.1,.012,.4,(40,e3-.1),far=240,thr=.30,hot=.65,gain=.38,w=960,h=540);im=tone(a,n,fade=ss(e3-.05,e3+.35,t)*(1-ss(f1-.4,f1-.05,t)))
    z=[q('e3',1),q('e3',2),q('e3',3)+.2,q('e3',3)+1.7,q('e3',4)+.1,q('e3',4)+1.2] # rule1 | unknown1 | rule2 | unknown2 | rule3 | unknown3
    pt=q('e4',1)+.6;y=520;w,h_=330,230;gap=90;names=['Average speed','Average push\nof the swirls','How that push\nmoves around','And the next…'];tm=[(z[0],z[0]),(z[1],z[2]),(z[3],z[4]),(z[5],pt)]
    shift=kf(t,(z[1],0.),(z[1]+.6,1.),(z[3],1.),(z[3]+.6,2.),(z[5],2.),(z[5]+.6,3.));X=lambda i:W/2+(i-shift/2)*(w+gap)
    lab=[]
    def g(d,s,m):
        for i,(u0,k0) in enumerate(tm):
            A=ss(u0-.1,u0+.45,t);kn=ss(k0,k0+.5,t) if i else 1.
            if A<=0: continue
            x=X(i);c=np.array((.16,.46,.66))*kn+np.array((.10,.11,.14))*(1-kn);oc=np.array(tCY)*kn+np.array((1.,.45,.22))*(1-kn)
            if i==3: c=np.array((.42,.27,.08))*kn+np.array((.10,.11,.14))*(1-kn);oc=np.array(tAM)*kn+np.array((1.,.45,.22))*(1-kn)
            d.rounded_rectangle(s(x-w/2,y-h_/2,x+w/2,y+h_/2),20*m,fill=rgba(c,.88*A),outline=rgba(oc,A),width=4*m)
            if i: arrow(d,s,m,x-w/2-gap+12,y,x-w/2-12,y,rgba((.8,.86,.92),A*.9),5,22)
    draw(im,g,0,y-h_/2-10,W,y+h_/2+10)
    for i,(u0,k0) in enumerate(tm):
        A=float(ss(u0-.1,u0+.45,t));kn=float(ss(k0,k0+.5,t)) if i else 1.
        if A<=0: continue
        x=X(i);ls=names[i].split('\n');
        for j,s in enumerate(ls): text(im,s,x,y-36+j*42-(len(ls)-1)*21,36,'cb',tW,A,'m')
        text(im,'?',x,y+84,84,'cb',(1.,.52,.26),A*(1-kn),'m');text(im,'rule found' if i<3 else 'best guess',x,y+76,28,'i',tCY if i<3 else tAM,A*kn,'m')
    text(im,'Every rule asks for one more answer',W/2,300,46,'c',(1,.96,.88),win(t,q('e3',5)-.1,e4+2.),'m',sh=1.);text(im,'Tuned to match experiments',W/2,300,46,'c',tAM,win(t,pt,f1-.3),'m',sh=1.)
    return im
# ---------------- Kolmogorov's pattern
def spiral(d,s,m,x,y,R,ph,col,a,w):
    for arm in range(3):
        th=np.linspace(0,1,60);r=R*th**.8;an=ph+arm*2.0944-2.6*th;p=np.stack([x+r*np.cos(an),y+r*np.sin(an)],1)
        for i in range(0,58,2): d.line(s(*p[i],*p[i+1],*p[i+2]),fill=rgba(col,a*(.25+.75*th[i])),width=max(1,int(w*m*(.35+.65*th[i]))),joint='curve')
def s_kolm(t,n):
    f1,f2,g1=q('f1'),q('f2'),q('g1')
    if t<f2-.2:
        a=boxbg(t,n,(30,30,200),(2.,3.,-1.5),.7,.015,.5,(150,f1-.1),far=240,thr=.30,hot=.65,gain=.45,w=960,h=540);im=tone(a,n,fade=ss(f1-.05,f1+.35,t)*(1-ss(f2-.5,f2-.2,t)))
        z=(q('f1',1)+2.9,q('f1',2)+.6,q('f1',2)+2.4);xs=(560,1130,1420);Rs=(272,34,4.25);V_=(1,.5,.25);y=500;A=[float(ss(k-.3,k+.4,t)) for k in(z[0],z[1],z[2])]
        def g(d,s,m):
            for i in range(3):
                if A[i]>0:
                    # rim speed V: angle turned = V t / R
                    ph=-V_[i]*150*(t-f1)/Rs[i];spiral(d,s,m,xs[i],y,Rs[i],ph,tCY,A[i],12 if i==0 else 5 if i==1 else 1.8)
                    L=300*V_[i];arrow(d,s,m,xs[i]-L/2,858,xs[i]+L/2,858,rgba(tAM,A[i]),8,26)
            if A[2]>0: d.ellipse(s(xs[2]-46,y-46,xs[2]+46,y+46),outline=rgba((.7,.75,.8),A[2]*.6),width=2*m)
        draw(im,g,250,200,1700,900,2)
        for i,(p,v) in enumerate((('a big swirl','speed 1'),('8 times smaller','speed ½'),('64 times smaller','speed ¼'))): text(im,p,xs[i],800,32,'c',tW,A[i],'m',sh=1.);text(im,v,xs[i],920,34,'cb',tAM,A[i],'m',sh=1.)
        text(im,'Andrey Kolmogorov, 1941',W/2,140,40,'c',(1,.96,.88),win(t,q('f1',1)+.6,f2-.3),'m',sh=1.);return im
    b=q('f2',2);m=float(ss(b-.2,b+.6,t)*(1-ss(q('f2',3)-.2,q('f2',3)+.8,t)))
    a=boxbg(t,n,(230,10,60),(-3.,5.,2.),-.3,.02,.7,(68,f2-.2),far=300,thr=.27+.17*m,hot=.6-.02*m,gain=1.6+1.6*m)
    im=tone(a,n,fade=ss(f2-.2,f2+.25,t)*(1-ss(g1-.4,g1-.05,t)));text(im,'Only the most violent spots',W/2,930,38,'c',(1,.96,.88),win(t,b+.4,q('f2',3)-.1),'m',sh=1.);return im
# ---------------- the prize question
def s_prize(t,n):
    g1,h1=q('g1'),q('h1');a=boxbg(t,n,(100,200,120),(1.,2.,1.),3.6,.01,.35,(130,g1-.1),far=240,thr=.30,hot=.65,gain=.32,w=960,h=540);im=tone(a,n,fade=ss(g1-.05,g1+.35,t)*(1-ss(h1-.4,h1-.05,t)))
    x0,y0,x1,y1=560,800,1360,250;A=float(ss(g1+.3,g1+.9,t));u=float(ss(q('g1',2)-.1,q('g1',2)+3.6,t));xs=1180
    x=np.linspace(x0,xs-3,500);v=70/((xs-x)/(xs-x0))**.62;yy=y0-v;ok=yy>y1-30;x,yy=x[ok],yy[ok];k=max(2,int(len(x)*u))
    def g(d,s,m):
        arrow(d,s,m,x0,y0,x1,y0,rgba((.75,.8,.86),A),4,20);arrow(d,s,m,x0,y0,x0,y1-50,rgba((.75,.8,.86),A),4,20)
        for i in range(0,50,2): yq=y0-i*12; (yq>y1-40) and d.line(s(xs,yq,xs,yq-12),fill=rgba((1.,.5,.3),A*u*.8),width=2*m)
        if u>0: d.line(s(*np.stack([x[:k],yy[:k]],1).ravel()),fill=rgba(tCY,A),width=7*m,joint='curve');r=11;d.ellipse(s(x[k-1]-r,yy[k-1]-r,x[k-1]+r,yy[k-1]+r),fill=rgba((1,1,1),A))
    draw(im,g,500,150,1420,840)
    text(im,'speed',x0-24,y1-10,34,'c',tW,A,'r',sh=1.);text(im,'time',x1+18,y0+10,34,'c',tW,A,'l',sh=1.);text(im,'infinite speed?',xs+24,y1+16,34,'ci',(1.,.62,.4),float(ss(q('g1',2)+2.2,q('g1',2)+3,t)),'l',sh=1.)
    text(im,'Navier–Stokes problem: $1,000,000 prize, set in 2000',W/2,130,36,'c',(1,.96,.88),win(t,g1+.4,q('g1',3)-.1),'m',sh=1.)
    B=win(t,q('g1',3)+.3,h1-.3);text(im,'As of January 2027: none of these proofs has passed peer review. No prize awarded.',W/2,910,32,'i',tW,B,'m',sh=1.);text(im,'Some add an outside push. Others need none.',W/2,955,28,'i',tG,win(t,q('g1',3)+1.4,h1-.3),'m',sh=1.);return im
# ---------------- closing
def rod(T):
    sp=2*np.pi*1.4;ph=sp*T*T if T<.5 else sp*(T-.25);w=min(1,T/.5)
    if T>3.2: qq=min(1.,(T-3.2)/.4);ph=sp*(2.95+.4*(qq-qq*qq/2));w=1-qq
    return 17*np.cos(ph),17*np.sin(ph),w
def s_close(t,n):
    h1,h2=q('h1'),q('h2');ts=q('h2',2)-.35
    if t<q('h1',2)-.2:
        if t<q('h1',1)-.1: T=(t-h1+.1);v=pv('pour',560+T*24,NP);a=gl(v,kf(t,(h1,(0,-330,80,0,0,60,22)),(h1+3,(0,-300,78,0,0,60,21))),n);return tone(a,n,fade=ss(h1-.05,h1+.35,t))
        a=boxbg(t,n,(90,-10,230),(-1.,6.,-4.),.05,.01,.8,(20,q('h1',1)-.1),far=300,thr=.27,hot=.6,gain=1.6);return tone(a,n)
    if t<ts: a=gl(pv('stir',0,NS),kf(t,(q('h1',2)-.2,(-70,-200,72,0,0,52,17)),(h2,(-40,-230,76,0,0,54,18)),(ts,(10,-330,84,0,0,62,22))),n)
    else:
        T=(t-ts)/2;x,y,w=rod(T);z=12+90*max(0,1-T/.12)**2+110*ss(3.75,4.3,T);c=kf(t,(ts,(10,-330,84,0,0,62,22)),(DUR,(26,-318,96,0,0,60,21.5)));a=gl(pv('stir',T*48,NS),c,n,rod=(x,y,float(z)) if z<115 else None,tp=T)
    im=tone(a,n,fade=1-ss(DUR-1.3,DUR-.1,t));[text(im,l,60,(840,880,944,984)[i],32,'i',tW,win(t,q('h2',1)+.3,ts+.2),sh=.9) for i,l in enumerate(('Years for the specks','that make milk white.','Weeks for its sugar','and salts.'))];text(im,'Turbulence',W/2,1000,64,'cb',(1,.985,.95),win(t,DUR-4.2,DUR-.2,.8,.8),'m',1,sh=.7);text(im,'slowed down 2 times',60,1032,24,'i',tG,win(t,ts+.8,ts+4));return im
SC=[(lambda:q('b1')-.35,s_open),(lambda:q('c1')-.1,s_pipe),(lambda:q('c3')-.1,s_rings),(lambda:q('d1')-.1,s_whirl),(lambda:q('d3')-.05,s_rule),(lambda:q('e1')-.05,s_count),(lambda:q('e3')-.05,s_twice),(lambda:q('f1')-.05,s_trap),(lambda:q('g1')-.05,s_kolm),(lambda:q('h1')-.05,s_prize),(lambda:1e9,s_close)]
def frame(t):
    n=int(round(t*FPS))
    for e,f in SC:
        if t<e(): return (np.clip(f(t,n),0,1)*255+.5).astype('u1')
if __name__=='__main__':
    import sys
    for a in sys.argv[1:]: Image.fromarray(frame(float(a))).save(f'{RT}/out/st_{float(a):06.1f}.png')
