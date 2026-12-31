from gl import *
T=5700.;LN2=np.log(2)
cA=np.array([1.,.52,.12]);cN=np.array([.16,.45,.85]);tN=(.52,.74,1.);tR=(1.,.58,.80)
sm=lambda a,b,t:float(ss(a,b,t))
def fmt(n): return f'{int(round(n)):,}'
LAM=dict(e=1.);r0=.5
def glow(t): return 1+.035*np.sin(t*2.1)+.025*np.sin(t*3.7+1)
def st(yr,dy,tr,t=0.): # state at sim-year yr for decay years dy; tr = sim-years per second -> flash decays in real time
    age=(yr-dy)/max(tr,1e-9);d=yr>=dy;e=np.where(d,np.exp(-np.clip(age,0,50)*7.),1.);g=np.where(d,1-np.exp(-np.clip(age,0,50)*3.),0.);f=np.where(d,np.exp(-np.clip(age,0,50)*9.),0.);return e,g,f,age
def sparks(c,P,age,d,seed=0,k=1.,L=1.5):
    """fast electron leaving each fresh decay"""
    i=np.where(d&(age<.45))[0]
    if len(i)==0:return
    r=np.random.default_rng(seed+77);u=r.normal(size=(len(P),3));u[:,1]=abs(u[:,1])+.4;u/=np.linalg.norm(u,axis=1,keepdims=True)
    for j in i:
        a=age[j]/.45;h=1-(1-a)**2.2;s=np.linspace(max(0,h-.45),h,14)*L;Q=P[j]+u[j]*s[:,None];xy,z=c(Q);w=np.linspace(0,1,14)**1.6*(1-a)*k;line(xy,np.array([1.1,2.0,2.6])[None]*w[:,None],1.5);dots(xy[-1:],9*k,np.array([.9,1.6,2.])*(1-a)*k)
# ---------- 1024 atoms : one fixed random draw, seed = 15, a typical one (counts within 0.7 sigma of the average)
RG_=np.random.default_rng(15);N1=1024;DY=RG_.exponential(T/LN2,N1);_g=np.arange(32)-15.5;GX,GZ=np.meshgrid(_g,_g);G1=np.stack([GX.ravel()*.46,np.full(N1,.165),GZ.ravel()*.46],1);DS=np.sort(DY)
YR=T/6.  # simulated years per second: one half-life in 6 s
c1=q('c1',2)+3.0;S1=c1+6;S2=q('c3')-.2;S3=q('c4',2)-.35
def yr1(t):
    if t<c1:return 0.
    if t<S1:return (t-c1)*YR
    if t<S2:return T
    return min(T+(t-S2)*YR,3*T)
# ================= opening
def cavw(t,v,k=1.):
    fl=.86+.09*np.sin(t*8.3)+.06*np.sin(t*13.7+2)+.05*np.sin(t*21.+1);m=.5+.5*np.sin(t*2.3+np.sin(t*5.1));kk=1.75*k*fl;plates(['cave_w_t1','cave_w_t2','cave_w_amb'],[(kk*m,)*3,(kk*(1-m),)*3,(.05*k,)*3],v)
def cavc(t,v,k=1.):
    fl=.9+.06*np.sin(t*8.3)+.05*np.sin(t*13.7+2);m=.5+.5*np.sin(t*2.3);kk=2.3*k*fl;plates(['cave_c_t1','cave_c_amb'],[(kk*(.94+.12*m),)*3,(.05*k,)*3],v)
_r=np.random.default_rng(9)
def stickpts(n,seed): # inside the charcoal stick, plate coords
    r=np.random.default_rng(seed);u=r.uniform(.03,.97,n);w=r.uniform(-.75,.75,n);a=np.array(STK[0]);b=np.array(STK[1]);p=a+(b-a)*u[:,None];p[:,1]+=w*STK[2]*(.55+.6*u);return p
_sj=json.load(open('a/stick.json'));STK=[tuple(_sj['s']),tuple(_sj['e']),abs(_sj['up'][1]-_sj['mid'][1])*.95]
def s_open(t,f):
    tc=q('a2',1)-.15
    if t<tc:
        u=t/tc;z=1.03+.13*u;v=(.5+.0*u,.5+.02*u,z);cavw(t,v,1.);a=win(t,2.2,q('a2')+.6,.8,.6);text('Our own sketch, in the style of the horses of Chauvet Cave',960,1010,27,'i',(1,.93,.84),a*.85,'m')
        return dict(expo=1.,fade=sm(.1,1.6,t)*(1-sm(tc-.3,tc,t)))
    u=(t-tc)/(q('a3',1,1)-tc);v=(.5-.09*u,.5-.05*u,1.02+.34*u);dk=1-.72*sm(q('a2',2)-.2,q('a2',2)+1.1,t);cavc(t,v,dk)
    p=pv(stickpts(230,3),v);ap=np.clip((t-q('a2',2)+.1)*1.3-np.random.default_rng(1).uniform(0,1,230),0,1);dt=np.random.default_rng(2).exponential(3.2,230)+q('a3')+.4;a=t-dt;on=np.where(a<0,1.,np.exp(-np.clip(a,0,9)*6));fl=np.where(a>0,np.exp(-np.clip(a,0,9)*8),0)
    dots(p,15,cA*1.15*(ap*on)[:,None]);dots(p,5.5,np.array([2.4,1.7,.9])*(ap*on)[:,None]);dots(p,26,np.array([.8,1.3,1.7])*(ap*fl)[:,None]);dots(p,8,cN*.8*(ap*(1-on))[:,None])
    text('amber: carbon-14 atoms (only a few drawn, far too large)',960,1010,27,'i',(1,.93,.84),win(t,q('a2',2)+.4,q('a3',1,1)+.3)*.85,'m')
    return dict(fade=sm(tc,tc+.35,t)*(1-sm(q('a3',1,1)+.15,q('a3',1,1)+.65,t)))
