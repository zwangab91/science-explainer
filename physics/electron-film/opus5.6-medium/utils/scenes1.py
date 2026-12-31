from skin import *
from scipy.interpolate import PchipInterpolator as PI
ZK=PI([0,6.7,8.6,10.2,12.,13.8,15.6,17.1,18.4,19.6],np.log([.034,.027,3e-3,1.6e-4,6e-6,5e-7,1.4e-8,2.4e-9,6e-10,2.5e-10]))
HC=np.array([.55,.88,1.])
def A(t):   # finger on glass, zoom to an atom
    w=float(np.exp(ZK(min(t,19.6)))); 
    press=lerp(-.9,1,ss(.6,2.9,t)); lift=(1-ss(.2,2.2,t))*.9
    im=skinframe(w,.25+t*.035,t,press,lift)
    im*=ss(0,1.,t)
    e=ss(18.2,19.6,t)
    if e>0:
        cam=camera(lerp(22,9,e),.3,.25); c=cloud(cam,R=6,gain=.30,seed=int(t*24)); specks(c,cam,S1,np.ones(7000),HC,.30)
        proton(c,cam,.8); im=im*(1-e)+c*e
    def ov(o):
        text(o,'Illustration. Structures drawn at their real sizes.',W/2,90,'sans',29,(1,.95,.9),win(t,8.2,12.4,.6,.6))
        scalebar(o,w,ss(6.8,7.6,t)*(1-ss(18.2,19,t)))
        text(o,'Smaller than a wave of visible light. Color from here on is a translation.',W/2,90,'sans',29,(.8,.88,1),win(t,13.2,17.6,.6,.6))
    return im,ov
def B0(t):  # title 19.6-23.2 : dive into the cloud
    e=ss(19.6,23.0,t); cam=camera(lerp(9,2.2,e**1.3),.3+.1*e,.25)
    c=cloud(cam,R=6,gain=.30*(1-.75*ss(21.8,22.9,t)),seed=int(t*24)); specks(c,cam,S1,np.ones(7000),HC,.30); proton(c,cam,.8*(1-ss(21.2,22.6,t)))
    c*=1-ss(22.2,23.1,t); c*=1-.45*win(t,20.0,22.9,.5,.5)
    def ov(o):
        a=win(t,20.1,22.9,.5,.5); text(o,'You are an electron',W/2,H/2,'serif',int(132),(1,1,1),a)
    return c,ov
def lids(t):  # eyelids open onto nothing
    im=black(); o=ss(23.9,25.0,t)*(1-.75*win(t,25.5,25.95,.15,.2)); h=o*H*.75
    X=(xx-W/2)/(W/2); prof=h*(1-.55*X*X)
    d=np.abs(yy-H/2)-prof; m=1/(1+np.exp(-d/26))
    tex=.75+.25*np.sin(xx*.004+np.sin(yy*.012)*1.2)
    warm=np.stack([.20*tex,.045*tex,.02*tex],-1).astype(np.float32)
    im+=warm*m[...,None]*ss(23.1,23.8,t)*(1-ss(25.6,26.6,t)); return im
@njit(fastmath=True,cache=True)
def pitch(w,h,cp,f,r,u,foc,near):
    out=np.zeros((h,w,3),np.float32)
    for j in range(h):
        for i in range(w):
            a=(i+.5-w/2)/(w/2)/foc;b=-(j+.5-h/2)/(w/2)/foc
            dx=f[0]+a*r[0]+b*u[0];dy=f[1]+a*r[1]+b*u[1];dz=f[2]+a*r[2]+b*u[2]
            if dz>-1e-4:
                g=math.exp(-abs(dz)*7)*.05; out[j,i,0]=g*.3;out[j,i,1]=g*.6;out[j,i,2]=g; continue
            t=-cp[2]/dz;x=cp[0]+dx*t;y=cp[1]+dy*t
            D=t*math.sqrt(dx*dx+dy*dy+dz*dz);px=D/(w/2)/foc
            n=0.;tot=0.
            for L,A in((.004,1.),(.015,1.),(.08,.7),(.5,.5),(4.,.5),(20.,.6)):
                q=1/(1+(2.2*px/L)**2); n+=A*q*(vn(x/L,y/L*.6,7)-.5)
            s=.5+.5*math.tanh(8*math.sin(x*math.pi/5.25))
            x+=6.;X=abs(x);Y=abs(y-14.);ins=X<52.5 and Y<34
            g=(.040+.016*s if ins else .022)*(1+1.1*n)
            lw=.06+px*.7;l=0.
            if ins or (X<52.7 and Y<34.2):
                l=max(l,1. if abs(X-52.5)<lw or abs(Y-34)<lw or X<lw else 0.)
                rr=math.sqrt(x*x+(y-14)**2);l=max(l,1. if abs(rr-9.15)<lw else 0.)
                if X>36 and Y<20.15 and (abs(X-36)<lw or abs(Y-20.15)<lw): l=1.
            fog=math.exp(-D/170.);lt=.35+.65*math.exp(-(x*x+(y-14)**2)/1800.)
            g*=lt
            # contact shadow and glow of marble
            rm=math.sqrt((x-6.)**2+y*y);sh=1-.75*math.exp(-(rm/.0045)**2);gl=math.exp(-rm/.012)*.10*near
            out[j,i,0]=(g*.42*sh+l*.16*lt)*fog+gl*.25;out[j,i,1]=(g*1.0*sh+l*.19*lt)*fog+gl*.6;out[j,i,2]=(g*.55*sh+l*.2*lt)*fog+gl
    return out
