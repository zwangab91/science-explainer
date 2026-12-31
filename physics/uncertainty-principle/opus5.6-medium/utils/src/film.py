from eng import *
import laser,piano,extra as X
TAU=2*np.pi
# ---------------- laser
def gap(t):
    return float(np.exp(kf(t,(q('a1',1)-.2,np.log(4.4)),(q('a2',1,1),np.log(1.75)),(q('a3',0,0)+.3,np.log(1.7)),(q('a4',0,0)-.2,np.log(.30)),(q('a4',1,1),np.log(.042)))))
def readout(t,a,k,x=1330):
    text('GAP',x,880,22,'im',tCY,k,tr=4);text(f'{a:.2f} mm',x,930,46,'i',tW,k);text('SPOT ON THE WALL',x+250,880,22,'im',tG,k,tr=4);text(f'{laser.spot(a*1e-3)*1e3:.1f} mm',x+250,930,46,'i',tW,k)
    text('Calculated: green light, wall 2 m away. Beam length',x,975,20,'i',tG,k*.85);text('compressed; brightness adjusted as the gap closes.',x,1003,20,'i',tG,k*.85)
def s_laser(t):
    w=(1-ss(27.4,28.2,t))*ss(0,1.2,t);on=ss(.5,1.6,t);a=gap(t)
    cam=Cam(kf(t,(0,(-1.7,1.35,-3.6)),(12.5,(-2.0,2.0,-3.7)),(20,(-2.7,3.0,-4.6)),(28,(-1.9,3.5,-5.6))),kf(t,(0,(.35,.15,3)),(12.5,(.25,.0,4)),(20,(.2,-.15,4)),(28,(.1,-.1,4.4))),36)
    laser.draw(cam,a,t,w,on)
    text('The Uncertainty Principle',960,235,118,'cb',tW,win(t,.8,4.7,.8,.6),'m');readout(t,a,win(t,6.7,27.6))
# ---------------- the rule: cloud of places, fan of motions
rg=np.random.default_rng(4);g1=rg.standard_normal((900,3));g2=rg.standard_normal((900,3))
def s_rule(t):
    w=win(t,28,41.2);u=kf(t,(28,np.log(.92)),(31.4,np.log(.92)),(35.4,np.log(.10)),(36.4,np.log(.10)),(38.2,np.log(.92)),(40.2,np.log(.35)))
    sx=float(np.exp(u));sv=.13/sx*.9;th=.25*np.sin(t*.25);cam=Cam((11*np.sin(th),1.6,11*np.cos(th)),(0.45,-.5,0),34)
    p=g1*sx;xy,z=cam(p);k=min(1,(sx/.5)**.6);dots(xy,cam.px(z)*.055,CY*w*(.55*k+.10));blob(*cam((0,0,0))[0],*(np.array([1,1])*cam.f/11*sx),CY*w*.10*min(3,.6/sx+.4))
    n=90;v=np.array([1.5,0,0])+g2[:n]*sv;s=np.linspace(0,1,8)[None,:,None];P=p[:n,None]+v[:,None]*s;XY,Z=cam(P)
    line(XY,AM[None,None]*w*(.12+.5*s),cam.px(Z)*.010*(1.2-s[...,0]*.5)+.2);dots(XY[:,-1],5.5,AM*w*1.3)
    k=win(t,29.6,41);text('WHERE IT IS',620,900,26,'im',tCY,k,'m',tr=5);text('HOW IT IS MOVING',1300,900,26,'im',tAM,k,'m',tr=5)
    a_=np.clip((np.log(sx)-np.log(.1))/np.log(9.2),0,1);bar=lambda x,f,c:(line(np.array([[x-150,935],[x-50,935],[x+50,935],[x+150,935.]]),np.array(c)*.10*k,2),line(np.linspace([x-150*f,935.],[x+150*f,935.],5),np.array(c)*.9*k,3))
    bar(620,.05+.95*a_,CY);bar(1300,1-.95*a_,AM)
    text('each dot: a place it could be found',620,980,22,'i',tG,k,'m');text('each arrow: a motion it could have',1300,980,22,'i',tG,k,'m')
