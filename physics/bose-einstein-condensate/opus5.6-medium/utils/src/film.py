import numpy as np,os,hashlib,json
from gl3 import *
import ptlib as PT,coins as K,lab,phys
from phys import Sea
CB=np.array([.10,.55,.95]);CO=np.array([1.,.48,.10])
_L={}
def lazy(n,f):
    if n not in _L:_L[n]=f()
    return _L[n]
sea=lambda:lazy('sea',Sea);tof=lambda:lazy('tof',lambda:np.load('cache/tof.npy'));ev=lambda:lazy('ev',lambda:dict(np.load('cache/evap.npz')));gpB=lambda:lazy('gb',lambda:dict(np.load('cache/gp_both.npz')));gpO=lambda:lazy('go',lambda:dict(np.load('cache/gp_one.npz')))
SEEDS=json.load(open('coin_seeds.json'));LOW=False;SPP=dict(lab=3,coin=4)
def lab_(f,t,*a,**k):
    s=(960,540) if LOW else (1600,900);im,_=lab.frame(*a,spp=2 if LOW else SPP['lab'],seed=f,W=s[0],H=s[1],**k);put(im);fb.use();add()
# -------------------------------------------------- opening
def s_open(t,f):
    u=ss(0,q('b1')+0,t);e=ss(0,24,t*1.)
    dist=kf(t,(0,40),(9,24),(17,17.5),(23,16));az=.52-.42*ss(0,23,t);el=.24-.09*ss(0,16,t)
    sg=.17-.05*ss(9,17,t);lab_(f,t,az,el,dist,25,sg,1.7,0.)
    a=win(t,q('a2',2,1)+.35,q('b1')-.35,1.1,.6)
    if a>0:
        text('Bose–Einstein Condensate',960,250,112,'cb',(1,.95,.87),a,'m',1)
    return dict(expo=1.15,fade=ss(.1,1.6,t))
# -------------------------------------------------- atoms are waves
def sci(v): return '%.0f'%v if v>=9.95 else '%.1f'%v if v>=.0995*10 else '%.2f'%v if v>=.0995 else '%.3f'%v
def s_wave(t,f):
    clear();r=np.random.default_rng(5)
    t0=q('b1');ts=q('b3')+.5;lv=kf(t,(ts,np.log(293.)),(ts+5.4,np.log(.007)));v=np.exp(lv);lam=6.62607e-34/(86.909*1.66054e-27*v)*1e9
    z=ss(q('b2')-1.2,q('b2')+.4,t);R0=255.
    # apparent zoom: atom 0.5 nm wide; once the wave outgrows it, step back
    px=np.minimum(2*R0/.5,150/lam) # px per nm
    ra=max(.25*px,5.);lp=lam*px
    # dust streaming past = speed
    sp=1500*np.clip((v/293)**.28,0,1)*.5;n=150;y=r.uniform(-40,1120,n);dz=r.uniform(.25,1.3,n);dist=np.interp(t,TT,DD);X=(r.uniform(0,2300,n)-dist*dz)%2300-190;ln=6+110*np.clip((v/293)**.28,.02,1)*dz
    xy=np.stack([np.stack([X,y],1),np.stack([X+ln,y],1)],1)[:, :, :];xy=np.linspace(xy[:,0],xy[:,1],4,axis=1);line(xy,np.array([.05,.09,.16])[None,None]*dz[:,None,None]*(1 if t>t0 else 1),1.1)
    cx,cy=960,440+6*np.sin(t*1.1);ap=ss(t0+.2,t0+1.6,t)
    ball(cx,cy,ra,(.30,.50,.80),ap*(1 if ra>12 else 1))
    aw=ss(q('b1',1)+.35,q('b1',1)+1.4,t);s=min(1.35*lp,205)
    packets([[cx,cy]],s,(2*np.pi/lp,0),(t*5.2)%6.2832,CB*1.9*aw+0,1.)
    if ra<40: dots([[cx,cy]],[20],[[.7,.85,1.1]],2)
    a=win(t,q('b2')+.3,q('c1')-.5,.6,.5)
    text('speed',560,900,30,'i',tG,a,'r');text(('%d m/s'%round(v) if v>=9.95 else '%.1f m/s'%v if v>=1 else '%d mm/s'%round(v*1e3)),580,900,40,'im',tW,a)
    text('wavelength',1290,900,30,'i',tG,a,'r');text((sci(lam)+' nm' if lam<1000 else '%d nm'%lam),1310,900,40,'im',tCY,a)
    a2=win(t,q('b2',2)-.2,q('b3')+.8,.5,.4);xx=cx+255
    if a2>0:
        line([[cx-250,cy+300],[cx+250,cy+300]],np.array(tG)*.5*a2,1.2)
        for e in(-250,250): line([[cx+e,cy+290],[cx+e,cy+310]],np.array(tG)*.5*a2,1.2)
        text('rubidium atom, about 0.5 nm wide',cx,cy+345,28,'i',tW,a2,'m')
        text('its wave',cx+330,cy-120,32,'i',tCY,a2);line([[cx+48,cy-22],[cx+322,cy-124]],np.array(tCY)*.35*a2,1.1)
    return dict(fade=ss(t0-.35,t0+.5,t)*(1-ss(q('c1')-.45,q('c1')-.1,t)))
