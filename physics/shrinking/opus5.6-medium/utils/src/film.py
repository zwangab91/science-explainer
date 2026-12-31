from gl3 import *
import os,json
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
FPS=24;TAU=2*np.pi
lg=np.log10
# ============ the journey: field width W(t) in metres. log-linear, eased
KW=[(0,.34),(2.2,.32),(5.6,.27),(7.0,4.2e-2),(7.5,3.6e-2),(8.9,4.6e-3),(9.5,4.0e-3),(10.35,5.2e-4),(10.7,4.6e-4),(12.4,8e-6),(12.8,5e-6),(18.4,5e-6),
 (18.9,.33),(25.4,.29),(32.6,.24),(35.7,5.6e-3),(43.4,3.4e-3),(45.0,9.2e-4),(53.2,3.9e-4),(58.4,5.2e-5),(62.9,3.4e-5),(66.2,1.2e-5),(69.5,7e-6),(77.2,1.15e-6),(79.2,6.4e-7),(82,4.6e-7),(86.4,2.4e-7),(89.0,6.2e-8),(94.0,4.2e-8),(96.2,7.5e-9),(99.6,5.6e-9),(102.2,2.2e-9),(104.6,6.4e-10),(114.4,4.4e-10),(118.2,5e-11),(119.8,4.0e-11),(122.4,5e-12),(125.8,3.6e-12),(128.4,5e-13),(131.6,3.2e-13),(135.2,2.6e-14),(136.4,1.75e-14),(147.9,1.3e-14),(150.2,3.6e-15),(164.6,2.7e-15),(170.4,6e-18),(176.2,3.4e-18),(181.5,2.6e-18),(188,5e-19),(195,4.4e-19),
 (239.9,4.4e-19),(241.0,6e-19),(246.0,.27),(253,.31)]
_t=np.array([k[0] for k in KW]);_l=lg(np.array([k[1] for k in KW]))
from scipy.interpolate import PchipInterpolator
_w=_new=PchipInterpolator(_t,_l)
# Pieces 8, 9 and 14 (seconds 32 to 40 and 56 to 60) of the finished film were drawn before the key at 45.0 s was changed from 5.6e-4 to 9.2e-4.
_old=PchipInterpolator(_t,np.where(_t==45.0,lg(5.6e-4),_l))
def curve(piece):
    global _w
    _w=_old if piece in(8,9,14) else _new
def Wt(t): return float(10**_w(np.clip(t,0,_t[-1])))
def bl(W,a,b): return float(ss(0,1,(lg(W)-lg(a))/(lg(b)-lg(a))))  # 0 at W=a, 1 at W=b
# ============ plates
PW=[.40/1.7**i for i in range(14)];PT=[]
_px,_py=np.meshgrid(np.linspace(-1,1,1920),np.linspace(-1,1,1080))
PLP=ctx.program(vertex_shader='#version 330\nin vec2 k;uniform vec4 m;out vec2 u;void main(){u=k*.5+.5;gl_Position=vec4(k*m.xy+m.zw,0,1);}',fragment_shader='''#version 330
in vec2 u;out vec4 o;uniform sampler2D a,b;uniform float f,ka,kb;uniform vec3 bg;void main(){vec4 A=texture(a,u),B=texture(b,u);vec2 q=min(u,1.-u);float e=f>.5?smoothstep(0.,.16,min(q.x,q.y)):1.;vec3 c=A.rgb*ka*vec3(1.05,.96,.90)+B.rgb*kb+0.*bg;o=vec4(c*e,A.a*e);}''')
plv=ctx.vertex_array(PLP,[(qk,'2f','k')])
def exr(p):
    import bpy
    b=bpy.data.images.load(os.path.abspath(p));b.colorspace_settings.name='Non-Color';w,h=b.size;a=np.empty(w*h*4,'f4');b.pixels.foreach_get(a);return a.reshape(h,w,4)