# ---------------- the usual story
def wavepk(p0,d,c,L,lam,amp,col,wd=2.4,ph=0):
    d=np.array(d,float);d/=np.linalg.norm(d);n=np.array([-d[1],d[0]]);s=np.linspace(-2.6*L,2.6*L,260);e=np.exp(-s**2/2/L**2);line(np.array(p0)+d*(c+s)[:,None]+n*(amp*e*np.cos(TAU*s/lam+ph))[:,None],np.array(col)*e[:,None],wd*(.4+.6*e))
def s_story(t):
    w=win(t,40.9,50.3,.8,.6);th=47.75;hit=np.array([960,600.]);v=np.array([95.,0]);v2=np.array([150.,118.])
    x=hit+(v*(t-th) if t<th else v2*(t-th));tr=np.linspace(0,1,60)[:,None]
    if t<th: line(np.linspace(hit-v*8,x,40),CY*w*.35*np.linspace(0,1,40)[:,None],1.5)
    else: line(np.linspace(hit-v*8,hit,40),CY*w*.3*np.linspace(0,1,40)[:,None],1.5);line(np.linspace(hit,x,40),CY*w*.6,1.8)
    gx=np.arange(0,1000,26.);k=ss(42,43,t)*w
    dots(np.stack([hit[0]+gx,0*gx+600],1),3,np.array([.5,.55,.65])*k*.5,3)
    d=np.array([-.55,-.83]);dn=np.array([.55,.83]);k=ss(44.4,45.2,t)*w
    if t<th+.25: wavepk(hit,dn,min(0,(t-th)*190),52,40,38,np.array([1.,.95,.75])*k*(1-ss(th,th+.25,t)),2.6,-t*16)
    if t>th-.05: wavepk(hit,(-.35,-.95),(t-th)*190,52,44,36,np.array([1.,.9,.6])*w*ss(th-.05,th+.2,t),2.4,-t*14);fl=np.exp(-(t-th)*3);dots(hit[None],160,np.array([1.,.9,.7])*fl*w*.8)
    dots(x[None],75,CY*w*.55);dots(x[None],17,np.array([.8,.95,1.])*w*2.5)
    text('THE USUAL STORY',960,150,26,'im',tG,win(t,42,50.2),'m',tr=6);text('electron',x[0],x[1]+62,26,'i',tCY,win(t,42.6,50.2),'m');text('light',hit[0]-255,hit[1]-300,26,'i',(1,.9,.6),win(t,44.8,47.6,.4,.4),'m')
    text('where it was heading',1560,575,24,'i',tG,ss(47.9,48.6,t)*w,'m')
def s_heis(t):
    w=win(t,49.9,67.9,.8,1.2);x=560+45*(t-50);y=600;so=ss(64.8,67.6,t)
    text('Werner Heisenberg, 1927',960,235,64,'c',tW,win(t,50.5,57.2),'m');text('first pictured uncertainty as a disturbance caused by looking',960,300,26,'i',tG,win(t,51.4,57.2),'m')
    gx=np.arange(-800,1500,26.);px=x+gx;f=np.exp(-((px-960)/560)**4);k=win(t,58.6,66.6);dots(np.stack([px,0*px+y],1),3,np.array([.6,.65,.75])*(f*(.15+.5*k)*w)[:,None],3)
    dots([[x,y]],75+260*so,CY*w*.55*(1-.6*so));dots([[x,y]],17+60*so,np.array([.8,.95,1.])*w*2.5*(1-so)**2)
    k=win(t,60.6,65.8);
    if k>0: line(np.array([[x,y-30],[x,y-60],[x,y-95.]]),CY*k,1.5)
    text('an exact position?',x,y-115,34,'ci',tCY,k,'m');k=win(t,62.0,65.8)
    if k>0: arrow((x+26,y),(200*k,0),AM*k,3.5,20)
    text('an exact momentum?',x+150,y+62,34,'ci',tAM,k,'m')
