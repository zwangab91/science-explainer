CUPS=[(0,0,'60.00'),(-2,8,'60.01'),(12,34,'59.99')] # offsets in grid (i-50,j)
_r=np.random.default_rng(12)
MANY=[(int(a),int(b),f'{60+max(-.03,min(.03,_r.normal()*.0137)):.2f}') for a,b in zip(_r.integers(-26,27,120),_r.integers(9,60,120))]
def cuplab(c,i,j,s,a,sz=30):
    X,Y,d=c((i*2.3,j*2.3,.95))
    if a<=0 or not(-50<X<1970) or not(20<Y<1060):return
    lab(s+' °C',X,Y-18,a,sz,f='ib')
def s_hall(t):
    c=hall(t);a=q('a1',1);k=1-ss(9.3,9.8,t)
    for m,(i,j,s) in enumerate(CUPS): cuplab(c,i,j,s,ss(q('a1',m+1)+.25,q('a1',m+1)+.7,t)*k,[42,36,32][m])
    b=q('a2')
    used=[]
    for m,(i,j,s) in enumerate(MANY):
        X,Y,_=c((i*2.3,j*2.3,.95))
        if any(abs(X-u)<118 and abs(Y-v)<30 for u,v in used):continue
        used.append((X,Y));cuplab(c,i,j,s,win(t,b+.3+2.4*(m/120),q('a3')+.1,.3,.4)*.92,22)
def s_pot(t,t0): u=t-t0;return still('pot',t,(0,0,-.05*u),1.01+.008*u,haze=110)
def s_title(t):
    t0=q('b1')-.1;b=q('b1',1,1);u=t-t0
    sky(t,-30+u*.9,16+3*ss(0,5,u),66,0)
    a=win(t,b+.35,q('b2')-.1,.9,.6);text('Cosmic Inflation',960,500,150,'cb',(1,.97,.92),a,'m',4)
def s_glow(t):
    t0=q('b2')-.1;m=q('b3',2)
    y=-24+(t-t0)*.7 -52*ss(q('b2',1,1)-.6,q('b3')+.8,t)+158*float(sm5(m-.1,q('b3',3)+.1,t))
    g=float(ss(q('b2')+.7,q('b2',1)+.5,t));e_=float(sm5(t0,t0+3.2,t));y0=-30+(t0-q('b1')+.1)*.9+(t-t0)*.9;y=y0+(y-y0)*e_;sky(t,y,19-2*e_,66,g,1e-4)
    cap('the glow is really microwaves; here it is shown as a color',win(t,q('b2',1),q('b3')-.1))
    a=win(t,q('b3')+.6,m+.5,.5,.5);b=win(t,q('b3',3),q('c1')-.1,.4,.4)
    for x,s in((a,1),(b,1)): text('2.725',935,430,120,'cb',(1,.97,.92),x,'m');text('K',1110,430,54,'cb',(1,.97,.92),x,'m');lab('above absolute zero',960,486,x*.9,28)
    cap('after subtracting the effect of our own motion through space',win(t,q('b3',3)+.2,q('c1')-.1))
def s_milk(t):
    t0=q('c1')-.1;u=t-t0;F=lazy('milk',lambda:np.load('a/milk.npy'));f=min(u*12*1.0,len(F)-1.01);i=int(f);w=(F[i]*(1-f+i)+F[i+1]*(f-i)).astype('f4')
    c=still('milk',t,(0,0,0),1.01+.006*u,haze=60);B=plate('milk')
    P=lazy('MILK',lambda:Pass(NOI+'''uniform sampler2D m,ca;uniform mat3 R;uniform vec3 p;uniform float f;void main(){vec2 s=(uv-.5)*vec2(1920,1080)/f;vec3 d=R*vec3(s,-1.);vec3 w=p+d*((.6-p.z)/d.z);float r=length(w.xy)/.448;if(r>1.02)discard;float x=texture(m,w.xy/.448*.5+.5).r;x=smoothstep(.0,.62,x);
 vec3 t=mix(vec3(.16,.034,.004),vec3(.70,.44,.22),x)*(1.05+.35*w.x*-1.);vec3 h=normalize(normalize(p-w)+normalize(vec3(-3,2.5,3.4)));t+=vec3(1,.85,.7)*pow(max(h.z,0.),90.)*.35;t*=1.-.45*smoothstep(.80,1.02,r);o=vec4(t,1)*smoothstep(1.015,.995,r);}'''))
    mt=tex(384,384,1,'f4',np.ascontiguousarray(w).tobytes());add();P(fb,nz=nz,m=mt,R=c.R,p=c.p,f=c.f);ctx.disable(moderngl.BLEND);mt.release()
