from eng import *
import gas
TAU=2*np.pi;PXM=lambda half:540/half         # screen px per M for a gas view of half-height `half`
def gasv(t,inc,half,k=1.,mask=None,**a):
    I=gas.render(t,inc,half,**a);
    if mask is not None: I=I*mask
    return I**.85*1.1
def expo(inc): return .60/(1+3.2*max(0,np.sin(np.radians(inc)))**2.2)**.85
SPD=7.  # gas time units (GM/c^3) per second of film
# ---------------------------------------------------------------- data
Z=np.load('cache/eht.npz');AV=Z['av'];AV=AV/AV.max();ROW=Z['row'];NAMES=['Chile','Chile','Arizona','Hawaii','Mexico','Spain','Hawaii']
LL=np.array([[-67.755,-23.029],[-67.759,-23.006],[-109.891,32.702],[-155.477,19.823],[-97.315,18.986],[-3.393,37.066],[-155.478,19.824]])
UA=np.pi/180/3600*1e-6;FOVU=110.;N=256;g=(np.arange(N)-(N-1)/2)*FOVU/N;GX,GY=np.meshgrid(-g,-g)  # east left, north up
def gmst(h): return (280.46061837+360.98564736629*(57854+h/24+2400000.5-2451545.0))%360
def lon0(h): return ((187.70593-gmst(h)+180)%360)-180
DEC=12.391
_ord=ROW[np.argsort(ROW[:,0],kind='stable')]
CUM=[np.zeros((N,N),'f4')]
for r in _ord:
    w=1.;CUM.append(CUM[-1]+(np.cos(TAU*UA*(r[3]*GX+r[4]*GY)-np.arctan2(r[6],r[5]))*np.hypot(r[5],r[6])*w).astype('f4'))
_yy=(np.arange(48)-23.5)*110/48;VIG=1-ss(37,52,np.hypot(*np.meshgrid(_yy,_yy)))   # title and end picture only: fade out the faint residue at the frame edge
def stripe(r): return np.cos(TAU*UA*(r[3]*GX+r[4]*GY)-np.arctan2(r[6],r[5]))
def stc(s): return lin(np.stack([.10+.80*(s*.5+.5)**1.3,.05+.42*(s*.5+.5)**2,.03+.10*(s*.5+.5)**3],-1))
def runs(n):
    z=np.load(f'data/r_{n}.npz');return z['H'],z['I']
RUN={}
def run_at(n,u):
    if n not in RUN: RUN[n]=runs(n)
    H,I=RUN[n];k=np.clip(u,0,1)*(len(H)-1);i=int(k);f=k-i;J=H[i]*(1-f)+H[min(i+1,len(H)-1)]*f;return J/J.max()
# simulated M87 view: spin axis pointing away, bright side down, clockwise
M87=dict(inc=163.,roll=-90.)
# ---------------------------------------------------------------- 1 opening
def s_open(t):
    w=win(t,4.6,12.25,1.6,.7);k=kf(t,(4.6,1.0),(12.2,1.10));J=hot(up(AV*VIG,900));pic(J,960,600-40*0,880*k,w)
    text('Photographing a Black Hole',960,172,104,'cb',tW,win(t,7.4,12.0,.8,.6),'m')
    text('The black hole in the galaxy M87, rebuilt for this film from public Event Horizon Telescope data',960,1022,24,'i',tG,win(t,5.6,12.0),'m')
# ---------------------------------------------------------------- 2 black, then lit
def s_dark(t):
    text('A black hole, on its own',960,1000,28,'i',tG,win(t,14.6,18.1,.8,.4)*.8,'m')
    if t>19.4:
        u=ss(19.5,22.4,t)*(1-ss(33.2,34.0,t));inc=kf(t,(19.6,66),(34,54));h=kf(t,(19.6,15.5),(34,11.5));I=gasv(t*SPD,inc,h,cy=30,h=.27)
        yy,xx=np.mgrid[0:H,0:W];r=np.hypot(xx-960,yy-570)*h/540;f=ss(0,1,np.clip((r-(13-13*ss(19.3,23.2,t)))/6,0,1)) if t<24 else 1.
        bg(I*f,OR*expo(inc)*u)
        text('SIMULATION',1860,1030,18,'im',tG,win(t,23,33.6)*.8,'r',tr=3)
        text('not seen',960,560,30,'i',tG,win(t,28.4,30.6)*0,'m')
# ---------------------------------------------------------------- 3 light paths
def path(b,x0=-60.,n=9000):
    r=np.hypot(x0,b);ph=np.arctan2(b,x0);f=1-2/r;pr=-np.sqrt(1-f*b*b/r/r);s=np.empty((n,3));m=0;tt=0.
    a=lambda q:b*b*(q-3)/q**4
    for i in range(n):
        s[m]=r*np.cos(ph),r*np.sin(ph),tt;m+=1
        h=.012*r;k1=pr;a1=a(r);k2=pr+.5*h*a1;r2=r+.5*h*k1;a2=a(r2);k3=pr+.5*h*a2;r3=r+.5*h*k2;a3=a(r3);k4=pr+h*a3;r4=r+h*k3;a4=a(r4)
        ph-=h/6*b*(1/r**2+2/r2**2+2/r3**2+1/r4**2);tt+=h;r+=h/6*(k1+2*k2+2*k3+k4);pr+=h/6*(a1+2*a2+2*a3+a4)
        if r<2.01 or (r>62 and pr>0): break
    return s[:m]
