from lib import *
import ctypes as ct_
_L=None
def ring(cam,tgt,fov,focus,ap,spp,seed,k=1.):
    global _L
    F=ct_.c_float;fp=lambda a:np.asarray(a,'f4').ctypes.data_as(ct_.POINTER(F))
    if _L is None:
        _L=ct_.CDLL('./ring.so');_L.init.argtypes=[ct_.c_int,ct_.c_long];_L.ring.argtypes=[ct_.POINTER(F),ct_.c_int,ct_.c_int,ct_.POINTER(F),ct_.POINTER(F),F,F,F,F,ct_.c_int,F,ct_.POINTER(F),ct_.POINTER(F),ct_.c_int,ct_.c_int];_L.init(400,8000000)
    o=np.zeros((H,W,3),'f4');_L.ring(o.ctypes.data_as(ct_.POINTER(F)),W,H,fp(cam),fp(tgt),fov,focus,ap,1.,1,0.,fp((1,.6,.2)),fp((0,0,0)),spp,seed)
    a=np.concatenate([o[::-1]*k,np.ones((H,W,1),'f4')],2).astype('f2');hdr.write(a.tobytes());fb.use();add()
wh=(.95,.96,.98)
# ------------------------------------------------------------------ levels of light in the tiles
tBB=q('b3',1)+1.0;tC2=q('c2')+2.0;tC5=q('c5')+.1;tE3=q('e3')+.3;tI=q('i1')+.05
SLOWZ={'Sr':q('e3')+1.15,'Ba':q('e3')+2.0,'Pb':q('e3')+3.2}
def levels(t):
    lv=np.zeros((119,6));z=np.arange(119)
    k=np.zeros((119,6))
    k[1,BB]=sm(tBB,tBB+.9,t);k[2,BB]=sm(tBB+.9,tBB+1.7,t);k[3,BB]=sm(tBB+3.0,tBB+3.9,t)
    k[2,MS]=k[2,AG]=sm(tC5,tC5+1,t)
    if t>tC5-.1:
        d=np.where(z<=30,tC5+(z-3)*.085,tC5+2.6+(z-30)*.03);u=np.clip((t-d)/.7,0,1);u=u*u*(3-2*u);k[3:33,MS]=u[3:33];k[3:,WD]=u[3:];k[3:31,AG]=u[3:31];k[3:6,CR]=u[3:6]
    if t>tE3-.1:
        for i in range(31,119):
            s=SY[i-1];d=SLOWZ.get(s,tE3+.4+(i-31)*.055);k[i,AG]=sm(d,d+.8,t)
            if i>32:k[i,MS]=k[i,AG]
    if t>tI-.1:
        c=np.array([0]+[pos(i)[0] for i in range(1,119)]);d=tI+c*.06;u=np.clip((t-d)/.9,0,1);k[:,FA]=u*u*(3-2*u)
    return FR*k
TC=lambda p,g,f=35:Cam(p,g,f)
# ================================================================= shots
def s_open(t,f):
    te=q('b1')-.35;u=t/te;u2=u*u*(3-2*u)*.5+u*.5
    p=np.array([-9.,-20,6.2])*(1-u2)+np.array([-22,-37,19])*u2;g=np.array([-1,0,3.2])*(1-u2)+np.array([0,0,4.8])*u2
    d=np.linalg.norm(p-np.array([0,-9.5*(1-u2)-6*u2,2.4]));ring(p,g,33,d-1.,.30*(1-u2)+.2,8,f)
    ta=q('a2',1,1)+.35;text('Where Elements Come From',960,205,118,'cb',(1,.95,.86),win(t,ta,te-.1,.8,.5),'m',1)
    return dict(fade=sm(.2,1.7,t)*(1-sm(te-.45,te,t)),expo=1.,bk=.05)
def s_tab1(t,f):
    a=q('b1')-.35;h=tpos(1);o=tpos(8);au=tpos(79)
    t1,t2,t3=q('b2',2),q('b2',3),q('b2',4);t4=q('b3')-.25;e=q('c1')-.35
    P=kf(t,(a,(1.,2.6,13)),(q('b2')-.2,(6.5,4.2,17)),(t1-1.0,(3.4,8.0,8.5)),(t1+.2,h+(1.1,-.55,4.6)),(t2-.35,h+(1.3,-.5,4.4)),(t2+.4,o+(-1.0,-.45,4.6)),(t3-.35,o+(-1.1,-.4,4.4)),(t3+.55,au+(-1.1,-.35,4.6)),(t4,au+(-1.2,-.3,4.3)),(t4+1.6,(9.6,4.6,18.6)),(e,(9.2,4.9,17.2)))
    G=kf(t,(a,(8.,4.2,0)),(q('b2')-.2,(9,5.2,0)),(t1-1.0,(4,7.6,0)),(t1+.2,h+(.9,0,0)),(t2-.35,h+(.9,0,0)),(t2+.4,o+(-.9,0,0)),(t3-.35,o+(-.9,0,0)),(t3+.55,au+(-.9,0,0)),(t4,au+(-.9,0,0)),(t4+1.6,(9,5.0,0)),(e,(9,5.15,0)))
    amb=float(kf(t,(a,.0),(a+2,.7),(t1-.8,.7),(t1,.30),(t4,.30),(t4+1.3,.18)));sel={1:win(t,t1-.2,t2-.2,.3,.3),8:win(t,t2+.1,t3-.2,.3,.3),79:win(t,t3+.2,t4+.2,.3,.4)};sel={k:v for k,v in sel.items() if v>0}
    c=TC(P,G);table(c,levels(t),amb=amb,sel=sel,t=t)
    for z,n,s in((1,'1 proton','hydrogen'),(8,'8 protons','oxygen'),(79,'79 protons','gold')):
        k=sel.get(z,0)
        if k:
            xy,_=c(tpos(z));x,y,an=(xy[0]+c.f/4.6*.72,xy[1]-6,'l') if z==1 else (xy[0],xy[1]-c.f/4.6*.80-20,'m') if z==8 else (xy[0],xy[1]+c.f/4.6*.95,'m');[back(x,y+16,170,75,k*(z==79)) for _ in(0,1)];text(n,x,y,64,'im',wh,k,an);text(s,x,y+54,40,'i',(.80,.85,.93),k,an)
    cap('Lit in proportion to where today\'s atoms came from',win(t,tBB+1.8,e+.2))
    return dict(fade=sm(a,a+.6,t)*(1-sm(e-.4,e,t)))