MA=np.array([-41.476,0]);MB=-MA
def sh(s,x,y,sz,f,col,a,anc='m',tr=0): # text with a soft dark edge, for bright backgrounds
    for k in range(3 if a>.02 else 0):text(s,x,y,sz,f,(0,0,0),a*.8,anc,tr)
    text(s,x,y,sz,f,col,a,anc,tr)
def bracket(x0,x1,y,a,s,col=tW):
    add();c=np.array(col)*.8*a;line(np.array([[x0,y],[x1,y]]),c,1.4,a*.5);line(np.array([[x0,y-9],[x0,y+9]]),c,1.4,a*.5);line(np.array([[x1,y-9],[x1,y+9]]),c,1.4,a*.5);ctx.disable(moderngl.BLEND);lab(s,(x0+x1)/2,y+44,a,32)
def s_map1(t):
    t0=q('c3')-.1;pull=float(sm5(q('c4')-.1,q('c4',1)+.9,t));W_=4.3*(112/4.3)**pull;cx=MA[0]*(1-pull**1.0) if pull>0 else MA[0]
    # keep the first spot in frame while pulling back
    cx=MA[0]+ (0-MA[0])*(W_-4.3)/(112-4.3)
    u=np.clip((t-(q('c3')+1.6))/(q('c3',2,1)-.2-q('c3')-1.6),0,1);age=max(AGE0*YR*u,1.);r=rea_(age)/1e6 if u>0 else 0
    MAP(fb,nz=nz,W=W_,ra=r,rb=r,tm=t,hot=1.,on_b=float(ss(.55,.9,pull)),C=(cx,0),A=MA,B=MB,lock=0.,lit=float(ss(t0,t0+.8,t)))
    px=1920/W_;k=1-ss(q('c4')-.1,q('c4')+.5,t);e=win(t,q('c3')+1.4,q('c4')+.4)
    text('age of the universe',960,62,26,'i',tG,e,'m');text(fage(age) if u>0 else '0',960,116,46,'im',tW,e,'m')
    a=ss(q('c3',2)-.2,q('c3',2)+.4,t)*k;Y=540+r*px+52
    if a>.01:bracket(960,960+r*px,540+r*px+40,a,'as far as light could get',tCY)
    lab('one spot in the sky',960,488,win(t,t0+.7,q('c3',0)+3.0),30)
    b=ss(q('c4',1)-.1,q('c4',1)+.4,t);x0,x1=960-41.476*px,960+41.476*px
    if b>.01: bracket(x0,x1,700,b,f'{2*41.476:.0f} million light-years apart')
    b2=ss(q('c4',1)+.5,q('c4',1)+1.,t);lab('one spot',x0,470,b2,28);lab('the opposite spot',x1,470,b2,28)
    lab('light’s reach: 840,000 light-years',x0,614,b2,24,tCY);lab('light’s reach: 840,000 light-years',x1,614,b2,24,tCY)
    text('to scale',960,1000,34,'ci',(1,.93,.8),ss(q('c4',2),q('c4',2)+.4,t),'m')
