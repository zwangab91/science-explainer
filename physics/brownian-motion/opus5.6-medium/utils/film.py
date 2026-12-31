import sys;sys.path.insert(0,'src')
import numpy as np,os,json
from PIL import Image
from eng import *
AMB=np.array([1.,.52,.13]);AMBt=(1.,.76,.42);BLUt=(.55,.86,1.)
_L={}
def lazy(n,f):
    if n not in _L:_L[n]=f()
    return _L[n]
# ------------------------------------------------ plates
PM=json.load(open('plates/plates.json'))
def plate(n):
    def f():
        a=np.asarray(Image.open(f'plates/{n}.png').convert('RGB'));t=ctx.texture((a.shape[1],a.shape[0]),3,a[::-1].tobytes());t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);return t
    return lazy('pl_'+n,f)
pp=Pass('uniform sampler2D s;uniform vec2 c;uniform float z,g;uniform vec3 tint;void main(){vec2 u=(uv-.5)/z+vec2(c.x,1.-c.y);o=vec4(pow(texture(s,u).rgb,vec3(2.2))*g*tint,1.);}')
def show(n,cx=.5,cy=.5,z=1.,g=1.,tint=(1,1,1)):
    m=.5/z;cx=min(max(cx,m),1-m);cy=min(max(cy,m),1-m);ctx.disable(moderngl.BLEND);pp(fb,s=plate(n),c=(cx,cy),z=float(z),g=float(g),tint=tint);fb.use();add()
    return lambda x,y:((x-cx)*z*W+W/2,(y-cy)*z*H+H/2)
# ------------------------------------------------ microscope field
SG=.4286 # um^2/s for a 1 um wide sphere in water at 20 C (Stokes-Einstein)
bgp=Pass('''uniform vec2 c;uniform float rad,asp,dim;uniform vec3 col;
void main(){vec2 p=gl_FragCoord.xy;p.y=1080.-p.y;float r=length(p-c)/rad;vec3 b=col*(1.05-.42*r*r*step(r,1.2))*dim;b*=1.+.10*(uv.x-.5);float e=smoothstep(1.,1.-6./rad,r);o=vec4(b*e,1.);}''')
BP=ctx.program(vertex_shader='''#version 330
in vec2 p;in vec4 c;in vec2 e;in vec4 k;out vec4 C;out vec2 E;out vec4 K;void main(){C=c;E=e;K=k;gl_Position=vec4(p.x/960.-1.,1.-p.y/540.,0,1);}''',
 fragment_shader='''#version 330
in vec4 C;in vec2 E;in vec4 K;out vec4 o;uniform vec4 fld;uniform vec3 bgc;
float h(float n){return fract(sin(n)*43758.5453);}
void main(){vec2 fp=vec2(gl_FragCoord.x,1080.-gl_FragCoord.y);float vis=fld.z>0.?smoothstep(1.,.985,length(fp-fld.xy)/fld.z):1.;float r=length(E);float kind=K.x;
if(kind<1.5){ // refractile bead (0) or angular chip (1), K.y defocus, K.z seed, K.w angle
 float d=K.y;if(kind>.5){float c=cos(K.w),s=sin(K.w);vec2 q=mat2(c,-s,s,c)*E;q.x*=1.+.5*h(K.z);r=0.;for(int i=0;i<7;i++){float a=6.2832*(float(i)+.75*h(K.z+float(i)*3.1))/7.;r=max(r,dot(q,vec2(cos(a),sin(a)))/(.62+.38*h(K.z*1.7+float(i))));}}
 float w=.16+.45*d,am=1.-.62*d;float core=exp(-pow(r/(.52+.45*d),2.)*1.4)*1.25*am;float ring=exp(-pow((r-.93-.12*d)/w,2.))*.80*am;float halo=exp(-pow((r-1.32-.4*d)/(w*1.1),2.))*.22*am;
 float body=smoothstep(1.05+.3*d,.75-.3*d,r)*.30*am;vec3 q=C.rgb*(core+body)+bgc*(halo-ring-body*.5);o=vec4(q*C.a*vis,0.);}
else if(kind<2.5){ // lit ball
 if(r>1.)discard;float z=sqrt(1.-r*r);vec3 n=vec3(E.x,-E.y,z);float df=max(dot(n,normalize(vec3(-.45,.62,.64))),0.);vec3 hv=normalize(vec3(-.45,.62,1.64));float sp=pow(max(dot(n,hv),0.),60.);float a=smoothstep(1.,1.-max(fwidth(r)*1.5,.01),r);
 vec3 q=C.rgb*(.10+.85*df+.12*(1.-z))+C.rgb*K.y*(.5+.6*z)+vec3(.8)*sp*K.z+vec3(.25,.4,.5)*pow(1.-z,3.)*.35;o=vec4(q*a*C.a,a*C.a)*vis;}
}''')
bb=ctx.buffer(reserve=6<<20,dynamic=True);ba=ctx.vertex_array(BP,[(bb,'2f 4f 2f 4f','p','c','e','k')])
def beads(xy,r,col,kind=0,b=0.,c=0.,d=0.,a=1.,ext=2.2,field=(0,0,0),bg_=(0,0,0)):
    n=len(xy);v=np.zeros((n,6,12),'f4');r=np.broadcast_to(np.asarray(r,float),(n,));v[...,:2]=np.asarray(xy)[:,None]+CQ*(r*ext)[:,None,None];v[...,2:5]=np.broadcast_to(np.asarray(col,float),(n,3))[:,None];v[...,5]=np.broadcast_to(np.asarray(a,float),(n,))[:,None];v[...,6:8]=CQ*ext
    for i,q in enumerate((kind,b,c,d)):v[...,8+i]=np.broadcast_to(np.asarray(q,float),(n,))[:,None]
    BP['fld']=(*map(float,field),0.);BP['bgc']=tuple(map(float,bg_))
    for i in range(0,n,8000):q=v[i:i+8000];bb.orphan(6<<20);bb.write(q.tobytes());ba.render(moderngl.TRIANGLES,len(q)*6)
class Dust:
    """specks doing real Brownian motion (true D for their size), sampled at 96 Hz"""
    def __init__(s,seed,n,T,box=(80,50,9),amin=.38,amax=.75,first=None):
        r=np.random.default_rng(seed);s.a=r.uniform(amin,amax,n);s.box=np.array(box,float);s.col=r.uniform(.75,1.1,n);s.sd=r.uniform(0,50,n)
        if first:s.a[0]=first
        N=int(T*96)+8;D=SG*.5/s.a;x=r.uniform(-.5,.5,(n,3))*s.box
        # keep them apart at the start
        for _ in range(60):
            q=x[:,None,:2]-x[None,:,:2];q-=np.round(q/s.box[:2])*s.box[:2];l=np.linalg.norm(q,axis=-1)+np.eye(n)*9;p=np.clip(2.6-l,0,None)[...,None]*q/(l[...,None]+1e-6);x[:,:2]+=.3*p.sum(1)
        if first is not None:x[0]=0
        st=r.normal(size=(N,n,3))*np.sqrt(2*D/96)[None,:,None];st[0]=0;s.x=x+np.cumsum(st,0);Dr=1.29*(.5/s.a)**3;s.th=np.cumsum(r.normal(size=(N,n))*np.sqrt(2*Dr/96),0)+r.uniform(0,6,n)
        s.x[...,2]=np.abs((s.x[...,2]+s.box[2]/2)%(2*s.box[2])-s.box[2])-s.box[2]/2
        if first is not None:s.x[:,0,2]*=.12
    def at(s,t,cen=(0,0)):
        i=min(max(int(t*96),0),len(s.x)-1);q=s.x[i].copy();c=np.asarray(cen);q[:,:2]-=c;q[:,:2]-=np.round(q[:,:2]/s.box[:2])*s.box[:2];return q,s.th[i]
def field(c=(960,540),rad=1500,col=(.030,.105,.120),dim=.55):
    ctx.disable(moderngl.BLEND);bgp(fb,c=c,rad=float(rad),dim=float(dim),col=tuple(np.array(col)*1.));fb.use();add();return np.array(col)*dim
