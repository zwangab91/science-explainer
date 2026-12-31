from gfx2 import *
import zg,stream,os
from functools import lru_cache
tW=(.95,.96,.98);tG=(.66,.71,.78);tA=(1.,.72,.40);tB=(.52,.78,1.);WA=np.array([1.,.44,.08]);WB=np.array([.10,.52,1.])
L_=lambda f:lru_cache(None)(f)
@L_
def NS():return Field('sim/ns.bin',.08)
@L_
def SR():return Field('sim/st.bin',.08)
@L_
def SRD():return Field('sim/srd.bin',.22,sm=1.6,tav=2)
@L_
def FHP():return Field('sim/fhp.bin',.22,.3451,sm=1.6,tav=1)
@L_
def HON():return Field('sim/honey.bin',.002)
P_=json.load(open('par.json')) # times chosen from the runs
DW=(120,)
@L_
def DyeA():return Dye('A',FHP(),P_['A0'],1.15,int(16*30),seed=1)
@L_
def DyeB():return Dye('B',SRD(),P_['B0'],1.15,int(6*30),seed=2)
@L_
def Dye3(n):
    F={'a':FHP,'b':SRD,'n':NS}[n]();return Dye('3'+n,F,P_['3'+n],1.15,int(14.5*30),seed=3)
@L_
def DyeW():return Dye('W',NS(),P_['3n'],1.15,int(15*30),seed=5,rel=.8,band=.13,per=40)
@L_
def DyeH():
    class S: # steady honey flow
        d=HON();g=d.vel(1e9)
        def vel(s,t):return s.g
        def samp(s,V,P):return s.d.samp(V,P)
    return Dye('H',S(),0,1.15,int(15*30),pre=26,seed=6,rel=.8,band=.13,per=40)
def cap(s,t,a,b,y=1010,sz=30,col=tG,f='i',x=960,anc='m'): text(s,x,y,sz,f,col,win(t,a,b,.5,.5),anc)
def dark(k=1.):
    band(0,0,1920,1080,(.0025,.0045,.0095),k)
# ---------------------------------------------------------------- stream
@L_
def flecks():
    """foam flecks carried by the computed stream: 260 drifting in from upstream, the rest shed from the sides of the post"""
    import os
    if not os.path.exists('cache/fleck.npz'):
        r=np.random.default_rng(4);F=SR();n=60*30;N=2200;up=np.arange(N)<260
        def new(m,u):
            sg=np.where(r.random(m)<.5,1.,-1.);return np.where(u[:,None],np.stack([np.full(m,-3.3),r.uniform(-3.5,3.5,m)],1),np.stack([r.uniform(-.1,.1,m),sg*(.57+abs(r.normal(0,.05,m)))],1))
        X=new(N,up);X[up,0]=r.uniform(-3.3,10,up.sum());st=r.integers(0,300,N);st[up]=0;out=[];dt=RS/30
        for i in range(-420,n):
            t=P_['S0']+i*dt;V=F.vel(t);on=(i+420)>=st;Y=X[on];a=F.samp(V,Y);X[on]=Y+dt*F.samp(V,Y+a*dt/2)+r.normal(0,.0012,Y.shape);b=(X[:,0]>9.6)|(np.hypot(*X.T)<.5);X[b]=new(b.sum(),up[b]);X[:,1]=(X[:,1]+3.5)%7-3.5
            if i>=0:out.append(X.astype('f4'))
        np.savez('cache/fleck.npz',X=np.array(out))
    return np.load('cache/fleck.npz')['X']
RS=.62
_fs=np.random.default_rng(2).lognormal(0,.4,2200)*.0125
def river(ts,c,foam=1.):
    """ts seconds of stream time"""
    stream.water(SR(),P_['S0']+ts*RS,c,ts*RS+20.)
    X=flecks()[int(np.clip(ts*30,0,60*30-1))].astype(float);P=np.concatenate([X,np.zeros((len(X),1))],1)
    v=P-c.pos;ok=((v@c.R[2])>.5)&(X[:,0]>-3)&(X[:,0]<9.4)
    d=v/np.linalg.norm(v,axis=1,keepdims=True);a=(d[:,:2]**2).sum(1);b=(c.pos[None,:2]*d[:,:2]).sum(1);cc=(c.pos[:2]**2).sum()-.25;D=b*b-a*cc;s=(-b-np.sqrt(np.maximum(D,0)))/a;hid=(D>0)&(s>0)&(s<np.linalg.norm(v,axis=1))&((c.pos[2]+d[:,2]*s)<1.5)
    e=c.pos[None,:2]+d[:,:2]*((1.5-c.pos[2])/d[:,2])[:,None];hid|=(np.hypot(*e.T)<.5)&(c.pos[2]>1.5)
    ok&=~hid;xy,z=c(P);R=c.f*_fs/z;R=np.where(R>5,5+(R-5)*.35,R);th=np.arange(len(X))*2.4
    fd=np.where(np.arange(len(X))<260,.6,.85)*ss(-3,-2.4,X[:,0])*(1-ss(8.6,9.4,X[:,0]))
    for j in range(3):
        o=np.stack([np.cos(th+j*2.1),np.sin(th+j*2.1)*.55],1)*R[:,None]*.75
        q=ok;dots((xy+o)[q],(R*(.9-.2*j))[q],np.array([[.62,.64,.62]])*(foam*.62*fd[q])[:,None],3,(foam*.62*fd)[q])
def rcam(p,g,fov=36):return Cam(p,g,fov,(0,0,1))
# ---------------------------------------------------------------- molecules
@L_
def MD():
    z=np.load('sim/md.npz');P=z['P'];b=z['b'];n=P.shape[1]//3;P=P.reshape(len(P),n,3,3)
    # unwrap to first frame, wrap whole molecules by oxygen
    o=np.floor(P[:1,:,:1]/b)*b;return P-o,b
def mdframe(tm):
    P,b=MD();f=np.clip(tm,0,len(P)-1.001);i=int(f);f-=i;return P[i]*(1-f)+P[i+1]*f
MR=.5*30/30 # md frames (0.01 ps) per film frame
def molshot(t,ta,k=1.,z0=0.,ofs=(0,0),rect=None,fov=52):
    P=mdframe((t-ta)*13);b=MD()[1];u=t-ta;P=P-[b[0]/2,b[1]/2,0]
    c=Cam((.10*np.sin(u*.5),.05*u*.3,-.95+.10*u),(0,0,1.2),fov,(0,1,0))
    mols(P,c,k,(.9,3.1),1.5,15.,.8,ofs,rect)