# ---------------- piano
TN=[(73.65,.5),(84.85,.06),(86.75,.004),(89.35,.0003),(94.35,.0003),(248.65,.0003)]
def s_piano(t):
    late=t>200;w=win(t,246.9,254.2,1.0,1.2) if late else win(t,70.1,104.6,1.,.8)
    j=max([i for i,(c,s) in enumerate(TN) if t>=c-2.6*s-.02],default=-1)
    if late and j<5: j=-1
    E=np.zeros(piano.nk)
    if j>=0:
        c,s=TN[j];rise=ss(c-2*s-.03,c-min(1.2*s,.6)+.01,t);age=max(0,t-c-2*s);E=piano.lit(s)*rise*(.42+.58*np.exp(-age*1.1))*(1 if not late else 1)
        if j<3 or j==3: E=E*(1-ss(TN[j+1][0]-2.6*TN[j+1][1]-.6,TN[j+1][0]-2.6*TN[j+1][1]-.1,t)*(.8 if j<3 else .5))
    a=.05*np.sin((t-85)*.12);cam=Cam((24*np.sin(a),12.5,23.5),(0,3.1,0),42);piano.draw(cam,E*1.25,w)
    PX=400.;yc=300;kk=w*ss(70.9,71.6,t)
    line(np.stack([np.linspace(250,1670,60),np.full(60,yc)],1),CY*.10*kk*np.sin(np.linspace(.05,3.09,60))[:,None],1.1)
    text('WHEN',150,yc+9,26,'im',tCY,kk,'l',tr=5);text('time',1690,yc+9,22,'i',tG,kk*.9)
    text('WHICH NOTE',150,560,26,'im',tAM,kk,'l',tr=5)
    if j>=0:
        c,s=TN[j];xh=960+(t-c)*PX;ex=1-ss(TN[j+1][0]-2.6*TN[j+1][1]-.5,TN[j+1][0]-2.6*TN[j+1][1]-.1,t) if j<4 else 1;ex*=w
        hw=max(3.45*s*PX,3.);xs=np.linspace(960-hw,960+hw,240);xs=xs[xs<=xh+1]
        if s>.01 and len(xs)>2:
            e=np.exp(-((xs-960)/PX)**2/4/s**2)*125;up=np.stack([xs,yc-e],1);dn=np.stack([xs,yc+e],1);ub=np.sin(np.linspace(-1,1,15)*np.pi/2);[fill(np.stack([xs,yc+e*a_],1),np.stack([xs,yc+e*b_],1),CY*ex*.13/np.sqrt(1.04-((a_+b_)/2)**2),0) for a_,b_ in zip(ub[:-1],ub[1:])];line(up,CY*.9*ex,1.5);line(dn,CY*.9*ex,1.5)
        elif s<=.01 and t>=c-.01: hh=125;yy=np.linspace(-hh,hh,40);pr=np.exp(-(yy/hh)**2*1.2);wd=max(1.2,2*s*PX);line(np.stack([np.full(40,960.),yc+yy],1),(CY*.7+.35)*pr[:,None]*1.6*ex*(1+3*np.exp(-(t-c)*5)),wd)
        if abs(t-c)<2.6*s+.05 and s>.01: dots([[xh,yc]],26,np.array([.7,.9,1.])*ex*1.2)
    k=win(t,79.9,83);
    if k>0: line(np.array([[960-400*k,yc+165],[960,yc+165],[960+400*k,yc+165.]]),CY*.8*k,1.8);text('spread out over about two seconds',960,yc+205,26,'i',tCY,k,'m')
    text('the exact moment',985,yc-100,26,'i',tCY,win(t,90.6,93.2)*w);text('one note: A',960,540,26,'i',tAM,win(t,75.6,79),'m')
    text('many pitches at once',960,540,30,'i',tAM,win(t,101.5,104.3),'m')
    text('Key glow: calculated strength of each pitch in the sound you hear.',960,1030,20,'i',tG,win(t,75,104,.8,.6)*.9,'m')