def look(c,tg,foc):
    c=np.array(c,float);f=np.array(tg,float)-c;f/=np.linalg.norm(f);r=np.cross(f,[0,0,1.]);r/=np.linalg.norm(r);return c,f,r,np.cross(r,f),foc
def marble(t):
    e=ss(35.6,38.9,t); lg=math.exp(lerp(math.log(.045),math.log(78),e))
    az=.35+.12*(t-32)/10; el=lerp(.28,.42,e)
    tg=np.array([lerp(0,0,e),lerp(0,10,e**6),lerp(.005,11,e**6)])
    c=tg+lg*np.array([math.sin(az-.35*e)*math.cos(el),-math.cos(az-.35*e)*math.cos(el),math.sin(el)])
    cam=look(c,tg,1.7)
    im=up(pitch(1440,810,c,cam[1],cam[2],cam[3],1.7,1-ss(1,20,lg)))
    x,y,z=proj([[0,0,.005]],cam); R=.005/z[0]*1.7*W/2
    if R>1.2:   # glass marble with an atom inside
        X=(xx-x[0])/R;Y=(yy-y[0])/R;r2=X*X+Y*Y;m=np.clip((1-np.sqrt(r2))*R*.8,0,1)
        nz=np.sqrt(np.clip(1-r2,0,1)); fr=(1-nz)**3
        in_=np.exp(-r2*5.5)*.75; br=.5+.5*np.sin(t*1.5)
        g=np.zeros_like(im); g+=(in_[...,None]*(CY*(.75+.25*br)+VI*.35)*.8); g+=np.exp(-r2*900)[...,None]*OR*3
        g+=fr[...,None]*np.array([.25,.42,.55],np.float32)*(1-Y[...,None]*.6)
        g+=(np.exp(-(((X+.38)/.17)**2+((Y+.46)/.10)**2)))[...,None]*1.6
        g+=(np.exp(-(((X-.35)/.25)**2+((Y-.62)/.08)**2)))[...,None]*np.array([.1,.3,.35],np.float32)
        im=im*(1-m[...,None])+g*m[...,None]
    a=ss(37.4,39.4,t)
    if a>0:
        s=np.linspace(-150,150,900)
        for k in range(9):
            off=(k-4)*.32; amp=9.
            P=np.stack([s,np.full_like(s,0+off*1.1),13+amp*np.sin(2*np.pi*(s-(t-37)*7)/50)+off*.55],1)
            c0=ss(-150,-150+300*a*1.2,1e9)
            X,Y,Z=proj(P,cam);ok=(Z>1)&(s<-150+330*a)
            if ok.sum()>2: lines(im,np.stack([X[ok],Y[ok]],1),(.12,1.,.35),.55 if k==4 else .10,3 if k==4 else 1,16 if k==4 else 0)
        glow(im,x[0],y[0],5,CY,1.2,1.5)
    def ov(o):
        text(o,'your atom, as a marble',W/2,H-150,'ital',46,(1,1,1),win(t,33.0,36.2,.6,.5))
        a=ss(36.6,37.1,t)
        if a>0:
            text(o,'your atom',x[0],y[0]+74,'ital',38,(.7,.92,1),a); cv2.circle(o,(int(x[0]*8),int(y[0]*8)),int(26*8),(float(.6*a),float(.9*a),float(a)),1,cv2.LINE_AA,3)
            a=ss(39.0,39.8,t)
            # dimension line for one wavelength: crest to crest
            ph=(t-37)*7; s0=12.5+ph-50; s0=s0-50*round((s0+25)/50.)
            P=np.array([[s0,0,25.5],[s0+50,0,25.5]]);X,Y,Z=proj(P,cam)
            p=[(int(X[i]*8),int(Y[i]*8)) for i in(0,1)]; l=o.copy()
            cv2.line(l,p[0],p[1],(.8,1.,.85),2,cv2.LINE_AA,3)
            for q in p: cv2.line(l,(q[0],q[1]-90),(q[0],q[1]+90),(.8,1.,.85),2,cv2.LINE_AA,3)
            o[:]=o*(1-a)+l*a
            text(o,'one ripple of green light: 50 meters',(X[0]+X[1])/2,(Y[0]+Y[1])/2-44,'ital',44,(.8,1,.85),a)
    return im*win(t,32.3,42.2,.6,.5),ov