def specks(D,t,px,cen=(0,0),scr=(960,540),kind=0,tint=AMB,a=1.,fld=(0,0,0),bgc=(.03,.105,.12),skip=(),gain=1.,sub=3):
    for k in range(sub):
        q,th=D.at(t+k/24/sub*.7,cen);m=np.ones(len(q),bool)
        for i in skip:m[i]=False
        xy=np.array(scr)+q[:,:2]*[px,-px];ok=m&(np.abs(xy[:,0]-960)<1080)&(np.abs(xy[:,1]-540)<680)
        if ok.any():beads(xy[ok],np.maximum(D.a[ok]*px,3),np.array(tint)*D.col[ok,None]*gain,kind,np.clip(np.abs(q[ok,2])/5,0,1),D.sd[ok],th[ok],a/sub,2.6,fld,bgc)
def bar(x,y,um,px,s,a):
    L=um*px;line([[x,y],[x+L,y]],np.array(tW)*.9*a,1.6);[line([[x+e,y-9],[x+e,y+9]],np.array(tW)*.9*a,1.6) for e in(0,L)];text(s,x+L/2,y-18,28,'i',tW,a,'m')
# ------------------------------------------------ 1 opening
D1=lambda:lazy('d1',lambda:Dust(7,170,30,first=.62))
def s_drop(t,f):
    u=t/6.5;show('drop',.49,.56-.02*u,1.0+.05*t+.0*u+6*max(0,(t-q('a1',1)+.55)/.9)**3*(t>q('a1',1)-.55),.72)
    a=win(t,.25,q('a1',1)-.75,.7,.5);text('Brownian Motion',960,262,136,'cb',(1,.97,.90),a,'m',1)
    k=ss(q('a1',1)-.25,q('a1',1)+.45,t);return dict(fade=ss(0,.6,t),mix=(s_field,k) if k>0 else None)
def s_field(t,f):
    t0=q('a1',1)-.4;z=ss(q('a2')-.6,q('a2')+2.2,t);px=48*(1+.03*(t-t0)*0)*np.exp(z*np.log(2.3));D=D1();b=field();ts=t-t0
    i=int(max(ts,0)*96);pth=D.x[:i+1,0,:2]
    cen=pth[max(0,i-60):].mean(0)*z*.9+np.array([0,0])
    specks(D,ts,px,cen,bgc=b,a=1.-.6*z,skip=(0,))
    for k in range(3):
        q0=D.x[min(i+k,len(D.x)-1),0];beads(np.array([[960,540]])+(q0[:2]-cen)*[px,-px],D.a[0]*px,AMB*1.15,0,0,0,0,1/3+.2*z,2.6,(0,0,0),b)
    a=win(t,q('a1',1)+.5,q('a2')-.7);bar(120,980,10,px,'0.01 mm',a) if a>0 else 0
    text('Calculated motion, real speed',1800,980,28,'i',tG,win(t,q('a1',1)+.9,q('a2')-.7),'r')
    if z>0:
        j=int(max(q('a2')-.3-t0,0)*96)
        if i-j>8:
            w=pth[j:i+1:3];xy=np.array([960,540])+(w-cen)*[px,-px];g=np.linspace(.25,1,len(xy))[:,None]*z;line(xy,np.array([1.,.62,.24])*.75*g,2.0)
    return dict(fade=1-ss(q('b1')-.45,q('b1')-.1,t))
# ------------------------------------------------ 2 Brown, 1827
def s_desk(t,f):
    a=q('b1')-.1;b=q('b1',2);u=(t-a)/(b-a);e=ss(b-1.0,b+.1,t);X,Y=.5,.5;show('desk',X+.03*e,.5-.09*e,1.04+.10*u+2.6*e**2.2,1.0)
    text('London, 1827',130,960,52,'cb',tW,win(t,a+.5,b-1.4));k=ss(b-.4,b+.05,t);return dict(fade=ss(a,a+.6,t),mix=(s_pollen,k) if k>0 else None)
pol=Pass('''uniform vec2 c;uniform float px,full,seed;uniform vec3 bgc;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<6;i++){s+=a*ns(p);p=p*2.03+7.;a*=.5;}return s;}
float smin(float a,float b,float k){float q=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,q)-k*q*(1.-q);}
float sd(vec2 p){float d=length(p)-33.;for(int i=0;i<3;i++){float a=float(i)*2.0944-.28;vec2 u=vec2(cos(a),sin(a));d=smin(d,length(p-u*36.)-11.5,14.);}return d+.5*(ns(p*.35)-.5);}
void main(){vec2 p=(gl_FragCoord.xy-vec2(c.x,1080.-c.y))/px;float d=sd(p);float aa=1.2/px;float in_=smoothstep(aa,-aa,d);if(in_<=0.){o=vec4(bgc*.35*exp(-pow((d-1.5)/1.2,2.)),0.);return;}
 float dep=clamp(-d/30.,0.,1.);float th=sqrt(dep);vec3 am=vec3(1.,.50,.12);float g=fb(p*.30);float gr=fb(p*1.3+3.);vec3 c0=am*(.20+.55*th)*(.55+.75*g);c0=mix(c0*1.25,c0*(.55+.9*gr),full);
 float wall=exp(-pow((d+2.2)/1.5,2.));c0*=1.-.72*wall;c0+=am*.55*exp(-pow((d+5.2)/1.1,2.))*.45;for(int i=0;i<3;i++){float a=float(i)*2.0944-.28;vec2 u=vec2(cos(a),sin(a));float r=length(p-u*37.);c0*=1.-.40*exp(-pow((r-8.)/1.6,2.));c0+=am*.10*smoothstep(8.,2.,r);}
 float hl=smoothstep(.5,1.,dot(normalize(p+.001),normalize(vec2(-.6,.8))))*exp(-pow((d+9.)/5.,2.));c0+=vec3(1.,.9,.7)*hl*.18;o=vec4(c0*in_,in_);}''')
def P2():
    r=np.random.default_rng(21);n=620;N=24*12;A=r.uniform(.45,1.3,n);te=np.sort(r.exponential(.55,n));u=np.array([np.cos(-.28),np.sin(-.28)]);v=np.array([-u[1],u[0]]);L=10+58*r.beta(1.6,1.5,n);lat=r.normal(0,.27,n);sw=r.uniform(-1,1,n)
    D=SG*.5/A;st=r.normal(size=(N*4,n,2))*np.sqrt(2*D/96)[:,None];return dict(n=n,A=A,te=te,u=u,v=v,L=L,lat=lat,sw=sw,st=np.cumsum(st,0),z=r.uniform(-5,5,n),c=r.uniform(.7,1.1,n))
def s_pollen(t,f):
    d=lazy('p2',P2);t0=q('b1',2)-.5;tb=q('b1',3)+.75;b=field(col=(.034,.105,.112));z=ss(q('b1',3)+1.7,q('b1',4)+.6,t);px=8.6*np.exp(z*np.log(3.5));cen=np.array([12.,-6.])*(1-z)+np.array([76.,-22.])*z;cen=cen+np.array([1.,0])*(t-t0)*.35
    S=lambda p:np.array([960,540])+(np.asarray(p)-cen)*[px,-px]
    c=S([0,0]);
    if t>tb:
        for k in range(2):
            tt=t+k/24/2*.7-tb;ta=np.clip(tt-d['te'],0,None);m=ta>0;i=min(int(tt*96),len(d['st'])-1);s=d['L']*(1-np.exp(-ta/1.05));P=d['u']*(44+s)[:,None]+d['v']*(d['lat']*s*(1.0+.012*s)+1.8*d['sw'])[:,None]+(d['st'][i]-d['st'][np.minimum((d['te']*96).astype(int),i),np.arange(d['n'])])
            xy=S(P);m&=(abs(xy[:,0]-960)<1000)&(abs(xy[:,1]-540)<580)
            if m.any():beads(xy[m],np.maximum(d['A'][m]*px,2.6),AMB*d['c'][m,None],0,np.clip(abs(d['z'][m])/6,0,1),0,0,.5,2.6,(0,0,0),b)
    ctx.enable(moderngl.BLEND);pol(fb,c=tuple(c),px=float(px),full=float(1-.75*ss(tb,tb+2.6,t)),bgc=tuple(b));add()
    a=win(t,q('b1',2)+.3,q('b1',3)+1.9)
    text('pollen grain, 0.1 mm wide',c[0]+20,min(c[1]+54*px,1030),32,'i',tW,a,'m');soft(680,955,1240,1015,win(t,q('b1',4)-.4,q('b2',2)-.6));text('specks from inside, about 0.001 mm',960,997,32,'i',tW,win(t,q('b1',4)-.4,q('b2',2)-.6),'m')
    k=ss(q('b2',2)-.75,q('b2',2)-.15,t);return dict(mix=(s_tray,k) if k>0 else None)
