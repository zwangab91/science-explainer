import sys
from sc import *
AMB=(1.,.42,.10);BLU=(.12,.55,1.)
tA=(1.,.76,.42);tB=(.55,.84,1.)
EV=np.load('cache/ev.npz')
def q0(id): return q(id,0)
def last(id): return max(v[1] for k,v in C.items() if k[0]==id)
A1=q0('a4');TI=q('a4',1,1)+.25;B0=q0('b1')-.55;B2=q0('b2')-.35;B4=q0('b4')-.45;C0=q0('c1')-.6;D0=q0('d1')-.35;D2=q0('d2')-.35;D3=q0('d3')-.3;D4=q0('d4')-.35;D6=q0('d6')-.35;D7=q0('d7')-.35;E1=q0('e1')-.4;E3=q0('e3')-.4;F1=q0('f1')-.9;F2=q0('f2')-1.0;F3=q0('f3')-.35;F4=q0('f4')-.3;G1=q0('g1')-.5
def cap(s,t,a,b,y=1000,col=tG,sz=26): text(s,960,y,sz,'i',col,win(t,a,b,.4,.4),'m')
stars=np.random.default_rng(1).uniform(0,1,(260,3))
def starf(g): dots(stars[:,:2]*[W,H],1.3+stars[:,2]*1.2,(g*(.05+.5*stars[:,2:3]**3))*np.array([.8,.9,1.]))
# ------------------------------------------------------------ A hook
def hook(t):
    u=ss(2.2,q0('a3')+.2,t);sq=ss(q0('a3')+1.6,q0('a3')+3.4,t)*(1-ss(q('a4',1)+.2,q('a4',1)+1.5,t));k=np.exp(np.log(.07)*sq)
    d=np.exp(np.interp(u,[0,1],[np.log(70),np.log(6.4)]));yaw=1.36*ss(q0('a3')-.6,q0('a3')+2.6,t)-.9*ss(q('a4',1)+.2,q('a4',1)+2.5,t)
    fly=ss(TI-.1,TI+5.2,t);cam=Cam((d*np.sin(yaw)+0,(.45*yaw),d*np.cos(yaw)),(0,-.1*yaw,0),34)
    starf(.5);proton(cam,k,T=t*1.1,g=1.15*(1-.72*ss(TI-.3,TI+.5,t)),haze=.22*(1-sq*.6),qk=.75*(1-.7*ss(TI-.3,TI+.5,t)))
    a=win(t,TI+.35,B0-.35,.8,.6);text('What If You Were',960,500,70,'c',(1,.97,.92),a,'m');text('a Proton in a Collider?',960,606,104,'cb',(1,.97,.92),a,'m')
    return min(ss(.3,1.6,t),1-ss(B0-.45,B0,t))
# ------------------------------------------------------------ B home
def ringland(t,a,b,rR=4.243):
    u=(t-a)/(b-a);an=np.radians(-128+26*u);R=17.5-3.5*u;cam=TCam((R*np.cos(an),R*np.sin(an),8.6-1.4*u),(0,.9,.5),38);terrain(cam,1.,ss(a+.6,a+3,t),rR,t*2.1);return cam
def lab3(cam,p,s,a,dy=-46,col=(1,1,1)):
    xy,z=cam(p);line(np.array([xy+[0,dy+10],xy+[0,-3]]),np.array(col)*.35*a,1.2);text(s,xy[0],xy[1]+dy,25,'im',col,a,'m')
def home(t):
    cam=ringland(t,B0,B2+.5);a=win(t,B0+3.4,B2-.3)
    lab3(cam,(4.243*np.cos(-.25),4.243*np.sin(-.25),.75),'Large Hadron Collider, 27 km around',win(t,q('b1',1),B2-.3),-120)
    lab3(cam,(9.6,4.2,.6),'Lake Geneva',a,-52,(.85,.88,.93));lab3(cam,(-6.6,9.5,2.1),'Jura mountains',a,-52,(.85,.88,.93));text('Glowing ring added to show the buried tunnel',60,1036,22,'i',tG,a*.9)
    return min(ss(B0,B0+.7,t),1-ss(B2-.4,B2,t))