def flash(im,t,t0,x=W/2,y=H/2,col=(.45,1.,.6),p=1.):
    d=t-t0
    if d<0 or d>3: return im
    im+=np.asarray(col,np.float32)*(3.2*p*math.exp(-d*9))
    r=np.sqrt((xx-x)**2+(yy-y)**2)
    for k in range(3):
        R=2100*(1-math.exp(-d*(1.5-.32*k))); im+=(np.exp(-((r-R)/(22+R*.05))**2)*math.exp(-d*2.0)*(.8-.2*k)*p)[...,None]*np.asarray(col,np.float32)
    glow(im,x,y,90,(1,1,1),2.4*math.exp(-d*3.5)*p,3*math.exp(-d*3)*p); return im
def fp(t,sp=.25,jit=0.): # first-person drifting camera
    c=np.array([.3*math.sin(t*.13)+jit*math.sin(t*61),sp*(t-20)*.4+jit*math.cos(t*53),.2*math.sin(t*.17)])
    return look(c,c+np.array([.1*math.sin(t*.2),1,.06*math.cos(t*.23)]),1.3)
def fdust(im,t,a=.10,sp=1.,kick=0.):
    P=DUST*10; P=P.copy(); a=a*2.2;P[:,1]=(P[:,1]-sp*t*.8-kick+10)%20
    cam=look((0,0,0),(.06*math.sin(t*.2),1,.04*math.cos(t*.23)),1.2)
    x,y,z=proj(P,cam);ok=z>.3; s=np.clip(7/z[ok],1.1,8); b=a*DS[ok]*np.clip(z[ok]/2,0,1)*np.clip((20-z[ok])/6,0,1)
    splats(im,x[ok].astype(np.float32),y[ok].astype(np.float32),s.astype(np.float32),((b/np.sqrt(s))[:,None]*np.array([.4,.62,.9])).astype(np.float32))
# X-ray, wavelength 0.100 nm, scattering through 90 degrees: Compton shift +0.00243 nm, recoil at 44.3 degrees
_LAM=1.0/.529177; _rq=np.random.default_rng(21)
def _pini(n):   # momentum distribution of 1s: 32/pi/(1+p^2)^4 ... sampled by inverse table
    p=np.linspace(0,12,6000); f=p*p/(1+p*p)**4; c=np.cumsum(f);c/=c[-1]; q=np.interp(_rq.random(n),c,p); d=_rq.normal(size=(n,3)); return d/np.linalg.norm(d,axis=1)[:,None]*q[:,None]