CX=[(.5-.265)*1,.503,.765]
def s_tray(t,f):
    a=q('b2',2)-.7;S=show('tray',.5,.5,1.0+.004*(t-a),.72);T=[q('b2',2),q('b2',3),q('b2',4)];nm=['window glass','granite','the Sphinx'];tint=[(.55,.95,.85),(.85,.62,.55),(1.,.72,.36)]
    for i in range(3):
        g=ss(T[i]+.05,T[i]+.75,t)
        if g<=0:continue
        x,y=[330,960,1590][i],808;R=188*(.6+.4*g);D=lazy('du%d'%i,lambda:Dust(40+i,34,18,box=(16,16,6),amin=.36,amax=.85))
        dots([[x,y]],[R+6],[np.array([.40,.28,.12])*g],3,g);b=np.array([.018,.060,.066])
        dots([[x,y]],[R],[b*g],3,min(1,4*g));specks(D,t-T[i]+.5,34,scr=(x,y),kind=1,tint=tint[i],a=g,fld=(x,y,R*.985),bgc=b);text(nm[i],x,1048,34,'i',tW,g,'m')
    return dict(fade=1-ss(q('c1')-.5,q('c1')-.12,t))
# ------------------------------------------------ 3 the dive
zm=Pass('''uniform float hv,cx,t,k3;uniform vec2 sh;uniform vec3 bgc;
float h(vec3 p){p=fract(p*.3183099+vec3(.1,.17,.13));p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}
float bump(vec3 q,float px){float s=0.;float a=.030;float f=5.;for(int i=0;i<13;i++){float w=smoothstep(.45,.18,px*f);if(w<=0.)break;s+=w*a*(ns(q*f+float(i)*5.3)-.5);f*=2.03;a*=.56;}return s;}
void main(){vec2 p=(gl_FragCoord.xy-vec2(cx,540.))*hv/1080.;/* um from the right-hand edge of the grain */float R=.5;vec2 c=vec2(-R,0.);vec2 q2=p-c;float px=hv/1080.;float r=length(q2);
 vec3 col=bgc*(1.08-.45*dot(uv-.5,uv-.5)*2.);float gn=k3*(ns(vec3(gl_FragCoord.xy*.16,t*9.))-.5)+k3*.6*(ns(vec3(gl_FragCoord.xy*.33,t*13.))-.5);col*=1.+1.1*gn;
 float z=sqrt(max(R*R-r*r,0.));vec3 P=vec3(p,z);float b=bump(P,px);float edge=(R-r)+b*.55;float aa=px*1.5;float in_=smoothstep(-aa,aa,edge);
 col+=bgc*.5*exp(-pow((r-R)/(R*.10+px*3.),2.))*step(R,r);
 if(in_>0.){float e=max(px*1.6,1e-6);vec3 n0=normalize(vec3(q2,max(z,.02)));vec3 g=vec3(bump(P+vec3(e,0,0),px)-b,bump(P+vec3(0,e,0),px)-b,bump(P+vec3(0,0,e),px)-b)/e;vec3 n=normalize(n0-2.4*(g-n0*dot(g,n0)));vec3 L=normalize(vec3(.35,.65,.68));float df=max(dot(n,L),0.);vec3 H=normalize(L+vec3(0,0,1));float sp=pow(max(dot(n,H),0.),38.);
  vec3 al=.62*mix(vec3(.60,.22,.035),vec3(.95,.46,.10),clamp(.5+b*14.,0.,1.));float fr=pow(1.-max(n.z,0.),3.);vec3 s=al*(.10+.95*df)+vec3(1.,.80,.5)*sp*.10+vec3(.05,.16,.18)*fr*.35+al*vec3(1.,.5,.2)*.18*(1.-df);col=mix(col,s,in_);}
 o=vec4(col,1.);}''')
TZ=lambda:(q('c1')-.1,q('c1',4)+.05)
def s_zoom(t,f):
    a,b=TZ();u=np.clip((t-a)/(b-a),0,1.2);lg=kf(t,(a,np.log(22.)),(a+1.4,np.log(13.)));e=np.clip((t-a-.9)/(b-a-.9),0,1);lh=np.log(22)+(np.log(.030)-np.log(22))*(e*e*(3-2*e)*.55+e*.45);hv=np.exp(lh);g=ss(np.log(3.),np.log(.35),lh) if lh>np.log(.35) else 1.
    g=float(1-np.clip((lh-np.log(.35))/(np.log(3.)-np.log(.35)),0,1));g=g*g*(3-2*g);Rp=.5/hv*1080;cx=960+min(Rp,1e6)*(1-g)-300*g if Rp<2500 else 660.
    if Rp>=400: cx=960+Rp*(1-g)-300*g
    bc=np.array([.030,.105,.120])*.55;ctx.disable(moderngl.BLEND);k3=ss(np.log(.25),np.log(.045),lh) if False else float(np.clip((np.log(.25)-lh)/(np.log(.25)-np.log(.045)),0,1))
    D=D1();jit=D.x[int((t-a+9)*96),0,:2]-D.x[int(9*96),0,:2];jy=0.
    zm(fb,hv=float(hv),cx=float(cx),t=float(t),k3=float(k3)*.5,bgc=tuple(bc),sh=(0.,0.));fb.use();add()
    if hv>.6:
        px=1080/hv;cen=np.array([-(cx-Rp-960)/px,0.])+0*jit;specks(D,t-a+9,px,cen,(960,540),bgc=bc,skip=(0,),a=min(1,(hv-.6)/1.))
    nmw=hv*1000;L=None
    for v,s in((10,'0.01 mm'),(1,'0.001 mm'),(.1,'0.000 1 mm'),(.01,'0.000 01 mm')):
        w=v/hv*1080
        if 90<w<900:bar(1800-w,980,v,1080/hv,s,float(np.clip((w-90)/60,0,1)*np.clip((900-w)/200,0,1))*ss(a+.5,a+1.1,t))
    k=ss(q('c1',4)-.55,q('c1',4)+.2,t);return dict(fade=ss(a,a+.4,t),mix=(s_mol,k) if k>0 else None)
# ------------------------------------------------ 4 molecules at the wall (molecular dynamics, 1 s of film = 1 ps)
import mr
from mr import srgb
def MW():
    from scipy.spatial import cKDTree
    d=np.load('sim/water2.npz');O=d['O']*10;C=d['C']*10;L=d['L']*10;o0=O[0,:,0];sh=-np.floor(o0[:,:2]/L[:2])*L[:2];O=O.copy();O[...,:2]+=sh[None,:,None];cs=-np.floor(C[0,:,:2]/L[:2])*L[:2];C=C.copy();C[...,:2]+=cs
    F,n=O.shape[:2];hit=np.zeros((F,n),'f4');dist=np.full((F,n),9.,'f4')
    nr=np.where(O[...,0,2].min(0)<17)[0]
    for f in range(F):
        w=C[f];W3=np.concatenate([w+[i*L[0],j*L[1],0] for i in(-1,0,1) for j in(-1,0,1)]);dist[f,nr]=cKDTree(W3).query(O[f,nr,0])[0]
    s=dist.copy();mn=(s[1:-1]<s[:-2])&(s[1:-1]<=s[2:])&(s[1:-1]<3.25);ev=np.zeros((F,n),bool);ev[1:-1]=mn
    for f in range(1,F):hit[f]=np.maximum(hit[f-1]*np.exp(-1/7.),ev[f])
    r=np.random.default_rng(2);bx=np.array([90.,L[0],L[1]]);nb=int(.036*bx.prod());x=r.random((nb,3))*bx;rr=r.uniform(1.5,1.9,nb)
    for _ in range(160):
        x%=bx;T=cKDTree(x,boxsize=bx);pq=T.query_pairs(3.7,output_type='ndarray');v=x[pq[:,0]]-x[pq[:,1]];v-=bx*np.round(v/bx);l=np.linalg.norm(v,axis=1)+1e-6;g=np.clip((rr[pq[:,0]]+rr[pq[:,1]])*.98-l,0,None)*.42/l;np.add.at(x,pq[:,0],v*g[:,None]);np.add.at(x,pq[:,1],-v*g[:,None])
    x%=bx;x[:,0]=-x[:,0];x[:,2]=-x[:,2];return dict(O=O,C=C,L=L,hit=hit,ev=ev,dist=dist,deep=x,dr=rr)
