from kit import *
import json,sys
sm=lambda a,b,t:float(ss(a,b,t));TAU=2*np.pi
tB=(.55,.80,1.);tA=(1.,.68,.34)
def ev(s,f): return eval(s)
def head(n,s,a,b,t): # rule number + plain words
    k=win(t,a,b,.5,.4);blob(520,120,300,48,(0,0,0),.78*k);text(str(n),130,150,120,'cb',(1,1,1),k*.9,'m');text(s,205,138,48,'cb',(1,1,1),k)
def under(eq,k,sz=52,x=960):
    blob(x,985,190,30,(0,0,0),.8*k);eqn(eq,x,985,sz,(.90,.93,.98),k*.9)
E1=r'$\nabla\cdot\mathbf{E}=\rho/\varepsilon_0$';E2=r'$\nabla\cdot\mathbf{B}=0$';E3=r'$\nabla\times\mathbf{E}=-\,\partial\mathbf{B}/\partial t$';E4a=r'$\nabla\times\mathbf{B}=\mu_0\mathbf{J}$';E4=r'$\nabla\times\mathbf{B}=\mu_0\mathbf{J}+\mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$'
def ring(S,c,ax,R,amp,col,n=16,rot=0.,em=.8,th=.05,span=.8,hd=.2):
    """arrows circling axis ax (right-handed for amp>0); amp 0..1 sets length and thickness"""
    ax=np.asarray(ax,float);ax/=np.linalg.norm(ax);u=np.cross(ax,[0,0,1.] if abs(ax[2])<.9 else [1.,0,0]);u/=np.linalg.norm(u);v=np.cross(ax,u);a=np.arange(n)*TAU/n+rot;P=np.asarray(c,float)+R*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v);T=(-np.sin(a)[:,None]*u+np.cos(a)[:,None]*v)*(TAU*R/n*span*amp);S.arrows(P,T,col,th*(.45+.55*min(1,abs(amp))),hd,em,center=True)
def circ(c,ax,R,n=80):
    ax=np.asarray(ax,float);u=np.cross(ax,[0,0,1.] if abs(ax[2])<.9 else [1.,0,0]);u/=np.linalg.norm(u);v=np.cross(ax,u);a=np.linspace(0,TAU,n);return np.asarray(c,float)+R*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v)
def sign(S,p,r,s,cam=None): # plus or minus moulded on a ball, facing camera
    f=(cam.pos-np.asarray(p,float));f/=np.linalg.norm(f);u=np.cross([0,1.,0],f);u/=np.linalg.norm(u);v=np.cross(f,u);c=np.asarray(p)+f*r*.93;h=r*.42
    S.tube(np.stack([c-u*h,c-u*h*.3,c+u*h*.3,c+u*h]),r*.085,(1,1,1),1.2)
    if s>0:S.tube(np.stack([c-v*h,c-v*h*.3,c+v*h*.3,c+v*h]),r*.085,(1,1,1),1.2)
POS=np.array([1.,.20,.05]);NEG=np.array([.05,.28,.95])
def charge(S,p,r,s,cam,em=.55): S.ball(p,r,(POS if s>0 else NEG)*np.array([1,.45,.45] if s>0 else [.6,1,1]),em*.55,ro=.25,glow=0);sign(S,p,r,s,cam)
# ---------------------------------------------------------------- lab plates
JW,JG,JJ=(json.load(open(f'a/lab_{k}.json')) for k in 'wgj');MG=json.load(open('a/mag.json'))
MGP=Pass('uniform sampler2D a,b;uniform float m;uniform vec4 r;uniform vec3 v;uniform float w;void main(){vec2 q=(uv-.5)/v.z+v.xy;vec2 p=(q-r.xy)/(r.zw-r.xy);if(any(lessThan(p,vec2(0)))||any(greaterThan(p,vec2(1))))discard;vec2 e=smoothstep(vec2(0),vec2(.04),p)*smoothstep(vec2(1),vec2(.96),p);o=vec4(mix(texture(a,p).rgb,texture(b,p).rgb,m)*w,1)*e.x*e.y;}')
def flame(t,p,p2,v,a=1.):
    q=pv([p,p2],v);s=np.hypot(*(q[1]-q[0]))*.95;FLP(fb,c=tuple(q[0]),s=float(s),t=float(t),a=float(a));blob(q[0][0],q[0][1]-s*.4,s*1.3,s*1.3,np.array([1.,.5,.15])*.10*a)
def labw(t,v,k=1.,sp=0.,cn=1.): plates(['lab_w_c','lab_w_a','lab_w_sp'],[k*flick(t)*cn,.85*k,sp],v);flame(t,JW['fl'],JW['fl2'],v,cn)
def spark(p0,p1,t,v,k,seed,w=2.2):
    if k<.02:return
    a,b=pv([p0,p1],v);
    for j in range(3): bolt(a,b,seed*7+j,np.array([2.2,2.6,3.4])*k*(1 if j==0 else .45),w if j==0 else w*.6)
    m=(a+b)/2;L=np.hypot(*(b-a));dots(m[None],L*3,np.array([.5,.65,1.])*.7*k)
tS=q('a1',1)+3.1;tK=q('a1',2)+1.15
def kick(t): # ballistic swing of the hanging magnet, degrees (exaggerated)
    s=t-tK;return 0. if s<0 else 24*np.sin(TAU*s/2.6)*np.exp(-s*.28)
def s_a1(t,f):
    if t<q('a1',1)-.15:
        u=t/q('a1',1);labw(t,view(.5,.5,1.02+.07*u));return dict(fade=sm(.1,1.5,t))
    if t<q('a1',2)-.15:
        a=q('a1',1)-.15;u=(t-a)/6;v=view(.44,.42,1.03+.10*u);s=t-tS;on=[(0,.16),(.22,.10),(.36,.07)];k=max((np.exp(-(s-o)*16)*(1 if o==0 else .6) if s>=o else 0) for o,_ in on)
        plates(['lab_j_c','lab_j_a','lab_j_sp'],[flick(t),.85,1.5*k],v)
        ch=sm(a+.7,tS-.2,t)*(1-sm(tS,tS+.35,t)) # charge building on the ball: faint glow
        b=pv(JJ['jar'],v);r=np.random.default_rng(int(t*12));n=int(10*ch)
        for i in range(n):
            th=r.uniform(0,TAU);R=150*v[2];p=b+np.array([np.cos(th),np.sin(th)])*R*.72;bolt(p,p+np.array([np.cos(th),np.sin(th)])*r.uniform(8,26),int(r.integers(1e6)),np.array([.5,.7,1.3])*.8*ch,1.,.3,8)
        spark(JJ['jr'],JJ['dl'],t,v,k,int(t*24),3.);return {}
    a=q('a1',2)-.15;u=(t-a)/4;v=view(.5,.52,1.03+.05*u);plates(['lab_g_all'],[flick(t)],v);n=MG['n'];x=(kick(t)+28)/56*(n-1);i=int(np.clip(np.floor(x),0,n-2));add();MGP(fb,a=plate(f'mag_{i:02d}'),b=plate(f'mag_{i+1:02d}'),m=float(x-i),r=(MG['x0'],1-MG['y1'],MG['x1'],1-MG['y0']),v=v,w=float(flick(t)))
    text('swing exaggerated',80,1024,26,'i',tG,win(t,a+.8,q('a2')-.2)*.9);return {}
def s_a2(t,f):
    a=q('a2')-.15;b=q('a3',1,1)+.6;u=(t-a)/(b-a);v=view(.47,.47,1.10+.14*u);dk=1-.66*sm(q('a2',3),q('a2',3)+1.2,t);labw(t,v,dk,cn=1.)
    k=sm(q('a2',4)-.1,q('a2',4)+.6,t)*(1-sm(b-.4,b,t));text('310,740 kilometers per second',960,420,84,'cb',(1,.95,.86),k,'m',1);text('the speed Maxwell worked out from their measurements',960,480,34,'i',tW,k*.9,'m')
    k2=sm(q('a3')-.05,q('a3')+.5,t)*(1-sm(b-.4,b,t));text('314,858 kilometers per second',960,640,84,'cb',tA,k2,'m',1);text('the speed of light, from Fizeau\'s 1849 measurement, as Maxwell quoted it',960,700,34,'i',tW,k2*.9,'m')
    text('modern value for both: 299,792 kilometers per second',960,1010,27,'i',tG,k2*.9,'m')
    return dict(fade=1-sm(b-.35,b,t))