TT=np.linspace(0,60,1200);_v=np.exp(np.interp(TT,[41.9,47.3],[np.log(293.),np.log(.007)]));DD=np.cumsum(1250*(_v/293)**.28*.6+8)*(TT[1]-TT[0])
# -------------------------------------------------- laser light, then the bowl
def s_laser(t,f):
    a=q('c1')-.1;b=q('c2');u=ss(a,b,t);bm=.085*win(t,a+1.0,b-.3,.5,.4)
    lab_(f,t,-.42+.10*u,.14,21-3*u,24,.30-.17*ss(a+1.5,b-.2,t),.55+1.1*ss(a+1.5,b-.2,t),bm)
    text('laser light, from every side',960,960,34,'i',tW,win(t,q('c1',1)-.1,b-.2),'m')
    return dict(expo=1.12,fade=ss(a,a+.5,t)*(1-ss(b-.4,b-.1,t)))
def s_bowl(t,f):
    clear();E=ev();T0=float(E['T0']);tt=min(max(t-T0,0),len(E['X'])/24-1.01);i=int(tt*24);X=E['X'][i].astype(float);Tm=E['T'];tm=T0+np.arange(len(Tm))/24
    import evap_rim as er
    Te=np.exp(np.interp(t,[64.5,67.6,70.8,76],np.log([1.,.80,.27,.10])));Te=np.exp(np.mean([np.log(np.exp(np.interp(t+d,[64.5,67.6,70.8,76],np.log([1.,.80,.27,.10])))) for d in np.linspace(-1,1,9)]))
    L=np.sqrt(Te);rim=er.rim(t)/Te;hs=.42
    az=.3+.05*(t-T0);DD_=12.2*np.clip(rim/9.2,.2,1.1)**.42;c=Cam((DD_*np.sin(az),DD_*.56,DD_*np.cos(az)),(0,.21*rim*.62-.12*DD_*.6+.72,0),33)
    # bowl: rings + spokes up to the rim
    th=np.linspace(0,2*np.pi,160)
    zc=lambda P:c(P)
    zoom=lambda e:e/Te
    lv=[];base=2.**np.floor(np.log2(Te*8));
    for k in range(-9,3):
        e=base*2.**k;g=e/Te
        if g>=rim: continue
        rr=np.sqrt(2*g);P=np.stack([rr*np.cos(th),np.full_like(th,g*hs),rr*np.sin(th)],1);xy,z=c(P);line(xy,CB[None]*(.16*np.clip(rr/1.2,0,1)*(9/z)[:,None]**2*.9),1.)
    rs=np.linspace(0,np.sqrt(2*rim),40)
    for a in np.linspace(0,2*np.pi,28,endpoint=False):
        P=np.stack([rs*np.cos(a),rs**2/2*hs,rs*np.sin(a)],1);xy,z=c(P);line(xy,CB[None]*(.10*np.clip(rs/1.,0,1)[:,None]*(9/z)[:,None]**2),1.)
    rr=np.sqrt(2*rim);P=np.stack([rr*np.cos(th),np.full_like(th,rim*hs),rr*np.sin(th)],1);xy,z=c(P);line(xy,np.array([.35,.85,1.2])[None]*(9/z)[:,None]*.9,2.2)
    # atoms
    te=E['tesc'];age=t-te;al=np.where(age<0,1,np.clip(1-age/1.6,0,1));p=X[:,:2]/L;r2=(p**2).sum(1)/2;hh=np.where(age<0,r2,er.rim(te)/Te+age*.0)*hs+.05
    en=X[:,2]/Te;col=np.clip((en-.6)/4.2,0,1)[:,None];C=(1-col)*np.array([.12,.55,1.2])+col*np.array([1.5,.36,.08]);C=np.where(age[:,None]<0,C,np.array([1.7,.42,.10]))
    s=al>0;P=np.stack([p[:,0],hh,p[:,1]],1)[s];xy,z=c(P);o=(abs(xy[:,0]-960)<1100)&(z>1);dens=1/np.sqrt(max(E['N'][i],300)/900.)
    dots(xy[o],np.clip(95/z[o],2.5,60)*(.8+.35*min(dens,1.4)),C[s][o]*al[s][o][:,None]*min(.55*dens,.95),2)
    a=win(t,q('c2')+.6,q('d1')-.5)
    tn=170.*np.interp(t,tm,Tm)/Tm[-1];n=E['N'][min(i,len(E['N'])-1)]
    text('temperature',470,930,30,'i',tG,a,'r');text('%s millionths of a degree'%('%.1f'%(tn/1e3) if tn>995 else '%.2f'%(tn/1e3)),490,930,38,'im',tCY,a)
    text('atoms in the simulation',1500,930,30,'i',tG,a,'r');text(f'{n:,}',1520,930,38,'im',tW,a)
    zz=1/L
    if zz>1.08: text('view enlarged %.1f×'%zz,1840,80,24,'i',tG,a*.9,'r')
    text('slow',1090,1005,24,'i',(.45,.75,1.),a,'l');text('fast',1190,1005,24,'i',(1.,.55,.3),a,'l');text('color shows energy:',1070,1005,24,'i',tG,a,'r')
    return dict(fade=ss(q('c2')-.1,q('c2')+.5,t)*(1-ss(q('d1')-.4,q('d1')-.1,t)),bk=.075)