OCOL=srgb('2b7fa8');HCOL=srgb('d9e8ec');WCOL=srgb('c07a26');FL=srgb('ffb347')
TM0=lambda:q('c1',4)-.6
def molt(t,hv,cx,yaw,hero=None,hk=0.,seed=0,H2=None):
    M=lazy('mw',MW);fi=np.clip((t-TM0())*24,0,len(M['O'])-2);L=M['L'];cams=[];PP=[];ts=[fi,fi+.33] 
    ny=int(np.ceil(hv/2/L[0]))+1;nx=int(np.ceil((hv*16/9*.75)/42))+1;P0=None
    wx=hv*16/9;S=2 if hv>70 else 3;ts=np.linspace(fi,fi+.5,S)
    for x in ts:
        i=int(x);k=x-i;o=M['O'][i]*(1-k)+M['O'][min(i+1,len(M['O'])-1)]*k;c=M['C'][i]*(1-k)+M['C'][min(i+1,len(M['C'])-1)]*k;A=[]
        o_=np.stack([o[...,2],o[...,0],-o[...,1]],-1);c_=np.stack([c[...,2],c[...,0],-c[...,1]],-1);c3=np.repeat(c_[:,None],3,1)
        z0=M['O'][0,:,0,2];bulk=(z0>17)&(z0<59)
        for j in range(-ny,ny+1):
            for d in range(2 if hv<95 else 1):
                off=np.array([0,j*L[0]-L[0]/2,-d*L[1]]);A.append(o_+off)
                for m in range(1,nx+1):A.append(o_[bulk]+off+[42.*m,((m*13)%3)*4.0,0]) if 42*m<wx*.8 else None
        nW=sum(map(len,A));
        for j in range(-ny,ny+1):
            for d in range(2 if hv<95 else 1):
                A.append(c3+[0,j*L[0]-L[0]/2,-d*L[1]]);dp=M['deep'];dp=dp[dp[:,0]>-wx*.42-10];A.append(np.repeat(dp[:,None],3,1)+[0,j*L[0]-L[0]/2,-d*L[1]]) 
        PP.append(np.concatenate(A))
    PP=np.stack(PP).astype('f4');n=PP.shape[1];rad=np.zeros((n,3));rad[:nW]=[.95,.60,.60];rad[nW:]=[1.75,0,0];cO=np.empty((n,3));cH=cO.copy();cO[:nW]=OCOL;cH[:nW]=HCOL;cO[nW:]=WCOL;cH[nW:]=WCOL;em=np.zeros(n)
    N=len(z0);nb=int(bulk.sum());pos=0;ht=M['hit'][int(fi)];r=np.random.default_rng(1);sh=r.uniform(.8,1.15,n-nW);cO[nW:]*=sh[:,None]
    for j in range(-ny,ny+1):
        for d in range(2 if hv<95 else 1):
            e=em[pos:pos+N];e[:]=ht*.9;w=ht[:,None]**.7;cO[pos:pos+N]=cO[pos:pos+N]*(1-w)+FL*w;cH[pos:pos+N]=cH[pos:pos+N]*(1-w)+FL*w
            if hk>0:
                g=1-.62*hk;cO[pos:pos+N]*=g;cH[pos:pos+N]*=g;e*=1-hk
                if j==0 and d==0:cO[pos+hero]=FL*1.1;cH[pos+hero]=srgb('ffe2b0');e[hero]=.75*hk
            pos+=N
            for m in range(1,nx+1):
                if 42*m<wx*.8:
                    if hk>0:cO[pos:pos+nb]*=1-.62*hk;cH[pos:pos+nb]*=1-.62*hk
                    pos+=nb
    fov=26;D=hv/2/np.tan(np.radians(fov/2));cxw=(960-cx)*hv/1080+10.;yy=H2 if H2 is not None else 0.
    T=np.array([cxw,yy,-3.]);E=T+D*np.array([np.sin(yaw),.10*np.sin(1.1),np.cos(yaw)]);c=mr.look(E,T,(0,1,0),fov)
    pr=dict(mr.BASE,fogDens=1/(D+60),fogPow=9,bgTop=(.012,.055,.065),bgBot=(.006,.03,.038),bgGlow=(.01,.03,.03),lightDir=(.45,.65,.62),lightCol=(1.75,1.62,1.42),focus=D+2,aperture=.05,shadowR=min(hv*1.0,95),focusPt=tuple(T),aoR=2.8,bloom=.45,vign=.5,k=.42,seed=seed%997)
    im=mr.render([c]*S,PP,rad,cO,cH,em,pr);P=PP[0]
    def scr(p):
        v=np.asarray(p)-c[:3];z=v@c[9:12];f_=c[12]*540;return 960+(v@c[3:6])/z*f_,540-(v@c[6:9])/z*f_
    return im,scr,P,(ny*(2 if hv<95 else 1))
def hero():
    M=lazy('mw',MW);a=int((q('c3',1)+1.2-TM0())*24);b=a+50;best=None;L=M['L']
    for i in np.where(M['ev'][a:b].any(0))[0]:
        f=a+np.where(M['ev'][a:b,i])[0][0];o=M['O'][f,i,0];back=M['dist'][f-22:f,i].max()
        s=back-M['dist'][f,i]-.12*abs(o[0]-L[0]/2)-.9*max(0,M['O'][f-24:f+14,i,0,1].max()-.6)-.9*max(0,-1.5-M['O'][f-24:f+14,i,0,1].min())
        if best is None or s>best[0]:best=(s,i,f)
    return best
def s_mol(t,f):
    a=TM0();h=lazy('hero',hero);hv=np.exp(kf(t,(a,np.log(150.)),(q('c1',6)+1.2,np.log(64.)),(q('c2',1),np.log(56.)),(q('c3',1)-.8,np.log(56.)),(q('c3',1)+1.2,np.log(30.)),(q('c3',2),np.log(28.))));cx=kf(t,(a,(660,)),(q('c1',6),(640,)),(q('c3',1),(700,)))[0]
    M=lazy('mw',MW);hk=ss(q('c3',1)-.7,q('c3',1)+.4,t);fi=min((t-a)*24,len(M['O'])-2);hy=M['O'][int(max(fi,0)),h[1],0,0]-M['L'][0]/2;hy=lazy('hy',lambda:M['O'][h[2],h[1],0,0]-M['L'][0]/2)
    im,scr,P,_=molt(t,float(hv),float(cx),.16*np.sin((t-a)*.11),h[1],float(hk),f,hy*ss(q('c3',1)-1.2,q('c3',1)+1.,t))
    text('the speck',150,150,36,'i',AMBt,win(t,q('c1',4)+.4,q('c3')-.2));text('water molecules',1770,150,36,'i',BLUt,win(t,q('c1',6),q('c3')-.2),'r')
    text('Simulated water, slowed a trillion times',1800,1010,28,'i',tG,win(t,q('c2')-.1,q('c3',1)-.8),'r')
    b=win(t,q('c3',1)+.9,q('c3',2)-.1);text('one hit moves the speck about 0.000 003 nanometres',960,1000,36,'i',tW,b,'m')
    ov=lambda:(soft(150,120,330,155,.8*win(t,q('c1',4)+.4,q('c3')-.2)),soft(1480,120,1770,155,.8*win(t,q('c1',6),q('c3')-.2)),soft(1270,985,1800,1015,.8*win(t,q('c2')-.1,q('c3',1)-.8)),soft(500,970,1420,1010,.9*b))
    k=ss(q('c3',2)-.35,q('c3',2)+.25,t);return dict(raw=im,over=ov,mix=(s_ball,k) if k>0 else None)