def race(t):
    s0=q('b2',1)+1.55;z=ss(q0('b3')-.75,q0('b3')+.35,t);pxkm=1400/384400;x0,y0=260,520
    starf(.6*(1-z))
    if z<1:
        g=1-z;c=Cam((0,0,18),(0,0,0),20);rE=6371*pxkm*1.0
        # Earth drawn at true size on this scale: exact disc from the ball shader
        S=c.f/18;pos=((x0-960)/S,(540-y0)/S,0);sc=rE/S
        c2=Cam((0,0,18/sc),(0,0,0),20);rball(c2,0,0,0,g*1.3,1,pos=(pos[0]/sc,pos[1]/sc,0),yaw=.6,rect=(x0-60,H-y0-60,120,120))
        dots([[x0+1400,y0]],1737*pxkm+1,[[.55*g,.55*g,.52*g]],3,g)
        line(np.array([[x0+30,y0],[x0+1386,y0]]),np.array([.05,.07,.10])*g,1.);text('Earth',x0,y0+70,26,'im',(.8,.86,.95),g*ss(B2+.2,B2+.8,t),'m');text('Moon',x0+1400,y0+50,26,'im',(.8,.86,.95),g*ss(B2+.2,B2+.8,t),'m')
        u=np.clip(t-s0,0,1);X=x0+299792.458*pxkm*u
        if t>s0:
            line(np.stack([np.linspace(max(x0,X-420),X,40),np.full(40,y0)],-1),np.linspace(0,1,40)[:,None]**2*np.array([.5,.8,1.])*1.6*g,2);dots([[X,y0]],15,[np.array([1.6,1.8,2.])*g])
            text(f'{u:.2f} s',X,y0-54,34,'im',(1,1,1),g,'m')
        text('True scale, real speed',960,960,26,'i',tG,g*ss(B2+.4,B2+1,t),'m')
    if z>0:
        g=z;m=1+.0;xl=1360;xp=560;y=520;line(np.array([[60,y],[xp,y]]),np.array([.10,.4,.8])*.5*g,2);line(np.array([[xp+30,y],[xl,y]]),np.array([.05,.07,.10])*g,1.)
        dots([[xl,y]],90,[np.array([2.4,2.6,2.8])*g]);dots([[xp,y]],54,[np.array([.3,1.1,2.4])*g]);dots([[xp,y]],16,[np.array([2,2.4,2.6])*g])
        text('light',xl,y-92,32,'im',(1,1,1),g,'m');text('you',xp,y-92,32,'im',tB,g,'m')
        a=ss(q0('b3')+.7,q0('b3')+1.2,t);line(np.array([[xp,y+80],[xl,y+80]]),np.array([.7,.75,.8])*a,1.5)
        for x in(xp,xl): line(np.array([[x,y+66],[x,y+94]]),np.array([.7,.75,.8])*a,1.5)
        text('2.9 meters behind, after 299,792 kilometers',960,y+140,38,'im',(1,1,1),a,'m')
    return min(ss(B2,B2+.4,t),1-ss(B4-.35,B4,t))
def hoopring(cam,hr,hy,t,g=1.,tilt=.07,spd=3.2):
    th=np.linspace(0,2*np.pi,361);w=t*2.6;P=np.stack([hr*np.cos(th)+.05*np.cos(w),hy+tilt*np.cos(th-w)*hr,hr*np.sin(th)+.05*np.sin(w)],-1);xy,z=cam(P)
    back=(P[:,2]<.0)&(np.abs(P[:,0])<.16);v=np.where(back,.06,1.)
    line(xy,(v*g)[:,None]*np.array([.18,.62,1.2])*.9,4.);line(xy,(v*g)[:,None]*np.array([.6,.9,1.])*1.2,1.5)
    i=int((t*spd%(2*np.pi))/(2*np.pi)*360);tr=[(i-j)%360 for j in range(46)][::-1];line(xy[tr],(v[tr]*g*np.linspace(0,1,46)**2)[:,None]*np.array([.8,1.8,2.6])*1.5,5);dots(xy[i:i+1],22,[np.array([1.6,2.4,2.8])*g*v[i]])
def hoop(t):
    c1=q('b4',2);z=ss(c1-.35,c1+.5,t)
    if t<c1+.05:
        cam=ringland(t,B4-6,c1+6,4.243);text('Lab: 27 km per lap',960,990,40,'im',(1,1,1),win(t,q('b4',1),c1-.3),'m');return min(ss(B4,B4+.4,t),1-ss(c1-.35,c1+.02,t))
    b5=q0('b5');u=ss(b5-.6,b5+.6,t);an=.35+.10*(t-c1);cam=Cam((4.3*np.sin(an),1.75,4.3*np.cos(an)),(0+.0,.93,0),34)
    # shift figure left when the clocks come in
    cam.pos=cam.pos+cam.R[0]*.78*u;person(cam,1.25,t*2.6);add();hoopring(cam,.585,1.0,t)
    a=win(t,c1+.9,b5-.5);text('You: 3.7 m per lap',960,1010,40,'im',tB,a,'m')
    if u>0:
        r=ss(b5+.5,q('b5',1)+1.0,t);s=int(36000*r);x=1500
        text('Lab clock',x,330,30,'im',tG,u,'m');text(f'{s//3600:02d}:{s//60%60:02d}:{s%60:02d}',x,430,96,'i',(1,1,1),u,'m')
        text('Your clock',x,600,30,'im',tB,u,'m');text(f'{36000*r/7247.36:.1f} s',x,700,96,'i',tB,u,'m')
    return min(ss(c1,c1+.4,t),1-ss(C0-.4,C0,t))
