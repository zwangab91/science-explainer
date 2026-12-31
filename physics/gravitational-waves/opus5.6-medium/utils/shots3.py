from shots2 import *
from exr import rd,rda
from eng import _xx,_yy
PL='/tmp/gw/plates/'
_pl={}
def plate(n):
    if n not in _pl and n[:4]=='site':
        P=rda(PL+n+'.exr'); h,w=P.shape[:2]; c=Cam((-34,-30,8),(24,20,1),36) if n=='siteA' else Cam((-58,-60,50),(6,3,0),40)
        a_=c.arr(); a_[12]*=h/Hh; ro=math.radians(118); R=np.array([[math.cos(ro),-math.sin(ro),0],[math.sin(ro),math.cos(ro),0],[0,0,1]]); ti=math.radians(62); R2=np.array([[1,0,0],[0,math.cos(ti),-math.sin(ti)],[0,math.sin(ti),math.cos(ti)]])
        for k in(3,6,9): a_[k:k+3]=R2@R@a_[k:k+3]
        sk=np.zeros((h,w,3),f32); sky_render(sk,S,a_,1.3); q=c.proj([[c.p[0]+c.f[0]*1e4,c.p[1]+c.f[1]*1e4,c.p[2]]])[0,1]*h/Hh
        yy=np.arange(h)[:,None,None]; sk+=(np.exp(-np.clip(q-yy,0,None)/(h*.13))*np.array([.10,.085,.10])).astype(f32)
        _pl[n]=np.maximum(P[...,:3],0)*(2.6 if n=='siteA' else 6.5)+sk*(1-np.clip(P[...,3:4],0,1))
    if n not in _pl: _pl[n]=rd(PL+n+'.exr')
    return _pl[n]
# ---- O: 1.3 billion year trip ----
def shotO(t,fr):
    a=t0('f1')-.35; b=t0('f2')+1.45; q=t-a; o=buf(); o+=np.array([.0015,.0022,.0045],f32)
    galaxies(o,q*14+30,1500,.7)
    for k in range(3):
        R=((q*.5+k/3)%1.0); o=rwarp(o,60+R**1.6*1500,40+150*R,(10+34*R)*math.sin(math.pi*R),lum=.28*math.sin(math.pi*R))
    o*=(1-.8*ss(Hh-420,Hh-190,_yy))[...,None].astype(f32)
    y=post(o,fr,.7,.85,io(t,a,b,.35,.3))
    A=io(t,a+.3,b,.5,.3); x0,x1=260,W-260; Y=Hh-150; p=float(np.clip((q-.7)/(b-a-1.3),0,1)); p=p*p*(3-2*p)
    ov=buf(); poly(ov,[(x0,Y),(x1,Y)],1.2,(.28,.34,.45)); xp=x0+(x1-x0)*p; poly(ov,[(x0,Y),(xp,Y)],2.4,AMB*.9); glow(ov,xp,Y,9,1.6,1.0,.45,1.6)
    ev=((1200,'the collision'),(600,'first animals'),(230,'first dinosaurs'),(0,'us'))
    for my,s in ev:
        x=x0+(x1-x0)*(1-my/1300); poly(ov,[(x,Y-9),(x,Y+9)],1.6,(.7,.8,1.))
    y=np.clip(y+ov*A,0,1)
    for my,s in ev:
        x=x0+(x1-x0)*(1-my/1300); on=float(ss(-.02,.03,p-(1-my/1300))); text(y,s,x,Y-50,36,A*(.5+.5*on),'Light')
        text(y,'2015' if my==0 else ('about 1.2 billion years ago' if my==1200 else f'{my} million'),x,Y+48,28,A*(.45+.35*on),'Light')
    return y
# ---- P: LIGO plates ----
def crop(n,z,cx,cy):
    P=plate(n); h,w=P.shape[:2]; s=W/(w/z)   # z>=1 zoom
    M=np.array([[s,0,W/2-cx*w*s],[0,s,Hh/2-cy*h*s]],np.float64)
    return cv2.warpAffine(P,M,(W,Hh),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),M
