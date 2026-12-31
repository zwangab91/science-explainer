from eng import *
import chip as C,ribbon as RB,marb as M,flow as FW,os
TAU=2*np.pi;Q=q;AMC=np.array([1.,.52,.10]);CYC=np.array([.12,.66,1.]);RK=25812.80745
e01=lambda t,a,b:float(ss(a,b,t))
def fadew(t,a,b,i=.8,o=.8): return e01(t,a-i/2,a+i/2)*(1-e01(t,b-o/2,b+o/2))
cap=lambda s,k,y=1012,sz=33: text(s,960,y,sz,'i',tG,k,'m')
B=dict(a1=Q('a2')-.35,a2=Q('a3')-.3,a3=Q('a4')-.3,a4=Q('b1')-.5,b1=Q('b2',2)-.5,b2=Q('c1')-.5,c1=Q('c3')-.3,c3=Q('c5')-.2,c5=Q('d1')-.5,d1=Q('d2')-.3,d2=Q('d3')-.4,d3=Q('e1')-.4,e1=Q('e2')-.4,e2=Q('e2',2)-.3,e4=Q('e5',1)-.3,e5=Q('f1')-.5,f1=Q('f2')-.3,f2=Q('f3')-.4)
flat=C.flat;dirt=C.dirt
wB=np.load('cache/wave_B.npz');w0=np.load('cache/wave_0.npz');big=lambda V:np.repeat(np.repeat(V.astype(float),2,0),2,1)
chB=C.Chip(big(wB['V']),.022);ch0=C.Chip(big(w0['V']),.022);DC=np.load('cache/wave_C.npz')['d'].astype('f4');DB,D0=wB['d'].astype('f4'),w0['d'].astype('f4')
def fr(D,f): i=int(np.clip(f,0,len(D)-1.001));u=f-i;u=np.clip(u,0,1);return D[i]*(1-u)+D[i+1]*u
def line3(cam,P,col,wd,k=1.): xy,z=cam(P);line(xy,np.asarray(col)*(np.asarray(k)[...,None] if np.ndim(k) else k),cam.px(z)*wd)
# ------------------------------------------------ A lab
def s_a(t):
    if t<B['a1']+.5:
        w=fadew(t,.35,B['a1'],.9,.9) if t>.0 else 0;M.lab(Cam(kf(t,(0,(-1.25,1.25,1.75)),(B['a1'],(-.62,.62,.92))),kf(t,(0,(.0,.02,.0)),(B['a1'],(0,.07,0))),33),w*.62,t,(1,0,0,0))
        text('The Quantum Hall Effect',960,185,112,'cb',tW,win(t,.8,4.9,.9,.7),'m')
    if B['a1']-.5<t<B['a2']+.5:
        w=fadew(t,B['a1'],B['a2']);dn=kf(t,(Q('a2')+.9,.30),(Q('a2')+4.4,1.));on=e01(t,Q('a2')+4.6,Q('a2')+5.6)
        M.lab(Cam(kf(t,(B['a1'],(-1.7,1.7,4.6)),(B['a2'],(-.9,1.25,3.5))),kf(t,(B['a1'],(0,.75,-.2)),(B['a2'],(0,.55,-.2))),39),w*.62,t,(1,dn,on,0))
        k=win(t,Q('a2')+.5,B['a2']-.1);text('Grenoble, France, the night of 4 to 5 February 1980',960,1012,32,'i',tW,k,'m')
        k=win(t,Q('a2')+3.2,B['a2']-.1);text('Klaus von Klitzing',960,955,52,'cb',tW,k,'m')
    if B['a2']-.5<t<B['a3']+.5:
        w=fadew(t,B['a2'],B['a3']);M.lab(Cam(kf(t,(B['a2'],(.55,.75,1.15)),(B['a3'],(.42,.66,1.02))),(.62,.0,0),38),w*.40,t,(1,0,0,0))
        k=win(t,Q('a3')+.5,B['a3']);x=1130;text('25,812.8 ohms',x,330,72,'im',tCY,k);text('today\'s values',x,250,36,'i',tW,k)
        for i in range(4):
            k=win(t,Q('a3')+1.5+i*.55,B['a3']);text(f'÷ {i+1}',x,440+i*82,46,'im',tGO,k);text('=',x+150,440+i*82,40,'i',tG,k);text(f'{RK/(i+1):,.1f} ohms',x+560,440+i*82,46,'i',tW,k,'r')
        text('wherever the reading holds steady',x+640,780,34,'i',tW,win(t,Q('a3',1)-1.1,B['a3'],.5,.6),'r')
    if B['a3']-.5<t<B['a4']+.5:
        w=fadew(t,B['a3'],B['a4']);cam=Cam(kf(t,(B['a3'],(-.7,2.5,4.5)),(B['a4'],(.6,2.3,4.2))),(0,.0,.12),39);M.lab(cam,w*.60,t,(3,0,0,0))
        for i,(n,s) in enumerate((('silicon',0),('gallium arsenide',.5),('graphene',1.))):
            p,_=cam([(i-1)*1.75,0,.72]);k=win(t,Q('a4')+.3+s*2.2,Q('a5',0,1)+.3);text(n,p[0],p[1]+52,34,'i',tW,k,'m');k=win(t,Q('a4',1)+.2+s*.5,Q('a5',0,1)+.3);text('25,812.80746 Ω',p[0],p[1]+102,36,'im',tCY,k,'m')