_tr=np.random.default_rng(31);TP_=_tr.uniform([-9,0,-16],[9,0,3],(330,3));TP_=np.array([p for i,p in enumerate(TP_) if all(np.linalg.norm(p-o)>.62 for o in TP_[:i])]);TP_[:,1]=.26
def s_title(t,f):
    a=q('a3',1,1)+.6;b=q('b1');u=(t-a)/(b-a);c=Cam((0,1.9,9.6-.8*u),(0,1.7,0),34);dy=np.random.default_rng(5).exponential(5.5,len(TP_));e,g,fl,age=st(t-a,dy,1.);field(c,TP_,.26,e,g,fl,(0,0,7));sparks(c,TP_,age,t-a>=dy,L=1.2)
    text('Radioactive Half-Life',960,430,128,'cb',(1,.95,.87),win(t,a+.25,b-.45,.7,.45),'m',1)
    return dict(fade=sm(a,a+.5,t)*(1-sm(b-.45,b-.05,t)))
# ================= one atom
ONE=np.array([[0,.5,0.]])
def s_one(t,f):
    a=q('b1')-.05;b3=q('b3');u=sm(a,b3,t);c=Cam((.25-.5*u,1.05,5.4-.7*u),(0,.62,0),32);td=q('b1',1)+2.95;tb=q('b2')-.25
    x=t-td;d=(x>=0)&(t<tb+.5);k=sm(tb,tb+.5,t) if t>=td else 0
    e=1. if x<0 else max(np.exp(-x*7),k);g=0 if x<0 else (1-np.exp(-x*3))*(1-k);fl=0 if x<0 else np.exp(-x*8)
    field(c,ONE,.5,e*glow(t),g,fl,(0,0,4));sparks(c,ONE,np.array([x]),np.array([x>=0]),3,1.6,3.)
    text('carbon-14',960,300,40,'im',tAM,win(t,a+.7,td+.05,.6,.25),'m');text('nitrogen-14',960,300,40,'im',tN,win(t,td+.2,tb+.1,.3,.3),'m')
    aa=win(t,q('b2',1)-.2,q('b2',3)-.1,.4,.4);L=1-sm(q('b2',2)-.15,q('b2',2)+.15,t);text('tonight?',960,300,46,'i',tW,aa*L,'m');text('in 20,000 years?',960,300,46,'i',tW,aa*(1-L),'m')
    return dict(fade=sm(a,a+.5,t))
def s_candle(t,f):
    a=q('b3');b=q('b4');u=sm(a-.3,b,t);k=sm(a-.3,a+1.0,t);c=Cam((-.25-.35*u,1.05+.65*k,4.7+2.4*k),(.0+.95*k,.62+.62*k,0),32+2*k)
    z0,z1=q('b3',1)-.2,q('b3',2)-.4;w=np.clip((t-z0)/(z1-z0),0,1);H=1.85*(1-w)+.05*w;fl=sm(a-.1,a+.3,t)*(1-sm(z1-.15,z1+.15,t));fk=1+.06*np.sin(t*9.)+.05*np.sin(t*14.+1)
    pos=(2.15,0.,-.1);lp=(0,.5,0);ap=sm(a-.3,a+.2,t);pud=.46+.50*w;R=.36
    if ap<.02:pos=(40.,0,-.1)
    ex=[((2.15,H+.5,-.1),fl*fk*.9*ap,(1.5,.62,.16))]
    def mir(): candle(c,pos,R,H,fl*fk,pud,t,lp,1.,-1,R1f)
    field(c,ONE,.5,glow(t),0,0,(1,0,5),extra=ex,mirror=mir);candle(c,pos,R,H,fl*fk,pud,t,lp,1.,1,fb)
    y=10000*sm(q('b3',3)-.1,q('b3',3)+2.4,t);aa=win(t,q('b3',3)-.3,b-.1,.4,.4);xy,_=c(np.array([0,1.42,0.]));text(fmt(y)+' years',xy[0],xy[1],44,'im',tAM,aa,'m')
    text('sped up',c(np.array([2.15,0,1.0]))[0][0],c(np.array([2.15,0,1.0]))[0][1]+20,27,'i',tG,win(t,z0,z1+.6),'m')
    return {}
# lottery ring: 8,223 dots on the floor around the lamp, one of them marked
_n8=8223;_rr=np.sqrt(np.linspace(1.15**2,4.9**2,_n8));_aa=np.arange(_n8)*2.399963;RP=np.stack([_rr*np.cos(_aa),np.full(_n8,.0),_rr*np.sin(_aa)],1);RM=int(np.argmin(np.linalg.norm(RP-np.array([1.75,0,1.35]),axis=1)))
def s_ring(t,f):
    a=q('b4');b=q('c1');u=sm(a-.2,b,t);c=Cam((-.6*(1-u)+.3,2.1+2.6*u,6.6+.6*u),(.95*(1-u)*(1-u),.55*(1-u)+.05,0),34)
    field(c,ONE,.5,glow(t),0,0,(0,0,5));xy,z=c(RP);k=np.clip((t-a-.3)*2.2-(_rr-1.15)/3.75*1.6,0,1);oc=~((np.linalg.norm(xy-c(ONE[0])[0],axis=1)<c.f*.5/c(ONE[0])[1]*1.02)&(RP[:,2]<0))
    dots(xy[oc],np.clip(17/z[oc],1.7,4.5),(np.array([.12,.17,.25])*k[:,None])[oc],3)
    m=sm(q('b4',1)+.7,q('b4',1)+1.1,t);pu=1+.25*np.sin(t*7);dots(xy[RM:RM+1],22*pu,np.array([.2,.9,1.6])*m);dots(xy[RM:RM+1],6,np.array([1.4,2.2,2.6])*m,3)
    # one draw per tick
    t0=q('b4',1)+.3;R=np.random.default_rng(12)
    for i in range(26):
        ti=t0+i*.2;j=int(R.integers(0,_n8));x=t-ti
        if 0<=x<.5 and j!=RM and oc[j] and t<b:
            w=np.exp(-x*7);dots(xy[j:j+1],20,cA*1.8*w);dots(xy[j:j+1],6,np.array([3.,2.2,1.2])*w,3)
    aa=win(t,q('b4',1)+.2,b-.15);text('each year: one draw from 8,223',960,975,40,'im',tW,aa,'m');p=xy[RM];text('the one that ends it',p[0]+30,p[1]+10,30,'i',tN,aa*m)
    return dict(fade=1-sm(b-.3,b-.02,t))