TY,TP=8.,21.
def s_thumb(t):
    t0=q('d1')-.1;w=float(sm5(q('d2')+.1,q('d2')+3.0,t));hf=38+36*w;T=dirn(TY,TP);z=q('d3')
    sp=1.2+150*float(ss(q('d2')+.0,q('d2',0,1)+.3,t))**1.6 if t>q('d2') else -10;mos=float(ss(z-.1,z+.7,t)*(1-ss(q('d3',1)-.1,q('d3',1)+.7,t)));cel=1-.75*float(ss(q('d3',1)+.4,q('d3',1)+1.1,t))
    R,f=sky(t,TY-1+1.4*sin(t*.23)*(1-w)+7*w,TP-3.5+1.5*w,hf,1,1e-4,mos,1,1,T,sp,win(t,q('d1',2)-.1,q('d2')+1.8,.6,1.2),cel)
    X,Y=proj(R,f,T);up=float(sm5(q('d1',1)-.3,q('d1',1)+1.0,t));dn=float(sm5(q('d2')-.35,q('d2')+1.35,t));sz=2*f*np.tan(np.radians(20))
    hand(X+3*sin(t*1.1),Y+(1-up)*900+dn*1100+3*cos(t*.9),sz,HT,(1.35,1.15,1.05))
    lab('a circle 2.3° wide: about one thumb',X,Y-f*np.radians(1.158)-34,win(t,q('d1',2)+.6,q('d2')+.2),28)
    text('about 10,000 patches',960,150,58,'cb',(1,.97,.92),win(t,q('d2')+1.6,z-.1),'m')
    a=win(t,z+.1,q('d3',1)-.05,.4,.3);text('what you would expect from strangers',960,150,50,'cb',(1,.97,.92),a,'m')
    text('what we see',960,150,58,'cb',(1,.97,.92),win(t,q('d3',1)+.3,q('e1')-.1,.4,.3),'m')
def agee(t):
    a,b,c,d=q('e1',1)+.2,q('e1',1,1)-.2,q('e2',1)+.2,q('e2',2)+.8;L=lambda y:np.log(y*YR)
    if t<b:v=L(AGE0)+(L(3000)-L(AGE0))*sm5(a,b,t)
    else:v=L(3000)+(0-L(3000))*sm5(c,d,t)
    return float(np.exp(v))
def s_map2(t):
    age=agee(t);sp=sep_(age)/1e6;r=rea_(age)/1e6;z=float(sm5(q('e2')-.2,q('e2',1)+.4,t));full=sep_(AGE0*YR)/1e6
    W_=np.exp(np.log(112)*(1-z)+np.log(sp*112/full)*z);A=np.array([-sp/2,0]);S_=1.
    MAP(fb,nz=nz,W=112.,ra=r*112/W_,rb=r*112/W_,tm=t,hot=1.,on_b=1.,C=(0.,0.),A=A*112/W_,B=-A*112/W_,lock=0.,lit=1.)
    h=sp*1920/W_/2;a=win(t,q('e1')+.2,q('e3',1)-.2,.5,.3);x0,x1=960-h,960+h
    text('age of the universe',960,130,26,'i',tG,a,'m');text(fage(age),960,190,56,'im',tW,a,'m')
    if h>130:bracket(x0,x1,690,a,fmt(sp*1e6)+' apart')
    else:lab(fmt(sp*1e6)+' apart',960,690,a,32)
    b=a*ss(q('e2')+.2,q('e2',1),t);lab('light’s reach: '+freach(r*1e6),960,800,b,32,tCY);lab('(twice as far as in still space, because space grew along the way)',960,842,ss(q('e2',3),q('e2',3)+.5,t)*(1-ss(q('e3',1)-.6,q('e3',1)-.2,t)),24,tCY)
    cap('the picture is enlarged as we go back, so the two spots stay on screen',win(t,q('e2',1)+.2,q('e3')))
def s_cupsdiff(t):
    t0=q('e3',1)-.15;hall(13.4+.35*(t-t0),raw=True,mode=1,amt=float(ss(t0+.2,t0+1.3,t)))
# ---- the stretch. ring = distance light can cover while space doubles its size; numbers as in rigor/phys.py
RR=1.4;PA=(0.,0.)
def dbl(t):
    a,b,c=q('f3')+1.15,q('f3',1)+.35,q('f3',2)+.1;e0=lambda x:float(sm5(0,.62,x))
    n=e0(t-a)+e0(t-b)+e0(t-c);s=c+.75;e=q('f3',3,1)+1.6
    if t>s:u=min((t-s)/(e-s),1);n+=87*(u**2.2*(1-u)+u*(u*u*(3-2*u)))*1. if u<1 else 87
    return n