def pload():
    for i in range(14):
        f=f'cache/plate{i:02d}.npy'
        if not os.path.exists(f):
            if not os.path.exists(f'plates/p{i:02d}B.exr'): PT.append(None);continue
            np.save(f,np.stack([exr(f'plates/p{i:02d}{q}.exr') for q in 'AB']).astype('f2'))
        a=np.load(f);T=[]
        for q in a: x=ctx.texture((a.shape[2],a.shape[1]),4,q.tobytes(),dtype='f2');x.build_mipmaps();x.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);T.append(x)
        PT.append(T)
BG=Pass('''uniform float t,k;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}void main(){vec2 q=(uv-.5)*vec2(16./9.,1.);vec3 c=mix(vec3(.022,.030,.062),vec3(.004,.005,.014),smoothstep(0.,1.05,length(q-vec2(-.35,.2))));
for(int i=0;i<26;i++){float f=float(i);vec2 p=vec2(h(vec2(f,1.))-.5,h(vec2(f,2.))-.5)*vec2(2.1,1.2)*k+vec2(sin(t*.05+f),cos(t*.04+f*2.))*.012;float r=(.02+.05*h(vec2(f,3.)))*k;float d=length(q-p);float w=h(vec2(f,4.));c+=(w<.65?vec3(1,.55,.25):vec3(.35,.55,1))*(1.-smoothstep(r*.9,r,d))*(.6+.4*d/r)*.016*h(vec2(f,5.));}o=vec4(c,1);}''')
def plates(W,t,off):
    fb.use();ctx.disable(moderngl.BLEND);BG(fb,t=float(t),k=float((.4/W)**.12));add();fb.use()
    A=[i for i in range(14) if PT[i] is not None];s=[i for i in A if PW[i]*1.0>=W*.98] or [A[0]];i0=s[-1]
    ka=.50+.10*np.sin(t*.35);kb=.42+.08*np.sin(t*.27+1)
    for j,i in enumerate([i for i in A if i>=i0][:3]):
        k=PW[i]*1.15/W
        for n,x in zip('ab',PT[i]): x.use('ab'.index(n));PLP[n]='ab'.index(n)
        PLP['f']=float(j>0);PLP['ka']=float(ka);PLP['kb']=float(kb);PLP['m']=(k,k,off[0]/W*2,off[1]/W*2*16/9);plv.render(moderngl.TRIANGLE_STRIP,4)
# ============ cell + DNA world (nm)
class Lazy: pass
G=Lazy()
hs=np.array([.13,.14,.34]);OR=[1.,.40,.07];OB=[.95,.68,.30]
def dcol(d): d=np.asarray(d)[:,None];return np.where(d==0,hs,np.where(d==1,OR,OB))
CP={6:(.30,.33,.37),7:(.10,.24,.80),8:(.85,.12,.07),15:(1.,.45,.04),16:(.8,.7,.1),1:(.62,.65,.70)}
def load():
    pload();D=np.load('cache/dna.npz');E=np.load('cache/cell.npz')
    G.ec=np.array([CP[z] for z in D['Z']]);G.cc=np.where(D['isd'][:,None],np.where(D['bb'][:,None],OR,OB),hs)
    f=lambda p:(.24+.76*np.exp(-(np.linalg.norm(p-D['cen'],axis=1)/15)**2))[:,None]
    G.atoms=Sph(D['pos'],D['r'],G.cc);G.hi=Sph(D['hp'],D['hr'],dcol(D['hd'])*f(D['hp']));G.mid=Sph(D['mp'],D['mr'],dcol(D['md'])*f(D['mp']));G.far=Sph(D['far'],D['fr'],dcol(D['fd'])*.30);G.lnk=Sph(D['lp'],np.where(D['lc']==1,.36,.55),dcol(D['lc'])*f(D['lp']))
    G.apos=D['pos'];G.Z=D['Z']
    q=np.random.default_rng(1)
    v=lambda n,c,s:np.clip(np.array(c)*(1+q.normal(0,s,(n,1))),.01,1)
    G.bl=Sph(E['bl'],E['br'],v(len(E['bl']),(.55,.26,.42),.22));G.pores=Sph(E['pores'],52,v(2200,(.95,.62,.40),.1));G.on=Sph(E['on'],np.full(len(E['on']),2900.),v(len(E['on']),(.17,.075,.20),.2));
    G.mt=Sph(E['mt'],230,v(len(E['mt']),(.95,.33,.10),.1));G.vs=Sph(E['vs'],E['vr'],v(len(E['vs']),(.20,.55,.62),.2));G.rb=Sph(E['rb'],16,(.5,.5,.62));G.NC=E['NC'];G.NR=float(E['NR']);G.CC=E['CC'];G.kf=E['kf']
    G.cells=mesh(MEM,E['cv'],E['cn'],E['ci'].astype(float),E['cf']);G.flk=mesh(MSH,E['pv'],E['pn'],E['pc'],E['pf'])
    import trimesh;ic=trimesh.creation.icosphere(5);G.env=mesh(MEM,ic.vertices*G.NR+G.NC,ic.vertices,np.zeros(len(ic.vertices)),ic.faces)