BC=np.sqrt(27);RAY={}
def ray(b):
    if b not in RAY: RAY[b]=path(b)
    return RAY[b]
def upto(b,L,x0=-30):   # part of the path drawn when the front has travelled L past x=-30
    p=ray(b);l=p[:,2]-60+30;i=np.searchsorted(l,0);j=np.searchsorted(l,L);return p[i:max(j,i+1)]
def draw3(cam,P,col,wd,head=0.):
    xy,z=cam(P)
    if len(xy)>2:
        s=max(1,len(xy)//500);line(xy[::s] if (len(xy)-1)%s==0 else np.concatenate([xy[::s],xy[-1:]]),col,wd)
    if head>0: dots(xy[-1:],10*head,np.asarray(col)*2.2*head)
LG=np.array([1.,.78,.42]);RD=np.array([1.,.16,.10]);BL=np.array([.25,.62,1.])
def ball(cam,a):
    c,z=cam((0,0,0));d=np.linalg.norm(cam.pos);R=2*cam.f/np.sqrt(d*d-4);dots(c[None],R,(0,0,0),3,a);th=np.linspace(0,TAU,160);line(np.stack([c[0]+R*np.cos(th),c[1]+R*np.sin(th)],1),np.array([.34,.42,.62])*a*.9,2.);return c,R
B2,B3,B4,B5=11.5,5.3565,5.20238,4.7
def s_rays(t):
    w=win(t,33.9,62.9,.7,.8);v=ss(52.0,56.2,t) # camera swings from side to front
    d=np.radians(kf(t,(34,-90),(52,-84),(56.4,0)));e=np.radians(kf(t,(34,24),(48,34),(52,30),(56.4,0)));D=kf(t,(34,58),(39,56),(43,46),(52,42),(56.4,60),(62.5,60))
    # view from the side (camera at -z) swinging to the far end (+x), looking back at the hole
    pos=np.array([D*np.cos(e)*np.cos(d),D*np.sin(e),D*np.cos(e)*np.sin(d)]);cam=Cam(pos,(0,kf(t,(34,4.),(40,3.5),(44,0.)),0),kf(t,(34,34),(52,34),(56.4,2*np.degrees(np.arctan(11/60)))))
    P=lambda p,a=0.:np.stack([p[:,0],p[:,1]*np.cos(a),p[:,1]*np.sin(a)],1)
    back=[];S=11.
    def one(b,t0,col,sp=S,k=1.,a=0.,tail=1.):
        L=(t-t0)*sp
        if L<=0: return
        p=upto(b,L);done=len(p)<3 or abs(p[-1,0])>45;draw3(cam,P(p,a),np.asarray(col)*w*k*.55,2.2,0 if done else 1.*w*k)
    dim=1-ss(51.9,54.2,t)
    for b,q in((B2,q_('c2')+.1),(14.,q_('c2')+.35),(16.5,q_('c2')+.6)): one(b,q-1.2,BL*1.2,14,.8*dim if t>40 else .9)
    one(B3,q_('c3')-.9,LG,13,dim);one(B4,q_('c4')-1.1,LG,15,dim)
    for b,o in((B5,0),(3.4,.25),(1.6,.5)): one(b,q_('c5')-.9+o,RD,14,dim)
    f=ss(52.2,54.4,t)
    if f>0:
        for i in range(48):
            a=i/48*TAU;p=ray(5.24);l=p[:,2]-30;m=(l>0)&(l<(t-52.0)*13+8);p=p[m]
            if len(p)>3: draw3(cam,P(p,a),LG*w*.10*f*(1-ss(55.6,57.6,t)),1.2)
    c,R=ball(cam,w)
    k=ss(56.2,57.4,t)*w;pxm=cam.f/60
    if k>0:
        circ(*c,BC*pxm,LG*k*1.6,3.);
        k2=ss(58.4,59.4,t)*w
        text('the edge',c[0]+BC*pxm+26,c[1]-120,34,'c',tAM,k);text('the hole itself',c[0],c[1]+10,28,'c',tW,k2,'m')
        text('2.6 times as wide as the hole',c[0]+BC*pxm+26,c[1]-78,24,'i',tG,ss(59.6,60.4,t)*w)
    text('light',1700,130,30,'ci',(.6,.8,1.),win(t,35.6,38.6),'m')
    text('bends a little',1560,430,34,'c',(.6,.82,1.),win(t,38.2,44),'m');text('turns back',430,890,34,'c',tAM,win(t,42.0,48),'m')
    text('circles, then escapes',1560,860,34,'c',tAM,win(t,46.2,51.5),'m');text('never comes out',960,960,34,'c',(1,.5,.4),win(t,49.6,52.2,.4,.5),'m')
    text('Calculated light paths. Drawn from the side, not as a camera would see it.',960,1040,20,'i',tG,win(t,36,52)*.85,'m')
def q_(i,j=0,e=0): return q(i,j,e)
# ---------------------------------------------------------------- 4 why the ring is bright
CUT=ray(5.24)
def s_bright(t):
    w=win(t,62.1,73.4,.7,.6);cx=-440*ss(65.0,66.4,t);I=gasv(t*SPD,M87['inc'],11,roll=M87['roll'],cx=cx)
    yy=np.arange(W);m=1-ss(960+cx+560,960+cx+760,yy)*ss(64.6,66,t);bg(I*m[None],OR*expo(17)*w*1.15*(ss(62.1,62.9,t)))
    x,y=960+cx,540;p=540/11;k=win(t,62.1,63.6,.3,.6);circ(x,y,BC*p,LG*k,2.5)
    text('SIMULATION',60,1030,18,'im',tG,w*.8,'l',tr=3)
    k=ss(66.2,67.2,t)*w
    if k>0: # side view: hole, gas, two lines of sight from the eye on the right
        ox,oy,s=1440,500,30.
        for r_,a_ in((9.5,.018),(7.5,.028),(6,.04),(4.6,.06)): dots([[ox,oy]],r_*s*1.25,OR*k*a_*2.2)
        dots([[ox,oy]],2*s,(0,0,0),3,k);circ(ox,oy,2*s,np.array([.34,.42,.62])*k,2)
        def sight(b,t0,col,sgn=1):
            p=ray(b);l=p[:,2]-p[np.argmin(np.abs(p[:,0]+15.4)*(1+100*(np.arange(len(p))>len(p)//2))),2];m=(l>0)&(l<(t-t0)*16)
            if m.sum()>3: q2=p[m][:];xy=np.stack([ox-q2[:,0]*s,oy-sgn*q2[:,1]*s],1);inb=(xy[:,0]>ox-13.5*s)&(xy[:,0]<ox+15.6*s)&(np.abs(xy[:,1]-oy)<13*s);xy=xy[:np.argmin(inb)] if not inb.all() else xy;line(xy[::2],np.array(col)*k,2.6);
        sight(5.235,66.9,LG*1.0);sight(8.6,68.2,BL*.8)
        ex,ey=ox+15.4*s,oy-BC*s
        text('our line of sight',ox+15.2*s,oy-5.235*s-22-103,24,'i',tG,0,'r')
        text('just outside the edge: a long way through the gas',ox,oy+330,26,'im',tAM,ss(67.6,68.4,t)*w,'m');text('farther out: a short way',ox,oy-318,26,'im',(.6,.82,1.),ss(69.2,70,t)*w,'m')
        text('to us',ox+15.2*s,oy-3.6*s,24,'i',tW,ss(67.4,68,t)*w,'r')
        # marker on the picture
        a=ss(66.6,67.3,t)*(1-ss(71.4,72.2,t))*w;circ(x+0,y-5.235*p,11,np.array([1,1,1.])*a*1.2,2.);circ(x+0,y-8.6*p,11,BL*a*ss(68.2,69,t)*1.4,2.)
    text('the faint glow inside is gas in front of the hole',x,1000,22,'i',tW,win(t,63.6,66.0,.4,.4)*.8,'m')
    k=ss(71.4,72.1,t)*w;circ(x,y,5.9*p,np.array([1,1,1.])*k*.7,2.,48);text('the ring',x,y-6.4*p,34,'c',tW,k,'m')
    text('In the real picture, most of the light probably comes straight from the nearby gas.',960,1000,26,'i',tW,win(t,70.6,73.3,.4,.4)*.9,'m')
# ---------------------------------------------------------------- 5 it always faces you
def s_face(t):
    w=win(t,73.3,84.3,.6,.55);inc=kf(t,(73.4,58),(76.6,46),(77.9,6),(79.0,6),(80.5,87),(84.4,84));I=gasv(t*SPD,inc,13.5,cx=430)
    x=np.arange(W);bg(I*ss(560,900,x)[None],OR*expo(inc)*w)
    c=np.cos(np.radians(inc));th=np.linspace(0,TAU,240);X,Y=480,540
    for a,b,k in((2.0,2.5,.42),(2.56,3.05,.75),(3.12,3.32,.36),(3.42,3.9,.55)):
        top=np.stack([X+a*78*np.cos(th),Y+a*78*np.sin(th)*c],1);bot=np.stack([X+b*78*np.cos(th),Y+b*78*np.sin(th)*c],1);fill(top,bot,np.array([.62,.60,.56])*k*w*.55)
        if c<.12: line(np.array([[X-b*78,Y],[X-a*78,Y]]),np.array([.62,.60,.56])*k*w*.5,1.5);line(np.array([[X+a*78,Y],[X+b*78,Y]]),np.array([.62,.60,.56])*k*w*.5,1.5)
    text('a flat ring',X,930,30,'c',tG,w,'m');text("a black hole's ring",1390,1010,30,'c',tAM,w,'m')
    text('from above',960,90,40,'c',tW,win(t,77.7,79.3,.3,.3),'m');text('from the side',960,90,40,'c',tW,win(t,79.5,84.3,.5,.4),'m')
    text('SIMULATION',1860,1050,18,'im',tG,w*.8,'r',tr=3)
# ---------------------------------------------------------------- 6 huge, and far
def s_huge(t):
    w=win(t,84.2,97.3,.8,.35);h=float(np.exp(kf(t,(84.3,np.log(13)),(86.4,np.log(12)),(89.6,np.log(2.75)),(93.4,np.log(2.55)))));
    z=ss(93.5,96.9,t);h*=np.exp(z**1.25*8.2)
    if z>0: stars(1.6*ss(.25,1,z)*w,.1,.25+.02*z,.6)
    if h<26: bg(gasv(t*SPD,M87['inc'],h,roll=M87['roll'],ss=3),OR*expo(17)*w*1.1)
    else:
        global _FAR
        try: _FAR
        except NameError: _FAR=gas.render(96*SPD,M87['inc'],24,roll=M87['roll'],W=1080,H=1080,q=4)
        s=1080*24/h;u=max(s,2);I=cv2.resize(_FAR,(max(int(u),2),)*2,interpolation=cv2.INTER_AREA);pic(I[...,None]**.85*1.1*OR*expo(17)*1.1,960,540,u,w*1.);dots([[960,540]],max(7,s*.05),OR*w*2.2*ss(60,900,h))
    k=win(t,87.2,94.3,.8,.6);p=540/h;AU=1/64.17  # M in astronomical units
    if k>0 and h<30:
        circ(960,540,2*p,np.array([.55,.66,.95])*k,2.2,72);text('the hole itself: 38 billion km across',960,540+2*p+48 if 540+2*p+48<1050 else 1040,28,'i',(.75,.83,1.),win(t,89.0,94.0),'m')
        for a,nm,col in((30.07,'Neptune',(.35,.55,1.)),(19.2,'Uranus',(.5,.85,.95)),(9.54,'Saturn',(.95,.8,.5)),(5.2,'Jupiter',(.95,.65,.45)),(1.,'Earth',(.4,.7,1.))):
            r=a*AU*p;circ(960,540,r,np.array(col)*k*.75,1.5);an=1.0+a*.7+t*.25/a**.6;dots([[960+r*np.cos(an),540+r*np.sin(an)]],6 if a>1 else 3.5,np.array(col)*k*1.8,3,k)
        text("Neptune's orbit",960,540-30.07*AU*p-20,26,'i',(.6,.75,1.),win(t,90.4,94.0),'m')
    text('55 million light-years',960,930,46,'c',tW,win(t,94.8,97.25,.5,.3),'m')
    text('SIMULATION, TO SCALE',1860,1050,18,'im',tG,win(t,84.6,94)*.8,'r',tr=3)
import os
PL=os.environ.get('PLATES','plates')   # test.sh points this at single test pictures
def plate(sc,T):
    i=int(max(T,0)*24+1e-6);n=max(j for j in range(12) if os.path.exists(f'{PL}/{sc}_{j:02d}.raw'));i=min(i,n*12+11)
    a=np.fromfile(f'{PL}/{sc}_{i//12:02d}.raw','u2',1920*1080*3,offset=(i%12)*1920*1080*6).reshape(1080,1920,3)/65535.;return a*a*6
def s_moon(t):
    w=win(t,97.05,102.9,.35,.6);P=plate(0,t-97.05);bg(P*(P.mean(2,keepdims=True)+.02)**.35,(.40*w,.41*w,.43*w));text('Seen from Earth, this is how big the ring looks: a doughnut 8 cm across, 384,000 km away',960,270,26,'i',tW,win(t,99.6,102.8),'m')
# ---------------------------------------------------------------- 7 the dish you would need
_SIM=None
def simu(n=800):    # simulated M87 on a 1 microarcsecond grid; 1 M = 3.8 uas
    global _SIM
    if _SIM is None:
        I=gas.render(700.,M87['inc'],110/3.8/2,roll=M87['roll'],W=1080,H=1080,q=4);_SIM=cv2.resize(I,(220,220),interpolation=cv2.INTER_AREA)
    return _SIM
def s_dish(t):
    w=win(t,102.85,118.2,.6,.5);LD=kf(t,(102.6,np.log10(.03)),(109.2,np.log10(.03)),(110.6,3.),(112.2,3.),(116.0,np.log10(12742.)));D=10**LD
    X,Y,R=520,520,350;globe(X,Y,R,-85+3*(t-102),12,w,.75);stars(0)
    k=ss(106.4,107.2,t)*w;r=max(R*D/12742,5)
    dots([[X,Y]],r,CY*k*.16,3);circ(X,Y,r,CY*k*1.2,2.5)
    if r>40:
        for f in(.25,.5,.75): circ(X,Y,r*f,CY*k*.22,1.2)
        for a in np.arange(12)*TAU/12: line(np.array([[X,Y],[X+r*np.cos(a),Y+r*np.sin(a)]]),CY*k*.16,1.)
    lb=f'{D*1000:,.0f} metres' if D<1 else f'{float(f"{D:.2g}"):,.0f} km' if D<12000 else '12,700 km'
    text('WIDTH OF THE DISH',X,935,22,'im',tCY,k,'m',tr=4);text(lb,X,990,50,'i',tW,k,'m')
    th=1.3e-3/(D*1e3)/UA;S=simu();pad=290;B=np.zeros((800,800),'f4');B[pad:pad+220,pad:pad+220]=S;sg=min(th/2.355,130);B=cv2.GaussianBlur(B,(0,0),max(sg,.5),borderType=cv2.BORDER_CONSTANT) if sg<129 else np.exp(-0*B);B=B/B.max();c=B[400-60:400+60,400-60:400+60]
    pic(hot(up(c*(.62+.32*ss(3.2,3.95,LD)),560)),1390,520,560,k);frame_(1390,520,560,k);text('WHAT IT WOULD SEE',1390,935,22,'im',tAM,k,'m',tr=4)
    text(f'finest detail: {th:,.0f} microarcseconds' if th<1e4 else 'finest detail: 9 million microarcseconds' if 0 else f'finest detail: {float(f"{th:.1g}"):,.0f} microarcseconds',1390,985,28,'i',tW,k,'m')
    text('Calculated for radio waves 1.3 mm long. The ring is 42 microarcseconds wide.',960,1048,20,'i',tG,k*.9,'m')
def s_field(t):
    w=win(t,118.12,123.3,.5,.45);bg(plate(1,t-117.9),(w*1.15,)*3)
# ---------------------------------------------------------------- 8 the array
SAY=[(5,126.45,'Spain'),(2,127.05,'Arizona'),(4,127.95,'Mexico'),(0,128.6,'Chile'),(3,129.15,'Hawaii')]
rgn=np.random.default_rng(2);NOI=[np.convolve(rgn.standard_normal(9000),np.exp(-np.linspace(-2,2,9)**2),'same')/2.2 for _ in range(5)]
def s_array(t):
    w=win(t,123.22,137.7,.5,.5);up_=ss(132.0,133.2,t);X=960;Y=540-130*up_;R=430-110*up_;h=kf(t,(123,.2),(126.4,.9),(129.6,4.4),(132,5.2),(137.7,6.4));lo=lon0(h);globe(X,Y,R,lo,DEC,w,.85)
    p,z=site(LL,X,Y,R,lo,DEC)
    text('April 2017',X,86,44,'c',tW,win(t,123.4,132.0),'m')
    for i,t0,nm in SAY:
        k=ss(t0-.15,t0+.2,t)*w;fl=np.exp(-max(t-t0,0)*2.)
        if z[i]>0: dots(p[i:i+1],22+40*fl,LG*k*(1+2*fl)*.8);dots(p[i:i+1],6,np.array([1,1,.9])*k*2,3);text(nm,p[i,0]+16,p[i,1]-14,30,'im',tW,k*(1-up_*.0)*min(1,z[i]*6))
    text('Seven telescopes at five sites. An eighth, at the South Pole, cannot see M87.',X,1040,24,'i',tG,win(t,129.2,132.3,.5,.5),'m')
    k=ss(132.4,133.2,t)*w
    if k>0:
        ck=max(t-132.4,0.)
        for j,(i,_,nm) in enumerate(SAY):
            y=782+58*j;x=np.linspace(420,1500,900);o=int((ck+1)*300)+j*700;a=NOI[j][o:o+900];line(np.stack([x,y+a*15],1),LG*k*.55*np.clip((x-420)/80,0,1)[:,None],1.)
            text(nm,390,y+9,26,'i',tW,k,'r');text(f'03:14:{7+ck*1.007313571:012.9f}',1530,y+9,24,'i',tCY,k)
# ---------------------------------------------------------------- 9 stripes
def pick(a,b,n=0):
    k=np.where(((ROW[:,1]==a)&(ROW[:,2]==b))|((ROW[:,1]==b)&(ROW[:,2]==a)))[0];return ROW[k[min(n,len(k)-1)]]
def base(pa,pb,k,col=LG,wd=3.): line(np.linspace(pa,pb,12),np.array(col)*k,wd)
def s_strip(t):
    w=win(t,137.5,160.7,.6,.6);ta=q('h3',0)+.1;v=ss(ta-1.0,ta,t) # layout: globe left, stripe centre-right; then sum
    near,far=pick(2,4,2),pick(3,5,1)
    te=q('h2',2)-.1;nshow=0
    if t<q('h2',1)-.15: r=near;h=near[0]
    elif t<te: r=far;h=far[0]
    else:
        u=ss(te,te+1.2,t)*0+np.clip((t-te)/(159.2-te),0,1);n=len(_ord);cnt=lambda z:np.clip((z-te)/(159.2-te),0,1)**1.5*(n-1)+1;nshow=cnt(t);h=_ord[int(min(nshow,n-1))][0];t0=te+int((t-te)/.42)*.42;r=_ord[int(min(cnt(t0),n-1))];r2=_ord[int(min(cnt(t0+.42),n-1))];mx=ss(t0+.12,t0+.42,t) # stripes change about twice a second, softly
    hh=kf(t,(137.5,near[0]),(q('h2',1)-.5,near[0]),(q('h2',1)+.1,far[0]),(te,far[0]),(te+.6,_ord[0,0])) if t<te+.6 else float(np.mean([_ord[int(min(cnt(t+d),n-1))][0] for d in np.linspace(-.5,.5,13)]))
    X,Y,R=430,500,320;lo=lon0(hh);globe(X,Y,R,lo,DEC,w,.8);p,z=site(LL,X,Y,R,lo,DEC)
    for i in range(7):
        if z[i]>-.02: dots(p[i:i+1],5.5,np.array([1,1,.9])*w*1.4,3);dots(p[i:i+1],18,LG*w*.35)
    k=ss(q('h1',1)-.2,q('h1',1)+.6,t)*w
    if nshow: 
        act=_ord[np.abs(_ord[:,0]-h)<.02]
        for q2 in act: a,b=int(q2[1]),int(q2[2]);base(p[a],p[b],w*.30,LG,1.6)
    a,b=int(r[1]),int(r[2]);base(p[a],p[b],k*1.1);dots(p[[a,b]],26,LG*k*.8)
    if t<q('h2',2)-.3:
        for i in(a,b): text(NAMES[i],p[i,0],p[i,1]-24,26,'im',tW,k,'m')
    sx=1290-195*v;ss_=560-130*v;ks=ss(q('h1',2)-.35,q('h1',2)+.35,t)*w
    s=stripe(r) if not nshow else stripe(r)*(1-mx)+stripe(r2)*mx;amp=1.
    pic(stc(s*amp),sx-0*v,500,ss_,ks);frame_(sx,500,ss_,ks);text('ONE PAIR, ONE PATTERN OF STRIPES',sx,500+ss_/2+44,20,'im',tG,ks,'m',tr=3)
    text('close together: broad stripes',sx,500-ss_/2-34,30,'c',tW,win(t,q('h2',0),q('h2',1)-.05,.3,.2),'m');text('far apart: fine stripes',sx,500-ss_/2-34,30,'c',tW,win(t,q('h2',1),te+.2,.2,.3),'m')
    v=ss(ta-.15,ta+.6,t);ss_=430
    if v>0:
        c=CUM[int(min(nshow,len(_ord)))];c=c/np.abs(c).max();pic(hot(np.clip(c,0,1)**.95),1625,500,ss_,v*w);frame_(1625,500,ss_,v*w);text('ALL OF THEM, ADDED UP',1625,500+ss_/2+44,20,'im',tAM,v*w,'m',tr=3)
        text(f'{int(nshow)} patterns',1625,500+ss_/2+84,26,'i',tW,v*w,'m')
    hm=hh;text(f'11 April 2017, {int(hm):02d}:{int(hm%1*60):02d} UT',X,905,26,'i',tG,w,'m')
    text('Real measurements from the public Event Horizon Telescope data. The Earth is drawn as M87 sees it.',960,1040,20,'i',tG,win(t,139,160.4)*.9,'m')
# ---------------------------------------------------------------- 10 is the ring real?
def panel(J,x,y,s,a,lab=None,lc=tW):
    pic(hot(up(J,int(s))),x,y,s,a);frame_(x,y,s,a)
    if lab: text(lab,x,y+s/2+46,28,'c',lc,a,'m')
def ringicon(x,y,r,k,seed):
    th=np.linspace(0,TAU,160);b=.45+.55*np.clip(np.sin(th+seed),0,1);line(np.stack([x+r*np.cos(th),y+r*np.sin(th)],1),(OR*1.5)[None]*b[:,None]*k,5+9*b)
def s_gaps(t):
    w=win(t,160.3,170.0,.6,.5);S=520;x,y=560,510
    uv=np.concatenate([ROW[:,3:5],-ROW[:,3:5]])/9.2e9;n=int(len(ROW)*ss(160.4,162.4,t));m=np.r_[np.arange(n),np.arange(n)+len(ROW)];circ(x,y,S/2,np.array([.4,.5,.65])*w*.5,1.5)
    if n: dots(np.stack([x-uv[m,0]*S/2,y-uv[m,1]*S/2],1),4,LG*w*1.2,3)
    text('EVERY PATTERN THEY MEASURED',x,y+S/2+48,20,'im',tG,w,'m',tr=3);text('one dot is one pattern of stripes; the empty parts were never measured',x,y+S/2+86,24,'i',tG,win(t,161.6,169.9),'m')
    c=CUM[-1]/CUM[-1].max();k=1-ss(164.2,166.0,t);X=1360;pic(hot(np.clip(c,0,1)),X,y,S,w*k)
    u=ss(164.2,167.6,t);pic(hot(up(run_at('101_blob',u**1.5),S)),X,y,S,w*(1-k));frame_(X,y,S,w)
    text('JUST ADDED UP',X,y+S/2+48,20,'im',tG,w*k,'m',tr=3);text('GAPS FILLED IN BY A COMPUTER',X,y+S/2+48,20,'im',tAM,w*(1-k),'m',tr=3)
def s_teams(t):
    w=win(t,169.7,175.4,.5,.5)
    for j in range(4):
        x=390+380*j;y=500;s=330;k=ss(170.2+.22*j,170.7+.22*j,t)*w;frame_(x,y,s,k,(.6,.7,.9));text(f'Team {j+1}',x,y-s/2-30,32,'c',tW,k,'m');f=ss(173.4+.12*j,173.8+.12*j,t)
        text('?',x,y+30,90,'c',tG,k*(1-f)*.8,'m');ringicon(x,y,78+[0,4,-5,2][j],f*k,[.1,-.25,.3,0][j])
    text('Each team worked alone for seven weeks. All four rings: 38 to 44 microarcseconds wide, brighter at the bottom.',960,800,26,'i',tG,win(t,173.6,175.3,.4,.4)*1.,'m');text('sketches, not their images',960,840,22,'i',tG,win(t,173.6,175.3,.4,.4)*.8,'m')
def smo(n,u):   # light smoothing in time, exact at both ends
    e=.09*min(1,u/.09,(1-u)/.09);return np.mean([run_at(n,float(np.clip(u+d*e,0,1))) for d in np.linspace(-1,1,7)],0)
def s_try(t):
    S=500;xs=(410,960,1510);y=490;w=win(t,175.1,187.2,.5,.5);q0=[q('i3',i) for i in(1,2,3)];go=q('i3',4)
    for x,n,t0,lab in zip(xs,('101_blob','101_disc','101_two'),q0,('a blob','a plain disc','two spots')):
        k=ss(t0-.1,t0+.4,t)*w;u=np.clip((t-go+.2)/1.9,0,1)**1.2;panel(smo(n,u),x,y,S,k);text('start: '+lab,x,y-S/2-30,30,'c',tW,k*(1-ss(go,go+.4,t)),'m');text('fitted to the real data',x,y-S/2-30,30,'c',tAM,k*ss(go+1.3,go+1.8,t),'m')
    text('Our own reconstruction, from the public data of 11 April 2017',960,875,28,'i',tG,win(t,175.6,187.0),'m');text('The same measurements, three different first guesses',960,918,24,'i',tG,win(t,179,187.0)*.85,'m')
    text('On the other three days our simple program gave noisier pictures, mostly with no clear ring. The official teams found the ring on all four days.',960,980,26,'i',tW,win(t,176.4,187.0)*.9,'m')
_tr=None
def truth():
    global _tr
    if _tr is None: g2=(np.arange(200)-99.5)*110/200;R=np.hypot(*np.meshgrid(g2,g2));_tr=cv2.GaussianBlur((R<35).astype('f4'),(0,0),10/2.355*200/110)
    return _tr
def s_fake(t):
    w=win(t,186.9,196.9,.5,.6);y=490;S=500;k=ss(187.3,188,t)*w;a=1-ss(192.3,193.0,t);go=q('i4',1)-.2;u=np.clip((t-go)/1.5,0,1)**1.3
    pic(hot(truth()*.72),410,y,S,k*a);frame_(410,y,S,k*a);text('fake data made from this',410,y-S/2-30,30,'c',tW,k*a,'m')
    for x,n,l in((960,'sdisc_blob','start: a blob'),(1510,'sdisc_disc','start: a disc')):
        k2=ss(188.6,189.4,t)*w*a;panel(smo(n,u),x,y,S,k2);text(l,x,y-S/2-30,30,'c',tW,k2*(1-ss(go,go+.4,t)),'m');text('what comes back',x,y-S/2-30,30,'c',tAM,k2*ss(go+.5,go+1,t),'m')
    text('Same program, same telescopes, same gaps',960,875,28,'i',tG,win(t,187.5,192.9),'m');text('Starting from two spots did not fit. With other settings, it gave an uneven patch.',960,930,26,'i',tW,win(t,187.7,192.9)*.9,'m')
    k=ss(192.6,193.4,t)*w;pic(hot(up(AV*VIG,720)),960,520,700*(1+.02*(t-192.6)),k)
    text('Our own reconstruction, not the official picture',960,960,26,'i',tW,k*.9,'m')
# ---------------------------------------------------------------- 11 the size, the bright side, the repeats
def s_size(t):
    w=win(t,196.6,209.1,.6,.55);S=720;x,y=600,520;p=S/110;pic(hot(up(AV,S)),x,y,S,w);frame_(x,y,S,w);X=1080
    text('Our own reconstruction, not the official picture',x,y+S/2+44,26,'i',tW,w*.9,'m');k=ss(204.2,205.2,t)*w;circ(x,y,37.6/2*p,CY*k*1.3,2.5,60);
    a=ss(198.8,199.6,t)*w;text('WEIGHED BY ITS STARS',X,330,22,'im',tG,a,tr=4);text('6.2 billion Suns',X,385,48,'c',tW,a)
    a=ss(204.2,205,t)*w;text("WHAT EINSTEIN'S THEORY THEN SAYS",X,480,22,'im',tCY,a,tr=4);text('dark edge about 38 microarcseconds wide,',X,533,38,'c',tW,a);text('with the bright ring just outside it',X,578,38,'c',tW,a)
    a=ss(207.4,208,t)*w;text('WHAT THE OFFICIAL TEAM MEASURED',X,672,22,'im',tAM,a,tr=4);text('a ring 42 wide, give or take 3',X,727,48,'c',tW,a)
    text('An estimate from the motion of gas came out about half as heavy. The official picture sided with the stars.',960,1030,22,'i',tG,win(t,205.6,209.2)*.9,'m')
def s_side(t):
    w=win(t,209.05,214.25,.6,.5);h=11.;I=gasv(t*SPD,M87['inc'],h,roll=M87['roll']);bg(I,OR*expo(17)*w*1.15);k=ss(210.6,211.4,t)*w;p=540/h
    ph=t*.5
    for i in range(5):
        th=np.linspace(0,.55,30)+ph+i*TAU/5;r=7.6*p;xy=np.stack([960+r*np.cos(th),540+r*np.sin(th)],1);line(xy,np.array([1,1,1.])*k*np.linspace(0,.8,30)[:,None],2.2);d=xy[-1]-xy[-2];arrow(xy[-1]-d,d/np.linalg.norm(d)*20,np.array([1,1,1.])*k*.8,1.5,18)
    text('rushing toward us: brighter',960,1010,34,'c',tW,ss(211.6,212.4,t)*w,'m');text('moving away: dimmer',960,62,30,'c',tG,ss(212.2,213,t)*w,'m');text('SIMULATION',1860,1050,18,'im',tG,w*.8,'r',tr=3)
def s_again(t):
    w=win(t,214.2,221.8,.5,.8);I=gas.render(t*32,M87['inc'],14.5,roll=M87['roll'],W=1080,H=1080,turb=.95,cx=0,cy=0);sg=12/2.355/3.8*540/14.5*.8;I=cv2.GaussianBlur(cv2.resize(I,(540,540),interpolation=cv2.INTER_AREA),(0,0),sg/2)
    pic(hot(I/I.max()*.95),620,520,860,w);r=5.75*430/14.5
    circ(620,520,r,np.array([1,1,1.])*ss(217.4,218.4,t)*w*.8,2.,60);X=1180
    text('WIDTH OF THE RING',X,330,22,'im',tG,ss(214.8,215.6,t)*w,tr=4)
    for i,(yr,v) in enumerate((('2017','42 to 46'),('2018','41 to 44'),('2021','43 to 44'))): a=ss(215.2+.6*i,215.9+.6*i,t)*w;text(yr,X,410+80*i,46,'c',tAM,a);text(v,X+150,410+80*i,46,'c',tW,a)
    text('microarcseconds, from the 2025 team analysis',X,640,24,'i',tG,ss(217,217.8,t)*w);text('SIMULATION, SPED UP AND BLURRED LIKE THE REAL PICTURE',620,1000,18,'im',tG,w*.8,'m',tr=2)
def s_end(t):
    w=ss(221.4,222.8,t)*(1-ss(234.6,237.4,t));h=kf(t,(221,110/3.8/2),(232,12.));p=540/h;u=ss(225.8,228.6,t)
    if u<1: s=110/3.8*p;pic(hot(up(AV*VIG,1000)),960,540,s,w*(1-u))
    if u>0:
        I=gasv(t*SPD,M87['inc'],h,roll=M87['roll']);dk=ss(229.3,231.0,t);yy,xx=np.mgrid[0:H,0:W];bg(I*(1-dk*.0),OR*expo(17)*1.15*w*u)
    text('Our own picture, rebuilt from the public telescope data',960,1030,26,'i',tW,win(t,222.8,226.6)*.9,'m');text('Simulation, sharper than any telescope can see today',960,1030,24,'i',tG,win(t,228.6,233.6)*.9,'m')
SC=[(4.5,12.3,s_open),(12.3,34.1,s_dark),(33.8,63,s_rays),(62,73.5,s_bright),(73.2,84.7,s_face),(84.1,97.35,s_huge),(97.,103,s_moon),(102.5,118.3,s_dish),(117.8,123.4,s_field),(122.9,137.8,s_array),(137.4,160.8,s_strip),(160.2,170.1,s_gaps),(169.6,175.5,s_teams),(175,187.3,s_try),(186.8,197,s_fake),(196.5,209.4,s_size),(208.9,214.5,s_side),(214,221.9,s_again),(221.3,238.5,s_end)]
def frame(t):
    clear();add()
    for a,b,f in SC:
        if a<=t<b: f(t)
    finish(int(t*24+.5),1.,1.,.07);flush()