def skin_h(c,x,z,S,inn): return 0.
def s_early(t):
    u=(t-(q('f1')-.1))/(q('f2')-.1-q('f1')+.1);k=float(sm5(-.15,1.02,u))
    eye=(26*(1-k)+0,15*(1-k)+4.7*k,34*(1-k)+7.6*k);tg=(8*(1-k)+.27,-.2,2*(1-k)-1.1*k)
    sheet(eye,tg,1350,r0=1.75,pc=(.27,0),inn=1,lum=1.,fog=30+46*(1-k),far=160,t=t,near=1.2)
    a=win(t,q('f1')+.5,q('f1',1)+.2);text('1980 to 1982',960,190,92,'cb',(1,.97,.92),a,'m')
    cap('Alan Guth, Alexei Starobinsky, Katsuhiko Sato, Andrei Linde, Andreas Albrecht, Paul Steinhardt',a)
    cap('a slice of space: height and color both show temperature',win(t,q('f1',1)+.4,q('f2')-.2))
def s_patch(t):
    n=dbl(t);S=2.**min(n,60);inn=float(1-ss(q('f2',1)+.3,q('f2',2)+1.5,t));k=float(ss(q('f3')-.4,q('f3')+1,t));d=t-q('f2')
    hi=float(ss(3,9,n));eye=(.0+.03*d*(1-k),4.7-1.7*hi,7.6-.6*hi);tg=(.27,-.2,-1.1-3.0*hi);q_=0.10*float(ss(2.,8,n)*(1-ss(12,24,n)))
    rate=(dbl(t+.02)-dbl(t-.02))/.04;gaa=.34*float(ss(q('f3')-.5,q('f3')+.3,t))/(1+(rate/7)**3)
    sm=max(S,1e-9);inside=1.75*S>400
    c=sheet(eye,tg,1350,S=min(S,4096.),n=n%64,r0=1.75 if not inside else 1e6,pc=(.27,0),inn=inn,lum=1.,q=q_,ga=gaa,pa=PA,rr=RR,ron=.8*float(ss(q('f2',1)-.1,q('f2',1)+.6,t))*(1-.0*hi),fog=30,t=t)
    # rushing streaks while the doublings are too fast to follow
    st=float(ss(5,14,rate))*.9
    if st>.01:
        r=np.random.default_rng(5);m=230;an=r.uniform(-pi,pi,m);ph=(r.random(m)+t*r.uniform(.9,1.6,m))%1;D=.8*np.exp(ph*4.0);D2=D*1.35;P=np.stack([D*cos(an),0*D+.02,D*sin(an)],1);P2=np.stack([D2*cos(an),0*D+.02,D2*sin(an)],1);x,y,z=c(P);X,Y,Z=c(P2);ok=(z>.6)&(Z>.6);add()
        line(np.stack([np.stack([x,y],1),np.stack([X,Y],1)],1)[ok],np.array([1.,.8,.55])*(.32*st*sin(pi*ph[ok]))[:,None,None],1.6);ctx.disable(moderngl.BLEND)
    h=.0;xb=.53*S;a0=float(ss(q('f2')+.6,q('f2')+1.3,t));xa,ya=pin(c,0,0,h,CY*1.3,a0)
    if xb<60:xb_,yb=pin(c,xb,0,h,AM*1.6,a0*float(1-ss(20,55,xb)))
    # light crossing back and forth
    f=win(t,q('f2',1)+.1,q('f3')+.5)
    if f>.01:
        for m in range(6):
            v=((t-q('f2',1))*.55+m/3.)%1;x=v*.53 if m<3 else .53*(1-v);X,Y,z=c((x,.12,0));add();dots([[X,Y]],26,np.array([1.2,1.3,1.4])*f*sin(pi*v));ctx.disable(moderngl.BLEND)
    lab('far smaller than a proton',960,150,win(t,q('f2')+1.6,q('f2',1)+.1),40,f='cb')
    X,Y,_=c((0,0,RR));lab('as far as light can reach',X,Y+44,win(t,q('f2',1)+.4,q('f3')+.6),28,tCY)
    b=ss(q('f3')+.8,q('f3')+1.4,t)*(1-ss(q('f4',1,1)-.1,q('f4',1,1)+.3,t));N=int(np.floor(n+.3));g=2.**N
    text(f'doublings: {N}',960,140,40,'im',tW,b,'m')
    big_=['million','billion','trillion','thousand trillion','million trillion','billion trillion','trillion trillion','thousand trillion trillion'];k3=int(np.log10(g)+1e-9)//3
    s=(f'{g:,.0f}' if N<20 else f'{g/10**(3*k3):.0f} '+big_[k3-2]) if N<90 else 'about a thousand trillion trillion';s+=' times wider'
    text(s,960,206,52,'cb',(1,.95,.85),b if N>0 else 0,'m')
    x,y,_=c((0,0,0));lab('this spot',xa,ya-44,ss(q('f4',1)+.3,q('f4',1)+.9,t)*b,28,tCY)
    e=ss(q('f4',1)+1.1,q('f4',1)+1.7,t)*b;wd_=font('im',30).getlength('its old neighbor: about 5 × 10');sh('its old neighbor: about 5 × 10',1596-wd_/2,470,30,'im',(1,.88,.62),e,'l');sh('26',1598+wd_/2,457,20,'im',(1,.88,.62),e,'l');sh('times farther than light’s reach',1610,512,30,'im',(1,.88,.62),e,'m')
    if e>.01:add();line(np.array([[1480,560],[1740,560]]),AM*e*1.4,2.5,e);arrow((1700,560),(70,0),AM*e*1.4,2.5,18,e);ctx.disable(moderngl.BLEND)
    cap('about 90 is the least that would do; nobody knows the real number',win(t,q('f3',3)+1.2,q('f4',1)))