# ---------------------------------------------------------------- the shaken charge
def shake_scene(S,cam,t,M,R,th=np.linspace(.42,np.pi-.42,7),az=9,k=1.,hoop=True,dr=.30,rmax=None,rcam=None,ks=1.,hk=1.,ball=.17):
    """t in units with c=1. amber: exact field lines; blue: magnetic field round the axis on the mid-plane"""
    L=ph.lines(M,t,th,R,190);A=np.arange(az)*TAU/az+.13;rho,y=L[...,0],L[...,1];P=np.stack([rho[None]*np.cos(A)[:,None,None],np.broadcast_to(y,(az,)+y.shape),rho[None]*np.sin(A)[:,None,None]],-1).reshape(-1,190,3)
    s=np.linspace(0,R,190);tr=t-s;a=np.abs(M.a(tr));a=a/1.3*ks;e=(.10+1.1*np.clip(a,0,1.2))*np.clip((R-s)/(.18*R),0,1)*np.clip(s/.25,0,1)*k;r=(.009+.013*np.clip(a,0,1))*(1+R/22);r=r*np.clip((R-s)/(.1*R),0.02,1)
    S.tube(P,np.broadcast_to(r,(len(P),190)),eAM,np.where(e<.004,0,e)[None].repeat(len(P),0),k=5)
    if hoop:
        rs=np.arange(.6,rmax or R,dr);_,_,B=ph.fields(M,t,rs,np.zeros_like(rs)+1e-9);b=B*rs/1.3*ks*hk
        for r_,b_ in zip(rs,b):
            w=np.clip(abs(b_),0,1.1)*np.clip((R-r_)/(.15*R),0,1)*k
            if w<.05:continue
            S.tube(circ((0,0,0),(0,1.,0),r_,96),.010+.024*w,eCY,1.6*w,k=6);n=max(8,int(r_*5));an=np.arange(n)*TAU/n;pp=r_*np.stack([np.cos(an),0*an,np.sin(an)],1);ph_=np.stack([np.sin(an),0*an,-np.cos(an)],1)  # y x rho
            S.arrows(pp,ph_*np.sign(b_)*.20*(.5+.5*w),eCY,.075*w,.20,1.5*w,center=True)
    if ball:S.ball((0,float(M.y(np.array(t))),0),ball,POS,1.4*k,glow=1)
OS=ph.Osc(.09,1.55);TH5=np.linspace(.62,np.pi-.62,5);SK=ph.Shake()
def s_title(t,f):
    a=q('a3',1,1)+.55;b=q('b1')-.1;u=(t-a)/(b-a);S=Scene();c=Cam((3.*u-1.5,3.6,15.5-1.4*u),(0,.2,0),33);shake_scene(S,c,9+(t-a)*1.35,OS,8.5,TH5,8,k=.30,ks=3.6,dr=.42);S.draw(c,1.);dust(c,t);glow(c,(0,float(OS.y(np.array(9+(t-a)*1.35))),0),.9,eAM*.25)
    k=win(t,a+.35,b-.4,.8,.4);blob(960,490,300,70,(0,0,0),.88*k);text("Maxwell's Equations",960,490,132,'cb',(1,.96,.90),k,'m',1);blob(960,570,95,17,(0,0,0),.75*win(t,a+1.1,b-.4,.8,.4));text('What is light?',960,585,60,'cs',(.86,.90,.97),win(t,a+1.1,b-.4,.8,.4),'m')
    return dict(fade=sm(a,a+.5,t)*(1-sm(b-.35,b,t)))
# ---------------------------------------------------------------- fields
def s_b1(t,f):
    a=q('b1')-.1;b=q('b2')-.15;u=(t-a)/(b-a);S=Scene();c=Cam((2.4-2.6*u,3.0+.5*u,8.6-.3*u),(0,-.05,0),32)
    charge(S,(0,0,0),.42,1,c,.6);an=np.arange(16)*TAU/16
    for i,r in enumerate((.95,1.75,2.6,3.5)):
        g=sm(q('b1',1)+.15+.28*i,q('b1',1)+.9+.28*i,t);P=np.stack([r*np.cos(an+.12*i),0*an,r*np.sin(an+.12*i)],1);S.arrows(P,P/r*(.95**2*.72/r**2*g),eAM,.075*(.55+.45*.95/r),.22,.75)
    for el in(-.95,.95):
        g=sm(q('b1',1)+.9,q('b1',1)+1.7,t);n=8;an2=np.arange(n)*TAU/n+.2;D=np.stack([np.cos(el)*np.cos(an2),np.full(n,np.sin(el)),np.cos(el)*np.sin(an2)],1);S.arrows(D*.95,D*.72*g,eAM,.075,.22,.75);S.arrows(D*1.75,D*.72*(.95/1.75)**2*g,eAM,.06,.2,.75)
    # test charge: released at r0, exact repulsion law
    t0=q('b1',2)+.45;d=np.array([np.cos(-1.05),0,np.sin(1.05)*1.]);d=np.array([.62,0,.78]);d/=np.linalg.norm(d);r0=1.35;trel=q('b1',2)+2.0
    if t>t0:
        s=max(t-trel,0.);r=r0;v=0.;h=.01
        for _ in range(int(s/h)):v+=h*1.1/r**2;r+=h*v
        yy=1.2*(1-sm(t0,t0+.7,t));fa=1-sm(4.6,5.4,r)
        if fa>0:p=d*r+np.array([0,yy,0]);charge(S,p,.17*fa,1,c,.8);S.arrows(p[None]+d*.2,d*(.72*(.95/r)**2*1.6+.12)*sm(t0+.6,t0+1.1,t)*fa,(1.,.85,.6),.07,.2,1.1)
    S.draw(c,floor=-1.15,rf=.35);dust(c,t);glow(c,(0,0,0),1.2,POS*.22)
    text('electric field',960,170,78,'cb',tA,win(t,q('b1',3),b-.1,.5,.3),'m',1);text('arrows: the push on a plus charge',960,1015,28,'i',tG,win(t,q('b1',2)+.5,b-.1)*.9,'m')
    return dict(fade=sm(a,a+.4,t)*(1-sm(b-.3,b,t)))
_gx,_gz=np.meshgrid(np.arange(-5,6)*.78,np.arange(-3,4)*.78);_CP=np.stack([_gx.ravel(),0*_gx.ravel(),_gz.ravel()],1);_CP=_CP[~((abs(_CP[:,0])<1.5)&(abs(_CP[:,2])<.6))];_CB=ph.bar_B(_CP);_Ca=np.arctan2(_CB[:,2],_CB[:,0]);_CM=np.linalg.norm(_CB,axis=1);_C0=np.random.default_rng(3).uniform(-2.6,2.6,len(_CP))
def magnet(S,x0,x1,y=0,z=0,h=.26,d=.36,k=1.,ends=(0,1)):
    m=(x0+x1)/2;S.box((x0,y,z),(m-x0,0,0),d,h,STL*.9,0,0,.35);S.box((m,y,z),(x1-m,0,0),d,h,RED,.12,0,.3)
def s_b2(t,f):
    a=q('b2')-.15;b=q('b3')-.15;u=(t-a)/(b-a);S=Scene();c=Cam((-1.6+1.8*u,6.6-.3*u,6.4),(0,0,.25),33);magnet(S,-1.1,1.1,0,0,.24,.30)
    s=t-(q('b2',1)+.1);sw=sm(q('b2',2)-.1,q('b2',2)+.9,t);A=_Ca+_C0*(np.exp(-max(s,0)*1.9)*np.cos(max(s,0)*5.5) if s>0 else 1.)
    ap=np.clip((t-q('b2')-.3)*2.2-np.linalg.norm(_CP,axis=1)*.28,0,1);D=np.stack([np.cos(A),0*A,np.sin(A)],1);nz=1-sw
    if nz>.02:
        S.cyl(_CP-[0,.05,0],_CP-[0,.0,0],.30*ap*nz,BRA*.55,met=1,ro=.3);l=.24*ap*nz
        S.arrows(_CP+[0,.05,0],D*l[:,None],RED,.075*nz,.24,.7);S.arrows(_CP+[0,.05,0],-D*l[:,None],WHT,.075*nz,.24,.25)
    if sw>.02:
        L=np.clip((_CM/_CM.max())**.5*1.1,.12,.66);S.arrows(_CP+[0,.05,0],D*(L*sw)[:,None],eCY,.07,.2,1.0,center=True)
    S.draw(c,floor=-.30,rf=.35);dust(c,t);text('magnetic field',960,150,78,'cb',tB,win(t,q('b2',2)-.05,b-.1,.5,.3),'m',1);text('arrows: the way a compass points (longer means stronger, not to scale)',960,1020,28,'i',tG,win(t,q('b2',2)+.2,b-.1)*.9,'m')
    return dict(fade=sm(a,a+.3,t)*(1-sm(b-.3,b,t)))