# ---------------------------------------------------------------- world A close-up
CX6=np.array([1,.5,-.5,-1,-.5,.5,0]);CY6=np.array([0,1,1,0,-1,-1,0])*3**.5/2
@L_
def zA():return np.memmap('cache/zA.bin','u1','r'),json.load(open('cache/ixA.json'))
@L_
def zB():
    b=open('cache/zB.bin','rb').read();ix=json.load(open('cache/ixB.json'));o=[];p=0
    for l in open('cache/schB').read().split('\n'):
        s,m,bb,x,y,nx,ny=l.split()
        o.append(p);p+=4+16*int(np.frombuffer(b,'i4',1,p)[0]) if m=='0' else int(nx)*int(ny)*12
    return b,ix,o,open('cache/schB').read().split('\n')
def dcol(cx,cy):
    a=(cx*.8+cy*.6);return a
def latA(t,k,V=None,cam=None,trail=1.):
    m,ix=zA();f=int(round(t*30));key=f'{f}_0'
    if key not in ix or k<=.003:return
    s=np.array(m[ix[key]:ix[key]+180*140]).reshape(140,180);fr=zg.nA[f-zg.fA[0]]%1.;fr=float(ss(0,1,fr)*.35+fr*.65)
    j,i=np.mgrid[0:140,0:180];gy=j+zg.c0y-70;gx=i+zg.c0x-90+.5*(gy&1)
    if cam is None: w=1/zg.D1
    # lattice
    ox,oy=(zg.CX+3.5)*zg.D1,zg.H1/2*zg.s3
    X=gx-ox;Y=gy*zg.s3-oy
    if cam is not None:
        r=np.hypot(X,Y*1.1)<44
        E=[]
        for d in(0,1,2):
            a=np.stack([X[r],Y[r]],1);E.append(np.stack([a,a+[CX6[d],CY6[d]]],1))
        E=np.concatenate(E);p3=np.concatenate([E,np.full(E.shape[:2]+(1,),-.0)],-1);xy,z=cam(p3.reshape(-1,3));xy=xy.reshape(-1,2,2);z=z.reshape(-1,2).mean(1);fg=np.exp(-np.maximum(z-20,0)/14)
        line(np.stack([xy[:,0],(xy[:,0]+xy[:,1])/2,xy[:,1]],1),(np.array([.045,.075,.12])*(k*fg)[:,None])[:,None],np.full((len(xy),3),1.))
        dots(*[xy[:,0]],cam.f*.07/z,np.array([.10,.16,.24])*(k*fg)[:,None],3)
        for b in range(7):
            o=(s>>b&1)>0;o&=r
            x=X[o]+CX6[b]*fr-CY6[b]*.13*np.sin(np.pi*fr)*(b<6);y=Y[o]+CY6[b]*fr+CX6[b]*.13*np.sin(np.pi*fr)*(b<6)
            yield_=np.stack([x,y,np.full(len(x),.27)],1);LAT.append((yield_,b))
    else:
        r=(abs(X/zg.D1)<V.k**-1*990)&(abs(Y/zg.D1)<V.k**-1*560)
        for b in range(7):
            o=((s>>b&1)>0)&r;x=(X[o]+CX6[b]*fr)/zg.D1+zg.CX;y=(Y[o]+CY6[b]*fr)/zg.D1;R=max(1.6,V.k/zg.D1*.2)
            dots(V(x,y),R,(dirc(b)*k*1.0)[None],3,k)
LAT=[]
def dirc(b):
    if b==6:return np.array([.62,.66,.72])
    s=CX6[b];return np.array([1.,.42,.10])*(max(-s,0)*.8+.2*(s<0))+np.array([.10,.50,1.])*(max(s,0)*.8+.2*(s>0))
def world(cam,k,focus,ap=.7):
    if not LAT:return
    P=np.concatenate([a for a,_ in LAT]);c=np.concatenate([np.tile(dirc(b),(len(a),1)) for a,b in LAT]);LAT.clear()
    z=(P-cam.pos)@cam.R[2];fg=np.exp(-np.maximum(z-20,0)/14);balls(cam,P,.27,c*(.35+.65*fg)[:,None],k*np.clip(fg*1.6,0,1),focus=focus,ap=ap)
def levelA(t,b,k,V):
    m,ix=zA();key=f'{int(round(t*30))}_{b}'
    if key not in ix or k<=.003:return
    nx,ny=[(a[3],a[4]) for a in zg.LA if a[0]==b][0];d=np.frombuffer(bytes(m[ix[key]:ix[key]+nx*ny*12]),'f4').reshape(ny,nx,3);x0=zg.c0x-nx*b//2 if b<64 else 0;y0=zg.c0y-ny*b//2
    field_(d[...,1]/.22-1,d[...,2]/.22,(x0/zg.D1-3.5),((y0-zg.H1/2)*zg.s3/zg.D1),b/zg.D1,b*zg.s3/zg.D1,k,V,d[...,0]>1)
@L_
def tileAll():
    # {frame: tiles}; kept in cache/ so the last render step does not need the 2.6 GB simulation file
    f='cache/tileA.npz'
    if not os.path.exists(f):
        F=np.arange(int((T('b5')-1)*30),int((T('b5',2)+2)*30));np.savez(f,f=F,d=np.array([tileA_(int(x)/30) for x in F]))
    z=np.load(f);return dict(zip(z['f'].tolist(),z['d']))