# ------------------------------------------------ 5 ball among thousands of small balls (simplified simulation)
def BL():
    b=np.fromfile('sim/ball.ball','f4').reshape(-1,7);F=len(b);p=np.memmap('sim/ball.pos','f4','r').reshape(F,-1,3);h=np.fromfile('sim/ball.hit','f4').reshape(-1,4);c=b[:,6].astype(int);e=np.cumsum(c);hits=[h[e[i]-c[i]:e[i]] for i in range(F)]
    n=p.shape[1];g=np.zeros((F,n),'f4')
    for i in range(1,F):
        g[i]=g[i-1]*np.exp(-1/3.5);g[i,hits[i][:,0].astype(int)]=1
    v=b[:,3:6];return dict(b=b,p=p,hits=hits,g=g,F=F)
def soft(x0,y0,x1,y1,a,m=26,back=True):  # soft dark patch behind a label
    if a<.01:return
    ctx.enable(moderngl.BLEND);ctx.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA)
    for k in range(9):
        d=m*(1-k/8);fill(np.array([[x0-d,y0-d*.6],[x1+d,y0-d*.6]]),np.array([[x0-d,y1+d*.6],[x1+d,y1+d*.6]]),np.zeros(3),a*.115)
    add()
def oshade(y0,a):
    if a>.01:ctx.enable(moderngl.BLEND);ctx.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA);shade(y0,a);add()
def ballt(fi,dist,yaw,pitch,seed,glow=1.):
    B=lazy('bl',BL);S=2;K=3.;i=int(fi);ts=[(i,0.),(i,.45)];Q=[];base=B['b'][i,:3]*K
    p0=B['p'][i]-B['b'][i,:3];p1=B['p'][min(i+1,B['F']-1)]-B['b'][min(i+1,B['F']-1),:3];dl=p1-p0;dl-=26*np.round(dl/26);n_=len(p0);im_=[p0]+[p0[np.abs(p0[:,0]+s_*26)<21]+[s_*26,0,0] for s_ in(-1,1)];ix=np.concatenate([np.arange(n_)]+[np.where(np.abs(p0[:,0]+s_*26)<21)[0] for s_ in(-1,1)]);p0=np.concatenate(im_);dl=dl[ix]  # periodic box, repeated left and right
    cp=np.cos(yaw),np.sin(yaw);d=p0[:,0]*cp[1]+p0[:,2]*cp[0] # depth toward camera
    keep=d<1.2;r=np.where(keep,1.,0.)*np.clip((1.9-d)/.7,0,1);m=r>.05;idx=np.where(m)[0]
    for (a,k) in ts:
        bb_=(B['b'][i,:3]*(1-k)+B['b'][min(i+1,B['F']-1),:3]*k);q3=np.zeros((len(idx)+1,3,3),'f4');q3[0]=bb_*K;q3[1:]=((p0+dl*k)[idx]+bb_)[:,None]*K;Q.append(q3)
    n=len(idx)+1;rad=np.zeros((n,3));rad[0,0]=4.5*K;rad[1:,0]=.52*K*r[idx];g=B['g'][i][ix[idx]]*(idx<n_)*glow;cO=np.empty((n,3));cO[1:]=OCOL*(1-g[:,None])+FL*g[:,None];cO[0]=srgb('d98a2b');em=np.zeros(n);em[1:]=g*.9
    E=np.array([np.sin(yaw)*np.cos(pitch),np.sin(pitch),np.cos(yaw)*np.cos(pitch)])*dist;c=mr.look(E,(0,0,0),(0,1,0),30)
    pr=dict(mr.BASE,fogDens=1/(dist+30),fogPow=9,bgTop=(.012,.055,.065),bgBot=(.006,.03,.038),bgGlow=(.01,.03,.03),lightDir=(-.35,.75,.55),lightCol=(1.8,1.65,1.42),focus=dist-6,aperture=.06,shadowR=60,aoR=4.5,bloom=.4,vign=.6,seed=seed%997,spec=.5)
    im=mr.render([c]*S,np.stack(Q),rad,cO,cO,em,pr)
    def scr(p):
        v=np.asarray(p,float)*K-c[:3];z=v@c[9:12];f_=c[12]*540;return 960+(v@c[3:6])/z*f_,540-(v@c[6:9])/z*f_
    return im,scr,i
def darrow(p,d,col,w,a):
    if a>0:arrow(p,d,np.array(col)*a,w,w*3.6,a)
def s_ball(t,f):
    a=q('c3',2)-.4;fi=np.clip((t-a)*24,0,460);im,scr,i=ballt(fi,112-1.5*(t-a),.35+.05*(t-a),.22,f)
    text('Simplified model, molecules drawn far too large',1800,1010,28,'i',tG,win(t,q('c3',2)+.3,q('d1')-.1),'r')
    return dict(raw=im,over=lambda:oshade(850,.75*win(t,q('c3',2)+.3,q('d1')-.1)),fade=1-ss(q('d1',1)-.55,q('d1',1)-.3,t))
def s_ball2(t,f):
    B=lazy('bl',BL);a=q('d3')-.2;fi=np.clip((t-a)*24+130,0,460);im,scr,i=ballt(fi,104,.0+.0*(t-a),.10,f)
    # hits on the two halves over the last second, and what is left over
    w=[B['hits'][j] for j in range(max(0,i-23),i+1)];x=np.concatenate(w)[:,1];l,r=int((x<0).sum()),int((x>=0).sum());v=win(t,q('d3',1)-.2,q('d3',3)-.35)
    text(str(l),250,520,96,'im',(1,.80,.50),v,'m');text('hits from the left',250,575,32,'i',tW,v,'m');text(str(r),1670,520,96,'im',(1,.80,.50),v,'m');text('hits from the right',1670,575,32,'i',tW,v,'m');text('in the last second of this simulation',960,1010,28,'i',tW,v,'m');text('where the leftover push carries it (enlarged)',960,1010,36,'i',tW,win(t,q('d3',3),q('d4')-.35),'m')
    j0,j1=max(0,i-9),min(B['F']-1,i+9);u=(B['b'][j1,:3]-B['b'][j0,:3]);p=np.array(scr(B['b'][i,:3]+[0,0,4.5]));e=np.array(scr(B['b'][i,:3]+[0,0,4.5]+u*[9,9,0]));k=win(t,q('d3',3)-.3,q('d4')-.35)
    return dict(raw=im,over=lambda:(oshade(850,.75*win(t,q('d3',1)-.2,q('d4')-.35)),darrow(p,e-p,(1,.98,.9),9,k)),fade=ss(a,a+.35,t)*(1-ss(q('d4')-.4,q('d4')-.1,t)))
# ------------------------------------------------ 6 size matters
def s_size(t,f):
    a=q('d4')-.15;ctx.disable(moderngl.BLEND);fb.clear(.004,.008,.012,1.);fb.use();add();b=np.array([.018,.060,.066]);X=[330,960,1590];Y=500;R=270;pxu=4.6
    nm=['speck, 0.001 mm','ten times wider, 0.01 mm','pollen grain, 0.1 mm'];rad=[.5,5.,50.];mg=[5.,5.,5.]
    def P():
        r=np.random.default_rng(12);o=[]
        for q_ in rad:o.append(np.cumsum(r.normal(size=(24*12*4,2))*np.sqrt(2*SG*.5/q_/96),0))
        return o
    T=lazy('sz',P);i=int((t-a)*96)
    for k in range(3):
        x=X[k];g=ss(a+.15+.5*k,a+.8+.5*k,t);gt=g;g=float(g>.02) if k==2 else g;dots([[x,Y]],[R+6],[np.array([.40,.28,.12])*g],3,g);dots([[x,Y]],[R],[b*g],3,min(1,4*g));px=mg[k]
        pth=T[k][:i+1]
        if k<2:
            if len(pth)>12:line(np.array([x,Y])+np.concatenate([pth[::6],pth[-1:]])*px,AMB*.55*g,1.0)
            for s in range(3):
                p=T[k][min(i+s,len(T[k])-1)]*px;beads(np.array([[x,Y]])+p,max(rad[k]*px,3.8),AMB*(1.3 if k else 2.2),0,.0,0,0,g/3,2.6,(x,Y,R*.985),b)
            if k==0:p=T[0][i]*px;w=np.linspace(0,2*np.pi,50);line(np.array([x,Y])+p+np.stack([np.cos(w),np.sin(w)],-1)*30,np.array(tW)*.35*g,1.1)
        else:
            p=T[k][i]*px;ctx.enable(moderngl.BLEND)
            if g>.02:ctx.scissor=(x-R+4,1080-Y-R+4,2*R-8,2*R-8);pol(fb,c=(x+p[0],Y+p[1]),px=5.,full=1.,bgc=tuple(b));ctx.scissor=None;add()
        g=gt;text(nm[k],x,Y+R+62,34,'i',tW,g,'m');text(['jumps about 0.001 mm a second','jumps about 0.000 3 mm a second','jumps about 0.000 1 mm a second'][k],x,Y+R+108,27,'i',tG,g,'m')
    text('All at the same magnification',960,120,34,'i',tW,win(t,a+1.6,q('e1')-.4),'m');text('You, floating in a bath: about 0.000 000 01 mm a second',960,1010,36,'i',AMBt,win(t,q('d4',1)+2.2,q('e1')-.4),'m')
    return dict(fade=ss(a,a+.4,t)*(1-ss(q('e1')-.5,q('e1')-.15,t)),bk=.05)