def wave_row(S,x,E,ez=(0,0,1.),k=1.,hE=1.5,r=.05,em=.9,base=(0,0,0),colE=None,colB=None):
    P=np.stack([x,0*x,0*x],1)+np.array(base);S.arrows(P,np.stack([0*x,E*hE,0*x],1),eAM if colE is None else colE,r,.24,em*k);S.arrows(P,np.stack([0*x,0*x,E*hE],1),eCY if colB is None else colB,r,.24,em*k)
def s_b3(t,f):
    a=q('b3')-.15;b=q('c1')-.15;S=Scene();c=Cam((0,1.6,9),(0,.2,0),36);x=np.arange(-9,9.01,.28)
    for j,(y,z) in enumerate(((-1.6,-5),(1.2,-7),(-.2,-3))):wave_row(S,x,np.sin(1.3*x-2.2*(t-a)+j),k=.25,hE=1.,r=.03,base=(0,y,z))
    S.draw(c,.7,dim=.13)
    for i,(e,w_) in enumerate(((E1,'charges'),(E2,'magnets'),(E3,'changing magnetism'),(E4,'currents, and a missing piece'))):
        k=sm(a+.35+.38*i,a+.85+.38*i,t)*(1-sm(b-.35,b-.05,t));eqn(e,960,300+150*i,74,(1,.97,.92),k)
    text("Maxwell's equations",960,150,64,'cb',tW,win(t,q('b3',1),b-.05,.4,.3),'m',1)
    return dict(fade=sm(a,a+.3,t)*(1-sm(b-.3,b,t)))
# rule 1 : two charges
def _pair():
    d=1.55;out=[]
    for th in np.linspace(.35,np.pi-.12,8):
        p=np.array([-d+.4*np.cos(th),.4*np.sin(th)]);L=[p]
        for _ in range(4000):
            def F(p):
                r1=p-[-d,0];r2=p-[d,0];e=r1/np.linalg.norm(r1)**3-r2/np.linalg.norm(r2)**3;return e/np.linalg.norm(e)
            h=.02*max(1.,np.hypot(*p)/3);k1=F(p);p=p+h*F(p+.5*h*k1);L.append(p)
            if np.hypot(*(p-[d,0]))<.4 or abs(p).max()>70:break
        L=np.array(L);s=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))];sn=np.linspace(0,s[-1],int(np.clip(s[-1]/.07,110,500)));out.append((np.stack([np.interp(sn,s,L[:,0]),np.interp(sn,s,L[:,1])],1),s[-1]))
    return out
_PR=_pair()
def loops3(S,Ls,cam,col,t,k=1.,az=6,rot=0.,r=.016,em=.8,sp=.9,gap=1.1,grow=1.):
    """field lines (x,rho) revolved about x; cones slide along them"""
    A=np.arange(az)*TAU/az+rot;ca,sa=np.cos(A),np.sin(A);TP,TD,PP=[],[],[]
    for L,ln in Ls:
        P=np.stack([np.broadcast_to(L[:,0],(az,len(L))),L[:,1]*ca[:,None],L[:,1]*sa[:,None]],-1);n=len(L);m=max(3,int(n*grow));PP.append((P,grow))
        s=(np.arange(int(ln/gap)+1)*gap+t*sp)%ln;s=s[s<ln*grow];i=np.clip(s/ln*(n-1),0,n-2);j=i.astype(int);w=(i-j)[:,None];X=L[j]*(1-w)+L[j+1]*w;D=L[j+1]-L[j];D/=np.linalg.norm(D,axis=1,keepdims=True)+1e-9;fd=np.clip(np.minimum(s,ln-s)/.25,0,1)
        for c_,s_ in zip(ca,sa):TP.append(np.stack([X[:,0],X[:,1]*c_,X[:,1]*s_],1));TD.append(np.stack([D[:,0],D[:,1]*c_,D[:,1]*s_],1)*(.24*fd)[:,None])
    for P,g in PP:
        n=P.shape[1];mk=(np.linspace(0,1,n)<g).astype(float);S.tube(P,np.broadcast_to(r*np.maximum(mk,1e-5),P.shape[:2]),col,np.broadcast_to(em*k*mk,P.shape[:2]),k=5)
    if TP:S.arrows(np.concatenate(TP),np.concatenate(TD),col,.085,.24,em*1.5*k,center=True)
def s_c1(t,f):
    a=q('c1')-.15;b=q('c2')-.15;u=(t-a)/(b-a);S=Scene();c=Cam((-1.6+3.*u,2.6,10.4),(0,.1,0),34);g=sm(a+.5,q('c1',1)+1.7,t);loops3(S,_PR,c,eAM,t,az=7,rot=.25+.05*t,grow=max(g,.02));charge(S,(-1.55,0,0),.4,1,c);charge(S,(1.55,0,0),.4,-1,c);S.draw(c,1.);dust(c,t);glow(c,(-1.55,0,0),1.1,POS*.2);glow(c,(1.55,0,0),1.1,NEG*.3)
    head(1,'Electric arrows run from plus to minus',a+.2,b-.05,t);under(E1,win(t,a+.8,b-.05,.5,.3));return dict(fade=sm(a,a+.3,t)*(1-sm(b-.3,b,t)))
# rule 2 : closed loops from the exact flux function
from functools import lru_cache
import contourpy
@lru_cache(64)
def magloops(gi):
    g=gi*.05;Lm=1.25;mags=[(-Lm-g/2,-g/2),(g/2,Lm+g/2)] if gi else [(-Lm,Lm)];x=np.sinh(np.linspace(-1,1,440)*3.4)*1.3;r=np.linspace(.024,1,250)**2*20;R,Z=np.meshgrid(r,x,indexing='ij');Y=ph.psi(R,Z,mags,.34,44);out=[];mx=ph.psi(np.array([.33]),np.array([Lm*.5+g/2]),mags,.34,44)[0]
    cg=contourpy.contour_generator(x,r,Y)
    for lv in mx*np.array([.10,.17,.27,.42,.62]):
        for L in cg.lines(lv):
            if len(L)<12:continue
            closed=np.hypot(*(L[0]-L[-1]))<.05
            s=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))]
            if s[-1]<.8:continue
            # direction: inside the magnet the field runs S to N, +x (north on the right)
            i=np.argmin(L[:,1]);j=(i+1)%len(L);
            if L[j,0]-L[i-1,0]<0:L=L[::-1]
            s=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))];sn=np.linspace(0,s[-1],150);out.append((np.stack([np.interp(sn,s,L[:,0]),np.interp(sn,s,L[:,1])],1),s[-1]))
    return out
def s_c2(t,f):
    a=q('c2')-.15;b=q('c3')-.15;u=(t-a)/(b-a);S=Scene();c=Cam((1.9-3.4*u,2.7,10.6),(0,.1,0),34);t3=q('c2',3)+.55;gi=int(round(32*sm(t3,t3+1.5,t)));g=gi*.05
    # interpolate between tabulated gaps for smoothness
    x=32*sm(t3,t3+1.5,t);gi=int(np.floor(x+.5));g=gi*.05
    loops3(S,magloops(gi),c,eCY,t,az=6,rot=.5+.05*t,em=.85,sp=.8,gap=1.0,grow=max(sm(a+.3,q('c2',1)+1.5,t),.02))
    if gi==0:magnet(S,-1.25,1.25,0,0,.30,.30)
    else:magnet(S,-1.25-g/2,-g/2,0,0,.30,.30);magnet(S,g/2,1.25+g/2,0,0,.30,.30)
    S.draw(c,1.);dust(c,t)
    gk=max(sm(a+.3,q('c2',1)+1.5,t),.02)
    for L,ln in magloops(gi):  # the part of each loop that runs through the magnet, drawn over it
        ins=(L[:,1]<.30)&((abs(L[:,0])<1.25) if gi==0 else ((abs(L[:,0])>g/2)&(abs(L[:,0])<1.25+g/2)))
        for ii in np.split(np.where(ins)[0],np.where(np.diff(np.where(ins)[0])>1)[0]+1):
            if len(ii)>3:
                for an in(.6,2.4,4.2,5.6):p,_=c(np.stack([L[ii,0],L[ii,1]*np.cos(an),L[ii,1]*np.sin(an)],1));line(p,eCY*np.array([1.2,1.1,1])*.4*gk*sm(a+1.2,q('c2',1)+1.8,t),2.)
    if t>t3-.12 and t<t3+.35:
        k=np.exp(-abs(t-t3)*9);p,_=c(np.array([[0,.9,.3],[0,-.9,.3]]));line(np.linspace(p[0],p[1],12),np.array([2.,2.3,2.8])*k,3.)
    head(2,'Magnetic arrows only make loops',a+.2,b-.05,t);under(E2,win(t,a+.8,b-.05,.5,.3));k=win(t,t3+1.2,b-.05,.4,.3)
    for xx in(-1,1):
        for s_,w in((-1,'S'),(1,'N')):
            p,_=c(np.array([xx*(.625+g/2)+s_*.32,0,.31]));text(w,p[0],p[1]+12,36,'ib',(1,1,1),k*.95,'m')
    return dict(fade=sm(a,a+.3,t)*(1-sm(b-.3,b,t)))
