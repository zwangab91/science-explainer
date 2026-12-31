VEGA=dirv(-80.7653,38.7837);S0=dirv(-72,30);S1=dirv(-79.5,37.2)
def seg(a,b): return a,b
def nrm(v): return v/np.linalg.norm(v)
def quote(l1,l2,who,t,a,b,y=760):
    A=win(t,a,b,.8,.6);lab(l1,960,y,A,46,tW,'ci');
    if l2: lab(l2,960,y+58,A,46,tW,'ci')
    lab(who,960,y+(124 if l2 else 66),A*.9,26,tG,'i')
HO='The lines of hydrogen'
# ================= 1. opening sky
def s_open(t):
    e3=q('a3',2);u=ss(5.0,q('a2')+1,t);fov=float(46-30*u);ctr=nrm(S0*(1-u)+S1*u);dk=1-.55*win(t,q('a2')+2.0,q('a3')+.3,1,.8)
    un=float(ss(e3+.3,e3+2.2,t));c,v=sky(ctr,fov,t,w=dk*float(ss(0,1.4,t))*(1-.75*un),hz=float(1-ss(8.,13.5,t)),vb=1.6+1.2*float(u),roll=nrm(dirv(-79.5+180,20)*-.0+np.array([0,0,1.])))
    T=win(t,.9,4.7,1.0,.6);lab('ATOMIC SPECTRA',960,470,T,104,tW,'cb',tr=14);lab('How we know what the stars are made of',960,545,T,36,(.80,.86,.95),'ci',tr=1)
    a=win(t,q('a1',1),q('a2')-.2);lab('Vega',v[0]+34,v[1]-14,a,38,tW,'ci','l');lab('about 240 trillion km away',v[0]+34,v[1]+24,a,24,tG,'i','l')
    quote('“It is inconceivable that we should ever be able to study,','by any means whatsoever, their chemical … structure.”','Auguste Comte, on the stars, 1835',t,q('a2')+2.4,q('a3')+.2)
    if un>0:
        w=1500*un;y=v[1];strip(cont(VEG,395,695,2.),v[0]-w/2,y-3-37*un,w,6+74*un,a=min(1,un*3),g=.85);dots([v],30,(1.6,1.75,2.)*np.array(1-un*.8))
# ================= 2. prism and sunlight
FL=[(396.8,'H'),(430.8,'G'),(486.1,'F'),(517.0,'b'),(527.0,'E'),(589.3,'D'),(656.3,'C')]
def pzoom(t,a,b): # push into the strip on the card
    u=float(ss(a,b,t));s,_=PRC(np.array([*_c,(ZA+ZB)/2]));z=np.exp(np.log(1.04)*(1-u)+np.log(5.2)*u);T=np.array([s[0]/1920,1-s[1]/1080]);k=(1-1/z)/(1-1/5.2)*1.0;c=np.array([.5,.5])*(1-min(k,1))+T*min(k,1);h=.5/z;c=np.clip(c,h,1-h);return z,c,u
def s_prism(t):
    b=q('b1',1);r=float(ss(b-.6,b+1.7,t)+ss(b+2.6,b+4.6,t));z,c,u=pzoom(t,q('b2')+.1,q('b2',1)+.7);d0=float(ss(q('b1')-.5,q('b1')+3,t))
    prism(t,r,z*(1+.05*float(ss(q('b1')-1,q('b2'),t))*(1-u)),c,amb=.50+.12*(1-d0))
    lab('sunlight',300,560,win(t,b+.6,q('b2')-.2),28,tG,'i')
W0,W1=392.,698.
def s_sun(t):
    b2=q('b2',1);b3=q('b3');ec=q('b3',1)-.35;k=float(ss(b2+.5,b3+.6,t))
    ce=545*(1-k)+517.4*k;hw=np.exp(np.log(153)*(1-k)+np.log(3.4)*k);l0,l1=ce-hw,ce+hw
    h=float(170+ (330)*ss(b2-.6,b2+1.4,t));u=float(ss(ec-.05,ec+1.0,t));X=1-u
    if X>0: strip(cont(SUN,l0,l1,1.5),0 if t>b2+.5 else 0,540-h/2,1920,h,a=X)
    lab(f'{l0:.0f} nm',40,540+h/2+44,win(t,b2+.8,ec-.3)*.8,24,tG,'i','l');lab(f'{l1:.0f} nm',1880,540+h/2+44,win(t,b2+.8,ec-.3)*.8,24,tG,'i','r')
    fx=q('b4')-.5;f=float(ss(fx,fx+1.0,t));N=30
    if u>0 and f<1:
        d=(W1-W0)/N
        for i in range(N):
            ap=float(ss(i*.022,i*.022+.35,t-ec));sh=1+.0*i
            strip(cont(SUN,W0+i*d,W0+(i+1)*d,1.5),0+ (1-ap)*120,60+i*32,1920,28.5,a=ap*(1-f),g=.72)
        lab('The spectrum of sunlight, cut into rows, violet to red',960,1052,win(t,ec+.8,fx)*.9,22,tG,'i')
    if f>0:
        strip(cont(SUN,W0,W1,2.2),0,360,1920,300,a=f)
        for i,(l,s) in enumerate(FL): a=win(t,fx+1.0+.12*i,q('c1')-.5,.4,.5);x=lx(l,W0,W1);line([(x,672),(x,700)],np.array([.5,.55,.6])*a,1.2);lab(s,x,744,a,34,tW,'c')
        lab('Joseph Fraunhofer’s letters for the strongest lines',960,812,win(t,fx+2.2,q('c1')-.5),26,tG,'i')