tGO=(1.,.80,.45);tVI=(.80,.62,1.)
# ------------------------------------------------ chart
_nu=np.load('cache/stair_nu.npy');_R=np.load('cache/stair.npy')
def chart(t,k,nu,ramp,x0=430,y0=880,w=1130,h=720,lab=1.):
    if k<.01: return
    X=lambda v:x0+np.asarray(v)/4.6*w;Y=lambda s:y0-np.asarray(s)/4.6*h
    line(np.array([[x0,y0-h-10],[x0,y0-h/2],[x0,y0]],float),np.array([.35,.40,.50])*k,1.6);line(np.array([[x0,y0],[x0+w/2,y0],[x0+w+10,y0]],float),np.array([.35,.40,.50])*k,1.6)
    for i in range(1,5):
        yy=float(Y(i));line(np.array([[x0-10,yy],[x0,yy],[x0,yy]]),np.array([.35,.40,.50])*k,1.6);text(str(i),x0-30,yy+14,40,'im',tCY,k*e01(nu,i-.32,i-.05),'r')
    text('electrons in the chip',x0+w,y0+52,29,'i',tG,k,'r');text('current per volt across',x0-0,y0-h-34,29,'i',tG,k,'l')
    if ramp>0: v=np.linspace(0,4.5*ramp,80);line(np.stack([X(v),Y(v)],1),AMC*k*(.9 if nu<.05 else .30),2.4)
    if nu>.03:
        m=_nu<=min(nu,4.4);xx=np.r_[0,_nu[m]];yy=np.r_[0,_R[m]];P=np.stack([X(xx),Y(yy)],1);line(P,CYC*1.25*k,4.2);dots([P[-1]],26,CYC*k*.9);dots([P[-1]],7,np.ones(3)*k*1.3,3)
# ------------------------------------------------ B ordinary Hall effect
_r=np.random.default_rng(3);NE=420;ex=_r.uniform(0,86,NE);ey=_r.uniform(.4,17.6,NE);ev=_r.uniform(.85,1.15,NE);eg=_r.random(NE)
TB=Q('b1',1)+1.9
def pile(y,s): return 18*(np.clip(y,0,18)/18)**(1+1.3*s)
def hallpos(t,sd=1.):
    s=np.clip((t-TB-.25*ex/86-.0)/2.6,0,1);s=s*s*(3-2*s);X=(ex+ev*5.2*(t-20))%86-3;return X,pile(ey,s)