# ================= the crowd
PX0,PX1,PY0,PY1=1235,1830,300,790
def axes(a,xm=3.,x0=PX0,x1=PX1,y0=PY0,y1=PY1,lab=True,bg=True):
    if a<=.003:return
    if bg:fill(np.array([[x0-110,y0-60],[x1+50,y0-60]]),np.array([[x0-110,y1+95],[x1+50,y1+95]]),(0,0,0),.50*a)
    g=np.array([.22,.27,.36])*a;line([[x0,y0-14],[x0,y1],[x0,y1]],g,1.2);line([[x0,y1],[x1+12,y1]],g,1.2)
    for i,s in((1.,'all'),(.5,'half'),(.25,'quarter')):
        y=y1-(y1-y0)*i;line([[x0,y],[x1,y]],g*.35,1.);text(s,x0-16,y+9,25,'i',tG,a,'r')
    for i in range(1,int(xm)+1):
        x=x0+(x1-x0)*i/xm;line([[x,y1],[x,y1+8]],g,1.2);text(fmt(i*T),x,y1+38,25,'i',tG,a,'m')
    if lab:text('years',(x0+x1)/2,y1+76,25,'i',tG,a,'m')
def steps(ds,n,y,xm=3.,x0=PX0,x1=PX1,y0=PY0,y1=PY1):
    """exact staircase of survivors up to year y"""
    if n<=1100:
        k=int(np.searchsorted(ds,min(y,xm*T)));xs=np.concatenate([[0],np.repeat(ds[:k],2),[min(y,xm*T)]]);v=np.concatenate([[1.],np.stack([1-np.arange(k)/n,1-np.arange(1,k+1)/n],1).ravel(),[1-k/n]])
    else: xs=np.linspace(0,min(y,xm*T),320);v=1-np.searchsorted(ds,xs)/n
    return np.stack([x0+(x1-x0)*xs/(xm*T),y1-(y1-y0)*v],1)
def poly(P,col,w=2.):
    if len(P)>1:
        P=P+np.arange(len(P))[:,None]*1e-5;v=[];d=np.diff(P,axis=0);L=np.linalg.norm(d,axis=1);k=L>1e-3
        A=P[:-1][k];B=P[1:][k]
        if len(A)==0:return
        u=(B-A)/L[k][:,None];A=A-u*w*.4;B=B+u*w*.4;line(np.stack([A,B],1),np.asarray(col),w)
def crowdcam(t):
    a=q('c1')-.1;u=sm(a,c1+1,t);w=sm(c1+1,q('c5',0,1)+1,t);return Cam((3.4+3.*(1-u)+.8*w,10.6+3.6*u-.8*w,20.2-.6*u),(5.5*u+.2,-.5,.2),36)
def s_crowd(t,f,back=False):
    a=q('c1')-.05;y=yr1(t);run=YR
    e,g,fl,age=st(y,DY,run)
    hold=0. if t<S1 else (t-S1 if t<S2 else 0.) # keep flashes fading while the clock is paused
    if hold or t>S3+.0:
        ex=hold if hold else t-S3;age=np.where(y>=DY,age+ex,age);d=y>=DY;e=np.where(d,np.exp(-np.clip(age,0,50)*7),1);g=np.where(d,1-np.exp(-np.clip(age,0,50)*3),0);fl=np.where(d,np.exp(-np.clip(age,0,50)*9),0)
    on=np.clip((t-a)*2.2-np.linalg.norm(G1[:,[0,2]],axis=1)/9*1.4+(0 if not back else 9),0,1);c=crowdcam(t)
    field(c,G1,.165,e*on,g*on,fl,(0,0,11),gain=.8);sparks(c,G1,age,y>=DY,0,.7,1.3)
    n=N1-int((DY<=y).sum());aa=sm(c1-1.6,c1-.8,t) if not back else 1.;out_=1-sm(q('d1')-.5,q('d1')-.1,t) if back else 1-sm(S3-.35,S3-.05,t)
    ax=sm(c1-1.,c1-.2,t) if not back else 1;axes(ax*out_);P=steps(DS,N1,y);poly(P,cA*1.5*ax,2.2);dots(P[-1:],17,cA*1.3*ax*(1-.8*back))
    text(fmt(n),1235,190,92,'im',tAM,aa*out_);text('still carbon-14' ,1235+font('im',92).getlength(fmt(n))+16,190,34,'i',tW,aa*out_)
    if not back:text(fmt(y)+' years',1830,248,34,'im',tG,aa*out_,'r')
    if back:
        for i in range(3):
            k=sm(q('c5')+.2+i*.55,q('c5')+.9+i*.55,t)*out_;xa=PX0+(PX1-PX0)*i/3;xb=PX0+(PX1-PX0)*(i+1)/3;yb=PY1-(PY1-PY0)*.5**(i+1);yt=PY1-(PY1-PY0)*.5**i
            line([[xa,yt],[xa+(xb-xa)*.5,yt],[xb,yt]],np.array([.5,.86,1.])*.8*k,1.3);line([[xb,yt],[xb,(yt+yb)/2],[xb,yb]],np.array([.5,.86,1.])*.8*k,1.3);text('half-life',(xa+xb)/2,yt-14,26,'im',tCY,k,'m')
        text('Half-life of carbon-14: about 5,700 years',1532,930,34,'im',tCY,sm(q('c5')+1.7,q('c5')+2.3,t)*out_,'m')
    return dict(fade=(sm(a,a+.4,t) if not back else sm(q('c5')-.35,q('c5')+.05,t))*out_)