# ================= 3. flame, salt, tubes
def s_flame(t):
    a=q('c1',1);na=float(ss(a+1.35,a+2.3,t));u=float(ss(q('c1')-.5,q('c2'),t));s,_=BUC(np.array([0,0,17]));T=np.array([s[0]/1920,1-s[1]/1080]);z=1.03+.12*u;h=.5/z;c=np.clip(T*(u*.8)+.5*(1-u*.8),h,1-h)
    burner(t,na,z,c,amb=.55-.2*na,grains=(a-.15,q('c2')+.4))
def s_fprism(t):
    b=q('c2');prism(t,float(.6+.4*ss(b-.4,b+.3,t)+ss(b+.3,b+1.3,t)),1.04+.05*float(ss(b-.5,b+3,t)),(.5,.5),amb=.38,flame=1)
def s_salt(t):
    b=q('c2',1);tw=q('c2',2);z=float(ss(tw-.1,tw+2.0,t));ce=545*(1-z)+589.29*z;hw=np.exp(np.log(153)*(1-z)+np.log(.95)*z);l0,l1=ce-hw,ce+hw
    g=float(1-ss(b+.1,b+1.3,t));strip(cont(SUN,l0,l1,0.),0,390,1920,300,a=1,g=.8*g);strip2=emis('Na',l0,l1,wpx=1.7+3*z)
    strip(strip2,0,390,1920,300,a=1. if g<=0 else 0,g=1.5*float(ss(b+.9,b+1.5,t))) if g<=0 else None
    a=win(t,q('c2',2)+2.0,q('c4')-.6)
    for w in(588.995,589.592): lab(f'{w:.1f} nm',lx(w,l0,l1),750,a,28,(1,.85,.55),'i')
    lab('Sodium',960,320,win(t,q('c3')+.4,q('c4')-.6),64,tW,'c')
EL=[('H','Hydrogen'),('He','Helium'),('Ne','Neon'),('Fe','Iron')]
def s_tubes(t):
    on=[float(ss(q('c4',i+1)-.12,q('c4',i+1)+.1,t)) for i in range(4)];c5=q('c5')-.35;f=float(ss(c5,c5+.8,t));u=float(ss(q('c4')-.6,c5+1,t))
    tubes(t,[o*(1-f) for o in on],1.07+.03*u,(.5,.47),amb=.45*(1-.9*f));cm=TUBC;m=ss(c5,c5+1.1,t)
    for i,(e,n) in enumerate(EL):
        s,_=cm(np.array([(i-1.5)*11,0,11]));x=float(zpt(s,1.085,(.5,.47))[0]);w=360*(1-m)+1240*m;X=(x-180)*(1-m)+500*m;Y=905*(1-m)+(190+i*180)*m;h=64*(1-m)+130*m;w,X,Y,h=map(float,(w,X,Y,h))
        strip(emis(e,392,700,wpx=1.6 if m<.5 else 1.5),X,Y,w,h,a=on[i],g=1.25)
        lab(n,x,1026,on[i]*(1-f),34,tW,'c');lab(n,440,Y+h/2+16,f,50,tW,'c','r')
TUBC=pj('tubes')
# ================= 4. the match
def s_match(t):
    d=q('d1');m=q('d2');k=float(ss(d+.3,d+3.2,t));ce=545*(1-k)+589.29*k;hw=np.exp(np.log(153)*(1-k)+np.log(1.35)*k);l0,l1=ce-hw,ce+hw;dn=float(ss(d+2.0,m-.15,t));o=float(ss(q('d3')+4.9,q('d3')+5.5,t))
    A=float(ss(d-.5,d+.3,t));g=1+.25*win(t,m,m+.7,.1,.6)
    y=float(150+ (1-dn)*0);strip(emis('Na',l0,l1,wpx=1.6+3.4*k),(1-dn)*-150*k,190,1920,270,a=A,g=1.3*g);strip(cont(SUN,l0,l1,1.35),0,540,1920,270,a=A,g=.8)
    lab('Salt in a flame',60,166,A*(1-o),30,tG,'im','l');lab('The Sun',60,866,A*(1-o),30,tG,'im','l')
    for w in(588.995,589.592):
        x=lx(w,l0,l1);a=win(t,m,e1-.5,.25);line([(x,462),(x,538)],np.array([1.,.78,.3])*a*1.2,1.6)
    a=win(t,q('d3')+.2,e1-.4);lab('Gustav Kirchhoff, 1859',960,960,a,40,tW,'c');lab('Auguste Comte, 1798–1857',960,1010,win(t,q('d3',1),e1-.4),28,tG,'c')