def world(W,t):
    Wn=W*1e9;zc=300e3*bl(W,6.5e-5,2.6e-4)
    a=t*.05;am=float(ss(-4.15,-4.6,lg(W)));V=View(Wn,(0,0,zc),(.16*np.sin(a)+.05)*am,(.12*np.cos(a*.8)+.04)*am,.25*np.sin(a*.5)*am)
    sd=int(t*FPS)%64;cellk=1-bl(W,1.2e-5,7e-7) if W<1.2e-5 else 1;begin()
    if W>5e-5: V.set(MSH);MSH['ca']=(.60,.29,.18);MSH['cb']=(.72,.42,.29);MSH['seed']=float(sd);G.flk.render(moderngl.TRIANGLES)
    if W>7e-7:
        k=bl(W,7e-7,1.1e-6)
        for o,al in((G.bl,k),(G.pores,bl(W,3e-6,6e-6)),(G.on,1.),(G.mt,1.),(G.vs,1.),(G.rb,1.)):
            if o in(G.rb,) and W>6e-5: continue
            if al<=0: continue
            if al<1 or getattr(o,'al',1)<1: o.up(a=al);o.al=al
            o.draw(V,1.,sd)
    if W<1.5e-6:
        m=1-bl(W,1.3e-9,5e-9);cc=G.cc*(1-m)+G.ec*m;G.atoms.up(c=cc);G.atoms.draw(V,1.,sd)
        for o in([G.hi,G.lnk,G.mid,G.far] if W>9e-9 else [G.hi,G.lnk,G.mid] if W>2.5e-9 else [G.hi]): o.draw(V,1.,sd)
    warm=bl(W,2e-5,1.5e-4);dn=1-bl(W,3e-7,2e-6);mx=lambda a,b,k:tuple(np.array(a)*(1-k)+np.array(b)*k)
    bg=mx(mx((.045,.012,.020),(.05,.018,.012),warm),(.006,.008,.022),dn);b2=mx(mx((.16,.045,.05),(.30,.09,.05),warm),(.022,.026,.06),dn)
    shade(t,bg=bg,bg2=b2,kc=mx((1.5,1.15,.95),(1.75,1.6,1.35),dn),rc=mx((.9,.5,.5),(.35,.6,1.4),dn),fz=1.55+.4*bl(W,1.2e-7,3e-7)*(1-bl(W,1.1e-6,3e-6)),fd=1.0 if W<1e-6 else .8,amb=.32,spec=.22 if W<1e-6 else .3)
    if W>1.2e-6:
        fb.use();add();g1.use(0)
        for m_,c,al,ct in((G.cells,(1.,.42,.36),.62*bl(W,3e-6,1.4e-5)*(1-bl(W,9e-5,2.2e-4)),1.7),(G.env,(.80,.50,1.),.9*bl(W,1.2e-6,4e-6)*(1-bl(W,1e-4,2e-4)),1.)):
            if al>.01: V.set(MEM);MEM['g1']=0;MEM['col']=c;MEM['a']=al;MEM['ctr']=ct;MEM['lim']=.5;m_.render(moderngl.TRIANGLES)
        k=bl(W,5e-6,1.4e-5)*(1-bl(W,5e-5,9e-5))
        if k>.02:
            xy,d=V.px(G.kf);line(xy,np.array([1.,.75,.5])*.10*k*np.exp(-np.maximum(d-1.6,0))[...,None]*(d>.25)[...,None],1.)
    return V