# ---------------- building a packet from waves
NC=41;K0=8.;DK=.24;kz=K0+(np.arange(NC)-20)*DK;xw=np.linspace(-9.5,9.5,900)
def wcol(k): u=np.clip((k-3)/10,0,1)[...,None];return (1-u)*np.array([1.,.20,.05])+u*np.array([1.,.72,.25])
def s_build(t):
    w=win(t,104.2,136.9,.9,.8);sk=float(np.exp(kf(t,(104,np.log(.72)),(128.6,np.log(.72)),(132,np.log(1.9)))))
    cam=Cam(kf(t,(104,(0,1.6,11)),(109,(-1.2,2.0,11.5)),(117,(-6.5,6.2,12.2)),(127,(-5.8,5.8,12.8)),(133,(-6.0,6.8,14.6))),kf(t,(104,(0,.2,0)),(113,(0,0,0)),(118,(.6,-.6,-3.2)),(127,(.6,-.3,-2.4)),(133,(1.5,-.5,-2.8))),37)
    wt=np.exp(-(kz-K0)**2/4/sk**2);order=np.abs(np.arange(NC)-20);born=np.where(order==0,104.4,113.2+ (order-1)*.62/1.0);show=ss(0,.8,t-born)*(wt>.055)*np.clip((wt-.055)/.1,0,1)
    m=ss(122.4,125.2,t);dim=1-.72*m
    for i in range(NC):
        if show[i]<.01: continue
        zz=-.32*(i-20)-4.6*ss(112.5,117,t);A=.62*(.35+.65*wt[i]);y=A*np.cos(kz[i]*xw)-0.;ed=np.exp(-(xw/8.2)**8)
        P=np.stack([xw,y,np.full_like(xw,zz)],1);XY,Z=cam(P);B,_=cam(np.stack([xw,np.full_like(xw,-.72),np.full_like(xw,zz)],1))
        sh=show[i]*w;fill(XY,B,np.array([.004,.006,.012])*sh,(.80*sh*ed))
        c=wcol(kz[i])*(ed*sh*dim)[:,None];rd=np.exp(-(xw/.42)**2)*ss(117.0,118.2,t)*(1-m);cr=(np.cos(kz[i]*xw)>.0)
        line(XY,c*(.75+2.2*(rd*cr)[:,None]),cam.px(Z)*.016)
    if m>0:
        a=np.exp(-(kz-K0)**2/4/sk**2);n=ss(122.4,125.4,t)*21;use=np.clip(n-order,0,1);s_=(a*use)@np.cos(np.outer(kz,xw));s_/=(a*use).sum();zf=2.7
        P=np.stack([xw,1.45*s_+.2,np.full_like(xw,zf)],1);XY,Z=cam(P);B,_=cam(np.stack([xw,np.full_like(xw,-1.35),np.full_like(xw,zf)],1));ed=np.exp(-(xw/8.6)**8)
        fill(XY,B,np.array([.003,.008,.016])*m*w,.86*m*w*ed);line(XY,(CY*1.0+.10)*(ed*m*w*(.55+1.5*np.abs(s_)**.5))[:,None],cam.px(Z)*.026)
        sx=1/(2*sk);p,_=cam([[-2*sx,-1.25,zf],[0,-1.25,zf],[2*sx,-1.25,zf]]);k=win(t,125.6,136.5);line(p,CY*k,2.5);text('where the wave is',p[1,0],p[1,1]+48,28,'i',tCY,k,'m')
        r=2*sk/DK;p,_=cam([[9.7,-.7,.32*r-4.6],[9.7,-.7,-4.6],[9.7,-.7,-.32*r-4.6]]);k=win(t,128.2,136.5);line(p,AM*k,2.5);text('range of',p[1,0]+75,p[1,1]-10,28,'i',tAM,k);text('wavelengths',p[1,0]+75,p[1,1]+24,28,'i',tAM,k)
    text('one pure wave: one exact wavelength',960,930,30,'i',tAM,win(t,106.6,112.8),'m');text('all the crests line up here',*(cam([0,1.2,-7.4])[0]-[0,36]),28,'i',tW,win(t,117.4,122.3),'m')
# ---------------- matter waves
def s_matter(t):
    w=win(t,136.6,150.2,.9,.7);T=t-141.4
    text('Matter travels as a wave',960,170,64,'c',tW,win(t,139.7,144.5),'m')
    for y,lam,k in((400,42,ss(137.3,138.8,t)),(740,126,ss(137.3,138.8,t))):
        kk=TAU/lam;v=135*42/lam;x0=420+v*max(T,-4.2);xs=np.linspace(0,1920,1500);e=np.exp(-(xs-x0)**2/4/115**2);k*=w
        blob(x0,y,115,46,CY*.30*k);line(np.stack([xs,y-78*e*np.cos(kk*(xs-x0)+kk*v/2*T)],1),(CY*1.1+.12)*(e*k)[:,None],2.6)
        ka=win(t,144.4,150)*w
        if ka>.01: arrow((x0,y+115),(9200/lam*1.0*ka,0),AM*ka,4,22)
    text('short waves, more momentum',150,300,30,'i',tAM,win(t,146.0,150.1));text('long waves, less momentum',150,640,30,'i',tAM,win(t,148.0,150.1))
