import json;from galaxy import *
from scipy.ndimage import zoom
from galaxy import _L
E_='e';BLU=np.array([.10,.24,1.]);GOLD=(1.,.80,.45);LB=(.62,.76,1.)
def cap(s,a,y=1000,sz=30,col=tG): text(s,960,y,sz,'i',col,a,'m')
# ---------- halo: NFW cloud with sub-clumps, coloured blue only so that we can see it
_h=np.random.default_rng(21);NH=26000
def _mk():
    x=np.geomspace(.01,14,3000);m=np.log(1+x)-x/(1+x);r=np.interp(_h.random(NH)*m[-1],m,x)
    n=_h.normal(size=(NH,3));n/=np.linalg.norm(n,axis=1)[:,None];P=n*r[:,None]
    c=_h.integers(0,NH,90);k=NH//7;i=_h.integers(0,90,k);P[:k]=P[c][i]+_h.normal(size=(k,3))*(.02+.05*np.linalg.norm(P[c][i],axis=1))[:,None]
    return P,np.linalg.norm(P,axis=1)
HP,HR=_mk();_ax=_h.normal(size=(NH,3));_ax/=np.linalg.norm(_ax,axis=1)[:,None]
def halo(cam,img,t,a,rs=21.,rmax=290.,grow=1.,th=.22):
    """adds the halo at half resolution. rs, rmax in kpc"""
    if a<=0: return img
    w=.55/(HR+.25);c,s=np.cos(w*t*.05)[:,None],np.sin(w*t*.05)[:,None];P=HP*c+np.cross(_ax,HP)*s+_ax*(_ax*HP).sum(1)[:,None]*(1-c)
    R=HR*rs;P=P*rs;xy,z=cam(P);r=np.clip(.16*R+1.2,1.5,34);f=np.clip((rmax-R)/(rmax*.35),0,1)*np.clip((grow*rmax-R)/(rmax*.12)+.0,0,1)
    b=a*(R/rs)**1.15/(1+R/rs)**.55*f/(r/6)**2*.0046;m=(z>1)&(b>1e-7)
    q=np.c_[xy/2,z,r*cam.f/z/2,BLU[None]*b[:,None]*(.6+.8*_t2)+np.array([.10,.03,.16])*b[:,None],np.zeros(NH)][m].astype('f4');q[:,3]=np.clip(q[:,3],1.7,420)
    im=np.zeros((H//2,W//2,3),'f4');_L.splat(q.ctypes.data_as(ctypes.c_void_p),len(q),im.ctypes.data_as(ctypes.c_void_p),W//2,H//2,0)
    im=np.repeat(np.repeat(im,2,0),2,1);im[1:-1,1:-1]=(im[:-2,1:-1]+im[2:,1:-1]+im[1:-1,:-2]+im[1:-1,2:])/4;l=im.max(2,keepdims=True);return img+im*l/(l+th*max(a,.2))/(1+.45*l)
_t2=_h.random((NH,1))
_bgG=None
def bggal(cam,g=1.):
    """far-off galaxies on the sky"""
    global _bgG
    if _bgG is None:
        r=np.random.default_rng(8);n=520;d=r.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];o=[];
        for i in range(n):
            u=np.cross(d[i],r.normal(size=3));u/=np.linalg.norm(u);s=r.uniform(.8,2.4)*(1+.0*(r.random()<.07));c=np.array([1,.8,.55]) if r.random()<.5 else np.array([.6,.76,1.]);b=r.uniform(.05,.22)
            for k in(-1.4,-.7,0,.7,1.4): o.append(np.r_[d[i]*1e3+u*k*s*.9,s*(1.7-.6*abs(k)),c*b*(1-.42*abs(k))])
        _bgG=np.array(o)
    xy,z=cam(cam.pos+_bgG[:,:3]);m=z>1;return np.c_[xy,np.full(len(z),9e8),np.maximum(_bgG[:,3]*cam.f/1e3*1.2,1.2),_bgG[:,4:]*g,np.zeros(len(z))][m]
def gal(cam,k,t,fr=False,rot=0.,gain=1.,scale=1.,skyg=1.,bg=1.,tint=None,off=None,img=None,sel=None):
    P,r,c,e=particles(k,t,fr)
    if tint is not None: c=tint(P,c)
    if sel is not None: f=sel(P);c=c*f[:,None];e=e*f
    if rot: cs,sn=np.cos(rot),np.sin(rot);P=np.c_[P[:,0]*cs-P[:,1]*sn,P[:,0]*sn+P[:,1]*cs,P[:,2]]
    if scale!=1: P=P*scale;r=r*scale
    A=proj(cam,P,r,c,e,gain)
    if off is not None: A[:,0]+=off
    L=[A]
    if skyg: L+=[sky(cam,skyg)]
    if bg: L+=[bggal(cam,bg)]
    return splat(np.concatenate(L),img)
def orb(R,az,el): return np.array([R*np.cos(el)*np.sin(az),-R*np.cos(el)*np.cos(az),R*np.sin(el)])
Z=(0,0,1)
# ---------- opening ----------
def s_open(t):
    T3=q('a3');az=.35+.020*t;R=kf(t,(0,30),(T3-.5,56),(T3+9,118));el=kf(t,(0,.30),(T3,.62),(T3+9,.72));c=Cam(orb(R,az,el),(0,0,0),36,Z)
    th=lambda x:.06*x
    if t<T3: img=gal(c,0,0,True,rot=th(t));put(img);finish(seed=t*24,expo=1.35,fade=float(ss(0,1.6,t)))
    else:
        u=t-T3;my=26*u*ss(0,2.,u)+0;put(gal(c,0,my,True,rot=th(T3)+th(min(u,1)-.5*min(u,1)**2)));finish(seed=t*24,expo=1.35+.25*ss(2,8,u))
        a=win(t,T3+.8,q('a4')-.1,.5,.4);text(f'{my:,.0f} million years',960,980,40,'i',tW,a,'m');text('Simulation of a real galaxy, NGC 3198, using only the gravity of its visible stars and gas. Star masses estimated from their light.',960,1028,26,'i',tG,a,'m')
    a=win(t,.9,5.6,.9,.8);text('Dark Matter',960,235,150,'cb',(1,.98,.94),a,'m',4)
def s_hold(t):
    u=t-q('a4');c=Cam(orb(60-1.2*u,.7+.03*u,.62),(0,0,0),36,Z);my=16*u;put(gal(c,1,my));finish(seed=t*24,expo=1.35)
# ---------- Sun and planets ----------
SUN=Pass('''uniform vec2 c;uniform float R,g;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
void main(){vec2 p=(gl_FragCoord.xy-vec2(c.x,1080.-c.y))/R;float r=length(p);vec3 k=vec3(0);if(r<1.05){float mu=sqrt(max(1.-r*r,0.));vec2 q=p/(.5+.5*mu)*9.;float f=n(q)*.5+n(q*2.3)*.3+n(q*5.)*.2;k=vec3(5.,2.9,1.1)*(.35+.65*mu)*(.75+.5*f)*smoothstep(1.02,.98,r);}
k+=vec3(1.,.55,.2)*(.32/(1.+pow(r,2.2)*.8)+.014/(1.+r*.35))*g;o=vec4(k,0);}''')
BALL=Pass('''uniform vec2 c,l;uniform float R,rot;uniform vec3 A,B;uniform int kind;uniform sampler2D tx;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
void main(){vec2 p=(gl_FragCoord.xy-vec2(c.x,1080.-c.y))/R;float r=length(p);if(r>1.12){discard;}float a=smoothstep(1.,1.-1.6/R,r);vec3 N=vec3(p,sqrt(max(1.-r*r,0.)));vec3 L=normalize(vec3(l,.32*length(l)));float d=max(dot(N,L),0.);
float tl=.25;vec3 M=vec3(N.x,N.y*cos(tl)-N.z*sin(tl),N.y*sin(tl)+N.z*cos(tl));vec3 k;float lon=atan(M.x,M.z)+rot,lat=asin(clamp(M.y,-1.,1.));
if(kind==1)k=pow(texture(tx,vec2(lon/6.2832+.5,lat/3.1416+.5)).rgb,vec3(2.2))*2.1+vec3(.004,.012,.03);else if(kind==2){float b=.5+.5*sin(lat*22.+1.3*n(vec2(lon*3.,lat*14.)));k=mix(A,B,b*.8+.2*n(vec2(lon*6.,lat*30.)));}else k=mix(A,B,n(vec2(lon*5.,lat*7.))*.6+.4*n(vec2(lon*13.,lat*17.)));
k=k*(d*1.5+.012);if(kind==1)k+=vec3(.12,.3,.8)*pow(1.-N.z,3.)*(d*.9+.03);o=vec4(k*a,a);}''')
_e=np.array(Image.open('tg/package/example/img/earth-blue-marble.jpg').convert('RGB'))[::-1];EARTH=ctx.texture(_e.shape[1::-1],3,_e.tobytes());EARTH.build_mipmaps();EARTH.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);EARTH.repeat_x=True
PL=[('Mercury',47.4,57.9,9,(.30,.25,.2),(.12,.1,.09),0),('Venus',35.0,108.2,15,(.8,.65,.38),(.6,.45,.24),0),('Earth',29.8,149.6,17,(0,0,0),(0,0,0),1),('Mars',24.1,227.9,12,(.55,.22,.1),(.3,.12,.06),0),('Jupiter',13.1,778.5,40,(.62,.48,.34),(.40,.25,.15),2),('Saturn',9.7,1432,32,(.68,.58,.38),(.5,.4,.25),2),('Uranus',6.8,2867,24,(.35,.62,.68),(.3,.55,.62),2),('Neptune',5.4,4515,24,(.08,.2,.62),(.12,.28,.75),2)]
def rd(i): return 2.3+1.62*i  # evenly spaced for display
def solar(t,c,hi=(),a=1.,rate=.028):
    clear();fb.use();img=splat(sky(c,1.2));put(img);fb.use();add();L=[];th=np.linspace(0,2*np.pi,400)
    for i,p in enumerate(PL):
        r=rd(i);xy,z=c(np.c_[r*np.cos(th),r*np.sin(th),0*th]);line(xy,np.array([.10,.14,.22])*a*(2.6 if p[0] in hi else 1.),1.1)
        an=1.1+2.4*i+rate*p[1]*t/r;P=np.array([r*np.cos(an),r*np.sin(an),0]);s,z=c(P);L.append((z,i,s,P))
        ta=an-np.linspace(0,min(rate*p[1]*2.2/r,2.),60);xy,_=c(np.c_[r*np.cos(ta),r*np.sin(ta),0*ta]);f=np.linspace(1,0,60)[:,None]**1.5;line(xy,np.array([.5,.62,.9])*f*(1. if p[0] in hi or not hi else .35),2.2)
    s0,z0=c(np.zeros(3));L.append((z0,-1,s0,None));out={}
    for z,i,s,P in sorted(L,key=lambda x:-x[0]):
        k=c.f/z
        if i<0: SUN(fb,c=s,R=.62*k,g=1.);continue
        add();p=PL[i];r=max(p[3]*k/70.,3);l=(s0-s)*[1,-1];BALL(fb,c=s,l=l/np.linalg.norm(l),R=r,rot=t*.6,A=p[4],B=p[5],kind=p[6],tx=EARTH);out[p[0]]=(s,r)
    return out