SR=((1.,.20,.05),(2.0,.85,.30)) # red giant colours
def s_furn(t,f): # star, inside, star
    a=q('c1')-.35;b=q('c1',1)-.1;d=q('c1',2)-.15;e=q('c2')-.05
    if t<b:
        u=(t-a)/(b-a);sky(Cam((0,0,4),(0,0,0),35));r=300*np.exp(2.0*u**2.2);star(960+120*u,540,r,(.55,.10,.02),(1.2,.50,.17),t,gr=5,cor=.8,rot=t*.1);flash(.25*sm(b-.35,b,t));return dict(fade=sm(a,a+.4,t))
    if t<d:
        fog(t*2,.30,(.30,.05,.01),(1.1,.42,.10),1.2);u=(t-b)/(d-b);c=Cam((np.sin(u*.5)*3,1,15.5-1.5*u),(0,0,0),35)
        # carbon-12 meets helium-4 -> oxygen-16, repeated look: main pair + distant ones
        s=np.clip(u/.52,0,1);x=1-s**1.6;al=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])*.68
        S=np.array([-5.5,1.6,1.])*x;K=PK[:12]-PK[:12].mean(0);K2=PK[12:16]-PK[:12].mean(0);dr=-np.array([-5.5,1.6,1.])/5.8
        mg=sm(.50,.60,u);A1=K-S*.35+np.sin(t*5+np.arange(12)[:,None]*1.7)*.05;A2=(al+np.array([-3.0,.9,.5])+S*1.0)*(1-mg)+(PK[12:16]-PK[:16].mean(0))*mg
        pm=np.r_[np.arange(12)%2,[1,1,0,0]].astype(float)[:,None];C=cP*pm+cNn*(1-pm);fl=np.exp(-max(u-.54,0)*9)*sm(.50,.55,u);balls(c,np.concatenate([A1,A2]),1.,C,emit=.10+fl*1.2)
        halo(c,[(0,0,0)],7+5*fl,np.array([1.,.7,.35])*fl*1.6)
        r=np.random.default_rng(4)
        y1,_=c(A1.mean(0)-np.array([0,3.4,0]));y2,_=c(A2.mean(0)-np.array([0,2.4,0]));kl=win(t,b+.15,b+(d-b)*.50,.25,.2);text('carbon',y1[0],y1[1],36,'im',wh,kl,'m');text('helium',y2[0],y2[1],36,'im',wh,kl,'m');text('oxygen',960,925,42,'im',wh,win(t,b+(d-b)*.58,d+.1,.25,.2),'m')
        return dict(fade=sm(b,b+.25,t)*(1-sm(d-.2,d,t)))
    u=(t-d)/(e-d);sky(Cam((0,0,4),(0,0,0),35));r=330*(1-.10*u**3);star(960,540,r,(.55,.10,.02),(1.2,.50,.17),t,gr=5,cor=.8+.6*u,rot=t*.1);flash(1.2*sm(e-.12,e,t))
    return dict(fade=sm(d,d+.3,t))
def s_sn(t,f): # giant star explodes
    a=q('c2')-.05;e=q('c3')-.1;x=t-a;R=.12+1.05*(1-np.exp(-x*.75));c=Cam((np.sin(x*.12)*4,.2,4.1*np.cos(x*.12)),(0,0,0),35);sky(c)
    h=np.exp(-x*1.1);nebula(c,R,.10+.10*R,(.10*(1+3*h),.17*(1+3*h),.52*(1+2*h)),(.8*(1+h),.11*(1+4*h),.02*(1+5*h)),(.7,.85,1.),.7*h+.03,.62,3.4,1.5+3*h,seed=1.7,tw=.0,op=.8,hollow=.22)
    flash(1.6*np.exp(-x*5.5));text('a giant star explodes',960,955,38,'im',wh,win(t,a+.6,e-.1),'m');cap('Oxygen, and much more, flies out into space',win(t,q('c2',0)+1.9,e-.1))
    return dict(fade=1-sm(e-.35,e,t))
def s_pn(t,f): # sun-like star, gentle end
    a=q('c3')-.1;e=q('c4')-.1;x=t-a;u=x/(e-a);c=Cam((1.2,1.0+.2*u,4.4-.3*u),(0,0,0),35);sky(c)
    k=sm(.5,1.6,x);R=.18+.78*sm(.2,3.9,x);nebula(c,R,.13+.05*u,(.015,.22,.24),(.50,.07,.035),(0,0,0),0,.30,1.7,1.35*k,(1.,.72,1.),seed=4.2,op=.3,hollow=.30);nebula(c,R*1.25,.20,(.03,.40,.20),(.05,.10,.22),(0,0,0),0,.4,2.4,.40*k,(1.,.8,1.),seed=6.1,op=.2)
    s=1-sm(.3,2.4,x);star(960,540,8+150*s,(.75*(s)+.5*(1-s),.22*s+.75*(1-s),.04*s+1.3*(1-s)),(1.4,.75*s+1.3*(1-s),.3*s+1.8*(1-s)),t,gr=5,cor=.7)
    text('a small or medium star dies gently',960,955,38,'im',wh,win(t,a+.5,e-.1),'m');cap('Half of all carbon and most nitrogen come from stars up to about eight times the Sun\'s mass',win(t,q('c3')+1.9,e-.1))
    return dict(fade=sm(a,a+.35,t)*(1-sm(e-.35,e,t)))
def s_wd(t,f): # white dwarf blast
    a=q('c4')-.1;e=q('c5')-.15;b=q('c4')+2.05;x=t-b;c=Cam((0,.9,5.0),(0,0,0),35);sky(c)
    cw=np.array([.75,0,0.]);xy,_=c(cw);cx,_=c(np.array([-1.05,0,0]))
    if t<b+.12:
        # stream + disc
        n=2600;r=np.random.default_rng(5);ph=(r.uniform(0,1,n)+t*.28)%1;w=r.normal(size=(n,3))*.022
        s=ph**1.3;ang=6.5*s**2.2;rad=1.15*(1-s)+.16;st=np.stack([.75-rad*np.cos(ang*.9),0*s,rad*np.sin(ang*.9)*.7],1)+w*(1+1.4*(1-s))[:,None];q_,z=c(st);h=(s**2)[:,None];dots(q_,4.5,(np.array([1.,.35,.10])*(1-h)+np.array([.7,.85,1.2])*h)*.13)
        n=4000;rr=.10+.26*r.uniform(0,1,n)**.7;th=r.uniform(0,6.28,n)+t*.55/rr**1.5*.12;q_,z=c(np.stack([.75+rr*np.cos(th),r.normal(size=n)*.006,rr*np.sin(th)],1));dots(q_,3.6,np.array([.75,.75,.95])*(.10/rr*.16)[:,None])
        star(cx[0],cx[1],235,(.62,.16,.03),(1.25,.58,.2),t,gr=5,cor=.6);star(xy[0],xy[1],15,(.75,.9,1.4),(1.6,1.7,2.),t,gr=3,cor=1.3)
        text('white dwarf',xy[0],xy[1]-110,32,'im',wh,win(t,a+.5,b-.1),'m')
    else:
        R=.1+1.5*(1-np.exp(-x*.9));h=np.exp(-x*1.3);star(cx[0]-60*x,cx[1],235,(.62,.16,.03),(1.25,.58,.2),t,gr=5,cor=.6+h)
        nebula(c,R,.22*R+.05,(.13+h,.17+h,.28+h),(.26+h,.13+h,.10+h),(1.,1.,1.),1.2*h,.55,3.8,1.6+3*h,off=tuple(cw),seed=8.3,op=.7,hollow=.35)
    if x>0:flash(1.7*np.exp(-x*5.5))
    cap('About 60% of all iron (a model estimate). Exploding giants make most of the rest.',win(t,b+.7,e-.1));return dict(fade=sm(a,a+.35,t)*(1-sm(e-.35,e,t)))
def s_tab2(t,f):
    a=q('c5')-.15;e=q('d1')-.3;P=kf(t,(a,(6.5,4.6,15.5)),(q('c5',1),(9,4.7,17.6)),(e,(8.4,5.2,12.6)));G=kf(t,(a,(8,6.4,0)),(q('c5',1),(9,5.05,0)),(e,(8.2,6.0,0)));c=TC(P,G);fk=win(t,q('c5',1)+.6,e+.3)
    table(c,levels(t),amb=.18,sel={26:fk*.9},t=t);return dict(fade=sm(a,a+.4,t)*(1-sm(e-.35,e,t)))
