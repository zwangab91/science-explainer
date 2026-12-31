from lib import *
W_=np.load('assets/wd.npy');N_=np.load('assets/ns.npy');_i=N_[:,2].argmax();N_=N_[:_i+1]
Rwd=lambda M:float(np.interp(M,W_[:,3],W_[:,2]))         # km, cold star (Chandrasekhar)
def vwd(M): x=np.interp(M,W_[:,3],W_[:,0]);return float(x/np.hypot(1,x))
Rns=lambda M:float(np.interp(M,N_[:,2],N_[:,1]))
RE=6371.;Mmax=float(N_[-1,2])
AMB=np.array([1.15,.52,.14]);CYN=np.array([.22,.72,1.25]);tAMB=(1.,.72,.36);tCYN=(.55,.86,1.)
# ---------------- shared pieces
def dial(M,a=1.,rev=1,lab=True,y=962):
    """mass dial 0..3 Suns; rev = how many support zones have been named"""
    if a<=.01: return
    x0,x1=430,1490;X=lambda m:x0+(x1-x0)*m/3;go();n=300;m=np.linspace(0,3,n);c=np.zeros((n,3));z1=m<=1.4;z2=(m>1.4)&(m<=2.2);z3=m>2.2
    c[z1]=CYN*.55;c[z2]=np.array([.60,.42,1.25])*(.62 if rev>1 else .12);c[z3]=np.array([.9,.16,.10])*(.45 if rev>2 else .10)
    if rev>2: w=np.clip((m-2.1)/.25,0,1)[:,None];q=m>1.9;c[q]=(np.array([.60,.42,1.25])*.62*(1-w)+np.array([.9,.16,.10])*.45*w)[q]
    line(np.stack([X(m),np.full(n,y)],1),c*a,3.2)
    for k in range(4): line([[X(k),y-9],[X(k),y+9]],np.array([.5,.55,.65])*a,1.2);text(f'{k}',X(k),y+16,24,'im',(.72,.78,.86),a,'m')
    text('Suns',x1+26,y-13,24,'im',(.72,.78,.86),a)
    dots([[X(M),y]],[34],[np.array([1.1,1.15,1.3])*a]);dots([[X(M),y]],[10],[np.array([4,4,4.4])*a],3)
    text(f'{M:.1f}' if M<1.36 or M>1.44 else '1.4',X(M),y-64,40,'ib',(1,1,1),a,'m')
    if lab:
        text('electrons can hold',X(.7),y+46,24,'im',tCYN,a*.95,'m')
        if rev>1: text('neutrons can hold',X(1.8),y+46,24,'im',(.80,.72,1.),a*.95*ss(1,2,rev),'m')
        if rev>2: text('nothing we know of',X(2.6),y+46,24,'im',(1.,.55,.47),a*.95*ss(2,3,rev),'m')
def ring(x,y,R,L,col,inward,n=16,a=1.,t=0,gap=16,wd=3.2,off=0.):
    if a<=.01 or L<4: return
    go()
    for i in range(n):
        w=2*np.pi*(i+off)/n;v=np.array([np.cos(w),np.sin(w)]);p=np.array([x,y])
        if inward: arrow(p+v*(R+gap+L),-v*L,np.array(col)*a,wd,20)
        else: arrow(p+v*(R-L-gap),v*L,np.array(col)*a,wd,20)
# ---------------- electrons in a box: 8 allowed speeds, two electrons each. p_n = n p1 (L0/L), v=p/sqrt(1+p^2)
P1=.0625;NL=8
c2,c3,d3=E('c2'),E('c3'),E('d3');T0=c2-1;GT=np.arange(T0,E('d4')+3,1/480.)
def Lof(t): # box length, 1 = start
    t=np.asarray(t,float);a=ss(c3+.4,c3+4.2,t);b=ss(d3+.5,E1('d3',0)+.3,t);return np.exp(np.log(.5)*a+np.log(.07/.5)*b)
pn=lambda t:np.arange(1,NL+1)*P1/np.asarray(Lof(t))[...,None]
vn=lambda t:pn(t)/np.hypot(1,pn(t))
LX=600.;VPX=1500.
_ph=np.cumsum(vn(GT)*VPX/(2*LX*Lof(GT)[:,None])/480,0) # phase in box lengths
_r=np.random.default_rng(5);PH0=_r.random((NL,2))*2;LY=(np.arange(16)+.5)/16;LY=LY[_r.permutation(16)].reshape(NL,2);SG=np.array([1,-1])
def vcol(v): v=np.asarray(v)[...,None];a,b,c,d=[np.array(q,float) for q in((.06,.22,1.0),(.16,.75,1.25),(1.0,1.0,.95),(1.35,.80,.35))];return np.where(v<.35,a+(b-a)*v/.35,np.where(v<.75,b+(c-b)*(v-.35)/.4,c+(d-c)*np.clip((v-.75)/.25,0,1)))
def boxscene(t,appear=lambda n,s:1.,a=1.,cy=330,hh=190):
    L=float(Lof(t));hx=LX*L;x0,x1=960-hx,960+hx;y0,y1=cy-hh,cy+hh;v=vn(t);push=float((pn(t)*v).sum()/((np.arange(1,9)*P1)*np.arange(1,9)*P1/np.hypot(1,np.arange(1,9)*P1)).sum()/L) # force on the end walls, 1 at start
    go();fill(np.array([[x0,y0],[x1,y0]],float),np.array([[x0,y1],[x1,y1]],float),np.array([.012,.03,.07])*a,.55*a)
    dz=34
    for X,Y in((x0,y0),(x1,y0),(x0,y1),(x1,y1)): line([[X,Y],[X+dz*(1 if X>960 else -1)*.0+dz*.9,Y-dz*.7]],np.array([.10,.16,.26])*a,1.)
    line(np.array([[x0,y0],[x1,y0],[x1,y1],[x0,y1],[x0,y0]],float).repeat(2,0)[1:-1],np.array([.22,.36,.58])*a,1.5);line(np.array([[x0+dz*.9,y0-dz*.7],[x1+dz*.9,y0-dz*.7],[x1+dz*.9,y1-dz*.7]],float),np.array([.10,.16,.26])*a,1.)
    gl=min(.5+.25*np.log(push+1),2.6)
    for X,s in((x0,-1),(x1,1)): line([[X,y0],[X,y1]],np.array([.35,.75,1.2])*gl*a,4.)
    tb=t-np.linspace(.085,0,14);ph=np.stack([np.interp(tb,GT,_ph[:,i]) for i in range(NL)],1)
    for i in range(NL):
        for s in(0,1):
            q=appear(i,s)
            if q<=.01: continue
            f=(ph[:,i]*SG[s]+PH0[i,s])%2;f=1-abs(f-1);x=x0+16+(x1-x0-32)*f;y=y0+22+(y1-y0-44)*LY[i,s];c=vcol(v[i])*q*a
            line(np.stack([x,np.full(14,y)],1),c*np.linspace(0,1,14)[:,None]**2*1.1,np.linspace(1,6,14));dots([[x[-1],y]],[24],[c*.9]);dots([[x[-1],y]],[8.5],[c*1.6+.5*q*a],3)
    return push
SX0,SX1=330,1590
def speedline(t,y=770,a=1.,appear=lambda n,s:1.,wall=0.,ticks=1.):
    v=vn(t);X=lambda b:SX0+(SX1-SX0)*b;go();line([[SX0,y],[SX1,y]],np.array([.30,.36,.46])*a,1.6)
    for i in range(NL): line([[X(v[i]),y-8],[X(v[i]),y+8]],np.array([.55,.62,.75])*a*ticks,1.5)
    for i in range(NL):
        for s in(0,1):
            q=appear(i,s)
            if q>.01:
                yy=y-30-27*s-(1-min(q,1))*230;c=vcol(v[i])*min(q*1.5,1)*a;dots([[X(v[i]),yy]],[26],[c*.8]);dots([[X(v[i]),yy]],[10.5],[c*1.5+.4*a*min(q,1)],3)
    if wall>.01:
        line([[SX1,y-150],[SX1,y+40]],np.array([1.3,.75,.3])*wall*a,5.);blob(SX1,y-55,16,60,np.array([.5,.26,.08])*wall*a)
        text('speed of light',SX1,y+52,28,'im',tAMB,wall*a,'m')
    text('slow',SX0,y+22,28,'i',tG,a,'l');text('fast',SX1-20,y+22,28,'i',tG,a*(1-wall),'r')