def axis(y,k,c): line(np.stack([np.linspace(200,1720,40),np.full(40,y)],1),np.array(c)*.16*k*np.sin(np.linspace(.1,3.04,40))[:,None],1.2)
KP=30*330.
def pair(t,sx,w,dim=1.,wave=True):
    sp=KP/sx;x0=960;y1,y2=370,740;axis(y1+120,w,CY);axis(y2+110,w,AM)
    b=lambda s:np.clip((90/s)**.45,.5,1.7);blob(x0,y1,sx,52,CY*.42*w*dim*b(sx));blob(x0,y2,sp,48,AM*.42*w*dim*b(sp))
    if wave: xs=np.linspace(-1000,1000,1700);e=np.exp(-xs**2/4/sx**2);line(np.stack([x0+xs,y1-88*e*np.cos(TAU/38*xs)],1),(CY+.15)*(e*w*dim*.95)[:,None],2.)
def lab(k): text('WHERE IT IS',150,215,26,'im',tCY,k,tr=5);text('HOW MUCH MOMENTUM IT HAS',150,625,26,'im',tAM,k,tr=5)
rs=np.random.default_rng(11);U=rs.standard_normal((4,1500));J=np.clip(rs.standard_normal((4,1500))*.5,-1.6,1.6)
def rain(t,t0,t1,y,s,i,col,w):
    n=1500;ti=t0+(t1-t0)*(np.arange(n)/n)**.75;m=t>ti
    if m.any(): age=(t-ti)[m];x=960+U[i][m]*s;xy=np.stack([x,y+J[i][m]*58],1);dots(xy,4.6+16*np.exp(-age*9),np.array(col)*w*(.40+1.6*np.exp(-age*7))[:,None],2)
def s_trade(t):
    w=win(t,149.8,170.4,.8,.8);sx=float(np.exp(kf(t,(150,np.log(130)),(151.0,np.log(130)),(152.6,np.log(30)),(155.6,np.log(30)),(158.0,np.log(330)),(159.9,np.log(330)),(160.9,np.log(30)),(165.4,np.log(30)),(166.3,np.log(330)))))
    dm=1-.72*ss(160.4,161.2,t);pair(t,sx,w,dm,True);lab(w)
    k=win(t,157.4,170.2);text('Δx · Δp ≥ ħ / 2',1745,560,46,'i',tW,k,'r');text('spread in position × spread in momentum',1745,600,21,'i',tG,k,'r')
    k=win(t,161,165.6,.2,.4)*w;rain(t,161.0,165.0,370,30,0,CY,k);rain(t,161.05,165.0,740,330,1,AM,k)
    k=win(t,166.2,170.6,.2,.4)*w;rain(t,166.2,168.4,370,330,2,CY,k);rain(t,166.2,168.4,740,30,3,AM,k)
    text('each dot: one electron, measured once',960,1010,24,'i',tG,win(t,161.2,170.2),'m')
    text('positions agree',1180,300,30,'i',tCY,win(t,164.2,165.9,.4,.3));text('momentums agree',1180,690,30,'i',tAM,win(t,166.6,170.2,.4,.4))