def shotP1(t,fr):
    a=t0('f2')+1.45; b=t0('g1')-.35; k=(t-a)/(b-a); o,_=crop('siteA',1.03+.13*k,.5,.5+.01*k)
    return post(np.maximum(o,0),fr,.6,1.0,io(t,a,b,.4,.25))
def shotP2(t,fr):
    a=t0('g1')-.35; b=t0('g2')-.3; k=ss(a-1,b+1,t); z=1.32-.30*k; o,M=crop('siteB',z,.5,.5+.02*(1-k))
    c=Cam((-58,-60,50),(6,3,0),40); sc=2560/1920
    def pj(P): q=c.proj(P)[:,:2]*sc; return q*M[0,0]+M[:,2]
    g=ss(t0('g1')+.5,t0('g1')+1.7,t); o=np.maximum(o,0)*(1-.35*float(g))
    for ax in(0,1):
        u=np.linspace(8,8+392*float(g),40); P=np.zeros((40,3)); P[:,ax]=u; P[:,2]=.4
        if g>0: poly(o,pj(P),2.2,(3.2,.42,.16),.9)
    y=post(o,fr,.6,1.0,io(t,a,b,.25,.3))
    A=io(t,t0('g1')+1.4,b,.5,.3)
    for ax,s in((0,-1),(1,-1)):
        p=np.zeros((1,3)); p[0,ax]=62; x,yy=pj(p)[0]; text(y,'4 km',x+(80 if ax==0 else -80),yy+52,42,A,'Light')
    return y
# ---- Q: interferometer ----
def hq(t):
    a=t0('g4'); s=ss(a+.7,a+1.7,t); e=1-ss(t1('g4')+.1,t1('g4')+.8,t)
    if t<a+.7: return 0.
    q=t-a-.7
    return float(math.sin(q*2*math.pi/2.3)*s*e)
def wavy(ov,x0,x1,y,amp,ph,col,a,w=2.2):
    x=np.linspace(x0,x1,260); poly(ov,np.stack([x,y-amp*np.sin((x-x0)/70*2*np.pi/1.6+ph)],-1),w,np.array(col),a)