# ---------------- scenes
SIR=S_[S_[:,5]>0][0,:3];BET=gal(199.8,-9.0)
def s_a1(t):
    u=t/(E1('a1',1)+.1);z=ss(.10,.97,u);fov=np.degrees(2*np.arctan(np.exp(np.log(np.tan(np.radians(31)))*(1-z)+np.log(np.tan(np.radians(24/3600)))*z)))
    mid=BET*.42+SIR*.58;mid/=np.linalg.norm(mid);k=ss(.0,.62,z);F=SIR+(mid-SIR)*(1-k)*np.tan(np.radians(fov/2))/np.tan(np.radians(31));up=gal(150,60) # rough 'up' for northern skies
    ze=np.array([-.4838350155,.7469822445,.4559837762]) # north celestial pole in galactic axes
    C=cmat(F,ze,16);sky(C,max(fov,1e-3),.16*(1-ss(.15,.6,z)),1.,8.2 if z<.5 else 7,skip=1,big=1.25)
    q=SIR@C;f=ff(fov);x,y=960+q[0]/q[2]*f,540-q[1]/q[2]*f;go();b=1+2.2*z;R=60*b
    ox=-230*ss(.8,1,z);x+=ox
    dots([[x,y]],[R*3.0],[np.array([.05,.08,.16])*b*.5]);dots([[x,y]],[R*.72],[np.array([.9,1.15,1.6])*(.5+.6*z)]);dots([[x,y]],[9+17*z],[(9,10,12)],3)
    for i in range(2):
        a=.5+i*np.pi/2;l=np.linspace(-1,1,80);line(np.array([x,y])+np.array([np.cos(a),np.sin(a)])*(l*(70+470*z))[:,None],np.exp(-abs(l)*6)[:,None]*np.array([.8,1.,1.4])*(.5+.6*z),1.2)
    sep=(11.3/3600);bx=x+np.radians(sep)*f*.93;by=y-np.radians(sep)*f*.36;kb=ss(.80,.93,z);dots([[bx,by]],[26],[np.array([.55,.75,1.2])*kb]);dots([[bx,by]],[5.2],[np.array([3,3.6,4.6])*kb],3)
    text('Sirius',x+60+130*z,y+46+130*z,44,'c',tW,win(t,.9,E1('a1',0)+1.2)*(1 if z<.4 else 1))
    A=ss(E('a1',2)+1.1,E('a1',2)+1.7,t);text('Sirius B',bx+26,by-30,40,'c',tCYN,A);note('Seen through a large telescope',A)
def s_a2(t):
    u=t-(E('a2')-.25);black();sky(cmat(SIR+gal(250,8)*.5,(0,0,1),30+u*.3),46,.10,.7,7.8,skip=1)
    s=ss(1.9,4.0,u);R=1.0*(300-6*u*.3);x=960-330*s;wd(x,520,R*5634/RE,u);X=1385+900*(1-s)
    earth(X,520,R,L=(-1,.10,.42),rot=.58+u*.004,a=1,amb=.012)
    text('Sirius B',x,872,44,'c',tCYN,win(t,E('a2')+.2,999),'m');text('11,300 km wide',x,926,28,'i',tG,ss(2.2,3,u),'m')
    text('Earth',X,872,44,'c',tW,s,'m');text('12,700 km wide',X,926,28,'i',tG,s,'m');note('Same scale. Not this close in real life.',s)
def s_a3(t):
    u=t-(E('a3')-.3);te=E('a3',2);k=ss(0,5.5,u);d=ss(te-.3,te+2.2,t);black();sky(cmat(SIR+gal(250,8)*.5,(0,0,1),32+u*.4),46-4*k,.10,.8,7.8,skip=1)
    R=430+620*k-150*d;wd(960,1080-120+330*k+60*d,R,u*1.0,k=1.0-.5*d)
    a=win(t,E('a3')+.9,te-.2);text('430,000 × Earth’s gravity',960,170,60,'c',tW,a,'m');b=win(t,E('a3',1)+.4,te-.2);text('nothing inside is burning',960,250,32,'i',tG,b,'m')
    T=win(t,E1('a3',2)+.35,E('b1')-.35,.8,.5);text('What Holds Up a Dead Star?',960,300,112,'cb',(1,.99,.96),T,'m');text('WHITE DWARFS  ·  NEUTRON STARS  ·  PULSARS',960,452,26,'im',tCYN,T,'m',4)
HS=np.random.default_rng(8);hd=HS.normal(size=(240,3));hd/=np.linalg.norm(hd,axis=1)[:,None];hp=HS.random(240);hw=HS.random((240,2))*6.28
def hotp(t,x,y,R,k=1.,spd=1.,sc=1.): # hot particles jostling (random paths), brighter toward the middle
    go();n=240;rr=(hp**.6)*.93*sc;an=np.arctan2(hd[:,1],hd[:,0]);j=.055*sc;pt=lambda q:np.stack([x+R*(rr*np.cos(an)+j*np.sin(q*spd*(5+4*hp)+hw[:,0])+j*.6*np.sin(q*spd*11.3*(.7+hp)+hw[:,1])),y+R*(rr*np.sin(an)+j*np.cos(q*spd*(6+3*hp)+hw[:,1])+j*.6*np.sin(q*spd*9.7*(.7+hp)+hw[:,0]))],-1)
    P=np.stack([pt(t-.07*i/7) for i in range(7,-1,-1)],1);c=(np.array([1.25,1.15,1.])[None]*np.exp(-rr*1.0)[:,None])*k
    line(P,c[:,None]*np.linspace(0,.8,8)[None,:,None],np.linspace(.8,2.6,8));dots(P[:,-1],3.4,c*2.2,3)
def rays(t,x,y,R,k=1.,n=70):
    go();r=np.random.default_rng(4);a=r.random(n)*6.283;a=a[(abs(np.sin(a))>.16)&(np.sin(a)<.97)];n=len(a);ph=(r.random(n)+t*.32)%1;l=R*1.02+R*1.5*ph;v=np.stack([np.cos(a),np.sin(a)],1);p0=np.array([x,y])+v*l[:,None];p1=p0+v*70;line(np.stack([p0,(p0+p1)/2,p1],1),(np.array([1.2,.95,.55])*(np.sin(ph*3.14)*k)[:,None])[:,None]*np.array([0,.5,1])[None,:,None],1.7)
def s_b1(t):
    u=t-(E('b1')-.35);black();sky(cmat(gal(60,10),roll=u*.3),50,0.033,.5,7);R=330-3*u;sunb(960,540,R,u,.95)
    A=ss(E('b1',1)+1.4,E('b1',1)+2.4,t);ring(960,540,R,95+8*np.sin(t*2.4),AMB*1.2,True,16,A);text('gravity',960+R+175,515,40,'c',tAMB,A)
    text('The Sun',160,140,56,'c',tW,win(t,E('b1')+.8,E('b1',1)+1.6))
def s_b2(t): # b2 and b3
    u=t-(E('b2')-.3);u3=t-E('b3');black();sky(cmat(gal(60,10),roll=2+u*.3),50,0.033,.5,7);R=315;cut=ss(0,1.1,u)
    lk=ss(-.2,.8,u3)
    ring(960,540,R,95+8*np.sin(t*2.4),AMB*1.2,True,16,1-.0*lk);sunb(960,540,R,u+8,.95);sect(960,540,R,t,1.+.12*np.sin(t*1.7)*lk,.72,cut);hotp(t,960,540,R,cut)
    A=ss(E('b2',1)-.1,E('b2',1)+.9,t);ring(960,540,R,100+8*np.sin(t*2.4+1),np.array([1.35,1.2,1.0]),False,16,A,gap=22,off=.5);text('heat',960-R-175,515,40,'c',(1,.93,.8),A,'r');text('gravity',960+R+175,515,40,'c',tAMB,1)
    rays(t,960,540,R,lk*1.5);b=ss(E('b3',1)+.4,E('b3',1)+1.2,t);text('burning fuel (nuclear fusion)',960,985,30,'i',(1,.9,.72),b,'m')
def s_b4(t): # fuel runs out -> red giant -> shell drifts off -> core shrinks to Earth size
    t0=E('b4')-.35;u=t-t0;t1=E('b4',1);t2=E('b4',2);t3=E1('b4',2);t5=E('b5')+.7
    black();sky(cmat(gal(60,10),roll=4+u*.3),50,0.033,.6,7.4);sw=ss(1.0,t1-t0+.3,u);out_=ss(t1-t0,t1-t0+1.6,u);ex=max(u-(t1-t0),0)
    R=315*(1+1.05*sw)
    if out_<1: sunb(960,540,R,t*.7,.9*(1-out_)*(.95-.25*sw),1-out_,red=sw);sect(960,540,R,t,1-.75*ss(0,1.4,u),.62*(1-ss(.7,1.8,u)),(1-ss(.7,1.8,u)))
    if ex>0: neb(.55+.17*ex**.8,t,.36*ss(0,1.4,ex)*(1-.45*ss(4.5,9,ex)))
    # core: starts at ~25 Earth radii on this picture's scale and settles at 1.4 (a 0.54-Sun white dwarf, real size)
    k=ss(t1+.4,t5-.4,t);rr=np.exp(np.log(12.)*(1-k)+np.log(Rwd(.54)/RE*.955)*k);px=30+75*ss(t2+.2,t5,t) # px per Earth radius
    if out_>.2: wd(960,540,min(rr*px,330),t,.95,min(1,out_*1.2)*1.)
    s=ss(E('b4',3)-.3,E('b4',3)+1.1,t);earth(1290+300*(1-s),540,px,L=(-1,.05,.35),rot=.58+u*.004,a=s,amb=.01)
    text('Earth',1290,672,34,'c',tW,s,'m');text('the core that’s left',960,735,34,'c',tCYN,win(t,E('b4',3)+.2,999),'m');note('Core and Earth to scale. Gas cloud is not.',s)
    A=ss(E('b5',1)-.2,E('b5',1)+.7,t);ring(960,540,rr*px,64+6*np.sin(t*3),CYN*1.3,False,14,0);ring(960,540,rr*px+92,-0+70+7*np.sin(t*3),CYN*1.35,False,14,A,gap=0);text('?',960,190,120,'c',tCYN,A,'m')