def s_sol1(t):
    u=t-q('b1');c=Cam(orb(30-.5*u,.2+.02*u,.42),(0,0,-.4),36,Z);solar(t,c);finish(seed=t*24,expo=1.15);cap('Sizes and distances are squeezed to fit. The speeds are in true proportion.',win(t,q('b1')+.6,q('b2')-.1),1020,26)
# one planet: exact orbits for a planet whose speed is changed. units: AU, km/s
def flight(v,n=2600,dt=.004):
    GM=29.785**2;p=np.array([1.,0.]);w=np.array([0.,v]);o=[]
    for i in range(n):
        o.append(p.copy());a=-GM*p/np.hypot(*p)**3;w=w+a*dt*.5*.21095;p=p+w*dt*.21095;a=-GM*p/np.hypot(*p)**3;w=w+a*dt*.5*.21095
    return np.array(o)
_F={}
def s_earth(t):
    t0=q('b2');tk=q('b2',2)+.25;yr=7.2;om=2*np.pi/yr;ang=lambda x:om*(x-tk)+.0
    zo=kf(t,(tk-.5,1.),(tk+5.2,2.7));c=Cam((0,-6.2*zo*.62,6.2*zo*.80),(0,.0,0),36,Z);img=splat(sky(c,1.));put(img);fb.use();add();th=np.linspace(0,2*np.pi,400)
    xy,_=c(np.c_[np.cos(th),np.sin(th),0*th]);line(xy,[.07,.12,.22],1.2)
    if t<tk: v=29.8;an=ang(t);P=np.array([np.cos(an),np.sin(an),0]);ta=an-np.linspace(0,1.5,90);tr=np.c_[np.cos(ta),np.sin(ta),0*ta];V=np.array([-np.sin(an),np.cos(an),0])
    else:
        if 'f' not in _F: _F['f']=flight(45.)
        F=_F['f'];yrs=(t-tk)/yr;i=min(int(yrs/(.004*.21095/ (29.785*.21095/(2*np.pi)) *29.785/ (2*np.pi) /1. ) ),len(F)-2) if 0 else min(int(yrs*2*np.pi/29.785/(.004*.21095)),len(F)-2)
        P=np.r_[F[i],0];V=np.r_[F[i+1]-F[i],0];V/=np.linalg.norm(V);v=np.linalg.norm(F[i+1]-F[i])/(.004*.21095);back=np.arctan2(0,1)-np.linspace(0,1.2,60);tr=np.concatenate([np.c_[F[:i+1][::-1],np.zeros(i+1)],np.c_[np.cos(back),np.sin(back),0*back]])
    xy,_=c(tr);f=np.linspace(1,0,len(xy))[:,None]**1.2;line(xy,np.array([.30,.6,1.2])*f,2.6)
    s0,z0=c(np.zeros(3));s,z=c(P);
    # pull arrow and motion arrow
    d=-P/np.linalg.norm(P);rr=np.linalg.norm(P);a1,_=c(P+d*.10);a2,_=c(P+d*(.10+.42/rr**2));arrow(a1,a2-a1,np.array([1.3,.62,.16]),3.5,18);sp=v/29.8;a1,_=c(P+V*.09);a2,_=c(P+V*(.09+.42*sp));arrow(a1,a2-a1,np.array([.35,.75,1.4]),3.5,18)
    SUN(fb,c=s0,R=.17*c.f/z0,g=1.);add();l=(s0-s)*[1,-1];BALL(fb,c=s,l=l/np.linalg.norm(l),R=max(.062*c.f/z*(1+.35*(zo-1)),9),rot=t*1.5,A=(0,0,0),B=(0,0,0),kind=1,tx=EARTH);finish(seed=t*24,expo=1.15)
    a=win(t,q('b2')+.7,q('b3')-.2)
    lb='30 km/s' if t<tk else 'set off at 45 km/s'
    text('Earth',s[0]+44,s[1]+44,28,'i',tG,a);text(lb,s[0]+44,s[1]+86,40,'im' if 0 else 'i',tCY,a)
    text('pull of the Sun',120,930,28,'i',tAM,a);text('direction and speed of travel',120,972,28,'i',tCY,a);text('Sizes not to scale',120,1014,24,'i',tG,a*.8)
    if t>tk: text('Escape speed here: 42 km/s',1800,1014,30,'i',tW,a*float(ss(tk,tk+.6,t)),'r')