# ------------------------------------------------------------ C look ahead
def look(t):
    s0=q('c2',1)-.1;s1=q0('c3')+3.6;lg=np.log10(7247.36)*np.clip((t-s0)/(s1-s0),0,1)**1.15
    cam=Cam((0,0,0),(0,0,-1),75);L0=q('c3')+4.4;lr=300*ss(L0,L0+.9,t)*(1-ss(q0('c5')-.5,q0('c5')+.2,t));fb.use();ctx.disable(moderngl.BLEND)
    fc=1.7*(1-.86*ss(q('c1',2)+.2,q('c1',2)+1.2,t)*(1-ss(q('c1',2,1),q('c1',2,1)+.6,t)))
    z0=.10*(t-C0)+ .25*np.maximum(t-s0,0)**1.6*.15
    pipe(fb,bb=BB,lg=float(lg),z0=float(z0),T0=20.,fc=float(fc)*(1-.92*float(ss(s1-2.5,s1,t))),mag=float(1150.),lr=float(lr),line=1. if lr>0 else 0.,bes=float(ss(s0+.1,s0+.8,t)*(1 if lg<3.0 or lr>0 else 1-ss(3.0,3.3,lg))),lc=(480,0),**cu(cam))
    add();core_dot(ss(2.6,3.86,lg))
    if lg>0:
        rb=np.tan(min(2*np.arctan(1/(10**lg*(1+np.sqrt(1-10**(-2*lg))))),1.4))*cam.f
        text('beside you',960+rb*.72+12,540-rb*.72-10,28,'im',(1,.75,.4),ss(s0+.3,s0+.9,t)*ss(26,70,rb)*(1 if rb<640 else 0))
    if lr>200:
        a=ss(200,300,lr);line(np.array([[966,540],[1140,540]]),np.array([.3,.45,.7])*a,1.2)
        text('The dot, magnified 1,150 times',1440,900,26,'im',(1,1,1),a*(1-ss(q0('c4')+.0,q0('c4')+.4,t)),'m')
        text('Walls: 5 to 20 K',1440,892,34,'im',(1,1,1),a*win(t,q0('c4')+.4,q0('c4')+3.2),'m')
        text('Straight ahead: glows like up to 290,000 K',1440,892,34,'im',(1,1,1),a*win(t,q('c4',1)+.4,q0('c5')),'m');text('wall lines drawn in',1440,934,22,'i',tG,a*.8,'m')
        rb=1150*cam.f/7247.36;text('beside you',1440,540-rb-12,24,'im',(1,.72,.35),a,'m');text('behind you',1440,540-236,24,'im',(1,1,1),a,'m');text('ahead',1440,548,24,'im',(1,1,1),a,'m')
    a=win(t,C0+.8,s0+.4);text('Heat glow shown in false blue',60,1036,22,'i',tG,a)
    b=win(t,s0,s1+1.2);sp=np.sqrt(1-10**(-2*lg)) if lg>0 else 0;g_=10**lg
    s=f'{100*sp:.1f}%' if g_<8 else f'{100*sp:.4f}%' if g_<300 else f'{100*sp:.7f}%'
    text(s+' of light speed',960,990,34,'im',(1,1,1),b,'m')
    return min(ss(C0,C0+.8,t),1-ss(D0-.1,D0+.25,t))
def core_dot(g=1.): dots([[960,540]],26,[np.array([1.2,1.6,3.])*g]);dots([[960,540]],8,[np.array([5,5.6,7.])*g])
def emerge(t):
    u=(t-D0)/(D2-D0);core_dot(1-.6*ss(.5,.9,u));d=np.exp(np.interp(ss(.1,.95,u),[0,1],[np.log(900),np.log(5.2)]));cam=Cam((0,0,d),(0,0,0),34);rball(cam,0,g=1.*ss(.12,.3,u),grid=1-ss(8,20,d),yaw=np.pi/2,tint=AMB);return min(ss(D0-.1,D0+.4,t),1-ss(D2-.35,D2,t))