e1=q('e1')
# ================= 5. staircase
CST=lambda t:Cam((3.4+.5*np.sin(t*.07),-13.2,4.6),(.45,0,1.15),36,UP)
HL=[(3,656.28),(4,486.13),(5,434.05),(6,410.17)]
def hstrip(t,got,a,y=905,h=88):
    x,w=430,1060;L0,L1=392,692;strip(np.zeros((8,3)),x,y,w,h,a=a*.92,g=0.)
    e=np.zeros((1920,3));l=L0+(np.arange(1920)+.5)/1920*(L1-L0)
    for n,lam in HL:
        if got.get(n,0)>0: e+=(np.exp(-.5*((l-lam)/.5)**2)*got[n])[:,None]*(spectra.show(lam)*.9+.08*spectra.show(lam).max())
    strip(e,x,y,w,h,a=a,g=1.5);line([(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)],np.array([.10,.13,.18])*a,1.)
def drops(t):
    e2=q('e2');J=[(q('e2',2)+.1,.5,2,3),(q('e2',2)+1.35,.45,3,2),(q('e2',3)+.35,.9,2,3),
      (q('e3')+.55,.5,3,2),(q('e3',1)+.2,.7,2,3),(q('e4')+.35,.42,3,2),(q('e4')+1.35,.7,2,4),(q('e5')+.4,.45,4,2),(q('e5')+1.5,.75,2,5),(q('e6')+.35,.48,5,2)]
    r=q('e7');s=[(6,.0),(3,1.15),(5,2.1),(4,3.0),(6,3.9)];tt=r-.55
    J.append((q('e6')+1.45,.55,2,6))
    cur=6
    for n,d in s:
        J.append((r+.35+d*1.0,.42,n,2));
    for a,b in zip(s[:-1],s[1:]): J.append((r+.35+a[1]+.45,.4,2,b[0]))
    return sorted(J)
JP=drops(0)
def s_atom(t):
    a=win(t,e1-.6,q('e2',1)-.1,.8,.6);add();px=float(250*(1+.10*ss(e1,q('e2',1),t)));H1P(fb,c=(960.,560.),px=px,wt=float(a),t=float(t))
    lab('Hydrogen',960,130,a*float(ss(q('e1',1)+1,q('e1',1)+1.6,t)),56,tW,'c')
    b=a*float(ss(q('e1',2)+.1,q('e1',2)+.6,t));lab('one electron, spread out as a cloud',1290,330,b,28,tCY,'i','l');line([(1275,322),(1130,440)],np.array([.2,.45,.6])*b,1.3);b=a*float(ss(q('e1',2)+1,q('e1',2)+1.5,t));lab('one proton (drawn far too large)',1290,800,b,28,tAM,'i','l');line([(1275,790),(985,540)],np.array([.6,.4,.2])*b,1.3)