def shotQ(t,fr):
    a=t0('g2')-.3; b=t0('h1')-.3; h=hq(t); u=10+h*10; i=2*int(min(9,math.floor(u/2))); f=(u-i)/2
    lay=lambda k:plate(f'{k}_{i:02d}')*(1-f)+plate(f'{k}_{i+2:02d}')*f if f>.01 else plate(f'{k}_{i:02d}')
    on=float(ss(t0('g2')+.1,t0('g2')+.5,t)); match=float(ss(t0('g3')+1.5,t0('g3')+2.7,t))
    out=math.sin(h*math.pi*.5)**2
    pre=.55*float(ss(t0('g2')+4.3,t0('g2')+5.0,t))*(1-match)
    lvl=(pre+out*1.25)*(1 if t<b else 0)
    o=lay('base')+on*lay('beam')*.8+lvl*plate('out_10')
    c=Cam((-2.6,-16.2,10.4),(3.4,3.2,0),42)
    # travelling light packets
    q=t-t0('g2')-.2
    if on>0:
        for k in range(-2,60):
            s=(q-k*.55)*9.5     # path position from laser
            if s<0: continue
            Lx,Ly=14+1.2*h,14-1.2*h
            def at(v,L,ax):
                if v<7.2: return (-7.2+v,0,1)
                v-=7.2
                if v<L: d=v
                elif v<2*L: d=2*L-v
                else: return None
                return (d,0,1) if ax==0 else (0,d,1)
            for ax,L in((0,Lx),(1,Ly)):
                if s>9.5*40: continue
                p=at(s,L,ax)
                if p is None or (ax==1 and s<7.2): continue
                P=c.proj([p])[0]; glow(o,P[0],P[1],190/P[2]*.55+1.5,2.2,.9,.55,1.7)
    o=np.maximum(o,0); z=1.0+.05*float(ss(a,b,t)); o=cv2.warpAffine(o,np.array([[z,0,W/2*(1-z)],[0,z,Hh/2*(1-z)]]),(W,Hh),flags=cv2.INTER_LINEAR)
    y=post(o,fr,.65,.62,io(t,a,b,.3,.35))
    lab=lambda P:( (c.proj([P])[0,:2]-[W/2,Hh/2])*z+[W/2,Hh/2])
    A1=io(t,t0('g2')+.5,t0('g3')-.2,.4)
    for P,s,dx,dy in(((-8.6,0,1.9),'laser',84,-26),((0,14,3.2),'mirror',0,-34),((14.3,0,3.2),'mirror',0,-34),((0,-6.4,1.9),'light detector',150,36)):
        p=lab(P); text(y,s,p[0]+dx,p[1]+dy,34,io(t,t0('g2')+.6+(1.2 if s=='mirror' else 0),b,.4,.3)*.8,'Regular')
    text(y,'Laser is infrared, drawn red. Motion exaggerated.',W/2-420,Hh-58,27,io(t,a+.6,b,.5)*.7)
    ar=min(1.,abs(h)*1.6)
    for P,g,dx,dy in(((8,0,1),h,0,-74),((0,7.5,1),-h,120,-6)):
        p=lab(P); text(y,'stretched' if g>0 else 'squeezed',p[0]+dx,p[1]+dy,36,ar*(t<b-.3),'Regular',(AMB if g>0 else CYA)*.6+.4)
    # wave inset
    A=io(t,t0('g3')-.1,b,.5,.35)
    if A>0:
        ov=buf(); x0,x1=W-560,W-110; yb=Hh-330; pan=slice(yb-70,Hh-40),slice(x0-40,x1+40)
        mk=np.zeros((Hh,W),f32); mk[pan]=1; y=y*(1-.68*A*cv2.GaussianBlur(mk,(0,0),16)[...,None])
        ph=-t*3.0; d=math.pi*(1-.45*(1-match))+h*math.pi*.95; am=26
        wavy(ov,x0,x1,yb,am,ph,(.95,.42,.25),A*.9); wavy(ov,x0,x1,yb+82,am,ph+d,(.95,.42,.25),A*.9)
        sm=2*am*abs(math.cos(d/2)); wavy(ov,x0,x1,yb+190,sm,ph+d/2,(1.,.85,.65),A,3.0)
        y=np.clip(y+ov+cv2.GaussianBlur(ov,(0,0),7)*.8,0,1)
        text(y,'beam 1',x0,yb-48,26,A*.6,'Regular',anchor='lm'); text(y,'beam 2',x0,yb+38,26,A*.6,'Regular',anchor='lm')
        s='together: light' if out>.03 or match<.93 else 'together: darkness'; text(y,s,x0,yb+128,30,A*.95,'Regular',anchor='lm')
    return y
# ---- data ----
D_='/home/user/gwastro/gw150914_investigation/'
ld=lambda n:np.loadtxt(D_+n).T
HT,HV=ld('fig1-observed-H.txt'); LT,LV=ld('fig1-observed-L.txt'); MT,MV=ld('fig1-waveform-H.txt')
from scipy.signal import hilbert as _hb
MPH=np.unwrap(np.angle(_hb(MV)))
# ---- R: Earth with the two sites ----
def ll(la,lo,rot,R=1.0):
    # invert texture mapping: uu = atan2(Y,X)/2pi+.5 -> lon = atan2
    la,lo=math.radians(la),math.radians(lo)+rot; return np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)])*R
