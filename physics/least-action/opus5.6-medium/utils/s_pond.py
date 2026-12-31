from lib import *
PM=337.; CX,CY=960.,500.; PW,PH=2112,1188
F,E,X0=phys.F,phys.E,phys.X0
def build():
    p='/tmp/la/plates/pond.npz'
    if os.path.exists(p): z=np.load(p); return z['a'],z['b']
    c=load('/tmp/la/plates/pond.exr'); C=[v for k,v in c.items() if 'ombined' in k][0]; D=[v for k,v in c.items() if 'epth' in k][0]
    if D.ndim==3: D=D[...,0]
    C=cv2.resize(C,(PW,PH),interpolation=cv2.INTER_AREA); D=cv2.resize(D,(PW,PH),interpolation=cv2.INTER_NEAREST); D=np.minimum(D,400)
    hy=54+CY; a=C[...,3:]; rgb=C[...,:3]; sk=sky_dusk(PW,PH,hy)
    mist=(1-np.exp(-np.clip(D-14,0,None)/60))[...,None]; ab=rgb*np.array([.75,.62,.62])*(1-mist)+mist*np.array([.105,.075,.085])*a
    ab=np.minimum(ab,.16)+sk*(1-a)
    yy=(np.arange(PH)-hy)/PM; dep=np.clip(yy,0,None)[:,None]*np.ones((1,PW)); xx=((np.arange(PW)-PW/2)/PM)[None]
    fogc=(np.array([.010,.105,.135])*np.exp(-dep*.55)[...,None]+np.array([.05,.16,.15])*np.exp(-dep*3.2)[...,None])*(.55+.55*np.exp(-((xx-.1)/1.9)**2))[...,None]
    zz=np.clip(D-8.3,0,None); T=np.exp(-zz[...,None]*np.array([.42,.20,.17])); att=np.exp(-dep[...,None]*np.array([.55,.16,.12]))
    be=rgb*np.array([.85,1.05,1.0])*1.25*T*att*a+fogc*(1-T*a)
    np.savez(p,a=ab.astype(f32),b=be.astype(f32)); return ab.astype(f32),be.astype(f32)
AB,BE=build()
_f=load('/tmp/la/plates/fish.exr')['RGBA']; FS=1200/PM   # sprite px per frame px at zoom 1
FE=(648+(.085-.51)*1200,360-.028*1200)
WN=noise_tex(1024,2.0,21,64)
class View:
    def __init__(s,z=1.,cx=960.,cy=540.): s.z,s.cx,s.cy=z,cx,cy
    def raw(s,x,y): return ((np.asarray(x,float)-s.cx)*s.z+960,(np.asarray(y,float)-s.cy)*s.z+540)
    def P(s,x,y): return s.raw(CX+PM*np.asarray(x,float),CY-PM*np.asarray(y,float))
    def L(s,P): P=np.asarray(P,float); a,b=s.P(P[:,0],P[:,1]); return np.stack([a,b],1)