def measure(t):
    a0=q('d2',1);a1=q('d2',2);k=ss(D2+.6,a0+1.4,t);ga=1+ (5*k**2)+ 60*ss(a1,a1+1.8,t)**2;be=np.sqrt(1-1/ga**2)
    v=ss(D2,D2+2.2,t);an=np.radians(88-82*v);cam=Cam((8.7*np.sin(an),.5*v,8.7*np.cos(an)),(0,0,0),28);fb.use();rball(cam,be,0,0,g=1.1)
    x=1/ga
    def pl(xx,s,a,dx):
        P=np.array([[xx,-1.25,0],[xx,1.38,0]]);xy,_=cam(P);line(xy,np.array([.8,.85,.9])*a,1.6);text(s,xy[1,0]+dx,xy[1,1]-18,28,'im',(1,1,1),a,'l' if dx>0 else 'r')
    b=ss(a0+1.6,a0+2.1,t);pl(x,'front',b,8);pl(-x,'back',b,-8);text('both marked at the same instant',960,930,28,'i',tG,b*(1-ss(a1-.2,a1+.2,t)),'m')
    text('100,000,000 times thinner than wide',960,930,40,'im',(1,1,1),ss(a1+1.2,a1+1.7,t),'m')
    return min(ss(D2,D2+.4,t),1-ss(D3-.35,D3,t))
def flatearth(t):
    a=q0('d3');k=ss(a+2.3,a+3.7,t);ga=np.exp(k*np.log(400));cam=Cam((1.0,.5,8.7),(0,0,0),28);starf(.5);rball(cam,np.sqrt(1-1/ga**2),0,0,g=1.2,tx=1,yaw=1.2+.05*(t-a))
    b=ss(a+3.4,a+3.9,t);xy,_=cam(np.array([[0,1.06,0],[0,-1.06,0]]));text('12,700 km tall',xy[0,0]+0,130,34,'im',(1,1,1),ss(a+1.0,a+1.6,t),'m');text('12 cm thick',960,980,44,'im',(1,1,1),b,'m')
    return min(ss(D3,D3+.4,t),1-ss(D4-.35,D4,t))
# light-delay construction, exact, parallel rays, beta=0.9. x right, y away from the eye. radius 1
BE=.9;GA=1/np.sqrt(1-BE*BE)
def delay(t):
    a=q('d4',2);S=150;cx,cy=960,360;eye=np.array([960,960]);yE=(eye[1]-cy)/S
    L=lambda x,y:np.stack([cx+np.asarray(x)*S,cy-np.asarray(y)*S],-1)
    # sim time tau: far point emits at tau=-1, near point at tau=+1 (units R/c), centre at x=BE*tau ; arrival at plane y=-3 tau=+4... shown to the eye line
    te=a+1.2;tn=q0('d5')-1.7;sp=2/(tn-te);tau=(t-te)*sp-1
    hold=ss(q0("d5")-.2,q0('d5')+.2,t);th=np.linspace(0,2*np.pi,181)
    x=BE*tau;g=1.
    vis=1-hold
    P=L(x+np.cos(th)/GA,np.sin(th));T0=L(x+np.cos(th)*0,np.zeros(181));v0=np.array(AMB)
    if t<q0('d5')+.4: fill(L(x+np.cos(th[:91])/GA,np.sin(th[:91])),L(x+np.cos(th[:91])/GA,-np.sin(th[:91])),v0*.22*vis,.6*vis)
    line(P,v0*1.1*vis,2.4)
    ex=np.linspace(-1,1,41);eg=np.array([.8,.9,1.])*(1-hold)*ss(D4+.3,D4+1,t)
    for sg in(-1,1): line(np.stack([960+46*ex,955+sg*20*(1-ex**2)],-1),eg,2.)
    dots([[960,955]],12,[eg*.9],3)
    def ray(px,py,t0,col,s):
        if tau<t0: return
        y=py-(tau-t0);y=max(y,-3.55);xy=L([px,px],[py,y]);line(xy,np.array(col)*.45*(1-.5*hold),1.6);dots(xy[1:],22,[np.array(col)*2.2*(1-hold)]);dots(xy[:1],9,[np.array(col)*1.5])
    c1=np.array([.35,.9,1.2]);
    ray(-BE,1.,-1,c1,'far');ray(BE,-1.,1,(1.2,1.0,.4),'near')
    al=ss(te-.1,te+.3,t);xy=L(-BE,1.);G=L(-BE+np.cos(th)/GA,np.sin(th))
    if tau>-1: line(G,v0*.35*al,1.4)
    if tau>1: line(L(BE+np.cos(th)/GA,np.sin(th)),v0*.35,1.4)
    k=1-hold;text('far side: leaves first',xy[0]-30,xy[1]-26,28,'im',(.6,.92,1.),al*k,'r')
    n=L(BE,-1.);text('near side: leaves later',n[0]+34,n[1]+34,28,'im',(1,.9,.55),ss(tn-.1,tn+.3,t)*k)
    text('The eye catches both at the same moment',960,1040,28,'im',(1,1,1),ss(tn+.6,tn+1,t)*k,'m')
    text('moving at 90% of light speed',60,1036,22,'i',tG,ss(D4+.5,D4+1,t)*k)
    if hold>0:
        # locus of all emission points: x = cos/G - BE*sin  -> stretched picture; its width seen by the eye is exactly 2
        X=np.cos(th)/GA-BE*np.sin(th);Y=np.sin(th);m=int(181*ss(q0('d5'),q0('d5')+1.2,t));
        if m>2: line(L(X,Y)[:m],np.array([.7,1.3,1.6])*1.1,3.)
        b=ss(q('d5',1),q('d5',1)+.7,t);yy=-2.55
        for xx in(-1,1): 
            i=np.argmax(xx*X);line(L([xx,xx],[Y[i],yy]),np.array([.3,.45,.6])*b,1.4)
        line(L([-1,1],[yy,yy]),np.array([1.2,1.3,1.4])*b,4);text('width of the picture = width of the ball',960,L(0,yy)[1]+56,34,'im',(1,1,1),ss(q('d5',1)+.8,q('d5',1)+1.3,t),'m')
        text('where each part was when its light left',1190,250,26,'im',(.65,.92,1.),ss(q0('d5')+.8,q0('d5')+1.3,t))
    return min(ss(D4,D4+.4,t),1-ss(D6-.35,D6,t))