def s_stair(t):
    w=1.;cm=CST(t);on=2
    pos=bpos(2);got={};ph=None;pc=(0,0,0);PK=[]
    for T,d,a,b in JP:
        if t<T: break
        u=(t-T)/d
        if u<1: pos=hop(a,b,u,.35 if a>b else .55);on=0
        else: pos=bpos(b);on=b
        if b<a and u>.75:
            lam=dict(HL)[a];s=t-T-.75*d;tr=1.25;
            real=T>q('e4')-.1 or True
            if s<tr: PK.append((s/tr,lam))
            elif True: pass
            if s>=tr*.92 and T>=q('e3'): got[a]=max(got.get(a,0),float(ss(tr*.92,tr*1.2,s))*(1+1.0*np.exp(-(s-tr)*2.5)))
            if s<.5: ph=(*(bpos(2)+[0,-.5,.3]),float(6*np.exp(-s*6)));pc=spectra.show(lam)
    nb=t>q('e2',3)+.2 and t<q('e2',3)+1.5
    stairs(cm,HB,pos,br=1.15,w=w,gz=-1.5,ph=ph,pc=pc)
    for u,lam in PK:
        P0=bpos(2)+np.array([-.2,-.5,.3]);x1=430+1060*(lam-392)/300;tgt=screen2w(cm,x1,900,8.0);p=P0+(tgt-P0)*u**1.25;packet(cm,p,tgt-P0,lam,2.1,min(1,u*8)*(1-float(ss(.93,1,u))))
    A=float(ss(q('e3')-.5,q('e3')+.2,t));hstrip(t,got,A)
    a=float(ss(q('e2',1)+.2,q('e2',1)+.9,t))*(1-.65*float(ss(q('e3')+3,q('e3')+4,t)));p,_=cm(np.array([[-4.6,0,.05],[-4.6,0,2.9]]))
    lab('more energy',190,300,a,28,tG,'i');arrow((190,560),(0,-220),np.array([.35,.42,.52])*a,2.2,18)
    lab('Each step is one allowed energy. Step heights are to scale.',960,70,win(t,q('e2',1)+1,q('e3')+2.5),26,tG,'i')
    lab('The lowest step of all is far below. Drops onto it give ultraviolet light.',960,70,win(t,q('e7')-.2,q('f1')-.5),26,tG,'i')
    for (n,lam),nm,k in zip(HL,('red','blue-green','violet','violet'),('e4','e5','e6','e7')):
        b=win(t,q(k)+1.6,q('f1')-.5,.4,.4);lab(nm,430+1060*(lam-392)/300,1034,b if n<6 else 0,26,np.clip(spectra.show(lam)*1.1+.25,0,1),'im')
def screen2w(c,x,y,depth): return c.pos+c.R.T@(np.array([(x-960)/c.f,(540-y)/c.f,1.])*depth)
# ================= 6. string and waves
def s_string(t):
    A=[float(ss(q('f1',3)+d,q('f1',3)+d+.4,t)) for d in(.45,1.05,1.65)];base=float(ss(q('f1',1)-.3,q('f1',1)+.5,t));bad=q('f1',4);B=win(t,bad+.1,q('f2')-.4,.3,.4);D=1-.94*B;add()
    xs=[400,960,1520]
    for i in range(3):
        a=max(A[i],base if i==0 else 0)*D;X=np.linspace(-230,230,160);n=i+1;sh=np.sin(np.pi*n*(X+230)/460);am=62*np.cos(t*(9+3*i));Y=270+sh*am
        if a>0:
            for k in(-1,1): line(np.stack([xs[i]+X,270+k*62*sh],1),np.array([.10,.17,.24])*a,1.3)
            line(np.stack([xs[i]+X,Y],1),np.array([.95,.72,.35])*a*1.5,2.6);dots([(xs[i]-230,270),(xs[i]+230,270)],8,np.array([.7,.75,.8])*a,3)
            add();sc_=[58.,24.,11.6][i];ORB(fb,c=(float(xs[i]),1080-690.),px=sc_,wt=float(a*1.0),n=n)
            lab(['one loop','two loops','three loops'][i],xs[i],390,A[i]*D,28,tAM,'i');lab(['step 1','step 2','step 3'][i],xs[i],950,A[i]*D,30,tCY,'i')
    lab('A guitar string',960,130,win(t,q('f1',2)+.6,q('f2')-.4)*D,30,tG,'i');lab('Hydrogen: how likely the electron is to be at each distance from the nucleus. Blue and orange mark crest and trough. Simplest shapes, not to scale.',960,1040,win(t,q('f1',3)+.6,q('f2')-.4)*D,24,tG,'i')
    if B>0:
        X=np.linspace(-360,360,200);Y=np.sin(np.pi*2.5*(X+360)/720)*95*np.cos(t*13);line(np.stack([960+X,520+Y],1),np.array([1.,.25,.15])*B*1.5,3);dots([(600,520),(1320,520)],10,np.array([.8,.8,.8])*B,3);lab('two and a half: the end would have to be loose',960,700,B,32,(1,.62,.5),'i')
# four elements: real energy levels (eV above each staircase's first step shown)
LV=[('Hydrogen',[0,1.89,2.55,2.86,3.02]),('Helium',[0,1.14,2.90,3.19,3.77]),('Sodium',[0,2.10,3.19,3.62,4.12]),('Iron',[0,.86,1.49,2.18,2.40])]
def s_many(t):
    cm=Cam((0.+1.1*np.sin((t-q('f2'))*.16-.4),-20.5,6.0),(0,0,1.2),36,UP);bx=[]
    for k,(n,l) in enumerate(LV):
        g=float(ss(q('f2')-.4+k*.25,q('f2')+.6+k*.25,t))
        for i,e in enumerate(l): x=(k-1.5)*5.0+(i-2)*.86;bx.append((x-.43,x+.43,e*1.0*g-2.5*(1-g),1.0))
    stairs(cm,bx,None,w=2.6,gz=-1.2)
    for k,(n,l) in enumerate(LV): p,_=cm(np.array([(k-1.5)*5.0,-1.,-1.15]));lab(n,p[0],p[1]+40,float(ss(q('f2')+.3+k*.25,q('f2')+.9+k*.25,t)),40,tW,'c')
    lab('A few of each element’s measured energy levels, all to the same scale',960,1010,float(ss(q('f2')+1.5,q('f2')+2.2,t)),25,tG,'i')