def s_sol2(t):
    u=t-q('b3');c=Cam(orb(kf(t,(q('b3'),33),(q('b4'),41)),.55+.02*u,.80),(0,0,-1.6),36,Z);hi=('Mercury','Earth','Jupiter','Neptune');o=solar(t,c,hi);finish(seed=t*24,expo=1.15)
    for k,(n,v) in enumerate((('Mercury','47'),('Earth','30'),('Jupiter','13'),('Neptune','5.4'))):
        (x,y),r=o[n];a=float(ss(q('b3')+.3+.45*k,q('b3')+.8+.45*k,t))*(1-.75*float(ss(q('b4')+.3,q('b4')+.9,t))*(n!='Neptune'))*win(t,0,q('c1')-.1,.1,.3)
        if n=='Mercury':
            sx,sy=c(np.zeros((1,3)))[0][0];d=np.hypot(x-sx,y-sy)+1e-6;x=x+(x-sx)/d*78;y=y+(y-sy)/d*52;text(n,x,y-8,26,'i',tG,a,'m');text(v+' km/s',x,y+26,34,'i',tCY,a,'m');continue
        text(n,x+r+14,y-2,26,'i',tG,a);text(v+' km/s',x+r+14,y+34,34,'i',tCY if n!='Neptune' else tAM,a)
    a=win(t,q('b4')+.4,q('c1')-.1,.5,.3)
    if a: text('speed²  ×  distance   gives the mass in the middle',960,58,36,'i',tW,a,'m');text('Neptune: 5.4 km/s at 4.5 billion km gives 2 million trillion trillion kg: the mass of the Sun',960,104,25,'i',tG,a*float(ss(q('b4')+2.4,q('b4')+3,t)),'m')
# ---------- weigh a galaxy ----------
def ringpts(c,r,n=300): th=np.linspace(0,2*np.pi,n);return c(np.c_[r*np.cos(th),r*np.sin(th),0*th])[0]
def s_c1(t):
    u=t-q('c1');R=kf(t,(q('c1'),58),(q('c1',2)+1,122));c=Cam(orb(R,.1+.015*u,1.02),(0,0,0),36,Z);put(gal(c,1,8*u));fb.use();add()
    a=win(t,q('c1',1)+.8,q('c2')-.1,.5,.3);b=win(t,q('c1',2)+.2,q('c2')-.1,.5,.3);p1=ringpts(c,5.5);p2=ringpts(c,44);line(p1,np.array([1.,.7,.3])*a*.8,1.8);line(p2,np.array([.3,.6,1.])*b*.6,1.6);finish(seed=t*24,expo=1.35)
    i=np.argmin(p1[:,0]);
    j=np.argmax(p1[:,0]);text('half the starlight',p1[j,0]+18,p1[j,1]-4,28,'i',tAM,a);k=np.argmin(p2[:,1]);text('outermost gas we can measure',960,p2[k,1]-22,28,'i',tCY,b,'m')
INC=np.radians(17.)
def s_c2(t):
    u=t-q('c2');c=Cam(orb(60-.5*u,0.,INC),(0,0,0),34,Z);k=win(t,q('c2',1)-.3,q('c3'),1.2,.2);kb=float(ss(q('c2',1)-.2,q('c2',1)+1,t));kr=float(ss(q('c2',2)-.2,q('c2',2)+1,t))
    # counter-clockwise from above, seen from -y: right side (x>0) moves away (+y), left side comes toward us
    def tint(P,col):
        r=np.hypot(P[:,0],P[:,1])+1e-3;v=P[:,0]/r*np.clip(r/4,0,1);L=col.mean(1,keepdims=True);b=np.clip(-v,0,1)[:,None]*kb*.85;d=np.clip(v,0,1)[:,None]*kr*.85;return col*(1-b-d)+L*(b*np.array([.22,.62,2.6])+d*np.array([2.5,.42,.16]))
    put(gal(c,1,9*u,tint=tint));fb.use();add();y=905
    a=win(t,q('c2',1)+.2,q('c3')-.05,.5,.3);b=win(t,q('c2',2)+.2,q('c3')-.05,.5,.3)
    for x0,sg,al,co in((520,-1,a,np.array([.25,.55,1.6])),(1400,1,b,np.array([1.6,.3,.14]))):
        if al>0:
            xs=np.linspace(x0-210,x0+210,60);line(np.c_[xs,0*xs+y],np.array([.05,.06,.08])*al*2,17);line(np.array([[x0,y-17],[x0,y],[x0,y+17]]),np.array([.35,.35,.35])*al,1.6)
            sh=sg*62*float(ss(0,1.3,t-q('c2',1 if sg<0 else 2)));line(np.array([[x0+sh,y-17],[x0+sh,y],[x0+sh,y+17]]),co*al*1.6,3.4)
    finish(seed=t*24,expo=1.35)
    text('turning toward us',520,820,32,'i',LB,a,'m');text('turning away',1400,820,32,'i',(1,.62,.5),b,'m');text('its light, shifted blue',520,970,26,'i',tG,a,'m');text('its light, shifted red',1400,970,26,'i',tG,b,'m')
    text('Vera Rubin and Kent Ford, 1970s',960,110,34,'i',tW,win(t,q('c2')+.8,q('c2',1)-.0),'m');text('Colors and shifts exaggerated',960,1032,24,'i',tG,a*.8,'m')