def shotR(t,fr):
    a=t0('h1')-.3; b=t0('h2')-.3; q=t-a; o=buf(); rot=0.0
    cen=ll(37,-101,rot); D=3.0-.05*q; c=Cam(cen*D+np.array([0,0,-.25]),cen*.97,24)
    sky_render(o,S,c.arr(),.3); dep=dbuf(); Dt,N,_=earth_tex()
    Lp=ll(30.56,-90.77,rot,1.003); Hp=ll(46.455,-119.41,rot,1.003); ax3=-unit([.259,-.144,-.955]); n=unit(cen); a1=unit(np.cross(ax3,n)); a2=unit(np.cross(ax3,a1))   # propagation direction from (ra,dec)=(1.95,-1.27) rad at 09:50:45 UTC: Hanford 7.0 ms after Livingston

    tL=t0('h1')+3.35; tH=t0('h1')+6.6; sL,sH=Lp@ax3,Hp@ax3; v=(sH-sL)/(tH-tL); pos=sL+v*(t-tL)
    if t>tH+.3: pos=sH+v*(t-tH)*1.6
    sun=ll(3.3,33.,rot)   # Sun's true position at 09:50:45 UTC: it was night over both sites
    earth_render(o,dep,Dt*2.2,(N*np.array([1.25,1.15,.75],f32)).astype(f32),c.arr(),sun,rot,1.0,0,0,a1,a2,ax3,.05*float(ss(a+1,a+2,t)),.31,pos,.2)
    # wavefront arc on the sphere
    for off,ga,w in((0,1.,2.6),(-.155,.45,1.8),(-.31,.25,1.4),(-.465,.12,1.)):
        s=pos+off
        if abs(s)<1:
            th=np.linspace(0,2*np.pi,300); P=ax3*s+math.sqrt(1-s*s)*1.004*(np.cos(th)[:,None]*a1+np.sin(th)[:,None]*a2)
            vis=((c.p-P)*P).sum(1)>0; pq=c.proj(P); m=vis[:-1]&vis[1:]
            segs(o,pq[:-1,:2][m],pq[1:,:2][m],np.full(m.sum(),w),np.tile(AMB*1.5*ga*float(ss(a+.6,a+1.4,t)),(m.sum(),1)).astype(float))
    y_=[]
    for P,tt,col in((Lp,tL,CYA),(Hp,tH,AMB)):
        p=c.proj([P])[0]; A=float(ss(a+.8,a+1.5,t)); e=t-tt; gl=A*.5+(2.5*math.exp(-e*1.5) if e>0 else 0)
        glow(o,p[0],p[1],7,*(col*gl*1.6),1.7)
        for k in range(3):
            if e>k*.25:
                r=(e-k*.25)*90; th=np.linspace(0,2*np.pi,80); poly(o,np.stack([p[0]+r*np.cos(th),p[1]+r*np.sin(th)],-1),1.8,col,1.4*math.exp(-(e-k*.25)*1.9))
        y_.append((p,A,col))
    y=post(o,fr,.6,1.0,io(t,a,b,.4,.3))
    for (p,A,col),s,sg in zip(y_,('Livingston, Louisiana','Hanford, Washington'),(1,-1)):
        F=A*(1-float(ss(b-.3,b,t))); text(y,s,p[0]+(26 if sg>0 else -26),p[1]+(62 if sg>0 else -34),36,F,'Regular',col*.45+.55,'lm' if sg>0 else 'rm')
    ms=float(np.clip((t-tL)/(tH-tL),0,1))*7; A=io(t,tL,b,.3,.3)
    text(y,f'{ms/1000:.3f} s',W/2,Hh-90,50,A,'Light')
    return y
# ---- S: data ----
def phase_bh(tt):   # data time -> orbital phase & sep (Newtonian chirp, detector-frame chirp mass ~30.5)
    tc=.4225; return float(np.interp(tt,MT,MPH))/2, float(phys.sep(max(tc-tt,0)/3.484e-4)), tc-tt   # angle: half the published waveform's phase