NU=np.random.default_rng(12);nn=NU.random((46,3));ee=NU.random((520,3));ea=NU.random(520)*6.283;ez=NU.random(520)
def s_c1(t): # dive into the star, electron sea among bare nuclei
    t0=E('c1')-.35;u=t-t0
    if u<1.25:
        k=(u/1.25)**2;black();sky(cmat(gal(60,10),roll=9),50,0.033,.6,7.4);wd(960,540,150*np.exp(k*3.4),t,1.-.86*float(ss(.45,1,k)))
        if k>.55: PLA_a=ss(.55,1,k);dots([[960,540]],[1700],[np.array([.05,.16,.5])*PLA_a*.8])
        return
    plasma(t,.13,.05);f=(u-1.5);go();fd=1.
    zz=(nn[:,2]-f*.055)%1;Z=.35+zz*5;X=960+(nn[:,0]-.5)*5200/Z;Y=540+(nn[:,1]-.5)*3100/Z;fade=np.clip(zz*6,0,1)*np.clip((1-zz)*2.2,0,1);r=150/Z
    dots(np.stack([X,Y],1),r*2.3,np.array([.55,.24,.07])*fade[:,None]*.55);spheres(np.stack([X,Y,Z],1),r*.42,(1.,.55,.22),fade,.5)
    go();z=(ez-f*.055)%1;Z=.3+z*4;v=1500/Z;tt=np.linspace(-.055,0,6)
    px=(ee[:,0]*2800+np.cos(ea)*v*Z*.55*t);py=(ee[:,1]*1700+np.sin(ea)*v*Z*.55*t);X=960+((px%2800)-1400)*1.6/Z*1.;Y=540+((py%1700)-850)*1.6/Z;d=np.stack([np.cos(ea),np.sin(ea)],1)*(v*.9)[:,None]
    P=np.stack([X,Y],1)[:,None]+d[:,None]*tt[None,:,None];q=np.clip(z*6,0,1)*np.clip((1-z)*2,0,1);line(P,(np.array([.30,.85,1.35])*q[:,None])[:,None]*np.linspace(0,1,6)[None,:,None],(4.2/Z)[:,None]*np.linspace(.3,1,6));dots(np.stack([X,Y],1),9/Z+2,np.array([1.2,2.,2.8])*q[:,None])
    a=win(t,E('c1',1)+.4,E('c1',3)-.2);
    A=win(t,E('c1',3)+.2,E('c2')-.35);
    if A>.01: go();blob(960,540,420,90,np.array([0,.0,.0]),.72*A)
    text('No two electrons can ever do exactly the same thing',960,500,58,'c',tW,A,'m')
    go();blob(960,905,330,40,np.array([0,0,0]),.55*a);spheres([[600,905,1]],14,(1.,.55,.22),a,.5);go();text('atomic nucleus',628,884,30,'i',tAMB,a);go();dots([[1130,905]],[20],[np.array([.4,1.,1.4])*a]);dots([[1130,905]],[6],[np.array([2,3,4])*a],3);text('loose electron',1158,884,30,'i',tCYN,a)
def s_box(t): # c2,c3,c4
    black();plasma(t,.030,.0);ta=E('c2',3)-.9;tb=E1('c2',3)+.2;step=(tb-ta)/8
    ta=E1('c2',0)+.1;step=(E1('c2',3)-ta-.2)/8
    ap=lambda i,s:float(ss(0,.5,t-ta-step*(i+.45*s)))
    p=boxscene(t,ap,1.);speedline(t,775,ss(E('c2',1)-1.0,E('c2',1)-.2,t),ap)
    text('allowed speeds',SX0,630,30,'im',(.8,.85,.92),win(t,E('c2',0)+1.6,E('c3')-.1)*0+ss(E('c2',0)+1.6,E('c2',0)+2.4,t)*(1-ss(E('c4')-.4,E('c4'),t)));text('2 per speed',SX0+(SX1-SX0)*vn(t)[0]+0,858,28,'i',tCYN,win(t,E('c2',2)+.5,E('c3')),'m')
    sq=ss(E('c3'),E('c3')+.5,t)*(1-ss(E('c3')+4.2,E('c3')+4.8,t));L=float(Lof(t))
    for s in(-1,1): go();arrow([960+s*(LX*L+150),330],[-s*110,0],AMB*1.3*sq,6,34)
    q=win(t,E('c3',1)+.4,E('c4')-.1);text(f'push on the walls: {p:.0f}×',960,560,38,'c',tCYN,q,'m')
    # c4 thermometer
    A=win(t,E('c4',1)-.3,E('c5')-.35);u=ss(E('c4',1)+.2,E('c4',1)+2.3,t);T=np.exp(np.log(1e7)*(1-u)+np.log(.01)*u) if u<1 else .01
    text('temperature',1500,470,28,'i',tG,A,'l');text(f'{T-273.15:,.0f} °C'.replace('-','−'),1500,510,60,'c',(1,.8,.6) if T>5000 else tCYN,A,'l')
    B=win(t,E('c4',0)+.5,E('c5')-.35);x=SX0+(SX1-SX0)*vn(t);go()
    text('every slower spot is taken',SX0,640,30,'i',tW,B)
    note('Simplified: electrons moving in one direction only. Two share a speed only by spinning opposite ways.',ss(E('c2',2),E('c2',2)+.6,t)*(1-ss(E('c5')-.5,E('c5')-.2,t)),960,1012,'m')
def s_c5(t):
    u=t-(E('c5')-.35);black();sky(cmat(gal(100,6),roll=u*.4),50,0.066,.9,7.8);R=250-3*u;wd(960,500,R,t,1.05);A=1.
    h=1-ss(E1('c5',0)-.9,E1('c5',0)-.2,t);ring(960,500,R,80,AMB*1.2,True,16,1);ring(960,500,R,80+6*np.sin(t*3),CYN*np.array([.2,.6,1.])*.9,False,16,1,gap=24,off=.5)
    text('White dwarf',960,868,84,'cb',(1,1,1),ss(E('c5',2)+.2,E('c5',2)+1.,t),'m');text('held up by crowded electrons',960,972,32,'i',tCYN,ss(E('c5',2)+.8,E('c5',2)+1.6,t),'m')
GR_=np.random.default_rng(3);ga,gp,gz=GR_.random(4000)*6.283,GR_.random(4000),GR_.normal(size=4000)
def pour(t,x,y,R,k=1.): # gas spiralling down onto the star
    go();p=(gp+t*.22)%1;r=R*(1.0+2.6*(1-p)**1.4);th=ga+2.0*(r/R)**-1.5*t*.0-2.2*np.log(r/R+.02)+t*.9;q=np.stack([x+r*np.cos(th),y+r*np.sin(th)*.30+gz*R*.018*(r/R)],1);front=np.sin(th)>-.05;vis=front|(r*abs(np.sin(th))*.30>R*.99)|(abs(r*np.cos(th))>R)
    c=np.array([1.2,.62,.28])*(1-p)[:,None]+np.array([.8,.95,1.3])*p[:,None];dn_=.25+.75*np.cos(ga)**4;dots(q,3.+9*(gz%1),c*(k*.34*dn_*vis*np.sin(np.clip(p,0,1)*3.14)**1.3)[:,None])
def Mt(t): return float(np.interp(t,[E('d1',1)+.2,E1('d1',3)+.4],[.6,1.1]))
def s_d1(t):
    u=t-(E('d1')-.4);black();sky(cmat(gal(100,6),roll=5+u*.4),50,0.066,.8,7.8);M=.6+.5*float(ss(E('d1',1)+.1,E1('d1',3)+.5,t));px=205/RE;R=Rwd(M)*px;k=win(t,E('d1',1)-.3,99,.8)
    R0=Rwd(.6)*px;g=ss(E('d1',2)-.2,E('d1',2)+.6,t);wd(800,450,R,t,1.05);pour(t,800,450,R,k)
    if g>.01:
        go();w=np.linspace(0,6.2832,240);d=((w*19)%1>.5)*1.
        for i in range(0,60): ws=np.linspace(i,i+.5,5)*6.2832/60;line(np.stack([800+R0*np.cos(ws),450+R0*np.sin(ws)],1),np.array([.5,.6,.75])*g,1.4)
        text('at 0.6 Suns',800+R0*.75+8,450-R0*.82-30,26,'i',tG,g)
    earth(1400,450,RE*px,L=(-1,.05,.35),rot=.58+u*.003,amb=.02);text('Earth, same scale',1400,680,28,'i',tG,1,'m');dial(M,ss(.2,1,u),1)