# ---------------- back to the gap
def s_gap2(t):
    w=win(t,169.9,179.9,.8,.8);a=float(np.exp(kf(t,(172,np.log(1.7)),(176.8,np.log(.05)))));cam=Cam(kf(t,(170,(-.8,5.2,-4.6)),(180,(.2,6.6,-4.2))),(0,-.2,3.6),40);laser.draw(cam,a,t,w,1.)
    k=win(t,172.6,179.6)*w;g=.32;y=.62;p,_=cam([[g,y,0],[a/20,y,0]]);p2,_=cam([[-g,y,0],[-a/20,y,0]])
    arrow(p[0],p[1]-p[0],CY*k*1.4,3,14);arrow(p2[0],p2[1]-p2[0],CY*k*1.4,3,14);m,_=cam([0,y,0]);text('sideways position: pinned down',m[0]+200,m[1]-38,30,'i',tCY,k)
    k=win(t,175.2,179.6)*w;f=laser.spot(a*1e-3)*1e3/20
    for s in(-1,1): p,_=cam([[0,.35,7.9],[s*f*1.25,.35,7.9]]);arrow(p[0],p[1]-p[0],AM*k*1.4,3.5,18)
    m,_=cam([0,.35,7.9]);text('sideways momentum: spread out',m[0],m[1]-34,30,'i',tAM,k,'m')
# ---------------- molecules through a slit
SL=np.load('cache/slit.npz');rm=np.random.default_rng(3);NM=1500
def smp(k,wm):
    x=SL['x'];p=SL[k].copy();o=np.where(p>.5)[0];f=x[o[-1]]-x[o[0]];c=np.cumsum(p);return np.interp(rm.random(NM),c/c[-1],x)*wm/f
XM=[smp('a',17.),smp('b',43.)]
YJ=rm.uniform(-1,1,NM)
def s_mol(t):
    w=win(t,179.3,193.9,.9,.8);mv=ss(184.4,186,t);X.c70(960-640*mv,500+30*mv,250-90*mv,t*.5,w)
    text('C₇₀' if 0 else 'one molecule, 70 carbon atoms',960-640*mv,860-90*mv,28,'i',tCY,win(t,180.6,193.6),'m')
    text('Vienna, published in 2002',960-640*mv,905-95*mv,24,'i',tG,win(t,181.4,193.6),'m')
    V=950.;xs,xd=820,1370;R=150.
    for r,(yc,op,t0,l1,l2) in enumerate(((330,34,185.0,'slit: 1.4 micrometers','beam: 17 micrometers wide'),(770,7,186.6,'slit: 0.07 micrometers','beam: 43 micrometers wide'))):
        k=ss(t0-.4,t0+.4,t)*w
        if k<.01: continue
        for s in(-1,1): ys=np.array([yc+s*op,yc+s*190.]);fill(np.array([[xs-9,ys[0]],[xs+9,ys[0]]]),np.array([[xs-9,ys[1]],[xs+9,ys[1]]]),np.array([.16,.21,.28])*k,k);line(np.array([[xs-9,ys[0]],[xs,ys[0]],[xs+9,ys[0]]]),np.array([.5,.65,.8])*k,1.2)
        line(np.array([[xd,yc-190.],[xd,yc],[xd,yc+190]]),np.array([.35,.42,.5])*k*.6,1.5)
        ti=t0+np.arange(NM)/220.;y=XM[r]*3.0;m=(abs(y)<188);T=t-ti;x=560+T*V;f=(T>0)&(x<xd)&m
        if f.any():
            y0=np.where(x<xs,0,(x-xs)/(xd-xs))*y+YJ*op*.55;xy=np.stack([x,yc+y0],1)[f];dots(xy,7,CY*k*.9*np.clip((x[f]-560)/120,0,1)[:,None]);dots(xy,3,np.array([.8,.95,1.])*k*np.clip((x[f]-560)/120,0,1)[:,None])
        h=(x>=xd)&m
        if h.any():
            c,e=np.histogram(y[h],np.arange(-186,187,12.));c=c/ (np.histogram(y[m],np.arange(-186,187,12.))[0].max())*230*1.0
            for q_,e0 in zip(c,e): 
                if q_>.5: fill(np.array([[xd+6,yc+e0+1.5],[xd+6+q_,yc+e0+1.5]]),np.array([[xd+6,yc+e0+10.5],[xd+6+q_,yc+e0+10.5]]),AM*k*.75,0)
        text(l1,xs,yc+226,24,'i',tCY,k,'m');text(l2,xd+130,yc+226,24,'i',tAM,ss(188.0+r*1.6,188.9+r*1.6,t)*w,'m')
    text('Widths as measured by Nairz, Arndt & Zeilinger. Dots simulated; not to scale.',960,1048,19,'i',tG,win(t,186,193.6)*.9,'m')