C1_='HTHHTHHT';C2_='T.TH.HT.'
def s_coins(t,f):
    a=S3;b=q('c5')-.3;u=sm(a,b,t);c=Cam((-.8+1.6*u,2.3,10.3-.3*u),(0,1.28,0),36);n=8;X=(np.arange(n)-3.5)*1.28;P=np.stack([X,np.full(n,.36),np.zeros(n)],1)
    tg=q('c4',4)+.55;t2=q('c4',5)+.25;tg2=t2+1.75;dt=np.array([tg+.05*i if C1_[i]=='T' else (tg2+.05*i if C2_[i]=='T' else 1e9) for i in range(n)]);e,g,fl,age=st(t,dt,1.)
    field(c,P,.36,e*glow(t),g,fl,(0,0,6));sparks(c,P,age,t>=dt,8,1.2,1.7)
    for i in range(n):
        for t0,res,off in((q('c4',2)+.3,C1_[i],None),(t2,C2_[i],None)):
            if res=='.':continue
            te=t2-.02 if t0<t2-.01 and C1_[i]=='H' else 1e9
            s=(t-t0-.04*i)/1.25
            if t0==t2 and t<t2:continue
            if t>=te:continue
            ap=1. if t0==t2 else sm(a+.1,a+.5,t)
            face=1. if res=='H' else -1.;tilt=.10
            w=np.clip(s,0,1);turn=(1-(1-w)**1.6);ang=(6*np.pi+(0 if (res=='H') else np.pi))*turn
            if t0==t2:ang0=0
            y=1.62+1.25*4*w*(1-w)*.8;ang+=tilt
            gone=0. if res=='H' else sm((tg if t0<t2 else tg2)+.25,(tg if t0<t2 else tg2)+.9,t);ys=y-.0
            ax=(0.,np.sin(ang),np.cos(ang))
            if ap*(1-gone)>.01:coin(c,(X[i],ys,.25),ax,.46,ap*(1-gone))
    text('heads: stay',760,205,46,'im',tAM,win(t,q('c4',3)-.1,b-.1),'m');text('tails: go',1160,205,46,'im',tN,win(t,q('c4',4)-.1,b-.1),'m');text('One toss for each half-life',960,985,32,'i',tG,win(t,q('c4',2)+.6,b-.1),'m')
    return dict(fade=sm(a,a+.35,t)*(1-sm(b-.3,b-.02,t)))
def s_life(t,f): return s_crowd(t,f,True)
# ================= how good a clock
RC=[cA*1.45,np.array([.35,1.0,1.45]),np.array([1.35,.35,.80])];RT=[tAM,tCY,tR]
def draws(n,seed): return [np.random.default_rng([seed,n,k]).exponential(T/LN2,n) for k in range(3)]
D3={n:draws(n,7) for n in(10,100,10000)};D3s={n:[np.sort(x) for x in v] for n,v in D3.items()}
def tray(n):
    cx=(-4.6,0,4.6)
    if n==10: x,z=np.meshgrid((np.arange(5)-2)*.74,(np.arange(2)-.5)*1.1);r=.29
    elif n==100: x,z=np.meshgrid((np.arange(10)-4.5)*.375,(np.arange(10)-4.5)*.375);r=.145
    else: x,z=np.meshgrid((np.arange(100)-49.5)*.0375,(np.arange(100)-49.5)*.0375);r=.0165
    return [np.stack([x.ravel()+c,np.full(x.size,r),z.ravel()],1) for c in cx],r
TRY={n:tray(n) for n in(10,100,10000)}
DR=[(10,q('d1')-.1,q('d1',2)-.9,q('d1',2,1)-.3),(100,q('d2')-.25,q('d2')+.15,q('d2',0,1)-.35),(10000,q('d2',1)-.25,q('d2',1)+.15,q('d2',1,1)-.35)]
def s_runs(t,f):
    k=max(i for i in range(3) if t>=DR[i][1] or i==0);n,ta,r0_,r1_=DR[k];tb=DR[k+1][1] if k<2 else q('d3')-.2;y=np.clip((t-r0_)/(r1_-r0_),0,1)*3*T;tr=3*T/(r1_-r0_);Ps,r=TRY[n];P=np.concatenate(Ps);dy=np.concatenate(D3[n]);e,g,fl,age=st(y,dy,tr)
    if t>r1_:
        age=age+(t-r1_);d=y>=dy;e=np.where(d,np.exp(-np.clip(age,0,50)*7),1);g=np.where(d,1-np.exp(-np.clip(age,0,50)*3),0);fl=np.where(d,np.exp(-np.clip(age,0,50)*9),0)
    c=Cam((0,6.2,8.4),(0,-1.55,1.55),46);lit=(1.,.85,1.15)[k]
    field(c,P,r,e*lit,g,fl*(1 if n<5000 else .5),(0,0,7),gain=(1.,.9,.75)[k]*(1 if n<5000 else 1.),marg=2.);
    if n<5000:sparks(c,P,age,y>=dy,k,.9 if n==10 else .6,1.2)
    x0,x1,y0,y1=430,1490,575,930;axes(1.,3.,x0,x1,y0,y1,False);text('years',1535,939,25,'i',tG)
    th=np.linspace(0,3*T,120);line(np.stack([x0+(x1-x0)*th/(3*T),y1-(y1-y0)*2**(-th/T)],1),np.array([.26,.30,.38]),1.2)
    for i in range(3): poly(steps(D3s[n][i],n,y,3.,x0,x1,y0,y1),RC[i]*.95,2.);X=c(np.array([(-4.6,0,4.6)[i],0,-2.75 if n>10 else -1.6]))[0];text(f'run {i+1}',X[0],X[1]-6,30,'im',RT[i],1.,'m')
    text(fmt(n)+' atoms each',x1-10,y0+44,38,'im',tW,1,'r');text('gray: perfect halving',x1-10,y0+80,25,'i',tG,1,'r')
    return dict(fade=sm(ta,ta+.3,t)*(1-sm(tb-.28,tb-.02,t)))
_FU=None
def fan(n):
    global _FU
    if _FU is None:_FU=[np.random.default_rng([55,k]).exponential(T/LN2,100000) for k in range(40)]
    m=int(min(n,100000));x=np.linspace(0,3*T,420);S=2**(-x/T);o=[]
    for u in _FU:
        v=1-np.searchsorted(np.sort(u[:m]),x,'right')/m
        if n>m: v=S+(v-S)*np.sqrt(m/n)
        o.append(v)
    return x,S,np.array(o)