def s_b(t):
    w=fadew(t,B['a4'],B['b1']+.2,1.,1.);
    if t<B['b1']+.8:
        cam=Cam(kf(t,(B['a4'],(-1.6,1.7,3.9)),(B['b1'],(.3,2.35,3.75))),kf(t,(B['a4'],(-.6,0,.1)),(B['b1'],(0,.05,.0))),40);C.draw(flat,cam,w,t,amb=.75)
        X,Y=hallpos(t);m=(X>.5)&(X<79.5);kk=np.clip((X-.5)/2,0,1)*np.clip((79.5-X)/2,0,1);X0,Y0=hallpos(t-.16)
        P=flat.pos(X,Y);C.electrons(cam,P[m],(w*kk)[m],r=.020);C.field(cam,t,w*e01(t,TB-.5,TB+.5)*.9)
        k=w*win(t,Q('b1',3)-.2,B['b1']+.3)
        if k>.01:
            x=1.05;a=np.array([[x,.05,.88],[x,.05,0],[x,.05,-.88]]);line3(cam,a,AMC*1.4,.010,k);
            for z,s_ in((.88,1),(-.88,-1)): line3(cam,np.array([[x-.07,.05,z],[x,.05,z],[x+.07,.05,z]]),AMC*1.4,.012,k)
            p,_=cam([x,.05,-.1]);text('voltage across',p[0]+26,p[1]+8,40,'i',tGO,k)
            p,_=cam([-1.55,.0,1.02]);text('crowded with electrons',p[0],p[1]+52,36,'i',tCY,k,'m')
        kc=w*win(t,Q('b2',1)+1.5,B['b1']+.3)
        if kc>.01:
            line3(cam,np.stack([np.linspace(-1.3,.6,20),np.full(20,.05),np.full(20,0.)],1),np.array([.7,.95,1.])*1.2,.014,kc);xy,_=cam(np.array([[.78,.05,0],[.6,.05,-.09],[.6,.05,.09]]));VV=np.zeros((3,8));VV[:,:2]=xy;VV[:,2:5]=np.array([.7,.95,1.])*1.3*kc;raw(VV,0);p,_=cam([-.9,.05,-.12]);text('electrons flow along',p[0],p[1]-14,40,'i',tW,kc,'m')
        text('magnetic field',110,150,36,'i',tVI,w*win(t,TB,B['b1']))
    if t>B['b1']-.4:
        k=e01(t,B['b1']-.1,B['b1']+.9)*(1-e01(t,B['b2']-.4,B['b2']+.4));T=[Q('b3')+1.2]+[Q('b3',i) for i in range(1,5)];nu=float(np.interp(t,[T[0]]+[x+.12 for x in T[1:]]+[Q('b3',5)+.4],[0,.8,1.8,2.8,3.8,4.38]))
        ramp=e01(t,Q('b2',2)+.2,Q('b2',2,1)-.2);C.draw(flat,Cam((-1.2,2.6,3.6),(-.2,-.1,0),40),k*.10,t,amb=.6);add();chart(t,k,nu,ramp)
        text('expected',430+1130*.63,880-720*.71,32,'i',tGO,k*win(t,Q('b2',2)+2.6,Q('b3')+1.6),'r')
        cap('Staircase calculated with a simple model of trapped electrons, averaged over 400 randomly flawed chips',k*win(t,Q('b3',1),B['b2']),1022,31)
# ------------------------------------------------ C loops, hopping, lanes
RC=1.25;WC=5.2
_g=np.random.default_rng(9);cx,cy=[],[]
for i in range(22):
    for j in range(5): cx.append(3+i*3.5+(j%2)*1.7+_g.uniform(-.35,.35));cy.append(3.2+j*2.9+_g.uniform(-.3,.3))
cx=np.array(cx);cy=np.array(cy);cp_=_g.uniform(0,TAU,len(cx))
def loop(t): a=cp_-WC*t;return cx+RC*np.cos(a),cy+RC*np.sin(a)   # clockwise from above: field points down
hd=np.tile(np.array([.12,.45,.80]),18)*1.0;hn=len(hd);hs_=np.arange(hn)*80/hn
def hop(t,side):
    """classical skipping orbit: centre a distance hd inside the wall, clockwise; near wall y=0 moves to +x"""
    d=hd*RC;al=np.arcsin(np.clip(d/RC,-1,1));sw=np.pi+2*al;L=2*np.sqrt(RC**2-d**2);T=sw/WC;u=(t/T+np.arange(hn)*.618)%1.;n=np.floor(t/T+np.arange(hn)*.618);a=np.pi+al-sw*u
    x=(hs_+n*L+L/2+RC*np.cos(a))%80;y=np.maximum(d+RC*np.sin(a),0)+.12
    return (x,y) if side>0 else (80-x,18-y)
def trail(f,t,n=9,dt=.03): return [f(t-i*dt) for i in range(n)]
def swarm(ch,cam,f,t,k,col,r=.020,n=10,dt=.028):
    if k<.01: return
    tr=trail(f,t,n,dt);X=np.stack([a[0] for a in tr],1);Y=np.stack([a[1] for a in tr],1);ok=np.abs(np.diff(X,axis=1)).max(1)<3;P=ch.pos(X,Y);xy,z=cam(P);
    line(xy[ok],np.asarray(col)*(k*.8*np.linspace(1,0,n)**1.4)[None,:,None],cam.px(z[ok])*r*.55);C.electrons(cam,P[:,0],k,col,r)