# ---- nuclei
FE=protonmask(60,26,3)
def femask():
    o=np.zeros(60,bool);r=np.random.default_rng(3);i=r.permutation(56)[:26];o[i]=1;return o
FE=femask()
_tr={}
def bounce(): # proton driven back by the electric push: real inverse-square motion, integrated
    if 'b' in _tr:return _tr['b']
    dt=1/240;p=np.array([15.,.45]);v=np.array([-9.5,0.]);K=9.5**2/2*8.4*.97;P=[]
    for i in range(240*6):
        r=np.linalg.norm(p);v=v+K*p/r**3*dt;p=p+v*dt;P.append(p.copy())
    P=np.array(P);k=np.argmin(np.linalg.norm(P,axis=1));_tr['b']=(P,k/240,np.linalg.norm(P[k]));return _tr['b']
def s_wall(t,f):
    a=q('d1')-.3;e=q('d3')-.2;t3=q('d1',3)-.1;hot=(1-.92*sm(q('d1',4)-1.2,q('d1',4,1)+.5,t));fog(t*.8,.20*hot+.012,(.22,.04,.01),(.9,.32,.08),1.);u=(t-a)/(e-a);c=Cam((np.sin(u*.6-.3)*5,1.5,30-2*u),(0,0,0),35)
    ex=[];th=q('d1',2)+3.35;B,tk,_=bounce();j=int((t-th+tk)*240)
    if 0<=j<len(B):ex.append(np.r_[B[j],3.*0])
    th2=q('d1',1)+1.0;P2=[]
    # a second proton from the left, earlier
    j=int((t-th2+tk)*240)
    if 0<=j<len(B):ex.append(np.array([-B[j][0],-B[j][1]*1.6,0.]))
    pw=sum(np.exp(-abs(t-x)*3.) for x in(th,th2));pm=FE[:56].astype(float)
    nucleus(c,56,pm,t=t,extra=(np.array(ex),np.array([cP]*len(ex))) if ex else None,glow=pm*pw*.45);k=win(t,a+.4,q('d2')-.2)
    back(960,170,150,50,k*.6);text('iron',960,140,46,'im',wh,k,'m');text('26 protons',960,194,34,'i',tPr,k,'m')
    for x in ex:
        xy,_=c(x);text('proton',xy[0],xy[1]-78,28,'i',tPr,k,'m')
    k=win(t,q('d2'),e+.1);text('26',760,175,96,'im',tPr,k,'m');text('79 ?',1180,175,96,'im',(1,.80,.42),k*sm(q('d2')+1.5,q('d2')+2.,t),'m')
    if k>.01:arrow((840,142),(210*sm(q('d2')+.4,q('d2')+1.6,t),0),np.array([.9,.9,.9])*k*.6,2.5,20)
    cap('Orange: protons. Blue: neutrons. Simplified: real nuclei are not hard balls.',win(t,a+.8,t3));return dict(fade=sm(a,a+.4,t)*(1-sm(e-.35,e,t)))
def glide(p0,p1,t,ta,d): # constant speed: nothing pushes
    u=np.clip((t-ta+d)/d,0,1);return p0+(p1-p0)*u
def s_trick(t,f):
    a=q('d3')-.2;e=q('d5',2)-.15;tin=[q('d3',3)+.65,q('d4')+.9,q('d4')+2.3];tf=q('d4',1)+1.05;fog(t*.6,.05,(.02,.04,.10),(.10,.16,.34),1.);u=(t-a)/(e-a);c=Cam((np.sin(u*.7-.2)*6,1.2,28-3.5*u),(0,0,0),35)
    rot=t*.25;R=np.array([[np.cos(rot),0,np.sin(rot)],[0,1,0],[-np.sin(rot),0,np.cos(rot)]]);A=56+sum(t>=x for x in tin);pm=FE[:A].astype(float);iF=57 # which neutron turns
    if A>iF:pm[iF]=sm(tf-.12,tf+.12,t)
    gl=np.zeros(A);
    for i,x in enumerate(tin):
        if t>=x:gl[56+i]=np.exp(-(t-x)*3)*.9;gl+=.25*np.exp(-(t-x)*4)
    if t>tf-1.4 and A>iF:gl[iF]+=(.5+.5*np.sin(t*26))*.5*sm(tf-1.4,tf-.1,t)*(t<tf)+1.6*np.exp(-max(t-tf,0)*2.6)*(t>=tf)
    ex=[];D=[(-16,2.,3),(15,-5,5),(-11,-9,6)];du=[4.2,3.,3.]
    for x,d,w in zip(tin,D,du):
        i=56+tin.index(x);p1=PK[i]@R.T
        if x-w<t<x:ex.append(glide(p1+np.array(d,float),p1,t,x,w))
    P=nucleus(c,A,pm,t=t,extra=(np.array(ex),np.array([cNn]*len(ex))) if ex else None,glow=gl)
    if ex:
        xy,_=c(ex[0]);text('neutron',xy[0],xy[1]-80,30,'i',tNe,win(t,q('d3',1)-.1,tin[0]+.1),'m')
    if t>=tf and t<tf+1.2: # electron leaves
        s=np.linspace(max(0,(t-tf)*1.4-.5),(t-tf)*1.4,20)*22;Q=P[iF]+np.array([.55,.75,.35])*s[:,None];xy,_=c(Q);w=np.linspace(0,1,20)*(1-(t-tf)/1.2);line(xy,np.array([.9,1.5,2.0])*w[:,None],2.);dots(xy[-1:],20,np.array([1.,1.6,2.])*w[-1]);text('electron',xy[-1][0]+20,xy[-1][1]-20,26,'i',(.75,.9,1),w[-1],'l')
    k=win(t,a+.4,e+.1);z=sm(tf-.05,tf+.15,t);co=sm(q('d5',1)-.1,q('d5',1)+.3,t) if 0 else z
    text('iron',960,150,46,'im',wh,k*(1-co),'m');text('cobalt',960,150,46,'im',wh,k*co,'m');text('26 protons',960,206,34,'i',tPr,k*(1-z),'m');text('27 protons',960,206,34,'i',tPr,k*z,'m')
    cap('For this nucleus, the change takes weeks. Here it is sped up.',win(t,tf+.5,e));return dict(fade=sm(a,a+.4,t)*(1-sm(e-.3,e,t)))
def s_climb(t,f):
    a=q('d5',2)-.15;e=q('e1')-.3;u=np.clip((t-a-.5)/(e-a-1.0),0,1);z=27+u*11.0;sel={i:float(np.clip(1-abs(z-i)*.8,0,1)) for i in range(26,40)};sel={k:v for k,v in sel.items() if v>0}
    x=np.interp(z,[27,36,37,38,40],[9,14,9.5,6,5]);y=np.interp(z,[27,36,37.5,40],[6.6,6.4,5.8,5.7]);c=TC((x*.35+9*.65,y-1.2,10.5),(x*.4+9*.6,y,0));lv=levels(t);table(c,lv,amb=.3,sel=sel,t=t);cap('Fed with neutrons, a nucleus climbs one proton at a time',win(t,a+.5,e));return dict(fade=sm(a,a+.35,t)*(1-sm(e-.35,e,t)))