D_=np.genfromtxt('ngc3198.csv',delimiter=',',skip_header=2);DR,DV,DE,DG,DD=D_[:,:5].T;DB=np.sqrt(np.maximum(.5*DD**2+np.sign(DG)*DG**2,0))
KLY=3.2616
def s_c3(t):
    X0,X1=330,1660;xk=lambda r:X0+(X1-X0)*r/46.;yv=lambda v:760-v*3.1;d=60.;c=Cam((0,-d*np.cos(INC),d*np.sin(INC)),(0,0,0),34,Z);sc=(X1-X0)/46.
    # galaxy drawn to the same scale as the axis, centred on zero
    dd=c.f/sc;c=Cam((0,-dd*np.cos(INC),dd*np.sin(INC)),(0,0,0),34,Z);im=gal(c,1,70+6*(t-q('c3')),gain=1.15,skyg=.5,bg=0);sh=np.zeros_like(im);dx=960-X0;sh[:,:W-dx]=im[:,dx:];im=sh;im=np.roll(im,330,0);im[:330]=0
    put(im);fb.use();add();a0=win(t,q('c3')+.3,q('d1')-.1,.8,.4);
    line(np.array([[X0,760],[X1,760]]*1+[[X1+30,760]]),np.array([.35,.4,.5])*a0,1.4);line(np.array([[X0,760],[X0,400],[X0,205]]),np.array([.35,.4,.5])*a0,1.4)
    for v in(50,100,150): line(np.array([[X0,yv(v)],[960,yv(v)],[X1,yv(v)]]),np.array([.05,.06,.08])*a0,1.)
    p=float(np.clip((t-q('c3',1)-.2)/(q('c3',2,1)-q('c3',1)-.2),0,1));n=max(int(p*400),2);g=np.linspace(3.2,44.08,400);vb=np.interp(g,DR,DB)
    import scipy.ndimage as nd;vb=nd.gaussian_filter1d(vb,7,mode='nearest')
    if p>0: line(np.c_[xk(g[:n]),yv(vb[:n])],np.array([1.3,.62,.16])*a0,3.2)
    P=np.clip((t-q('c4')-.3)/3.6,0,1);M=(DR>=2.)&(DR<=P*45);
    for r,v,e in zip(DR[M],DV[M],DE[M]):
        k=float(np.clip((P*45-r)/2.5,0,1));line(np.array([[xk(r),yv(v-e)],[xk(r),yv(v)],[xk(r),yv(v+e)]]),np.array([.2,.42,.62])*a0*k,1.6)
    if M.any(): dots(np.c_[xk(DR[M]),yv(DV[M])],np.full(M.sum(),8.),np.array([.45,.95,1.6])*a0,3)
    b=win(t,q('c5',1)+1.4,q('d1')-.1,.6,.4);x=xk(44.08)
    if b: arrow((x+0,yv(DB[-1])-14),(0,-(DV[-1]-DB[-1])*3.1+30),np.array([1.,1.,1.])*b*.9,3,18)
    finish(seed=t*24,expo=1.3)
    text('km/s',X0-22,190,26,'i',tG,a0,'r')
    for v in(50,100,150): text(str(v),X0-22,yv(v)+9,26,'i',tG,a0,'r')
    for l in(50,100): text(f'{l},000',xk(l/KLY),1010,26,'i',tG,a0,'m')
    text('light-years from the center',X1+30,1010,26,'i',tG,a0,'r');text('Galaxy NGC 3198, drawn to the same scale as the graph',X0+20,150,28,'i',tG,a0)
    text('expected from the stars and gas we can see',xk(27),yv(48)+30,30,'i',tAM,a0*float(p>.75)*float(ss(.75,.95,p)),'m');text('measured',xk(24),yv(175),32,'i',tCY,a0*float(ss(.45,.6,P)),'m')
    text('about 5 times',x-24,yv(108),34,'i',tW,b,'r');text('more pull needed',x-24,yv(108)+38,28,'i',tG,b,'r')
# ---------- halo ----------
def s_d1(t):
    u=t-q('d1');R=kf(t,(q('d1'),70),(q('d2'),190));c=Cam(orb(R,.4+.03*u,.42),(0,0,0),36,Z);g=float(ss(q('d1',1)-.2,q('d1',1)+3.2,t));img=gal(c,1,90+8*u);img=halo(c,img,t,g*1.0,grow=.1+1.0*g,rmax=230);put(img);finish(seed=t*24,expo=1.35)
def s_d2(t):
    t0=q('d2');u=max(t-t0-1.0,0);my=27*u*float(ss(0,1.6,u))if u<1.6 else 27*u;my=min(my,310);out=[]
    R=kf(t,(t0,104),(q('d3'),150));
    for k in(0,1):
        c=Cam(orb(R,.45,.72),(0,0,0),36,Z);im=gal(c,k,my,k==0,off=-480+960*k,bg=0,skyg=0)
        if k: 
            h=halo(c,np.zeros((H,W,3),'f4'),t,float(np.interp(t,[t0-.3,t0+.6,q('d2',3)-.3,q('d2',3)+.8],[0,.42,.42,.62])),rmax=230);im[:,480:]+=h[:,:-480]
        out.append(im)
    c=Cam(orb(150,.45,.72),(0,0,0),36,Z);im=splat(sky(c));im[:,:960]+=out[0][:,:960];im[:,960:]+=out[1][:,960:];put(im);fb.use();add();line(np.array([[960,0],[960,540],[960,1080]]),[.10,.12,.16],1.2);finish(seed=t*24,expo=1.45)
    a=win(t,t0+.2,q('d3')-.05,.4,.3);text('only what we can see',480,120,34,'i',tAM,a,'m');text('with the unseen cloud',1440,120,34,'i',LB,a,'m');text(f'{my:,.0f} million years',960,1020,32,'i',tW,a,'m')
def s_d3(t):
    u=t-q('d3');T=q('d3',4);c=Cam(orb(330-6*u,1.0+.035*u,.30),(0,0,0),36,Z);a=1-.0*u;a*=kf(t,(q('d3',3),1.),(T+1.6,.0));img=gal(c,1,120+6*u,bg=1.5,skyg=1.3,gain=1.25);img=halo(c,img,t,1.15*a);put(img);finish(seed=t*24,expo=1.45)
    text('halo',960,215,54,'ci',LB,win(t,q('d3')+.8,q('d3',1)+.2),'m');text('dark matter',960,215,60,'ci',LB,win(t,q('d3',1)+1.5,q('d3',2)+.4),'m')
    cap('Dark matter is invisible. We color it blue only so you can see where it is.',win(t,q('d3',1)+.4,q('d3',4)-.2),1010,28)