_P0=_pini(7000); _Q=4.65*np.array([math.cos(math.radians(44.3)),0,-math.sin(math.radians(44.3))])   # recoil momentum, atomic units
def compton(t,th):
    cam=camera(17,.10+(t-49)*.012,.10); im=black(); d=t-th
    a=ss(49.2,49.9,t)
    if d<0:
        im+=a*cloud(cam,R=6,gain=.34,seed=int(t*24)); specks(im,cam,S1,np.ones(7000),HC,.32*a)
    else:
        P=S1+(_Q+_P0)*d*.5; w=np.ones(7000)*math.exp(-d*.12); specks(im,cam,P,w,HC,.32*(1+1.2*math.exp(-d*2)))
        c=proj(np.array([_Q*d*.5]),cam); sg=70*(1+d*.6); glow(im,c[0][0],c[1][0],sg,CY,.55/(1+d*1.0)**1.2)
    proton(im,cam,.8*a,.12)
    xr=np.array([.72,.80,1.])
    if t>50.2: ray(im,cam,(-17+17*min(1,(t-50.2)/(th-50.2)) if d<0 else 0),_LAM,xr,(1. if d<0 else math.exp(-d*14)),0)
    if d>0: ray(im,cam,1+d*13,_LAM*(1+.00243/.1),xr,ss(0,.12,d)*(d<2.6),1)
    if d>0:
        g=math.exp(-d*7); im+=(np.array([.5,.6,.9],np.float32)*g*.55); x,y,_=proj([[0,0,0]],cam); glow(im,x[0],y[0],70,xr,1.6*g,2*g)
    im*=1-ss(58.7,59.3,t)
    def ov(o):
        text(o,'X-ray, 0.1 nanometer: as fine as the atom itself',W/2,H-110,'ital',42,(.86,.9,1),win(t,50.2,52.7,.4,.3))
        text(o,'Compton scattering. Angles and wavelengths calculated, speeds not to scale.',W/2,90,'sans',27,(.62,.72,.82),win(t,53.0,57.6,.4,.5))
        x,y,_=proj([_Q*max(d,0)*.5],cam); text(o,'you',x[0]+50,y[0]-95,'ital',46,(.75,.95,1),win(t,53.2,55.4,.25,.5))
        rule(o,t,54.6,1,'To see is to be hit.',4.4)
    return im,ov
def ray(im,cam,s0,lam,col,a,ax):
    if a<=0: return
    wid=3.; s=np.linspace(s0-3*wid,s0+3*wid,7000); e=np.exp(-((s-s0)/wid)**2); v=1.0*e*np.sin(2*np.pi*(s-s0)/lam)
    L=np.concatenate([[0],np.cumsum(np.hypot(np.diff(s),np.diff(v)))]); n=int(L[-1]/.016); s=np.interp(np.linspace(0,L[-1],n),L,s); e=np.exp(-((s-s0)/wid)**2); v=e*np.sin(2*np.pi*(s-s0)/lam)
    if ax: k=s>0; s,v,e=s[k],v[k],e[k]
    P=np.stack([s,0*s,v],1) if ax==0 else np.stack([v,0*s,s],1)
    X,Y,Z=proj(P,cam); b=(e**.8)[:,None]*col*a
    splats(im,X.astype(np.float32),Y.astype(np.float32),np.full(len(X),2.2,np.float32),(b*.75).astype(np.float32)); splats(im,X[::14].astype(np.float32),Y[::14].astype(np.float32),np.full(len(X[::14]),22,np.float32),(b[::14]*.12).astype(np.float32))
def B(t):
    s5=48.25; s6=52.6
    if t<32.3:
        im=lids(t); fdust(im,t,.05*ss(27.5,29,t),.4); im*=1-ss(31.8,32.3,t)
        return im,lambda o:text(o,'An electron has no eyes. Everything here is a translation of what it would feel.',W/2,H-96,'sans',29,(.7,.8,.92),win(t,28.6,32.1,.6,.5))
    if t<42.2: return marble(t)
    im=black(); k=ss(0,1,(t-s5)*2)
    fdust(im,t,.09*ss(42.2,43.2,t)+.12*math.exp(-max(0,t-s5)*.8)*(t>s5),.4,kick=6*(1-math.exp(-max(0,t-s5)*1.6))+7*(1-math.exp(-max(0,t-s6)*1.6)))
    w=win(t,42.2,47.6,.8,1.2)
    if w>0:
        ph=(xx/W*.9+yy/H*.18)*2*np.pi*.62-t*1.9
        v=(.5+.5*np.sin(ph))**1.6*(.8+.2*np.sin(yy*.004+t*.6)); im+=(v*w*.42)[...,None]*np.array([.06,.9,.30],np.float32)
    if t>49.2: return compton(t,s6)
    flash(im,t,s5,col=(.62,.72,1.))
    im*=1-ss(58.7,59.3,t)
    for tt in(s5,):
        d=t-tt
        if 0<d<.7: a=26*math.exp(-d*6);M=np.float32([[1,0,a*math.sin(d*70)],[0,1,a*math.cos(d*57)]]);im=cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
    return im,None