# ============ electron cloud: sum of atomic densities projected on the view plane (Clementi-Raimondi exponents)
ZETA={1:[(1,1.0,1)],6:[(1,5.6727,2),(2,1.6083,2),(2,1.5679,2)],7:[(1,6.6651,2),(2,1.9237,2),(2,1.9170,3)],8:[(1,7.6579,2),(2,2.2458,2),(2,2.2266,4)],15:[(1,14.5578,2),(2,4.9125,2),(2,5.4,6),(3,1.8806,2),(3,1.6288,3)],16:[(1,15.5409,2),(2,5.2,2),(2,5.8,6),(3,2.1223,2),(3,1.8273,4)]}
A0=.0529177
from math import factorial
def rho(z,r): # e/nm^3
    x=r/A0;s=0
    for n,ze,o in ZETA[z]: s=s+o*(2*ze)**(2*n+1)/factorial(2*n)*x**(2*n-2)*np.exp(-2*ze*x)/(4*np.pi)
    return s/A0**3
LR=np.linspace(-7,0,256);SIG={}
for z in ZETA:
    u=np.sinh(np.linspace(0,12,3000));u=u/u[-1]*1.2;b=10**LR[:,None];y=rho(z,np.sqrt(b*b+u*u));SIG[z]=2*np.sum((y[:,1:]+y[:,:-1])/2*np.diff(u),1)
# check: integral of projected density gives the electron count
CHK={z:float(np.trapezoid(SIG[z]*2*np.pi*(10**LR)**2*np.log(10),LR)) for z in ZETA}
sgt=ctx.texture((256,6),1,np.stack([SIG[z] for z in (1,6,7,8,15,16)]).astype('f4').tobytes(),dtype='f4');sgt.filter=(moderngl.LINEAR,)*2;sgt.repeat_x=sgt.repeat_y=False
ct=ctx.texture((W,H),1,dtype='f4');cf=ctx.framebuffer([ct])
CL=ctx.program(vertex_shader='#version 330\nin vec2 k;in vec4 pr;uniform vec2 sc;out vec2 e;flat out float z;void main(){z=pr.w;e=k*.42;gl_Position=vec4((pr.xy+e)*sc,0,1);}',fragment_shader='#version 330\nin vec2 e;flat in float z;out vec4 o;uniform sampler2D s;uniform float w0;void main(){float r=max(length(e),1e-7);o=vec4(texture(s,vec2((log(r)/2.302585+7.)/7.*(255./256.)+.5/256.,(z+.5)/6.)).r*smoothstep(.42,.30,r)*w0);}')
CM=Pass('''uniform sampler2D c;uniform float ref,amp;uniform vec3 lo,hi;void main(){float x=texture(c,uv).r/ref;float v=pow(x,.55);v=v/(1.+.35*v);o=vec4((mix(lo,hi,smoothstep(.25,2.2,v))*v)*amp,0);}''')
clb=ctx.buffer(reserve=16*400,dynamic=True);cla=ctx.vertex_array(CL,[(qk,'2f','k'),(clb,'4f/i','pr')])
def cloud(W,t,amp,nbr=.5):
    Wn=W*1e9;V=View(Wn,(0,0,0),*angles(t));q=G.apos@V.R.T;d=np.linalg.norm(q,axis=1);i=np.where(d<.95)[0];i=i[d[i]>1e-6];zi=(1,6,7,8,15,16)
    cf.use();ctx.clear(0,0,0,0);ctx.enable(moderngl.BLEND);ctx.blend_func=(moderngl.ONE,moderngl.ONE);sgt.use(0);CL['s']=0;CL['sc']=(2/Wn,2/Wn*16/9)
    def go(P,w): clb.orphan();clb.write(np.asarray(P,'f4').tobytes());CL['w0']=w;cla.render(moderngl.TRIANGLE_STRIP,4,instances=len(P))
    go([[0,0,0,1]],1.)
    P=[[q[j,0],q[j,1],0,zi.index(G.Z[j])] for j in i if q[j,2]<.5][:399]
    if nbr>0 and len(P): go(P,nbr)
    add();fb.use();ref=np.interp(lg(min(max(.17*Wn,1e-7),1)),LR,SIG[6]);k=1-bl(W,6e-13,2e-10);ref=ref*3.2;CM(fb,c=ct,ref=float(ref),amp=float(amp),lo=(.05,.22,.75),hi=(.55,.85,1.15))