def tug(t,t0,mode,cid): # squeeze to half; exact power laws: needed ~1/R^4, cold slow electrons ~1/R^5, near light speed ~1/R^4
    black();sky(cmat(gal(100,6),roll=8+(t-t0)*.3),50,0.066,.55,7.8);s=1-.5*float(ss(t0,t0+2.3,t));R=250*s;x,y=560,470;g=s**-4;p=s**-(5 if mode==0 else 4)
    wd(x,y,R,t,1.05);ring(x,y,R,50+4*g,AMB*1.25,True,16,1);ring(x,y,R+0,min(R*.8,20+3.4*p*.9),np.array([.05,.35,1.]),False,16,1,gap=8,off=.5)
    go();w=np.linspace(0,6.2832,241)
    for i in range(60): ws=np.linspace(i,i+.5,5)*6.2832/60;line(np.stack([x+250*np.cos(ws),y+250*np.sin(ws)],1),np.array([.4,.48,.6]),1.2)
    X0=1080;K=520/32.;aG=ss(cid[0]-.3,cid[0]+.4,t);aP=ss(cid[1]-.3,cid[1]+.4,t)
    for yy,v,c,tc,lb,a in((330,g,AMB*1.1,tAMB,'gravity’s grip',aG),(560,p,CYN*1.05,tCYN,'electrons’ push',aP)):
        if a>.01: go();fill(np.array([[X0,yy],[X0+K*v,yy]],float),np.array([[X0,yy+44],[X0+K*v,yy+44]],float),c*a*.9,a);text(lb,X0,yy-52,34,'c',tc,a);text(f'{v:.0f}×',X0+K*v+18,yy-8,56,'ib',(1,1,1),a)
    text('half the width',x,770,32,'i',tG,ss(t0+1.4,t0+2.3,t),'m')
def s_d2(t):
    tug(t,E('d2',1)+.3,0,(E('d2',1),E('d2',2)));A=ss(E('d2',3)-.1,E('d2',3)+.6,t);text('The push wins',1080,700,52,'c',tCYN,A)
def s_d3(t):
    black();plasma(t,.030,.0);w=ss(E('d3',0)+3.5,E('d3',0)+4.8,t);p=boxscene(t);speedline(t,775,1.,wall=max(w,.0)*1.)
    B=ss(E('d3',0)+1.,E('d3',0)+2,t);v=vn(t)[-1];text(f'fastest: {100*v:.0f}% of light speed',960,560,40,'c',tCYN if v<.9 else tAMB,B,'m')
def s_d4(t):
    tug(t,E('d4')+.4,1,(E('d4'),E('d4',0)+1.2));A=ss(E('d4',2)-.1,E('d4',2)+.6,t);text('A tie. The push can’t catch up.',1080,700,48,'c',tAMB,A)
def s_d5(t):
    u=t-(E('d5')-.35);black();sky(cmat(gal(100,6),roll=14+u*.4),50,0.066,.8,7.8);M=1.1+.29*float(ss(.1,2.7,u));px=205/RE;R=Rwd(M)*px;wd(800,450,R,t,1.1);pour(t,800,450,R,.9);earth(1400,450,RE*px,L=(-1,.05,.3),rot=.58,amb=.03);text('Earth, same scale',1400,680,28,'i',tG,1,'m')
    A=ss(1.8,2.6,u);go();x=430+1060*1.4/3;line([[x,880],[x,985]],np.array([1.3,.6,.25])*A,2.6);text('the limit: about 1.4 Suns',x+26,858,34,'c',tAMB,A);dial(M,1,1,lab=True)
# night sea and ship, 1930
def _ship():
    from PIL import ImageDraw as ID
    w,h=1800,620;im=Image.new('RGBA',(w,h),(0,0,0,0));d=ID.Draw(im);b=(5,7,11,255);d.polygon([(60,430),(1750,405),(1700,560),(150,560),(100,500)],fill=b);d.rectangle((330,352,1420,425),fill=b);d.rectangle((430,300,1290,356),fill=b);d.rectangle((1180,250,1330,304),fill=b)
    for x in(640,900): d.polygon([(x,300),(x+16,120),(x+96,120),(x+100,300)],fill=b)
    for x in(250,1520): d.line([(x,425),(x-12,60)],fill=b,width=9)
    for a,c in(((238,66),(60,430)),((238,66),(640,130)),((1508,66),(1750,405)),((1508,66),(990,130)),((238,66),(1508,66))): d.line([a,c],fill=(8,11,16,190),width=2)
    L=Image.new('L',(w,h),0);g=ID.Draw(L);r=np.random.default_rng(2)
    for y,xs in((388,range(350,1410,34)),(328,range(450,1280,30)),(275,range(1200,1320,28))):
        for x in xs:
            if r.random()<.72: g.rectangle((x,y-7,x+12,y+7),fill=int(r.uniform(120,255)))
    for x in range(200,1660,46):
        if r.random()<.6: g.ellipse((x-5,458,x+5,468),fill=int(r.uniform(110,230)))
    a=np.asarray(im).astype('f4')/255;l=np.asarray(L).astype('f4')/255;o_=np.dstack([a[...,0],l,a[...,2],a[...,3]])[::-1].astype('f2');t=ctx.texture((w,h),4,o_.tobytes(),dtype='f2');t.filter=(moderngl.LINEAR,)*2;t.repeat_x=t.repeat_y=False;return t
SHT=_ship()
SEA=Pass(NO+'''uniform sampler2D sh,mw;uniform float tm,hz,sx,sw,k;uniform mat3 cam;uniform float f;
vec3 skyc(vec2 p){float e=clamp((p.y-hz)/(1080.-hz),0.,1.);return mix(vec3(.030,.052,.085),vec3(.004,.008,.022),pow(e,.55));}
vec4 ship(vec2 p){vec2 u=vec2((p.x-sx)/sw,(p.y-hz+sw*.030)/(sw*620./1800.));if(u.x<0.||u.x>1.||u.y<0.||u.y>1.)return vec4(0);u.y=u.y*1.+.0;return texture(sh,u);}
void main(){vec2 p=gl_FragCoord.xy;vec3 C;if(p.y>hz){C=skyc(p);vec4 s=ship(p);float sm=0.;for(int i=0;i<2;i++){vec2 fn=vec2(sx+sw*(.383+.145*float(i)),hz+sw*.245);vec2 q=p-fn;float a=-q.x/sw;if(a>-.02){float w=sw*(.012+.10*pow(max(a,0.),.8));float yy=q.y-sw*.10*pow(max(a,0.),.6);sm+=exp(-yy*yy/(w*w))*(.3+.9*fbm(vec2(q.x*.012+tm*.35,q.y*.02+float(i)*5.)))*exp(-a*2.2)*smoothstep(-.02,.015,a);}}
   C=mix(C,vec3(.020,.022,.030),clamp(sm*.75,0.,.85));C=mix(C,s.rgb*vec3(1,0,1)*.6,s.a)+vec3(1.5,.86,.36)*s.g*1.7*s.a;
   vec2 dd=(p-vec2(sx+sw*.5,hz+sw*.13))/vec2(sw*.42,sw*.12);C+=vec3(.030,.017,.007)*exp(-dot(dd,dd)*1.3);}
 else{float d=hz-p.y;float z=26000./(d+7.);vec2 w=vec2((p.x-960.)*z*.0011,z*.55);float h1=fbm(w*.55+vec2(tm*.22,tm*.5)),h2=fbm(w*1.9+vec2(-tm*.4,tm*.9)+3.);float g=(h1-.47)*1.1+(h2-.47)*.75;float amp=70.+d*.55;vec2 q=vec2(p.x+(h2-.5)*24.*(1.+d*.01),2.*hz-p.y+g*amp*1.5+amp*.35);q.y=max(q.y,hz+1.);
   vec3 R=skyc(q);vec4 s=ship(q);R=mix(R,vec3(.004,.006,.010),s.a*.9)+vec3(1.5,.86,.36)*s.g*s.a*1.0;vec2 dd=vec2((q.x-sx-sw*.5)/(sw*.40),(d-0.)/330.);float gl=exp(-dd.x*dd.x*2.-dd.y*1.6);R+=vec3(.55,.29,.10)*gl*pow(max(h2*1.1+h1*.5-.42,0.),2.)*3.;
   float fr=.30+.55*exp(-d*.006);C=R*fr+vec3(.002,.005,.009)+vec3(.05,.07,.10)*pow(max(g,0.),2.)*1.6;}
 o=vec4(C*k,1);}''')
def s_ship(t):
    u=t-(E('d5',1)-.35);hz=350;C=cmat(gal(300,28),(-.4838350155,.7469822445,.4559837762),0);sx=560+u*9;ctx.disable(moderngl.BLEND);SEA(fb,nz=nz,sh=SHT,mw=MWT,tm=float(t),hz=float(hz),sx=float(sx),sw=820.,k=1.,cam=C,f=1.);go()
    f=ff(58);q=S_[:,:3]@C;m=(q[:,2]>.05)&(S_[:,3]<6.8);x=960+q[m,0]/q[m,2]*f;y=540-q[m,1]/q[m,2]*f;c=SC[m];F=10**(-.4*(S_[m,3]-3));el=(1080-hz-y)
    g=(el>6)&(abs(x-960)<980)&~((x>sx+30)&(x<sx+800)&(el<150))&~((x<sx+520)&(x>sx-420)&(el>120)&(el<330)&(x>sx-300));dots(np.stack([x[g],y[g]],1),2.4+1.6*F[g]**.33,c[g]*(np.minimum(F[g]**.62,6)*np.clip(el[g]/260,0,1)*1.1)[:,None])
    a=win(t,E('d5',1)+.6,E1('d5',1)+.6);text('1930',170,130,84,'c',tW,a);b=win(t,E('d5',1)+4.6,E1('d5',1)+.6);b=max(b,win(t,E('d5',1)+2.,999));text('Subrahmanyan Chandrasekhar, 19',170,236,36,'i',tCYN,ss(E('d5',1)+3.,E('d5',1)+3.8,t))
    text('Today’s value for the limit: about 1.4 Suns. His first published figure was 0.91.',170,992,24,'im',(.72,.78,.86),ss(E('d5',2),E('d5',2)+.7,t))