def s_grid(t):
    t0=q('f5')-.1;n=2.6*float(sm5(q('f5',2)-.1,q('f5',4)-.2,t));S=2.**n;u=t-t0
    c=sheet((.4+.05*u,8.2,8.6),(1.6,0,-.4),1250,S=S,n=n,r0=1e6,inn=0,lum=0,q=0,ga=.75,gfix=1,pa=PA,rr=RR,ron=.8,fog=44,t=t)
    pin(c,0,0,0,CY*1.3);xb=.53*S;pin(c,xb,0,0,AM*1.6)
    X,Y,_=c((0,0,RR));lab('light’s reach',X,Y+40,win(t,t0+.4,q('f5',4)+1.6),28,tCY)
    sh('each spot stays at its own place on the grid; the grid itself grows',960,150,40,'cb',(1,.97,.92),win(t,q('f5',2),q('g1')-.2))
ORB=Pass(NOI+'''uniform vec2 c;uniform float r,tm,a,k;uniform samplerCube cm;void main(){vec2 p=vec2(uv.x*1920.,(1.-uv.y)*1080.)-c;float d=length(p)/r;if(d>1.004)discard;float z=sqrt(max(0.,1.-d*d));vec3 n=vec3(p.x/r,-p.y/r,z);float s=sin(tm*.12),co=cos(tm*.12);n=vec3(co*n.x+s*n.z,n.y,-s*n.x+co*n.z);
 float v=texture(cm,vec3(n.z,-n.y,-n.x)).r-.5;vec3 g=mix(vec3(.95,.40,.13)*(1.+.9*v),pal(.56+v*1.1)*.62,k);g*=.42+.75*pow(z,.55);g+=vec3(1.1,.62,.3)*pow(1.-z,3.)*.8;o=vec4(g,1)*smoothstep(1.003,.990,d)*a;}''')
def s_orange(t):
    u=t-(q('g1')-.1);c=still('orange',t,(0,0,0),1.01+.007*u,haze=25);X,Y,d=c(BALL);r=.345*c.f/d*1.004;cm=lazy('cubes',cubes)[2]
    add();ORB(fb,nz=nz,c=(X,Y),r=r,tm=t,a=1.,k=.0,cm=cm);ctx.disable(moderngl.BLEND)
    a=win(t,q('g1',1)+.9,q('g2')-.1);lab('everything we can see today',X,Y-r-38,a,32);X2,Y2,d2=c((.62,0,.345));lab('an orange',X2,Y2-r-38,a,32)
    text('Cosmic inflation',960,150,84,'cb',(1,.97,.92),win(t,q('g1')+.6,q('g1',1)+.3),'m')
    cap('estimates run from about a centimeter to several meters or more',win(t,q('g1',1)+2.,q('g2')-.1))