LN=np.load('cache/lanes.npz');LP=(LN['p3']-LN['p3'][0])*.95+1.05;LV=LN['v3']   # lane positions and speeds, outermost first
def prof(ks,near=1.,far=1.,wd=.30):
    y=(np.arange(1024)+.5)/1024*18;c=np.zeros((1024,3))
    for p,k in zip(LP,ks): c+=np.exp(-((y-p)/wd)**2)[:,None]*CYC*k*near+np.exp(-((18-y-p)/wd)**2)[:,None]*AMC*k*far
    return c*.75
def lanedots(cam,t,ks,near=1.,far=1.,rho=1.05,r=.018,k=1.,v0=9.):
    """spacing is proportional to speed, so every lane passes the same number per second"""
    for p,v,kk in zip(LP,LV,ks):
        if kk*k<.01: continue
        s=v*v0/ (rho*5);x=(np.arange(-1,int(80/s)+2)*s+v*v0*(t%1000.))%(np.ceil(80/s)*s);m=x<80;x=x[m];f=np.clip(x/2,0,1)*np.clip((80-x)/2,0,1)
        if near: C.electrons(cam,flat.pos(x,x*0+p),kk*k*near*f,(.45,.85,1.),r)
        if far: C.electrons(cam,flat.pos(80-x,x*0+18-p),kk*k*far*f,(1.,.62,.22),r)
def s_c(t):
    if t<B['c1']+.6:
        w=fadew(t,B['b2'],B['c1'],.8,1.);cam=Cam(kf(t,(B['b2'],(-.6,2.5,2.9)),(Q('c2'),(-.3,2.3,2.7)),(Q('c2',1),(-.5,1.25,2.5)),(Q('c2',3),(.0,2.9,2.9)),(B['c1'],(.2,3.0,3.0))),kf(t,(B['b2'],(-.2,0,.05)),(Q('c2'),(-.2,0,.05)),(Q('c2',1),(-.1,0,.45)),(Q('c2',3),(0,0,.05))),38)
        C.draw(flat,cam,w,t,amb=.7);ke=e01(t,Q('c2')-.2,Q('c2')+.6);kf_=e01(t,Q('c2',2)-.1,Q('c2',3)+.4);swarm(flat,cam,loop,t,w*(1-.62*ke),(.62,.66,.95));swarm(flat,cam,lambda s:hop(s,1),t,w*ke,CYC*1.1);swarm(flat,cam,lambda s:hop(s,-1),t,w*kf_,AMC);C.field(cam,t,w*(.45-.3*ke))
        for z,s,col,tc in((1.02,1,CYC,Q('c2',3)),(-1.02,-1,AMC,Q('c2',3)+1.3)):
            k=w*e01(t,tc,tc+.5);x=np.linspace(-.7*s,.7*s,20);P=np.stack([x,x*0+.02,x*0+z],1);line3(cam,P,col*1.3,.014,k);h=np.array([[.7*s+.16*s,.02,z],[.7*s,.02,z-.08],[.7*s,.02,z+.08]]);xy,_=cam(h);V=np.zeros((3,8));V[:,:2]=xy;V[:,2:5]=col*1.3*k;raw(V,0)
    if B['c1']-.6<t<B['c3']+.6:
        w=fadew(t,B['c1'],B['c3'],1.,1.);t4=Q('c4')-.3;cam=Cam(kf(t,(B['c1'],(.2,3.0,3.0)),(Q('c3',2),(.5,2.7,2.7)),(t4,(.6,2.6,2.65)),(t4+1.6,(.5,1.35,1.75)),(B['c3'],(.75,1.3,1.7))),kf(t,(B['c1'],(0,0,.05)),(t4,(.2,0,.05)),(t4+1.6,(.35,0,.52)),(B['c3'],(.55,0,.52))),38)
        a=Q('c3',2);ks=[e01(t,Q('c3',1)+1.1,Q('c3',1)+2.1),e01(t,a+.55,a+.95),e01(t,a+1.15,a+1.55)];f_=np.interp(t,[B['c1']-.5,Q('c3',1)+2.2],[38,82]);kw=win(t,Q('c3')-.1,Q('c3',1)+1.9,.7,1.2);C.draw(flat,cam,w,t,amb=.6,prof=prof(ks),pg=1.,D=fr(DC,f_) if kw>.01 else None,dg=1.6*kw)
        # ripple running along each lane: a wave
        lanedots(cam,t,ks,k=w*e01(t,t4+.2,t4+1.2),far=0 if t>t4+1.6 else 1)
        for n,(p,kk) in enumerate(zip(LP,ks)):
            xy,_=cam(flat.pos(np.array([33.]),np.array([p]))[0]);
        k=w*e01(t,Q('c4',1)-.2,Q('c4',1)+.4)
        if k>.01:
            for p,s,k2 in((LP[0],'fast lane, spread out',k),(LP[2],'slow lane, packed',w*e01(t,Q('c4',2)-.1,Q('c4',2)+.5))):
                xs_=np.linspace(20,45,200);g_,_=cam(flat.pos(xs_,xs_*0+p));xy=g_[np.argmin(abs(g_[:,0]-290))];text(s,150,(xy[1]-48 if 'slow' in s else xy[1]+100),36,'i',tCY,k2)
            # a gate: how many have passed since it appeared
            kg=w*e01(t,Q('c4',3)-1.2,Q('c4',3)-.6);x=49.;a_=flat.pos(np.full(8,x),np.linspace(.2,LP[2]+.6,8),.03);line3(cam,a_,np.array([.9,.9,1.]),.008,kg*.8);t0=Q('c4',3)-1.2
            nn=int(max(0,(t-t0)*1.05*5))
            text('passed the gate',1700,170,32,'i',tG,kg,'r')
            for i,n in enumerate(('slow lane','middle lane','fast lane')): text(n,1330,232+i*56,36,'i',tCY,kg);text(str(nn),1700,232+i*56,42,'im',tW,kg,'r')
    if B['c3']-.6<t<B['c5']+.6:
        w=fadew(t,B['c3'],B['c5'],1.,1.);a,b,c=Q('c5'),Q('c5',1),Q('c5',2);ks=[1.,e01(t,b-.1,b+.4),e01(t,c-.1,c+.4)];cam=Cam(kf(t,(B['c3'],(-.55,2.0,2.7)),(B['c5'],(-.35,2.1,2.8))),(-.75,-.35,.3),38);cam=Cam(cam.pos,(-.6,-.62,.1),40)
        C.draw(flat,cam,w,t,amb=.6,prof=prof(ks),pg=1.);lanedots(cam,t,ks,k=w)
        for i,tt in enumerate((a+1.6,b,c)):
            k=w*win(t,tt,B['c5']+.4,.4,.5);y=700+i*92;text(('one lane','two lanes','three lanes')[i],560,y,42,'i',tW,k);text('' if i==0 else f'÷ {i+1}',850,y,42,'im',tGO,k);text(f'{RK/(i+1):,.1f} ohms',1350,y,46,'im',tCY,k,'r')
        cap('25,812.8 ohms = h / e²: Planck’s constant divided by the square of the electron’s charge',w*win(t,a+2.4,B['c5']+.3),1012,32)