def s_d4(t):
    t0=q('d4');R=float(np.exp(kf(t,(t0-.2,np.log(48)),(q('d4',1)+.6,np.log(60)),(q('d4',2)+1.6,np.log(1150)))));c=Cam(orb(R,.25+.03*(t-t0),.50),(0,0,0),36,Z);g=float(ss(q('d4',2)-1.2,q('d4',2)+1.4,t))
    img=gal(c,1,100+6*(t-t0),scale=.8,gain=1.+.9*g,bg=1.2);img=halo(c,img,t,2.2*g,rs=26,rmax=300,th=.02);put(img);fb.use();add();k=c.f/R;a=win(t,q('d4',2)+1.0,q('e1')-.1,.6,.3);b=win(t,q('d4',1)+.2,q('d4',2)-.3,.4,.4)
    def rule(half,y,al,co): 
        x=half*k;line(np.array([[960-x,y],[960,y],[960+x,y]]),co*al,1.5)
        for s in(-1,1): line(np.array([[960+s*x,y-9],[960+s*x,y],[960+s*x,y+9]]),co*al,1.5)
    rule(15.3,820,b,np.array([1.,.75,.45])*.8);rule(292,955,a,np.array([.4,.6,1.])*.8);finish(seed=t*24,expo=1.4)
    text('the Milky Way’s stars: about 100,000 light-years across',960,870,30,'i',tAM,b,'m');text('its halo: about 2 million light-years across',960,1005,32,'i',LB,a,'m')
# ---------- is it dark stars? ----------
def A_(u): return (u*u+2)/(u*np.sqrt(u*u+4))
_lf=np.random.default_rng(31);LS=np.c_[_lf.uniform(-60,1980,5200),_lf.uniform(-60,1140,5200)];LB_=(.03+1.1*_lf.random(5200)**7);LC=_lf.random((5200,1));LCOL=(np.array([1,.70,.42])*(1-LC)+np.array([.62,.78,1.])*LC)*LB_[:,None]
def field_(dim=1.,boost=None,sc=1.,ctr=(960,540)):
    b=LB_*(1 if boost is None else boost);xy=(LS-ctr)*sc+ctr;r=np.where(b>.10,2.0+3.2*np.minimum(b,3)**.4,1.);return np.c_[xy,np.full(5200,10.),r,LCOL*dim*((1 if boost is None else boost)*np.where(r>1.6,1.3,1))[:,None] if boost is not None else LCOL*dim*np.where(r>1.6,1.3,1)[:,None],np.zeros(5200)]
def s_e2(t):
    t0=q('e1');im=splat(field_(.55,sc=1.25+.012*(t-t0)));sx,sy=960,430
    ta,tb=q('e2',1)+.4,q('e2',1,1)+.6;tm=.5*(ta+tb);U=lambda x:np.sqrt(.22**2+((x-tm)/((tb-ta)/2)*2.1)**2);mg=float(A_(U(t)))
    r=24*mg**.42;im=splat(np.array([[sx,sy,1,r,3.*mg**.6,2.5*mg**.6,1.7*mg**.6,0],[sx,sy,1,r*4.6,.13*mg,.10*mg,.06*mg,0]]),im);put(im);fb.use();add()
    al=win(t,q('e2',1)-.2,q('e3')-.1,.6,.3);px=sx+(t-tm)/((tb-ta)/2)*2.1*230
    if al>0:
        fb.use();add();th=np.linspace(0,2*np.pi,90);y=sy+.22*230
        dots([[px,y]],25,[0,0,0],3,a=al);line(np.c_[px+25*np.cos(th),y+25*np.sin(th)],np.array([.30,.42,.7])*al,1.8)
        xs=np.linspace(ta-.4,min(t,tb+.4),200);X=lambda x:560+800*(x-ta+.4)/(tb-ta+.8);Y=lambda x:950-52*(A_(U(x))-1)
        line(np.array([[560,975],[960,975],[1360,975]]),np.array([.2,.24,.3])*al,1.2)
        if t>ta-.3: line(np.c_[X(xs),Y(xs)],np.array([1.3,.95,.5])*al,3);dots([[X(xs[-1]),Y(xs[-1])]],9,np.array([1.8,1.4,.8])*al,3)
    finish(seed=t*24,expo=1.2,bk=.10)
    text('dark object',px,sy+.22*230+68,28,'i',tG,al,'m');text('brightness of the star over time',960,1022,26,'i',tG,al,'m')
    for i,w in enumerate(('dead stars?','stray planets?','black holes?')): text(w,(500,960,1420)[i],760,40,'ci' if 0 else 'i',tW,win(t,q('e1',1)+.05+.75*i,q('e2')+.2,.35,.4),'m')
NEX=554;_f=np.random.default_rng(77);_pk=_f.permutation(np.where((LB_>.0)&(LS[:,0]>40)&(LS[:,0]<1880)&(LS[:,1]>150)&(LS[:,1]<900))[0]);FX=_pk[:NEX];FT=np.sort(_f.random(NEX));F13=_pk[600:613];T13=np.sort(_f.uniform(0,1,13))
def s_e3(t):
    ta,tb=q('e3',1)+.2,q('e3',1,1)+.5;tc,td=q('e4')-.1,q('e4')+1.9;b=np.zeros(5200)
    if t<tc-.05: n0=ta+FT*(tb-ta)*.90;d=t-n0;b[FX]=np.where(d>0,np.exp(-np.clip(d,0,9)/.42)*np.clip(d/.06,0,1),0);cnt=int((n0<=t).sum())
    n1=tc+T13*(td-tc);d=t-n1;
    if t>=tc-.05: b[F13]=np.where(d>0,.25+.9*np.exp(-np.clip(d,0,9)/.5),0);cnt=int((n1<=t).sum())
    F=field_(.8);m=b>.02;im=splat(F);co=np.array([1.2,.9,.5]);X=np.c_[LS[m],np.full(m.sum(),5.),4+13*b[m]**.6,co[None]*(b[m]*2.2)[:,None],np.zeros(m.sum())];Y=X.copy();Y[:,3]*=3.4;Y[:,4:7]*=.09;put(splat(np.concatenate([X,Y]),im) if len(X) else im);finish(seed=t*24,expo=1.15,bk=.10)
    a=win(t,q('e3')+.4,ta-.2,.5,.3);text('80 million stars, watched for 20 years',960,990,38,'i',tW,a,'m')
    a=win(t,ta-.1,tc-.1,.3,.2);text(f'{cnt if t<tc-.05 else NEX}',960,955,84,'i',tAM,a,'m');text('flashes expected, if the halo were made of dark stars as heavy as the Sun',960,1012,30,'i',tG,a,'m')
    a=win(t,tc,q('f1')-.1,.2,.3);text(f'{cnt if t>=tc-.05 else 0}',960,955,84,'i',tCY,a,'m');text('flashes seen (OGLE survey, 2001 to 2020)',960,1012,30,'i',tG,a,'m')
    cap('This survey cannot rule out very small black holes, about as heavy as an asteroid.',win(t,q('e4')+1.6,q('f1')-.1,.4,.3),62,27)