XP=np.random.default_rng(77);xd=XP.normal(size=(3800,3));xd/=np.linalg.norm(xd,axis=1)[:,None];xs=XP.random(3800)
def blast(u,x,y,R,k=1.):
    go();r=R*(.6+7.5*xs**.5*u);q=np.stack([x+r*xd[:,0],y+r*xd[:,1]],1);c=np.array([1.4,1.1,.7])*(1-xs)[:,None]+np.array([1.3,.45,.15])*xs[:,None];f=np.exp(-u*1.1);dots(q,4+16*xs*min(u*1.5+.2,1.5),c*(f*k*.30)*(.4+.6*(xd[:,2:]*.5+.5)))
    dots([[x,y]],[R*(3+16*u)],[np.array([1.6,1.1,.7])*np.exp(-u*3.2)*2.6*k])
def s_e1a(t): # a white dwarf that explodes just before the line
    u=t-(E('e1')-.35);black();sky(cmat(gal(100,6),roll=20+u*.4),50,0.066,.8,7.8);tb=E('e1',0)+1.7;px=205/RE;R=Rwd(1.38)*px*1.6
    if t<tb: wd(960,500,R*(1+.02*np.sin(t*40)*ss(tb-.6,tb,t)),t,1.1+1.5*ss(tb-.5,tb,t));pour(t,960,500,R,.9)
    else: neb(.12+.42*(t-tb)**.8,t,.55*np.exp(-(t-tb)*.35)*ss(0,.3,t-tb),c=((1.2,1.,.8),(1.2,.6,.25),(.5,.35,1.)),y=500);blast(t-tb,960,500,R)
    text('Type Ia supernova',960,968,44,'c',tW,win(t,tb+.5,999),'m')
ON=Pass(NO+'''uniform vec2 c;uniform float R,tm,rc,k,fl,sh;void main(){vec2 q=gl_FragCoord.xy-c;float r=length(q)/R,a=atan(q.y,q.x);vec2 p=q/R;float A=smoothstep(1.,1.-1.5/R,r);vec3 C;float n=fbm(p*7.+1.5*fbm(p*4.+tm*.05))-.48;float x=r+n*.012;
 vec3 b=vec3(.75,.17,.045)*(.55+1.3*n);float ks[5]=float[5](.80,.66,.54,.43,.34);vec3 cs[5]=vec3[5](vec3(.85,.32,.08),vec3(.95,.50,.14),vec3(1.0,.66,.26),vec3(.95,.72,.46),vec3(.80,.80,.75));
 for(int i=0;i<5;i++){float e=smoothstep(ks[i]+.004,ks[i]-.004,x);b=mix(b,cs[i]*(.50+.09*float(i))*(1.+1.0*n),e);b+=vec3(1.,.7,.4)*.22*exp(-abs(x-ks[i])*160.);}
 if(rc<.225)b=mix(b,b*.15,smoothstep(.245,.225,x)*(1.-smoothstep(rc+.01,rc,r)));
 float ir=smoothstep(rc+2./R,rc-2./R,r);float mu=sqrt(max(1.-r*r/(rc*rc),0.));b=mix(b,vec3(.75,1.05,1.7)*(.75+1.1*mu)*(1.+.2*fl),ir);b+=vec3(.6,.75,1.2)*exp(-max(r-rc,0.)*26.)*.35*(1.+fl*3.)*(1.-ir);
 if(sh>0.)b+=vec3(1.6,1.3,1.)*exp(-pow((r-sh)/.035,2.))*3.*exp(-sh*1.2);
 C=b*k*A+(1.-A)*vec3(.9,.25,.07)*k*(.35*exp(-(r-1.)*14.));o=vec4(C,A);}''')
def s_e1b(t): # inside a giant star
    t0=E('e1',1)-.3;u=t-t0;tf=E('e1',2)-.05;black();sky(cmat(gal(80,2),roll=u*.4),50,0.077,.8,7.6);z=ss(1.2,tf-t0,u);R=430*np.exp(np.log(3.4)*z);f=np.clip((t-tf)/3.0,0,1);rc=.22*(1-.62*f**2.2);go();ON(fb,nz=nz,c=(960,540),R=float(R),tm=float(t),rc=float(rc),k=.27,fl=float(f),sh=0.);go()
    if f>0:
        n=170;r_=np.random.default_rng(6);a=r_.random(n)*6.283;p=(r_.random(n)+(t-tf)*(.6+f))%1;l=R*(.225*(1-p)+rc*p);v=np.stack([np.cos(a),np.sin(a)],1);p0=np.array([960,540])+v*l[:,None];ln=20+70*f;m=l>rc*R;line(np.stack([p0,p0+v*ln*.5,p0+v*ln],1)[m],(np.array([1.2,1.3,1.6])*(np.sin(p*3.14)*f)[:,None])[m][:,None]*np.array([1,.5,0])[None,:,None],2.)
    text('Giant star, cut open',150,130,48,'c',tW,win(t,t0+.4,tf-.1));A=ss(E('e1',1)+1.8,E('e1',1)+2.6,t)*(1-ss(tf+.4,tf+1,t));text('iron core',960,540-R*.22-62,38,'c',(1,1,1),A,'m');text('falling inward at up to 70,000 km a second',960,955,36,'c',tW,ss(tf+.8,tf+1.6,t),'m');note('Layers not to scale',win(t,t0+.4,tf-.1))
PCK=np.random.default_rng(21);pk=PCK.random((130,3));pa=PCK.random(130)*6.28
PRC,NEC,ELC=np.array([1.15,.30,.16]),np.array([.42,.50,.78]),np.array([.25,.85,1.35])
def s_e2(t):
    u=t-(E('e2')-.35);plasma(t,.055,.02);tm_=E1('e2',0);k=float(np.clip((t-E('e2')-.1)/(E('e2',0)+1.5-E('e2')-.1),0,1));hit=E('e2',0)+1.6;h=ss(hit,hit+.5,t)
    # background: sea of protons that turn to neutrons one by one
    P=np.stack([pk[:,0]*2300-190,pk[:,1]*1350-135,1.6+pk[:,2]*3],1);r=95/P[:,2];te_=E1('e2',1)-.25;d=hit+.5+pk[:,2]*(te_-hit-.5);q=ss(0,.4,t-d)[:,None] if False else np.array([ss(0,.4,t-x) for x in d])[:,None];P[:,0]+=8*np.sin(t*2+pa);P[:,1]+=8*np.cos(t*2.3+pa)
    m=np.hypot(P[:,0]-960,P[:,1]-520)>330
    spheres(P[m],r[m],((PRC*(1-q)+NEC*q)*.40)[m],1.,.1)
    e=1-ss(0,.4,t-np.interp(np.arange(130),np.arange(130),d));go();w=t*7+pa;R_=r*2.2*(1-0*w)+0
    eo=np.array([1-ss(-.35,.05,t-x) for x in d]);rr=r*(1.2+1.4*eo);E_=np.stack([P[:,0]+rr*np.cos(w),P[:,1]+rr*.7*np.sin(w)],1);dots(E_[m],16*eo[m]+.1,(ELC*.7)[None]*eo[m][:,None]);dots(E_[m],4.5*eo[m]+.1,(ELC*2)[None]*eo[m][:,None],3)
    c=PRC*(1-h)+NEC*h;sh=1+.12*np.exp(-max(t-hit,0)*5)*np.sin(max(t-hit,0)*30)*(t>hit);spheres([[960,520,1]],150*sh,c,1.,.25+.9*np.exp(-max(t-hit,0)*4)*(t>hit))
    if k<1:
        x=960-(1-k)**.8*980-0;y=520-(1-k)*260;go();dots([[x-60*i*(1-k)-i*14,y-(16*i*(1-k)+4*i)] for i in range(7)],[46-5*i for i in range(7)],[ELC*(.9-.12*i) for i in range(7)]);dots([[x,y]],[17],[ELC*2.6],3)
    if t>hit: # neutrino leaves
        v=(t-hit)*1500;go()
        if v<1500: line([[960+v*.75,520-v*.42],[960+(v+130)*.75,520-(v+130)*.42]],np.array([.9,.95,1.])*1.2,2.);text('neutrino',min(960+v*.75,1500)+20,max(520-v*.42,170)-60,30,'i',tG,win(t,hit+.1,hit+.95,.1,.3))
    a=win(t,E('e2')+.1,hit-.1,.3,.2);text('proton',960,700,40,'c',tAMB,a,'m');text('electron',430,240,40,'c',tCYN,win(t,E('e2')+.2,E('e2')+1.4,.3,.3));text('neutron',960,700,40,'c',(.82,.86,1),ss(hit+.3,hit+.8,t)*(1-ss(E('e2',1)-.1,E('e2',1)+.3,t)),'m')
    A=ss(hit+.35,hit+.9,t);lv=float(np.mean(eo[m]));text('electrons left to push',960,880,34,'i',tCYN,A,'m');go();line([[660,948],[1260,948]],np.array([.10,.16,.25])*A,7) # bar = the share of electrons still on screen
    if lv>.01: line([[660,948],[660+600*lv,948]],CYN*A*1.1,7)