def s_slow(t,f):
    a=q('e1')-.3;b=q('e1',1)+2.0;e=q('e2')-.15;c0=Cam((0,0,4),(0,0,0),35)
    if t<b:
        u=(t-a)/(b-a);sky(c0);r=360*np.exp(1.3*sm(.45,1,u)**2*1.3);star(960,540+40*u,r,(.50,.06,.012),(1.0,.30,.08),t*.6,gr=3.2,cor=.9,rot=t*.05);star(1700,820,3.2,(1,.8,.4),(1.4,1.2,.8),0,win(t,a+.3,a+3.,.4,.4),cor=.3)
        text('the Sun, to scale',1700,868,27,'i',(1,.93,.8),win(t,a+.4,a+3.,.4,.4)*.9,'m');return dict(fade=sm(a,a+.4,t)*(1-sm(b-.3,b,t)))
    fog(t*.5,.16,(.20,.03,.01),(.62,.16,.05),1.);u=(t-b)/(e-b);c=Cam((4*np.sin(u*.5),1.5,30-2*u),(0,0,0),35)
    t1=q('e1',1)+4.0;t2=q('e1',1)+7.6;rot=t*.25;R=np.array([[np.cos(rot),0,np.sin(rot)],[0,1,0],[-np.sin(rot),0,np.cos(rot)]]);A=86+(t>=t1)+(t>=t2);pm=protonmask(88,38,6);pm=pm.astype(float);n_=np.where(pm[:86]==0)[0] # strontium-86, 87, 88: all stable, so nothing decays while it waits
    d=int(pm[86:].sum());pm[86:]=0;pm[n_[:d]]=1;ex=[]
    for i,(x,v) in enumerate(((t1,(-15,3,4)),(t2,(14,-4,5)))):
        p1=PK[86+i]@R.T
        if x-2.<t<x:ex.append(glide(p1+np.array(v,float),p1,t,x,2.))
    g=np.zeros(A)
    for x in(t1,t2):
        if t>=x:g+=.3*np.exp(-(t-x)*3)
    nucleus(c,A,pm[:A],t=t,extra=(np.array(ex),np.array([cNn]*len(ex))) if ex else None,glow=g,scale=.9)
    k=win(t,t1+.15,e);y=int(np.interp(t,[t1+.1,t2],[0,160]));text(f'{y} years',960,190,60,'im',wh,k,'m');text('waiting for the next neutron',960,240,30,'i',(1,.86,.76),k,'m');cap('An example: the wait ranges from years to centuries or more',win(t,t1+.4,e))
    return dict(fade=sm(b,b+.3,t)*(1-sm(e-.3,e,t)))
def wl(l): # rough colour of light, 390-450 nm
    x=np.clip((l-395)/55,0,1);return np.array([.17*(1-x)+.04*x,.01+.09*x,.60+.25*x])
def s_tc(t,f):
    a=q('e2')-.15;e=q('e3')-.2;u=(t-a)/(e-a);sky(Cam((.4*u,0,4),(.4*u,0,0),35));k=sm(q('e2',1),q('e2',1)+1.2,t);star(960,430-60*k,300-70*k,(.50,.06,.012),(1.0,.30,.08),t*.6,gr=3.2,cor=.9,rot=t*.05)
    if k>0:
        x0,x1,y0,y1=300,1620,740,870;n=661;X=np.linspace(x0,x1,n);l=np.linspace(400,432,n);I=np.ones(n);tc=sm(q('e2',1)+1.9,q('e2',1)+3.0,t)
        for w in(403.1,423.8,426.2,429.7):I*=1-.93*tc*np.exp(-((l-w)/.14)**2)
        col=np.array([wl(v) for v in l])*I[:,None]*k*1.0;fill(np.stack([X,0*X+y0],1),np.stack([X,0*X+y1],1),col,1.)
        for w in(403.1,423.8,426.2,429.7):
            x=x0+(w-400)/32*(x1-x0);line([(x,y1+8),(x,y1+22)],np.array([.6,.62,.7])*tc,1.2);text(f'{w:.1f}',x,y1+50,24,'i',(.75,.8,.9),tc,'m')
        text('technetium takes these colors out of the starlight',960,712,32,'i',wh,tc*(1-sm(e-.4,e,t)),'m')
        cap('Wavelength in nanometers. Only the technetium lines are drawn; real spectra have many more.  Paul Merrill, 1952',tc)
    return dict(fade=sm(a,a+.4,t)*(1-sm(e-.35,e,t)))
def s_tab3(t,f):
    a=q('e3')-.2;e=q('f1')-.3;au=tpos(79);t1=q('e3',1);P=kf(t,(a,(6,4.2,15)),(t1-.4,(9.,4.5,16.4)),(t1+1.2,au+(-1.0,-.3,4.8)),(e,au+(-1.0,-.25,4.2)));G=kf(t,(a,(8,4.6,0)),(t1-.4,(9,4.6,0)),(t1+1.2,au+(-.85,0,0)),(e,au+(-.85,0,0)));c=TC(P,G)
    sel={Z[s]:win(t,x-.1,x+1.3,.25,.6)*.8 for s,x in SLOWZ.items()};sel[79]=win(t,t1+.6,e+.3)*.6;sel={k:v for k,v in sel.items() if v>0};bri=np.full(119,1-.62*sm(t1+.2,t1+1.2,t));bri[79]=1.3;table(c,levels(t),amb=.2,sel=sel,t=t,bri=bri)
    xy,_=c(au);k=win(t,t1+1.0,e+.2);y=xy[1]+c.f/4.6*1.0;[back(xy[0],y+14,200,80,k) for _ in(0,1)];text('6%',xy[0],y,96,'im',(.45,.95,.70),k,'m');text('of gold: the slow way',xy[0],y+54,34,'i',(.80,.92,.86),k,'m');return dict(fade=sm(a,a+.4,t)*(1-sm(e-.35,e,t)))