# ------------------------------------------------ 7 Einstein: how far they spread
def SPD():
    r=np.random.default_rng(3);n=400;N=960;dt=.25;return np.concatenate([np.zeros((1,n,2)),np.cumsum(r.normal(size=(N,n,2))*np.sqrt(2*SG*dt),0)])
def s_spread(t,f):
    a=q('e1')-.2;X=lazy('sp',SPD);px=17.5;o=np.array([960,520]);ctx.disable(moderngl.BLEND);bgp(fb,c=(960,520),rad=1500.,dim=.42,col=(.030,.105,.120));fb.use();add()
    tr=q('e1',2)+.6;ck=kf(t,(tr,0),(q('e2')-.1,60),(q('e2')+.8,60),(q('e2')+3.6,240))+0;one=ss(a+.3,a+.9,t)*(1-ss(tr-.5,tr,t))
    if t<tr+.2: # one speck, one path
        s=np.clip((t-q('e1',1)+.3)/3.1,0,1)*150;m=int(s*4);d=lazy('one',lambda:np.concatenate([np.zeros((1,2)),np.cumsum(np.random.default_rng(15).normal(size=(4000,2))*np.sqrt(2*SG*.06),0)]));m=int(np.clip((t-a-.3)/(tr-.5-a-.3),0,1)*3900)
        m=max(m,12);w=o+d[:m+2:4]*px*1.0;line(w,AMB*.65*one,1.6);beads(w[-1:],13,AMB,2,.6,.6,0,one,1.05)
    fr=ck*4;i=int(fr);k=fr-i;P=X[i]*(1-k)+X[min(i+1,960)]*k;g=ss(tr-.3,tr+.3,t)
    if g>0:
        st=max(1,i//160);w=np.concatenate([X[:i+1:st],P[None]],0)
        if len(w)>2:
            xy=o+w.transpose(1,0,2)*px;hue=np.random.default_rng(8).uniform(0,1,400)[:,None,None];c=(np.array([1.,.40,.08])*(1-hue)+np.array([.25,.55,.75])*hue)*.085*g*(1-.45*np.clip(ck/240,0,1));line(xy,c,1.1)
        dots(o+P*px,5.2,np.array([1.,.72,.36])*.9*g,2,0.);th=np.linspace(0,2*np.pi,160)
        def ring(R,al,s,ang):
            if al<=0:return
            line(o+np.stack([np.cos(th),np.sin(th)],-1)*R*px,np.array([.9,.95,1.])*al,2.);e=o+np.array([np.cos(ang),np.sin(ang)])*R*px;arrow(o,e-o,np.array([.9,.95,1.])*al,2.2,20);soft(e[0]+22,e[1]-20,e[0]+22+17.2*len(s),e[1]+14,al);text(s,e[0]+18,e[1]+10,34,'im',tW,al)
        ring(np.sqrt(4*SG*60),win(t,q('e2')-.4,q('e3')-.4),'0.01 mm after 1 minute',-.62) ;ring(np.sqrt(4*SG*240),win(t,q('e2')+3.7,q('e3')-.4),'0.02 mm after 4 minutes',.42)
        text('%d:%02d'%(int(ck)//60,int(ck)%60),190,190,84,'im',tW,g);text('minutes since release',190,235,28,'i',tG,g)
        soft(960,985,1800,1015,win(t,q('e2')+.2,q('e3')-.4));text('Ring: typical distance (root mean square) of 400 calculated specks',1800,1010,26,'i',tG,win(t,q('e2')+.2,q('e3')-.4),'r')
    text('Albert Einstein, 1905',190,190,46,'cb',tW,win(t,a+.4,tr-.35))
    return dict(fade=ss(a,a+.5,t)*(1-ss(q('e3')-.45,q('e3')-.1,t)),expo=1.15)
# ------------------------------------------------ 8 one share of warmth
def S2(n):
    b=np.fromfile(f'sim/{n}.ball','f4').reshape(-1,7);p=np.fromfile(f'sim/{n}.pos','f4').reshape(len(b),-1,3);return b,p
def disc(n,fi,L,c,sz,hw,hh,s,R,tint,ekin=None,a=1.,base=None):
    b,p=lazy('s2'+n,lambda:S2(n));i=int(min(fi,len(b)-2));k=min(fi-i,1);u=b[i,:2]*(1-k)+b[i+1,:2]*k;d=p[i+1,:,:2]-p[i,:,:2];d-=L*np.round(d/L);q2=p[i,:,:2]+d*k-(base if base is not None else 0);q2=q2-L*np.round(q2/L)
    xy=np.array(c)+q2*sz;m=(abs(xy[:,0]-c[0])<hw-.5*s*sz)&(abs(xy[:,1]-c[1])<hh-.5*s*sz);g=0. if ekin is None else np.clip((d**2).sum(1)/ekin,0,2.2)[m]
    if ekin is not None:g_=np.stack([p[min(j+1,len(b)-1),m,:2]-p[j,m,:2] for j in range(max(0,i-3),i+3)]);g_-=L*np.round(g_/L);g=np.clip((g_**2).sum(-1).mean(0)/ekin,0,2.6)
    col=np.array(tint)[None]*np.ones((m.sum(),1));
    if ekin is not None:col=np.array([.05,.22,.36])+np.clip(g/2,0,1)[:,None]*(np.array([1.1,.50,.10])-np.array([.05,.22,.36]))
    beads(xy[m],.53*s*sz,col,2,(g*.45 if ekin is not None else 0.),.35,0,a,1.02);uu=u-(base if base is not None else 0);uu=uu-L*np.round(uu/L);return np.array(c)+uu*sz,b
def dark(): ctx.disable(moderngl.BLEND);bgp(fb,c=(960,540),rad=1500.,dim=.30,col=(.030,.105,.120));fb.use();add()
def s_share(t,f):
    a=q('e3')-.2;dark();fi=(t-a)*24*1.0;b,p=lazy('s2share',lambda:S2('share'));L=34.;sz=30.;c=(650,540)
    pre=140;fi+=0;i=int(fi);bs=b[min(i+60,len(b)-1),:2]*0+b[:, :2][max(0,i-40):i+40].mean(0)
    x,_=disc('share',fi,L,c,sz,560,470,1.,3.,(1,1,1),ekin=2*(.48**2),base=bs)
    beads([x],3.*sz*.97,srgb('e08a24')*1.2,2,.25,.5,0,1.,1.02)
    X0,X1,Y0,Y1=112,1188,58,1022
    line(np.concatenate([np.linspace(p_,q_,8) for p_,q_ in(((X0,Y0),(X1,Y0)),((X1,Y0),(X1,Y1)),((X1,Y1),(X0,Y1)),((X0,Y1),(X0,Y0)))]).astype(float),np.array([.55,.75,.8])*.35,2.)
    e=q('e3',2);v=win(t,e-.3,q('e4')-.35)
    if v>0:
        # measured from the simulation: mean energy of motion (translation), molecules and speck, as a running average
        def KE():
            M=8.;kb=.5*M*(b[:,3:5]**2).sum(1);return np.cumsum(kb)/np.arange(1,len(kb)+1)
        kb=lazy('ke',KE);g=ss(e-.2,e+1.2,t);y0=790;Hh=360
        for xx,h,s1,s2,cc in((1390,1.,'one molecule','on average',(.20,.62,.95)),(1660,float(kb[-1]),'the speck','on average',(1.,.52,.13))):
            hh=Hh*h*g;fill(np.array([[xx-70,y0-hh],[xx+70,y0-hh]]),np.array([[xx-70,y0],[xx+70,y0]]),np.array(cc)*.75*v,v);text(s1,xx,y0+48,34,'im',tW,v,'m');text(s2,xx,y0+88,27,'i',tG,v,'m')
        text('energy of motion',1525,y0-Hh-60,36,'i',tW,v,'m')
    text('Simulation. Warm colours move faster.',112,1056,26,'i',tG,win(t,a+.8,q('e4')-.4))
    return dict(fade=ss(a,a+.5,t)*(1-ss(q('e4')-.5,q('e4')-.15,t)))
def srgb_(h):return srgb(h)
def s_knob(t,f):
    a=q('e4')-.2;dark();X=[330,960,1590];hw,hh,Y=290,330,450;sz=22.;T=[a+.2,q('e4',1)-.4,q('e4',1)+.2];tm=q('e4',2)-.35
    nm=['no molecules','many small molecules','few big molecules'];fi=(t-a)*24*.93
    for k in range(3):
        x=X[k];g=ss(T[k],T[k]+.7,t);
        if g<=0:continue
        fill(np.array([[x-hw,Y-hh],[x+hw,Y-hh]]),np.array([[x-hw,Y+hh],[x+hw,Y+hh]]),np.array([.012,.075,.115] if k==0 else [.004,.016,.024])*g,g)
        o=np.array([x,Y],float);u=o.copy()
        if k:
            n=['fine','coarse'][k-1];b,p=lazy('s2'+n,lambda:S2(n));base=b[:,:2].mean(0) if k==2 else b[:,:2].mean(0);j=int(min(fi,len(b)-2));u,_=disc(n,fi,40.,o,sz,hw,hh,[1.,3.][k-1],4.,(.07,.36,.60),a=g,base=base);w=o+(b[:j+1:2,:2]-base)*sz
            j0=int(max(0,(T[k]-a)*24*.93));w=o+(b[j0:j+1:2,:2]-base)*sz
        beads([u],4*sz*.96,srgb('e08a24')*1.2,2,.12,.5,0,g,1.02)
        if k and len(w)>3:line(w,np.array([1.,.93,.75])*.9*g,2.2,g)
        text(nm[k],x,Y+hh+56,36,'im',tW,g*(1-ss(tm-.2,tm+.3,t)),'m');text(['the speck sits still','the speck trembles','the speck dances'][k],x,Y+hh+100,30,'i',AMBt,g*(1-ss(tm-.2,tm+.3,t)),'m')
    text('Same total warmth in each. The middle and right pictures are simulations.',960,1040,26,'i',tG,win(t,q('e4',1),tm+.1),'m')
    k=ss(tm,tm+.6,t);return dict(fade=ss(a,a+.4,t),mix=(s_div,k) if k>0 else None)
def shade(y0,a,n=24):
    ys=np.linspace(y0,1080,n+1);k=a*np.clip(np.linspace(0,2.2,n),0,1)
    for i in range(n):fill(np.array([[0.,ys[i]],[1920,ys[i]]]),np.array([[0.,ys[i+1]],[1920,ys[i+1]]]),np.zeros(3),k[i])
def s_div(t,f):
    show('spoon',.46,.60,1.12+.012*(t-q('e4',2)),.95);a0,a1,a2=q('e4',2)-.1,q('e4',3)+1.7,q('e4',3)+3.6;y=880
    g=ss(a0,a0+.6,t);h=ss(a1,a1+.5,t);k=ss(a2,a2+.5,t);en=1-ss(q('f1')-.5,q('f1')-.15,t)
    shade(620,.62*g)
    text('all the shares together',355,y-60,32,'i',tG,g,'m');text('about 3,700 joules',355,y,46,'im',tW,g,'m');text('molecules flying about in 18 g of water at 20 °C',355,y+44,23,'i',tG,g,'m')
    text('÷',665,y,64,'im',tW,h,'m');text('one share, from the dance',990,y-60,32,'i',tG,h,'m');text('0.000 000 000 000 000 000 006 joules',990,y,28,'im',AMBt,h,'m')
    text('=',1318,y,64,'im',tW,k,'m');text('number of molecules',1610,y-60,32,'i',tG,k,'m');text('about 600,000 billion billion',1610,y,37,'im',BLUt,k,'m')
    return dict(fade=en)
# ------------------------------------------------ 9 Perrin's squared paper
PC=json.load(open('plates/perrin.json')) if os.path.exists('plates/perrin.json') else [(0.0617,0.0304),(0.8972,0.0046),(1.0391,1.0591),(-0.0588,1.1035)]
def hom():
    A=[];s=[(-.21,.15),(.21,.15),(.21,-.15),(-.21,-.15)]
    for (x,y),(u,v) in zip(s,PC):A+=[[x,y,1,0,0,0,-u*x,-u*y,-u],[0,0,0,x,y,1,-v*x,-v*y,-v]]
    return np.linalg.svd(np.array(A))[2][-1].reshape(3,3)
def PATH():
    a=.53;D=SG*.5/a;r=np.random.default_rng(29);n=42;s=np.cumsum(r.normal(size=(n*30,2))*np.sqrt(2*D),0);s=np.concatenate([[[0,0]],s]);s-=(s.max(0)+s.min(0))/2;return s
def ink(xy,col,w,a=1.): line(xy,np.array(col)*a,w,a)
def s_perrin(t,f):
    a=q('f1')-.2;Hm=lazy('hom',hom);S=lazy('path',PATH);gu=.006/3.125;off=np.array([-.012,.004])  # metres of paper per um: one 6 mm square = 3.125 um, as in Perrin's figure
    e=ss(q('f2',1)-.6,q('f2',1)+.9,t);n0=int(np.clip((t-(q('f1',1)+2.2))/.105,0,42));K=lazy('kseg',lambda:int(np.argmin([abs(np.linalg.norm(S[(k+1)*30]-S[k*30])-8.5)+.05*np.linalg.norm(S[k*30]) for k in range(6,38)])+6))
    def pr(p):
        h=np.c_[np.asarray(p)*gu+off,np.ones(len(p))]@Hm.T;return h[:,:2]/h[:,2:]
    mid=pr([(S[K*30]+S[K*30+30])/2])[0];z0=ss(q('f1',1)-.2,q('f1',1)+5.0,t);z=np.exp((1-e)*z0*np.log(2.5)+e*np.log(6.2)+.05*(t-a)/10);c0=np.array([.5,.5])*(1-z0**.7)+pr([[2.,-2.]])[0]*z0**.7;cx,cy=c0*(1-e**.6)+mid*e**.6
    M=show('perrin',cx,cy,z*1.02,.80);zz=z*1.02;m=.5/zz;cx=min(max(cx,m),1-m);cy=min(max(cy,m),1-m)
    pxl=lambda p:(pr(p)-[cx,cy])*zz*[W,H]+[W/2,H/2]
    # squared paper, printed in pale blue
    ctx.blend_func=(moderngl.DST_COLOR,moderngl.ONE_MINUS_SRC_ALPHA)
    gx=np.arange(-.21+.003,.21,.006);gy=np.arange(-.147,.15,.006);inv=lambda x,y:(np.stack([x,y],-1)-off)/gu
    cg=np.array([.50,.62,.72]);al=.75
    for x in gx:line(pxl(inv(np.full(12,x),np.linspace(-.15,.15,12))),cg*al,.9+.5*e,al)
    for y in gy:line(pxl(inv(np.linspace(-.21,.21,12),np.full(12,y))),cg*al,.9+.5*e,al)
    ctx.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA)
    I=np.array([.010,.014,.035]);sc=1+2.2*e
    if n0>0:
        P=pxl(S[::30][:n0+1]);
        for i in range(n0):ink(np.linspace(P[i],P[i+1],4),I,(1.4+.9*z0*(1-e))*sc,1.)
    P=pxl(S[::30][:n0+1]);dots(P,(4.4+2.4*z0*(1-e))*sc,I,3,1.)
    g=np.clip((t-q('f2',1)-1.7)/2.0,0,1)
    if g>0:
        k=int(g*30);s=pxl(S[K*30:K*30+k+1]);
        if k:
            for i in range(k):ink(np.linspace(s[i],s[i+1],3),np.array([.55,.035,.02]),2.6,1.)
        dots(s,6.,np.array([.55,.035,.02]),3,1.);dots(pxl(S[[K*30,K*30+30]]),4.6*sc*1.15,I,3,1.)
    T_=(.12,.10,.08);b=win(t,q('f1')+.4,q('f1',1)+2.0);sh=1.
    text('Paris, 1908',150,960,52,'cb',(1,.97,.9),win(t,a+.4,q('f1',1)-.1))
    text('one dot every 30 seconds',150,960,38,'im',(1,.97,.9),win(t,q('f1',1)+2.6,q('f2',1)-.7));text('red: the same speck, every second',1100,520,40,'im',(.62,.05,.03),win(t,q('f2',1)+1.7,q('f3')-.3))
    text('Calculated path, drawn to the scale of Perrin’s figure: one square = 0.003 mm',1840,1040,25,'i',(1,.97,.9),win(t,q('f1',1)+2.6,q('f2',1)-.7)*.9,'r')
    return dict(fade=ss(a,a+.5,t)*(1-ss(q('f3')-.45,q('f3')-.1,t)),bk=.03)
# ------------------------------------------------ 10 the count
def s_count(t,f):
    show('spoon',.46,.60,1.12+.012*(t-q('f3')),.95);a=q('f3')-.1;g1=ss(q('f3',1)+2.0,q('f3',1)+2.7,t);g2=ss(q('f3',2)+.1,q('f3',2)+.8,t);g0=ss(q('f3',1),q('f3',1)+.6,t)
    shade(560,.62*g0)
    text('molecules in 18 grams of water',960,740,38,'i',tW,g0,'m')
    text('Perrin, 1909',560,850,36,'i',AMBt,g1,'r');text('about 700,000,000,000,000,000,000,000',610,850,50,'im',tW,g1)
    text('Today',560,940,36,'i',BLUt,g2,'r');text('602,214,076,000,000,000,000,000',710,940,50,'im',tW,g2)
    return dict(fade=ss(a,a+.45,t)*(1-ss(q('f4')-.45,q('f4')-.1,t)))
ROW=[('speck jumps (Brownian motion)',64,64,1),('speck heights (settling)',68,68,1),('blue of the sky',65,65,0),('glow of hot objects',64,64,0),('charge of tiny dust specks',61,61,0),('radioactivity',62,70,0),('gases about to turn liquid',75,75,0)]
def s_conv(t,f):
    a=q('f4')-.15;dark();x0,x1=760,1700;fx=lambda v:x0+(v-0)/100*(x1-x0);y0=235;dy=78;o1=win(t,a+.2,q('g1')-.4,.5,.4);kq=ss(q('f4',1)-.1,q('f4',1)+.7,t)
    text('Molecules in 18 grams of water, counted in different ways',960,120,44,'cb',tW,o1,'m')
    n=.0+1-.0*kq;gx=fx(60.2);line([[gx,y0-45],[gx,y0+dy*6+45]],np.array([.35,.75,1.])*.55*o1,1.6);text('today’s value',gx,y0+dy*6+82,27,'i',BLUt,o1,'m')
    for v in(0,25,50,75,100):
        line([[fx(v),y0-36],[fx(v),y0+dy*6+36]],np.array([.25,.32,.36])*.22*o1,1.);text({0:'0',50:'500,000',100:'1,000,000'}.get(v,''),fx(v),y0+dy*6+122,25,'i',tG,o1,'m')
    text('billion billion molecules',fx(50),y0+dy*6+160,25,'i',tG,o1,'m')
    for i,(s,l,h,w) in enumerate(ROW):
        g=ss(a+.35+.32*i,a+.85+.32*i,t)*o1;y=y0+i*dy;c=AMB if w else np.array([.35,.75,1.]);text(s,x0-50,y+11,32,'i',AMBt if w else tW,g,'r')
        if h>l:line([[fx(l),y],[fx(h),y]],c*.6*g,3.5)
        for v in {l,h}:beads([[fx(v),y]],11,c,2,.7,.3,0,g,1.05)
    text('Values listed in Perrin’s Nobel lecture, 1926',1840,1045,25,'i',tG,o1*(1-kq),'r');text('Wilhelm Ostwald, 1909: atoms are now proven by experiment',960,1045,34,'i',(1,.95,.86),kq*o1,'m')
    return dict(fade=ss(a,a+.4,t)*(1-ss(q('g1')-.45,q('g1')-.1,t)))
# ------------------------------------------------ 11 close
def s_end(t,f):
    a=q('g1')-.15;tt=t-a;im,scr,i=ballt(np.clip(tt*24+20+0,0,460),78+4.6*tt,-.3+.05*tt,.16,f)
    k=ss(q('g2')-.55,q('g2')+.05,t);return dict(raw=im,fade=ss(a,a+.4,t),mix=(s_glass,k) if k>0 else None)
def s_glass(t,f):
    a=q('g2')-.5;b=q('g2',1);e=ss(b-1.4,b+.7,t);show('glass',.5+.017*e,.5+.03*e,1.02+.02*(t-a)+7.*e**2.6,.95)
    k=ss(b-.5,b+.4,t);return dict(mix=(s_last,k) if k>0 else None)
def s_last(t,f):
    a=q('g2',1)-.6;D=lazy('dl',lambda:Dust(77,170,14,first=.6));b=field();specks(D,t-a,48*(1+.10*ss(0,9,t-a)),bgc=b)
    g=win(t,q('g2',1,1)+.6,DUR-.7,.9,.7);text('Brownian Motion',960,560,110,'cb',(1,.97,.90),g,'m',1)
    return dict(fade=1-ss(DUR-1.0,DUR-.1,t))
def s_crowd(t,f):
    p=f'/root/crowd2/{f:06d}.jpg'
    return dict(raw=np.asarray(Image.open(p)) if os.path.exists(p) else np.zeros((H,W,3),'u1'))
SC=[(0,s_drop),(q('a1',1)+.45,s_field),(q('b1')-.1,s_desk),(q('b1',2)+.05,s_pollen),(q('b2',2)-.15,s_tray),(q('c1')-.1,s_zoom),(q('c1',4)+.2,s_mol),(q('c3',2)+.25,s_ball),(q('d1',1)-.3,s_crowd),(q('d3')-.15,s_ball2),(q('d4')-.1,s_size),(q('e1')-.15,s_spread),(q('e3')-.1,s_share),(q('e4')-.15,s_knob),(q('e4',2)+.25,s_div),(q('f1')-.15,s_perrin),(q('f3')-.1,s_count),(q('f4')-.1,s_conv),(q('g1')-.1,s_end),(q('g2')+.05,s_glass),(q('g2',1)+.4,s_last)]
gr_=Pass('uniform sampler2D s;void main(){o=vec4(texture(s,uv).rgb,1.);}')
def one(s,t,f):
    QT.clear();o=s(t,f) or {}
    if 'raw' in o:
        ctx.disable(moderngl.BLEND);tx=ctx.texture((W,H),3,np.ascontiguousarray(o['raw'][::-1]).tobytes());gr_(out,s=tx);tx.release();out.use();add()
        if 'over' in o:o['over']()
    else:finish(f,o.get('expo',1.),1.,o.get('bk',.06))
    flush();a=read();k=float(o.get('fade',1.))
    if k<.999:a=(a.astype('f4')*k).astype('u1')
    if o.get('mix'):
        g,k=o['mix'];b=one(g,t,f)
        if k>.999:return b
        a=(a.astype('f4')*(1-k)+b.astype('f4')*k+.5).astype('u1')
    return a
def frame(t): return one([s for a,s in SC if t>=a][-1],t,int(round(t*24)))
if __name__=='__main__':
    os.makedirs('/tmp/st',exist_ok=True);import time
    for x in sys.argv[1].split(','):
        t=time.time();Image.fromarray(frame(float(x))).resize((960,540),3).save(f'/tmp/st/{float(x):07.2f}.jpg',quality=90);print(x,round(time.time()-t,2),flush=True)