def s_e3(t): # iron core (about 3,000 km wide) -> neutron star, a zoom that follows the shrinking ball
    t0=E('e3')-.35;ta=E('e3',0)+.25;tb=E1('e3',0)-.5;k=float(np.clip((t-ta)/(tb-ta),0,1));k=ss(0,1,k);D=np.exp(np.log(3000)*(1-k)+np.log(2*Rns(1.44))*k)
    kz=float(ss(ta+.6,tb+.9,t));px=np.exp(np.log(700/3000.)*(1-kz)+np.log(430/(2*Rns(1.44)))*kz);R=D*px/2;black();sky(cmat(gal(80,2),roll=6+(t-t0)),50,0.077*(1-.4*kz),.8,7.6)
    b=ss(tb-.1,tb+.05,t)*np.exp(-max(t-tb,0)*2.2);nsb(960,500,max(R,3)*(1+.10*np.sin((t-tb)*26)*np.exp(-max(t-tb,0)*4)*(t>tb)),t,1.05+2.2*b,rot=I3)
    go()
    if t>tb:
        w=t-tb;s=(w*620+R);a=np.linspace(0,6.2832,200);line(np.stack([960+s*np.cos(a),500+s*np.sin(a)],1),np.array([.8,.9,1.3])*np.exp(-w*2.)*1.6,5.)
    # scale bar: true length for its label
    for L,lb in((3000,'3,000 km'),(1000,'1,000 km'),(300,'300 km'),(100,'100 km'),(30,'30 km'),(10,'10 km')):
        w=L*px;a=float(ss(168,190,w)*(1-ss(505,555,w)))
        if a>.02: go();line([[960-w/2,900],[960+w/2,900]],np.array([.7,.78,.9])*a,2.);line([[960-w/2,890],[960-w/2,910]],np.array([.7,.78,.9])*a,2.);line([[960+w/2,890],[960+w/2,910]],np.array([.7,.78,.9])*a,2.);text(lb,960,918,32,'im',(.85,.89,.95),a,'m')
    note('Slowed down. A newborn one is wider at first, then shrinks as it cools.',win(t,ta,E('e4')-.45))
def s_e4(t):
    u=t-(E('e4')-.4);A=np.radians(-105+3.2*u);r=74-2.6*u;h=31+1.0*u;ro=np.array([r*np.cos(A),r*np.sin(A),h]);s=ss(0,1.6,u);nyc(ro,(-9,8,8.0),56,bc=(0,13,13.4+26*(1-s)**2),R=Rns(1.44),k=1.0,amb=.30,tm=t)
    text('Neutron star',150,120,84,'cb',(1,1,1),ss(.5,1.3,u));text('1.4 Suns of matter, 24 km across',152,226,34,'i',tCYN,ss(E('e4',1)+.3,E('e4',1)+1.1,t));text('New York City, same scale',1770,956,30,'im',tW,ss(E('e4',1)+1.6,E('e4',1)+2.4,t),'r');note('For size only. Image: Copernicus Sentinel-2, 2024',ss(1.2,2,u))
PER=1.3373;TK0=E1('f1',1)+.12
def rotax(ph,inc=np.radians(62),al=np.radians(58)): # spin axis tilted, magnetic axis at angle al ; at ph=0 the beam points at us
    s=np.array([np.sin(np.radians(12)),np.cos(np.radians(12)),0.]);z=np.array([0,0,1.]);s=s*np.sin(inc)+z*np.cos(inc);e1=z-s*np.dot(z,s);e1/=np.linalg.norm(e1);e2=np.cross(s,e1);return s,np.cos(al)*s+np.sin(al)*(np.cos(ph)*e1+np.sin(ph)*e2)
TICKS=[TK0+PER*i for i in range(40)]
def pulse(t,w=.05): return sum(np.exp(-((t-x)/w)**2) if t<x else np.exp(-(t-x)/(w*1.8)) for x in TICKS)
def s_f1(t):
    u=t-(E('f1')-.35);black();sky(cmat(gal(56,3.5),roll=u*.2),40,0.065,1.,8.2);p=pulse(t) if t>TK0-.3 else 0;go();dots([[960,540]],[4+3*p],[np.array([.5,.65,1.])*(1+6*p)],3);dots([[960,540]],[30+150*p],[np.array([.35,.6,1.2])*(.25+1.6*p)])
    for i in range(2):
        a=i*np.pi/2;l=np.linspace(-1,1,60);line(np.array([960,540])+np.array([np.cos(a),np.sin(a)])*(l*330*p)[:,None],np.exp(-abs(l)*6)[:,None]*np.array([.6,.9,1.5])*p,1.2)
PAP=Pass(NO+'''uniform float sx,k;void main(){vec2 p=vec2(gl_FragCoord.x+sx,1080.-gl_FragCoord.y);float g=fbm(p*.9)*.10+fbm(p*.05)*.12;vec3 C=vec3(.80,.74,.62)*(.80+g);vec2 q=abs(fract(p/vec2(40.,40.))-.5);float l=smoothstep(.47,.49,max(q.x,q.y));vec2 q5=abs(fract(p/vec2(200.,200.))-.5);float l5=smoothstep(.492,.497,max(q5.x,q5.y));C=mix(C,vec3(.42,.52,.50),l*.22+l5*.35);
 float y=gl_FragCoord.y;float v=(.35+.75*exp(-pow((uv.x-.62)*1.5,2.)-pow((uv.y-.55)*1.6,2.)));float ed=smoothstep(120.,128.,1080.-y)*smoothstep(960.,952.,1080.-y);C=mix(vec3(.030,.022,.016)*(1.+fbm(p*vec2(.004,.05))),C,ed);o=vec4(C*v*k,1);}''')
AMPS=np.random.default_rng(9).uniform(.55,1.35,60)
def trace(tau): # chart height at time tau: pulses of varying strength on receiver noise
    y=4*np.sin(tau*31)*np.sin(tau*7.3)+5*np.sin(tau*53+1)*np.sin(tau*11.7)+3*np.sin(tau*97)
    for i,x in enumerate(np.arange(-30,30)*PER+TK0): d=tau-x;y=y+230*AMPS[i%60]*np.where(d<0,np.exp(-(d/.03)**2),np.exp(-d/.055))
    return y
def s_f2(t):
    u=t-(E('f2')-.35);V=250.;pen=1180;ctx.disable(moderngl.BLEND);PAP(fb,nz=nz,sx=float(t*V%8000),k=.40);add();x=np.arange(-20,pen,1.);tau=t-(pen-x)/V;y=640-trace(tau);line(np.stack([x,y],1),np.array([.0,.0,.008]),2.8,1.)
    # pen arm
    py=640-float(trace(np.array([t]))[0]);line([[pen+0,py],[pen+430,1000]],np.array([.03,.028,.026]),13,1.);line([[pen+2,py-4],[pen+430,994]],np.array([.55,.50,.42])*.6,2.4,1.);dots([[pen,py]],[9],[(.05,.05,.06)],3,1.)
    A=win(t,E('f2',1)+.3,999);i=int(np.floor((t-1.2-TK0)/PER));xs_=[pen-(t-(TK0+PER*j))*V for j in(i-1,i)]
    if A>.01:
        go();y_=770;c=np.array([.45,.05,.03])*.8;line([[xs_[0],y_],[xs_[1],y_]],c,2.4,.9*A)
        for q in xs_: line([[q,y_-16],[q,y_+16]],c,2.4,.9*A)
        text('1.34 seconds',sum(xs_)/2,y_+18,38,'cb',(.45,.05,.03),A,'m')
    text('1967',150,18,72,'c',tW,ss(.5,1.2,u));text('Jocelyn Bell',340,44,36,'i',tCYN,ss(1.6,2.3,u));note('A re-creation, drawn with the real pulse rate',ss(1.6,2.3,u))
def spin(t,t0,t1): # shrinking star: angular speed ~ 1/R^2
    pass
_ft=np.arange(E('f3')-1,E('f3',1)+.5,1/240.);_fk=ss(E('f3',0)+.1,E('f3',0)+2.6,_ft);_fr=np.exp(np.log(5.)*(1-_fk));_fo=22./_fr**2;_fp=np.cumsum(_fo)/240
def s_f3a(t): # shrink and spin up
    u=t-(E('f3')-.35);black();sky(cmat(gal(56,3.5),roll=4+u*.3),46,0.057,.8,7.8);R=74*float(np.interp(t,_ft,_fr));ph=float(np.interp(t,_ft,_fp));sp=float(np.interp(t,_ft,_fo));cr,s=np.cos(ph),np.sin(ph);T=np.radians(18);M=np.array([[cr,0,-s],[0,1,0],[s,0,cr]])@np.array([[1,0,0],[0,np.cos(T),np.sin(T)],[0,-np.sin(T),np.cos(T)]])
    ball(960,520,R,k=1.,mot=.38,ms=2.4,tm=0,hal=.25,rot=M.T,col=(.80,.86,1.2),edge=(.38,.42,1.1))
    # surface spots that show the turning
    go();r=np.random.default_rng(2)
    for i in range(9):
        lo,la=r.random()*6.28,(r.random()-.5)*1.8;n=np.array([np.cos(la)*np.sin(lo+ph),np.sin(la),np.cos(la)*np.cos(lo+ph)]);n=np.array([n[0],n[1]*np.cos(T)+n[2]*-np.sin(T)*-1,n[2]*np.cos(T)-n[1]*np.sin(T)])
        if n[2]>.05: blob(960+n[0]*R,520-n[1]*R,R*.055*max(n[2],.2),R*.06,np.array([.0,.02,.10])*.5,.42*n[2])
    text('smaller',760,880,40,'c',tW,win(t,E('f3')+.6,999),'r');text('→',960,872,44,'d',tG,win(t,E('f3')+1.,999),'m');text('faster',1160,880,40,'c',tCYN,win(t,E('f3')+1.5,999),'l');note('A real core shrinks over 100 times and spins up over 10,000 times',ss(E('f3')+1.2,E('f3')+2,t))