def flyby(t,a=None,b=None,lab=True):
    a=D6 if a is None else a;b=D7 if b is None else b;P=(b-a)/3 if lab else b-a;j=min(int((t-a)/P),2);u=(t-a)/P-j;be=(.5,.8,.95)[j] if lab else .95
    for sgn,seen in((0,0),(1,1)):
        D=11.;cam=Cam((0,1.6,D),(0,0,0),30)
        # time such that the ball's (apparent) position sweeps the panel
        xw=-1.75+3.5*u
        if seen: # apparent centre: light from centre left at t-r  -> x=be*(t-r)
            r=np.sqrt(xw**2+1.6**2+D**2);tt=xw/be+r
        else: tt=xw/be
        x0=480+960*sgn;sh=(x0-960)/cam.f*D;c=Cam(cam.pos,(0,0,0),30);c.pos=cam.pos.copy()
        # floor grid (at rest with the viewer)
        S=(0 if sgn==0 else 960,0,959,1080)
        # shift principal point by offsetting the ray frame: use a panel-local fbo viewport instead
        fb.use();ctx.viewport=(S[0]-480,0,1920,1080);fb.viewport=ctx.viewport;fb.scissor=S;add()
        for z in np.arange(-3,3.1,1.): line(c(np.stack([np.linspace(-6,6,9),np.full(9,-1.5),np.full(9,z)],-1))[0],np.array([.05,.09,.16])*.8,1.1)
        for x in np.arange(-6,6.1,1.): line(c(np.stack([np.full(9,x),np.full(9,-1.5),np.linspace(-3,3,9)],-1))[0],np.array([.05,.09,.16])*.8,1.1)
        g=ss(0,.08,u)*(1-ss(.92,1,u))
        ball(fb,et=ET,be=be,seen=float(seen),t=float(tt),g=float(1.15*g),tx=0.,grid=1.,c0=(0,0,0),tint=AMB,yaw=0.,**cu(c))
        fb.scissor=None;ctx.viewport=(0,0,W,H);fb.viewport=(0,0,W,H)
    line(np.array([[960,150],[960,930]]),np.array([.12,.15,.2]),1.2)
    text('Measured',480,140,44,'im',(1,1,1),1,'m');text('Seen',1440,140,44,'im',(1,1,1),1,'m')
    if lab:
        text(f'{be*100:.0f}% of light speed',960,985,36,'im',(1,1,1),ss(0,.08,u)*(1-ss(.92,1,u)),'m');text('Orange: front half. Blue: back half.',960,1040,26,'i',tG,win(t,a+.4,q('d6',2)-.2,.4,.4),'m')
        text('R. Penrose, J. Terrell, 1959',960,1040,26,'im',(1,1,1),win(t,q('d6',2),q('d6',3)-.1),'m');text('TU Wien and University of Vienna, 2025',960,1040,26,'im',(1,1,1),win(t,q('d6',3),b-.2),'m')
        return min(ss(a,a+.4,t),1-ss(b-.35,b,t))