# rule 3 / 4 pieces -------------------------------------------------
_hex=np.array([(0,0)]+[(.52*np.cos(k*TAU/6),.52*np.sin(k*TAU/6)) for k in range(6)])
def bundle(S,c,amp,col,H=2.2,s=1.,plates_=False): # field column along y
    P=np.stack([_hex[:,0]*s,0*_hex[:,0],_hex[:,1]*s],1)+np.asarray(c,float);S.arrows(P,(0,H*amp,0),col,.10*s,.30*s,1.0,center=True)
def coilwire(R,H,n,m=900): u=np.linspace(0,1,m);a=u*n*TAU;return np.stack([R*np.cos(a),H*(u-.5),R*np.sin(a)],1)
def rule3(S,x,t,s=1.,w=1.9):
    B=.60-.40*np.cos(w*t);dB=.40*w*np.sin(w*t);bundle(S,(x,0,0),B,eCY,2.4*s,s)
    for y,k in((-.75,.8),(0,1.),(.75,.8)):ring(S,(x,y*s,0),(0,1,0),1.45*s,-dB/.76*k,eAM,14,em=1.0,th=.075*s,hd=.24*s)
    return dB
def s_c3(t,f):
    a=q('c3')-.15;b=q('c4')-.15;u=(t-a)/(b-a);S=Scene();c=Cam((-2.4+3.8*u,3.0,7.4),(0,0,0),33);s=max(0,t-(q('c3',1)-.1));rule3(S,0,s if s<TAU/1.9*2 else s,1.)
    S.tube(coilwire(.86,2.3,7),.035,COP,0.,1.,.25,k=8);S.draw(c,floor=-1.45,rf=.4);dust(c,t);head(3,'Changing magnetism curls electric arrows around it',a+.2,b-.05,t);under(E3,win(t,a+.8,b-.05,.5,.3))
    k=win(t,q('c3',1)+.4,b-.05);p,_=c(np.array([[-1.9,.1,0],[1.9,.1,0]]));text('magnetic field, changing',p[0,0]-60,p[0,1],32,'im',tB,k,'r');text('electric field',p[1,0]+60,p[1,1],32,'im',tA,k);text('(loops: no charges needed)',p[1,0]+60,p[1,1]+40,27,'i',tG,k)
    return dict(fade=sm(a,a+.3,t)*(1-sm(b-.3,b,t)))
def s_c4(t,f):
    a=q('c4')-.15;b=q('d1')-.15;u=(t-a)/(b-a);S=Scene();c=Cam((2.2-3.4*u,2.7,7.6),(0,0,0),33);I=sm(q('c4',1)-.1,q('c4',1)+1.3,t);w=sm(q('c4',2)-.35,q('c4',2)+1.,t);m=1100;v=np.linspace(-1,1,m);y=v*3.4*(1-w)+v*1.25*w;an=v*7*TAU*w/2;R=.8*w
    C=np.stack([R*np.sin(an)*1.,y,R*np.cos(an)],1)  # w=1: right-handed with current upward ... checked by Biot-Savart below
    if w>0: # leads
        e=np.linspace(0,1,60)[1:,None];top=C[-1]+e*np.array([0,3.,0]);bot=C[0]-e[::-1]*np.array([0,3.,0]);C=np.concatenate([bot,C,top])
    S.tube(C,.055,COP,0,1.,.22,k=9);sl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];s=(np.arange(0,sl[-1],.62)+t*1.3)%sl[-1];Q=np.stack([np.interp(s,sl,C[:,k]) for k in range(3)],1);S.ball(Q,.066*I+1e-4,(1.,.62,.25),1.1*I,glow=1)
    D=C[:-1:6] if len(C)>400 else C
    if w<1:
        for y0 in(-1.05,0,1.05):
            for r_,n in((.8,12),(1.45,16)):ring(S,(0,y0,0),(0,1,0),r_,I*(1-w)*.8/r_,eCY,n,em=1.,th=.07,hd=.22)
    if w>0:
        P=np.array([(x,y_,0) for x in(0,) for y_ in np.linspace(-1.9,1.9,6)]+[(r_*np.cos(k*TAU/6+.3),y_,r_*np.sin(k*TAU/6+.3)) for r_ in(1.45,) for k in range(6) for y_ in(-1.3,0,1.3)]+[(.45*np.cos(k*TAU/5),y_,.45*np.sin(k*TAU/5)) for k in range(5) for y_ in(-1.,0,1.)]);B=ph.biot(C[::2],P,.05);n=np.linalg.norm(B,axis=1);L=np.clip((n/n.max())**.6,.12,1)*.72;S.arrows(P,B/n[:,None]*(L*w)[:,None],eCY,.075,.22,1.,center=True)
    S.draw(c,floor=-1.9,rf=.4);dust(c,t);head(4,'Flowing electricity curls magnetic arrows around it',a+.2,b-.05,t);under(E4a,win(t,a+.8,b-.05,.5,.3),52,1560)
    text('beads: electric current',1560,1050,26,'i',tG,win(t,q('c4',1)+.3,b-.05)*.8,'m')
    return dict(fade=sm(a,a+.3,t)*(1-sm(b-.3,b,t)))
# ------------------ the gap
def cap(S,c,t,Q_,I,ringgap,ringw=1.,x0=0.,L=5.,rp=1.25,gp=.85):
    """current runs left to right; Q_ 0..1 charge on plates"""
    for s in(-1,1):S.cyl((s*gp,0,0),(s*L,0,0),.075,COP,ro=.22);S.cyl((s*gp-.04,0,0),(s*gp+.04,0,0),rp,BRA,ro=.28)
    if I>.01:
        s=(np.arange(0,L-gp-.05,.42)+t*1.3)%(L-gp-.05)
        for sg in(-1,1):S.ball(np.stack([-L+s if sg<0 else gp+.1+s,0*s,0*s],1),.09*I,(1.,.62,.25),1.1*I,glow=1)
    P=np.array([(0,r*np.cos(k*TAU/n+.2),r*np.sin(k*TAU/n+.2)) for r,n in((0,1),(.5,6),(.98,12)) for k in range(n)]);S.arrows(P,((2*gp-.14)*Q_,0,0),eAM,.03+.05*Q_,.24,.9,center=True)
    n=12;aa=np.arange(n)*TAU/n
    for i,rr in enumerate((.55,1.0)):
        k=np.clip(Q_*3-i*.5,0,1)
        for sx in(-1,1):S.ball(np.stack([np.full(n,sx*(gp-.05*1)),rr*np.cos(aa),rr*np.sin(aa)],1),.055*k+1e-4,POS if sx<0 else NEG,1.2*k)
    for x in(-3.9,-2.9,-1.9,1.9,2.9,3.9):ring(S,(x,0,0),(1,0,0),1.62,ringw*I,eCY,16,em=1.,th=.075,hd=.24)
    for x in(-.42,.42) if ringgap>0 else ():ring(S,(x,0,0),(1,0,0),1.62,ringgap*I,eCY,16,em=1.1,th=.08,hd=.24)
def s_d(t,f):
    a=q('d1')-.15;b=q('e1')-.15;u=(t-a)/(b-a);S=Scene();z=sm(q('d1',3),q('d1',4)+1,t);z2=sm(q('d2',2),b,t);c=Cam((-3.4+4.0*sm(a,b,t),2.6-.5*z,10.6-2.6*z+1.6*z2),(0,0,0),33);t0=q('d1',1)+.3;I=sm(t0,t0+.8,t);Q_=np.clip((t-t0-.4)/(b-t0),0,1)*.98;Q_=.06*sm(t0,t0+2,t)+.92*np.clip((t-t0-1)/(b-t0-1),0,1)
    rg=sm(q('d2',2)+.1,q('d2',2)+1.6,t);cap(S,c,t,Q_*I,I,rg,sm(q('d1',2)-.2,q('d1',2)+.8,t));S.draw(c,floor=-1.95,rf=.4);dust(c,t)
    k=win(t,q('d1',3)+.2,q('d2',0)+.2,.4,.4);p,_=c(np.array([0,1.62,0]));text('?',p[0],p[1]-20,150,'cb',(1,1,1),k,'m')
    k=win(t,q('d2',1),b-.1);p,_=c(np.array([0,-1.62,0]));blob(p[0],p[1]+46,110,17,(0,0,0),.75*k);text('electric field, growing',p[0],p[1]+56,32,'im',tA,k,'m')
    head(4,'The missing piece',a+.2,b-.05,t);ka=win(t,a+.8,q('d2',2)+.1,.5,.3);under(E4a,ka);under(E4,win(t,q('d2',2)+.3,b-.05,.6,.3))
    k=win(t,q('d1',2),q('d1',3)+1.4);p,_=c(np.array([-3.4,1.62,0]));text('magnetic field',p[0],p[1]-26,32,'im',tB,k,'m');text('James Clerk Maxwell, 1860s',960,190,38,'ci',tW,win(t,q('d2')+.1,q('d2',2),.4,.4),'m')
    return dict(fade=sm(a,a+.3,t)*(1-sm(b-.3,b,t)))