def s_f3b(t):
    u=t-(E('f3',1)-.25);black();sky(cmat(gal(56,3.5),roll=6+u*.25),46,0.049,.8,7.8);ph=2*np.pi*(t-TK0)/PER;s,ax=rotax(ph);p=pulse(t);x,y,R=960,540,64+3*u
    go();line([[x-s[0]*R*3.1,y+s[1]*R*3.1],[x+s[0]*R*3.1,y-s[1]*R*3.1]],np.array([.35,.4,.5])*.7,1.4);fieldlines(x,y,R,ax,ph*0,.8);nsb(x,y,R,t,1.05);beams(x,y,R,ax,.8,.095);go();dots([[x+ax[0]*R*.6*(ax[2]>0),y-ax[1]*R*.6*(ax[2]>0)]],[200+700*p],[np.array([.45,.7,1.3])*p*1.3])
    text('Pulsar',960,872,84,'cb',(1,1,1),ss(E('f3',2)+.2,E('f3',2)+.9,t),'m');text('each flash: the beam sweeps past us',160,140,34,'i',tCYN,win(t,E('f3',1)+1.2,E('f3',2)-.1));note('The slowest part of this picture is real: one turn in 1.34 seconds' if False else 'Beams are really radio waves, invisible to the eye',ss(1,1.8,u))
xs_=np.random.default_rng(41).random(16000);xs2_=np.random.default_rng(42).random(16000);TB_=np.random.default_rng(30);td=TB_.normal(size=(16000,3));td/=np.linalg.norm(td,axis=1)[:,None];tr_=TB_.random(16000)**.33
def s_f4a(t): # 30 turns a second: a white dwarf would fly apart
    u=t-(E('f4')-.3);tb=E('f4',1)+.75;black();sky(cmat(gal(56,3.5),roll=8+u*.25),46,0.049,.8,7.8);x,y,R=960,500,235;k=ss(0,tb-(E('f4')-.3),u);ob=1-.36*k**2;om=1.5+7*k
    if t<tb+.0: 
        w_=u*om*1.1;M_=np.array([[np.cos(w_),0,np.sin(w_)],[0,1,0],[-np.sin(w_),0,np.cos(w_)]]);ball(x,y,R*(1+.32*k**2),k=.62,mot=.75,ms=2.2,hal=.22,ob=ob,col=WDc,edge=WDe,rot=M_)
    w=max(t-tb+.0,0)
    if t>tb-.55: # matter shed from the equator, moving along tangents
        go();v=t-(tb-.55)*1.;eq=np.exp(-(td[:,1]/.35)**2);T_=np.maximum(v-(1-eq)*.5-.35*(1-tr_)-.35*xs_[:16000],0)*(.55+.9*xs2_);q=R*1.30*tr_[:,None]*td;tn=np.stack([-td[:,2],td[:,1]*.10,td[:,0]],1)*(560*tr_)[:,None];P=q+tn*T_[:,None]+q*.7*T_[:,None];P[:,1]*=.62;m=T_>0;c=np.array([.5,.8,1.3])*(.35+.65*(P[:,2:]/900+.5).clip(0,1));fd=np.exp(-T_*.55)*.55*ss(0,.15,1);dots((np.array([x,y])+P[:,:2])[m],(3.5+13*T_)[m],(c*fd[:,None]*.42)[m])
    a=win(t,E('f4')+.4,999);text('30 turns a second',960,130,52,'c',tW,a,'m');note('Spin slowed down',a);text('a white dwarf tears itself apart',960,905,38,'c',tAMB,ss(tb-.3,tb+.3,t),'m')
def s_f4b(t):
    u=t-(E('f4',2)-.25);black();sky(cmat(gal(4,2),roll=u*.25),46,0.049,.8,7.8);x,y,R=960,500,96;s,_=rotax(0)
    # at 716 turns a second one frame holds 30 turns: the beams blur into a double cone
    go()
    for i in range(12): _,ax=rotax(i*2*np.pi/12+t*3.);beams(x,y,R,ax,.075,.12,n=36)
    ball(x,y,R*1.06,k=1.1,mot=0,hal=.4,ob=.93,col=(.80,.82,1.2),edge=(.42,.36,1.15));n=E1('f4',2);a=ss(E('f4',2)+1.6,E('f4',2)+2.4,t);text('716',960,800,130,'cb',(1,1,1),a,'m');text('turns every second',960,942,34,'i',tCYN,a,'m')
    b=ss(E1('f4',3)-.2,E1('f4',3)+.3,t)
    if b>.01:
        go();q=np.linspace(0,1,700)
        for sx in(-1,1): xx=960+sx*(330+q*560);line(np.stack([xx,500+90*np.sin(q*70-t*26*1)*np.exp(-q*1.6)*b],1),(np.array([.35,.8,1.3])*b)[None]*(1-q)[:,None]*np.ones((700,1)),2.4)
# neutron packing: a relaxed random pack of soft balls (simulated)
def _pack(n=420,seed=4):
    r=np.random.default_rng(seed);B=np.array([9.6,6.0,4.6]);p=r.random((n,3))*B
    for k in range(260):
        d=p[:,None]-p[None];d-=np.round(d/B)*B;l=np.sqrt((d**2).sum(-1))+np.eye(n)*9;o_=np.maximum(1.02-l,0);p=(p+.32*(d/l[...,None]*o_[...,None]).sum(1)+r.normal(size=p.shape)*.02*(1-k/260))%B
    return p,B
PKP,PKB=_pack();PKF=np.random.default_rng(1).random((420,6))*6.28
def pack(t,sq=1.,jig=.09,k=1.):
    p=PKP-PKB/2+jig*np.stack([np.sin(t*(7+PKF[:,i])+PKF[:,i+3]) for i in range(3)],1);p=p*sq;z=p[:,2]+4.9;f=1180.;x=960+p[:,0]/z*f;y=540+p[:,1]/z*f;c=np.tile(NEC[None],(420,1))*(.72+.5*np.random.default_rng(3).random((420,1)));c=c*np.array([1.,.94,1.25]);dp=np.clip(1.35-(z-2.6)/5.2,.10,1)[:,None];spheres(np.stack([x,y,z],1),.5*f/z,c*dp*k,1.,.10)
def s_g1(t):
    u=t-(E('g1')-.35);tc=E('g1',1)-.35
    if t<tc:
        k=(np.clip((t-(tc-1.0))/1.0,0,1))**2;black();sky(cmat(gal(4,2),roll=3+u*.25),46,0.049,.8,7.8);nsb(960,470,215*np.exp(k*2.6),t,1.05*(1-.75*k));ring(960,470,215,85,AMB*1.25,True,16,ss(.1,.8,u)*(1-min(k*3,1)));text('?',960,395,150,'cb',(.1,.12,.35),(1-min(k*3,1))*ss(.3,1,u),'m');return
    black();pack(t,1.,.10,.62*ss(0,.5,t-tc)*(1-.80*ss(E('g1',2)-.1,E('g1',2)+.6,t)));go();M=.7*float(ss(E('g1',2)+.2,E('g1',2)+2.6,t));A=ss(E('g1',2)-.1,E('g1',2)+.5,t)
    if A>.01: go();[blob(960,985,620,70,np.array([0,0,0]),.85*A) for _ in(0,1)];dial(M,A,1,lab=False);text('neutron crowding alone: 0.7 Suns',430+1060*.7/3+40,870,34,'c',(.85,.80,1.),ss(E('g1',2)+2,E('g1',2)+2.7,t))
    text('packed neutrons',150,120,44,'c',tW,win(t,tc+.4,E('g1',2)-.1))
def s_g2(t):
    u=t-(E('g2')-.35);black();pack(t,1.35,.05,.16);go();t1=E('g2',1)+.3;t2=E('g2',1)+2.35 # approach then shove
    if t<t1: s=1.0-.12*ss(0,1.8,u)
    elif t<t2: s=.88-.40*ss(t1,t2-.1,t)
    else: w=t-t2;s=.48+.95*(1-np.exp(-w*5.5))
    d=360*s;R=175;sp=max(0,(.80-s)/.32);sqz=1-.12*sp;c=NEC*np.array([1.,.94,1.25])*1.15
    x1,x2=960-d,960+d
    if sp>.01: dots([[960,520]],[330],[np.array([.9,.5,1.5])*sp*1.1])
    for x in(x1,x2): spheres([[x,520,1]],R,c,1.,.18+.5*sp)
    if sp>.05: go();blob(960,520,10+10*sp,85,np.array([1.5,1.1,2.2])*sp*1.3)
    F=np.clip(sp,0,1.2);a=ss(t1+.3,t1+.9,t);go()
    for sg,x in((-1,x1),(1,x2)): arrow([x+sg*(R+22),520],[sg*(210*F),0],np.array([.8,.6,1.6])*1.2*a,9,46);q=ss(t1,t1+.5,t)*(1-ss(t2-.25,t2,t));arrow([x+sg*(R+150),400],[-sg*125,0],AMB*1.2*q,6,34)
    text('the nuclear force',960,150,56,'c',tW,ss(.5,1.3,u),'m');text('pushes back when they get too close',960,830,36,'i',(.85,.78,1.),ss(t2-.6,t2+.2,t),'m')