def dotview(t):
    s=q('d7',1);h=q('d7',2)+2.55;cam=Cam((0,0,1),(0,0,0),34);b=ss(s+.1,s+.7,t);r=8+9*ss(s,h,t);core_dot(1-.75*b);dots([[960,540]],r,[np.array([1.,.33,.04])*2.2*b],3,b);dots([[960,540]],r*4,[np.array([1.,.33,.04])*.5*b])
    text('Imagined eyes: a real proton is far too small for visible light to show',960,1036,22,'i',tG,win(t,D7+.4,h),'m')
    if t>h-.02:
        d=max(1.0,60*np.exp(-(t-h)*9));c=Cam((0,0,d),(0,0,0),34);proton(c,1.,T=t,g=1.3,haze=.3,qk=.5)
    fl=np.exp(-((t-h-.35)/.16)**2)*1.;blob(960,540,900,700,np.array([1.,.5,.15])*fl)
    return min(ss(D7,D7+.4,t),1-ss(h+.5,h+.95,t))
# ------------------------------------------------------------ E inside
def inside(t):
    s=q('e1',2);k=np.exp(np.log(.09)*ss(s+.2,s+1.7,t));f0=q0('e2')+1.0
    fz=lambda x:x if x<f0 else f0+1.15*(1-np.exp(-(x-f0)/1.15))
    yaw=.35+.75*ss(s-.6,s+2,t)+.015*(t-E1);d=4.3;cam=Cam((d*np.sin(yaw),.55,d*np.cos(yaw)),(0,0,0),38)
    hz=.16+.34*ss(q('e1',3),q('e1',3)+1,t);proton(cam,k,kh=max(k,.62),T=fz(t)*1.5,g=1.05,haze=hz,qk=1.)
    fr=ss(q('e2',1),q('e2',1)+.5,t);
    a=win(t,q('e1',1)+.3,s-.2);text('3 main quarks, bound by gluons',960,990,34,'im',(1,1,1),a,'m')
    text('slow gluons: a soft haze',960,990,34,'im',(1,1,1),win(t,q('e1',3)+.2,q0('e2')-.2),'m')
    text('one frozen snapshot',960,990,34,'im',(1,1,1),win(t,q('e2',2),E3-.2),'m')
    text("Artist's view, shape and freezing from theory",60,1036,22,'i',tG,win(t,E1+.6,E3-.2)*.9)
    return min(ss(E1,E1+.5,t),1-ss(E3-.4,E3,t))