_X=np.arange(W,dtype=f32); _Y=np.arange(Hh,dtype=f32)[:,None]
def plate(t,v,dim=1.):
    M=np.array([[v.z,0,960-(v.cx+96)*v.z],[0,v.z,540-(v.cy+54)*v.z]],f32)
    a=cv2.warpAffine(AB,M,(W,Hh),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); b=cv2.warpAffine(BE,M,(W,Hh),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    wy=v.raw(0,CY)[1]; xw=(_X-960)/v.z+v.cx
    sf=wy+v.z*(1.8*np.sin(xw*.021+t*1.3)+1.1*np.sin(xw*.047-t*1.9)+.6*np.sin(xw*.11+t*2.7))
    # shafts
    q=np.arange(0,W,8); d=(np.arange(0,Hh,8)[:,None]-wy)/PM/v.z; ang=((q[None]-960)/v.z/PM)/(d*0+1.0+np.clip(d,0,None)*.28)
    n1=np.interp((ang*60+t*4)%1024,np.arange(1024),WN[5]); n2=np.interp((ang*140-t*7+300)%1024,np.arange(1024),WN[30])
    sh=np.clip(.35+.55*n1+.35*n2,0,2)*np.exp(-np.clip(d,0,None)*.75)*(d>0); sh=cv2.resize(sh.astype(f32),(W,Hh))[...,None]
    b=b*(1+.55*sh)+sh*np.array([.012,.055,.06],f32)
    m=np.clip(_Y-sf[None]+.5,0,1)[...,None]; o=a*(1-m)+b*m
    ln=np.exp(-((_Y-sf[None])/(1.6*v.z))**2)[...,None]; g=(.55+.45*np.sin(xw*.03+t*.9)*np.sin(xw*.013-t*.6))[None,:,None]
    o+=ln*g*np.array([.42,.34,.30],f32)+np.exp(-np.abs(_Y-sf[None]-3)/9)[...,None]*m*np.array([.02,.07,.075],f32)
    return o*dim
FADE=[1.]
def fish(img,t,v,dim=1.):
    ex,ey=v.P(*E); k=FS/v.z; x0,x1=int(ex-60*v.z),int(ex+300*v.z); y0,y1=int(ey-120*v.z),int(ey+110*v.z); x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(Hh,y1)
    if x1<=x0 or y1<=y0: return
    X,Y=np.meshgrid(np.arange(x0,x1,dtype=f32),np.arange(y0,y1,dtype=f32)); dx=(X-ex)*k; dy=(Y-ey)*k; s=np.clip(dx/1150,0,1)
    dx2=dx/(1-.10*s*(1+np.sin(5*s-t*3.4))/1.); dy2=dy+16*s*s*np.sin(4*s-t*3.4)+dx*.10
    sp=cv2.remap(_f,(FE[0]+dx2).astype(f32),(FE[1]+dy2).astype(f32),cv2.INTER_AREA,borderValue=(0,0,0,0)); sp=cv2.GaussianBlur(sp,(0,0),.6)*FADE[0]
    r=img[y0:y1,x0:x1]; r*=1-sp[...,3:]; r+=(sp[...,:3]*np.array([.62,.85,.80],f32)*1.15+sp[...,3:]*np.array([.004,.022,.027],f32))*dim
def fly(img,t,v,b,dim=1.):
    x,y=v.P(*F); x=float(x);y=float(y); o=Ov(); c=o.c; c.translate(x,y); c.scale(v.z*.9,v.z*.9); c.rotate(-18)
    f=math.sin(t*70)*.5+.5
    for s in(-1,1): c.save(); c.rotate(-60+f*24+s*10); c.drawOval(skia.Rect.MakeXYWH(-5,-34,12,34),pt((.75,.82,.95),.20)); c.restore()
    c.drawOval(skia.Rect.MakeXYWH(-26,-7,26,12),pt((.05,.035,.03))); c.drawCircle(-27,-2,5.5,pt((.10,.04,.02))); c.drawOval(skia.Rect.MakeXYWH(-6,-5.5,19,11),pt((1,.86,.45) if b>.25 else (.35,.28,.15)))
    o.comp(img,1.,np.float32(.4+.6*dim)); glow(img,x+4,y,7*v.z,*(np.array([1.,.72,.22])*(.10+1.9*b)),1.3); glow(img,x+4,y,46*v.z,*(np.array([1.,.58,.16])*.16*b),1.6)
def blink(t,ts,d=.9): return max([0.]+[float(ss(q-.12,q+.1,t)*(1-ss(q+.25,q+d,t))) for q in ts])
def route(x): return np.array([F,[x,0],E])
def along(x,s):  # point after optical length s
    a=np.hypot(x-F[0],F[1]); b=np.hypot(E[0]-x,E[1])
    if s<=a: return F+(np.array([x,0])-F)*s/a
    return np.array([x,0])+(E-np.array([x,0]))*min(1,(s-a)/phys.n/b)
_r=np.random.default_rng(12); WILD=[]
for i in range(70):
    u=np.linspace(0,1,90)[:,None]; p=F*(1-u)+E*u; q=np.arange(1,7)[:,None]; p=p+np.stack([(_r.normal(0,.5,6)[:,None]/q.ravel()[:,None]*np.sin(np.pi*q*u.T)).sum(0),(_r.normal(0,.5,6)[:,None]/q.ravel()[:,None]*np.sin(np.pi*q*u.T)).sum(0)],1); p[:,1]=np.where(p[:,1]>.9,.9+.5*np.tanh((p[:,1]-.9)/.5),np.where(p[:,1]<-1.15,-1.15-.42*np.tanh((-1.15-p[:,1])/.42),p[:,1])); WILD.append(p)
# ---- arrows
NA=51; AX=np.linspace(X0-1.5,X0+1.5,NA); LAM=.24; T0=phys.T(X0); TA=phys.T(AX); PHA=2*np.pi*(TA-T0)/LAM
AE=np.pi/2-PHA                      # final direction (clockwise spin)
AG=np.exp(-(PHA/1.75)**2)           # agreement weight for colour
ACOL=AG[:,None]*AM+(1-AG[:,None])*IC*.85
A_START=np.pi/2+2*np.pi*T0/LAM
def chain(L): # tail positions tip to tail, y up, unit L
    d=np.stack([np.cos(AE),np.sin(AE)],1)*L; p=np.vstack([[0,0],np.cumsum(d,0)]); return p
def stage(x): return 170+(x-AX[0])/3.0*1080, 850-(phys.T(x)-T0)*860
def pond(t,mode):
    """mode a: opening; b: lifeguard echo; d: arrows; g: ending"""
    tx=[]
    if mode=='a':
        z=1.0+.035*ss(0,t0('b1'),t)+.10*(1-ss(0,4.6,t)); v=View(z,960+30*(1-ss(0,5,t)),540-22*(1-ss(0,5,t))); a1,a2,a3,a4,a5=[t0(k) for k in('a1','a2','a3','a4','a5')]
        dim=1-.35*ss(a3,a3+1,t)+.35*ss(a5-.3,a5+.6,t); img=plate(t,v,dim); FADE.__setitem__(0,1-u if mode=='d' else 1.); fish(img,t,v,dim)
        b=blink(t,[1.0,a1+.55,a1+2.9])+float(ss(a2-.2,a2+.4,t)*(1-ss(a5+.2,a5+1.2,t)))*.8
        r=float(ss(a2+.1,a2+2.6,t)); k=win(a2,a5,t,.8)
        if r>0: glowline(img,v.L(cutpoly(dense(route(X0)),r)),AM,1.1*k*(1 if t<a4 else 1-.75*ss(a4,a4+.8,t)),3.0)
        bend=win(a2+2.6,a3-.1,t,.6)
        if bend>0:
            x,y=v.P(X0,0); glow(img,float(x),float(y),16,*(AM*.7*bend),1.2)
            ext=np.array([[X0,0],[X0,0]+(np.array([X0,0])-F)*.42]); q=v.L(dense(ext,24)); 
            for i in range(0,len(q)-1,2): poly(img,q[i:i+2],1.6,WH*.5*bend)
        # race
        rs=a3+.1; rd=3.0; al=win(a3+.1,a4+.1,t,.5)
        if al>0:
            C=[(-1.0,IC),(-.217,IC),(1.05,IC),(X0,AM)]; s=(t-rs)/rd*4.55
            for x,c in C:
                glowline(img,v.L(dense(route(x))),c,(.34 if x!=X0 else .0)*al,1.8)
                p=v.P(*along(x,max(0,s))); d=s>=phys.T(x); glow(img,float(p[0]),float(p[1]),6,*(np.asarray(c)*2.2*al*(1 if not d else max(0,1-(s-phys.T(x))*5))),1.3)
                if d:
                    X,Y=v.P(x,0); tx.append((f'{phys.T(x)/phys.c*1e9:.2f} ns',float(X)+(16 if x!=-1. else -16),float(Y)-30,34,al*float(ss(0,.12,s-phys.T(x))),'Medium' if x==X0 else 'Light',(1,.78,.42) if x==X0 else (.72,.84,1),'lm' if x!=-1. else 'rm'))
        al=win(a4+.2,a5+.1,t,.9)
        if al>0:
            n=int(np.clip((t-a4)/5.2,0,1)*70)
            for i in range(n): poly(img,v.L(WILD[i]),1.5,IC*.30*al*(.6+.4*math.sin(t*2+i)))
        fly(img,t,v,b,dim)
        ta=float(ss(.35,1.3,t)*(1-ss(3.3,4.1,t)))
        if ta>0: tx+=[('LEAST ACTION',960,300,108,ta,'Regular',(1,1,1),'mm',30),('How light finds the fastest way',960,396,42,ta,'Medium',(1,.90,.74),'mm',1)]
    if mode=='b':
        s0=t0('b4'); v=View(1.0+.02*(t-s0)/4); img=plate(t,v,.9); fish(img,t,v,.9); glowline(img,v.L(cutpoly(dense(route(X0)),float(ss(s0-.3,s0+1.6,t)))),AM,1.1,3.0); fly(img,t,v,.8,1)
        a=win(s0+.5,s0+9,t,.6); tx+=[('faster in air',1010,300,44,a,'Medium',(.95,.93,.9),'lm'),('slower in water',700,690,44,a,'Medium',(.75,.93,.95),'lm')]
    if mode=='g':
        g1,g2,g3=[t0(k) for k in('g1','g2','g3')]; v=View(1.03+.05*ss(g1,END,t),960,540); dim=1-.35*win(g2,g3,t,1.2); img=plate(t,v,dim); FADE.__setitem__(0,1-u if mode=='d' else 1.); fish(img,t,v,dim)
        a=win(g2-.1,g2+2.2,t,.8); u=float(ss(g2+1.3,g3,t))
        if a>0:
            for i in range(70): poly(img,v.L(WILD[i]),1.5,IC*.30*a*float(ss(g2+i*.012,g2+.4+i*.012,t)))
        for i,x in enumerate(AX):
            d=abs(x-X0); al=win(g2+.2,g3+.6,t,.7)*(1-u*(1-AG[i]))*.30
            glowline(img,v.L(route(x)),ACOL[i],al,1.5,False)
        k=float(ss(g2+1.8,g3+.2,t)*(1-ss(END-2.2,END-1.2,t))); glowline(img,v.L(dense(route(X0))),AM,1.25*k,3.4); q=win(g1,g1+3.6,t,.8); glowline(img,v.L(dense(route(X0))),AM,.8*q,2.6)
        fly(img,t,v,max(k,q)*.9+blink(t,[END-.95],.7),dim)
    if mode=='d':
        d1,d2,d3,d4,d5,d6,d7,d8=[t0('d%d'%i) for i in range(1,9)]; e1=t0('e1')
        u=float(ss(d6-.9,d6+.5,t)*(1-ss(d8-.5,d8+.7,t))); back=t>d8-.55
        dim=(1-.45*ss(d3-.3,d3+.8,t))*(1-.93*u); 
        if back: dim=lerp(.55*(1-.93*u),.85,float(ss(d8,d8+1.2,t)))
        v=View(1+.03*ss(d1,d6,t)); img=plate(t,v,dim); FADE.__setitem__(0,1-u if mode=='d' else 1.); fish(img,t,v,dim)
        lt=win(d1+3.0,d3-.4,t,.8); 
        if t<d3: glowline(img,v.L(dense(route(X0))),AM,.95*max(float(1-ss(d2,d2+.8,t)),.35)*float(1-ss(d3-.6,d3,t))*float(ss(d1-.2,d1+3.3,t)),2.8)
        if lt>0:      # light has no way to try routes: feelers that never get there
            for i,x in enumerate((-1.1,-.5,.05,.75,1.2)):
                q=(t-d1-3.0-i*.33)/1.9; 
                if 0<q<1: g_=dense(route(x)); r_=.62*math.sin(math.pi*q)**.8; P_=v.L(cutpoly(g_,r_)); glowline(img,P_,IC,.8*lt,1.8); glow(img,float(P_[-1,0]),float(P_[-1,1]),5,*(WH*1.2*lt),1.3)
        a=win(d2+.2,d3-.3,t,.7)
        if a>0: tx+=[('Richard Feynman, 1948',1420,196,54,a*float(ss(d2+1.6,d2+2.4,t)),'Regular',(1,.88,.68),'mm'),('from a clue by Paul Dirac, 1933',1420,266,40,a*float(ss(d2+3.7,d2+4.5,t)),'Regular',(.84,.91,1),'mm')]
        # all paths
        al=win(d3-.1,d4+.1,t,.7)
        if al>0:
            for i in range(70): poly(img,v.L(cutpoly(WILD[i],float(ss(d3+i*.012,d3+1.0+i*.012,t)))),1.5,(IC if i%5 else AM)*.42*al)
        # one demonstration arrow
        s1,s1e=d4+1.4,d4+4.5; al=win(d4+.1,d4+5.0,t,.5); xd=AX[14]
        if al>0:
            glowline(img,v.L(dense(route(xd))),IC,.55*al,2.0); s=np.clip((t-s1)/(s1e-s1),0,1)*phys.T(xd); p=v.P(*along(xd,s)); p=(float(p[0]),float(p[1])); glow(img,*p,7,*(WH*1.8*al),1.3)
            c=(p[0]+92,p[1]-70) ; o=Ov(); o.c.drawCircle(*c,58,pt((.02,.03,.06),.72)); o.c.drawCircle(*c,58,pt((.75,.85,1),.9,3)); [o.c.drawLine(c[0]+50*math.sin(q*.5236),c[1]-50*math.cos(q*.5236),c[0]+55*math.sin(q*.5236),c[1]-55*math.cos(q*.5236),pt((.75,.85,1),.8,2)) for q in range(12)]; o.comp(img,al)
            an=A_START-2*np.pi*s/LAM; arrows(img,c[0]-math.cos(an)*14,c[1]+math.sin(an)*14,an,54,WH,1.5*al,3.4)
            tx.append(('Slowed down. With real light, the arrow turns about two million times every meter.',960,1015,30,al*float(ss(s1,s1+.6,t)),'Light',(.80,.86,.95),'mm'))
        # all the arrows
        s2,s2e=d4+4.7,d4+7.7
        if t>s2-.4 and not back:
            al=float(ss(s2-.4,s2+.1,t)); s=np.clip((t-s2)/(s2e-s2),0,1)*TA.max(); fade=float(1-ss(d5+.4,d5+1.4,t)*.6)*(1-u)
            hl=np.ones(NA)
            if t>d6-.3:
                w6=win(d6+.3,d7-.2,t,.7); w7=float(ss(d7+.6,d7+1.6,t)); out=1-np.exp(-(PHA/3.2)**2); hl=1-w6*.88*(1-out)-w7*.82*(1-AG**.7)
            for i,x in enumerate(AX):
                if fade>0: poly(img,v.L(route(x)),1.3,ACOL[i]*.26*al*fade)
                if 0<s<TA[i]: p=v.P(*along(x,s)); glow(img,float(p[0]),float(p[1]),2.6,*(WH*.7),1.4)
            an=A_START-2*np.pi*np.minimum(s,TA)/LAM
            px,py=v.P(AX,0); qx,qy=stage(AX); X=lerp(px,qx,u); Y=lerp(py,qy,u); L=lerp(34,46,u)
            if u>0:
                cx=np.linspace(AX[0],AX[-1],160); a_,b_=stage(cx); glowline(img,np.stack([a_,b_],1),WH*.5,u*.8,1.8)
                tx.append(('travel time',85,300,32,u,'Light',(.72,.80,.92),'lm')); tx.append(('where the light crosses the surface',710,990,32,u,'Light',(.72,.80,.92),'mm'))
            arrows(img,X,Y,an,L,ACOL,1.25*al*hl,2.3)
            # copies join tip to tail
            if t>d5-.1:
                Lc=lerp(30,42,u); ch=chain(Lc); mid=(ch.min(0)+ch.max(0))/2; C=np.array([lerp(1560,1590,u),lerp(262,560,u)]); prog=ss(d5+np.arange(NA)*.034,d5+.8+np.arange(NA)*.034,t)
                TX=C[0]+ch[:-1,0]-mid[0]; TY=C[1]-(ch[:-1,1]-mid[1]); X2=lerp(X,TX,prog); Y2=lerp(Y,TY,prog)-60*np.sin(np.pi*prog)
                arrows(img,X2,Y2,AE,lerp(L,Lc,prog),ACOL,1.25*hl*np.where(prog>0,1,0),2.3)
                r=float(ss(d7+6.6,d7+8.2,t))
                if r>0: p0=(C[0]+ch[0,0]-mid[0],C[1]-(ch[0,1]-mid[1])); d=ch[-1]*r; arrows(img,p0[0],p0[1],math.atan2(d[1],d[0]),max(4,np.hypot(*d)),AM,1.7,5.5)
                tx.append(('tip to tail',C[0],lerp(478,850,u),32,float(ss(d5+1.2,d5+1.9,t))*(1-float(ss(d8-.6,d8,t))),'Light',(.72,.80,.92),'mm'))
            # the step comparison
            def step(i,a,c,lab):
                if a<=0: return
                x1,x2=AX[i],AX[i+4]; (p,q),(r_,s_)=stage(x1),stage(x2); lo=max(q,s_); 
                glow(img,p,q,7,*(c*1.6*a),1.3); glow(img,r_,s_,7,*(c*1.6*a),1.3)
                poly(img,[[p,lo+0],[r_,lo+0]],2.2,c*a); 
                if abs(q-s_)>4: poly(img,[[p,q],[p,lo]],2.2,RD*1.3*a)
                [tx.append((q_,(p+r_)/2-(24 if i<9 else 0),lo+44+38*j,32,a,'Medium',(1,1,1),'mm')) for j,q_ in enumerate(lab.split('|'))]
            step(2,win(d6+2.0,d7-.3,t,.6),WH,'small step,|big change')
            step(NA//2-2,win(d7+2.6,d8-.7,t,.6),AM,'small step,|almost no change')
        if back:
            a=float(ss(d8-.5,d8+.5,t)); f=float(ss(d8+2.2,d8+4.2,t))
            for i,x in enumerate(AX): glowline(img,v.L(route(x)),ACOL[i],a*.55*lerp(1,AG[i],f),1.5,False)
            glowline(img,v.L(dense(route(X0))),AM,a*f*1.1,3.2); X,Y=v.P(AX,0); arrows(img,X,Y,AE,34,ACOL,1.25*a*lerp(1,AG,f),2.3)
        fly(img,t,v,.75*(1-u*.97),max(.1,1-u))
        if u>.02: img*=1
    return img,tx
END=t1('g3')+4.4