def s_e1(t,f):
    a=q('e1')-.15;b=q('e2')-.15;u=(t-a)/(b-a);S=Scene();c=Cam((-.8+1.6*u,3.0,10.4),(0,-.1,0),33);w=1.9;t1=q('e1',1)-.1;t2=q('e1',2)-.1
    s=max(0,t-t1);rule3(S,-2.7,s,.95,w);s=max(0,t-t2);E=.60-.40*np.cos(w*s);dE=.40*w*np.sin(w*s);bundle(S,(2.7,0,0),E,eAM,2.28,.95)
    for y,k in((-.75,.8),(0,1.),(.75,.8)):ring(S,(2.7,y*.95,0),(0,1,0),1.45*.95,dE/.76*k,eCY,14,em=1.,th=.072,hd=.23)
    S.draw(c,floor=-1.45,rf=.4);dust(c,t);k=win(t,a+.3,b-.05);p,_=c(np.array([[-2.7,-1.5,0],[2.7,-1.5,0]]));text('3',p[0,0],210,96,'cb',(1,1,1),k*.9,'m');text('4',p[1,0],210,96,'cb',(1,1,1),k*.9,'m')
    text('changing magnetic field',p[0,0],880,34,'im',tB,win(t,t1+.1,b-.05),'m');text('makes electric arrows curl',p[0,0],926,34,'im',tA,win(t,t1+1.3,b-.05),'m');text('changing electric field',p[1,0],880,34,'im',tA,win(t,t2+.1,b-.05),'m');text('makes magnetic arrows curl',p[1,0],926,34,'im',tB,win(t,t2+1.4,b-.05),'m')
    return dict(fade=sm(a,a+.3,t)*(1-sm(b-.3,b,t)))
TSH=q('e2',0,1)-.75;SPD=1.0
def s_e2(t,f): # hero: one shake
    a=q('e2')-.15;b=q('e3',1)-.1;u=(t-a)/(b-a);S=Scene();c=Cam((1.2+1.2*u,2.6+1.6*u,7.6+5.4*sm(TSH,b,t)),(0,0,0),34);shake_scene(S,c,(t-TSH)*1.45 if t>TSH else -.01,SK,7.5,k=1.,dr=.36);S.draw(c,1.);dust(c,t);glow(c,(0,float(SK.y(np.array((t-TSH)*1.45))),0),.8,POS*.3)
    text('amber: electric field',80,980,30,'im',tA,win(t,a+.5,b-.1));text('blue: magnetic field',80,1024,30,'im',tB,win(t,TSH+.4,b-.1));text('calculated from the four equations',1840,1024,26,'i',tG,win(t,TSH+.4,b-.1)*.9,'r')
    return dict(fade=sm(a,a+.4,t)*(1-sm(b-.3,b,t)))
_PU=2.4
def prof(u): # the ripple a single shake sends out; u = distance behind the front, in shake lengths
    return np.where((u>0)&(u<1),3*np.sin(np.pi*u)**2*np.cos(np.pi*u)**2-np.sin(np.pi*u)**4,0.)*1.0
def arcg(S,c,ax,R,amp,col):
    """circulating arrow around ax: shows a curl"""
    if abs(amp)<.03:return
    ax=np.asarray(ax,float)*np.sign(amp);u=np.cross(ax,[0,0,1.] if abs(ax[2])<.9 else [1.,0,0]);u/=np.linalg.norm(u);v=np.cross(ax,u);an=np.linspace(.5,.5+TAU*.80,60);P=np.asarray(c,float)+R*(np.cos(an)[:,None]*u+np.sin(an)[:,None]*v);w=min(1.,abs(amp));S.tube(P,.035*w,col,1.6*w,k=7);T=-np.sin(an[-1])*u+np.cos(an[-1])*v;S.arrows(P[-1:],T[None]*.34*w,col,.13*w,.34,1.6*w)
def s_row(t,f):
    a=q('e3',1)-.1;b=q('e3',4)-.1;u=(t-a)/(b-a);S=Scene();lam=5.6;v=.75;xf=-1.2+v*(t-a);x=np.arange(-9,12.01,.36);E=prof((xf-x)/lam)
    c=Cam((xf-2.6+.4*u,2.5,7.4),(xf-1.1,.15,0),34);wave_row(S,x,E,hE=2.3,r=.062,em=1.0)
    S.tube(np.stack([np.linspace(-9,14,40),np.zeros(40),np.zeros(40)],1),.008,(.4,.45,.55),.12,k=4)
    # steepest place on the leading edge
    uu=np.linspace(0,.2,400);i=np.argmax(np.gradient(prof(uu),uu));xs=xf-uu[i]*lam;k1=sm(a+.8,a+1.5,t)*(1-sm(q('e3',2)-.1,q('e3',2)+.4,t));k2=sm(q('e3',2)-.1,q('e3',2)+.5,t)*(1-sm(b-.3,b,t))
    arcg(S,(xs,.42,0),(0,0,1),.40,-k1,eAM*np.array([1,1.3,1.5]));arcg(S,(xs,0,.42),(0,1,0),.40,k2,eCY*np.array([1.3,1.2,1]))
    S.draw(c,1.);dust(c,t,ctr=(xf,0,0));p,_=c(np.array([[xs,.42,0],[xs,0,.42]]))
    text('electric field uneven here: a curl',p[0,0]+80,p[0,1]-110,32,'im',tA,k1);text('so the magnetic field changes here',p[0,0]+80,p[0,1]-66,32,'im',tB,k1)
    text('magnetic field uneven here: a curl',p[0,0]+80,p[0,1]-110,32,'im',tB,k2);text('so the electric field changes here',p[0,0]+80,p[0,1]-66,32,'im',tA,k2)
    text('direction the ripple travels  →'.replace('→',''),1840,1024,26,'i',tG,win(t,a+.4,b-.1)*.0,'r');text('one line through the ripple, in slow motion',80,1024,26,'i',tG,win(t,a+.4,b-.1)*.9)
    return dict(fade=sm(a,a+.3,t)*(1-sm(b-.3,b,t)))
def s_e4(t,f):
    a=q('e3',4)-.1;b=q('f1')-.15;u=(t-a)/(b-a);S=Scene();tt_=3.0+(t-a)*1.05;R=min(tt_+1.2,11.5);z=sm(a,b,t);c=Cam((-2.4+5.2*z,4.2+2.8*z,14.+9.*z),(0,0,0),34);shake_scene(S,c,tt_,SK,R,k=1.,dr=.36,ks=1.+.25*u);S.draw(c,1.);dust(c,t,(14,8,14));glow(c,(0,0,0),.8,POS*.3)
    blob(960,990,150,20,(0,0,0),.8*win(t,q('e4',1)+.1,q('e4',2)+.6));text('the charge is at rest again',960,1000,32,'im',tW,win(t,q('e4',1)+.1,q('e4',2)+.6),'m')
    return dict(fade=sm(a,a+.35,t)*(1-sm(b-.35,b,t)))