# ---- the storm
FM=protonmask(197,79,21);ORD=np.where(FM)[0];_rr=np.random.default_rng(8);ORD=_rr.permutation(ORD);FLP=ORD[70:]  # nine that flip later
T0S=q('f1')+.6;T1S=q('f1',2)+1.4
CLK=list(np.linspace(q('f2',1)+.1,q('f2',1,1)+.1,5))+[q('f3',0)+.35,q('f3',1)+.35,q('f3',2)+.35,q('f3',4)+.55]
NM=['ytterbium','lutetium','hafnium','tantalum','tungsten','rhenium','osmium','iridium','platinum','gold']
def s_storm(t,f):
    a=q('f1')-.3;e=q('g1')-.25;st=sm(a,a+1.0,t)*(1-sm(q('f2')-.1,q('f2')+1.0,t));w=np.clip((t-T0S)/(T1S-T0S),0,1);A=int(round(80+117*w**1.15));Zp=int(round(34+36*w**1.0));isp=np.zeros(197,bool)
    # protons: first Zp of ORD that lie inside A, topped up
    S=[i for i in ORD[:70] if i<A];
    if len(S)<Zp:S+= [i for i in range(A) if i not in S and i not in FLP][:Zp-len(S)]
    isp[S[:Zp]]=1;pm=isp[:A].astype(float);gl=np.zeros(A);n=0
    for i,x in zip(FLP,CLK):
        if A==197:pm[i]=max(pm[i],sm(x-.08,x+.08,t));gl[i]+=1.8*np.exp(-max(t-x,0)*2.4)*(t>=x)+.35*win(t,x-.5,x,.4,.05);gl+=.18*np.exp(-max(t-x,0)*5)*(t>=x)
        n+=t>=x
    gd=sm(CLK[-1],CLK[-1]+1.2,t);fog(t*(1+st),.05+.10*st+.10*gd,(.02+.12*gd,.04+.05*gd,.10*(1-gd)+.01),(.10+.75*gd,.18+.24*gd,.42*(1-gd)+.05),1.)
    u=(t-a)/(e-a);D=float(kf(t,(a,36),(T1S,43),(q('f2',1),41),(CLK[-1]-.3,39),(e,37)));c=Cam((np.sin(u*1.1-.5)*9,3.2,D),(0,1.5,0),35)
    if st>.01: # streaming neutrons
        r=np.random.default_rng(2);m=420;v=r.normal(size=(m,3));v/=np.linalg.norm(v,axis=1,keepdims=True);b=np.cross(v,r.normal(size=(m,3)));b/=np.linalg.norm(b,axis=1,keepdims=True);b*=(7.5+16*r.uniform(0,1,m)**.7)[:,None];ph=(r.uniform(0,1,m)+t*r.uniform(.5,.9,m))%1;P=b+v*((ph-.5)*70)[:,None];kq=np.sin(np.pi*ph)**.6*st
        balls(c,P,.8,np.tile(cNn,(m,1)),a=kq*.8,emit=.15,near=17.)
        ex=[]
        for i in range(8): # incoming ones that stick
            ph=(t*2.2+i/8)%1;d=np.random.default_rng(int(t*2.2+i/8)*8+i).normal(size=3);d/=np.linalg.norm(d);ex.append(d*(5.6+16*(1-ph)))
        ex=np.array(ex);balls(c,ex,1.,np.tile(cNn,(8,1)),a=st*(w<1),emit=.4)
    if gd>0:gl=gl+gd*.10
    PM=pm;nucleus(c,A,PM,t=t,glow=gl,jig=.05+.10*st);
    if gd>0:halo(c,[(0,0,0)],13,np.array([1.,.55,.10])*gd*.35)
    k0=win(t,T0S-.4,q('f2')+.8);back(960,135,330,46,k0*.8);text(f'{Zp} protons',900,150,44,'im',tPr,k0,'r');text(f'{A-Zp} neutrons',1020,150,44,'im',tNe,k0,'l')
    k=win(t,q('f2')+1.,e);text(str(70+n),960,150,110,'im',(1,.80,.40) if n==9 else tPr,k,'m');text(NM[n],960,206,42,'im' if n==9 else 'i',(1,.86,.55) if n==9 else wh,k,'m')
    cap('A simplified path: many heavy nuclei are built, and each climbs until it is stable',win(t,q('f1')+1.,q('f2')+.6))
    cap('sped up: each change takes from under a second to minutes',win(t,q('f2',1)+.2,CLK[7]-.1,.4,.3));cap('platinum-197 becomes gold-197: half of them change every 20 hours',win(t,q('f3',3)-.1,e))
    return dict(fade=sm(a,a+.4,t)*(1-sm(e-.35,e,t)))
# ---- neutron stars
_c=np.random.default_rng(17)
def _city():
    n=26000;g=1.1;L=[]
    x=_c.normal(size=n)*13;z=_c.normal(size=n)*13;ax=_c.uniform(size=n)<.5;x=np.where(ax,np.round(x/.42)*.42,x);z=np.where(ax,z,np.round(z/.42)*.42);big=_c.uniform(size=n)<.30;x=np.where(big&ax,np.round(x/2.1)*2.1,x);z=np.where(big&~ax,np.round(z/2.1)*2.1,z)
    rv=abs(z-3*np.sin(x*.16)-4)<.9;k=~rv;c=np.array([1.,.62,.26])[None]*_c.uniform(.3,1.,(n,1));w=_c.uniform(size=n)<.15;c[w]=np.array([.8,.9,1.])*.8;return np.stack([x,0*x,z],1)[k],c[k]
CITY=_city()
def s_ns(t,f):
    a=q('g1')-.25;b=q('g1',2)-.2;e=q('g2')-.15
    if t<b:
        x=t-a;c=Cam((np.sin(x*.1)*3.6,.5,3.6-.42*x),(0,0,0),35);sky(c);nebula(c,1.15,.20,(.16,.26,.62),(.85,.16,.05),(.4,.6,1.),.10,.6,3.2,2.0,seed=1.7,op=.5,hollow=.2);xy,_=c(np.zeros(3));star(xy[0],xy[1],3.5+2*x,(.55,.8,1.5),(1.2,1.5,2.),t,gr=3,cor=1.5);text('neutron star',xy[0],xy[1]-70,34,'im',wh,win(t,q('g1',1)+.7,b),'m');return dict(fade=sm(a,a+.4,t)*(1-sm(b-.3,b,t)))
    u=(t-b)/(e-b);c=Cam((np.sin(u*.5-.3)*70,17+4*u,66-5*u),(0,9.0,0),35);sky(c,.7);P,C_=CITY;xy,z=c(P);tw=.8+.2*np.sin(t*3+np.arange(len(P)));dots(xy,np.clip(c.f*.10/z,1.3,5),C_*(np.exp(-(np.hypot(P[:,0],P[:,2])/24)**2)*tw*.55)[:,None])
    ce=np.array([0,13.5+.4*np.sin(t),0]);xy,z=c(ce);r=c.f*12/z/ (1);# 24 km across
    Q=P.copy();blob(xy[0],c(np.zeros(3))[0][1]+30,300,42,np.array([.03,.06,.13]))
    star(xy[0],xy[1],r,(.10,.22,.60),(.34,.54,1.05),t*.5,gr=3.,cor=.40,rot=t*.6)
    text('about 24 km across',960,95,38,'im',wh,win(t,b+1.3,e),'m');cap('Size comparison only. Up close, its gravity would tear a city apart.',win(t,b+.8,e));return dict(fade=sm(b,b+.3,t)*(1-sm(e-.35,e,t)))
TM=q('g2',3,1)+.55 # merger moment
def orb(t): # separation and phase: gravitational-wave inspiral shape a ~ (tc-t)^1/4, own scaling
    x=max(TM-t,0.);a=.40+.92*(x/6.9)**.25*(1 if x>0 else 0);return a
_ph=None
def phase(t):
    global _ph
    if _ph is None:
        T=np.linspace(TM-9,TM,9000);A=np.array([orb(x) for x in T]);w=2.3*(1.32/A)**1.5*1.0;w=np.minimum(w*(1+0*A),16);_ph=(T,np.cumsum(w)*(T[1]-T[0]))
    return float(np.interp(t,*_ph))
def ripples(c,t,k,ph,t0=None,n=9): # rings on the orbital plane (pictured)
    th=np.linspace(0,2*np.pi,181)
    R=np.linspace(1.4,13,64);lam=2.6
    for r in R:
        s=np.cos(2*th-2*ph+2*np.pi*r/lam*1.0);y=-.55+.16*s/np.sqrt(r)*1.2;P=np.stack([r*np.cos(th),y,r*np.sin(th)],1);xy,z=c(P);g=(.12+.5*np.clip(s,0,1)**2)*k/(1+.03*r*r);line(xy,np.array([.12,.30,.62])*g[:,None],.9)