# ------------------------------------------------ D flaws
def s_d(t):
    if t<B['d1']+.5:
        w=fadew(t,B['c5'],B['d1']);cam=Cam(kf(t,(B['c5'],(-2.6,2.0,3.0)),(B['d1'],(-1.9,2.1,3.0))),(-1.45,0,.05),38);f=np.interp(t,[Q('d1',1)-.9,B['d1']+.4],[0,38]);C.draw(ch0,cam,w,t,D=fr(D0,f),dg=1.5,flaw=1,rel=.03,amb=.7)
        p,_=cam([-1.02,.03,-.35]);text('flaw',p[0]+10,p[1]-26,32,'i',tGO,w*win(t,Q('d1')+.6,Q('d1',1)+1.4),'m');cap('An electron wave in an ordinary strip, no magnet: the quantum equation, solved',w)
    if t>B['d1']-.5:
        w=fadew(t,B['d1'],B['d2']);a=Q('d2',2)-1.3;f=np.interp(t,[B['d1']-.4,Q('d2',1)+1.5,Q('d2',2)+1.6,B['d2']+.2],[2,26,62,100]);x=np.interp(f,[0,100],[-2.2,1.1])
        cam=Cam(kf(t,(B['d1'],(-3.1,2.2,3.0)),(B['d2'],(-.2,1.9,2.7))),kf(t,(B['d1'],(-2.0,0,.1)),(Q('d2',1),(-1.7,0,.05)),(B['d2'],(.55,0,.25))),38);C.draw(chB,cam,w,t,D=fr(DB,f),dg=1.5,flaw=1,rel=.03,amb=.7);add();C.field(cam,t,w*.22)
        k=w*win(t,Q('d2',1)+.3,Q('d2',2)+.4);x=np.linspace(-.6,-2.0,20);line3(cam,np.stack([x,x*0+.03,x*0-.80],1),AMC*1.2,.010,k);h=np.array([[-2.16,.03,-.8],[-2.0,.03,-.87],[-2.0,.03,-.73]]);xy,_=cam(h);V=np.zeros((3,8));V[:,:2]=xy;V[:,2:5]=AMC*1.3*k;raw(V,0);p,_=cam([-1.3,.03,-.95]);text('the only way back is over here',p[0],p[1]-22,31,'i',tGO,k,'m')
        cap('The same equation in a strong magnetic field, solved.',w*win(t,Q('d2',2)-.6,B['d2']+.2))