def s_map3(t):
    t0=q('g2')-.1;x=float(sm5(q('g2')+.0,q('g2',1)+1.2,t));full=95.
    back=float(sm5(q('g3',1)-.2,q('g3',1,1)-.35,t));sp=82.95*np.exp(np.log(2e-3)*(1-x))*np.exp(np.log(1e-3)*back)
    r=.8386*np.exp(np.log(1e-4)*(1-x))*(1-back);A=np.array([-sp/2,0]);MAP(fb,nz=nz,W=112.,ra=r,rb=r,tm=t,hot=1.,on_b=1.,C=(0.,0.),A=A,B=-A,lock=0.,lit=1.)
    h=sp*1920/112/2
    f=float(ss(q('g3',1,1)-.7,q('g3',1,1)-.2,t))
    if f>0:add();dots([[960,540]],190*f+20,np.array([1.3,.8,.4])*f);dots([[960,540]],700*f,np.array([.30,.17,.08])*f);ctx.disable(moderngl.BLEND)
    a=win(t,q('g2',1)+1.3,q('g3',1)-.1)
    if h>130 and back<.01: bracket(960-h,960+h,690,a,'83 million light-years apart, and light has covered less than one')
    text('the same place',960,410,58,'cb',(1,.97,.92),f*(1-ss(q('h1')-.4,q('h1')-.1,t)),'m')
def s_ripple(t):
    t0=q('h1')-.1;u=t-t0;n=u*.55+20;am=float(ss(q('h2')+.8,q('h2')+3.2,t));k=float(sm5(q('h2',1)+.5,q('h2',2)+1.2,t))
    sheet((0,3.6+4.4*k,7.4-1.*k),(0,-.2-.4*k,-2.6+1.6*k),1300,S=2.**(n-20),n=n,r0=1e6,inn=0,lum=0,q=.42*am,ga=.16*(1-.7*k),fog=30,t=t)
    cap('ripples enormously exaggerated; height and color both show temperature',win(t,q('h2')+1.2,q('h3')-.2))
    sh('stretched ripples, big and small, all about equally strong',960,150,42,'cb',(1,.97,.92),win(t,q('h2',2)+.2,q('h3')-.2))
SY,SPT=-24.,24.
def s_reveal(t,y0,con=None,txt=True):
    a,b=q('h3',0,0)+1.6,q('h4',0,1);x=float(ss(0,1,(t-a)/(b-a)));con=10**(-4+4*x)
    sky(t,SY+(t-q('h3'))*.9,SPT,72,1,con*1.0,tex_=1.15)
    e=win(t,q('h3')+.5,b+.25,.5,.4);text(f'contrast × {10**(4*x):,.0f}',960,170,64,'cb',(1,.97,.92),e,'m')
    cap('real data: Planck satellite, ESA, 2013; the strip behind our own galaxy is filled in',win(t,b-.2,q('i1',2)-.3));sh('strong evidence, not proof',960,190,64,'cb',(1,.97,.92),win(t,q('i1',1)-.1,q('i1',2)-.2,.3,.3))
PSKY=pole_sky(-34)
def s_tel(t):
    t0=q('i1',3)-.3;u=t-t0;sky(t,-20+u*.12,22,62,0,land=0,nite=1.1,Q=PSKY)
    x=1-ss(0,14,u);d=(0,0,-1.0*u/12);A=plate('tel');R=A[2];p=A[3]+R@np.array(d)
    add();PL(fb,ca=A[0],za=A[1],cb=A[0],zb=A[1],nz=nz,RT=R,RA=R,RB=R,pT=p,pA=A[3],pB=A[3],fT=A[4]*1920/A[5][0],fA=A[4],fB=A[4],sz=A[5],mixb=0.,two=0.,mode=0.,amt=0.,haze=0.,ga=1.0,tm=0.);ctx.disable(moderngl.BLEND)
    cap('a telescope at the South Pole, looking for gravitational waves from inflation: none found so far',win(t,q('i1',3)+.5,q('i1',4)))
def s_unknown(t):
    u=t-q('i1',2)+.2;k=.05*u
    sheet((9-1.5*k,6.5-.5*k,14-2*k),(1,-.2,-2),1350,r0=1.75,pc=(.27,0),inn=1,lum=1.,fog=34,far=120,t=t)
    sh('what drove it?',960,190,64,'cb',(1,.97,.92),win(t,q('i1',2)+.5,q('i1',2)+2.1,.3,.25));sh('how did it begin?',960,190,64,'cb',(1,.97,.92),win(t,q('i1',2)+2.3,q('i1',3)-.05,.3,.3))