# ---------------------------------------------------------------- two numbers
def s_f1(t,f):
    a=q('f1')-.15;b=q('f2')-.15;u=(t-a)/(b-a);S=Scene();c=Cam((-.5+1.*u,1.0,10.2),(0,.1,0),33);k1=sm(q('f1',3)-.2,q('f1',3)+.1,t);s=max(0,t-q('f1',3)+.1);s2=max(0,t-q('f1',4)+.1)
    ang=.42*(1-np.exp(-s*1.3)*np.cos(s*3.6))*(s>0)+.055;ax=-2.75;top=2.45;L=2.5;
    S.box((ax-1.3,top,0),(2.6,0,0),.07,.07,np.array([.16,.08,.04]),0,0,.4)
    for sg in(-1,1):p=np.array([ax+sg*.27+sg*L*np.sin(ang),top-L*np.cos(ang),0]);S.tube(np.linspace([ax+sg*.27,top,0],p,12),.010,(.8,.78,.7),.15);S.ball(p,.27,BRA,.0,1.,.18);charge_mark(S,p,.27,c,k1);S.arrows((p+np.array([sg*.36,0,0]))[None],np.array([sg*.75*k1*min(1,s),0,0]),eAM,.09,.28,1.)
    bx=2.75;d=.17*(1-np.exp(-s2*1.6)*np.cos(s2*5.))*(s2>0);y=np.linspace(-1,1,60);
    for sg in(-1,1):
        X=bx+sg*(.52-d*1.6*(1-y**2));P=np.stack([X,y*1.75+.35,0*y],1);S.tube(P,.055,COP,0,1.,.22,k=9);w=sm(q('f1',4)-.2,q('f1',4)+.2,t);sl=(np.arange(9)*.4+t*1.1)%3.5/3.5*2-1;S.ball(np.stack([np.interp(sl,y,X),sl*1.75+.35,0*sl],1),.075*w+1e-4,(1.,.62,.25),1.1*w,glow=1)
        S.arrows(np.array([[X[30]+sg*1.05,.35,0]]),np.array([-sg*.75*w*min(1,s2),0,0]),eCY,.09,.28,1.)
    for yy in(2.12,-1.42):S.box((bx-.8,yy,0),(1.6,0,0),.06,.12,np.array([.16,.08,.04]),0,0,.4)
    S.draw(c,floor=-1.5,rf=.45);dust(c,t);p,_=c(np.array([[ax,-1.2,0],[bx,-1.2,0]]));text('push between two charges',p[0,0],900,38,'im',tA,win(t,q('f1',3),b-.05),'m');text('pull between two currents',p[1,0],900,38,'im',tB,win(t,q('f1',4),b-.05),'m')
    return dict(fade=sm(a,a+.35,t)*(1-sm(b-.3,b,t)))
def charge_mark(S,p,r,cam,k):
    if k>.05:sign(S,p,r*(.98+.02*k),1,cam)
def s_f2(t,f):
    a=q('f2')-.15;b=q('f3')-.1;S=Scene();c=Cam((0,1.6,9),(0,.2,0),36);x=np.arange(-8,8.01,.28);z=sm(q('f2',2),q('f2',2)+1,t);wave_row(S,x,np.sin(1.25*x-3.2*(t-a)),k=.35+.5*z,hE=1.5,r=.045,base=(0,-2.5,-3.5));S.draw(c,1.,dim=.45+.5*z);dust(c,t)
    k=win(t,a+.15,q('f2',2)+.0,.4,.4);text('8,987,551,786',930,330,76,'im',tA,k,'r');text('strength of the electric push',930,378,28,'i',tG,k,'r');text('÷',960,330,70,'i',tW,k,'m');text('0.0000001',990,330,76,'im',tB,k);text('strength of the magnetic pull',990,378,28,'i',tG,k)
    k=win(t,q('f2',0)+1.1,q('f2',2)+0.,.4,.4);text('=  89,875,517,860,000,000',960,520,76,'im',tW,k,'m')
    k=win(t,q('f2',1)+.1,q('f2',2)+.0,.4,.4);text('square root',960,640,54,'ci',tW,k,'m')
    k=win(t,q('f2',2)+.5,b-.05,.5,.35);text('299,792,458',960,470,170,'cb',(1,.97,.92),k,'m',2);text('meters per second',960,550,50,'c',tW,k,'m');text('both strengths in standard units, modern values',960,1020,26,'i',tG,win(t,a+.4,b-.05)*.9,'m')
    return dict(fade=sm(a,a+.3,t)*(1-sm(b-.3,b,t)))
LT=json.load(open('a/let.json'))
def s_f3(t,f):
    a=q('f3')-.1;t2=q('f3',2)-.15;t4=q('f3',4)-.15;b=q('g1')-.15
    if t<t2:
        u=(t-a)/(t2-a);v=view(.45,.50,1.08+.10*u);labw(t,v,.75);k=win(t,q('f3',1)-.1,t2,.4,.25);blob(960,985,420,38,(0,0,0),.7*k);text('the charge was measured twice: by its electric push, and by its magnetic kick',960,1000,36,'im',tW,k,'m');return dict(fade=sm(a,a+.35,t)*(1-sm(t2-.2,t2,t)))
    if t<t4:
        S=Scene();x=np.arange(-14,14.01,.30);u=(t-t2)/(t4-t2);c=Cam((-6.+2.2*u,2.6,7.0),(.3,0,0),38);w=sm(q('f3',3)-.2,q('f3',3)+1.4,t);wave_row(S,x,np.sin(1.15*x-3.*(t-t2)),hE=1.35,r=.055,em=1.+.3*w);S.draw(c,1.);dust(c,t)
        text('light',960,175,110,'cb',(1,.97,.90),win(t,q('f3',3)-.1,t4-.1,.6,.3),'m',2);text('electric field',80,980,30,'im',tA,win(t,t2+.3,t4-.1));text('magnetic field',80,1024,30,'im',tB,win(t,t2+.3,t4-.1))
        return dict(fade=sm(t2,t2+.3,t)*(1-sm(t4-.25,t4,t)))
    u=(t-t4)/(b-t4);v=view(.49,.50,1.02+.10*u);fl=flick(t);plates(['let_c','let_a'],[.62*fl,.5],v);flame(t,LT['fl'],LT['fl2'],v);return dict(fade=sm(t4,t4+.4,t)*(1-sm(b-.4,b,t)))
# ---------------------------------------------------------------- Hertz
HW,HC=(json.load(open(f'a/hz_{k}.json')) for k in 'wc')
SPT=np.array([q('g1',1)+2.55+k*.62 for k in range(13)])
def sparkk(t): d=t-SPT[SPT<=t];return (float(np.exp(-d[-1]*9))*(1 if len(d)%3 else .85),len(d)) if len(d) else (0.,0)
def bproj(J,P): # Blender camera, full-frame coords
    C=J['C'];R=np.array(C['rot']);q_=(np.asarray(P,float)-np.array(C['loc']))@R;z=-q_[...,2];s=C['lens']/36.;return np.stack([.5+q_[...,0]/z*s,.5-q_[...,1]/z*s*16/9],-1),z
def s_hz(t,f):
    a=q('g1')-.15;t2=q('g1',2)+1.3;t3=q('g2')-.15;b=q('h1')-.15;k,n=sparkk(t)
    if t2<=t<t3:
        u=(t-t2)/(t3-t2);v=view(.52,.42,1.05+.30*u);plates(['hz_c_a','hz_c_s1','hz_c_s2'],[.42,.75*k,.9*k],v);spark(HC['r2'][0],HC['r2'][1],t,v,k,n*3+int(t*24)%3,2.2);text('no wires join the two sides',960,1010,30,'im',tW,win(t,t2+.5,t3-.1)*.9,'m');return dict(fade=sm(t2,t2+.15,t))
    u=(t-a)/(b-a);v=view(.50+.0*u,.49,1.02+.14*u);plates(['hz_w_a','hz_w_s1','hz_w_s2'],[.50,.85*k,.45*k],v)
    if t>=t3-.01: # ripple drawn as circles spreading from the spark at its height, slow motion
        c0=pv(HW['s1'],v);an=np.linspace(0,TAU,200)
        for j in range(10): # spherical ripples from the spark, seen from the near side of the hall
            r=(t-t3)*15+j*6.5-8.
            if r<1.5 or r>60:continue
            R_=r*HW['C']['lens']/36*1920*v[2]/max(71.8-.55*r,9);w=np.clip(1-r/60,0,1)**1.2*np.clip((r-1.5)/5,0,1)*sm(t3,t3+.5,t)*(1-sm(b-.5,b,t));P=np.stack([c0[0]+R_*np.cos(an),c0[1]+R_*np.sin(an)],1);col=(eCY*np.array([1.4,1.2,1]) if j%2 else eAM*1.25)
            [line(P,col*w*.012,g_*(1+R_/500)) for g_ in(60,52,45,38,32,26,21,16,12,8,5)];line(P,col*w*.35,1.5)
        text('ripples drawn in slow motion',80,1024,26,'i',tG,win(t,t3+.3,b-.2)*.9);text('radio',960,230,110,'cb',(1,.97,.90),win(t,q('g2',1)+.2,b-.2,.5,.3),'m',2)
    spark(HW['r1'][0],HW['r1'][1],t,v,k,n*3+int(t*24)%3,2.);spark(HW['r2'][0],HW['r2'][1],t,v,k*.5,n*3+1,1.2)
    text("Heinrich Hertz's experiment, reconstructed",960,1010,30,'im',tW,win(t,q('g1',1)-.1,t2-.2)*.9,'m')
    p=pv([HW['s1'],HW['s2']],v);k1=win(t,SPT[0]-.2,t2-.1);text('spark maker',p[0][0],p[0][1]-70,30,'im',tW,k1,'m');text('loop of wire',p[1][0]+20,p[1][1]-50,30,'im',tW,win(t,q('g1',2)-.1,t2-.1),'m')
    return dict(fade=sm(a,a+.5,t)*(1-sm(b-.35,b,t)) if t<t2-.12 or t>=t3 else 1-sm(t2-.12,t2,t))