# -------------------------------------------------- waves overlap
def pk(t,t0,wide,pull,same,gold,seed=2,A=1.,mark=1.):
    r=np.random.default_rng(seed);n=420;half=np.array([6.6,3.9,.95]) # units: average gap between atoms
    n=int(np.prod(2*half));x0=r.uniform(-half,half,(n,3));v=r.normal(size=(n,3))*.16;x=(x0+v*(t-t0)+half)%(2*half)-half;x[0]=(0,0,0);v[0]=(.15,.05,0)
    d=kf(pull,(0,2.7),(1,7.6));f=1500.;zz=x[:,2]+d;ok=zz>.7;s=f/np.maximum(zz,.7);xy=np.stack([960+x[:,0]*s,520-x[:,1]*s],1)
    lam=wide;k=v[:,:2]/np.linalg.norm(v,axis=1)[:,None]*2*np.pi/(lam*.9)/s[:,None];k[:,1]*=-1;coh=np.exp(-.5*(v[:,2]/np.linalg.norm(v,axis=1)*2.2)**2)
    hue=r.uniform(-1,1,n);c0=np.stack([.10+.30*np.clip(hue,0,1)+.05*np.clip(-hue,0,1),.55-.18*abs(hue),.95-.25*np.clip(-hue,0,1)],1);c0[hue<-.4]=[.05,.70,.55];c1=np.array([.10,.50,.95]);C=c0*(1-same)+c1*same;C=C*(1-gold)+CO*1.05*gold
    ph=r.uniform(0,6.28,n)*(1-gold)+3.6*(t-t0);k=k*(1-gold)
    edge=np.clip((half[2]-abs(x[:,2]))/.5,0,1)*np.clip((half[0]-abs(x[:,0]))/.5,0,1)*np.clip((half[1]-abs(x[:,1]))/.5,0,1);fz=np.clip((zz-.7)/.6,0,1)
    g=A*.62*edge*fz*(2.6/zz)**.6*(1-.30*pull)*(.55/max(lam,.55))**.75;g[0]=A*.95*(1-.30*pull)*(.55/max(lam,.55))**.75
    packets(xy[ok],(lam*.40*s)[ok],k[ok],ph[ok],C[ok]*g[ok][:,None],(coh*(1-gold))[ok])
    m=mark*fz*edge;m[0]=mark;dots(xy[ok],np.clip(11*2.6/zz,3,14)[ok],np.array([1.1,1.25,1.4])[None]*m[ok][:,None],2)
    return xy,s
def s_overlap(t,f):
    clear();a,b=q('d1')-.2,q('e1')-.4;pull=ss(q('d1')+1.9,q('d1',2)+1.2,t);w=.34+1.04*ss(q('d1',1)-.9,q('d1',2)+1.2,t)
    same=ss(q('d2',1)-.1,q('d2',1)+2.6,t);mk=1-ss(q('d2',1)+.1,q('d2',1)+2.2,t)
    xy,s=pk(t,a,w,pull,same,0.,mark=mk,A=1.05)
    A=win(t,q('d1')+.3,q('d1',1)+.6);
    if A>0:
        x,y=xy[0];text('atom (dot enlarged)',x+30,y+70,28,'i',tW,A);line([[x+12,y+16],[x+40,y+44]],np.array(tW)*.4*A,1.)
    text('Which atom is which?',960,985,46,'c',tW,win(t,q('d2',1),q('d3')+.2),'m')
    return dict(fade=ss(a,a+.5,t)*(1-ss(b-.3,b+.1,t)))
# -------------------------------------------------- coins
YW=[.10,-.06,.05,-.12,-.08,.13,.09,-.04]
def tossplan():
    P=[]
    for i,(fa,te) in enumerate((((1,1),q('e1',1)),((0,0),q('e1',2)),((1,0),q('e1',3)),((0,1),q('e1',4)))):
        for j in range(2): P.append((i,j,fa[j],te-.98+.05*j+.1))
    return P
DRAW=False
class Drawn(Exception): pass
def draw_rest(f): # draw the resting picture of frame f into the cache, nothing else
    global DRAW
    DRAW=True
    try: [fn for a,fn in SC if f/24>=a][-1](f/24,f)
    except Drawn: pass
    finally: DRAW=False