def s_fan(t,f):
    a=q('d3')-.2;b=q('e1');clear();t1=q('d4')+.0;L=np.interp(t,[a+1.3,q('d3',1)+.6,q('d3',1,1),t1+1.6,q('d4',0,1)-1.2],[1,2,4,5,np.log10(6e10)]);n=10**L
    c=Cam((0,3.4,10),(0,1.2,0),36);field(c,np.array([[0,-9,0.]]),.1,0,0,0,(0,0,9))
    x0,x1,y0,y1=330,1590,235,850;axes(1.,3.,x0,x1,y0,y1,True,False);x,S,o=fan(n);xy=np.stack(np.broadcast_arrays(x0+(x1-x0)*x/(3*T),y1-(y1-y0)*o),-1);al=.16+.10*np.clip(L-2,0,3)/3;line(xy,cA*al*1.5,1.3)
    nn='60 billion' if L>10.7 else fmt(float('%.2g'%n)) if n>99 else fmt(n);text(nn+' atoms',x1,y0+66,64,'im',tAM,1,'r');text('40 separate runs, one line each',x1,y0+112,28,'i',tG,1,'r')
    m=100/np.sqrt(n);s='±%.0f%%'%m if m>=1 else '±%.1f%%'%m if m>=.1 else '±%.2f%%'%m if m>=.01 else '±%.3f%%'%m if m>=.001 else '±%.4f%%'%m
    text('typical miss after one half-life',x1,y0+180,28,'i',tG,1,'r');text(s,x1,y0+242,52,'im',tCY,1,'r')
    text('Real labs can count only some of the atoms, so real dates carry a larger error, often decades.',960,1020,28,'i',tG,win(t,q('d4',1)+.3,b-.2),'m')
    return dict(fade=sm(a,a+.35,t)*(1-sm(b-.45,b-.1,t)))
# ================= tree
TJ=json.load(open('a/tree.json'));_s=np.array(TJ['sk']);_t=np.array(TJ['tips']);_R=np.random.default_rng(21)
_w=np.clip(_s[:,2],.004,.4)**1.25;_i=_R.choice(len(_s),620,p=_w/_w.sum());WD=_s[_i,:2].copy();_pr=_s[_i,2]*.066 # plate half-width of wood
WD[:,0]+=_R.uniform(-.75,.75,620)*_pr;WD[:,1]+=_R.uniform(-1,1,620)*.010;_low=WD[:,1]>.855;WD[_low,1]=_R.uniform(.72,.855,int(_low.sum()))
WDY=_R.exponential(T/LN2,620);WS=np.sort(WDY)
tD=q('e1',2)+.75;tQ=q('e2',3)+.35;t0Y=tD+1.0;TRt=2*T/(tQ-t0Y)
def s_tree(t,f):
    a=q('e1')-.1;b=q('e2',4)-.15;v=(.5,.49,1.02+.08*sm(a,b,t));dead=sm(tD-.2,tD+1.9,t);dk=.62-.40*sm(tD-.4,tD+1.4,t);wm=np.array([1,.98,1.])*(1-dead)+np.array([.62,.80,1.25])*dead
    plates(['tree_live','tree_bare'],[tuple(wm*dk)],v,dead)
    y=np.clip((t-t0Y)*TRt,0,2*T);ap=sm(q('e1',1)+2.6,q('e1',1)+3.8,t)
    # incoming specks: air -> leaves
    R=np.random.default_rng(6);n=420;s0=R.uniform(q('e1',1)+.3,tD-.1,n);du=R.uniform(1.5,2.6,n);u=(t-s0)/du;tg=_t[R.integers(0,len(_t),n)];an=R.uniform(-np.pi,.1,n);st_=tg+np.stack([np.cos(an)*.42,np.sin(an)*.55],1)*R.uniform(.5,1,n)[:,None];k=(u>0)&(u<1)&(s0+du<tD+1.5)
    if k.any():
        U=u[k][:,None];w=U*U*(3-2*U);p=st_[k]*(1-w)+tg[k]*w;p=p+np.stack([np.sin(U[:,0]*7+an[k])*.012,np.cos(U[:,0]*6+an[k])*.012],1)*(1-U);A=(np.sin(np.pi*u[k])**.6)[:,None];P=pv(p,v);dots(P,13,cA*.75*A);dots(P,4,np.array([2.2,1.5,.8])*A)
    d=y>=WDY;age=(y-WDY)/TRt+(max(0,t-t0Y-2*T/TRt));e=np.where(d,np.exp(-np.clip(age,0,50)*6),1);g=np.where(d,1-np.exp(-np.clip(age,0,50)*3),0);fl=np.where(d,np.exp(-np.clip(age,0,50)*8),0);P=pv(WD,v)
    # alive: decays are replaced, so the level holds
    dots(P,12,cA*.95*ap*e[:,None]);dots(P,4.,np.array([2.4,1.6,.8])*ap*e[:,None]);dots(P,7,cN*.5*ap*g[:,None]);dots(P,22,np.array([.7,1.2,1.6])*ap*fl[:,None])
    n_=1-np.searchsorted(WS,y,'right')/620;aa=ap*(1-sm(b-.4,b-.1,t))
    text('alive: supply keeps coming',110,105,38,'im',tAM,win(t,q('e1',1)+1.,tD-.1));ab=sm(t0Y-.4,t0Y,t)*(1-sm(b-.4,b-.1,t));text(fmt(y)+' years after death',110,105,38,'im',tW,ab);text('%d%% of its carbon-14 left'%round(100*n_),110,158,38,'im',tAM,ab)
    text('dots: carbon-14 in the wood (a sample, not to scale)',110,1015,26,'i',tG,win(t,q('e1',1)+3,b-.1))
    return dict(fade=sm(a,a+.6,t)*(1-sm(b-.35,b-.02,t)))