def s_merge(t,f):
    a=q('g2')-.15;e=q('g3')-.2;x=t-TM;u=(t-a)/(e-a);c=Cam((2.2*np.sin(.25*u),2.1,5.4-.7*u),(0,-.05,0),35);c0,_=c(np.zeros(3));sky(c)
    if t<TM+.10:
        ph=phase(t);A=orb(t);ripples(c,t,sm(a+.5,a+3,t)*.9,ph);S=[]
        for s in(1,-1):
            P=s*A*np.array([np.cos(ph),0,-np.sin(ph)]);xy,z=c(P);S.append((z,xy,s))
        d=S[0][1]-S[1][1];an=np.arctan2(-d[1],d[0]);sp=max(abs(np.cos(ph)),.0);td=.22*sm(.62,.42,A) if 0 else .20*(1-sm(.42,.75,A))
        for z,xy,s in sorted(S,key=lambda q:-q[0]):star(xy[0],xy[1],c.f*.30/z*(1-.3*td),(.13,.27,.72),(.45,.68,1.25),t,gr=3.,cor=.6+.8*td,rot=t*2,str=1+td*2.,sang=an)
        if A<.62: # torn matter
            r=np.random.default_rng(3);n=2600;g=1-sm(.41,.62,A)
            for s in(0,np.pi):
                v=r.uniform(0,1,n)**.8*g;R_=A+.15+1.5*v;T_=ph+s-1.9*v+r.normal(size=n)*.05;Q=np.stack([R_*np.cos(T_),r.normal(size=n)*.03*(1+v),-R_*np.sin(T_)],1);xy,_=c(Q);dots(xy,4.,np.array([.45,.62,1.])*(.22*(1-v*.7)*g)[:,None])
        text('two neutron stars',960,955,38,'im',wh,win(t,a+.5,q('g2',2)),'m');cap('Speeds, sizes and ripples are not to scale',win(t,a+1.,TM-.2))
        return dict(fade=sm(a,a+.4,t))
    kilonova(c,x,1.);flash(2.6*np.exp(-x*4.));return dict(fade=1-sm(e-.35,e,t))
KC=[(0.,(.75,.95,1.6)),(1.,(.35,.62,1.5)),(2.5,(.75,.65,1.0)),(4.5,(1.,.38,.14)),(8,(.85,.12,.03))]
def kcol(d): return np.array([np.interp(d,[k[0] for k in KC],[k[1][i] for k in KC]) for i in range(3)])
def kilonova(c,x,k=1.,day=None,R=None):
    R=.35+1.05*(1-np.exp(-x*.8)) if R is None else R;d=.4 if day is None else day;C=kcol(d);C2=kcol(d+1.6)
    nebula(c,R,.30*R,tuple(C),tuple(C2*.8),tuple(C),1.1*np.exp(-d*.5),.42,2.8,1.9*k,(1.,.80,1.),seed=2.6,op=.7,hollow=.7)
def s_aug(t,f):
    a=q('g3')-.2;b=q('g3',1)-.15;fl=q('g3',2)+.95;g=q('g3',3)-.1;e=q('g4')-.15;cp=win(t,a+.3,b+1.6)
    if t<g:
        x=t-b;c=Cam((0,2.2,7.2-.25*(t-a)),(0,.2,0),35);cc,_=c(np.zeros(3));S=[]
        m=b+1.1;X=np.linspace(a,m,400);A_=.26+.36*np.clip((m-X)/(m-a),0,1)**.25;PH=np.cumsum(np.minimum(5.*(.62/A_)**1.5,15))*(X[1]-X[0]);ph=float(np.interp(t,X,PH))+max(t-m,0)*6
        sky(c);ripples(c,t,sm(a+.2,a+1.6,t)*(1-sm(m+.2,m+1.3,t))*1.5,ph)
        if t<m+.15:
            A=float(np.interp(t,X,A_))
            for s in(1,-1):
                P=s*A*np.array([np.cos(ph),0,-np.sin(ph)]);xy,z=c(P);star(xy[0],xy[1],c.f*.24/z,(.13,.27,.72),(.45,.68,1.25),t,1-sm(m,m+.15,t),gr=3.,cor=.6)
        if t>m-.05:kilonova(c,0,sm(m-.05,m+.12,t),.3,.22+.13*(1-np.exp(-(t-m)*1.5)));flash(.25*np.exp(-max(t-m,0)*7)*(t>m))
        if t>fl: # narrow jets
            y=t-fl;L=3.2*(1-np.exp(-y*5));w=np.exp(-y*1.6)
            for s in(1,-1):
                q_=np.linspace(0,1,60);P=np.stack([0*q_+q_*.35*s,s*q_*L,0*q_],1);xy,_=c(P);dots(xy,16+46*q_,np.array([.8,.75,1.3])*((1-q_*.7)*w*.5)[:,None])
            flash(1.0*np.exp(-y*7))
        text('17 August 2017',960,150,54,'cb',(1,.95,.86),win(t,a+.3,b-.1),'m');text('a flash of gamma rays, two seconds later',960,955,36,'im',wh,win(t,fl,g),'m');text('ripples in space',960,955,36,'im',wh,win(t,b-.1,b+1.9),'m')
        cap('Seen from about 130 million light-years away. Artist\'s view, simplified.',win(t,a+.4,g));return dict(fade=sm(a,a+.3,t)*(1-sm(g-.25,g,t)))
    x=t-g;d=float(np.interp(x,[.3,5.4],[.5,8.]));c=Cam((1.2*np.sin(x*.1),1.,5.6),(0,0,0),35);sky(c);kilonova(c,0,1.15*np.exp(-d*.05),d,.42+.05*d)
    text(f'day {max(1,int(d+.5))}',960,150,54,'cb',(1,.95,.86),win(t,g+.3,e),'m');cap('Colors follow the measured change from blue to red. Telescopes saw only a point of light.',win(t,g+.6,e))
    return dict(fade=sm(g,g+.3,t)*(1-sm(e-.35,e,t)))
def s_gold(t,f):
    a=q('g4')-.15;e=q('h1')-.25;u=(t-a)/(e-a);c=Cam((-2+4*u,2.2,17),(0,.1,0),35);sky(c,.5);nebula(c,6.5,3.,(.35,.07,.015),(.18,.03,.02),(0,0,0),0,.7,2.6,.30,seed=2.6,op=.3,hollow=.5)
    X=(np.arange(13)-6)*1.22;n=sum(t>a+.35+i*.14 for i in range(13));P=np.stack([X,0*X+.1*np.sin(t*1.3+np.arange(13)),0*X],1);al=np.array([sm(a+.35+i*.14,a+.75+i*.14,t) for i in range(13)]);br=np.where(np.arange(13)<3,1.,.33)
    balls(c,P,.50,np.array([1.,.44,.05])[None]*br[:,None],a=al,emit=.10*br);xy,_=c(P)
    k=win(t,a+1.0,e);line([(xy[0][0]-50,xy[0][1]+95),(xy[2][0]+50,xy[2][1]+95)],np.array([1.,.7,.3])*k*.6,1.5);text('3',xy[1][0],xy[1][1]+145,34,'im',(1,.84,.52),k,'m');text('to 13 Earth masses, in one estimate',xy[8][0],xy[8][1]+145,34,'im',(.85,.76,.62),k*sm(a+2.,a+2.4,t),'m')
    cap('Each ball: gold weighing as much as the Earth. Other estimates differ. Gold itself was not seen, but strontium was.',win(t,a+.6,e));return dict(fade=sm(a,a+.4,t)*(1-sm(e-.35,e,t)))