# ---------------- tennis ball / hair / electron / atom
def s_ball(t):
    w=win(t,193.4,202.8,.9,.7);k=ss(199,201.5,t);x=960+0*k;X.ball(fb,c=(x,560),r=float(kf(t,(193,250),(203,285))),rot=t*.25*(1-ss(198.5,200,t))+198.5*.25*ss(198.5,200,t),wt=w)
    k=win(t,199.6,202.7)
    if k>0:
        for s in(-1,1): arrow((960+s*(520-90*k),520),(-s*110,0),CY*k*1.3,4,22)
    text('position known to 0.1 nanometer, the width of an atom',960,950,30,'i',tCY,k,'m')
def s_hair(t):
    w=win(t,202.2,209.2,.8,.6);X.hair(fb,yc=560.,r=230.,x0=float((t-202)*10),wt=w);y0=750.;L=4/70*460*ss(204.6,206.6,t);x=960;k=win(t,204.3,209)
    if k>0: line(np.array([[x-26,y0],[x,y0],[x+26,y0]]),CY*k*1.5,1.5);line(np.array([[x-26,y0-L],[x,y0-L],[x+26,y0-L]]),CY*k*1.5,1.5);line(np.array([[x,y0],[x,y0-L/2-.1],[x,y0-L-.2]]),(CY+.2)*k*2,4)
    text('the ball’s drift in 13.8 billion years, at the limit: 4 micrometers',960,840,30,'i',tCY,k,'m');text('a human hair, about 70 micrometers across',960,215,30,'i',tW,win(t,202.8,209),'m')
ge=np.random.default_rng(6).standard_normal((2600,3))
def s_elec(t):
    w=win(t,208.6,216.2,.7,.7);T=max(0,t-212.2);cam=Cam((0,.5,9),(0,0,0),36);s=np.sqrt(.03**2+(.62*T)**2);p=ge*s;xy,z=cam(p);dots(xy,cam.px(z)*(.045 if T>0 else .09),(CY*(1-min(1,T))+AM*min(1,T))*w*(.05+.55*min(1,s/.4))*(1-.9*ss(855,915,xy[:,1])*(1-ss(985,1035,xy[:,1]))*ss(212.4,213.2,t)*(t<216))[:,None])
    c=cam((0,0,0))[0]
    if T<.8: f=1-ss(0,.8,T);dots(c[None],60,CY*w*1.2*f);dots(c[None],14,np.ones(3)*w*2.5*f)
    k=win(t,209.4,212.1,.5,.25);a=np.linspace(0,TAU,120);R=60+160*(1-ss(209.2,211.6,t))
    if k>0: line(c+R*np.stack([np.cos(a),np.sin(a)],1),CY*k*.8,1.8)
    text('position known to 0.1 nanometer',c[0],c[1]+185,30,'i',tCY,k,'m');text('speed uncertain by about 580 kilometers per second, or more',960,950,34,'i',tAM,win(t,212.5,215.9),'m')
def s_atom(t):
    w=win(t,215.6,228.2,.9,.9);tr=225.0;s=float(np.exp(kf(t,(218.4,0.),(223.6,np.log(2.5)))));cx,cy=960,540;sc=105.
    if t<tr: p=X.squeezed(s)
    else:
        f=(t-tr)*3.2/.1;i=min(int(f),239);u=min(f-i,1);p=X.S[i]*(1-u)+X.S[i+1]*u
    X.atom(p,cx,cy,sc,w*.8);dots([[cx,cy]],20,np.array([1.,.6,.3])*w*3)
    k=win(t,218.3,tr+.15,.7,.2)*w;a=np.linspace(0,TAU,160);R=2.6*sc/s*1.05+6
    if k>0:
        c=np.stack([np.cos(a),np.sin(a)],1);line(np.array([cx,cy])+R*c,CY*k*.55,1.6)
        for b in np.arange(8)*TAU/8+.39: d=np.array([np.cos(b),np.sin(b)]);arrow(np.array([cx,cy])+d*(R+70),-d*56,CY*k*.8,3,15)
    k=win(t,220.6,228)*w;E=13.6057*(s*s-2*s) if t<tr else 17.0;x=1560;y=lambda e:640-e*11;line(np.array([[x,y(-18)],[x,y(0)],[x,y(24.)]]),np.array([.3,.35,.42])*k*.7,1.4);line(np.linspace([x,y(-13.6)],[x,y(E)-.1],6),AM*k*1.2,8);line(np.array([[x-26,y(-13.6)],[x,y(-13.6)],[x+26,y(-13.6)]]),np.array([.6,.65,.7])*k,1.4)
    text('ENERGY',x,y(24)-28,24,'im',tAM,k,'m',tr=4);text(f'{E:+.0f} eV'.replace('-','−'),x+38,y(E)+9,30,'i',tAM,k);text('normal atom',x-40,y(-13.6)+8,22,'i',tG,k,'r')
    text('hydrogen, calculated',150,960,22,'i',tG,win(t,216.6,228)*w);text('slowed about ten million billion times',150,992,22,'i',tG,win(t,tr,228,.3)*w)