# ================= 7. backwards
def s_absorb(t):
    cm=CST(t);g=q('g2');T1=g+2.55;T2=q('g2',1)+.0;pos=bpos(2);w=1.;br=1.15
    if t>T1: pos=hop(2,3,(t-T1)/.6,.55)
    pk=[]
    def fly(T,lam,hit):
        s=(t-T)/2.6;A=np.array([-10.,-1.0,1.5]);
        if hit: B=bpos(2)+np.array([0,-.05,.05]);u=(t-T)/(T1-T);
        else: B=np.array([10.,-1.6,1.9+.9*((lam*7)%5)/5]);A=np.array([-10,-1.8,.8+.9*((lam*7)%5)/5]);u=s
        if 0<u<1: pk.append((A+(B-A)*u,B-A,lam))
    fly(T1-1.7,656.28,1)
    for k,(dt,lam) in enumerate([(2.6,600),(3.0,530),(3.35,470),(3.8,575),(4.2,440),(4.6,500),(5.0,620),(5.4,550),(5.8,460),(6.2,590)]): fly(q('g2',2)-3.3+dt*.75,lam,0)
    ph=(*(pos+[0,-.4,.2]),float(5*np.exp(-(t-T1)*5))) if 0<t-T1<.8 else None
    stairs(cm,HB,pos,br=br,gz=-1.5,ph=ph,pc=spectra.show(656.))
    for p,d,lam in pk: packet(cm,p,d,lam,2.1)
    lab('red light, 656 nm: exactly one step’s worth',960,70,win(t,g+.6,q('g2',2)-.1),28,(1,.6,.52),'i');lab('any other color: wrong size, no effect',960,70,win(t,q('g2',2)+.1,q('g3')-.4),28,tG,'i')
# photons crossing the cool layer. x in px. 7 colors, one matches the atoms
COL=[430,470,505,540,589.3,615,650];rp=np.random.default_rng(12);NP=1500
P_T=np.sort(rp.uniform(-6,34,NP));P_L=rp.integers(0,7,NP);P_Y=rp.uniform(150,800,NP);P_XA=rp.uniform(700,1080,NP);P_A=rp.uniform(0,2*np.pi,NP)
AT=np.stack([rp.uniform(690,1090,120),rp.uniform(120,830,120)],1)
_a=np.argmin((AT[None,:,0]-P_XA[:,None])**2*.4+(AT[None,:,1]-P_Y[:,None])**2,1);P_AT=AT[_a];VP=470.
def s_gas(t):
    T0=q('g3')-.5;s=t-T0;ly=float(ss(q('g3',1)+.2,q('g3',1)+1.4,t));sun_=1.
    g4=q('g4');z=1+.75*float(ss(g4-.4,g4+1.2,t))*(1-float(ss(q('g4',3)-.3,q('g4',3)+1,t)));cx=960*(1-(z-1)/.75)+890*((z-1)/.75);cy=540*(1-(z-1)/.75)+475*((z-1)/.75)
    M=lambda x,y:np.stack([(np.asarray(x)-cx)*z+960,(np.asarray(y)-cy)*z+540],-1)
    c=M(-1500,475);add();SNP(fb,c=(float(c[0]),1080-float(c[1])),r=float(1960*z),t=float(t),wt=.95,dark=0.)
    p0=M(660,475)[0];p1=M(1115,475)[0];xx=np.linspace(p0,p1,40);b=np.sin(np.linspace(0,np.pi,40))**1.1;fill(np.stack([xx,np.zeros(40)],1),np.stack([xx,np.full(40,1080.)],1),np.array([.075,.050,.018])*(b*ly)[:,None],0.)
    on=ly>.5;dt=s-P_T;x0=462.;m=(dt>0)&(dt<9);xl=np.where(dt*VP+x0>1500,1500,dt*VP+x0);ye=P_L==4
    tabs=(P_AT[:,0]-x0)/VP;ab=ye&(T0+P_T+tabs>q('g3',1)+1.2)
    f=m&~ab&(xl<1500);xy=M(xl[f],P_Y[f]);col=spectra.show(np.array(COL))[P_L[f]];tail(xy,(np.array([1.,0]))[None]*42*z,col,z)
    # absorbed: bend gently to its atom, wait, leave in a random direction
    f=m&ab;d=dt[f];ta=tabs[f];A=P_AT[f];inn=d<ta;u=np.clip(d/ta,0,1)[:,None];P=np.stack([x0+(A[:,0]-x0)*u[:,0],P_Y[f]+(A[:,1]-P_Y[f])*u[:,0]**2],1)
    hold=.35;v=np.stack([np.cos(P_A[f]),np.sin(P_A[f])],1);o=d>ta+hold;P[o]=A[o]+v[o]*((d-ta-hold)[o]*VP*.8)[:,None];vis=(inn|o)
    # which leaves toward the observer cone? those that do reach the eye still count
    dr=np.where(o[:,None],v,np.array([[1.,0]]));xy=M(P[:,0],P[:,1]);k=vis&(P[:,0]>450-0*u[:,0]);C4=spectra.show(589.3);tail(xy[k],dr[k]*42*z,np.repeat(C4[None],k.sum(),0)*(np.clip(1.4-np.maximum(d-ta-hold,0)[k]*.45,0,1))[:,None],z)
    ex=np.zeros(len(AT));w=(~inn)&(~o);np.maximum.at(ex,_a[np.where(f)[0][w]],1.)
    if ly>0: dots(M(AT[:,0],AT[:,1]),(9+7*ex)*z,(np.array([.30,.36,.50])[None]*.6+ex[:,None]*C4*1.4)*ly);dots(M(AT[:,0],AT[:,1]),4.2*z,np.array([.42,.50,.66])*ly,3)
    # observer strip: expected light fraction in each color (yellow: only what still arrives)
    y=0.;L0,L1=400,690;dep=float(ss(q('g3',2)+.0,q('g3',2)+2.2,t));cc=cont(SUN,L0,L1,0.);l=L0+(np.arange(1920)+.5)/1920*(L1-L0);cc*=(1-.86*dep*np.exp(-.5*((l-589.3)/1.7)**2))[:,None]
    aS=float(ss(q('g3',0)+.6,q('g3',0)+1.4,t));sx=M(1500,0)[0]
    if z<1.7 and aS>0: STV(cc,float(sx),float(M(0,150)[1]),70*z,650*z,aS)
    k=(1-(z-1)/.75);lab('hot, bright depths',230,960,aS*k*.9,28,(.16,.10,.05) if 0 else tW,'im');lab('cooler gas',888,960,ly*k,28,tAM,'im');lab('what we see',1535,960,aS*k,28,tCY,'im')
    lab('A simplified picture. In the real Sun the gas thins out gradually, and the line colors reach us from its higher, cooler part.',960,1040,win(t,q('g4',3),q('h1')-.4)*.85,22,tG,'i')