def shotS(t,fr):
    a=t0('h2')-.3; b=t0('i1')-.3; o=buf(); o+=np.array([.0016,.0025,.0055],f32)
    x0,x1=210,W-210; Y=560; sc=205; ta,tb=.27,.455; X=lambda s:x0+(x1-x0)*(s-ta)/(tb-ta)
    fade=io(t,a,b,.35,.5)
    for g in range(1,9): 
        xx=X(.25+g*.025); 
        if x0<=xx<=x1: poly(o,[(xx,Y-290),(xx,Y+290)],.8,(.018,.028,.05))
    poly(o,[(x0,Y),(x1,Y)],.9,(.05,.075,.12))
    rev=float(ss(a+.1,a+1.6,t)); sh=float(ss(a+1.5,a+2.35,t))      # draw, then slide together
    off=lerp(150,0,sh)
    lst=t0('h4'); PT=[lst+1.15,lst+2.55]    # playback starts (audio synced)
    def cur():
        for s,e,u,v in((t0('h3b')-.1,t0('h3c')-.1,.29,.355),(t0('h3c')-.1,t0('h3d')-.05,.355,.390),(t0('h3d')-.05,t0('h3e')-.05,.390,.408),(t0('h3e')-.05,t1('h3e')-.25,.408,.4225),(t1('h3e')-.25,t1('h3e')+.6,.4225,.445)):
            if s<=t<e: return u+(v-u)*(t-s)/(e-s)
        for p in PT:
            if p<=t<p+1.0: return .27+(t-p)*.185
        return None
    cu=cur()
    dimD=1-.75*float(ss(t0('h3a'),t0('h3a')+.8,t))
    for T_,V_,col,sg,dt in((LT,-LV,CYA,1,.0069*sh),(HT,HV,AMB,-1,0)):
        m=(T_+dt>=ta)&(T_+dt<=ta+(tb-ta)*rev); xx=X(T_[m]+dt); yy=Y+sg*off-V_[m]*sc*(.62+.38*sh)
        if m.sum()>2: poly(o,np.stack([xx,yy],-1),2.4,col,.95*(.45+.55*dimD if sg<0 else dimD))
        if 0<rev<1 and m.sum()>2: glow(o,xx[-1],yy[-1],7,*(col*1.5),1.7)
    mw=float(ss(t0('h3a'),t0('h3a')+.8,t))
    if mw>0:
        m=(MT>=ta)&(MT<=tb); xx=X(MT[m]); yy=Y-MV[m]*sc
        br=np.full(m.sum(),.55)
        if cu is not None: br+=2.2*np.exp(-((MT[m]-cu)/.006)**2)
        poly(o,np.stack([xx,yy],-1),3.4,(1.,.93,.85),mw*br)
    if cu is not None:
        yc=Y-np.interp(cu,MT,MV)*sc; xc=X(cu); glow(o,xc,yc,10,2.6,2.2,1.7,1.6)
        ph,s,left=phase_bh(cu); cx,cy=xc,170; R=14*s
        cx=min(max(cx,x0+60),x1-60); poly(o,[(xc,cy+95),(xc,yc-22)],.8,(.10,.13,.2))
        d=dbuf()
        if left>0 and s>2:
            for sg,r in((29/65,15.5),(-36/65,12.5)): orb(o,d,cx+sg*R*math.cos(ph),cy-sg*R*math.sin(ph),r,1,1,.7,.95,1.5,0,NT)
        else: 
            orb(o,d,cx,cy,26.7,1,1,.8,1.0,1.5,0,NT); e=-left
            for k in range(3):
                r=40+e*5200-k*28
                if r>36: th=np.linspace(0,2*np.pi,90); poly(o,np.stack([cx+r*np.cos(th),cy+r*np.sin(th)*.8],-1),1.6,AMB,1.2*math.exp(-r/70))
    y=post(o,fr,.75,1.0,fade); F=float(ss(a+.3,a+.9,t))*(1-float(ss(b-.5,b,t)))
    la=F*(1-float(ss(t0('h3a')-.2,t0('h3a')+.3,t)))
    text(y,'Hanford',x0,Y-off-90 if sh<1 else Y-150,34,la,'Regular',AMB*.5+.5,'lm'); text(y,'Livingston',x0+(150*sh),Y+off-80 if sh<1 else Y-150,34,la,'Regular',CYA*.5+.5,'lm')
    text(y,'Real LIGO data, filtered. Livingston is shifted by 7 ms and flipped, because its arms point the other way.',W/2,Hh-120,30,F*.75); text(y,'0.05 seconds',X(.30)+0,Hh-184,28,F*.7); 
    text(y,'white: what Einstein’s equations predict',X(.30)-190,Y-215,32,F*mw*(1-float(ss(t0('h4')-.2,t0('h4')+.2,t))),'Regular',(1,.96,.9),'lm')
    text(y,'slowed down, pitch raised',X(.30)-190,Y-215,32,F*float(ss(t0('h4')+.6,t0('h4')+1,t)),'Regular',(1,.96,.9),'lm')
    ov=buf(); poly(ov,[(X(.275),Hh-215),(X(.325),Hh-215)],1.4,(.5,.6,.75)); y=np.clip(y+ov*F*.7,0,1)
    return y