def pt_coins(prs,c,f,z=1.): 
    s=(960,540) if LOW else (1600,900);k=hashlib.md5(np.round(prs,4).tobytes()+c.tobytes()+bytes([LOW])).hexdigest();p=f'cache/c_{k}.npy' # resting coins are drawn once
    still=np.abs(prs[0]-prs[-1]).max()<1e-4
    # A resting picture is drawn once and reused. In the original run four processes shared the work, so which frame drew it
    # first was partly chance. That frame decides the noise pattern and the last 0.0001 of the pose, so the frame numbers are
    # kept in coin_seeds.json. The frame that drew it used full precision; frames that reused it read half precision.
    # A negative number means every frame reused it.
    sd=SEEDS.get(k,f) if still else f
    if DRAW or not still or f==sd:
        im=PT.render(c,prs,K.LI,[],K.ENV,8,2 if LOW else SPP['coin']+2*still,f,*s)
        if still: np.save(p+f'.{os.getpid()}.npy',im.astype('f2'));os.replace(p+f'.{os.getpid()}.npy',p)
        if DRAW: raise Drawn
    else:
        if not os.path.exists(p): draw_rest(abs(sd))
        im=np.load(p).astype('f4')
    put(im,z);fb.use();add()
def s_coins(t,f):
    e=q('e1');NS=4;sub=[t+(k/NS-.5)*.5/24 for k in range(NS)];pr=[]
    lift=ss(q('e3')+.2,q('e3',1)+.2,t);mrg=ss(q('e3',1)-.1,q('e4')-.3,t);cen=ss(q('e4')-.2,q('e4')+.9,t);same=ss(q('e2')+.7,q('e2')+2.4,t);sw=ss(q('e2',2)+.6,q('e3')+1.6,t)
    X=[-9.0,-3.0,3.0,9.0]
    for (i,j,fa,te) in tossplan():
        row=[]
        for tk in sub:
            x=X[i]+(j-.5)*2.7;z=0.;yaw=YW[i*2+j]
            if i==3: # identical now: swap places, slide over, coincide with the third pair
                an=np.pi*sw;x=X[3]+(j-.5)*2.7*np.cos(an);z=(j-.5)*2.7*np.sin(an);jj=1-j;yaw=yaw*(1-sw)+YW[2*2+jj]*sw;x=x+(X[2]-X[3])*mrg
            x=x+3.0*cen
            on=ss(te-.5,te,t)
            p,R=K.pose(tk,te,.95,fa,x,z,(1,0,.12*(j-.5)),3,yaw,prev=1)
            if tk<te: p=p+np.array([0,0,16.]) # waits outside the frame
            if i==3 and mrg>0: p=p+np.array([0,.21*np.sin(np.pi*min(mrg*1.0,1)),0])
            row.append(K.coin(p,R,j*(1-same)))
        pr.append(row)
    pr=np.array(pr).transpose(1,0,2);g=1+.05*(t-e)/33;cc=PT.cam((0,21.5,17),(0,.4,1.0),32.5,.05);pt_coins(pr,cc,f,g)
    PJ=lambda x,y,z:(lambda a:(960+(a[0]-960)*g,540+(a[1]-540)*g))(PT.proj(cc,(x,y,z)))
    ends=q('e5')-.5
    m4=win(t,q('e1',6)+.1,q('e2')+.6);m3=win(t,q('e4',1)+.2,q('e5')-.1)
    for i in(0,1):
        x,y=PJ(X[i]+3.0*cen,0,2.6);text('match',x,y+10,38,'im',tAM,max(m4,m3),'m')
    for i in(2,3):
        x,y=PJ(X[i]+3.0*cen,0,2.6);text('no match',x,y+10,34,'i',tG,m4 if i==3 else max(m4,m3),'m')
    text('2 of 4',960,900,64,'cb',tW,m4,'m');text('2 of 3',960,900,64,'cb',tAM,m3,'m')
    a=win(t,q('e3')+.0,q('e3',1)+.1)
    if a>0:
        for i in(2,3): x,y=PJ(X[i],0,2.6);text('one head, one tail',x,y+10,32,'i',tW,a,'m')
    return dict(expo=1.12,fade=ss(e-.55,e-.05,t)*(1-ss(ends-.0,ends+.35,t)))
RG=np.random.default_rng(21);YG=RG.uniform(-.22,.22,100)
def faces(k,h=None):
    r=np.random.default_rng(100+k);return (r.random(100)<.5).astype(int) if h is None else np.where(np.argsort(np.argsort(r.random(100)))<h,1,0)
TOSS=None
def plan():
    global TOSS
    if TOSS is None:
        a=q('e5',1);TOSS=[(-9,faces(0)),(q('e5')+.35,faces(1)),(q('e5',1)+.7,faces(2)),(q('e6')+1.2,faces(3)),(q('e6')+3.4,faces(4)),(q('e7')+.15,faces(5,23)),(q('e7')+2.0,faces(6,71)),(q('e7')+3.75,faces(7,100))]
    return TOSS