# ---------- cluster crash ----------
NZ,NRr=1000,300;NCL=69;_g=None
def cl():
    global _g
    if _g is None:
        n=os.path.getsize('cache/cl_gas.f32')//(NZ*NRr*12);G_=np.memmap('cache/cl_gas.f32','f4','r',shape=(n,NRr,NZ,3));N=28330;m=os.path.getsize('cache/cl_pos.f32')//(N*12);Pz=np.memmap('cache/cl_pos.f32','f4','r',shape=(m,N,3));L=np.loadtxt('cache/cl_log.txt');_g=(G_,Pz,L)
    return _g
GAS=Pass('''uniform sampler2D a,b;uniform float f,k;uniform vec2 c;uniform float kpp;
void main(){vec2 p=(gl_FragCoord.xy-vec2(960,540))*kpp+c;vec3 S=vec3(0);float dl=26.;float j=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453);
for(int i=0;i<60;i++){float y=(float(i)+j)*dl;float r=sqrt(p.y*p.y+y*y);vec2 u=vec2((-p.x+3000.)/6000.,r/1800.);if(r>1790.)break;vec3 g=mix(texture(a,u).rgb,texture(b,u).rgb,f);float e=g.r*g.r*sqrt(max(g.g,0.))*dl;S+=e*vec3(1.,smoothstep(1.2,3.4,g.g),g.b/(1.));}
float e=S.r*k,T=S.g/max(S.r,1e-12);float v=log(1.+e*60.)*.30;vec3 col=mix(vec3(1.,.20,.34),vec3(.85,.16,.80),T);o=vec4(col*v*v*(.55+.9*v),0);}''')
_gt={}
def gtex(i):
    if i not in _gt:
        if len(_gt)>4: _gt.pop(next(iter(_gt))).release()
        g=np.array(cl()[0][i]);g[...,0]*=1.;_gt[i]=tex(NZ,NRr,3,'f4',g.astype('f4').tobytes())
    return _gt[i]
def cpos(s):
    G_,P,L=cl();s=min(max(s,0),len(P)-1.001);i=int(s);u=s-i;g=lambda j:P[min(max(j,0),len(P)-1)];a,b,c,d=(np.array(g(i+k)) for k in(-1,0,1,2));return b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a))),(1-u)*L[i]+u*L[i+1]
_cg=np.random.default_rng(12);CS=np.r_[_cg.lognormal(0,.5,330)]*7.5;CS[260-260]=52;CS[260]=40;CE=_cg.uniform(0,np.pi,330);CQ_=_cg.uniform(.45,1,330);CC=_cg.random(330)
def cgal(P,kpp,cx,cy,g=1.):
    X=P[28000:];x=960+(-X[:,2]-cx)/kpp;y=540-(X[:,1]-cy)/kpp;o=[]
    R=CS*1.55/kpp;W1=np.array([1.,.80,.52])[None]*(1-.35*CC[:,None])+np.array([.5,.6,.75])*.35*CC[:,None];B=(1.0+.9*np.minimum(CS/20,1.2))[:,None]*g
    for q,am in((1.25,.045),(.62,.10),(.27,.26),(.11,.55)): # nested elongated light, bright core
        for k in(-1,0,1):
            e=(1-CQ_)*R*q*.9;rr=np.maximum(R*q*CQ_**.5,.9);o.append(np.c_[x+np.cos(CE)*e*k,y+np.sin(CE)*e*k,np.full(330,5.),rr,W1*(am*.5 if k else am)*B*np.minimum(R*q/.9,1.)[:,None],np.zeros(330)])
    return np.concatenate(o)
LENS=Pass('''uniform sampler2D m1,m2;uniform vec2 c1,c2,c;uniform float kpp,k,g,Rm;
vec3 h3(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yxz+33.33);return fract((q.xxy+q.yzz)*q.zyx);}
vec3 lay(vec2 p,float s,float br,float sd){p/=s;vec2 i=floor(p);vec3 S=vec3(0);for(int a=-1;a<2;a++)for(int b=-1;b<2;b++){vec2 j=i+vec2(a,b);vec3 h=h3(j+sd),h2=h3(j*1.7+sd+19.);if(h2.z<.25)continue;vec2 d=p-j-.15-.7*h.xy;float t=h.z*6.283;d=mat2(cos(t),-sin(t),sin(t),cos(t))*d;d.x*=1.+2.2*h2.x;float z=mix(.05,.15,h2.y*h2.y);float r=length(d)/z;vec3 cc=mix(vec3(.45,.68,1.),vec3(1.,.66,.42),step(.55,h2.x*.5+h.x*.5)*.9);S+=cc*(exp(-r*r*1.6)*.55+exp(-r*2.2)*.6)*br*(.4+h2.y);}return S;}
vec2 al(vec2 p,vec2 q,sampler2D m){vec2 d=p-q;float r=length(d)+1.;return d/r*texture(m,vec2(clamp(r/Rm,0.,.999),.5)).r;}
void main(){vec2 p=(gl_FragCoord.xy-vec2(960,540))*kpp+c;vec2 b=p-k*(al(p,c1,m1)+al(p,c2,m2));vec3 S=lay(b,110.,.30,3.)+lay(b+37.,64.,.17,41.)+lay(b+91.,37.,.075,77.);o=vec4(S*g,0);}''')
_al={}
def alpha(s): # deflection tables (kpc in the lens plane) measured from the simulated dark matter + gas share
    s=int(round(s))
    if s not in _al:
        P,L=cpos(s);o=[];R=np.linspace(0,3000,1024)+1.5
        for (a,b),z in(((0,20000),L[2]),((20000,28000),L[3])):
            Q_=P[a:b];r=np.sort(np.hypot(Q_[:,1],Q_[:,2]-z));M=np.searchsorted(r,R)/len(r)*(1.5e15 if a==0 else 1.5e14);M=M*np.clip(R/30,0,1)**.0;al=4*4.785e-17*M/R*.63*910e3;import scipy.ndimage as nd;o.append(nd.gaussian_filter1d(al,6,mode='nearest'))
        _al[s]=[tex(1024,1,1,'f4',x.astype('f4').tobytes()) for x in o]+[L]
    return _al[s]
def dmap(P,kpp,cx,cy,a):
    n=28000;x=(960+(-P[:n,2]-cx)/kpp)/2;y=(540-(P[:n,1]-cy)/kpp)/2;w=np.where(np.arange(n)<20000,1.,.25);q_=np.c_[x,y,np.full(n,1.),np.full(n,85/kpp/2),BLU[None]*(w*a*.0125)[:,None]+np.array([.02,.02,.05])*(w*a*.0125)[:,None],np.zeros(n)].astype('f4')
    im=np.zeros((540,960,3),'f4');_L.splat(q_.ctypes.data_as(ctypes.c_void_p),n,im.ctypes.data_as(ctypes.c_void_p),960,540,0);im=np.repeat(np.repeat(im,2,0),2,1);im[1:-1,1:-1]=(im[:-2,1:-1]+im[2:,1:-1]+im[1:-1,:-2]+im[1:-1,2:])/4;l=im.max(2,keepdims=True);return im*l/(l+.42*a+1e-6)/(1+.55*l)*.72