def tileA(t):return tileAll()[int(round(t*30))]
def tileA_(t):
    # 64-point tiles read from the coarse record of the same run, at the dye's clock
    F=FHP();b=64;nx,ny=44,28;x=-3.5+(np.arange(nx)[:,None]+(np.arange(4)+.5)/4).ravel()*b/zg.D1;y=((zg.c0y-ny*b//2-zg.H1/2)+(np.arange(ny)[:,None]+(np.arange(4)+.5)/4).ravel()*b)*zg.s3/zg.D1
    X,Y=np.meshgrid(x,y);V=F.vel(P_['A0']+(t-(T('b5')+.6))*1.15);return F.samp(V,np.stack([X.ravel(),Y.ravel()],1)).reshape(ny,4,nx,4,2).mean((1,3))
def levelAc(t,k,V):
    m,ix=zA();e=zg.fA[-1]/30;w=ss(e-1.,e-.05,t);f=min(int(round(t*30)),zg.fA[-1]);nx,ny=44,28;o=ix[f'{f}_64'];d=np.frombuffer(bytes(m[o:o+nx*ny*12]),'f4').reshape(ny,nx,3);u=np.stack([d[...,1]/.22,d[...,2]/.22],-1)
    if w>0:u=u*(1-w)+tileA(t)*w
    field_(u[...,0]-1,u[...,1],-3.5,((zg.c0y-ny*32-zg.H1/2)*zg.s3/zg.D1),64/zg.D1,64*zg.s3/zg.D1,k,V,d[...,0]>1)
def field_(u,v,x0,y0,bx,by,k,V,ok):
    ny,nx=u.shape;v=np.where(ok,v,0);tiles(V,v,x0,y0,bx,by,k,1.35,.05)
    x=x0+(np.arange(nx)+.5)*bx;y=y0+(np.arange(ny)+.5)*by;X,Y=np.meshgrid(x,y);r=(abs(X-V.cx)<1000/V.k)&(abs(Y-V.cy)<580/V.k)&ok&(X>-3.2)
    S=bx*V.k*1.25;p=V(X[r],Y[r]);d=np.stack([u[r],-v[r]],1)*S;ln=np.hypot(*d.T);d*=np.minimum(1,S*1.0/np.maximum(ln,1e-6))[:,None]
    arrows(p,d,np.array([.93,.95,1.])*.9,max(1.,S*.035),k,S*.24,1.2)
def srdB(t,k,V):
    b,ix,o,sc=zB();f=int(round(t*30));key=f'{f}_0'
    if key not in ix or k<=.003:return
    p=o[ix[key]];n=int(np.frombuffer(b,'i4',1,p)[0]);d=np.frombuffer(b,'f4',4*n,p+4).reshape(n,4);fr=zg.nB[f-zg.fB[0]]%1.
    x=(d[:,0]+d[:,2]*fr)/zg.D2-3.5;y=(d[:,1]+d[:,3]*fr-245)/zg.D2;R=np.maximum(1.5,V.k/zg.D2*.085)
    r=(abs(x-V.cx)<1000/V.k)&(abs(y-V.cy)<570/V.k);a=np.clip((d[r,2])/1.3,-1,1)[:,None];c=np.array([.80,.84,.9])*(1-abs(a))+np.maximum(a,0)*[.10,.50,1.]+np.maximum(-a,0)*[1.,.42,.10]
    P=V(x[r],y[r]);sp=d[r,2:]*[1,-1]*V.k/zg.D2*.30
    if R>4: line(np.stack([P-sp,P-sp*.5,P],1),(c*.30*k)[:,None],np.array([.5,R*.45,R*.8]))
    dots(P,R,c*k,3,k);
    if R>4: dots(P-R*.3,R*.55,np.full((len(P),3),.35*k),2)
def levelB(t,b,k,V):
    B,ix,o,sc=zB();key=f'{int(round(t*30))}_{b}'
    if key not in ix or k<=.003:return
    i=ix[key];_,_,_,x0,y0,nx,ny=sc[i].split();nx,ny=int(nx),int(ny);x0,y0=float(x0),float(y0);d=np.frombuffer(B,'f4',nx*ny*3,o[i]).reshape(ny,nx,3)
    field_(d[...,1]/.22-1,d[...,2]/.22,x0/zg.D2-3.5,(y0-245)/zg.D2,b/zg.D2,b/zg.D2,k,V,d[...,0]>b*b*8)
# ================================================================ scenes
T=lambda a,i=0,e=0:q(a,i,e)
def s_open(t):
    e=T('a2',1)-.1
    if t<e+.6:
        u=ss(T('a2')-.6,e+.6,t);c=rcam(kf(t,(0,(3.6,-7.4,5.2)),(T('a2'),(3.2,-6.3,4.7)),(e+.6,(2.7,-1.1,.55))),kf(t,(0,(2.6,.3,-.2)),(T('a2'),(2.5,.2,-.2)),(e+.6,(2.75,.4,-.3))));river(t,c)
    if t<6.2:
        a=win(t,.5,5.9,.8,.9);text('Renormalization',1130,205,138,'cb',tW,a,'m',1.);text('why we can ignore atoms',1130,292,46,'ci',(.9,.94,.98),a,'m',1.)
    k=ss(e-.1,e+.6,t)*(1-ss(T('a3')-.5,T('a3')+.1,t))
    if k>.002: molshot(t,e-.5,k)
    if t>T('a3')-.55 and t<T('b1'):
        k2=ss(T('a3')-.5,T('a3')+.1,t)
        if k2<1: dark(0)
        c=rcam(kf(t,(T('a3')-.6,(3.9,-6.6,6.3)),(T('b1'),(2.6,-5.6,7.6))),(2.6,.35,-.2))
        if k2>=1: river(t,c)
        else:
            river(t,c);band(0,0,1920,1080,(0,0,0),1-k2)
            molshot(t,e-.5,1-k2)
        a=win(t,T('a3',3),T('a4')-.1,.5,.5)
        if a>0:
            for i,(nm,v,x,ti) in enumerate([('HOW HEAVY','1 kg per litre',640,T('a3',4)),('HOW STICKY','1 mPa·s (viscosity)',1280,T('a3',4)+.9)]):
                b=a*ss(ti-.15,ti+.35,t);panel(x-230,800,460,150,b*.85);text(nm,x,862,34,'ib',tW,b,'m',3);text(v,x,912,29,'i',tB,b,'m')
        ti=T('a4',0,1)
        a=win(t,ti+.45,T('b1')-.35,.7,.6);band(0,0,1920,1080,(0,.004,.01),.42*a)
        text('Why can we ignore atoms?',1130,215,104,'cb',tW,a,'m',1.)
    cap('Computed flow. Surface ripples exaggerated.',t,1.2,5.6,1030,24,(.86,.9,.94))
def panel(x,y,w,h,a): band(x,y,w,h,(.008,.014,.026),a)
def s_lat(t):
    e=T('b3',0)-.3;k=1.;dark()
    if t<e+1.3:
        k=1-ss(e+.3,e+1.3,t);h=kf(t,(T('b1')-.4,9.5),(e,12.5),(e+1.3,24.));y=kf(t,(T('b1')-.4,-13.),(e,-11.),(e+1.3,-.4))
        c=Cam((-2.2+.32*(t-T('b1'))*(1-ss(e,e+1.3,t)),y,h),(kf(t,(T('b1'),-1.),(e+1.3,0.)),kf(t,(T('b1'),.6),(e+1.3,0.)),0),kf(t,(e,42),(e+1.3,25)),(0,1,.0) if y>-2 else (0,0,1))
        for _ in latA(t,k,None,c) or ():pass
        world(c,k,np.linalg.norm(c.pos-[0,.5,0]))
    V=View(zg.CX,0,zg.wA(t));k0=ss(e+.4,e+1.3,t)*(1-ss(T('b3',1)+1.6,T('b3',2)+.3,t)*.86)*(1-ss(T('b3',3)-.1,T('b3',3)+.5,t))
    if k0>.003:
        for _ in latA(t,k0,V) or ():pass
    a4=ss(T('b3',1)+1.3,T('b3',2)+.2,t)*(1-ss(T('b3',3)+.45,T('b3',3)+1.,t));a16=ss(T('b3',3)+.35,T('b3',3)+.9,t)*(1-ss(T('b3',4)+.45,T('b3',4)+1.,t));a64=ss(T('b3',4)+.35,T('b3',4)+.9,t)
    levelA(t,4,a4,V);levelA(t,16,a16,V);levelA(t,64,a64,V)
    if t>T('b4',1):disc(V,1)
    y=60
    for s,a in(('each arrow: the average over 16 grid points',a4),('256 grid points',a16),('4,096 grid points',a64*(1-ss(T('b5')-.4,T('b5'),t)))):
        if a>.01: panel(960-330,1002,660,54,a*.6);text(s,960,1040,29,'im',tW,a,'m')
    a=win(t,T('b3',2)+.6,T('b4',1)+1.2);panel(560,24,800,54,a*.6);text('average drift removed · gold: moving up · blue: moving down',960,60,25,'i',tW,a*.95,'m')
    panel(620,1002,680,54,.5*win(t,T('b1',1),T('b1',3),.5,.5));cap('A real simulation: 4.6 million grid points',t,T('b1',1),T('b1',3),1040,27)
def s_dye(t):
    # hand over from arrows to dye, world A
    dark();V=View(zg.CX,0,zg.FULL);t0=T('b5',2)-.2;k=1-ss(t0,t0+1.6,t)
    if k>.003:levelAc(t,k,V)
    f=int((t-(T('b5')+.6))*30);grow=ss(t0,t0+1.4,t)*(1-.35*ss(T('c1')-.2,T('c1')+.5,t));
    DyeA().draw(V,f,grow);disc(V)
    cap('fake water no. 1: dots on a grid',t,T('b6'),T('c1',1)-.3,1035,30,tW)
def s_srd(t):
    dark();V=View(zg.CX,0,zg.wB(t));z=T('c1',4);a=ss(zg.B0,zg.B0+.6,t);srdB(t,a*(1-ss(z+.95,z+1.45,t)*1.),V)
    k2=ss(z+.75,z+1.1,t)*(1-ss(z+1.45,z+1.75,t));k8=ss(z+1.4,z+1.75,t)*(1-ss(z+2.25,z+2.55,t));k24=ss(z+2.2,z+2.55,t)*(1-ss(z+3.1,z+4.,t))
    levelB(t,2,k2,V);levelB(t,8,k8,V);levelB(t,24,k24,V)
    if t>z+3.: DyeB().draw(V,(t-(z+3.))*30,ss(z+3.1,z+4.,t))
    if t>z+1.6:disc(V)
    panel(700,1000,520,54,.6*win(t,T('c1',2),T('c1',4)-.1,.5,.5));cap('fake water no. 2: free-flying dots',t,T('c1',2),T('c1',4)-.1,1035,30,tW)
    if t<zg.B0+.7:pass
def probe(F,t):return F
@L_
def traces():
    if os.path.exists('cache/traces.npz'):return dict(np.load('cache/traces.npz'))
    o={}
    for n,F in(('a',FHP()),('b',SRD()),('n',NS())):
        r=[]
        for i in range(int(14.5*10)+1):
            V=F.vel(P_['3'+n]+(i/10-0)*1.15);y,x=np.mgrid[-.12:.13:.06,1.9:2.11:.05];r.append(F.samp(V,np.stack([x.ravel(),y.ravel()],1))[:,1].mean())
        o[n]=np.array(r)
    np.savez('cache/traces.npz',**o)
    return o
def s_three(t):
    ta=T('c2',1)-.3;dark();sb=1-ss(T('c2',2)-.35,T('c2',2)+.1,t);sp=ss(T('c2',2)+.05,T('c2',2)+.75,t);lo=ss(T('c3')-.2,T('c3')+.7,t);f=(t-ta)*30
    if sb>0:
        V=View(zg.CX,0,zg.FULL);fb.use();Dye3('n').draw(V,f,sb);disc(V,sb);cap("the textbook equation for water (Navier–Stokes, 1840s)",t,ta+.3,T('c2',2)-.1,1035,30,tW)
    if sp>0:
        Wp,Hp=590,332;y0=int(150-60*lo)
        for i,(n,s) in enumerate((('a','fake water no. 1'),('b','fake water no. 2'),('n','real water’s equation'))):
            x0=45+i*620;V=View(zg.CX,0,zg.FULL,x0+Wp/2,y0+Hp/2,Wp);fb.scissor=(x0,1080-y0-Hp,Wp,Hp);band(x0,y0,Wp,Hp,(.006,.011,.021),sp);Dye3(n).draw(V,f,sp*1.0,3.);disc(V,sp);fb.scissor=None
            text(s,x0+Wp/2,y0-22,29,'im',tW,sp,'m')
            # rhythm traces
            k=sp*(1-lo)
            if k>.003:
                tr=traces()[n];m=int(np.clip((t-ta)*10,2,len(tr)));xs=x0+np.arange(m)/10*Wp/((T('c3')+.6)-ta);line(np.stack([xs,730-tr[:m]*122],1),np.array([.55,.85,1.])*k*.9,2.);line(np.array([[x0,730],[x0+Wp/2,730],[x0+Wp,730]],float),np.array([.06,.09,.13])*k,1.);dots([[xs[-1],730-tr[m-1]*122]],14,np.array([.6,.85,1.])*k)
                text('sideways push behind the post',x0+Wp/2,880,25,'i',tG,k,'m');text(f"{P_['St'+n]:.2f} swings while the stream",x0+Wp/2,935,27,'i',tW,k*ss(T('c2',2)+.8,T('c2',2)+1.4,t),'m');text('Computed flat (two-dimensional) flows. No. 1’s clock is corrected for a known flaw of the grid.' if i==1 else '',x0+Wp/2,1040,23,'i',tG,k*ss(T('c2',2)+.8,T('c2',2)+1.4,t),'m');text('crosses one post width',x0+Wp/2,970,27,'i',tW,k*ss(T('c2',2)+.8,T('c2',2)+1.4,t),'m')
            if lo>.003:
                y1=600;H1=360;sc=(x0,1080-y1-H1,Wp,H1);cx,cy=x0+Wp/2,y1+H1/2;band(x0,y1,Wp,H1,(.005,.009,.018),lo)
                fb.scissor=sc
                if n=='a':
                    t2=zg.fA[0]/30+3+(t-T('c3'));VV=View(zg.CX,0,15/zg.D1,cx,cy,Wp);gridlines(VV,lo);[None for _ in latA(round(t2*30)/30,lo,VV) or ()]
                if n=='b':
                    t2=zg.B0+1+(t-T('c3'));srdB(round(t2*30)/30,lo,View(zg.CX,0,8/zg.D2,cx,cy,Wp))
                fb.scissor=None
                if n=='n':molshot(t,T('c3')-1.,lo,ofs=(cx/960-1,1-cy/540),rect=sc,fov=75)
                line(np.array([[cx,y0+Hp+14],[cx,y0+Hp+40],[cx,y1-14]],float),np.array([.3,.4,.5])*lo,1.5)
                text('zoom out',cx+18,(y0+Hp+y1)/2+9,25,'i',tG,lo,'l')
def gridlines(V,k):
    j,i=np.mgrid[-6:7,-10:11];
    for d in range(3):
        gy=j+0;gx=i+.5*((gy+zg.c0y)&1)-(zg.CX+3.5)*zg.D1%1.;a=np.stack([gx,gy*zg.s3],-1).reshape(-1,2)
        a[:,0]+=0;b=a+[CX6[d],CY6[d]];p=V(a[:,0]/zg.D1+zg.CX,a[:,1]/zg.D1);e=V(b[:,0]/zg.D1+zg.CX,b[:,1]/zg.D1);line(np.stack([p,(p+e)/2,e],1),np.array([.05,.08,.13])*k,1.)
# -------- averaging
@L_
def rnd():return np.random.default_rng(12).normal(0,1,(400,3,2))
def s_filter(t):
    dark();a=ss(T('d1')-.1,T('d1')+.5,t);z=T('d1',2);k0=1-ss(T('d1',3)-.5,T('d1',3)+.1,t)
    r=np.random.default_rng(77)
    # field of jiggling arrows that sum to nearly nothing
    if k0>.003:
        n=100;gx,gy=np.meshgrid(np.arange(10),np.arange(10));px=360+gx.ravel()*66;py=205+gy.ravel()*66;tick=(t-T('d1'))*3;i=int(tick);u=ss(0,.45,tick-i)
        G=lambda i:np.random.default_rng(1000+i).normal(0,1,(n,2));d=G(i)*(1-u)+G(i+1)*u;d-=0
        arrows(np.stack([px,py],1),d*[1,1]*26,np.where(d[:,:1]>0,WB*.9,WA*.9),2.6,a*k0,13)
        k=ss(z-.2,z+.4,t)*k0;m=d.mean(0);line(np.array([[1050,502],[1100,502],[1150,502]],float),np.array([.4,.5,.6])*k,2.);arrows([[1150,502]],[[40,0]],[.4,.5,.6],2.6,k,16)
        C=(1430,502);ring(C,150,k);arrows([np.array(C)+m*26*2/2],[m*26*2],np.array([1,1,1.]),4.,k,18,.5);dots([C],9,np.array([.9,.95,1.])*k,3,k);text('100 random jiggles',657,905,30,'i',tW,a*k0,'m');text('their average',1430,730,30,'i',tW,k,'m');text('shown twice as large',1430,768,23,'i',tG,k,'m')
    k1=ss(T('d1',3)-.2,T('d1',3)+.4,t)
    if k1>.003:
        tick=(t-T('d1',3))*3.4;i=int(max(tick,0));u=ss(0,.5,tick-i);d=rnd()[i%400]*(1-u)+rnd()[(i+1)%400]*u
        for j,(nm,sg,ti) in enumerate((('1 dot',1.,T('d1',3)-.2),('average of 100',.1,T('d1',3)+.9),('average of 1,000,000',.001,T('d1',4)+.3))):
            k=k1*ss(ti,ti+.5,t);C=np.array([400+j*560,500.]);ring(C,215,k)
            hist=np.array([rnd()[(i-h)%400,j] for h in range(24)])*sg*88;dots(C+hist,5,np.array([.12,.3,.5])*k*np.linspace(1,.1,24)[:,None],3)
            v=d[j]*sg*88;arrows([C+v/2],[v],np.array([1.,1.,1.]),5.,k,24,.5);dots([C],9,np.array([.9,.95,1.])*k,3,k)
            text(nm,C[0],790,34,'im',tW,k,'m');text(('full jitter','10 times smaller','1,000 times smaller')[j],C[0],838,29,'i',(tA,tB,tB)[j],k,'m')
def ring(C,R,k):
    a=np.linspace(0,2*np.pi,90);line(np.stack([C[0]+R*np.cos(a),C[1]+R*np.sin(a)],1),np.array([.10,.15,.22])*k,1.5)
# -------- collisions: exact elastic hard discs
@L_
def coll(seed=None):
    r=np.random.default_rng(P_.get('cseed',3) if seed is None else seed);n=7;best=None
    a=np.arange(n)*2*np.pi/n+.3+r.normal(0,.25,n);X=np.stack([np.cos(a),np.sin(a)],1)*np.linspace(1.6,7.5,n)[r.permutation(n)][:,None];V=-X/np.linalg.norm(X,axis=1,keepdims=True)*r.uniform(.8,1.35,(n,1))+r.normal(0,.1,(n,2))+[.22,.08];Rr=.62;out=[];dt=1/2400;hits=[]
    for i in range(int(10.5*2400)):
        X=X+V*dt
        for p in range(n):
            for s in range(p):
                d=X[p]-X[s];l=np.hypot(*d)
                if l<2*Rr:
                    e=d/l;w=(V[p]-V[s])@e
                    if w<0:V[p]-=w*e;V[s]+=w*e;hits.append(i/2400)
        # soft bowl keeps them together would change the total, so none is used
        if i%80==0:out.append(np.concatenate([X,V],1).copy())
    return np.array(out),hits
def s_coll(t):
    dark();O,h=coll();u=(t-T('d2',1)+1.2)*.62*30;u=float(np.clip(u,0,len(O)-1.01));i=int(u);S=O[i]*(1-(u-i))+O[i+1]*(u-i);V=O[int(u+.5)][:,2:];X=S[:,:2];k=ss(T('d2')-.1,T('d2')+.5,t);n=len(X)
    cm=X.mean(0)*.0+O[:,:,:2].mean(1)[i]*.8;sc=66.;p=np.array([600,520])+(X-cm)*sc*[1,-1]
    C=[np.array(c) for c in((1.,.42,.08),(.12,.55,1.),(.95,.75,.15),(.25,.85,.75),(.85,.35,.55),(.6,.55,1.),(.75,.8,.85))]
    c3=Cam((0,0,30),(0,0,0),2*np.degrees(np.arctan(540/sc/30)),(0,1,0))
    P=np.stack([(p[:,0]-960)/sc,(540-p[:,1])/sc,np.zeros(n)],1);fd=k*(1-ss(500,700,np.abs(p[:,1]-520)));m=p[:,0]<1130
    balls(c3,P[m],.62,np.array(C)[m],fd[m]);arrows((p+V*[1,-1]*62*.5)[m],(V*[1,-1]*62)[m],np.array([.97,.98,1.]),4.2,fd[m],20)
    k2=ss(T('d2',1)-.1,T('d2',1)+.6,t);A=np.array([1240,600.]);s=105
    for j in range(n):
        e=A+V[j]*[1,-1]*s;arrows([(A+e)/2],[e-A],C[j],4.5,k2,20);A=e
    B=np.array([1240,600.]);dots([B],9,np.array([.9,.95,1.])*k2,3,k2);D=V.sum(0)*[1,-1]*s
    ti=T('d2',1)+.5;k3=ss(ti,ti+.6,t)*k2;arrows([B+D/2+[0,0]],[D],np.array([1.,1.,1.]),8.,k3,34);
    text('each dot’s push, laid end to end',1400,965,28,'i',tG,k2*(1-ss(T('d2',5)-.2,T('d2',5)+.2,t)),'m');text('the total never changes',1400,1010,32,'im',tW,k3*(1-ss(T('d2',5)-.2,T('d2',5)+.2,t)),'m')
    a=ss(T('d2',5)-.1,T('d2',5)+.5,t)
    if a>0:
        band(0,0,1920,1080,(.0025,.0045,.0095),a*.93);text('how much stuff',620,560,66,'c',tW,a,'m');text('where it is going',1300,560,66,'c',tW,a*ss(T('d2',5)+1.,T('d2',5)+1.5,t),'m');text('(and energy)',1300,640,28,'i',tG,a*ss(T('d2',5)+1.4,T('d2',5)+1.9,t),'m')
def s_honey(t):
    dark();k=ss(T('d3')-.1,T('d3')+.5,t);h=ss(T('d3',3)+.2,T('d3',3)+2.2,t);f=(t-T('d3'))*30
    k0=k*(1-ss(T('d3',2)-.3,T('d3',2)+.2,t))
    if k0>.002:molshot(t,T('d3')-1.,k0)
    k=ss(T('d3',2)-.2,T('d3',2)+.4,t)
    if k<=0:return
    Wp,Hp=890,500
    for i,(n,D) in enumerate((('water',DyeW),('honey',DyeH))):
        a=k if i==0 else ss(T('d3',3)-.1,T('d3',3)+.5,t);x0=50+i*930;y0=110;V=View(zg.CX,0,zg.FULL,x0+Wp/2,y0+Hp/2,Wp);fb.scissor=(x0,1080-y0-Hp,Wp,Hp);band(x0,y0,Wp,Hp,(.006,.011,.021),a);D().draw(V,f,a*(.62 if i==0 else .42),3.4);disc(V,a);fb.scissor=None
        text(n,x0+Wp/2,80,38,'im',tW,a,'m',1)
        for j,(nm,v,fr) in enumerate((('heavy',('1.0 kg per litre','1.4 kg per litre')[i],(.40,.56)[i]),('sticky',('1','about 10,000 times more')[i],(.06,.06+.86*h)[i]))):
            y=700+j*130;text(nm,x0+90,y+12,30,'i',tG,a,'l');X=x0+250;L=560;line(np.array([[X,y],[X+L/2,y],[X+L,y]],float),np.array([.07,.10,.15])*a,5.);line(np.array([[X,y],[X+L*fr/2,y],[X+L*fr,y]],float),(WB if i==0 else WA)*a*.9,5.);dots([[X+L*fr,y]],17,(WB if i==0 else WA)*a,3,a);text(v,X,y+48,27,'i',tW,a*(1 if j==0 or i==0 else ss(.5,1,h)),'l')
    text('Same post, same speed. Stickiness bar is not to scale.',960,1040,24,'i',tG,ss(T('d3',4),T('d3',4)+.6,t),'m')
# -------- renormalization ladder, using world B
def s_rg(t):
    dark();a=ss(T('e1')-.1,T('e1')+.5,t);t2=round((zg.B0+1.5+(t-T('e1'))*.7)*30)/30
    z1,n1,z2,nm=T('e1',1),T('e1',2),T('e1',3),T('e1',4);R=(110,130,820,820);cx,cy=520,540
    w=np.exp(kf(t,(z1,np.log(7.)),(z1+.9,np.log(26.)),(z2,np.log(26.)),(z2+1.0,np.log(104.)),(nm+.4,np.log(104.)),(nm+1.6,np.log(330.))))/zg.D2
    V=View(zg.CX,0,w,cx,cy,820);fb.scissor=(R[0],1080-R[1]-R[3],R[2],R[3]);band(*R,(.005,.009,.018),a);k0=1-ss(z1+.3,z1+.9,t);srdB(t2,a*k0,V)
    B2=rgf(t)
    for b,k in((2,ss(z1+.3,z1+.9,t)*(1-ss(z2+.3,z2+.9,t))),(8,ss(z2+.3,z2+.9,t)*(1-ss(nm+.8,nm+1.4,t))),(24,ss(nm+.8,nm+1.4,t))):
        if k>.003:levelrg(B2,b,k,V)
    fb.scissor=None
    text('fake water no. 2',520,1000,26,'i',tG,a,'m')
    x=1040;kk=1-ss(T('e1',5)-.3,T('e1',5)+.2,t)
    text('stickiness, measured in the simulation',x,250,28,'i',tG,ss(n1-.1,n1+.4,t)*kk,'l')
    for j,(L,ti) in enumerate(((8,n1+.3),(32,z2+1.1),(128,nm+.9))):
        k=ss(ti,ti+.5,t)*kk;text(('close up','zoomed out ×4','zoomed out ×16')[j],x,350+j*110,34,'i',tW,k,'l');text(f"{P_['nu'][str(L)]:.2f}",x+480,350+j*110,46,'ib',tB,k,'l')
    k=ss(nm+.2,nm+.9,t)*kk;text('Renormalization',x,740,84,'cb',tW,k,'l');text('zoom out · work out the new numbers · repeat',x,800,29,'i',tG,k,'l')
    k=ss(T('e1',5)-.1,T('e1',5)+.5,t);text('Leo Kadanoff',x,400,62,'cb',tW,k,'l');text('1966 · group atoms into blocks',x,452,30,'i',tG,k,'l')
    k=ss(T('e1',6)-.1,T('e1',6)+.5,t);text('Kenneth Wilson',x,600,62,'cb',tW,k,'l');text('1971 · a method that gives real numbers',x,652,30,'i',tG,k,'l');text('Nobel Prize in Physics, 1982',x,700,30,'i',tA,k*ss(T('e1',6)+3.2,T('e1',6)+3.8,t),'l')
    k=ss(T('e1',6)+1.,T('e1',6)+1.6,t);text('The name comes from 1940s electron theory.',x,860,25,'i',tG,k*.9,'l')
def rgf(t):
    f=SRDraw();return f[int((t-T('e1'))*30)%len(f)]
@L_
def SRDraw():
    if os.path.exists('cache/rg.npy'):return np.load('cache/rg.npy')
    F=Field('sim/srd.bin',.22);i=int((P_['3b'])/F.dt);a=np.array(F.d[i:i+300,:,:,1:]).astype('f4');np.save('cache/rg.npy',a);return a
def levelrg(A,b,k,V):
    # base grid is 3 cells; use 1,3,8 base blocks for the three levels
    m={2:1,8:3,24:8}[b];ny,nx=A.shape[:2];ny2,nx2=ny//m,nx//m;d=A[:ny2*m,:nx2*m].reshape(ny2,m,nx2,m,2).mean((1,3))/.22;bx=3*m/zg.D2
    field_(d[...,0]-1,d[...,1],-3.5,-245/zg.D2,bx,bx,k,V,np.ones((ny2,nx2),bool))
# -------- magnets
IS=Pass('''uniform sampler2D a,b;uniform vec4 r;uniform vec2 c;uniform float w,n0,n1,vote,k;
void main(){vec2 p=gl_FragCoord.xy;p.y=1080.-p.y;vec2 u=(p-r.xy)/r.zw;if(u.x<0.||u.y<0.||u.x>=1.||u.y>=1.)discard;vec2 x=c+(u-.5)*w; // units of level-a tiles
 vec2 f=fract(x);ivec2 i=ivec2(floor(x));float s=texelFetch(a,i,0).r*255.;float m=texelFetch(b,i/3,0).r*255.;vec2 g=fract(x/3.);
 float px=w/r.z;float e=.055;float gp=smoothstep(e-px*.5,e+px*.5,min(min(f.x,1.-f.x),min(f.y,1.-f.y)));float e3=.018;float gb=smoothstep(e3-px*.17,e3+px*.17,min(min(g.x,1.-g.x),min(g.y,1.-g.y)));
 float d=length(g-.5);float v=smoothstep(d*.8,d*.8+.35,vote*1.0);v=vote>=1.?1.:v;float q=mix(s,m,v);
 vec3 G=vec3(.95,.56,.11),B=vec3(.045,.17,.42);vec3 col=mix(B,G,q)*(.92+.16*(1.-u.y));col*=mix(mix(.35,1.,gp),mix(.35,1.,gb),smoothstep(.55,1.,vote));o=vec4(col*k*.40,k);}''')
@L_
def IL():
    o=[]
    for n in('hot','crit','cold'):
        a=np.fromfile(f'sim/is_{n}.bin','u1');L=int(len(a)**.5);a=a.reshape(L,L);x,y=P_['win'][n];a=np.roll(a,(-y,-x),(0,1));lv=[a]
        for j in range(5):
            L//=3;a=(a[:L*3,:L*3].reshape(L,3,L,3).sum((1,3))>4).astype('u1');lv.append(a)
        tx=[]
        for z in lv:
            t=ctx.texture(z.shape[::-1],1,np.ascontiguousarray(z).tobytes(),alignment=1);t.filter=(moderngl.NEAREST,)*2;tx.append(t)
        o.append(tx)
    return o
def s_mag(t):
    dark();a=ss(T('e2')-.1,T('e2')+.6,t);v=[T('e3',1)+.75,T('e3',2)+.1,T('e3',3)+.1,T('e3',3)+1.25];lv=0;vote=0.;zo=0.;N=81.
    dv=[.55,.40,.40,.40]
    for i,x in enumerate(v):
        if t>=x:lv=i;vote=float(ss(x,x+dv[i],t));zo=float(ss(x+dv[i]*.85,x+dv[i]*.85+.6,t))
    if t<v[0]:lv=0
    if zo>=1:lv+=1;vote=0;zo=0
    w=N*3**zo;c0=81*81/2/3**lv
    e3=ss(T('e4')-.2,T('e4')+.3,t)
    for i in range(3):
        x0=60+i*620;tx=IL()[i];fb.use();add()
        hi=1.
        for j,(p,e) in enumerate(((T('e4'),T('e4',1)),(T('e4',1),T('e4',2)),(T('e4',2),T('e5')))):
            if p-.2<=t<e and (0,2,1)[j]!=i:hi=1-.62*win(t,p-.2,e,.4,.4)
        IS(fb,a=tx[lv],b=tx[min(lv+1,5)],r=(x0,170,560,560),c=(c0,c0),w=w,vote=vote,k=a*hi)
        ti=T('e4',[0,2,1][i]);text(('1% warmer','the tipping point','1% cooler')[i],x0+280,800,36,'im',[tA,tW,tB][i],ss(ti,ti+.5,t),'m')
    n=[1,9,81,729,6561][min(lv+(vote>.5),4)];text('one tile = '+(f'{n:,} atoms' if n>1 else '1 atom'),960,900,34,'i',tW,a,'m')
    cap('gold: up · blue: down · the tile’s color is the majority vote',t,T('e2',2),T('e4')-.2,955,26);cap('We picked these three patches because they look alike.',t,T('e2',2),T('e4')-.2,1000,24)
    cap('Ising model, 43 million atoms per magnet',t,T('e4'),T('e5',2,1)+.5,1000,25)
    text('Three magnets',960,100,44,'c',tW,a,'m')
def s_hist(t):
    u=t-T('f1');river(33+u,rcam(kf(t,(T('f1')-.5,(1.4,-4.7,3.0)),(T('f2'),(4.4,-5.4,3.5))),kf(t,(T('f1')-.5,(1.7,.2,-.3)),(T('f2'),(2.7,.2,-.3)))))
    a=ss(T('f1',1)-.2,T('f1',1)+.4,t);y=905;band(0,790,1920,290,(.004,.008,.016),.72*a);x0,x1=420,1500;g=ss(T('f1',2)-.1,T('f1',2)+1.6,t)
    line(np.array([[x0,y],[x0+(x1-x0)*g/2,y],[x0+(x1-x0)*g+.1,y]]),np.array([.6,.7,.8])*a,2.);dots([[x0,y]],12,WB*a,3,a);dots([[x0+(x1-x0)*g,y]],12*max(g,.01),WA*a*g,3,a*g)
    text('1845',x0,866,46,'cb',tW,a,'m');text('Stokes: the laws of flowing water',x0,962,28,'i',tW,a,'m');b=ss(T('f1',2)+1.5,T('f1',2)+2.,t);text('1908',x1,866,46,'cb',tW,b,'m');text('Perrin’s experiments settle it: atoms are real',x1,962,28,'i',tW,b,'m')
def s_gap(t):
    dark();z=np.load('sim/md2.npz') if not hasattr(s_gap,'P') else None
    if z is not None:
        P=z['P'];n=P.shape[1]//3;P=P.reshape(len(P),n,3,3);o=np.floor(P[:1,:,:1]/[5.6,3.2,1e9])*[5.6,3.2,0];s_gap.P=P-o-[2.8,1.6,.465]
    u=t-T('f2');P=s_gap.P;f=np.clip(u*24,0,len(P)-1.001);i=int(f);f-=i;Q=P[i]*(1-f)+P[i+1]*f;Q=Q[(Q[:,0,1]>-.9)]
    # view from the side (z up)
    c=Cam((.25*np.sin(u*.2),-2.7+.06*u,.42),(0,0,0.02),44,(0,0,1));mols(Q,c,1.,(2.6,5.),2.0,14.,1.15)
    # walls: atoms of a smooth solid
    gx,gy=np.meshgrid(np.arange(-3.2,3.21,.29),np.arange(-1.0,1.7,.29));
    for sg in(-1,1):
        for l in range(3):
            W_=np.stack([gx.ravel()+.145*(l%2),gy.ravel()+.145*(l%2),np.full(gx.size,sg*(.60+.24*l))],1);WL.append(W_)
    pts=np.concatenate(WL);WL.clear();s_gap.w=pts
    mols2(Q,pts,c)
    a=ss(T('f2',2)+1.2,T('f2',2)+1.9,t);x,_=c(np.array([[.62,-.3,-.44],[.62,-.3,.44]]));panel(int(x[0,0])-24,int(x[1,1])-6,370,int(x[0,1]-x[1,1])+12,.72*a);x[:,0]=x[:,0].mean();line(np.stack([x[0],x.mean(0),x[1]]),np.array([.9,.95,1.])*a,3.);[line(np.stack([e-[14,0],e,e+[14,0]]),np.array([.9,.95,1.])*a,3.) for e in x];text('about 1 nanometer',x[0,0]+26,x.mean(0)[1]+10,32,'im',tW,a,'l')
    panel(540,1000,840,54,.6*win(t,T('f2',2),T('f3')-.3,.5,.5));cap('Water between two solid walls. Computed molecular motion.',t,T('f2',2),T('f3')-.3,1035,26)
WL=[]
def mols2(P,Wl,cam,k=1.):
    q=(P.reshape(-1,3)-cam.pos)@cam.R.T;n=len(q)//3;r=np.tile([.150,.098,.098],n);c=np.tile([[.80,.05,.035],[.80,.83,.88],[.80,.83,.88]],(n,1));w=(Wl-cam.pos)@cam.R.T
    d=np.concatenate([np.concatenate([q,w]),np.concatenate([r,np.full(len(w),.165)])[:,None],np.concatenate([c,np.tile([[.17,.18,.20]],(len(w),1))]),np.ones((len(q)+len(w),1))],1);d=d[d[:,2]>.2].astype('f4')
    mfb.use();ctx.disable(moderngl.BLEND);ctx.enable(moderngl.DEPTH_TEST);mfb.clear(.004,.008,.014,1,depth=1.);_mfx();MP['F']=cam.f;MP['zr']=(2.8,5.6);MP['expo']=1.15;MP['ofs']=(0,0);_mbi.orphan(4<<20);_mbi.write(d.tobytes());_mv.render(moderngl.TRIANGLES,6,instances=len(d));ctx.disable(moderngl.DEPTH_TEST);fb.use();add();DOF(fb,s=_mt,z=_mz,foc=2.0,ap=14.,k=k)
from gfx2 import mfb,_mfix as _mfx,_mbi,_mv,_mt,_mz,DOF,MP
def s_end(t):
    u=t-T('f3');river(6+u,rcam(kf(t,(T('f3')-.5,(2.9,-2.6,1.9)),(DUR,(3.4,-7.9,7.4))),kf(t,(T('f3')-.5,(2.6,.4,-.2)),(DUR,(2.7,.35,-.2)))))
    a=ss(T('f3',2,1)+1.1,T('f3',2,1)+1.9,t);text('Renormalization',960,960,64,'cb',tW,a,'m');text('zoom out, and keep what survives',960,1010,30,'i',(.88,.92,.97),a,'m')
CUTS=[(T('b1')-.3,s_open),(T('b5')+.6,s_lat),(zg.B0,s_dye),(T('c2',1)-.3,s_srd),(T('d1')-.3,s_three),(T('d2')-.3,s_filter),(T('d3')-.3,s_coll),(T('e1')-.35,s_honey),(T('e2')-.35,s_rg),(T('f1')-.35,s_mag),(T('f2')-.3,s_hist),(T('f3')-.3,s_gap),(1e9,s_end)]
def frame(t):
    begin();QT.clear();a=0.
    for b,f in CUTS:
        if t<b:break
        a=b
    f(t);fd=1.;hard=(s_dye,)
    if f is not s_dye and a>0:fd*=ss(a,a+.3,t)
    if b<1e8 and f is not s_lat:fd*=1-ss(b-.28,b-.02,t)
    fd*=ss(0,.8,t)*(1-ss(DUR-1.6,DUR-.1,t))
    finish(int(t*30),1.,fd)
    for i in range(len(QT)):
        z=list(QT[i]);z[6]=z[6]*fd;QT[i]=tuple(z)
    flush()

def hits():
    _,h=coll();z=[T('d2',1)-1.2+x*30/(.62*30)*1. for x in h];json.dump([float(a) for a in z],open('cache/hits.json','w'));return z