# ---------------- interpretations
def s_bohm(t):
    w=win(t,227.6,238.0,.9,.8);x0=330;yc=540;s0=16.;L=150.;X.fan(fb,x0=float(x0),yc=float(H-yc),s0=s0,L=L,wt=w*.38,xe=float(x0+1500*ss(228.4,236.5,t)),col=CY)
    xe=x0+1500*ss(228.4,236.5,t);xs=np.linspace(x0,max(xe,x0+3),220);f=np.sqrt(1+((xs-x0)/L)**2);k=ss(230.7,231.8,t)*w
    from scipy.special import erfinv
    y0=s0*np.sqrt(2)*erfinv(np.linspace(-.985,.985,35));line(np.stack([np.broadcast_to(xs,(35,220)),yc+y0[:,None]*f],-1),np.array([.55,.75,.95])*k*.33,1.1)
    y=y0[24]*f;line(np.stack([xs,yc+y],1),np.array([1.,.9,.7])*k*1.2,2.2);dots([[xs[-1],yc+y[-1]]],22,np.array([1.,.92,.75])*k*2)
    text('hidden paths, in the de Broglie–Bohm interpretation',960,170,32,'ci',tW,win(t,231,237.6),'m');text('same spread as ever: no one can predict which path',960,985,28,'i',tCY,win(t,234.7,237.6),'m')
def s_ask(t):
    w=win(t,237.4,247.7,.8,.9);sx=float(np.exp(np.log(100)+1.15*np.sin((t-238.6)*.85)));pair(t,sx,w,1.);lab(w)
    text('exactly where?',1500,215,44,'ci',tCY,win(t,241.2,247.4),'m');text('exactly how fast?',1500,625,44,'ci',tAM,win(t,243.0,247.4),'m')
def s_end(t):
    w=win(t,253.2,DUR+1,1.4,.1);laser.draw(Cam(kf(t,(253,(-1.5,3.3,-5.2)),(262,(-1.2,3.7,-6.2))),(.1,.35,4.4),36),.042,t,w,1.)
    text('Pin down one. The other spreads.',960,200,66,'c',tW,ss(254.6,255.8,t),'m');text('Based on Heisenberg (1927), Kennard (1927), and Nairz, Arndt & Zeilinger (2002)',960,262,22,'i',tG,ss(255.8,256.8,t),'m')
S=[(0,28.3,s_laser),(28,41.2,s_rule),(40.9,50.4,s_story),(49.9,68,s_heis),(70,104.7,s_piano),(104.2,137,s_build),(136.6,150.3,s_matter),(149.8,170.5,s_trade),(169.9,180,s_gap2),(179.3,194,s_mol),(193.4,202.8,s_ball),(202.2,209.2,s_hair),(208.6,216.3,s_elec),(215.6,228.3,s_atom),(227.6,238.1,s_bohm),(237.4,247.8,s_ask),(246.9,254.3,s_piano),(253.2,999,s_end)]
def frame(t):
    fb.use();ctx.clear(0,0,0,0)
    for a,b,f in S:
        if a<=t<b: fb.use();add();f(t)
    finish(int(t*30),1.,1-ss(DUR-1.4,DUR-.1,t));flush()