# ---- C: falling to a proton ----
_g=np.random.default_rng(9)
_n=1400;_r1=np.random.default_rng(5).gamma(3,.5,_n);_d=np.random.default_rng(6).normal(size=(_n,3));_d/=np.linalg.norm(_d,axis=1)[:,None];VP=_d*_r1[:,None]*1.0
RK=PI([73.6,74.4,76.6,78.2,79.6,82],[4.2,4.2,1.7,.62,1.,1.])
def radius(t): return float(RK(t))
def E1(R): return 1/(2*R*R)-1/R     # energy of a 1s-shaped wave of size R (Bohr radii, hartree); minimum -1/2 at R=1 exactly
def C(t):
    if t<68.4:   # first person fall
        im=black(); v=ss(61.8,68.3,t); s=(max(0,t-61))**2.3*.12
        fdust(im,t,.10*ss(59.3,60.5,t)+.25*v,.3,kick=s)
        a=ss(59.6,62.4,t); R=lerp(3,9,ss(60,64,t))*math.exp(3.0*ss(63.5,68.8,t)**1.8)
        sh=9*v**3; x=W/2+sh*math.sin(t*41);y=H/2+sh*math.cos(t*37)
        glow(im,x,y,R*5,OR,.35*a);glow(im,x,y,R,(1,.62,.25),1.6*a,2.5*a)
        n=64;th=np.linspace(0,2*np.pi,n,False)
        for k in range(0,n):   # pull lines
            q=((t*.55+DS[k]*7)%1); r1=lerp(1150,60,q**.7);r0=r1+lerp(150,26,q)*(1+2*v)
            c,s_=math.cos(th[k]+DS[k]),math.sin(th[k]+DS[k])
            lines_ap=[(x+c*r0,y+s_*r0),(x+c*r1,y+s_*r1)]
            m=.16*a*math.sin(math.pi*q)*(.5+v)
            _seg(im,lines_ap,OR*m)
        im*=1-ss(68.1,68.4,t)
        return im,lambda o:text(o,'proton',W/2,H/2+R*3+54,'ital',44,(1,.8,.6),win(t,62.4,65.8,.5,.5))
    if t<81.2:   # outside: orbit? crash? no: squeeze and rebound
        cam=camera(13,.5+(t-68)*.035,.30); im=black(); 
        if t<73.6:
            dust(im,cam,t); proton(im,cam,1.,.12)
            a=win(t,69.0,73.4,.4,.5); 
            th=np.linspace(0,2*np.pi,200)
            b=win(t,70.2,73.4,.3,.6); X,Y,Z=proj(np.stack([3*np.cos(th),3*np.sin(th),0*th],1),cam); lines(im,np.stack([X,Y],1),(.5,.7,.9),.22*b,1,6)
            w=(t-70)*2.6
            if b>0: X,Y,Z=proj([[3*math.cos(w),3*math.sin(w),0]],cam);glow(im,X[0],Y[0],9,CY,1.3*b,1.5*b)
            c=win(t,69.0,70.6,.2,.3)
            if c>0:
                u=ss(69.0,70.3,t)**1.6; P=np.array([-6,0,3.])*(1-u); X,Y,Z=proj([P],cam);glow(im,X[0],Y[0],9,CY,1.3*c,1.5*c)
                X,Y,Z=proj(np.array([[-6,0,3.],P]),cam);_seg(im,[(X[0],Y[0]),(X[1],Y[1])],CY*.3*c)
            im*=ss(68.4,68.9,t)*(1-ss(73.1,73.6,t))
            def ov(o):
                if t>72.0: 
                    k=win(t,72.1,73.5,.15,.3); text(o,'neither',W/2,H-150,'ital',60,(1,1,1),k)
            return im,ov
        R=radius(t); im=cloud(cam,R=min(11.5,8*max(R,.6)),scale=1/R,dref=.06,gain=.32/R*min(1,1.6/R+.15),seed=int(t*24),phase=(.6*math.sin(t),))
        specks(im,cam,S1*R,np.ones(7000),HC,.30); proton(im,cam,.9,.12); im*=ss(73.6,74.2,t)*(1-ss(80.8,81.2,t))
        def ov(o):
            a=win(t,74.6,81.0,.6,.3); x0,y0,w,h=1330,950,450,300; l=o.copy(); r=np.linspace(.40,4.4,300); fx=lambda q:x0+q/4.4*w; fy=lambda q:y0-h*(np.asarray(E1(q))+.62)/1.35
            cv2.line(l,(x0,y0),(x0+w,y0),(.6,.7,.8),2,cv2.LINE_AA);cv2.line(l,(x0,y0),(x0,y0-h),(.6,.7,.8),2,cv2.LINE_AA)
            k=fy(r)>y0-h; cv2.polylines(l,[np.round(np.stack([fx(r[k]),fy(r[k])],1)*16).astype(np.int32)],False,(.45,.85,1.),4,cv2.LINE_AA,4); cv2.circle(l,(int(fx(R)),int(fy(R))),11,(1.,.9,.7),-1,cv2.LINE_AA)
            o[:]=o*(1-a)+l*a; text(o,'your energy',x0-6,y0-h-28,'ital',34,(.75,.95,1),a,'lm'); text(o,'your size',x0+w/2,y0+34,'ital',34,(.8,.87,.95),a)
            text(o,'Calculated for hydrogen. The light given off while settling is not shown.',W/2,90,'sans',27,(.62,.72,.82),win(t,75.4,80.8,.5,.4))
        return im,ov
    if t<87.6:   # first person, many viewpoints at once
        im=black(); n=int(1+ (_n-1)*ss(81.2,84.6,t)**3)
        P=VP[:n]*(1+.05*np.sin(t*1.3+np.arange(n))[:,None])*max(.02,ss(80.9,83.6,t))
        th=t*.10; dirs=-P  # direction of the proton seen from each place you are
        r=np.linalg.norm(dirs,axis=1)+1e-6; d=dirs/r[:,None]
        lon=np.arctan2(d[:,0],d[:,1])+th*2; lon=(lon+np.pi)%(2*np.pi)-np.pi; lat=np.arcsin(np.clip(d[:,2],-1,1))
        if n<4: lon=lon*0;lat=lat*0
        X=W/2+lon/np.pi*W*.56;Y=H/2-lat/(np.pi/2)*H*.60
        k=ss(81.2,82.5,t); X=lerp(W/2,X,k) if n<40 else X;Y=lerp(H/2,Y,k) if n<40 else Y
        rs=np.clip(30/r,8,72); wt=5.0/(n**.62+2)
        cl=(np.array([1.,.52,.16])[None]*wt*(.35+.65/np.maximum(r,.5))[:,None])
        splats(im,X.astype(np.float32),Y.astype(np.float32),rs.astype(np.float32),(cl*.5).astype(np.float32));splats(im,X.astype(np.float32),Y.astype(np.float32),(rs*.28).astype(np.float32),(cl*1.5).astype(np.float32))
        im+=np.array([.05,.02,.006],np.float32)*ss(82,85,t); fdust(im,t,.05,.1)
        im*=ss(81.2,81.6,t)*(1-ss(87.2,87.6,t))
        def ov(o):
            text(o,'the proton, seen from 1,400 places you could be found',W/2,H-110,'ital',42,(1,.88,.75),win(t,82.6,87.4,.6,.5))
        return im,ov
    e=ss(87.6,90.5,t); cam=camera(lerp(3.0,10.5,e),.2+(t-87)*.10,.30-.1*e)
    im=cloud(cam,R=6.2,gain=.30,seed=int(t*24),phase=(.75*math.sin(t*.7),)); specks(im,cam,S1,np.ones(7000),HC,.34); proton(im,cam,.9)
    im*=ss(87.6,88.2,t)*(1-ss(98.6,99.1,t))
    def ov(o):
        text(o,'Hydrogen, from the exact solution of the Schrödinger equation. Each speck: one place a measurement could find you.',W/2,90,'sans',27,(.62,.72,.82),win(t,89.2,98.4,.6,.5))
        rule(o,t,93.9,2,'Unasked, you are spread out.',4.8)
    return im,ov
def _seg(im,p,col):
    x0,y0=p[0];x1,y1=p[1]; n=int(max(abs(x1-x0),abs(y1-y0))/2.)+2
    if n>2500: return
    u=np.linspace(0,1,n,dtype=np.float32); c=np.asarray(col,np.float32)[None]*(np.sin(np.pi*u)[:,None]*.5)
    splats(im,(x0+(x1-x0)*u).astype(np.float32),(y0+(y1-y0)*u).astype(np.float32),np.full(n,1.6,np.float32),c.astype(np.float32))