def Mg(t): return 1.4+.6*float(ss(E('g3',0)+.6,E1('g3',2)+.3,t))
def s_g3(t):
    t0=E('g3')-.35;u=t-t0;tc=E('g3',4)-.4;ph=t>=tc;M=Mg(t)+(.12*float(ss(E('g3',5),E1('g3',5),t)));px=235/12.;R=Rns(M)*px;x=960;y=430;black();sky(cmat(gal(4,2),roll=6+u*.25),46,0.049,.8,7.8)
    if not ph: pour(t,x,y,R,.9*(1-ss(tc-.8,tc,t)))
    nsb(x,y,R,t,1.05);go();ou=ss(tc,tc+.6,t);g=ss(E('g3',4)+1.2,E('g3',4)+2.4,t);b=float(ss(E('g3',5)+.2,E1('g3',5),t));w=.5+.5*np.sin(t*4)
    if ph: ring(x,y,R,70+60*b+5*w,np.array([.25,.18,1.0])*1.0,False,16,ou,gap=14,off=.5);ring(x,y,R,60+5*w,AMB*1.2,True,16,ou);
    if g>.01: ring(x,y,R+60+5*w+18,(26+105*b)*g,np.array([1.5,.22,.10]),True,16,g,gap=16,off=.0);text('extra gravity,',1440,340,40,'c',(1.,.55,.45),g);text('made by the pressure itself',1440,390,30,'i',(1.,.62,.52),g)
    if ph: text('push',480,356,40,'c',(.82,.74,1.),ou,'r')
    dial(M,1,2);text('heaviest well-measured: about 2',430+1060*2/3+44,868,28,'i',(.85,.80,1.),win(t,E('g3',2),tc))
def s_g4(t):
    t0=E('g4')-.35;u=t-t0;tc=E1('g4',0)-.2;rs=2*GMs*Mmax;M=2.12+(Mmax-2.12)*float(ss(0,tc-t0,u));C=cmat(gal(358,1.5),(0,0,1),18+u*.55);R0=Rns(M)/(2.9532*M);w=max(t-tc,0) # star radius in units of rs, camera at 16 rs
    f=w/1.5;R=1.0005+(R0-1.0005)*(1-min(f,1)**2.2) if w<1.5 else 1.0005;bright=1.05*(1-1/R)**2/(1-1/R0)**2*(1-ss(1.35,2.0,w));D=24-3.0*ss(0,9,u)
    lens(C,50,D,max(R,1.0005),bright*.62,.15,1.0,sc=(.80,.82,1.2));go()
    if w<=0: text('',0,0)
    dial(min(M,Mmax) if w<.2 else Mmax,1-ss(.6,1.4,w)*0,3);b=ss(E1('g4',1)+.2,E1('g4',1)+1.,t);text('Black hole',960,90,84,'cb',(1,1,1),b,'m');note('Slowed down',win(t,tc,tc+2.2),1834,60);text('best estimates: 2.2 to 2.3',430+1060*Mmax/3+44,868,26,'i',(1.,.72,.65),win(t,E('g4')+1.8,tc))
GMs=1.4766
def s_h1(t):
    u=t-(E('h1')-.35);black();sky(cmat(gal(330,4),roll=u*.2),56,0.083,.7,7.6);tt_=[E('h1',1)-.1,E('h1',3)-.2,E('h1',4)-.2,E('h1',5)-.2];X=[330,790,1180,1580];Y=470;a=[ss(0,.8,t-q) for q in tt_]
    if a[0]>0: sunb(X[0],Y,185,t,.95*a[0],a[0])
    if a[1]>0: wd(X[1],Y,120,t,1.05,a[1])
    if a[2]>0: nsb(X[2],Y,74,t,1.1,a[2])
    if a[3]>0: 
        go();dots([[X[3],Y]],[62],[(0,0,0)],3,a[3]);th=np.linspace(0,6.2832,120);line(np.stack([X[3]+62*np.cos(th),Y+62*np.sin(th)],1),np.array([.9,.75,.6])*a[3]*(.8+.5*np.cos(th-2.4))[:,None],1.8)
    rows=[('Living star','heat',(1,.86,.62)),('White dwarf','crowded electrons',tCYN),('Neutron star','crowded neutrons',(.84,.78,1.)),('Black hole','nothing',(1.,.60,.52))]
    for i,(n,h,c) in enumerate(rows): text(n,X[i],720,44,'c',tW,a[i],'m');text(h,X[i],782,32,'i',c,a[i],'m')
    text('+ nuclear force',X[2],824,28,'i',rows[2][2],ss(E('h1',4)+1.4,E('h1',4)+2.,t),'m');text('up to about 1.4 Suns',X[1],850,26,'i',tG,a[1],'m');text('to a little past 2',X[2],874,26,'i',tG,a[2],'m')
    b=win(t,E('h1',2),E('h1',3)-.25);text('crowding',985,590,64,'c',tCYN,b,'m');A=win(t,.5,E('h1',1)-.2);text('What holds up a dead star?',960,470,88,'cb',tW,A,'m');note('Not to scale',a[1])
def s_h2(t): # a white dwarf cooling: colour from its temperature
    t0=E('h2')-.35;u=t-t0;ta=E('h2',1)+1.4;tb=E1('h2',2)+.6;k=float(ss(ta,tb,t));T=np.exp(np.log(26000)*(1-k)+np.log(1300)*k);black();sky(cmat(gal(20,3),roll=u*.35),52,0.075,1.,8.2);R=265-2.*u;b=(T/26000)**1.15;lum=1.05*max(b,.0)**.55*(1-ss(tb-1.4,tb+1.2,t))
    c=bbc(max(T,1500));c=np.minimum(c,3.);cb=np.array(WDc)*(1-ss(.0,.35,k))+c*ss(.0,.35,k);ball(960,500,R,k=lum*.66,mot=.3,ms=2.6,tm=t*.5,hal=.22,col=cb,edge=cb*np.array([.55,.6,.9])*(1-k)+cb*k*.6);go();dots([[960,500]],[R],[(0,0,0)],3,0)
    th=np.linspace(0,6.2832,160);e=ss(tb-1.6,tb,t);line(np.stack([960+R*np.cos(th),500+R*np.sin(th)],1),(np.array([.10,.13,.20])*e)[None]*(.5+.5*np.cos(th+2.2))[:,None],1.4)
    text('The Sun’s future',150,130,48,'c',tW,win(t,t0+.6,E('h3')-.3));text('half a Sun of matter, about the size of Earth',152,194,28,'i',tG,win(t,t0+1.2,E('h3')-.3))
    note('Sped up. Really far longer than the age of the universe.',win(t,ta-.6,E('h3')+.9))
    a=ss(E('h3')-.1,E('h3')+.5,t);text('Heat runs out.',960,820,60,'c',(1,.84,.62),a,'m');text('Crowding never does.',960,900,60,'c',tCYN,ss(E('h3',1)-.1,E('h3',1)+.5,t),'m')
SC_=[(0,s_a1),(E('a2')-.25,s_a2),(E('a3')-.3,s_a3),(E('b1')-.35,s_b1),(E('b2')-.3,s_b2),(E('b4')-.35,s_b4),(E('c1')-.35,s_c1),(E('c2')-.35,s_box),(E('c5')-.35,s_c5),(E('d1')-.4,s_d1),(E('d2')-.35,s_d2),(E('d3')-.3,s_d3),(E('d4')-.3,s_d4),(E('d5')-.35,s_d5),(E('d5',1)-.35,s_ship),(E('e1')-.35,s_e1a),(E('e1',1)-.3,s_e1b),(E('e2')-.35,s_e2),(E('e3')-.35,s_e3),(E('e4')-.4,s_e4),(E('f1')-.35,s_f1),(E('f2')-.35,s_f2),(E('f3')-.35,s_f3a),(E('f3',1)-.25,s_f3b),(E('f4')-.3,s_f4a),(E('f4',2)-.25,s_f4b),(E('g1')-.35,s_g1),(E('g2')-.35,s_g2),(E('g3')-.35,s_g3),(E('g4')-.35,s_g4),(E('h1')-.35,s_h1),(E('h2')-.35,s_h2)]
FAST={'s_box','s_c1','s_f4b'} # no dip to black where a move carries the cut
def frame(t):
    i=max(k for k,(a,_) in enumerate(SC_) if t>=a-1e-6);a,f=SC_[i];b=SC_[i+1][0] if i+1<len(SC_) else DUR+1
    fade=min(1,float(ss(-.02,.22,t-a)) if i else float(ss(0,.8,t)));fade=min(fade,float(ss(-.02,.20,b-t)));
    if i==len(SC_)-1: fade=min(fade,float(1-ss(DUR-2.0,DUR-.25,t)))
    if f is s_c1: fade=max(fade,0) if t-a<1 else fade
    f(t);finish(int(t*24),fade=fade,bk=.085);flush()