def angles(t): a=t*.05;return .16*np.sin(a)+.05,.12*np.cos(a*.8)+.04,.25*np.sin(a*.5)
# ============ nucleus (fm). 12 nucleons, point rms radius 2.33 fm, radius .84 fm each
def _pack(sd):
    rn=np.random.default_rng(sd);N=rn.normal(0,1.2,(12,3))
    for _ in range(900):
        d=N[:,None]-N[None];L=np.linalg.norm(d,axis=2)+np.eye(12)*9;N+=.05*(d/L[...,None]*np.maximum(1.95-L,0)[...,None]).sum(1);N-=N.mean(0);N*=1+.05*(2.33/np.sqrt((N**2).sum(1).mean())-1)
    return N
NP=min((_pack(k) for k in range(60)),key=lambda N:np.linalg.norm(N,axis=1).max());rn=np.random.default_rng(7)
isp=np.zeros(12,bool);o_=np.argsort(-NP[:,2]);PI=o_[0];_D=np.linalg.norm(NP[:,None]-NP[None],axis=2);_b=None
for _ in range(3000):
    c_=np.r_[PI,rn.permutation([i for i in range(12) if i!=PI])[:5]];m_=np.zeros(12,bool);m_[c_]=True;e_=(1/(_D[np.ix_(m_,m_)]+np.eye(6)*99)).sum()+(1/(_D[np.ix_(~m_,~m_)]+np.eye(6)*99)).sum()
    if _b is None or e_<_b: _b=e_;isp=m_;NPH=rn.uniform(0,6.28,(12,3,2))
def nucl(t): return NP+.13*np.sin(t*1.7*np.array([1.,1.31])+NPH).sum(-1)
nuS=None
def quarks(t): # fm, relative to the proton; slow stand-in motion, rms about .5 fm from the centre
    a=t*.9;P=np.array([[.46*np.sin(a*1.+k*2.1)+.16*np.sin(a*2.3+k),.44*np.cos(a*1.17+k*2.1)+.14*np.sin(a*1.9+k*3),.34*np.sin(a*.8+k*1.3)] for k in range(3)]);return P-P.mean(0)
def nuc_center(W,t):
    kq=1-bl(W,9e-16,2.6e-15);kp=1-bl(W,3.8e-15,1.15e-14);return nucl(t)[PI]*kp+kq*quarks(t)[0]
VOL=Pass(DITH+'''uniform mat3 R;uniform vec3 C;uniform float w,t,amp;uniform vec3 q0,q1,q2;
float h(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}
float seg(vec3 p,vec3 b){float k=clamp(dot(p,b)/dot(b,b),0.,1.);return length(p-b*k);}
void main(){vec3 d=normalize(vec3((uv-.5)*vec2(1,9./16.),-1.6));vec3 ro=vec3(0,0,1.6)*w;d=d*R;ro=ro*R+C;float b=dot(ro,d),c=dot(ro,ro)-1.44;float D=b*b-c;if(D<0.){o=vec4(0);return;}float t0=max(-b-sqrt(D),0.),t1=-b+sqrt(D);if(t1<0.){o=vec4(0);return;}float dt=(t1-t0)/22.;float s=t0+dt*ign(gl_FragCoord.xy+t*133.);vec3 a=vec3(0);
for(int i=0;i<22;i++){vec3 p=ro+d*s;float r=length(p);float e=exp(-pow(r/.80,4.));vec3 z=p*4.6+vec3(0,0,t*.55);float f=n(z+1.6*n(z*.7+t*.3));f=smoothstep(.48,.86,f);float y=exp(-pow(min(seg(p,q0),min(seg(p,q1),seg(p,q2)))/.16,2.));
a+=(vec3(.95,.24,.42)*f*1.0+vec3(.50,.16,.72)*.16+vec3(1.,.55,.22)*y*1.1)*e*dt;s+=dt;}o=vec4(a*amp,0);}''')
hv=tex(960,540);hvf=ctx.framebuffer([hv])
def ring(c,R,col,a=1.,wd=1.2,dash=0):
    if R<3 or R>6000: return
    n=int(np.clip(R*1.2,90,900));an=np.linspace(0,TAU,n+1);p=c+R*np.stack([np.cos(an),np.sin(an)],1)
    if dash:
        m=max(int(TAU*R/dash),8)
        for k in range(m):
            u=np.linspace(k*TAU/m,(k+.5)*TAU/m,6);line(c+R*np.stack([np.cos(u),np.sin(u)],1),np.array(col)*a,wd)
    else: line(p,np.array(col)*a,wd)
