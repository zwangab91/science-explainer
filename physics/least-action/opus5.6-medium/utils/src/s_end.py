from s_mid import *
import zlib
# ================= mirror
_m=load(pp('plates/mirror.exr'))['RGBA']; _mg=np.exp(-((np.mgrid[0:1188,0:2112][1]-460)**2+(np.mgrid[0:1188,0:2112][0]-310)**2)/(2*420.**2))
MIR=_m[...,:3]*1.5+(1-_m[...,3:])*(np.array([.006,.009,.018],f32)+_mg[...,None]*np.array([.05,.028,.012],f32)); MIR=MIR.astype(f32)
MC=Cam((0,-4.6,1.55),(0,0,.52)); MC.k=594/math.tan(math.radians(12.25))
class MV:
    def __init__(s,z,cx,cy): s.z,s.cx,s.cy=z,cx,cy
    def P(s,x,h=0.,d=0.):
        x,h,d=np.broadcast_arrays(np.asarray(x,float),h,d); q=MC.proj(np.stack([x,d,h],-1)); return (q[...,0]-s.cx)*s.z+960,(q[...,1]-s.cy)*s.z+540
A_,B_=phys.A,phys.B
EN=30; EX=np.linspace(.70,1.30,EN); MN=17; MX=np.linspace(-.25,.25,MN)
PR=phys.mph(1.0)
def eang(x): return np.pi/2-(phys.mph(x)-PR)
KEEP=np.cos(phys.mph(EX)-PR)>0
def mir(t):
    e1,e2,e3,e4,e5=[t0('e%d'%i) for i in range(1,6)]; tx=[]
    zi=float(ss(e2+4.4,e2+5.8,t)*(1-ss(e4-.6,e4+.7,t))); cx,cy=[float(v) for v in MC.proj([.98,0,.10])[:2]]
    v=MV(1+1.35*zi,lerp(960,cx-60,zi),lerp(540,cy-40,zi)); M=np.array([[v.z,0,960-(v.cx+96)*v.z],[0,v.z,540-(v.cy+54)*v.z]],f32); img=cv2.warpAffine(MIR,M,(W,Hh),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    lamp=v.P(A_[0],A_[1]); eye=v.P(B_[0],B_[1]); lx,ly,ex,ey=[float(q) for q in(*lamp,*eye)]; glow(img,lx,ly,60*v.z,*(AM*.10),1.5)
    def ray(x,cl,a,w=2.):
        X,Y=v.P([A_[0],x,B_[0]],[A_[1],0,B_[1]]); glowline(img,np.stack([X,Y],1),cl,a,w,False)
    a=win(e1+.0,e2+1.2,t,.8)
    if a>0:
        for i,x in enumerate(np.linspace(-1.25,1.25,46)): ray(x,IC,.34*a*float(ss(e1+.2+i*.03,e1+.7+i*.03,t)),1.5)
    mid=float(ss(e2+1.0,e2+1.8,t)); 
    if mid>0:
        for x in MX: ray(x,AM,.22*mid*(1-.8*zi)*np.exp(-(phys.mph(x)/2)**2),1.6)
        ray(0,AM,1.*mid*(1-.8*zi),3.2)
    # scraped strips
    sc=ss(e3+.5,e3+2.6,t)
    xs=np.linspace(.70,1.30,601); bad=np.cos(phys.mph(xs)-PR)<=0; ed=np.nonzero(np.diff(bad.astype(int)))[0]; ed=np.concatenate([[0] if bad[0] else [],ed,[600] if bad[-1] else []]).astype(int)
    if sc>0:
        o=Ov()
        for i in range(0,len(ed)-1,2):
            a0,a1=xs[ed[i]],xs[ed[i+1]]; u=float(np.clip(sc*1.0*len(ed)/2-i/2,0,1)); 
            if u>0: X,Y=v.P([a0,a1,a1,a0],0.,[-.18,-.18,-.18+.36*u,-.18+.36*u]); o.c.drawPath(path(list(zip(X,Y)),True),pt((.105,.095,.09)))
        o.comp(img)
    # end arrows
    en=float(ss(e2+4.0,e2+4.9,t)); on=float(ss(e4+.7,e4+1.7,t))
    if en>0:
        k=np.where(KEEP,1.,1-.96*ss(e3+.5,e3+2.4,t)); X,Y=v.P(EX,.012); spin=float(1-ss(e2+4.2,e2+5.8,t)); L=17*v.z
        ok=np.cos(phys.mph(EX)-PR)>0; col=np.where((ok&(t>e3+.4))[:,None],AM,IC*.9)
        for i in range(0,EN): ray(EX[i],col[i],(.10+.22*on*(KEEP[i]))*en*k[i],1.3)
        arrows(img,X,Y,eang(EX)+spin*9,L,col,1.25*en*k,2.4)
        # their sum
        ca=win(e2+5.6,e4-.35,t,.6)
        if ca>0:
            LL=37.; wgt=np.where(KEEP,1.,1-ss(e3+2.5,e3+4.2,t)); d=np.stack([np.cos(eang(EX)),np.sin(eang(EX))],1)*wgt[:,None]*LL; p=np.vstack([[0,0],np.cumsum(d,0)]); 
            C=np.array([300.,lerp(330,330,0)]); q0=p-(p.min(0)+p.max(0))/2; o=Ov(); o.c.drawRoundRect(skia.Rect.MakeXYWH(60,40,480,560),22,22,pt((.012,.015,.03),.80)); o.comp(img,ca); arrows(img,C[0]+q0[:-1,0],C[1]-q0[:-1,1],eang(EX),np.maximum(LL*wgt,.5),col,1.2*ca*wgt,2.4)
            tot=p[-1]; arrows(img,C[0]+q0[0,0],C[1]-q0[0,1],math.atan2(tot[1],tot[0]),float(np.hypot(*tot)),AM if t>e3+2.6 else WH,1.6*ca,5.); tx.append(('added up, tip to tail',300,82,32,ca,'Light',(.78,.85,.95),'mm'))
    # in the published cut this label leaves at 160.0 s (frame 3840) with a hard cut, so it does here too
    if t<160.0: tx.append(('wavelength greatly enlarged',960,1035,30,zi*en,'Light',(.80,.86,.95),'mm'))
    # eye icon
    o=Ov(); c=o.c; s=v.z**.4; c.translate(ex+34*s,ey); c.scale(-s,s); q=skia.Path(); q.moveTo(-40,0); q.quadTo(0,-38,40,0); q.quadTo(0,38,-40,0); q.close(); c.drawPath(q,pt((.03,.04,.07),.9)); c.drawPath(q,pt((.92,.95,1),1,3.2)); c.drawCircle(9,0,14.5,pt((.35,.62,.95))); c.drawCircle(12,0,7,pt((.01,.01,.02))); c.drawCircle(15,-5,2.6,pt((1,1,1))); o.comp(img)
    # what the eye sees
    a=float(ss(e2+.7,e2+1.4,t))*(1-zi)
    if a>0:
        x0,y0,w_,h_=560,118,800,74; o=Ov(); c=o.c; c.drawRoundRect(skia.Rect.MakeXYWH(x0-12,y0-12,w_+24,h_+24),16,16,pt((.012,.015,.03),.85)); c.drawRect(skia.Rect.MakeXYWH(x0,y0,w_,h_),pt((.17,.20,.28))); fx=lambda x:x0+(x+1.3)/2.6*w_
        if sc>0: [c.drawRect(skia.Rect.MakeXYWH(float(fx(xs[ed[i]])),y0,float((xs[ed[i+1]]-xs[ed[i]])/2.6*w_),h_),pt((.02,.02,.025))) for i in range(0,len(ed)-1,2)]
        o.comp(img,a); glow(img,float(fx(0)),y0+h_/2,13,*(AM*2.6*a*mid),1.5)
        if on>0:
            for i in range(EN):
                if KEEP[i]: glow(img,float(fx(EX[i])),y0+h_/2,7,*(AM*.42*a*on),1.35)
        tx.append(('what the eye sees',960,y0+h_+40,32,a,'Light',(.82,.88,.96),'mm'))
    if on>0:
        for x in EX[KEEP]: ray(x,AM,.30*on,1.6)
    return img,tx
# ================= CD : grating equation per pixel
_l=np.linspace(390,690,40); _s=spec(_l); _s=_s/(_s.max(1,keepdims=True)+.05)*np.clip(np.minimum((_l-385)/45,(700-_l)/50),0,1)[:,None]; _sp=(_s*.85+.06*_s.max(1,keepdims=True)).astype(np.float64)
@njit(parallel=True,fastmath=True)
def cd_px(out,cam,ex,ey,nz,Ls,lam,sp,d,R0,R1):
    H_,W_=out.shape[0],out.shape[1]; p=cam[0:3];f=cam[3:6];r=cam[6:9];u=cam[9:12];k=cam[12]
    for j in prange(H_):
        for i in range(W_):
            a=(i+.5-W_/2)/k; b=-(j+.5-H_/2)/k; vx=f[0]+a*r[0]+b*u[0]; vy=f[1]+a*r[1]+b*u[1]; vz=f[2]+a*r[2]+b*u[2]; q=1/math.sqrt(vx*vx+vy*vy+vz*vz); vx*=q;vy*=q;vz*=q
            dn=vx*nz[0]+vy*nz[1]+vz*nz[2]; t=-(p[0]*nz[0]+p[1]*nz[1]+p[2]*nz[2])/dn
            if t<=0: continue
            x=p[0]+vx*t;y=p[1]+vy*t;z=p[2]+vz*t; U=x*ex[0]+y*ex[1]+z*ex[2]; V=x*ey[0]+y*ey[1]+z*ey[2]; rr=math.sqrt(U*U+V*V); px=t/k/abs(dn)
            if rr>1.0+px or rr<.125: continue
            cov=min(1.0,max(0.0,(1.0-rr)/px+.5))*min(1.0,max(0.0,(rr-.125)/px+.0)); hub=rr<R0 or rr>R1
            gx=(U*ex[0]+V*ey[0])/rr;gy=(U*ex[1]+V*ey[1])/rr;gz=(U*ex[2]+V*ey[2])/rr; tx=(-V*ex[0]+U*ey[0])/rr;ty=(-V*ex[1]+U*ey[1])/rr;tz=(-V*ex[2]+U*ey[2])/rr
            cr=cg=cb=0.0
            for s in range(Ls.shape[0]):
                lx=Ls[s,0]-x;ly=Ls[s,1]-y;lz=Ls[s,2]-z; q=1/math.sqrt(lx*lx+ly*ly+lz*lz); lx*=q;ly*=q;lz*=q
                hx=lx-vx;hy=ly-vy;hz=lz-vz; ht=hx*tx+hy*ty+hz*tz; hr=hx*gx+hy*gy+hz*gz; w=Ls[s,3]
                if hub: 
                    e=math.exp(-(ht*ht+hr*hr)/.02)*.5+.012; cr+=w*e;cg+=w*e;cb+=w*e*1.1; continue
                tw=math.exp(-(ht/.075)**2)+.045*math.exp(-(ht/.40)**2)
                e=math.exp(-(hr/.035)**2)*tw*2.0; cr+=w*e;cg+=w*e;cb+=w*e
                pd=d*abs(hr)
                for m in range(1,4):
                    l=pd/m
                    if l<395 or l>685: continue
                    g=(l-lam[0])/(lam[1]-lam[0]); n=int(g); g-=n; a_=(1.0 if m==1 else .5)*tw*.62*w
                    cr+=a_*(sp[n,0]*(1-g)+sp[n+1,0]*g);cg+=a_*(sp[n,1]*(1-g)+sp[n+1,1]*g);cb+=a_*(sp[n,2]*(1-g)+sp[n+1,2]*g)
            base=.012 if not hub else .02
            out[j,i,0]=out[j,i,0]*(1-cov)+(cr+base)*cov;out[j,i,1]=out[j,i,1]*(1-cov)+(cg+base)*cov;out[j,i,2]=out[j,i,2]*(1-cov)+(cb+base*1.3)*cov
def cd(t):
    e5=t0('e5'); u=(t-e5)/(t0('e6')-e5); img=np.zeros((Hh,W,3),f32)+np.array([.004,.006,.012],f32); th=.62+.34*math.sin(u*3.6-1.2); ph=.5*math.cos(u*3.0)
    n=np.array([math.sin(ph)*math.sin(th),-math.cos(ph)*math.sin(th),math.cos(th)]); ex=np.cross([0,1,0],n); ex/=np.linalg.norm(ex); ey=np.cross(n,ex)
    cm=Cam((.0,-3.9,2.3),(0.62-.62*float(ss(0,.1,u)*0+1)*1.,0,0),34); cm=Cam((-.25,-3.9+.35*u,2.3-.2*u),(.45,0,0),33)
    Ls=np.array([[-2.5,-2.,5.,1.15],[3.4,1.6,4.2,.8],[.4,3.5,3.0,.7]]); cd_px(img,cm.arr(),ex,ey,n,Ls,_l,_sp,1600.,.40,.975)
    a=float(ss(e5+2.5,e5+3.3,t)); b=float(ss(e5+5.2,e5+6.0,t)); tx=[('tracks 1.6 thousandths',1500,800,36,a,'Light',(.93,.95,1),'mm'),('of a millimeter apart',1500,846,36,a,'Light',(.93,.95,1),'mm')]
    if a>0:
        X0_,Y0_,R=1500.,480.,225.; p=cm.proj(np.array([ex*.70*.94+ey*.70*.34]))[0]; px,py=float(p[0]),float(p[1])
        o=Ov(); c=o.c; an=math.atan2(Y0_-py,X0_-px)
        for s_ in(-1,1): c.drawLine(px+14*math.cos(an+s_*1.57),py+14*math.sin(an+s_*1.57),X0_+R*math.cos(an+s_*1.7),Y0_+R*math.sin(an+s_*1.7),pt((.75,.85,1),.45,2))
        c.drawCircle(px,py,14,pt((.85,.92,1),.9,2.5)); c.save(); cp=skia.Path(); cp.addCircle(X0_,Y0_,R); c.clipPath(cp,skia.ClipOp.kIntersect,True); c.drawCircle(X0_,Y0_,R,pt((.015,.018,.03))); yb=Y0_+95
        for i in range(-8,9): x=X0_+i*46; c.drawPath(path([(x-15,yb),(x+15,yb),(x+15-34,yb+150),(x-15-34,yb+150)],True),pt((.50,.56,.68)))
        c.restore(); c.drawCircle(X0_,Y0_,R,pt((.85,.92,1),.9,3)); o.comp(img,a)
        yb+=20; poly(img,[[X0_,Y0_-R+8],[X0_,yb]],3.,WH*.9*a)
        for lam,cl in((450.,(.20,.32,1.6)),(530.,(.15,1.1,.25)),(650.,(1.5,.16,.08))):     # first order at normal incidence: sin(angle)=wavelength/spacing
            q=math.asin(lam/1600.); L=min(300,(yb-(Y0_-R))/math.cos(q)); 
            for s_ in(-1,1):
                x1,y1=X0_+s_*L*math.sin(q),yb-L*math.cos(q); k=np.linspace(0,1,50); P=np.stack([X0_+(x1-X0_)*k,yb+(y1-yb)*k],1); P=P[np.hypot(P[:,0]-X0_,P[:,1]-Y0_)<R-3]; glowline(img,cutpoly(P,b),np.array(cl),1.1*a*(b>0),3.)
    return img,tx
# ================= one at a time
_r=np.random.default_rng(77); ND=5200
def _hits(per,vis,env):
    X=[];Y=[]
    while len(X)<ND:
        x=_r.uniform(-1,1,8000); p=(1+vis*np.cos(2*np.pi*x/per))/(1+vis)*np.exp(-(x/env)**2); k=_r.random(8000)<p; X+=list(x[k]); Y+=list(_r.uniform(-1,1,k.sum()))
    return np.array(X[:ND]),np.array(Y[:ND])
HT=[_hits(.27,.97,.62),_hits(.21,.95,.70),_hits(.33,.62,1.6)]
def dots(t):
    s=t0('e6'); img=np.zeros((Hh,W,3),f32)+np.array([.005,.007,.014],f32); tx=[]; st=(s+.2,s+2.75,s+4.35); D=(3.6,3.0,3.2); nm=(('light',),('electrons',),('molecules of','2,000 atoms')); cl=(AM,IC*1.1,np.array([.45,1.,.62],f32)); bx=(330,960,1590)
    for k in range(3):
        a=float(ss(st[k]-.4,st[k]+.2,t)); 
        if a<=0: continue
        hw,hh=270,300; cx,cy=bx[k],470; o=Ov(); o.c.drawRoundRect(skia.Rect.MakeXYWH(cx-hw-14,cy-hh-14,2*hw+28,2*hh+28),14,14,pt((.035,.045,.075))); o.comp(img,a)
        u=np.clip((t-st[k])/D[k],0,1); n=ND*u**3.2+ (t>st[k])*min(40,(t-st[k])*14); m=int(min(ND,n)); X,Y=HT[k]
        if m>0:
            age=(n-np.arange(m)); br=.55+2.2*np.exp(-age/ (3+.02*m)); P=np.stack([cx+X[:m]*hw,cy+Y[:m]*hh,np.full(m,2.0)],1); pts(img,P,np.clip(cl[k][None]*br[:,None]*a,0,6).astype(np.float64))
        for j,q in enumerate(nm[k]): tx.append((q,cx,cy+hh+64+j*50,42,a,'Light',(.95,.96,1),'mm'))
    tx.append(('simulated hits, one particle at a time',960,1035,30,float(ss(s+.6,s+1.2,t))*.8,'Light',(.70,.76,.86),'mm'))
    return img,tx
# ================= thread : zoom on the ball's path
AF=3.28e-17
LGM=math.log10(540/PS/(2*AF))
def thread(t):
    f1,f2,f3=[t0(k) for k in('f1','f2','f3')]; tx=[]; zz=float(ss(f1+1.0,f1+5.6,t)*(1-ss(f2+2.3,f2+4.2,t))); lg=lerp(0.,math.log10(540/PS/(2*AF)),zz)   # log10 of zoom
    a0=float(1-ss(.0,1.0,lg)); img=np.zeros((Hh,W,3),f32)+np.array([.004,.006,.014],f32)
    pass_=t>f2+2.5
    if a0>0:
        b=MEAD*.55; folks(b,t,9 if pass_ else 9,-.1 if not pass_ else t-(f2+4.9)); grass(b,t); z=10**lg; ax,ay=960,float(HY(phys.HB)); M=np.array([[z,0,960-ax*z],[0,z,lerp(ay,540,min(1,lg))-ay*z]],f32); 
        glowline(b,bpath(1),AM,1.0,3.6)
        if not pass_:
            q=(t-f1+.3)%1.7
            if q<1.2: ballat(b,1.,q)
        else:
            q=t-(f2+3.7)
            if 0<=q<=1.2: ballat(b,1.,q)
            elif q>1.2: ballat(b,1.,1.2)
        img=img*(1-a0)+(cv2.warpAffine(b,M,(W,Hh),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) if z>1.0005 else b)*a0
    if lg>.5:
        aa=float(ss(.5,1.4,lg)); half=540.; wid=540/PS*10**(-lg)      # metres across half the screen height, same scale as the arc (PS px per metre)
        fl=lg-math.floor(lg); dec=[(1.,1.),]
        near=float(ss(14.2,16.4,lg)); 
        for lev in(0,1):                      # lines spaced at decades, fading in
            sp_=60*10**(fl-lev) if lev else 60*10**fl
            if sp_>700: continue
            w=(fl if lev else 1.)
            for i in range(-int(560/sp_)-1,int(560/sp_)+2):
                if lev and i%10==0: continue
                y=540+i*sp_; 
                if not -10<y<1090 or i==0: continue
                dd=i*sp_/540*wid; tr=(dd/AF)**2*.5; g=math.exp(-(tr*2/1.1)**2)*near; cc=IC*(1-g)+AM*g; al=aa*(.30*w)*(1 if sp_>9 else sp_/9)*(1-.0*near)
                poly(img,[[-5,y],[W+5,y]],1.6,cc*al*(1+1.6*g))
                if sp_>28 and w>.25 and not (lg>LGM-.35 and abs(abs(i*sp_)-AF/wid*540)<34):
                    xs=np.arange(150,1900,150.); ph=np.pi/2-(tr*2*np.pi if near>.0 and tr<60 else zlib.crc32(f'{i*10.**-(math.floor(lg)+lev):.4e}'.encode())%628/100.)+(1-near)*t*(9+3*math.sin(i*7.))*(1 if near<.98 else 0)
                    arrows(img,xs,np.full(len(xs),y+13),np.full(len(xs),ph),28,cc,1.15*aa*w*(1+.4*g),2.4)
        glowline(img,[[-5,540],[W+5,540]],AM,1.1*aa,4.0+0*lg); xs=np.arange(150,1900,150.); arrows(img,xs,np.full(len(xs),554),np.pi/2,34,AM,1.5*aa,3.)
        # scale bar
        ppm=540/wid; e_=math.floor(math.log10(480/ppm)); bl=10.**e_*ppm      # bar drawn at the true length of the printed power of ten, 48 to 480 px
        o=Ov(); o.c.drawRoundRect(skia.Rect.MakeXYWH(60,820,700,190),18,18,pt((.012,.015,.03),.92)); o.comp(img,aa); poly(img,[[100,960],[100+bl,960]],3,WH*aa); [poly(img,[[x,948],[x,972]],3,WH*aa) for x in(100,100+bl)]
        nm={0:'a long stride',-1:'a hand',-2:'a fingernail',-3:'a grain of sand',-4:'a hair',-5:'a blood cell',-6:'a bacterium',-7:'a virus',-8:'a cell membrane',-9:'a sugar molecule',-10:'an atom',-14:'an atomic nucleus',-15:'a proton'}.get(e_,'far smaller than a proton' if e_<-15 else 'far smaller than an atom')
        if near>.9:
            q_=float(ss(LGM-.35,LGM-.04,lg))*aa; rv=AF/wid*540      # on-screen distance at which the arrow is reversed
            for s_ in(-1,1): poly(img,[[-5,540+s_*rv],[W+5,540+s_*rv]],3.,WH*.8*q_); arrows(img,xs,np.full(len(xs),540+s_*rv-12),-np.pi/2,34,WH,1.3*q_,3.)
            o=Ov(); o.c.drawRoundRect(skia.Rect.MakeXYWH(890,540-270-92,700,64),14,14,pt((.012,.015,.03),.92)); o.comp(img,q_); tx.append(('this far away, the arrow is reversed',1240,540-270-60,38,q_,'Light',(1,1,1),'mm'))
        tx+=[(nm,100,872,44,aa,'Light',(1,1,1),'lm'),('10',610,874,40,aa,'Light',(.8,.86,.95),'lm'),(f'{e_}'.replace('-','\u2212'),656,856,28,aa,'Light',(.8,.86,.95),'lm'),('m',706,874,40,aa,'Light',(.8,.86,.95),'lm')]
    return img,tx
# ================= level ground: valley -> saddle
def surf(t):
    f3=t0('f3'); img=np.zeros((Hh,W,3),f32)+np.array([.004,.006,.014],f32); m=float(ss(f3+3.0,f3+4.6,t)*(1-ss(f3+6.6,f3+7.9,t))); az=.55+.10*(t-f3); cm=Cam((5.2*math.sin(az),-5.2*math.cos(az),3.0),(0,0,.42),36); g=np.linspace(-1.35,1.35,28); q=np.linspace(-1.35,1.35,90)
    hf=lambda x,y:.55*x*x+.55*y*y*(1-2*m)+.35*m
    for ax in(0,1):
        for c_ in g:
            x,y=(q,np.full(90,c_)) if ax==0 else (np.full(90,c_),q); P=cm.proj(np.stack([x,y,hf(x,y)],1)); r=np.hypot(x,y); w=np.exp(-(r/.42)**2)[:,None]; fd=np.clip(1.5-r/1.25,0.12,1)[:,None]*np.clip(9.2-P[:,2:3],.35,1.4)*.55
            poly(img,P[:,:2],1.7,(IC*.75*(1-w)+AM*1.9*w)*fd)
    z0=.35*m; q=np.linspace(-.46,.46,2); S=[cm.proj([a,b,z0+.012])[:2] for a,b in((-.46,-.46),(.46,-.46),(.46,.46),(-.46,.46))]; o=Ov(); o.c.drawPath(path(S,True),pt((1,.72,.32),.16)); o.c.drawPath(path(S,True),pt((1,.80,.45),.9,2.4)); o.comp(img); p=cm.proj([0,0,z0+.012]); glow(img,float(p[0]),float(p[1]),11,*(AM*2.6),1.3)
    tx=[('level, so the neighbors agree',960,1005,40,win(f3+3.4,f3+6.6,t,.6),'Light',(1,.86,.62),'mm'),('the bottom of a valley',960,1005,40,float(ss(f3+7.3,f3+7.9,t)),'Light',(1,.86,.62),'mm')]
    return img,tx
# ================= the same rule everywhere
_st=np.random.default_rng(8); STR=[(_st.uniform(0,W),_st.uniform(0,Hh),_st.pareto(1.5)*.12+.06) for _ in range(500)]
_orb=None
def montage(t):
    f4=t0('f4'); img=np.zeros((Hh,W,3),f32)+np.array([.004,.006,.014],f32); tx=[]; s=t-f4
    pts(img,np.array([(x,y,1.1) for x,y,_ in STR]),np.array([(m*.8,m*.9,m*1.1) for _,_,m in STR]).clip(0,1.5)); cxs=(285,735,1185,1635); cy=470; nm=('planets','light','electrons','gravity'); ta=(0.,.55,1.0,1.75); R=195
    for k in range(4):
        a=float(ss(ta[k],ta[k]+.6,s)); 
        if a<=0: continue
        cx=cxs[k]; th=np.linspace(0,2*np.pi,160); poly(img,np.stack([cx+R*np.cos(th),cy+R*np.sin(th)],1),1.6,IC*.35*a); tx.append((nm[k],cx,cy+R+62,42,a,'Light',(.95,.96,1),'mm'))
        if k==0:   # Kepler ellipse, solved from Kepler's equation
            e,A=.55,125.; E_=np.linspace(0,2*np.pi,160); f=lambda E:(cx+20+A*(np.cos(E)-e)+A*e*.55,cy+A*math.sqrt(1-e*e)*np.sin(E)); poly(img,np.stack(f(E_),1),2.2,AM*.8*a); M_=t*2.1; E=M_
            for _ in range(8): E=E-(E-e*math.sin(E)-M_)/(1-e*math.cos(E))
            glow(img,float(cx+20+A*e*.55),cy,15,*(AM*2.4*a),1.35); x,y=f(E); glow(img,float(x),float(y),7,*(IC*2.4*a),1.3)
        if k==1:
            xs=phys.X0; sc=100.; P=np.array([[cx+(q[0]+.05)*sc,cy-q[1]*sc] for q in(phys.F,[xs,0],phys.E)]); y=cy; h=R*.995; poly(img,[[cx-h,y],[cx+h,y]],1.8,np.array([.25,.8,.8])*a)
            glowline(img,cutpoly(dense(P),float(ss(ta[k]+.2,ta[k]+1.3,s))),AM,1.1*a,3.)
        if k==2:   # hydrogen 2p density, sampled
            r=np.random.default_rng(5); n=2600; X=r.gamma(5,1.,n)*16.5; c_=np.cbrt(r.uniform(-1,1,n)); f_=r.uniform(0,6.283,n); z=X*c_; x=X*np.sqrt(1-c_*c_)*np.cos(f_+t*.8); k_=np.hypot(x,z)<R-6; tw=.6+.4*np.sin(t*5+np.arange(n)); pts(img,np.stack([cx+x,cy-z,np.full(n,1.5)],1)[k_],(np.array([[.45,.75,1.15]])*(tw*.55*a)[:,None])[k_]); glow(img,cx,cy,5,*(AM*1.8*a),1.4)
        if k==3:   # light bending past a mass: null geodesics u''+u=1.5 rs u^2
            rs=26.; o=Ov(); 
            for b in(-150,-115,-88,88,115,150):
                x,y=-190.,float(b); vx,vy=1.,0.; Q=[(x,y)]; L2=(x*vy-y*vx)**2
                for _ in range(400):
                    r2=x*x+y*y; g=-1.5*rs*L2/r2**2.5; vx+=g*x; vy+=g*y; x+=vx; y+=vy; Q.append((x,y))
                    if x*x+y*y>R*R and x>0: break
                Q=np.array(Q); Q=Q[np.hypot(*Q.T)<R]; poly(img,np.stack([cx+Q[:,0],cy+Q[:,1]],1),2.,AM*.8*a)
            o.c.drawCircle(cx,cy,34,pt((0,0,0))); o.comp(img,a); th=np.linspace(0,6.3,80); poly(img,np.stack([cx+35*np.cos(th),cy+35*np.sin(th)],1),2.,WH*.7*a)
    a=float(ss(3.0,3.8,s)); tx.append(('one rule',960,880,56,a,'Light',(1,.86,.62),'mm',4))
    return img,tx