def s_rare(t,f):
    a=q('h1')-.25;e=q('i1')-.3;b=q('h1',2)-.35;x=t-a
    if t<b:
        c=Cam((1.2*np.sin(x*.12),1.,5.6-.2*x),(0,0,0),35);sky(c);kilonova(c,0,.75,8,1.15);text('?',960,590,150,'cb',(1,.95,.86),win(t,a+.8,b),'m');return dict(fade=sm(a,a+.4,t)*(1-sm(b-.25,b,t)))
    x=t-b;R=.35+.75*(1-np.exp(-x*.7));c=Cam((1.4,.5,4.6),(0,0,0),35);sky(c)
    for s in(1,-1): # jets
        q_=np.linspace(0,1,80);L=.3+1.5*(1-np.exp(-x*1.6));an=.35;P=np.stack([np.sin(an)*q_*L*s,np.cos(an)*q_*L*s,0*q_],1);xy,_=c(P);dots(xy,14+60*q_,np.array([.65,.7,1.3])*((1-q_*.75)*.10)[:,None])
    nebula(c,R,.16,(.17,.13,.45),(.75,.12,.03),(.7,.8,1.),.7*np.exp(-x),.7,3.4,1.7+3*np.exp(-x*2),(.78,1.,.78) if 0 else (1.15,.8,1.15),seed=11.4,op=.7,hollow=.25);flash(1.2*np.exp(-x*6))
    cap('Also suspected: giant flares from strongly magnetic neutron stars',win(t,b+.8,e));return dict(fade=sm(b,b+.1,t)*(1-sm(e-.35,e,t)))