_thr=next(E for E in np.arange(-.1,.4,.005) if FW.through(E))
T3=(B['d2']-.6,B['d3']+1.4);T5=(B['e4']-.6,B['e5']+.6);E0=.93
def E3(t): return float(kf(t,(Q('d3',1)-.4,-.42),(Q('d3',3)+1.6,-.03)))
def E5(t): return float(kf(t,(Q('e5',1),-.03),(Q('e5',2)+.2,.06),(Q('e5',2)+2.4,_thr+.006),(Q('e5',3),_thr+.02),(Q('e5',3,1)+.5,.31)))
def getflow(nm,T,Ef,n,sd):
    p=f'cache/flow_{nm}.npy'
    if not os.path.exists(p): np.save(p,FW.sim(lambda s:Ef(T[0]+s),T[1]-T[0],n,sd))
    return np.load(p,mmap_mode='r')
def flowdots(cam,F,t,T,col,k,r=.017):
    f=int(np.clip((t-T[0])*24,0,len(F)-1));a=F[f];b=F[max(f-3,0)];m=a[:,2]>.02;C.electrons(cam,dirt.pos(a[m,0],a[m,1],.03),k*a[m,2],col,r)
def meter(k,v,lab='current per volt across'):
    if k<.01: return
    text(lab,1810,140,28,'i',tG,k,'r');text(v,1810,262,130,'im',tCY,k,'r')
def dirtscene(t,w,cam,E,F0,F1,T,l1=1.):
    C.draw(dirt,cam,w,t,E0=E0,E1=E,f0=1,f1=l1,l0=1.,l1=l1,con=.8,amb=.62);flowdots(cam,F0,t,T,(.5,.88,1.),w);flowdots(cam,F1,t,T,(1.,.68,.28),w*l1)
def s_d3(t):
    w=fadew(t,B['d2'],B['d3']+.6,1.,1.);E=E3(t);cam=Cam(kf(t,(B['d2'],(-1.1,3.0,3.3)),(Q('d3',1)+3,(-.7,1.9,2.4)),(B['d3'],(.3,2.5,3.0))),kf(t,(B['d2'],(-.3,.30,.05)),(Q('d3',1)+3,(-.45,.13,.0)),(B['d3'],(.1,.16,.05))),38)
    dirtscene(t,w,cam,E,F0a,F1a,T3,e01(t,Q('d3',1)-.6,Q('d3',1)+.4));meter(w*e01(t,Q('d3')+.3,Q('d3')+1.),'1')
    k=w*win(t,Q('d3',1)+2.2,Q('d3',3)+.2);text('trapped electrons',150,150,34,'i',tGO,k);k=w*win(t,Q('d3')+.8,Q('d3',3)+.2);text('edge lanes',150,102,34,'i',tCY,k)
# ------------------------------------------------ E doughnut, history, ribbon
def s_e1(t):
    w=fadew(t,B['d3']+.6,B['e1'],1.,.8);sq=win(t,Q('e1',3)-.1,Q('e1',4)-.05,.45,.4);st=win(t,Q('e1',4)-.05,Q('e1',5)-.1,.5,.4);a=Q('e1',5);g=e01(t,a-.05,a+1.35);h=e01(t,a+1.0,a+1.9);gl=e01(t,a+.2,a+1.4)
    cam=Cam(kf(t,(B['d3'],(-3.4,2.3,5.1)),(Q('e1',5),(-1.9,2.7,5.2)),(B['e1'],(-.9,3.3,5.2))),(.05,.82,0),32);M.don(cam,w*.47,t,(sq,st,g,h,gl))
    k=w*e01(t,Q('e1',2)+.2,Q('e1',2)+.8);text('holes',1640,480,34,'i',tG,k,'m');text('1',1640,620,150,'im',tW,k,'m')