# ---- T: hearing the dark, then hundreds ----
_tr=np.random.default_rng(12); TN=390; TXY=np.stack([_tr.uniform(60,W-60,TN),_tr.uniform(50,Hh-50,TN),np.sort(_tr.random(TN))**.62,_tr.uniform(.5,1.3,TN)],-1)
def shotT1(t,fr):
    a=t0('i1')-.3; b=t0('i2')-.3; q=t-a; r0=t0('i1')+8.6
    D=30-1.0*q; az=1.9+.035*q; c=Cam((-D*math.cos(az),-D*math.sin(az),4),(0,0,0),36); g=t-r0
    B,_=pair(r0-t,r0-a,6.4,.45,.3)
    gw=.05*float(ss(-1.2,.2,g)); dark=float(ss(t0('i1')+4.4,t0('i1')+6.0,t))
    o=bh_frame(B,c,lerp(1.7,.5,dark)*(1+1.1*float(ss(-.3,.4,g))),gw,g*6)
    return post(o,fr,.6,1.0,io(t,a,b,.5,.3))
def shotT2(t,fr):
    a=t0('i2')-.3; b=t0('i3')-.35; q=t-a; o=buf(); c=Cam((0,0,0),(1,.3+.01*q,.42),50); sky_render(o,S,c.arr(),.42)
    for x,yy,s,m in TXY:
        e=q-.25-s*2.2
        if e<=0: continue
        warm=(x*7+yy)%2<1; col=AMB if warm else CYA; glow(o,x,yy,2.6*m,*(col*(.8+2*math.exp(-e*4))),1.7)
        r=e*70*m
        if e<1.6: th=np.linspace(0,2*np.pi,40); poly(o,np.stack([x+r*np.cos(th),yy+r*np.sin(th)],-1),1.2,col,.8*math.exp(-e*2.6))
    y=post(o,fr,.7,1.0,io(t,a,b,.3,.35)); return y
# ---- U: friend + ending ----
def hill(o,dk=1.0):
    x=np.arange(W); y=885+42*((x-W/2)/(W/2))**2*1.5+7*np.sin(x/190.+1)+4*np.sin(x/71.)+1.5*np.sin(x/13.); m=np.clip(_yy-y[None].astype(f32),0,1)[...,None]
    g=np.array([.0012,.0018,.0032],f32)*(1+3*np.exp(-np.clip(_yy-y[None],0,None)/14))[...,None]
    o[:]=o*(1-m)+g*m