LEG=[(BB,'Big Bang'),(MS,'exploding giant stars'),(AG,'dying small and medium stars'),(WD,'exploding white dwarfs'),(FA,'the fast neutron flood'),(CR,'cosmic rays')]
def s_tab4(t,f):
    a=q('i1')-.3;e=q('i2')-.2;P=kf(t,(a,(7.6,4.3,16.8)),(e,(9.6,4.9,18.4)));G=kf(t,(a,(8.8,4.7,0)),(e,(9,4.55,0)));c=TC(P,G);k=win(t,q('i1',1)-.1,e+.3);table(c,levels(t),amb=.16,sel={79:k*.9},t=t)
    kk=win(t,a+.8,e+.2);xy0,_=c(np.array([3.35,9.35,0]))
    for i,(s,n) in enumerate(LEG):
        x=xy0[0]+(i%2)*455;y=xy0[1]-28+(i//2)*44;dots([(x-24,y-9)],15,COL[s]*.9*kk,3,kk);text(n,x,y,27,'i',wh,kk,'l')
    cap('Dark tiles: atoms too short-lived to survive from the stars. Shares are model estimates.',kk);return dict(fade=sm(a,a+.4,t)*(1-sm(e-.35,e,t)))
_g=np.random.default_rng(23);PO=np.stack([_g.uniform(-3.6,3.6,11),_g.uniform(-1.5,1.5,11),_g.uniform(-3,1.,11)],1);PO[:,0]=np.linspace(-3.4,3.4,11)[_g.permutation(11)]
def s_gas(t,f):
    a=q('i2')-.2;b=q('i2',1)-.1;x=t-a;c=Cam((.35*x,0,7.5-.2*x),(.2*x,0,0),35);sky(c,.8)
    nebula(c,4.6,2.6,(.035,.055,.15),(.16,.05,.04),(0,0,0),0,1.1,2.4,.95,(.8,1.,1.),seed=5.5,op=.5,hollow=.8)
    for i,p in enumerate(PO):
        y=x-.15-i*.24
        if y>0:
            xy,z=c(p);r=c.f/z*(.10+.42*(1-np.exp(-y*.9)));h=np.exp(-y*1.5);C=kcol(y*3)*(.30*np.exp(-y*.35));dots([xy],r*1.5,C+np.array([.6,.35,.08])*.10);dots([xy],26*h+3,np.array([1.6,1.7,2.])*h*1.5)
    cap('Not to scale: these events were spread over billions of years',win(t,a+.5,b));return dict(fade=sm(a,a+.4,t)*(1-sm(b-.3,b,t)))
_d=np.random.default_rng(29);DN=26000;DR=.5+3.6*_d.uniform(0,1,DN)**.75;DT=_d.uniform(0,6.283,DN);DH=_d.normal(size=DN)*.05*DR**1.2;DG=_d.uniform(size=DN)<.03
def s_disk(t,f):
    a=q('i2',1)-.1;e=q('i2',2)-.25;x=t-a;u=x/(e-a);c=Cam((0,1.9-.3*u,8.4-1.6*u),(0,-.1,0),35);sky(c,.8);col=sm(0,3.2,x);R=DR*(1+1.6*(1-col));w=1.1/DR**1.5;T=DT+w*x*1.3;h=DH*(1+9*(1-col))
    gap=1-.75*sum(np.exp(-((DR-g_)/.10)**2) for g_ in(1.05,1.6,2.45,3.3))*sm(3.,5.5,x);P=np.stack([R*np.cos(T),h,R*np.sin(T)],1);xy,z=c(P);b=np.exp(-DR*.35)*gap;C=np.array([1.,.50,.22])[None]*b[:,None]*.24*(1-.4*np.clip(DR/4,0,1))[:,None];C[DG]=np.array([1.,.55,.08])*(b[DG]*1.0)[:,None]
    dots(xy,np.where(DG,3.2,5.5*7/z),C);pc,_=c(np.zeros(3));k=sm(1.0,3.6,x);star(pc[0],pc[1],6+26*k,(.9,.45,.12),(1.7,1.2,.7),t,k,gr=4,cor=1.3)
    if x>3.6:
        kp=sm(3.6,4.6,x)
        for g_,s,cl in((1.05,.030,(.7,.6,.5)),(1.6,.036,(.25,.5,1.)),(2.45,.03,(1.,.35,.2)),(3.3,.075,(.9,.7,.5))):
            T=4.9+g_*2.1+1.1/g_**1.5*x*1.3
            if g_==1.6:T=1.5+(x-4.4)*.55
            p=np.array([g_*np.cos(T),0,g_*np.sin(T)]);balls(c,[p],s,np.array([cl]),a=kp,emit=.15)
            if g_==1.6:xy_,_=c(p);text('Earth',xy_[0],xy_[1]+46,28,'i',(.75,.87,1),win(t,a+4.6,e),'m')
    text('about four and a half billion years ago',960,140,44,'cb',(1,.95,.86),win(t,a+.5,e),'m');cap('Bright specks: the rare heavy atoms, gold among them. Far too many drawn, not to scale.',win(t,a+.8,e));return dict(fade=sm(a,a+.3,t)*(1-sm(e-.35,e,t)))
def s_ring2(t,f):
    a=q('i2',2)-.25;e=q('j1')-.35;u=(t-a)/(e-a);p=np.array([14.,-30+3*u,10.5]);p[0]-=5*u;ring(p,(0,0,2.6),30,np.linalg.norm(p-np.array([2,-8,2.4])),.3,8,f)
    cap('Ten or so is a model estimate for the heavy atoms of our solar system',win(t,a+.5,e));return dict(fade=sm(a,a+.35,t)*(1-sm(e-.35,e,t)),bk=.05)
# ---- body
def _body():
    d=np.load('a/body.npz');V,F=d['V'],d['F'];r=np.random.default_rng(6);A,B,C_=V[F[:,0]],V[F[:,1]],V[F[:,2]];n=np.cross(B-A,C_-A);ar=np.linalg.norm(n,axis=1);n=n/(ar[:,None]+1e-12)
    ce=(A+B+C_)/3;hd=d['L_Hand'];nr=(np.linalg.norm(ce-hd-np.array([.01,-.01,-.09]),axis=1)<.17)
    def samp(w,m,dp):
        i=r.choice(len(F),m,p=w/w.sum());a,b=r.uniform(size=(2,m));k=a+b>1;a[k],b[k]=1-a[k],1-b[k];P=A[i]+(B[i]-A[i])*a[:,None]+(C_[i]-A[i])*b[:,None];return P-n[i]*(r.uniform(0,1,m)**2*dp)[:,None],n[i]
    P,N1=samp(ar,60000,.03);Q,N2=samp(ar*nr,42000,.006);P=np.concatenate([P,Q]);N=np.concatenate([N1,N2]);hand=np.r_[np.zeros(60000,bool),np.ones(42000,bool)]
    # share by weight: O 65 C 18.5 H 9.5 N 3.2 Ca 1.5 P 1.0 + others; sources from the same table as the tiles
    W=dict(O=65,C=18.5,H=9.5,N=3.2,Ca=1.5,P=1.,K=.4,S=.3,Na=.2,Cl=.2,Mg=.1);s=sum(w*FR[Z[k]] for k,w in W.items());s=s/s.sum();src=r.choice(6,len(P),p=s)
    f1,f2=d['L_Finger3'].astype(float),d['L_Finger31'].astype(float);ax=(f2-f1)/np.linalg.norm(f2-f1);m=f1+(f2-f1)*.55;sel=np.linalg.norm(V-m,axis=1)<.03
    v=V[sel]-m;al=v@ax;rad=v-al[:,None]*ax;k=(abs(al)<.008)&(np.linalg.norm(rad,axis=1)<.016);cc=rad[k].mean(0) if k.sum()>3 else 0;m=m+cc*0;print('ring r',np.percentile(np.linalg.norm(rad[k]-cc,axis=1),85) if k.sum()>3 else None);rr=.0074
    u1=np.cross(ax,[0,1,0]);u1/=np.linalg.norm(u1);u2=np.cross(ax,u1);th=r.uniform(0,6.283,9000);h=r.uniform(-1,1,9000)*.0024;R_=rr+.0012+.0008*np.sqrt(np.clip(1-(h/.0024)**2,0,1));RG=m+R_[:,None]*(np.cos(th)[:,None]*u1+np.sin(th)[:,None]*u2)+h[:,None]*ax;RN=np.cos(th)[:,None]*u1+np.sin(th)[:,None]*u2
    sw=lambda p:np.stack([p[:,0],p[:,2],-p[:,1]],1);return sw(P),sw(N),src,hand,sw(RG),sw(RN),sw(m[None])[0],s
BD=None
def s_body(t,f):
    global BD
    if BD is None:BD=_body();print('body shares',np.round(BD[7],3))
    P,N,src,hand,RG,RN,rm,_=BD;a=q('j1')-.35;tz=q('j2')-.4;e=DUR
    pc=kf(t,(a,(-.9,1.25,3.7)),(tz,(.35,1.2,3.3)),(q('j2')+1.9,rm+(.75,.12,.95)),(q('j2')+4.6,rm+(.345,.15,.13)),(e,rm+(.285,.13,.09)));g=kf(t,(a,(0,.92,0)),(tz,(0,.95,0)),(q('j2')+4.6,rm+(-.004,.012,0)),(e,rm+(-.002,.006,0)));c=Cam(pc,g,35)
    sky(c,.35);d=np.linalg.norm(pc-rm);nr=1-sm(.5,1.6,d);on=np.array([sm(q('j1',1)+.6,q('j1',1)+1.6,t),*[sm(q('j1',2)-.1+i*.22,q('j1',2)+.8+i*.22,t) for i in(0,1,2,3,4)]])
    bz=sm(q('j2')+1.6,q('j2')+4.2,t);w=np.where(hand,nr*(.42+.35*bz)*min(1.,(.40/max(d,.05))**1.1),1.-.86*bz);k=on[src]*1.0+.22;r=np.random.default_rng(1);tw=.75+.25*np.sin(t*2.5+np.arange(len(P))*1.7);xy,z=c(P);zr=(P-c.pos)@c.R[2];v=(c.pos-P);v/=np.linalg.norm(v,axis=1,keepdims=True);fc=(N*v).sum(1);sh=np.clip(.25+.9*np.clip(fc,0,1)+.9*np.clip(1-abs(fc),0,1)**3,0,2)*(fc>-.15)
    dim=1-.55*sm(q('j2')+2.0,q('j2')+4.6,t);C=COL[src]*(k*w*tw*sh*dim)[:,None]*.52;sz=np.clip(c.f*.0032/zr,1.5,5.);ok=(zr>.05);dots(xy[ok],sz[ok]*1.0,C[ok]*float(np.clip(1.*(1),.2,1)))
    G=sm(q('j2')+.2,q('j2')+1.4,t);xy,z=c(RG);v=c.pos-RG;v/=np.linalg.norm(v,axis=1,keepdims=True);fc=(RN*v).sum(1);L=np.clip((RN*np.array([-.4,.6,.7])).sum(1),0,1)**6;C=np.array([1.,.50,.07])[None]*((.16+.5*L)*(fc>-.05)*(.8+.4*np.sin(t*3+np.arange(len(RG))*2.3)))[:,None]*G;dots(xy,np.clip(c.f*.0007/z,1.3,5),C*float(np.clip(.25+.75*nr,0,1)))
    xy,z=c(rm[None]);dots(xy,60+90*(1-nr),np.array([1.,.55,.12])*G*(.75*(1-nr)+.05))
    kk=win(t,q('j1',1)+.6,tz+.4);
    for i,(s,n) in enumerate([(BB,'Big Bang: about a tenth of your weight'),(MS,'exploding giant stars: most of it'),(AG,'dying small and medium stars: about a tenth')]):
        x=1230;y=430+i*62;ka=kk*on[s];dots([(x-28,y-10)],17,COL[s]*.9*ka,3,ka);text(n,x,y,30,'i',wh,ka,'l')
    return dict(fade=sm(a,a+.6,t)*(1-sm(e-1.5,e-.1,t)),bk=.10)
SH=[(q('b1')-.35,s_open),(q('c1')-.35,s_tab1),(q('c2')-.05,s_furn),(q('c3')-.1,s_sn),(q('c4')-.1,s_pn),(q('c5')-.15,s_wd),(q('d1')-.3,s_tab2),(q('d3')-.2,s_wall),(q('d5',2)-.15,s_trick),(q('e1')-.3,s_climb),(q('e2')-.15,s_slow),(q('e3')-.2,s_tc),(q('f1')-.3,s_tab3),(q('g1')-.25,s_storm),(q('g2')-.15,s_ns),(q('g3')-.2,s_merge),(q('g4')-.15,s_aug),(q('h1')-.25,s_gold),(q('i1')-.3,s_rare),(q('i2')-.2,s_tab4),(q('i2',1)-.1,s_gas),(q('i2',2)-.25,s_disk),(q('j1')-.35,s_ring2),(1e9,s_body)]
def frame(t):
    begin();f=int(round(t*24));s=next(s for e,s in SH if t<e);k=s(t,f) or {}
    finish(f,k.get('expo',1.),k.get('fade',1.),k.get('bk',.07));flush();return read()