# ---------------------------------------------------------------- spectrum
def specrgb(lam): # approximate colour of one wavelength (nm), linear
    g=lambda x,m,a,b:np.exp(-.5*((x-m)*(a if x<m else b))**2);X=1.056*g(lam,599.8,.0264,.0323)+.362*g(lam,442.,.0624,.0374)-.065*g(lam,501.1,.0490,.0382);Y=.821*g(lam,568.8,.0213,.0247)+.286*g(lam,530.9,.0613,.0322);Z=1.217*g(lam,437.,.0845,.0278)+.681*g(lam,459.,.0385,.0725)
    c=np.array([3.2406*X-1.5372*Y-.4986*Z,-.9689*X+1.8758*Y+.0415*Z,.0557*X-.2040*Y+1.0570*Z]);c=np.maximum(c-min(c.min(),0)*.6,0);return c/max(c.max(),.25)
FR=None
def lf(t): return float(kf(t,(q('h1',0),7.6),(q('h1',3)-.2,8.),(q('h1',3)+.6,8.),(q('h1',4)-.1,8.),(q('h1',4)+.9,9.39),(q('h2')-.1,9.39),(q('h2')+1.7,14.699),(q('h2',1)+.0,14.699),(q('h2',1)+.7,14.651),(q('h2',2),14.651),(q('h2',2)+.7,14.81),(q('h2',3)-.1,14.81),(q('h2',3)+1.4,19.),(q('h2',4)+3,19.)))
def fword(x):
    f=10**x
    for v,n in((1e18,'billion billion'),(1e15,'thousand trillion'),(1e12,'trillion'),(1e9,'billion'),(1e6,'million')):
        if f>=v*.9995:m=f/v;return (f'{m:.0f}' if m>=9.95 else f'{m:.1f}').replace('.0','')+' '+n
def lword(x):
    l=299792458/10**x
    return f'{l:.1f} meters'.replace('.0 ',' ') if l>=1 else f'{l*100:.0f} centimeters' if l>=.01 else f'{l*1000:.1f} millimeters' if l>=1e-3 else f'{l*1e6:.0f} micrometers' if l>=1e-6*1.5 else f'{l*1e9:.0f} nanometers' if l>=1e-9 else f'{l*1e9:.1f} nanometers' if l>=.95e-10 else f'{l*1e9:.2f} nanometers'
def s_h(t,f):
    a=q('h1')-.15;b=q('i1')-.15;x=lf(t);S=Scene();c=Cam((-3.2,2.5,8.6),(.4,.35,0),36);lam=6.5*10**(-(x-7.6)/11.4*1.05);k=TAU/lam;X=np.arange(-9,11.,min(.30,lam/7));E=np.sin(k*(X+4.5)-3.4*(t-a))
    vis=sm(14.60,14.645,x)*(1-sm(14.83,14.90,x));nm=299792458/10**x*1e9;C=specrgb(np.clip(nm,385,740))*.9+np.array([.03,.03+.06*np.exp(-((nm-600)/13)**2),.01+.05*sm(560,500,nm)]) if vis>0 else np.zeros(3);cE=eAM*(1-vis)+C*vis;cB=eCY*(1-vis)+C*vis;g=min(1.,lam/2.2+.35)
    wave_row(S,X,E,hE=1.15,r=.052*g,em=1.0+.5*vis,colE=cE,colB=cB,base=(0,.55,0));S.draw(c,floor=-1.,rf=.45,tint=tuple(1+vis*2.5*C));dust(c,t)
    al=sm(a+.2,a+1,t)*(1-sm(b-.4,b-.1,t));x0,x1=200,1720;y=890;U=lambda v:x0+(x1-x0)*(v-7.2)/(19.6-7.2);dkp=np.linspace(x0,x1,400);blob(960,y+20,460,42,(0,0,0),.65*al)
    fx=7.2+(dkp-x0)/(x1-x0)*12.4;col=np.array([specrgb(np.clip(299792458/10**v*1e9,380,750))*1.6 if 14.602<v<14.897 else np.array([.20,.24,.32]) for v in fx]);line(np.stack([dkp,np.full(400,y)],1),col*al,5.)
    # magnified visible slice
    px=np.array([U(x),y]);dots(px[None],26,np.array([1.,1.,1.])*.9*al);dots(px[None],9,np.array([3.,3.,3.])*al)
    for v,w in((8.,'radio'),(9.7,'Wi-Fi, microwaves'),(13.,'heat glow'),(14.75,'light'),(18.5,'X-rays')):text(w,U(v),y+58,30,'im',tW,al*(.55+.45*np.exp(-((v-x)/.8)**2)),'m')
    k_=al*sm(q('h1',3)-.3,q('h1',3)+.3,t);text(fword(x)+' wiggles a second',960,170,64,'cb',(1,.97,.92),k_,'m');text('one wiggle is '+lword(x)+' long',960,226,34,'i',tW,k_*.9,'m');text('wave slowed down, and its length squeezed to fit',960,1040,26,'i',tG,al*.9,'m')
    return dict(fade=sm(a,a+.35,t)*(1-sm(b-.35,b,t)))
# ---------------------------------------------------------------- star, night, ending
STARP=Pass('''uniform vec3 c;uniform float t,a;float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+1.),f.x),f.y),f.z);}
void main(){vec2 p=(gl_FragCoord.xy-vec2(c.x,1080.-c.y))/c.z;float r=length(p);vec3 k=vec3(0);float al=0.;if(r<1.){float z=sqrt(1.-r*r);vec3 n=vec3(p,z);n.xz=mat2(cos(t*.03),sin(t*.03),-sin(t*.03),cos(t*.03))*n.xz;float g=0.,w=.5;vec3 q=n*22.;for(int i=0;i<4;i++){g+=w*abs(vn(q+vec3(0,0,t*.25))*2.-1.);q*=2.03;w*=.5;}float m=vn(n*3.+5.);k=mix(vec3(.62,.22,.045),vec3(1.15,.55,.16),smoothstep(.12,.55,g))*(.35+.65*pow(z,.6))*(.82+.3*m);al=smoothstep(1.,.995,r);}
 k*=al;k+=vec3(1.5,.62,.18)*exp(-max(r-1.,0.)*7.)*.5*(1.-al)+vec3(.8,.35,.12)*exp(-max(r-1.,0.)*1.6)*.12*(1.-al);o=vec4(k,al)*a;}''')
_st=np.random.default_rng(12);SD=_st.normal(size=(5200,3));SD/=np.linalg.norm(SD,axis=1,keepdims=True);SM_=np.minimum(_st.pareto(1.25,5200)*.05+.03,2.2);SCo=np.array([[1,.75,.55],[1,.92,.82],[.95,.97,1],[.72,.83,1]])[_st.integers(0,4,5200)]
def stars(R,fc,k=1.,cx=960,cy=540):
    q_=SD@np.asarray(R).T;z=q_[:,2];o_=z>.15;x=cx+q_[o_,0]/z[o_]*fc;y=cy-q_[o_,1]/z[o_]*fc;m=SM_[o_];g=(x>-20)&(x<1940)&(y>-20)&(y<1100);dots(np.stack([x[g],y[g]],1),1.7+2.4*np.sqrt(m[g]),SCo[o_][g]*(np.minimum(m[g],1.4)*1.5*k)[:,None])