NAMES={0:'10 centimeters',1:'1 centimeter',2:'1 millimeter',3:'0.1 millimeter',4:'0.01 millimeter',5:'1 micrometer',6:'0.1 micrometer',7:'10 nanometers',8:'1 nanometer',9:'0.1 nanometer',10:'0.01 nanometer',11:'1 picometer',12:'0.1 picometer',13:'10 femtometers',14:'1 femtometer',15:'0.1 femtometer',16:'0.01 femtometer'}
def pten(e,x,y,sz,col,a,anc='l',f='i',unit=' m'):
    """10^e m with a raised exponent"""
    s1,s2=f'10',f'−{abs(e)}';w1=font(F[f] and f,sz).getlength(s1);w2=font(f,int(sz*.66)).getlength(s2);w3=font(f,sz).getlength(unit);w_=w1+w2+w3+3;x0=x-(0 if anc=='l' else w_/2 if anc=='m' else w_)
    text(s1,x0,y,sz,f,col,a);text(s2,x0+w1+2,y-sz*.38,int(sz*.66),f,col,a);text(unit,x0+w1+w2+3,y,sz,f,col,a);return w_
def rname(n,x,y,sz,col,a,anc='l',f='i'):
    if n in NAMES: text(NAMES[n],x,y,sz,f,col,a,anc)
    else: pten(-(n+1),x,y,sz,col,a,anc,f)