def s_last(t):
    a=q('j1')-.1;sky(t,-62+(t-a)*1.6,18,70,1,1.,tex_=1.15)
def s_end(t):
    a=q('j2')-.15;b=q('j2',0,1);u=t-a;clear();x=float(sm5(a+.9,b+.1,t));r=430*np.exp(np.log(5/430)*x);cm=lazy('cubes',cubes)[2]
    # stars of nothing: only the sky itself, seen from outside, run backward
    add();dots([[960,540]],r*2.3+26,np.array([.40,.22,.10])*(.22+1.1*x));ORB(fb,nz=nz,c=(960.,540.),r=r,tm=t*2,a=1.,k=1-x,cm=cm)
    if x>.5:dots([[960,540]],44,np.array([1.3,.85,.5])*ss(.6,1,x))
    ctx.disable(moderngl.BLEND);cap('the whole sky, seen as a ball, run backward',win(t,a+.5,b-.7))
    text('Cosmic Inflation',960,800,88,'cb',(1,.97,.92),ss(b+.5,b+1.2,t),'m',3);text('a leading idea, still being tested',960,860,30,'i',tG,ss(b+.9,b+1.6,t),'m')
CUT=[(0,s_hall),(q('a3')-.2,lambda t:s_pot(t,q('a3')-.2)),(q('b1')-.35,s_title),(q('b2')-.1,s_glow),(q('c1')-.1,s_milk),(q('c3')-.15,s_map1),(q('d1')-.15,s_thumb),(q('e1')-.15,s_map2),(q('e3',1)-.15,s_cupsdiff),(q('f1')-.35,s_early),(q('f2')-.1,s_patch),(q('f5')-.12,s_grid),(q('g1')-.15,s_orange),(q('g2')-.1,s_map3),(q('h1')-.2,s_ripple),(q('h3')-.12,lambda t:s_reveal(t,0)),(q('i1',2)-.2,s_unknown),(q('i1',3)-.3,s_tel),(q('j1')-.2,s_last),(q('j2')-.15,s_end)]
HARD={1:.35,2:.9,3:0,4:.5,5:.6,6:.6,7:.5,8:.5,9:.8,10:.5,11:.5,12:.5,13:.5,14:.6,15:.5,16:.6,17:.6,18:.7,19:.5} # cross-fade lengths
prevT=tex(W,H);prevF=ctx.framebuffer([prevT]);mixP=Pass('uniform sampler2D a;uniform float k;void main(){o=vec4(texture(a,uv).rgb,1.)*k;}')
if os.path.exists('a/hand.npy'):
    _h=np.load('a/hand.npy',mmap_mode='r');_al=np.array(_h[...,3]);_y=np.nonzero(_al[:,:].max(1)>.5)[0][0];_x=np.nonzero(_al[_y+int(.012*len(_al))]>.5)[0];HT=(float(_x.mean()/len(_al)),float((_y+.022*len(_al))/len(_al)))
BALL=(-.62,-.05,.345)
def frame(t):
    i=[k for k,(a,_) in enumerate(CUT) if t>=a][-1];a,fn=CUT[i];d=HARD.get(i,0) if i else 0;QT.clear();fb.use();fb.clear(0,0,0,1)
    if d and t<a+d:
        CUT[i-1][1](t);tq=list(QT);QT.clear();k=float(ss(0,1,(t-a)/d));ctx.disable(moderngl.BLEND);mixP(prevF,a=hdr,k=1-k);fb.use();fb.clear(0,0,0,1);fn(t);add()
        # scale the new picture, then add the old one
        ctx.blend_func=(moderngl.ZERO,moderngl.SRC_COLOR);fb.use();mixP(fb,a=whiteT,k=k);ctx.blend_func=(moderngl.ONE,moderngl.ONE);mixP(fb,a=prevT,k=1.);ctx.disable(moderngl.BLEND)
    else: fn(t)
    fade=float(ss(0,.9,t)*(1-ss(DUR-1.1,DUR-.1,t)));finish(int(t*24),1.0,fade)
    q_=[(s,x,y,z,f,c,al*fade,an,tr) for s,x,y,z,f,c,al,an,tr in QT];QT[:]=q_;flush();return read()
whiteT=tex(4,4,4,'f2',np.ones((4,4,4),'f2').tobytes())