def rotm(a,b): return np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])@np.array([[1,0,0],[0,np.cos(b),-np.sin(b)],[0,np.sin(b),np.cos(b)]])
NT=json.load(open('a/night.json'))
NGT=Pass('uniform sampler2D a;uniform vec3 v;uniform float w;void main(){vec2 q=(uv-.5)/v.z+v.xy;vec4 c=texture(a,q);o=vec4(c.rgb*w,c.a);}')
SKY=Pass('uniform float k;float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);}void main(){vec2 p=uv*vec2(1.78,1.);float d=(p.x*.75-p.y*.66+.02)/1.;float n=0.,a=.5;vec2 q=p*3.;for(int i=0;i<5;i++){n+=a*vn(q);q=q*2.1+3.;a*=.5;}float m=exp(-pow(d*3.4+(n-.5)*.7,2.));float du=smoothstep(.42,.75,vn(p*5.+n*2.))*exp(-pow(d*9.,2.));vec3 c=mix(vec3(.020,.032,.070),vec3(.004,.007,.018),smoothstep(.1,.9,uv.y))+vec3(.055,.056,.070)*m*(.4+n)*(1.-.75*du);o=vec4(c*k,1);}')
def s_i1(t,f):
    a=q('i1')-.15;t1=q('i1',1)-.2;t2=q('i1',2)-.1;t3=q('i1',3)-.25;b=q('i2')-.15
    star=np.array([1290.,250.])
    if t<t1 or t>=t3:
        u=(t-a)/3 if t<t1 else (t-t3)/3.;v=view(.5,.5,1.03+.03*u) if t<t1 else view(.50,.50,1.10+.10*u);SKY(fb,k=1.);add();stars(rotm(.3,-.5),900,.8);s0=(star-[960,540])*(1. if t<t1 else 1.06+.10*u)+[960,540];g=1.+.08*np.sin(t*9)+.05*np.sin(t*14.3);dots(s0[None],46,np.array([1.,.85,.62])*.55*g);dots(s0[None],13,np.array([3.4,3.,2.4])*g);dots(s0[None],150,np.array([1.,.8,.55])*.045)
        if t>=t3: # last stretch of the wave, star to eye
            e=pv(NT['eye'],v);d=e-s0;L=np.hypot(*d);uu=np.linspace(0,1,420);n_=np.array([-d[1],d[0]])/L;hd=sm(t3+.1,t3+1.3,t);w=.9*np.clip((hd-uu)*14,0,1)*np.clip(uu*6,0,1)*(1-sm(b-.6,b-.1,t));am=4+11*uu;ph_=uu*L/21-(t-t3)*9
            for col,sg in((eAM*1.6,1.),(eCY*1.5,.45)):line(s0+d*uu[:,None]+n_*(am*sg*np.sin(ph_*1.))[:,None],col[None]*w[:,None],1.5)
            k=sm(t3+1.3,t3+1.7,t)*(1-sm(b-.6,b-.1,t));dots(e[None],30,np.array([1.,.8,.55])*.5*k)
        add();NGT(fb,a=plate('night'),v=v,w=1.9)
        text('wave not to scale',1840,1024,26,'i',tG,win(t,t3+.5,b-.2)*.9 if t>=t3 else 0,'r');return dict(fade=sm(a,a+.5,t) *(1-sm(t1-.25,t1,t)) if t<t1 else sm(t3,t3+.35,t)*(1-sm(b-.35,b,t)))
    if t<t2:
        u=(t-t1)/(t2-t1);stars(rotm(.9+.02*u,.2),900,.6);R=330+70*u;STARP(fb,c=(700-40*u,560,R),t=float(t),a=1.);add();S=Scene();cx,cy=700-40*u,560
        # a few shaken charges and the ripples leaving the surface (drawn far too large)
        for j in range(5):
            r=((t-t1)*170+j*150)%750;w=np.clip(1-r/750,0,1)*np.clip(r/60,0,1)*sm(t1+.6,t1+1.2,t);an=np.linspace(-1.25,1.25,120);rr=R*1.0+r;line(np.stack([cx+rr*np.cos(an),cy+rr*np.sin(an)],1),((eAM*1.2 if j%2 else eCY*1.2)*w*.7)[None]*np.cos(an*1.2)[:,None]**2,1.6)
        rg=np.random.default_rng(5)
        for j in range(26):
            an=rg.uniform(0,TAU);rad=R*np.sqrt(rg.uniform(0,.75));p=np.array([cx+rad*np.cos(an),cy+rad*np.sin(an)+13*np.sin(t*(7+2*rg.uniform())+j)]);k=sm(t1+.5+.03*j,t1+.9+.03*j,t);dots(p[None],11*k+.1,np.array([.2,.7,1.6])*1.6*k);dots(p[None],4*k+.1,np.array([2.,2.6,3.2])*k)
        text('charges, drawn far too large',80,1024,26,'i',tG,win(t,t1+.8,t2-.1)*.9);return dict(fade=sm(t1,t1+.3,t)*(1-sm(t2-.25,t2,t)))
    u=(t-t2)/(t3-t2);c=Cam((-7.4,1.5,3.6),(4.5,-.2,-.6),46);clear((.001,.0015,.004));S=Scene();x=np.arange(-9,30,.34);wave_row(S,x,np.sin(1.15*x-4.*(t-t2)),hE=1.05,r=.05,em=1.);S.draw(c,.25);
    r=np.random.default_rng(8);P=np.stack([r.uniform(-10,60,900)-((t-t2)*9),r.uniform(-16,16,900),r.uniform(-34,4,900)],1);P[:,0]=(P[:,0]+10)%70-10;P=P[np.hypot(P[:,1],P[:,2])>2.4];p,z=c(P);p2,_=c(P+[.5,0,0]);o_=z>1.
    for i in np.where(o_)[0]:
        if -50<p[i,0]<1970 and -50<p[i,1]<1130:line(np.linspace(p[i],p2[i]+[.6,0],4),np.array([.6,.75,1.])*min(1.2,7/z[i])*.8,.9)
    text('the nearest star after the Sun: 40 trillion kilometers',960,1010,32,'im',tW,win(t,t2+.4,t3-.1)*.95,'m');return dict(fade=sm(t2,t2+.3,t)*(1-sm(t3-.25,t3,t)))
def s_i2(t,f):
    a=q('i2')-.15;b=q('i3')-.15;u=(t-a)/(b-a);S=Scene();c=Cam((-3.4+3.6*u,3.4-.4*u,14.6-2.*u),(0,0,0),34);tt_=12+(t-a)*1.3;shake_scene(S,c,tt_,OS,9.5,TH5,8,k=.85,ks=3.6,dr=.42);S.draw(c,1.);dust(c,t);glow(c,(0,float(OS.y(np.array(tt_))),0),.9,POS*.3)
    k=win(t,q('i2',1)+.1,b-.1,.6,.3);blob(180,990,170,42,(0,0,0),.85*k);text('electric field',80,980,30,'im',tA,k);text('magnetic field',80,1024,30,'im',tB,k);return dict(fade=sm(a,a+.4,t)*(1-sm(b-.4,b,t)))
def s_i3(t,f):
    a=q('i3')-.15;b=DUR;u=(t-a)/(b-a);v=view(.40-.12*ss(0,1,u),.50+.0*u,1.12+.42*ss(0,1,u));cn=1-sm(q('i3',0,1)+1.6,q('i3',0,1)+2.3,t);labw(t,v,.95-.35*(1-cn),cn=max(cn,.0));k=win(t,q('i3',0,1)+.7,b-1.2,1.,.9)
    blob(960,1000,400,34,(0,0,0),.75*win(t,q('i3',0,1)+1.2,b-1.1,.6,.8));text('Light also arrives in packets called photons. That story is in The Photoelectric Effect.',960,1010,28,'i',tG,win(t,q('i3',0,1)+1.2,b-1.1,.6,.8)*.95,'m')
    return dict(fade=sm(a,a+.5,t)*(1-sm(b-1.3,b-.15,t)))
SH=[(0,s_a1),(q('a2')-.15,s_a2),(q('a3',1,1)+.6,s_title),(q('b1')-.1,s_b1),(q('b2')-.15,s_b2),(q('b3')-.15,s_b3),(q('c1')-.15,s_c1),(q('c2')-.15,s_c2),(q('c3')-.15,s_c3),(q('c4')-.15,s_c4),(q('d1')-.15,s_d),(q('e1')-.15,s_e1),(q('e2')-.15,s_e2),(q('e3',1)-.1,s_row),(q('e3',4)-.1,s_e4),(q('f1')-.15,s_f1),(q('f2')-.15,s_f2),(q('f3')-.1,s_f3),(q('g1')-.15,s_hz),(q('h1')-.15,s_h),(q('i1')-.15,s_i1),(q('i2')-.15,s_i2),(q('i3')-.15,s_i3)]
def frame(t):
    f=int(round(t*24));fn=[s for a,s in SH if t>=a-1e-6][-1];QT.clear();EQS.clear();clear();k=fn(t,f) or {};fa=k.get('fade',1.);finish(f,k.get('expo',1.),fa,k.get('bk',.085))
    for i,x in enumerate(QT):QT[i]=x[:6]+(x[6]*fa,)+x[7:]
    flush();eqflush(fa);return read()