def s_hundred(t,f):
    P=plan();n=max(i for i,(tt,_) in enumerate(P) if t>=tt-.02);n=max(n,1);t0,F=P[n];Fp=P[n-1][1];NS=4;same=ss(q('e7')-1.0,q('e7')+.05,t)
    d=np.random.default_rng(n).uniform(0,.22,100);tr=np.random.default_rng(n+50).integers(2,4,100);sub=[t+(k/NS-.5)*.5/24 for k in range(NS)];pr=[]
    for i in range(100):
        x,z=(i%10-4.5)*2.85-6.2*0,(i//10-4.5)*2.85;row=[]
        for tk in sub:
            p,R=K.pose(tk,t0+d[i],.8,F[i],x,z,(1,0,YG[i]),int(tr[i]),YG[i],prev=Fp[i]);p[1]=K.HC+(p[1]-K.HC)*.62;row.append(K.coin(p,R,(i*7919%100>=50)*(1-same)))
        pr.append(row)
    u=ss(q('e5')-.2,q('f1'),t);cc=PT.cam((0,43-2*u,15.),(8.2,0,.9),40,.04);cc=PT.cam((8.2,44,14.),(8.2,0,.9),40,.03);pt_coins(np.array(pr).transpose(1,0,2),cc,f,1+.035*u)
    a0=q('e6')+.2;nh=int(F.sum());set_=ss(t0+1.15,t0+1.35,t)*(1 if n+1>=len(P) else 1-ss(P[n+1][0]-.12,P[n+1][0],t))
    x=1235;A=win(t,q('e5',1)-.2,q('f1')-.35)
    text('heads',x,330,34,'i',tG,A*set_);text(str(nh),x+110,336,76,'im',tAM if nh==100 else tW,A*set_)
    B=win(t,q('e6')+2.2,q('e7')-.2)
    text('100 ordinary coins, all heads:',x,560,32,'i',tG,B);text('1 in 1,267,650,600,228,',x,625,44,'im',tW,B);text('229,401,496,703,205,376',x,685,44,'im',tW,B)
    D=win(t,q('e7')+.3,q('f1')-.35)
    text('100 identical coins, all heads:',x,560,32,'i',tG,D);text('1 in 101',x,640,72,'im',tAM,win(t,q('e7',1)+.7,q('f1')-.35))
    if D>0:
        xs=x+np.arange(101)*5.4
        for i,xx in enumerate(xs): 
            hot=set_ if i==nh and n>=5 else 0;line([[xx,768-26*hot],[xx,790]],(np.array([.22,.26,.32])*(1-hot)+np.array([1.3,.7,.2])*hot)*D,1.1+1.6*hot)
        text('0',x,828,26,'i',tG,D,'m');text('100',xs[-1],828,26,'i',tG,D,'m');text('101 possible results, all equally likely',x+270,872,28,'i',tW,D,'m')
    return dict(expo=1.12,fade=ss(q('e5')-.12,q('e5')+.3,t)*(1-ss(q('f1')-.35,q('f1')-.05,t)))
# -------------------------------------------------- Bose, Einstein
def paper_tex():
    n=1500;m=1000;im=PT.Image.new('RGB',(2*n,m),(232,222,200));d=PT.ImageDraw.Draw(im);ink=(38,32,30);F=PT.fnt;g='cormorant-garamond-latin-';ital=g+'500-italic';reg=g+'500-normal';b=g+'600-normal'
    c=lambda s,x,y,f,z,an='ma',col=ink:d.text((x,y),s,font=F(f,z),fill=col,anchor=an)
    c('Zeitschrift für Physik, volume 26, 1924',n/2,150,ital,50);d.line([(n*.3,240),(n*.7,240)],fill=ink,width=2);c('Planck’s Law and the',n/2,300,b,104);c('Hypothesis of Light Quanta',n/2,415,b,104);c('Satyendra Nath Bose',n/2,600,reg,70);c('title in English; first published in German, translated by Albert Einstein',n/2,820,ital,38,col=(110,98,86))
    x=n+n/2;c('Einstein to Paul Ehrenfest, 1924',x,170,ital,52);d.line([(n+n*.3,262),(n+n*.7,262)],fill=ink,width=2);c('“The theory is beautiful,',x,345,ital,116);c('but does it also have some truth?”',x,480,ital,100);c('letter of 29 November 1924, English translation',x,820,ital,38,col=(110,98,86))
    a=np.asarray(im).astype('f4')/255;return (a**2.2*.8).astype('f4').copy()
def s_paper(t,f,k):
    tx=lazy('paper',paper_tex);a=0 if k==0 else 0;t0,t1=((q('f1')-.05,q('f2')-.1) if k==0 else (q('f2',2)-.25,q('g1')-.15));u=(t-t0)/(t1-t0);y=-.12 if k==0 else .09;R=PT.rot((0,1,0),y)
    pr=[PT.prim(0,6,(0,.05,0),(10.5,.05,7.),(1,1,1),.5,R,ex=(.5*k,.5))]
    r=np.random.default_rng(3+k)
    spots=((-13.6,4.2,1),(-12.4,6.7,0),(12.9,-6.2,1)) if k==0 else ((13.4,5.0,1),(-13.,-5.4,0))
    for x,z,fa in spots: p,Rr=K.pose(9,0,1,fa,x,z,(1,0,0),1,r.uniform(-.5,.5));pr.append(K.coin(p,Rr,0))
    c=PT.cam((1.5-3*u if k==0 else -1.5+3*u,23-1.5*u,14.5),(0,0,.4),36,.10);s=(960,540) if LOW else (1600,900)
    put(PT.render(c,np.array(pr),K.LI,[],K.ENV,8,2 if LOW else 4,f,*s,tex=tx));fb.use();add()
    return dict(expo=1.05,fade=ss(t0,t0+.45,t)*(1-ss(t1-.4,t1,t)))
def ladL(t):
    N=120;kt=kf(t,(q('f2',1)-.3,7.),(q('f2',1)+1.0,6.4),(q('f2',1)+4.0,.55),(170,.5));j=np.arange(0,60);g=(j+1)*(j+2)/2;a,b=-60.,0.-1e-9
    for _ in range(50):
        c=(a+b)/2;s=(g/np.expm1((j-c)/kt)).sum();a,b=(c,b) if s<N else (a,c)
    cm=np.cumsum(g/np.expm1((j-b)/kt));return np.searchsorted(cm,np.random.default_rng(4).permutation(N)+.5).astype(float)
def s_ladder(t,f):
    clear();N=120;L=np.mean([ladL(t+d) for d in np.linspace(-.16,.16,7)],0)
    x0=960;y0=900;dy=52
    for i in range(16):
        w=130+300*np.sqrt(i/3.);line([[x0-w,y0-i*dy],[x0+w,y0-i*dy]],CB*(.5 if i==0 else .22),1.6 if i==0 else 1.1)
    r=np.random.default_rng(9);xo=r.uniform(-1,1,N);ph=r.uniform(0,6.28,N)
    y=y0-L*dy;gd=np.clip(1-L*1.4,0,1);w=(130+300*np.sqrt(np.maximum(L,0)/3))*.92;xy=np.stack([x0+xo*w*np.cos(ph+ t*.5*0)+w*.25*np.sin(t*1.1+ph),y-14],1)
    C=np.array([.15,.6,1.2])[None]*(1-gd[:,None])+np.array([1.4,.66,.16])[None]*gd[:,None];dots(xy,17,C*.95*np.clip(16-L,0,1)[:,None],2)
    A=win(t,q('f2')+.2,q('f2',2)-.5);text('one single state',x0+190,y0+10,34,'i',tAM,A*ss(q('f2',1)+2.2,q('f2',1)+3,t));text('energy',x0-640,y0-8*dy,30,'i',tG,A,'r');arrow((x0-610,y0),(0,-15*dy),np.array(tG)*.5*A,1.4,16)
    text('Einstein, 1924–25: cool the atoms',960,1010,32,'i',tW,win(t,q('f2')+.4,q('f2',1)+3.2),'m')
    return dict(fade=ss(q('f2')-.1,q('f2')+.4,t)*(1-ss(q('f2',2)-.6,q('f2',2)-.3,t)))
# -------------------------------------------------- the sea becomes one wave
def Tsea(t): return float(np.interp(t,[0,q('g2'),q('g2',1),q('g2',1)+4.6,q('g3',2,1)+.2,q('g4',1)+1.2,q('g4',2,1)+1,400],[1.22,1.22,1.05,.85,.85,.42,.3,.25]))
def s_sea(t,f,end=False):
    T=np.mean([Tsea(t+d) for d in np.linspace(-.6,.6,7)]) if not end else .2;S=sea();h,k,fr,_=S.field(T,t);top=S.top()
    if end: t0=q('j1',3)-.1;u=ss(t0,DUR,t);az=-.5+.5*u;c=Cam((23*np.sin(az),9.5-1.5*u,23*np.cos(az)),(0,.2,0),36)
    else: t0=q('g1');u=ss(t0,q('h1'),t);az=.55-.75*u;d=kf(t,(t0,15),(q('g2',1)+3,21),(q('h1'),22));c=Cam((d*np.sin(az),d*.42,d*np.cos(az)),(0,.3,0),36)
    surf(h/top,k,c,(13.,13.),2.2,0,.62,1.25)
    if end:
        text('Bose–Einstein Condensate',960,215,84,'cb',(1,.95,.87),win(t,q('j2',1,1)+.7,DUR+2,1.2),'m',1)
        return dict(fade=ss(t0,t0+.7,t)*(1-ss(DUR-2.2,DUR-.3,t)),expo=1.05)
    a=win(t,q('g1',1)+.2,q('h1')-.5)
    text('atoms in the one shared wave',1330,955,30,'i',tG,a,'r');text('%d%%'%int(round(fr*100)),1350,958,52,'im',tAM,a)
    text('blue: scattered atoms     gold: the shared wave',960,1018,24,'i',tG,a,'m')
    b=win(t,q('g3',1)+.2,q('g3',2)+.4)
    text('ordinary atoms at the same temperature: 1 in 100,000 in the lowest state',960,95,30,'i',tW,b,'m')
    return dict(fade=ss(t0-.15,t0+.7,t)*(1-ss(q('h1')-.45,q('h1')-.1,t)),expo=1.05)
# -------------------------------------------------- 1995
def s_lab95(t,f):
    a=q('h1')-.1;b=A95;u=ss(a,b,t);lab_(f,t,.12+.22*u,.13,15.5+2*u,25,.10,1.8,0.)
    A=win(t,q('h1',1)+.6,b-.2);text('JILA, Boulder, Colorado',960,925,44,'c',tW,A,'m');text('5 June 1995',960,985,34,'i',tG,A,'m')
    return dict(expo=1.12,fade=ss(a,a+.45,t)*(1-ss(b-.35,b,t)))
A95=q('h1',1)+7.75
def img(a,x,y,sx,sy,al,cold):
    t=ctx.texture((a.shape[1],a.shape[0]),1,a.astype('f4')[::-1].tobytes() if 0 else a.astype('f4').tobytes(),dtype='f4');t.filter=(moderngl.LINEAR,)*2;t.use(0);IP['s']=0;IP['r']=(x,y,sx,sy);IP['a']=float(al);iv_.render(moderngl.TRIANGLE_STRIP,4);t.release()
IP=ctx.program(vertex_shader='#version 330\nuniform vec4 r;out vec2 u;void main(){u=vec2(gl_VertexID%2,gl_VertexID/2);vec2 p=r.xy+(u*2.-1.)*r.zw;gl_Position=vec4(p.x/960.-1.,1.-p.y/540.,0,1);}',fragment_shader='#version 330\nin vec2 u;out vec4 o;uniform sampler2D s;uniform float a;void main(){float v=texture(s,u).r;o=vec4(vec3(.50,.53,.57)*exp(-2.6*v),1)*a;}')
iv_=ctx.vertex_array(IP,[])
def s_fly(t,f):
    # the released cloud flying apart, then its shadow (same calculated cloud)
    clear();G=tof();r=np.random.default_rng(6);n=5000;a=A95;b=q('h2')-.25;s=ss(a+.2,a+1.9,t)*.92+.08;x=r.normal(size=(n,3));c=Cam((0,.5,12),(0,0,0),34);xy,z=c(x*1.75*s);ph=1-ss(a+2.0,a+2.6,t)
    dots(xy,60/z,np.array([1.,.26,.12])[None]*.34*ph/np.sqrt(max(s,.15)),2)
    al=ss(a+2.0,a+2.6,t)
    if al>0: img(G[0][50:450,50:450]/G[0].max()*.8,960,500,430,430,al,0);text('its shadow (calculated)',960,990,32,'i',tW,al,'m')
    fl=np.exp(-((t-a-2.05)/.07)**2)*.5
    if fl>.01: blob(960,500,900,900,np.array([.9,.95,1.])*fl)
    return dict(fade=ss(a,a+.35,t)*(1-ss(b-.3,b,t)))
def s_peaks(t,f):
    G=tof();t0=q('h2')-.2;g=[ss(q('h2')+.3,q('h2')+2.6,t),ss(q('h2',1)+.6,q('h2',1)+2.4,t),ss(q('h2',3)+.2,q('h2',3)+2.2,t)]
    n=640;xi=np.linspace(-1,1,n);h=np.zeros((n,n),'f4');mx=[1.9*G[0].max(),0,0]
    sc=[.36/G[0].max(),.78/G[1].max(),1./G[2].max()]
    from scipy.ndimage import map_coordinates
    Z=lazy('pkz',lambda:[resz(G[i],n) for i in range(3)])
    for i in range(3): h+=Z[i]*sc[i]*g[i]
    X=float(kf(t,(t0,-4.6),(q('h2',0,1)-.2,-4.6),(q('h2',1)+1.2,-.2),(q('h2',2,1),0),(q('h2',3)+1.4,4.4),(q('h2',4)-.3,4.4),(q('h2',4)+1.4,0)));D=float(kf(t,(t0,13),(q('h2',4)-.4,12.4),(q('h2',4)+1.6,20.5)));az=.16*np.sin((t-t0)*.16)-.12
    c=Cam((X+D*np.sin(az),D*.43,D*np.cos(az)),(X,1.25,0),34);surf(h,h*0,c,(8.6,8.6),3.6,1,.80,1.1,b=np.clip(h**.62,0,1))
    A=lambda i,e:win(t,q('h2',i)+.8,q('i1')-.4)
    for i,(s,ii) in enumerate((('just too warm',0),('a little colder',1),('colder still',3))):
        p,_=c([[-4.7+4.7*i,0,2.9]]);text(s,p[0,0],p[0,1]+34,32,'i',tW,A(ii,0)*float(np.clip((p[0,0]-140)/160,0,1)),'m')
    text('height: how many atoms ended up there (calculated; each cloud drawn to its own scale)',960,1035,24,'i',tG,win(t,t0+1.2,q('i1')-.4),'m')
    return dict(fade=ss(t0,t0+.45,t)*(1-ss(q('i1')-.4,q('i1')-.1,t)))
def resz(g,n):
    from scipy.ndimage import map_coordinates
    i=[i for i in range(3) if tof()[i] is g or np.array_equal(tof()[i],g)][0];hf=8.6;um=lambda w:w*150/2.35;x=np.linspace(-hf,hf,n);cx=-4.7+4.7*i;X,Y=np.meshgrid(x-cx,x);u=(X*200/2.6+250)/500*499;v=(Y*200/2.6+250)/500*499;o=map_coordinates(g,[v,u],order=1,cval=0);w=np.clip((2.75-np.hypot(X,Y))/1.5,0,1);return (o*w*w*(3-2*w)).astype('f4')
# -------------------------------------------------- two condensates collide
def s_fringe(t,f):
    B=gpB();O=gpO();tn=B['t'];t0=q('i1')-.1;first=t<q('i2',1)-.0
    if first: tm=np.interp(t,[q('i1',2),q('i2',0,1)],[0,.040])
    else: tm=np.interp(t,[q('i2',1)+.5,q('i2',1,1)+1.4],[0,.040])
    fi=np.interp(tm,tn,np.arange(len(tn)));i=min(int(fi),len(tn)-2);w=fi-i
    if first: # warm clouds: free flight of a thermal gas, densities add
        g_=(np.arange(600)-299.5)*B['px'];sg=np.hypot(11.,1.3e3*tm);gx=np.exp(-(g_-25)**2/2/sg**2)+np.exp(-(g_+25)**2/2/sg**2);d=gx[:,None]*np.exp(-g_**2/2/sg**2)[None]
    else: d=B['d'][i]*(1-w)+B['d'][i+1]*w
    ref=O['d'][i]*(1-w)+O['d'][i+1]*w;pk_=(ref+ref[::-1]).max() if not first else d.max()/.95;h=(d/pk_).T.astype('f4') # rows=y, cols=x
    m=600;h=h[:m,:m]
    # view window grows with the cloud
    half=252.;u=ss(t0,q('j1'),t);zoom=float(kf(tm,(0,.42),(.02,.75),(.04,1.))) if 1 else 1
    az=-.25+.35*u;e=float(kf(t,(t0,.72),(q('i3'),.72),(q('i3',1)+1.5,1.12),(q('j1'),1.05)));D=19*zoom
    c=Cam((D*np.sin(az)*np.cos(e),D*np.sin(e),D*np.cos(az)*np.cos(e)),(0,0,0),34);surf(h,h*0,c,(8.6,8.6),1.25*zoom**.5,1,.86,1.12,b=np.clip(h*.9,0,1)**.8)
    a1=win(t,q('i2')+.1,q('i2',1)-.1);text('ordinary atoms: the clouds simply add up',960,985,34,'i',tW,a1,'m')
    a2=win(t,q('i2',1)+.6,q('i3',1));text('two condensates (calculated)',960,985,34,'i',tAM,a2,'m')
    a3=win(t,q('i3',1)+.5,q('j1')-.4)
    text('stripes about 0.015 mm apart',960,985,34,'i',tW,a3,'m')
    return dict(fade=ss(t0,t0+.45,t)*(1-ss(q('j1')-.4,q('j1')-.1,t))*(1-.999*win(t,q('i2',1)-.3,q('i2',1)+.55,.28,.3)))
def s_recap(t,f):
    a,b=q('j1')-.1,q('j1',1)-.05;u=ss(a,b,t);lab_(f,t,-.1+.12*u,.13,19-3*u,24,.12,1.7,0.);return dict(expo=1.12,fade=ss(a,a+.45,t)*(1-ss(b-.3,b,t)))
def s_recap2(t,f):
    clear();a,b=q('j1',1)-.05,q('j1',3)-.1;pk(t,a-4,.34+1.04*ss(a,q('j1',1,1)-.2,t),.55+.35*ss(a,b,t),ss(q('j1',2)-.6,q('j1',2)+.3,t),ss(q('j1',2)+.2,b+.2,t),seed=8,mark=1-ss(q('j1',1,1)-.8,q('j1',2)+.4,t));return dict(fade=ss(a,a+.35,t)*(1-ss(b-.35,b,t)))
SC=[(0,s_open),(q('b1')-.35,s_wave),(q('c1')-.1,s_laser),(q('c2')-.1,s_bowl),(q('d1')-.1,s_overlap),(q('e1')-.55,s_coins),(q('e5')-.12,s_hundred),(q('f1')-.05,lambda t,f:s_paper(t,f,0)),(q('f2')-.1,s_ladder),(q('f2',2)-.25,lambda t,f:s_paper(t,f,1)),(q('g1')-.15,s_sea),(q('h1')-.1,s_lab95),(A95,s_fly),(q('h2')-.2,s_peaks),(q('i1')-.1,s_fringe),(q('j1')-.1,s_recap),(q('j1',1)-.05,s_recap2),(q('j1',3)-.1,lambda t,f:s_sea(t,f,True))]
def frame(t,seed=None):
    f=int(round(t*24));QT.clear();s=[fn for a,fn in SC if t>=a][-1];o=s(t,f) or {};finish(f,o.get('expo',1.),1.,o.get('bk',.085));flush()
    k=float(o.get('fade',1.));a=read()
    return a if k>.999 else (a.astype('f4')*k).astype('u1')