def tail(xy,d,col,z=1.):
    if len(xy)==0:return
    d=np.broadcast_to(d,xy.shape);s=np.linspace(0,1,6);P=xy[:,None]-d[:,None]*s[None,:,None];line(P,(col[:,None]*(1-s)[None,:,None]**1.5*1.3),2.3*z);dots(xy,8*z,col*1.7)
SVP=Pass('uniform sampler2D s;uniform vec4 r;uniform float a;void main(){vec2 p=vec2(gl_FragCoord.x,1080.-gl_FragCoord.y);vec2 u=(p-r.xy)/r.zw;vec2 d=min(p-r.xy,r.xy+r.zw-p);float m=clamp(min(d.x,d.y)+.5,0.,1.);if(m<=0.){o=vec4(0);return;}o=vec4(texture(s,vec2(u.y,.5)).rgb*.85*a*m,a*m);}')
def STV(c,x,y,w,h,a): _st[1].write(np.ascontiguousarray(c.astype('f4')).tobytes());add();SVP(fb,s=_st[1],r=(x,y,w,h),a=float(a))
# ================= 8. helium
def s_ecl(t):
    a=q('h1',1);u=float(ss(a-1.5,q('h1',2)+1,t));r=330*(1+1.6*u);add();SNP(fb,c=(float(960-380*u-60),float(1080-(500+620*u*.55+40))),r=float(r),t=float(t),wt=1.,dark=1.)
    lab('Total eclipse, August 1868',1640,980,win(t,a+.4,q('h1',2)+.4),30,tG,'c')