_r=np.random.default_rng(12);BN=2600;b1=_r.standard_normal((BN,3))*[.62,.10,.10];b2=_r.standard_normal((BN,3))*[.62,.10,.10]
def bunches(t):
    a=q('e4');cam=Cam((0,1.0,5.2),(0,0,0),36)
    # crossings: slow passes, then faster and faster
    t0=q('e3',2)+1.9;ph=(t-t0)*.52
    if t>a-.2: ph=(a-.2-t0)*.52+ (np.exp((t-a+.2)*1.25)-1)*.55
    n=np.floor(ph/2.+.5) if ph>-.6 else 0;x=(ph-2*n)*2.6 if ph>-.6 else -1.56+(ph+.6)*.12
    f=ss(E3+.1,E3+.8,t)*(1-ss(1.75,2.55,abs(x)))
    if t<q('e3',2)-.1: only=0
    else: only=ss(q('e3',2)-.1,q('e3',2)+.6,t)
    for B,s,c,gn in((b1,1,(.10,.42,1.),1.),(b2,-1,(1.,.36,.06),only)):
        P=B+[s*x,0,0];xy,z=cam(P);dots(xy,3.1*5/z,np.array(c)*(.34*f*gn)*np.ones((BN,1)))
    P,_=cam(b1[7:8]*[.4,.4,1]+[x,0,0]);dots(P,13,[np.array([1.5,2.2,2.6])*f]);
    if t<a: text('you',P[0,0],P[0,1]-40+20*0,26,'im',(1,1,1),f,'m')
    near=np.exp(-(x/.5)**2);r=np.random.default_rng(int(n)*7+int(t*30)//4+5);m=6
    if only>.5: 
        pp=r.standard_normal((m,3))*[.35,.07,.07];xy,_=cam(pp);dots(xy,17,np.array([1.8,1.5,1.])*near*1.3*np.ones((m,1)))
    text('more than 100 billion protons in each bunch',960,900,34,'im',(1,1,1),win(t,q('e3',1)+.6,q('e3',3)-.1),'m');text('about 60 collisions per crossing',960,900,34,'im',(1,1,1),win(t,q('e3',3)+.6,a-.1),'m')
    if t>a: text(f'{int(2.7e9*min(ss(a,a+2.4,t)**3,1)):,} crossings',960,900,44,'im',(1,1,1),win(t,a,q("e4",1)),'m')
    text('Not to scale: a real bunch is thinner than a hair, and thousands of times longer than it is wide',960,1036,22,'i',tG,win(t,E3+.6,a+1),'m')
    e=q('e4',1);return min(ss(E3,E3+.5,t),1-ss(e-.45,e-.05,t))
# ------------------------------------------------------------ F collision
HIT=q('f1')+1.75;MEET=HIT
RY=np.array([[0,0,1],[0,1,0],[-1,0,0]],float)
def approach(t):
    a=q('e4',1);x=1.9*max(MEET+.12-t,0)/(MEET+.12-a);x=x**1.15 if x>0 else 0;an=.55-.25*ss(a,MEET,t);d=5.4-2.4*ss(a+1,MEET,t);cam=Cam((d*np.sin(an),.7,d*np.cos(an)),(0,0,0),38)
    proton(cam,.075,.5,T=3.,g=.8,haze=.16,qk=.55,tint=BLU,pos=(-x,0,0),rot=RY,sd=.37);proton(cam,.075,.5,T=5.,g=.8,haze=.16,qk=.55,tint=AMB,pos=(x,0,0),rot=RY,sd=.11)
    b=ss(q('f1')-.3,q('f1')+.4,t);p,_=cam(np.array([[-x-.0,.16,.2],[x,.16,.2]]));k=1+.4*np.sin(t*9)
    for i,c in((0,(.5,1.5,2.6)),(1,(2.6,1.2,.3))): dots(p[i:i+1],38*k**.3,[np.array(c)*b]);dots(p[i:i+1],9,[np.array([3,3,3.])*b])
    text('you',*(cam(np.array([-x,1.12,0]))[0]),30,'im',tB,ss(a+.3,a+.8,t)*(1-b),'m')
    e=ss(MEET-.12,MEET+.02,t);blob(p[0,0]*.5+p[1,0]*.5,p[0,1],60+500*e,50+420*e,np.array([3,2.8,2.6])*e**2)
    return ss(a-.05,a+.5,t)
def tracks(ev,ptmin=.2,rmax=1.12,B=2.):
    out=[]
    for pid,ch,px,py,pz,E in ev:
        pt=np.hypot(px,py);mu=abs(pid)==13 and pt>4
        if pt<ptmin or abs(ch)<.5: continue
        R=pt/(.3*B);n=70;rm=6.5 if mu else rmax;s=np.linspace(0,1,n);smax=2*R*np.arcsin(min(rm/(2*R),1.));smax=min(smax,np.pi*R)
        zm=3.2 if not mu else 9
        if abs(pz)/pt*smax>zm: smax=zm*pt/abs(pz)
        p0=np.arctan2(py,px);w=-ch*s*smax/R;x=-ch*R*(np.sin(p0+w)-np.sin(p0));y=ch*R*(np.cos(p0+w)-np.cos(p0));out.append((np.stack([pz/pt*s*smax,y,x],-1),s*smax*np.hypot(1,pz/pt),pt,mu))
    return out
TH=tracks(EV['hard']);TG=tracks(EV['higgs'])
def det(cam,g):
    th=np.linspace(0,2*np.pi,97)
    for r,zl,c in((.3,1.4,.5),(.6,2.2,.7),(1.12,2.8,1.),(2.1,3.4,.7)):
        for z in np.linspace(-zl,zl,7): 
            xy,zz=cam(np.stack([np.full(97,z),r*np.cos(th),r*np.sin(th)],-1));line(xy,np.array([.035,.075,.14])*c*g*(zz>.4)[:,None],1.)
        for a in th[:-1:8]:
            xy,zz=cam(np.stack([np.linspace(-zl,zl,20),np.full(20,r*np.cos(a)),np.full(20,r*np.sin(a))],-1));line(xy,np.array([.035,.075,.14])*.7*c*g*(zz>.4)[:,None],1.)
def spray(t,t0,TR,higgs=False,fade=1.,dim=1.):
    an=.62+.05*(t-t0);d=4.6;cam=Cam((d*np.sin(an),1.1,d*np.cos(an)),(0,0,0),46);det(cam,ss(t0,t0+1.5,t)*fade);R=.05+2.4*max(t-t0,0)*(1+1.*max(t-t0,0))
    for P,s,pt,mu in TR:
        xy,z=cam(P);h=(s<R)*1.;tip=np.exp(-((s-R)/.22)**2);k=np.clip(np.log10(pt/.2)/1.8,0,1);c=(1-k)*np.array([1.,.40,.10])+k*np.array([1.,.85,.6])
        if higgs and mu: c=np.array([.25,1.6,.6])*2.2;w=3.6
        else: c=c*(.34+.5*k)*(.55 if higgs else 1.);w=1.1+1.1*k
        line(xy,(h*(1+2.5*tip)*(z>.3))[:,None]*c*fade*dim,w)
    p,_=cam(np.zeros((1,3)));e=np.exp(-max(t-t0,0)*2.6);dots(p,60,[np.array([2.4,2.2,2.])*fade*(.4+e)]);blob(*p[0],180+700*e,150+600*e,np.array([2.4,2.1,1.7])*e*fade)
def burst(t):
    spray(t,MEET,TH);text('Simulated 13.6 TeV collision (Pythia 8)',60,1036,22,'i',tG,win(t,F2+1.2,F3-.1));return 1-ss(F3-.35,F3,t)
def higgs(t):
    spray(t,F3+.05,TG,True,1-.0*ss(F4,F4+1,t),1-.75*ss(F4,F4+1.5,t));text('A Higgs boson, seen by the four muons it became',960,990,32,'im',(.6,1,.75),win(t,F3+1.6,F4-.1),'m')
    text('Simulated 13.6 TeV collision (Pythia 8)',60,1036,22,'i',tG,win(t,F3+.6,F4-.1));return min(ss(F3,F3+.25,t),1-ss(G1-.8,G1,t))
# ------------------------------------------------------------ G recap
def recap(t):
    g2=q('g2');g2b=q('g2',1);g3=q('g3');g3b=q('g3',1);E=q('g3',1,1)
    if t<g2b-.25:
        an=.2+.06*(t-G1);cam=Cam((4.3*np.sin(an),1.75,4.3*np.cos(an)),(0,.93,0),34);person(cam,1.25,t*2.6);add();hoopring(cam,.585,1.0,t);text('5 seconds',960,1010,40,'im',tB,ss(g2+1.4,g2+1.9,t),'m');return min(ss(G1,G1+.6,t),1-ss(g2b-.6,g2b-.25,t))
    if t<g3-.2: core_dot(1.);return min(ss(g2b-.25,g2b+.1,t),1-ss(g3-.5,g3-.2,t))
    if t<g3b-.2: flyby(t,g3-.2,g3b+.0,False);return min(ss(g3-.2,g3+.1,t),1-ss(g3b-.45,g3b-.2,t))
    m=1-.86*ss(E+.5,E+1.6,t);spray(t,g3b+.5,TH,False,m) if t>g3b+.4 else approach(MEET-(g3b+.4-t)*.9)
    a=win(t,E+1.1,DUR-1.4,.9,.8);text('What If You Were',960,500,60,'c',(1,.97,.92),a,'m');text('a Proton in a Collider?',960,592,88,'cb',(1,.97,.92),a,'m')
    return min(ss(g3b-.2,g3b+.05,t),1-ss(DUR-1.6,DUR-.2,t))
SC=[(0,hook),(B0,home),(B2,race),(B4,hoop),(C0,look),(D0+.0,emerge),(D2,measure),(D3,flatearth),(D4,delay),(D6,flyby),(D7,dotview),(E1,inside),(E3,bunches),(q('e4',1)-.05,approach),(MEET,burst),(F3,higgs),(G1,recap)]
def frame(t):
    fb.use();fb.clear(0,0,0,0);add();f=[s for a,s in SC if t>=a][-1];QT.clear();v=f(t);v=float(np.clip(v,0,1));finish(int(t*30),1.,v)
    for i,x in enumerate(QT): QT[i]=x[:6]+(x[6]*v,)+x[7:]
    flush()