SF=json.load(open('clshot.json')) if os.path.exists('clshot.json') else dict(s0=28,sc=40,s1=50)
def s_f(t):
    tc=q('f2',2)+.5;s=kf(t,(q('f1')-.1,SF['s0']-3),(q('f2'),SF['s0']+2)) if t<q('f2') else None
    if s is None: s=float(np.interp(t,[q('f2'),tc,q('f3')-.3,q('f3')+1.5],[SF['s0']+2,SF['sc'],SF['s1']-.4,SF['s1']]))
    kpp=kf(t,(q('f1'),2.7),(q('f2')+1,2.6),(q('f3'),1.5));cx=kf(t,(q('f2',2),0),(q('f3'),SF.get('cx',300)));P,L=cpos(s);u=t-q('f1')
    gg=kf(t,(q('f4'),1.),(q('f4')+1.,.30),(q('f5')-.3,.30),(q('f5')+.8,.5));ln=kf(t,(q('f4')+1.6,0.),(q('f4')+4.2,1.));bg=kf(t,(q('f3')+3,.35),(q('f4')+.8,1.0));dm=kf(t,(q('f4',1)-.3,0.),(q('f4',2)+1.,1.))
    G=cgal(P,kpp,cx,0,1.);im=splat(G)
    if dm>0: im=im+dmap(P,kpp,cx,0,dm)
    put(im);fb.use();add();ctx.blend_func=(moderngl.ONE,moderngl.ONE);i=int(s);GAS(fb,a=gtex(i),b=gtex(min(i+1,len(cl()[2])-1)),f=s-i,k=GK*gg,c=(cx,0),kpp=kpp)
    m1,m2,L2=alpha(SF['s1']);LENS(fb,m1=m1,m2=m2,c1=(-L2[2],0),c2=(-L2[3],0),c=(cx,0),kpp=kpp,k=ln,g=bg*.8,Rm=3000.)
    X=lambda z:960+(-z-cx)/kpp
    if t>q('f4',1)-.4 or 1:
        add();b=win(t,q('f4',2)-.1,q('g1')-.1,.5,.3);th=np.linspace(0,2*np.pi,160)
        for z,r in((L2[5],170),):
            if b: line(np.c_[X(z)+r/kpp*np.cos(th),540+r/kpp*np.sin(th)],np.array([.35,.6,1.3])*b*.8,2)
    finish(seed=t*24,expo=1.3)
    text('galaxies',X(L[4])-10,300,30,'i',(1,.86,.62),win(t,q('f2')+1.,q('f2',2)-.3)*0,'m')
    gx=X(SF.get('gz',0));a=win(t,q('f3')+.3,q('f4')-.1,.5,.4);text('hot gas: most of the ordinary matter',gx,820,32,'i',(1,.55,.62),a,'m')
    a=win(t,q('f4',2)-.1,q('g1')-.1,.5,.3)
    for z,r in((L2[5],170),): text('mass is concentrated here',X(z),540-r/kpp-22,30,'i',LB,a,'m')
    text('gas',gx,800,30,'i',(1,.55,.62),win(t,q('f4',1),q('g1')-.1,.5,.3),'m')
    cap('Simulation modeled on the Bullet Cluster. Pink: hot gas, seen in X-rays.',win(t,q('f2')+.4,q('f3')-.2),1020,27);cap('How the galaxies far behind are bent, calculated from the mass in this simulation',win(t,q('f4')+1.2,q('f4',1)-.1),1020,27)
    cap('On the left, our simple model leaves gas and mass overlapping. In the real cluster they are about 800,000 light-years apart.',win(t,q('f4',2)+.5,q('g1')-.1,.5,.3),62,27,tW)
    cap('Theories that change gravity are still being tested. Most still need some unseen matter to explain this cluster.',win(t,q('f5')-.2,q('g1')-.1),1020,27)
    a=win(t,q('f2',1)+.1,q('f3')-.1,.5,.4);text(f'{(L[1]-SF["t0"]):+,.0f} million years' if 0 else '',960,90,28,'i',tG,a,'m')
GK=float(SF.get('gk',1.))
# ---------- how much ----------
ORB=Pass('''uniform vec2 c;uniform float R,a;uniform vec3 A;uniform int k;uniform float s;
float h(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float n(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}
void main(){vec2 p=(gl_FragCoord.xy-vec2(c.x,1080.-c.y))/R;float r=length(p);if(r>1.6)discard;vec3 S=vec3(0);if(r<1.){float z=sqrt(1.-r*r);float d=0.;for(int i=0;i<18;i++){vec3 q=vec3(p,-z+2.*z*(float(i)+.5)/18.);vec3 w=q*2.6+s;float f=n(w)*.55+n(w*2.1)*.3+n(w*4.3)*.15;d+=smoothstep(.28,.8,f)*smoothstep(1.,.72,length(q))*z/9.;}S=A*(d*1.15+.25*pow(1.-z,3.));if(k==1){vec2 g=floor(p*46.+s);float hh=h(vec3(g,3.));S+=vec3(1.4,1.1,.7)*step(.955,hh)*exp(-dot(fract(p*46.+s)-.5,fract(p*46.+s)-.5)*18.)*smoothstep(1.,.8,r)*2.;}}
S+=A*.05*exp(-max(r-1.,0.)*7.)*step(1.,r);o=vec4(S*a,0);}''')
def s_g1(t):
    t0=q('g1');c=Cam((0,-50,0),(0,0,0),36,Z);put(splat(sky(c,.8)));fb.use();add();R=108;xs=330+np.arange(6)*252
    for i,x in enumerate(xs):
        a=float(ss(t0+(.4 if i==0 else 1.9+.33*i),t0+(1.2 if i==0 else 2.5+.33*i),t))
        if a>0: ORB(fb,c=(x,500),R=R,a=a,A=(1.,.52,.20) if i==0 else (.11,.26,1.),k=int(i==0),s=float(i*7.3+.12*t))
    finish(seed=t*24,expo=1.3);a=win(t,t0+.8,q('g2')-.05,.5,.3);b=win(t,t0+3.4,q('g2')-.05,.5,.3);text('ordinary matter',xs[0],690,32,'i',tAM,a,'m');text('stars, gas, planets, us',xs[0],732,26,'i',tG,a,'m');text('dark matter',(xs[1]+xs[5])/2,690,32,'i',LB,b,'m');text('by mass, across the whole universe',960,1000,26,'i',tG,b,'m')