def s_d3(t):
    b=q('h1',2)+.6;l0,l1=585.9,590.9;A=1.;hf=1-float(ss(q('h2',2)-.5,q('h2',2),t));e=emis('He',l0,l1,wpx=5);l=l0+(np.arange(1920)+.5)/1920*(l1-l0);na=emis('Na',l0,l1,wpx=5)
    lab('Light from the Sun’s edge',60,216,win(t,b,q('h2',1)-.2),30,tG,'im','l');strip(e,0,260,1920,250,a=1,g=1.35)
    k=float(ss(q('h1',3)-.2,q('h1',3)+.5,t));strip(na,0,570,1920,250,a=k*hf,g=1.2);lab('Sodium in a flame',60,866,k*(1-float(ss(q('h2',1)+.0,q('h2',1)+.4,t))),30,tG,'im','l')
    x=lx(587.56,l0,l1);a=win(t,q('h1',3)+1.4,q('h2')+1.2);line([(x,512),(x,568)],np.array([1.,.4,.2])*a,1.6);lab('no match',x,620,a,30,(1,.62,.5),'i')
    lab('587.6 nm',x,240,win(t,b+.5,q('h2',1)),28,(1,.9,.6),'i')
    f=q('h2',2);lab('HELIUM',960,700,win(t,f-.05,q('h3')-.0,.3,.5),110,tW,'cb',tr=16);lab('from helios, the Sun',960,780,win(t,q('h2',1)+1.6,q('h3')-.0),36,(1,.86,.6),'ci')
def s_bottle(t):
    z=2.7+.12*float(ss(q('h3')-.5,q('i1'),t));s,_=TUBC(np.array([-5.5,0,11.5]));T=np.array([s[0]/1920+.0,1-s[1]/1080]);on=[0,float(ss(q('h3')+.3,q('h3')+.5,t)),0,0];tubes(t,on,z,(T[0]+.069,T[1]),amb=.5)
    a=win(t,q('h3')+.8,q('i1')-.4);lab('Helium, found on Earth',1180,420,a,46,tW,'c','l');lab('William Ramsay, 1895',1180,474,a,30,tG,'i','l')
    strip(emis('He',392,700,wpx=1.6),1180,540,620,96,a=a,g=1.25)
# ================= 9. a thousand atoms
MBC=pj('marbles')
def fill2(y0,y1,a0,a1):
    if max(a0,a1)<.004: return
    add();z=np.zeros((2,2));X=np.array([0,1920.]);mk=lambda y,a:np.concatenate([np.stack([X,np.full(2,float(y))],1),np.zeros((2,3)),np.full((2,1),a),z],1);raw(_tri(mk(y0,a0),mk(y1,a1)),0)