def ring_spin(t): return .25*(t-B['e2'])
def rot(P,a): c,s=np.cos(a),np.sin(a);return P@np.array([[c,0,-s],[0,1,0],[s,0,c]])
CR=Cam((0,2.5,5.6),(0,-.08,0),38)
def s_e2(t):
    if t<B['e2']+.6:
        w=fadew(t,B['e1'],B['e2'],.8,1.);cam=Cam(kf(t,(B['e1'],(.3,2.3,2.8)),(B['e2'],(-.25,2.3,2.9))),(0,-.25,.1),40);C.draw(flat,cam,w*.75,t,amb=.6,prof=prof([1,1,1]),pg=1.);lanedots(cam,t,[1,1,1],k=w*.8)
        k=w*win(t,Q('e2')+.7,Q('e2',1)+.9);text('1982',960,790,64,'cb',tW,k,'m');text('David Thouless, Mahito Kohmoto, Peter Nightingale, Marcel den Nijs',960,850,36,'i',tW,k,'m');text('A year later, mathematicians recognized their formula as a count of twists.',960,905,30,'i',tG,k*e01(t,Q('e2')+3.2,Q('e2')+4),'m')
    if t>B['e2']-.6:
        end=B['e4'];w=fadew(t,B['e2'],end,1.,.8);a=Q('e3');b=Q('e3',1);c=Q('e3',2);cut=Q('e5',0,1)-.25;gap=0;cr=0;m=1;lab_='1'
        if t<a-.1: # a finished ribbon, one twist
            P=RB.curve(1,0,.12,t);W,_=RB.frame(P,0,True,1);yaw=.5*(t-B['e2']);P,W=rot(P,yaw),rot(W,yaw);k0=1-e01(t,a-.7,a-.1);RB.draw(CR,P,W,w*k0)
        elif t<c+1.2 and t<c+1.0:
            k0=e01(t,a-.1,a+.5);bend=float(kf(t,(a+.6,.10),(b+.9,1.)));gap=float(kf(t,(a,.2),(b+.4,1.5),(b+1.3,.62),(b+1.9,.75),(c+.4,.62),(c+1.0,.0)));tw=float(kf(t,(a+1.4,0),(b+.6,np.pi),(b+1.7,np.pi),(c+.5,TAU)));P=RB.curve(bend,gap);W,_=RB.frame(P,tw,False,roll=float(kf(t,(a+.5,np.pi),(a+2.2,0.))))
            cam=Cam(kf(t,(a,(0,2.0,9.2)),(b+.9,(0,2.5,5.6))),(0,-.08,0),38);RB.draw(cam,P,W,w*k0)
            text('gold meets blue: no',960,900,34,'i',tGO,w*win(t,b+1.1,c+.1,.4,.4),'m')
        elif t<cut:
            cr=.46*e01(t,Q('e4'),Q('e4',1)+.7)-.40*e01(t,Q('e4',4,1)+.5,Q('e4',4,1)+1.6);wb=.0;P=RB.curve(1,0,cr,t*1.6);W,_=RB.frame(P,0,True,1);yaw=.35*max(0,t-Q('e4'))*(1);yaw=float(kf(t,(Q('e4'),0),(cut-.3,TAU)));P,W=rot(P,yaw),rot(W,yaw);RB.draw(CR,P,W,w,1.*win(t,c+1.0,c+1.8,.05,.7))
        else:
            gap=float(kf(t,(cut,0.),(cut+.35,.7),(cut+1.25,.7),(cut+1.6,0.)));tw=TAU+TAU*e01(t,cut+.25,cut+1.3);P=RB.curve(1,gap,.06*(1-e01(t,cut,cut+.3))*0);W,_=RB.frame(P,tw,False) if gap>.002 or t<cut+1 else RB.frame(P,0,True,2);RB.draw(CR,P,W,w,win(t,cut-.05,cut+.3,.05,.3)+win(t,cut+1.55,cut+2.1,.05,.5));lab_='2' if gap<.002 and t>cut+1 else '–'
        k=w*(win(t,B['e2']+.5,a-.2) if t<a else e01(t,c+1.0,c+1.6));text('full turns',1640,430,34,'i',tG,k,'m');text(lab_,1640,570,150,'im',tW,k,'m')
        cap('as long as the flaws are not too strong',w*win(t,Q('e4',3)+.2,Q('e5')-.1),990)
        cap('A picture of the idea. The real twist is in the mathematics of the waves, not in the shape of the chip.',w*win(t,B['e2']+.6,Q('e3')+.0),990)