# buried, frozen, burnt
_Q=np.random.default_rng(17)
def _soil():
    P=[];r=[];M=[]
    for i in range(900):
        a=_Q.uniform(0,TH);d=abs(_Q.normal(0,.95));rr=_Q.uniform(.05,.17)*(1.1 if d<.9 else .8);h=max(0,.62-.42*d)*_Q.uniform(.15,1)
        p=np.array([-3.5+d*np.cos(a),rr*.6+h,d*np.sin(a)]);dd=np.linalg.norm(p-np.array([-3.5,.62,0]))
        if dd<.5+rr*.75:continue
        if p[2]>.3 and abs(p[0]+3.5)<.42 and p[1]>.28:continue
        P.append(p);r.append(rr);k=_Q.uniform(.6,1.2);M.append([.30*k,.17*k,.085*k,1])
    return P,r,M
_SP=_soil()
def s_env(t,f):
    a=q('e2',4)-.1;b=q('e3');u=sm(a,b,t);c=Cam((-.7+1.4*u,1.7,9.4-.5*u),(0,.75,0),38);P=[[-3.5,.62,0],[0,.62,0],[3.5,.62,0]]+list(_SP[0]);r=[.5]*3+list(_SP[1]);M=[[0]*4]*3+list(_SP[2])
    P+=[[0,.80,0]];r+=[.92];M+=[[0,0,0,-1]]
    R=np.random.default_rng(3)
    for i in range(26):
        an=R.uniform(0,TH);d=R.uniform(.85,1.5);rr=R.uniform(.06,.2);P+=[[d*np.cos(an),rr*.8,d*np.sin(an)]];r+=[rr];M+=[[0,0,0,-1]]
    for i in range(9):
        an=i*.7;P+=[[3.5+.62*np.cos(an),.09,.62*np.sin(an)]];r+=[.13+.03*np.sin(i*3)];M+=[[.03,.025,.022,1]]
    P=np.array(P,float);r=np.array(r);M=np.array(M,float);M[:3,3]=0;e=np.zeros(len(P));e[:3]=glow(t);fk=1+.1*np.sin(t*11)+.08*np.sin(t*17)
    field(c,P,r,e,0,0,(0,0,7),M=M,extra=[((3.5,.8,0),2.4*fk,(1.5,.5,.1))],refl=.8)
    for x,z,s,k in((3.5,.25,.62,.5),(3.05,.1,.75,.75),(3.98,.12,.8,.75),(3.5,.75,.6,.55)):
        xy,zz=c(np.array([x,.08,z]));ctx.enable(moderngl.BLEND);FLM(fb,c=tuple(xy),s=float(c.f/zz*s*.72),t=float(t*1.0+x*7),a=float(k))
    for x,s,k in((-3.5,'buried',4),(0,'frozen',4),(3.5,'burnt',4)):
        xy=c(np.array([x,.6,0]))[0];xy[1]=812;text(s,xy[0],xy[1],40,'im',tW,sm(a+.15+.7*(x+3.5)/3.5,a+.5+.7*(x+3.5)/3.5,t),'m');text('1 in 8,223 a year',xy[0],xy[1]+46,30,'i',tAM,sm(q('e2',5)-.1,q('e2',5)+.4,t),'m')
    return dict(fade=sm(a,a+.3,t)*(1-sm(b-.3,b-.02,t)))
# Arnold & Libby 1949, Table 1: known age, counts per minute per gram, error, name
LIB=[(1372,10.99,.15,'Douglas fir, tree rings','r',-1),(2149,9.5,.45,'Egyptian coffin','l',34),(2624,9.18,.18,'Syrian palace floor','l',70),(2928,8.68,.17,'giant redwood, tree rings','r',-1),(3792,7.97,.30,'funeral boat of Sesostris III','r',-1),(4600,7.04,.20,'tombs of Djoser and Sneferu','l',46)]
def s_libby(t,f):
    a=q('e3')-.05;b=q('e4')-.15;clear();c=Cam((0,3.4,10),(0,1.2,0),36);field(c,np.array([[0,-9,0.]]),.1,0,0,0,(0,0,9));x0,x1,y0,y1=360,1600,190,850
    X=lambda y:x0+(x1-x0)*y/5400;Y=lambda v:y1-(y1-y0)*(v-5.5)/(13-5.5);g=np.array([.22,.27,.36]);line([[x0,y0],[x0,y1]],g,1.2);line([[x0,y1],[x1,y1]],g,1.2)
    for i in range(1,6):line([[X(i*1000),y1],[X(i*1000),y1+8]],g,1.2);text(fmt(i*1000),X(i*1000),y1+40,26,'i',tG,1,'m')
    for v in(6,8,10,12):line([[x0,Y(v)],[x1,Y(v)]],g*.3,1.);text(str(v),x0-16,Y(v)+9,26,'i',tG,1,'r')
    text('age known from history or tree rings, in years',(x0+x1)/2,y1+86,28,'i',tG,1,'m');text('decays a minute in one gram of carbon',x0-60,y0-42,28,'i',tG,1)
    y=np.linspace(0,5400,160);A0=10.65*2**(1372/5720);k=sm(a+.6,q('e3')+4.2,t);m=int(2+158*k);line(np.stack([X(y[:m]),Y(A0*2**(-y[:m]/5720))],1),np.array([.35,1.,1.45])*.8,2.);text('predicted by the half-life',X(330),Y(12.9)+0,30,'i',tCY,sm(a+1.5,a+2.2,t))
    for i,(ag,v,er,nm,an,sg) in enumerate(LIB):
        z=q('e3')+(5.0+.75*i);k=sm(z,z+.35,t)
        if k<=0:continue
        p=np.array([X(ag),Y(v)]);line([[p[0],Y(v-er)],[p[0],Y(v+er)]],np.array([1.,.8,.5])*k*.9,1.5)
        for q_ in(-1,1):line([[p[0]-9,Y(v+q_*er)],[p[0]+9,Y(v+q_*er)]],np.array([1.,.8,.5])*k*.9,1.5)
        dots([p],[26],[cA*1.1*k]);dots([p],[8],[np.array([2.4,1.6,.8])*k],3)
        if an=='r':text(nm,p[0]+24,p[1]-22 ,28,'im',tAM,k)
        else:text(nm,p[0]-24,p[1]+sg,28,'im',tAM,k,'r')
    text('Measurements: Arnold and Libby, Science, 1949',x1,1020,26,'i',tG,sm(a+.8,a+1.4,t),'r')
    return dict(fade=sm(a,a+.35,t)*(1-sm(b-.3,b-.02,t)))