def small(W,t,rk=1.,ex=1.):
    """atom cloud down to the quark. W in metres"""
    fb.use();ctx.disable(moderngl.BLEND);ident0();add();c=np.array([960.,540.])
    af=.85*bl(W,1.2e-14,3e-12)**.6*.9+.0
    if W>4e-15: cloud(W,t,(.10+.90*bl(W,4e-12,2.6e-10))*max(af,.0)*(1 if W>3e-12 else .75),.07+.43*bl(W,6e-10,1.0e-9))
    Wf=W*1e15;N=nucl(t);C0=nuc_center(W,t) if W<2e-14 else np.zeros(3)
    if W<8e-12: 
        V=View(Wf,C0,*angles(t))
        rpx=2.9/Wf*1920
        k=1-ss(14,60,rpx);g=min(1.,(rpx/1.4)**1.2)
        if k>0: p=V.px(np.zeros(3))[0];dots(p[None],26+rpx*3.2,np.array([1.,.42,.16])*.30*g*k);dots(p[None],5+rpx*1.5,np.array([1.,.86,.66])*1.9*g*k)
        kn=ss(10,40,rpx);ki=1-bl(W,3.9e-15,6.0e-15)  # proton shell opens
        if kn>0 and W>2.2e-16:
            al=np.full(12,float(kn));al[PI]*=1-ki;dl=bl(W,4.4e-15,8.5e-15);al[np.arange(12)!=PI]*=dl
            col=np.where(isp[:,None],[1.,.30,.12],[.22,.30,.52])
            if al.max()>.01:
                global nuS
                if nuS is None: nuS=Sph(N,.84,col)
                nuS.up(p=N,c=col,a=al);begin();nuS.draw(V,1.,int(t*FPS)%64,1.)
                ctx.disable(moderngl.DEPTH_TEST);AO(ao_f,g1=g1,rad=.05,seed=float(int(t*30)%64));ABL(ao2f,a=ao_t,g1=g1,d=(1/aow,0.));ABL(ao_f,a=ao2,g1=g1,d=(0.,1/aoh));NSH(hd2f,g0=g0,g1=g1,ao=ao_t,b=hdr,t=float(t));ident(fb,s=hd2);fb.use();add()
        if ki>0:
            amp=ki*(.12+.88*bl(W,3e-16,2.4e-15))*bl(W,4e-18,1.5e-16);Q=quarks(t);Pc=N[PI]
            if amp>.004:
                ctx.disable(moderngl.BLEND);VOL(hvf,R=V.R,C=C0-Pc,w=Wf,t=float(t),amp=float(amp*.40),q0=Q[0],q1=Q[1],q2=Q[2]);add();fb.use();ADDP(fb,s=hv)
            cols=np.array([[1.,.22,.16],[.20,1.,.35],[.25,.45,1.]])
            tr=np.linspace(0,.55,14)
            for i in range(3):
                P=np.array([quarks(t-u)[i]+N[PI] for u in tr]);xy,d=V.px(P);e=ki*(1. if i==0 else 1.)
                if abs(xy[0]-960).max()<4000:
                    if W>4e-16: line(xy,cols[i]*(.5*(1-tr/.55)**2)[:,None]*e*bl(W,4e-16,1.2e-15),2.2)
                    sz=1.;dots(xy[:1],46*sz,cols[i]*.55*e);dots(xy[:1],11*sz,(np.array([1.,1,1])*.6+cols[i]*.5)*2.4*e)
    # scale rings, true size
    if rk>0 and W<3e-10:
        n0=int(np.floor(-lg(W)))
        for e in range(n0-1,n0+3):
            R=10.**-e/2/W*1920;a=float(ss(60,210,R)*(1-ss(520,760,R)))*rk*(1-bl(W,1.6e-15,2.2e-15)*(1-bl(W,1.9e-14,2.4e-14)))*(1-bl(W,6e-11,3e-10))
            if a>.01: ring(c,R,(.40,.62,1.),a*.34,1.);u=c+R*np.array([.7071,-.7071]);rname(e-1,u[0]+14,u[1]-8,22,(.55,.70,.95),a*.8*ex)
ident0=lambda:ctx.clear(.0045,.006,.015,0)
NSH=Pass('''uniform sampler2D g0,g1,ao,b;uniform float t;float n(vec3 p){return sin(p.x*7.+t*1.3+2.*sin(p.y*5.-t))*sin(p.y*8.-t*.9+2.*sin(p.z*6.+t*.7))*sin(p.z*7.+t);}
void main(){vec4 g=texelFetch(g1,ivec2(gl_FragCoord.xy),0);vec3 B=texelFetch(b,ivec2(gl_FragCoord.xy),0).rgb;if(g.w<=0.){o=vec4(B,1);return;}vec4 a4=texelFetch(g0,ivec2(gl_FragCoord.xy),0);vec3 a=a4.rgb;float A=texture(ao,uv).r;vec3 v=normalize(vec3(-(uv.x-.5)/1.6,-(uv.y-.5)*.35,1.));float f=max(dot(g.xyz,v),0.);float d=clamp(dot(g.xyz,normalize(vec3(-.5,.65,.6)))*.6+.4,0.,1.);
vec3 c=a*(.10+1.25*d*d)*mix(.25,1.,A)*(1.+.10*n(g.xyz*.45))+a*pow(1.-f,2.)*.9+vec3(1.,.85,.7)*pow(f,7.)*.05;float e=exp(-max(g.w-1.55,0.)*1.3);o=vec4(mix(B,c*e,a4.a),1);}''')
ADDP=Pass('uniform sampler2D s;void main(){o=vec4(texture(s,uv).rgb,0);}')
MIXP=Pass('uniform sampler2D s;uniform float k;void main(){o=vec4(texture(s,uv).rgb*k,k);}')
hd3=tex(W,H);hd3f=ctx.framebuffer([hd3])
def scene(W,t,ex=1.):
    """draw the world at field width W (metres)"""
    kp=bl(W,2.7e-4,3.5e-4);kc=1-bl(W,5.6e-10,1.15e-9)
    if kc<1 and kp<1: world(W,t)
    if kc>0:
        if kc<1: ident(hd3f,s=hdr)
        small(W,t,ex=ex)
        if kc<1: MIXP(fb,s=hd3,k=float(1-kc))
    if kp>0:
        if kp<1: ctx.disable(moderngl.BLEND);ident(hd3f,s=hdr)
        u=bl(W,.05,.3);plates(W,t,(-.050*u,.024*u))
        if kp<1: add();MIXP(fb,s=hd3,k=float(1-kp))
        else: pass