def s_e5(t):
    w=fadew(t,B['e4'],B['e5'],.8,1.);E=E5(t);cam=Cam(kf(t,(B['e4'],(-.55,2.7,3.1)),(B['e5'],(.6,2.8,3.1))),(0,.18,.05),39);dirtscene(t,w,cam,E,F0b,F1b,T5);tj=_tj
    k=w;meter(k,'1' if t<tj-.35 else '2' if t>Q('e5',3)+.5 else '…');text('linked up across the chip',150,150,34,'i',tGO,w*win(t,tj-.2,Q('e5',3)+.1));text('a second lane',150,150,34,'i',tGO,w*win(t,Q('e5',3)+.2,B['e5']+.2))
_tj=next(x for x in np.arange(T5[0],T5[1],.02) if E5(x)>=_thr)
# ------------------------------------------------ F payoff
def s_f(t):
    if t<B['f1']+.5:
        w=fadew(t,B['e5'],B['f1']);kg=kf(t,(Q('f1',1)-1.,0.),(Q('f1',1)-.1,1.));cam=Cam(kf(t,(B['e5'],(-.5,1.15,2.5)),(B['f1'],(.35,1.3,3.1))),kf(t,(B['e5'],(.15,.1,0)),(B['f1'],(.65,.3,-.1))),36);M.lab(cam,w*.60,t,(1,0,0,max(kg,0.012 if t>Q('f1',1)-1. else 0)))
        text('the ohm',330,300,60,'cb',tW,w*win(t,Q('f1')+1.6,B['f1']+.3),'l');text('25,812.80746 ohms, wherever you are',330,350,30,'i',tCY,w*win(t,Q('f1')+2.0,B['f1']+.3))
        p,_=cam([1.45,.95,-.35]);text('one kilogram',p[0],p[1]-50,34,'i',tW,w*win(t,Q('f1',1)-.1,B['f1']+.3,.4,.6),'m')
    if B['f1']-.5<t<B['f2']+.6:
        w=fadew(t,B['f1'],B['f2']);cam=Cam(kf(t,(B['f1'],(-.4,2.5,3.0)),(B['f2'],(.5,2.4,2.9))),(0,-.2,.1),40);C.draw(flat,cam,w*.5,t,amb=.5,prof=prof([.6,.3,.15]),pg=1.)
        for i,s in enumerate(('1/3','2/5','2/3')): text(s,960+(i-1)*330,880,84,'im',tGO,w*win(t,Q('f2')+1.6+i*.5,B['f2']+.2),'m')
        cap('1/3 was the first, found in 1982 by Tsui, Störmer and Gossard. Others followed.',w*win(t,Q('f2')+2.6,B['f2']+.2),965,30)
    if t>B['f2']-.5:
        w=e01(t,B['f2']-.4,B['f2']+.4)*(1-e01(t,DUR-1.6,DUR-.3));a=Q('f3',2);ks=[1.,e01(t,a+.0,a+.4),e01(t,a+.6,a+1.)];cam=Cam(kf(t,(B['f2'],(-1.0,1.6,2.6)),(a,(-.3,2.2,2.8)),(DUR,(.5,3.0,3.5))),kf(t,(B['f2'],(-.4,0,.3)),(a,(0,0,.15)),(DUR,(.1,-.15,.0))),39);C.draw(flat,cam,w,t,amb=.6,prof=prof(ks),pg=1.);lanedots(cam,t,ks,k=w)
        for i,tt in enumerate((a-.5,a+.1,a+.7)):
            k=w*win(t,tt,Q('f4')-.1,.3,.5);text(str(i+1),960+(i-1)*150,190,96,'im',tCY,k,'m')
        text('The Quantum Hall Effect',960,930,84,'cb',tW,win(t,Q('f4',1,1)+1.2,DUR-.5,.9,.8),'m')
SCN=[(s_a,0,B['a4']+.5),(s_b,B['a4']-.5,B['b2']+.5),(s_c,B['b2']-.5,B['c5']+.6),(s_d,B['c5']-.6,B['d2']+.5),(s_d3,B['d2']-.5,B['d3']+1.2),(s_e1,B['d3'],B['e1']+.5),(s_e2,B['e1']-.5,B['e4']+.5),(s_e5,B['e4']-.5,B['e5']+.6),(s_f,B['e5']-.6,DUR)]
F0a,F1a=getflow('0a',T3,lambda t:E0,210,1),getflow('1a',T3,E3,190,2);F0b,F1b=getflow('0b',T5,lambda t:E0,210,3),getflow('1b',T5,E5,260,4)
def frame(t,seed=0):
    fb.use();ctx.clear(0,0,0,0);add()
    for f,a,b in SCN:
        if a<=t<=b: add();f(t)
    add();finish(seed,fade=1.,bk=.06,expo=.95);flush()