def s_rings(t,f):
    a=q('e4')-.15;b=q('e5')-.3;clear();u=(t-a)/(b-a);k=np.interp(t,[a+.8,b-.5],[44,14]);RG(fb,v=(.36*(1-u*.4),.10,560+110*u),a=1.,sw=float(np.floor(k)));fb.use();add()
    text('One ring, one year: a calendar for checking the clock',960,1000,34,'im',tW,win(t,a+1.,b-.1),'m')
    return dict(fade=sm(a,a+.4,t)*(1-sm(b-.35,b-.02,t)))
def s_cave2(t,f):
    a=q('e5')-.3;b=q('f1')-.25;tc=q('e5',1)-.1
    if t<tc: cavw(t,(.5,.51,1.12+.02*(t-a)),.9);return dict(fade=sm(a,a+.35,t)*(1-sm(tc-.25,tc,t)))
    u=(t-tc)/(b-tc);v=(.40-.01*u,.45,1.38+.10*u);cavc(t,v,.34);n=70;k=(np.arange(n)+.5)/n;R=np.random.default_rng(8);A=np.array(STK[0]);B=np.array(STK[1]);p=A+(B-A)*(.04+.92*(np.floor(np.arange(n)/5)+.5+R.uniform(-.2,.2,n))/14)[:,None];p[:,1]+=(((np.arange(n)%5)-2)/2*.85+R.uniform(-.12,.12,n))*STK[2]*(.5+.6*np.arange(n)/n);P=pv(p,v)
    z0,z1=tc+.5,q('e5',3)+.5;Y_=np.interp(t,[z0,z1],[0,35000]);rk=np.random.default_rng(4).permutation(n);dy=np.empty(n)
    # deterministic thinning: the i-th atom of 70 goes when the expected number left drops below i
    for j in range(n): dy[rk[j]]=T*np.log2(n/(n-j-.5)) if j<n-1 else 1e9
    d=Y_>=dy;tr=35000/(z1-z0);age=(Y_-dy)/tr+max(0,t-z1);e=np.where(d,np.exp(-np.clip(age,0,50)*7),1);g=np.where(d,1-np.exp(-np.clip(age,0,50)*3),0);fl=np.where(d,np.exp(-np.clip(age,0,50)*8),0);ap=sm(tc+.1,tc+.6,t)
    dots(P,24,cA*1.0*ap*e[:,None]);dots(P,8,np.array([2.4,1.6,.8])*ap*e[:,None]);dots(P,34,np.array([.7,1.2,1.6])*ap*fl[:,None]);dots(P,10,cN*.9*ap*g[:,None])
    text(fmt(Y_)+' years',960,165,72,'im',tW,ap,'m');text('halvings so far: %.1f'%(Y_/T),960,225,36,'i',tAM,ap,'m');text('70 atoms drawn, following the average',960,1015,26,'i',tG,ap,'m')
    return dict(fade=sm(tc,tc+.3,t)*(1-sm(b-.3,b-.02,t)))
# ================= how do we know
def s_how(t,f):
    a=q('f1')-.25;b=q('f1',3)-.15;u=sm(a,b,t);c=Cam((-.5+.8*u,1.0,5.2-.5*u),(0,.66,0),32);field(c,ONE,.5,glow(t),0,0,(0,0,4));text('5,700 years?',960,300,46,'i',tW,win(t,q('f1',1)-.1,b-.1),'m')
    return dict(fade=sm(a,a+.4,t)*(1-sm(b-.25,b-.02,t)))
UJ=json.load(open('a/uran.json')) if __import__('os').path.exists('a/uran.json') else None
_u=np.random.default_rng(40);UT=np.cumsum(_u.exponential(1/12.436,600));UP=_u.uniform(0,1,(600,3));UA=_u.uniform(0,TH,600)
def s_uran(t,f):
    a=q('f1',3)-.15;b=q('f3')-.2;v=(.5-.02*sm(a,b,t),.5,1.04+.10*sm(a,b,t));dk=1.-.45*sm(q('f2')-.6,q('f2')+.4,t);plates(['uran'],[(7.5*dk,7.3*dk,7.3*dk)],v)
    K=pv(np.array(UJ['cube']),v);  # corners indexed x,y,z
    for i in range(600):
        x=t-(a+.6+UT[i])
        if 0<=x<.5 and t<b:
            w=UP[i];p=0
            for ix in(0,1):
                for iy in(0,1):
                    for iz in(0,1): p=p+K[ix*4+iy*2+iz]*(w[0] if ix else 1-w[0])*(w[1] if iy else 1-w[1])*(w[2] if iz else 1-w[2])
            k=np.exp(-x*9);dots([p],[34],[np.array([.6,1.5,1.2])*k]);dots([p],[9],[np.array([1.6,2.6,2.2])*k],3)
    text('uranium-238, 1 gram',110,150,44,'im',tW,sm(q('f2')+.1,q('f2')+.6,t));text('a cube 3.7 mm wide, beside a pencil tip',110,198,28,'i',tG,sm(q('f2')+.5,q('f2')+1.,t))
    text('2,500,000,000,000,000,000,000 atoms',1810,150,42,'im',tAM,sm(q('f2',1)+.3,q('f2',1)+.9,t),'r');text('12,400 go every second',1810,214,42,'im',(.62,1.,.86),sm(q('f2',1)+3.6,q('f2',1)+4.2,t),'r')
    k=sm(q('f2',2)+2.,q('f2',2)+2.6,t);text('half-life: 4.5 billion years',1810,300,56,'im',tW,k,'r');text('flashes slowed down 1,000 times',960,1020,28,'i',tG,win(t,a+1,b-.1),'m')
    return dict(fade=sm(a,a+.35,t)*(1-sm(b-.3,b-.02,t)))