_w=np.random.default_rng(91);WP=_w.uniform(-1,1,(900,3));WV=.8+.5*_w.random(900)
def s_g2(t):
    t0=q('g2');R=kf(t,(t0,470),(q('g2',2),330));cx,cy=960,540;c=Cam((0,-50,0),(0,0,0),36,Z);put(splat(sky(c,1.)));fb.use();add();BALL(fb,c=(cx,cy),l=(-.75,.5),R=float(R),rot=float(-1.2+.05*(t-t0)),A=(0,0,0),B=(0,0,0),kind=1,tx=EARTH)
    # a wind of dark matter: straight lines, straight through
    P=WP.copy();P[:,0]=np.mod(P[:,0]+1+.42*WV*(t-t0),2)-1;x=cx+P[:,0]*1150;y=cy+P[:,1]*620+P[:,0]*70;d=np.stack([np.stack([x-34,y-2],-1),np.stack([x-17,y-1],-1),np.stack([x,y],-1)],1);add();f=np.array([0,.4,1.])[None,:,None];k=win(t,t0+.1,q('g3')+1,.8,.1);line(d,np.array([.12,.27,1.1])*f*k*(.35+.65*np.clip(P[:,2:3]*.5+.5,0,1))[:,None],1.4);finish(seed=t*24,expo=1.2)
    cap('Speeds and numbers of particles are only for illustration.',win(t,t0+.6,q('g2',2)-.1),1020,26);cap('Dark matter inside the whole Earth: about 0.6 to 0.8 kg, from the pull measured near the Sun',win(t,q('g2',2)+.2,q('g2',2)+2.4),1020,27)
def plate(f):
    a=np.array(Image.open(f'plates/{f}.png').convert('RGB'),'f4')/255;a=np.where(a>.04045,((a+.055)/1.055)**2.4,a/12.92);t=ctx.texture(a.shape[1::-1],3,a[::-1].astype('f4').tobytes(),dtype='f4');t.filter=(moderngl.LINEAR,)*2;return t
_pl={}
def pt(f):
    if f not in _pl: _pl[f]=plate(f)
    return _pl[f]
PLT=Pass('''uniform sampler2D a,b;uniform vec3 ka,kb;uniform float z,g;uniform vec2 c;void main(){vec2 u=(uv-c)/z+c;vec3 A=texture(a,u).rgb,B=texture(b,u).rgb;o=vec4(pow(A,vec3(g))*ka+pow(B,vec3(g))*kb,1);}''')
def s_sugar(t):
    t0=q('g2',2)+2.6;u=t-t0;ctx.disable(moderngl.BLEND);p=pt('sugar');PLT(fb,a=p,b=p,ka=(1.25,1.2,1.12),kb=(0,0,0),z=float(1.02+.012*u),g=1.12,c=(.45,.45));finish(seed=t*24,expo=1.05,bk=.05);cap('Dark matter inside the whole Earth: about 0.6 to 0.8 kg',win(t,t0+.3,q('g3')-.05,.4,.3),70,28,tW)
def s_g3(t):
    u=t-q('g3');c=Cam(orb(kf(t,(q('g3'),60),(q('h1'),620)),.9+.03*u,.36),(0,0,0),36,Z);g=float(ss(q('g3',1)+.4,q('g3',2)+2.,t));img=gal(c,1,60+6*u,gain=1+.5*g,bg=1.3);img=halo(c,img,t,1.35*g);put(img);finish(seed=t*24,expo=1.4)
FLT=lambda:q('h2')+1.9
def s_h(t):
    u=t-q('h1',2)+1.;ctx.disable(moderngl.BLEND);f=t-FLT();fl=float(np.clip(f/.04,0,1)*np.exp(-max(f,0)/.55)) if f>0 else 0.;fl+=.10*float(f>0)*float(np.exp(-max(f,0)/2.));amb=kf(t,(q('h1')-.1,.0),(q('h1')+1.5,1.),(q('h2')+.2,.8),(FLT()-.1,.45),(FLT()+3.5,.8))
    PLT(fb,a=pt('tpc_a'),b=pt('tpc_b'),ka=np.array([2.3,1.25,.80])*.95*amb,kb=np.array([1.25,1.0,1.5])*fl,z=float(1.0+.011*u),g=2.0,c=(.5,.72))
    if fl>.004: fb.use();add();x,y=FP;dots([[x,y]],16+20*fl,np.array([4.,4.,8.])*min(fl*2,1.5),2);dots([[x,y]],150,np.array([.5,.45,1.6])*fl,2)
    finish(seed=t*24,expo=1.25,bk=.10);cap('The LZ detector, South Dakota: light sensors above a tank of liquid xenon (illustration)',win(t,q('h1',2)+.6,q('h2')-.2),1020,27,tW);cap('LZ, September 2026: one event. Known background noise had about a 1 in 200 chance of causing it.',win(t,q('h2')+.6,q('i1')-.2),1020,27,tW)
FP=(1010,430)
def s_end(t):
    u=t-q('i1');R=kf(t,(q('i1'),105),(q('i2'),420),(DUR,520));c=Cam(orb(R,.5+.03*u,.42),(0,0,0),36,Z);h=float(ss(q('i1',1)-.3,q('i1',1)+2,t));T=q('i2')+.5
    def off(P): r=np.hypot(P[:,0],P[:,1]);k=(t-T)/1.6*46;return 1-np.clip((k-(44-np.minimum(r,44)))/6,0,1)
    img=gal(c,1,40+6*u,gain=1+.6*h,bg=1.1,skyg=.9,sel=off if t>T else None);img=halo(c,img,t,1.35*h*(1+.25*float(ss(T,T+2.5,t))));put(img);finish(seed=t*24,expo=1.4,fade=1-float(ss(DUR-1.9,DUR-.2,t)))
    cap('Blue: dark matter, made visible',win(t,q('i3')+.3,DUR-1.2,.6,.6),1010,28)
SH=[(0,s_open),(q('a4')-.15,s_hold),(q('b1')-.35,s_sol1),(q('b2')-.2,s_earth),(q('b3')-.2,s_sol2),(q('c1')-.3,s_c1),(q('c2')-.2,s_c2),(q('c3')-.3,s_c3),(q('d1')-.2,s_d1),(q('d2')-.3,s_d2),(q('d3')-.2,s_d3),(q('d4')-.2,s_d4),(q('e1')-.4,s_e2),(q('e3')-.2,s_e3),(q('f1')-.3,s_f),(q('g1')-.3,s_g1),(q('g2')-.2,s_g2),(q('g2',2)+2.6,s_sugar),(q('g3')-.2,s_g3),(q('h1')-.25,s_h),(q('i1')-.3,s_end)]
XF=.45
_ft=ctx.texture((W,H),3)
def one(i,t): SH[i][1](t);flush();return read().astype('f4')
def frame(t):
    i=max(k for k,s in enumerate(SH) if t>=s[0]);d=t-SH[i][0]
    if i and d<XF:
        w=float(ss(0,XF,d));a=one(i-1,t);b=one(i,t);return np.clip(a*(1-w)+b*w+.5,0,255).astype('u1')
    SH[i][1](t);flush();return read()