# ============ HUD
def shadeL(a): 
    v=np.array([[[0,0],[620,0]],[[0,1080],[620,1080]]],float);al=np.array([a,0.]);fill(v[0],v[1],(0,0,0),al)
def hud(W,a,t):
    if a<=.003:return
    n=-1-lg(W/5);x=92;sp=64;fb.use();add()
    for k in range(int(n)-6,int(n)+8):
        if k<0 or k>34: continue
        y=540+(k-n)*sp;f=max(0,1-(abs(y-540)/350)**2)*a
        if f<=0: continue
        h=np.exp(-((k-n)/.42)**2);col=np.array([1.,.62,.22])*(1.6*h)+np.array([.5,.62,.85])*.42*(1-h);line(np.array([[x,y],[x+58,y]]),col*f,1.6+1.8*h);rname(k,x+76,y+8,23,np.array(tW)*(1-h)+np.array(tAM)*h,f*(.72+.28*h))
        if 0<k<=34 : line(np.array([[x,y-sp],[x,y]]),np.array([.5,.62,.85])*.30*f,1.3);line(np.array([[x+58,y-sp],[x+58,y]]),np.array([.5,.62,.85])*.30*f,1.3)
    dots([[x+29,540]],34,np.array([1.,.55,.18])*.5*a);dots([[x+29,540]],9,np.array([1.,.85,.6])*2*a)
def sbar(W,a):
    if a<=.003:return
    e=np.floor(lg(W*.30));L=10**e/W*1920;x1=1828;y=1000;fb.use();add();c=np.array([.8,.86,1.])*.75*a;line(np.array([[x1-L,y],[x1,y]]),c,1.6);line(np.array([[x1-L,y-9],[x1-L,y+9]]),c,1.3);line(np.array([[x1,y-9],[x1,y+9]]),c,1.3);rname(int(-e)-1,x1-L/2 if L>260 else x1,y-18,24,tW,a*.9,'m' if L>260 else 'r')
def lab(s,xy,to,a,col=tW,sz=30):
    if a<=.003:return
    fb.use();add();xy=np.asarray(xy,float);to=np.asarray(to,float);line(np.linspace(to,xy,4),np.array([.8,.86,1.])*.55*a,1.2);dots(xy[None],5,np.array([1.,1,1])*a);an='l' if to[0]>=xy[0] else 'r';text(s,to[0]+(12 if an=='l' else -12),to[1]+10,sz,'im',col,a,an)

PORE=(.1321,.0607)
LD=(0,0,0)
LH=(0,0,0)
NI=int([i for i in o_ if not isp[i]][0])

def pickl(t=91.):
    global LD,LH
    D=np.load('cache/dna.npz');v=View(Wt(t)*1e9,(0,0,0),*angles(t));xy,d=v.px(D['pos'])
    for nm,g,p in(('LD',True,(905,430)),('LH',False,(1090,760))):
        m=D['isd']==g;e=np.hypot(*(xy[m]-np.array(p)).T)+ (d[m]-d[m].min())*400;globals()[nm]=tuple(D['pos'][m][np.argmin(e)])