def shotU(t,fr):
    a=t0('i3')-.35; b=TL['i5'][1]+4.4; o=buf(); q=t-a
    k=float(ss(t0('i5')-.6,t0('i5')+2.2,t))     # pull back from figure to landscape
    c0=Cam((0,0,0),(1,.55+.006*q,.40+.004*q),58); sky_render(o,S,c0.arr(),lerp(.32,1.25,k))
    h0=t0('i4')+2.9; 
    if t<h0: H=0.
    else:
        s=t-h0-.55; H=.36*math.sin(min(s,2.1)/2.1*math.pi/1-0.0) if 0<s<2.1 else (0. if s<0 else -.36*math.sin((s-2.1)/1.7*math.pi) if s<3.8 else 0.)
    # sky ripples
    rp=io(t,t0('i4'),t0('i4')+3.6,.4,1.2)
    if rp>0: 
        e=t-t0('i4'); o=rwarp(o,e*560,130,34*rp,W*.5,Hh*.42,.45*rp)
    if t>t0('i5')+.6:
        e=t-t0('i5')-1.6
        if e>0:
            f=math.exp(-max(0,e-1.5)*.35)
            for j in range(3):
                R=e*260-j*330
                if R>20: o=rwarp(o,R,90,20*f*math.exp(-R/1400),W*.72,Hh*.24,.40*f*math.exp(-R/1100))
        x,yy=W*.72,Hh*.24; tau=1.6-(t-t0('i5')); 
        fl=math.exp(-((e)/.22)**2)+.25*math.exp(-max(e,0)*1.2)*(e>0); glow(o,x,yy,5,1.6*fl,1.3*fl,1.0*fl,1.5)
    z=lerp(1.0,.30,k); 
    if k>0:
        oh=o.copy(); hill(oh); ho=lerp(700,0,k); 
        M=np.float32([[1,0,0],[0,1,ho]]); g=np.zeros((Hh,W,3),f32); hh=o.copy(); mm=np.zeros((Hh,W,3),f32)+1; hill(mm); mk=(mm.min(2)<.9).astype(f32); mk=cv2.warpAffine(mk,M,(W,Hh),flags=cv2.INTER_LINEAR); hs_=cv2.warpAffine(oh,M,(W,Hh)); o=o*(1-mk[...,None])+hs_*mk[...,None]
    # figure
    px=1.12/z; c=Cam((0,-4.9/ z,.95),(0,0,.95),34); cy=lerp(0,0,k)
    fo=buf(); figure(fo,c,(0,0,0),1.0,H,1.0+.4*k,.15+math.pi*0,strain_col(H,.36))
    if abs(k)<1:
        th=np.linspace(0,2*np.pi,181); P=np.stack([1.12*np.cos(th)*(1-H/2),0*th,.88+1.12*np.sin(th)*(1+H/2)],-1); ra=(1-k)*io(t,t0('i4')-.2,1e9,.6)
        poly(fo,c.proj(P),1.4,np.array(strain_col(H,.36)[0])*abs(strain_col(H,.36)[1])*.7+np.array(ICE)*.18,ra)
    foot=c.proj([[0,0,0]])[0,1]; dy=lerp(0,888-foot,k); dx=lerp(0,-W*.10,k)
    if k>0: fo=cv2.warpAffine(fo,np.float32([[1,0,dx],[0,1,dy]]),(W,Hh))
    o=o*(1-.75*np.clip(cv2.GaussianBlur(fo.max(2),(0,0),2.0)*3,0,1))[...,None]+fo
    y=post(o,fr,.65,1.0,io(t,a,b,.5,1.5))
    A=io(t,t1('i5')+1.0,b,.9,1.3); text(y,'GRAVITATIONAL WAVES',W*.72,Hh*.52,44,A,'Light',(1,1,1),'mm',10)
    text(y,'Signal: GW150914, LIGO Scientific Collaboration and Virgo',W/2,Hh-52,22,A*.6)
    return y