_e=np.random.default_rng(50);EN=360;ER=np.sqrt(_e.uniform(0,.93**2,EN));EH=_e.uniform(0,TH,EN);EDY=_e.exponential(4.468/LN2,EN)
def s_earth(t,f):
    a=q('f3')-.2;b=q('g1')-.35;clear();z0,z1=a+1.0,q('f3',1)+3.9;y=np.interp(t,[z0,z1],[0,4.54]);hot=1-sm(.0,.55,y);x,Y_,r=960,560,395
    R=np.random.default_rng(1);s=R.uniform(0,1,(700,2))*[1920,1080];dots(s,R.uniform(1.,2.6,700),(np.array([.5,.55,.65])[None]*R.uniform(.1,.8,700)[:,None]))
    earth(x,Y_,r,.12*(t-a)+3.9,hot,1.);fb.use();add();ap=sm(q('f3',1)-1.6,q('f3',1)-.6,t)*0+sm(z0-.5,z0+.3,t);P=np.stack([x+r*ER*np.cos(EH),Y_+r*ER*np.sin(EH)],1);tr=4.54/(z1-z0);d=y>=EDY;age=(y-EDY)/tr+max(0,t-z1);e=np.where(d,np.exp(-np.clip(age,0,50)*7),1);g=np.where(d,1-np.exp(-np.clip(age,0,50)*3),0);col=np.array([.35,1.5,.75])
    dots(P,15,col*.75*ap*e[:,None]);dots(P,5,np.array([1.2,2.4,1.7])*ap*e[:,None]);dots(P,5,np.array([.22,.26,.32])*ap*g[:,None])
    text('%.1f billion years since Earth formed'%y,110,150,40,'im',tW,sm(z0-.4,z0+.1,t));text('%d%% of the uranium-238 left'%round(100*2**(-y/4.468)),110,206,38,'im',(.62,1.,.86),ap);text('dots: a sample of the uranium-238, not to scale. Continents drawn as they are today.',110,1015,26,'i',tG,ap)
    return dict(fade=sm(a,a+.4,t)*(1-sm(b-.4,b-.05,t)))
# ================= ending
_h=np.arange(101)-50;_X,_Z=np.meshgrid(_h*1.35,_h*1.35);E1=np.stack([_X.ravel(),np.full(101*101,.5),_Z.ravel()],1);ec=50*101+50;_z=np.random.default_rng(63);EDY2=_z.exponential(1/LN2,len(E1));EDY2[ec]=1e9
def s_end(t,f):
    a=q('g1')-.35;b=DUR;z=sm(q('g1',1)-.5,q('g1',1)+2.6,t);w=sm(q('g2',1)+.2,q('g2',1)+4.4,t);tl=q('g2',1,1)+3.35
    pos=np.array([.0,1.0,5.0])*(1-z)+np.array([0,11.,27.])*z;pos=pos*(1-w)+np.array([0,6.5,5.3])*w;tg=np.array([0,.66,0])*(1-z)+np.array([0,-2.,0.])*z;tg=tg*(1-w)+np.array([0,.55,0])*w;c=Cam(pos,tg,32+4*z*(1-w))
    s0=q('g1',1)+1.0;H=np.interp(t,[s0,q('g2'),q('g2',1),q('g2',1,1),q('g2',1,1)+1.6],[0,1.1,2.4,5.,16.]);dH=(np.interp(t+.02,[s0,q('g2'),q('g2',1),q('g2',1,1),q('g2',1,1)+1.6],[0,1.1,2.4,5.,16.])-H)/.02
    ts=np.interp(EDY2,[0,1.1,2.4,5.,16.],[s0,q('g2'),q('g2',1),q('g2',1,1),q('g2',1,1)+1.6]);ts[EDY2>16]=q('g2',1,1)+1.6;ts[ec]=tl;e,g,fl,age=st(t,ts,1.)
    di=np.linalg.norm(E1-E1[ec],axis=1);on=np.clip((t-q('g1',1)+.6)*1.1-di/40,0,1);on[ec]=1.;kb=1-.93*sm(q('g2',1,1),q('g2',1,1)+2.,t);g=g*kb;g[ec]=(g[ec]/max(kb,.01));k=(on>.01)
    vis=k&((E1-c.pos)@c.R[2]>.6);e=e*on;g=g*on;fl=fl*on*.6;fl[ec]*=1.6
    field(c,E1[vis],.5,e[vis]*glow(t),g[vis],fl[vis],(0,0,6+20*z*(1-w)),marg=4.,gain=.75);sparks(c,E1[ec:ec+1],np.array([t-tl]),np.array([t>=tl]),3,1.6,3.)
    return dict(fade=sm(a,a+.5,t)*(1-sm(b-1.25,b-.15,t)))
SH=[(0,s_open),(q('a3',1,1)+.62,s_title),(q('b1')-.05,s_one),(q('b3')-.3,s_candle),(q('b4')-.2,s_ring),(q('c1')-.05,s_crowd),(S3,s_coins),(q('c5')-.35,s_life),(DR[0][1],s_runs),(q('d3')-.2,s_fan),(q('e1')-.1,s_tree),(q('e2',4)-.1,s_env),(q('e3')-.05,s_libby),(q('e4')-.15,s_rings),(q('e5')-.3,s_cave2),(q('f1')-.25,s_how),(q('f1',3)-.15,s_uran),(q('f3')-.2,s_earth),(q('g1')-.35,s_end)]
def frame(t):
    f=int(round(t*24));fn=[s for a,s in SH if t>=a-1e-6][-1];QT.clear();clear();k=fn(t,f)
    fa=k.get('fade',1.);finish(f,k.get('expo',1.),fa,k.get('bk',.085))
    for i,x in enumerate(QT): QT[i]=x[:6]+(x[6]*fa,)+x[7:]
    flush();return read()