def s_marb(t):
    n=q('i3',4);u=float(ss(n-.2,n+3.2,t));o=12*40+27;s,_=MBC(np.array([(o%40-19.5)*2,(o//40-12)*2,0.]));T=np.array([s[0]/1920,1-s[1]/1080]);z=1.0+.05*float(ss(q('i1')-1,n,t));z=float(np.exp(np.log(z)*(1-u)+np.log(5.2)*u));k=min((1-1/z)/(1-1/5.2),1);h=.5/z;c=np.clip(np.array([.5,.5])*(1-k)+T*k,h,1-h)
    e2=float(ss(q('i2')-.3,q('i2')+.6,t));e3=float(ss(q('i3')-.5,q('i3')+.5,t));dplate('marbles_amb',.44*(.45*(1-.55*e2)*(1-e3)+e3),z,c)
    ga=.93*win(t,q('i3',2)-.1,q('j1')-.5);fill2(815,920,0,ga);fill2(920,1080,ga,ga)
    f=.5*win(t,q('i1',0)+1.4,q('i3')-.3,.5,.5);fill2(0,1080,f,f)
    lab('Cecilia Payne, 1925',960,560,win(t,q('i1',0)+1.6,q('i2')-.2),64,tW,'cb')
    quote('“It is clearly impossible…”',None,'Henry Norris Russell, letter to Cecilia Payne, 1925',t,q('i2')+.4,q('i2',1)-.05,y=540)
    lab('She was right.',960,560,win(t,q('i2',1),q('i3')-.3,.3,.4),76,tW,'cb')
    for i,(tx,co) in enumerate([('about 920 hydrogen',(.75,.88,1.)),('nearly 80 helium',(1.,.80,.40)),('about 1 of everything else',(1.,.58,.52))]):
        lab(tx,[340,900,1510][i],986,win(t,q('i3',2+i)+.7,q('j1')-.6),46,co,'cb')
    lab('Modern values for the Sun’s surface',960,1046,win(t,q('i3',2)+.2,q('j1')-.6),28,tG,'i')
# ================= 10. your turn
def s_turn(t):
    b=q('j1',2);u=float(ss(b-.2,b+1.2,t));s=float(ss(q('j1')-.8,b,t));c,v=sky(nrm(S1*(1-s)+VEGA*s),16-4*s,t,w=1-.8*u,hz=0,vb=2.8);lab('Vega',v[0]+40,v[1]-16,win(t,q('j1',1)+.4,b),40,tW,'ci','l')
    if u>0:
        m3=q('j3');dn=float(ss(m3-.5,m3+.05,t));w=1920*u;strip(cont(VEG,402,698,1.9),v[0]-w/2,540-20-120*u,w,40+240*u,a=min(1,u*4),g=.8)
        for (n,lam),tt in zip(HL,(q('j2',1)+.2,q('j2',2)+.3,q('j2',3)+.4,q('j2',3)+1.1)):
            x=lx(lam,402,698);a=win(t,tt,q('k1')-.4,.25);arrow((x,775),(0,-58),np.array([.85,.9,1.])*a,2.4,16)
        if dn>0: strip(emis('H',402,698,wpx=2.2),0,60+dn*50,1920,240,a=dn*(1-float(ss(q('k1')-.5,q('k1'),t))*0),g=1.4)
        lab('HYDROGEN',960,930,win(t,m3,q('k1')-.4,.3),92,tW,'cb',tr=14)
        lab('Vega’s spectrum, calculated',60,860,win(t,b+1.4,m3-.3)*.8,24,tG,'i','l')
# ================= 11. finale
def s_end(t):
    k=q('k1');cm=None
    a1=1-float(ss(q('k2')-.7,q('k2')+.3,t));sp=float(ss(q('k2')+.2,q('k2',2)+1.5,t));u=(t-k)
    ctr=nrm(dirv(-72+u*.35,24+u*.25));sky(ctr,44-6*float(ss(k,DUR,t)),t,w=.95*(1-.45*a1)*(1-.68*float(ss(q('k2',2,1)+.6,q('k2',2,1)+2.2,t))),hz=1.,spec=sp)
    a=lambda i:win(t,q('k1',i),q('k2')-.3,.4,.5)
    lab('Every element has its own staircase.',960,440,a(0),54,tW,'c');lab('Every drop is one color.',960,530,a(1),54,tW,'c');lab('The colors spell out its name.',960,620,a(2),54,tW,'c')
    lab('ATOMIC SPECTRA',960,520,win(t,q('k2',2,1)+1.0,DUR-.9,1.,.8),84,tW,'cb',tr=12)
    lab('Star positions: Hipparcos. Spectra calculated from measured atomic data (VALD, NIST).',960,1010 if 0 else 590,win(t,q('k2',2,1)+1.8,DUR-.9,1.,.8),24,tG,'i')
# ================= timeline (start, scene, dissolve in s)
TL=[(0,s_open,0),(q('b1')-.7,s_prism,.7),(q('b2',1)+.1,s_sun,.6),(q('c1')-.6,s_flame,.6),(q('c2')-.5,s_fprism,.5),(q('c2',1)-.1,s_salt,.5),(q('c4')-.6,s_tubes,.6),(q('d1')-.6,s_match,.6),(e1-.6,s_atom,.6),(q('e2',1)-.6,s_stair,.7),(q('f1')-.5,s_string,.6),(q('f2')-.5,s_many,.6),(q('g1')-.6,s_absorb,.6),(q('g3')-.5,s_gas,.6),(q('h1')-.6,s_ecl,.7),(q('h1',2)+.6,s_d3,.6),(q('h3')-.45,s_bottle,.5),(q('i1')-.6,s_marb,.6),(q('j1')-.6,s_turn,.6),(q('k1')-.6,s_end,.7)]
hold=tex(W,H);hfb=ctx.framebuffer([hold]);MIX=Pass('uniform sampler2D s;uniform float a;void main(){o=vec4(texture(s,uv).rgb*a,0);}')
def frame(t):
    i=max(k for k in range(len(TL)) if t>=TL[k][0]);T0,sc,d=TL[i];QT.clear();ctx.disable(moderngl.BLEND);a=float(ss(T0,T0+d,t)) if d else 1.
    if a<1:
        fb.use();fb.clear();TL[i-1][1](t);tq=[x[:6]+(x[6]*(1-a),)+x[7:] for x in QT];QT.clear()
        ctx.disable(moderngl.BLEND);MIX(hfb,s=hdr,a=1-a)
        fb.use();fb.clear();sc(t);QT[:]=[x[:6]+(x[6]*a,)+x[7:] for x in QT]+tq
        ctx.enable(moderngl.BLEND);ctx.blend_func=(moderngl.ONE,moderngl.SRC_ALPHA) if 0 else (moderngl.ONE,moderngl.ZERO)
        ctx.disable(moderngl.BLEND);MIX(h2b,s=hdr,a=a);add();ctx.blend_func=(moderngl.ONE,moderngl.ONE);MIX(h2b,s=hold,a=1.);ctx.disable(moderngl.BLEND);MIX(fb,s=h2,a=1.)
    else: fb.use();fb.clear();sc(t)
    fd=float(ss(0,.8,t)*(1-ss(DUR-1.0,DUR-.1,t)));finish(int(t*30),1.,fd);
    for k in range(len(QT)): x=QT[k];QT[k]=x[:6]+(x[6]*fd,)+x[7:]
    flush()
h2=tex(W,H);h2b=ctx.framebuffer([h2])
