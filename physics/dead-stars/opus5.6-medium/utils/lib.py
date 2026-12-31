from eng import *
import tables as TB
np.seterr(all='ignore')
rs=np.random.default_rng(0);nz=ctx.texture((256,256),4,rs.random((256,256,4)).astype('f4').tobytes(),dtype='f4');nz.filter=(moderngl.LINEAR,)*2;nz.repeat_x=nz.repeat_y=True
NO='''
uniform sampler2D nz;
float N2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return textureLod(nz,(i+f+.5)/256.,0.).r;}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*N2(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;a*=.5;}return s;}
float N3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);vec2 u=i.xy+vec2(37.,17.)*i.z+f.xy;float a=textureLod(nz,(u+.5)/256.,0.).r,b=textureLod(nz,(u+vec2(37.,17.)+.5)/256.,0.).r;return mix(a,b,f.z);}
float fb3(vec3 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*N3(p);p=p*2.03+vec3(5.1,3.3,7.7);a*=.5;}return s;}
'''
def teq(a,fl=True):
    a=np.asarray(a);t=ctx.texture((a.shape[1],a.shape[0]),3,a[::-1].astype('f2').tobytes(),dtype='f2');t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);t.repeat_x=True;t.repeat_y=False;t.build_mipmaps();return t
MWT=teq(np.load('assets/mw.npy'));S_=np.load('assets/stars.npy');SC=TB.col(np.clip(S_[:,4],2500,30000));SC/=SC.max(1,keepdims=True);SC=.35+.65*SC
def img(fn):
    im=Image.open(fn).convert('RGB');t=ctx.texture(im.size,3,im.transpose(Image.FLIP_TOP_BOTTOM).tobytes());t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);t.build_mipmaps();t.anisotropy=8;return t
ET,EC=img('earth-blue-marble.jpg'),img('assets/clouds_alpha.png')
SKYP=Pass('''uniform sampler2D mw;uniform mat3 cam;uniform float f,k;void main(){vec3 d=normalize(cam*vec3((uv-.5)*vec2(1920,1080),f));vec2 u=vec2(atan(d.y,d.x)/6.283185+.5,.5+asin(clamp(d.z,-1.,1.))/3.14159);o=vec4(textureLod(mw,u,0.).rgb*k*vec3(.72,.84,1.18),1);}''')
def cmat(F,up=(0,0,1),roll=0):
    F=np.array(F,float);F/=np.linalg.norm(F);X=np.cross(F,up);X/=np.linalg.norm(X);U=np.cross(X,F);r=np.radians(roll);X,U=X*np.cos(r)+U*np.sin(r),U*np.cos(r)-X*np.sin(r);return np.stack([X,U,F],1)
def gal(l,b): l,b=np.radians(l),np.radians(b);return np.array([np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)])
def ff(fov): return 960/np.tan(np.radians(fov/2)) # horizontal fov
def sky(C,fov=50,k=.10,st=1.,lim=8.2,skip=None,big=1.):
    f=ff(fov);ctx.disable(moderngl.BLEND);SKYP(fb,mw=MWT,cam=C,f=float(f),k=float(k));add()
    q=S_[:,:3]@C;m=(q[:,2]>.05)&(S_[:,3]<lim)
    if skip is not None: m&=S_[:,5]<.5
    x=960+q[m,0]/q[m,2]*f;y=540-q[m,1]/q[m,2]*f;g=(abs(x-960)<990)&(abs(y-540)<570);F=10**(-.4*(S_[m,3][g]-3))
    r=(2.3+1.5*F**.33)*big;dots(np.stack([x[g],y[g]],1),r,SC[m][g]*(st*1.1*np.minimum(F**.62,7)/big)[:,None])
def black(): fb.use();ctx.clear(0,0,0,1)
def go(): fb.use();add()
def bbc(T): c=np.maximum(TB.col(np.array(float(T))),0);return c/np.dot(c,[.3,.6,.1])
EAR=Pass('''uniform sampler2D et,ec;uniform vec2 c;uniform float R,rot,fd,amb;uniform vec3 L,Lc;void main(){vec2 p=(gl_FragCoord.xy-c)/R;float r2=dot(p,p);float r=sqrt(r2);o=vec4(0);if(r>1.15)return;vec3 a=vec3(.25,.5,1.);
 if(r<1.){vec3 n=vec3(p,sqrt(1.-r2));float t=.4;vec3 m=vec3(n.x,n.y*cos(t)+n.z*sin(t),n.z*cos(t)-n.y*sin(t));vec2 u=vec2(atan(m.x,m.z)/6.28318+rot,.5+asin(clamp(m.y,-1.,1.))/3.14159);float lo=max(0.,log2(2048./(6.28*R)));vec3 k=pow(textureLod(et,u,lo).rgb,vec3(2.2));float cl=smoothstep(.25,1.,textureLod(ec,u+vec2(.01,0),lo).r);k=mix(k*1.7,vec3(.62),cl*.62);float d=dot(n,L);float l=smoothstep(-.08,.35,d)*max(d+.1,0.)+amb;vec3 C=k*l*Lc;C+=a*pow(1.-n.z,3.)*.9*smoothstep(-.2,.4,d);float e=smoothstep(1.,1.-1.5/R,r);o=vec4(C*e,e)*fd;}
 else{float d=dot(vec3(p/r,0.),L);o=vec4(a*exp(-(r-1.)*45.)*.6*smoothstep(-.3,.5,d),0.)*fd;}}''')
def earth(x,y,R,L=(-1,0,.3),rot=.2,a=1.,amb=.02,Lc=(.80,.85,.95)):
    go();L=np.array(L,float);EAR(fb,et=ET,ec=EC,c=(x,1080-y),R=float(R),rot=float(rot),L=L/np.linalg.norm(L),fd=float(a),amb=float(amb),Lc=Lc)
# a glowing smooth star: limb darkening + faint surface flow + halo
BALL=Pass(NO+'''uniform vec2 c;uniform float R,k,mot,ms,tm,hal,ob,fd,gr;uniform vec3 col,edge;uniform mat3 rot;void main(){vec2 p=(gl_FragCoord.xy-c)/R;p.y/=ob;float r=length(p);vec3 C=vec3(0);float A=0.;
 if(r<1.){float mu=sqrt(1.-r*r);vec3 n=rot*vec3(p,mu);float g=0.;if(mot>0.){vec3 q=n*ms;float w=fb3(q+vec3(0,0,tm*.12));g=fb3(q*1.7+2.2*w+vec3(tm*.05));float cell=0.;if(gr>0.){cell=N3(n*ms*11.+vec3(tm*.3))*.6+N3(n*ms*23.-vec3(tm*.4))*.4-.5;}g=(g-.47)*2.2+cell*gr;}
  float l=mix(.22,1.,pow(mu,.85));C=mix(edge,col,pow(mu,.55))*l*(1.+mot*g)*k;A=smoothstep(1.,1.-1.6/R,r);C*=A;}
 float d=max(r-1.,0.)*1.;C+=(1.-A)*col*hal*k*(.55*exp(-d*9.)+.16*exp(-d*2.6));o=vec4(C,A)*fd;}''')
I3=np.eye(3)
def ball(x,y,R,T=25000,k=1.,mot=.10,ms=3.,tm=0.,hal=.25,ob=1.,a=1.,rot=I3,gr=0.,col=None,edge=None):
    if R<.4: return
    c=bbc(T) if col is None else np.array(col,float);e=c*np.array([.62,.78,1.12]) if edge is None else np.array(edge,float);go();BALL(fb,nz=nz,c=(x,1080-y),R=float(max(R,1.)),k=float(k),mot=float(mot),ms=float(ms),tm=float(tm),hal=float(hal),ob=float(ob),fd=float(a),col=tuple(c),edge=tuple(e),rot=rot,gr=float(gr))
WDc=(.66,.86,1.16);WDe=(.12,.34,1.0)
def wd(x,y,R,tm=0,k=1.05,a=1.,ob=1.,hal=.22): ball(x,y,R,k=k*.62,mot=.30,ms=2.6,tm=tm,hal=hal,a=a,ob=ob,col=WDc,edge=WDe)
def nsb(x,y,R,tm=0,k=1.1,a=1.,rot=I3,hal=.3): ball(x,y,R,k=k*.60,mot=.16,ms=2.,tm=tm,hal=hal,a=a,col=(.80,.82,1.2),edge=(.42,.36,1.15),rot=rot)
def sunb(x,y,R,tm=0,k=1.,a=1.,red=0.): ball(x,y,R,k=k,mot=.20+.5*red,ms=5.-3.2*red,tm=tm,hal=.25,a=a,gr=.8*(1-red),col=np.array([1.12,.86,.52])*(1-red)+np.array([1.15,.42,.13])*red,edge=np.array([1.,.42,.10])*(1-red)+np.array([.8,.12,.02])*red)
# lit solid spheres (impostors), painter-sorted. P (n,3): px x, px y, depth ; r px
SPH=ctx.program(vertex_shader='''#version 330
in vec2 p;in vec4 c;in vec2 e;in float s;out vec4 C;out vec2 E;out float S;void main(){C=c;E=e;S=s;gl_Position=vec4(p.x/960.-1.,1.-p.y/540.,0,1);}''',fragment_shader='''#version 330
in vec4 C;in vec2 E;in float S;out vec4 o;uniform vec3 L;void main(){float r=length(E);if(r>1.)discard;vec3 n=vec3(E.x,-E.y,sqrt(1.-r*r));float d=max(dot(n,L),0.);vec3 h=normalize(L+vec3(0,0,1));float sp=pow(max(dot(n,h),0.),60.);float rim=pow(1.-n.z,3.);
 vec3 c=C.rgb*(.07+.95*d)+vec3(1.)*sp*(.04+.30*dot(C.rgb,vec3(.33)))+C.rgb*rim*.7+C.rgb*S*(.35+.65*n.z);float a=smoothstep(1.,1.-1.5*fwidth(r),r)*C.a;o=vec4(c*a,a);}''')
sb=ctx.buffer(reserve=6<<20,dynamic=True);sv=ctx.vertex_array(SPH,[(sb,'2f 4f 2f 1f','p','c','e','s')])
def spheres(P,r,col,a=1.,glow=0.,L=(-.45,.65,.62)):
    go();P=np.atleast_2d(np.asarray(P,float));n=len(P);r=np.broadcast_to(np.asarray(r,float),(n,));col=np.broadcast_to(np.asarray(col,float),(n,3));a=np.broadcast_to(np.asarray(a,float),(n,));gl=np.broadcast_to(np.asarray(glow,float),(n,));o_=np.argsort(-P[:,2])
    v=np.zeros((n,6,9),'f4');v[...,:2]=P[o_,None,:2]+CQ*r[o_,None,None];v[...,2:5]=col[o_,None];v[...,5]=a[o_,None];v[...,6:8]=CQ;v[...,8]=gl[o_,None]
    SPH['L']=tuple(np.array(L)/np.linalg.norm(L));sb.orphan(6<<20);sb.write(v.tobytes());sv.render(moderngl.TRIANGLES,n*6)
# Sun / giant-star cross-section
SECT=Pass(NO+'''uniform vec2 c;uniform float R,tm,core,k,fd,rim;void main(){vec2 q=gl_FragCoord.xy-c;float r=length(q)/R,a=atan(q.y,q.x);vec2 p=q/R;if(r>1.6){o=vec4(0);return;}float A=smoothstep(1.,1.-1.5/R,r);
 vec3 hot=vec3(1.1,1.0,.92),mid=vec3(1.1,.66,.24),cool=vec3(.95,.32,.06);vec3 b=r<.35?mix(hot,mid,smoothstep(.05,.35,r)):mix(mid,cool,smoothstep(.35,.95,r));
 b*=.16+core*1.15*exp(-r*r*22.)+(.25+.35*core)*exp(-r*2.6);
 vec2 w=vec2(fbm(p*5.+tm*.05),fbm(p*5.-tm*.04+9.));float cv=fbm(p*9.+2.4*w+vec2(tm*.06,0))-.48;b*=1.+(1.2+2.2*smoothstep(.66,.74,r))*cv;
 b+=vec3(1.,.55,.2)*rim*smoothstep(.975,1.,r);vec3 C=b*k*A;C+=(1.-A)*vec3(1.,.5,.2)*k*(.30*exp(-(r-1.)*16.)+.05*exp(-(r-1.)*4.));o=vec4(C,A)*fd;}''')
def sect(x,y,R,tm,core=1.,k=1.,a=1.,rim=.6): go();SECT(fb,nz=nz,c=(x,1080-y),R=float(R),tm=float(tm),core=float(core),k=float(k),fd=float(a),rim=float(rim))
# expanding gas shell (volumetric)
NEB=Pass(NO+'''uniform float s,tm,k,fd;uniform vec3 c1,c2,c3;uniform vec2 c;void main(){vec2 p=(gl_FragCoord.xy*2.-c)/540.;vec3 C=vec3(0);float b=length(p);if(b<s*1.75){float j=fract(sin(dot(gl_FragCoord.xy,vec2(12.9,78.2)))*43758.5);
 for(int i=0;i<22;i++){float z=((float(i)+j)/22.*2.-1.)*s*1.7;vec3 q=vec3(p,z)/s;q.y*=.86+.1*q.x;float r=length(q);float n=fb3(q*2.6+vec3(tm*.02));float n2=fb3(q*6.5+3.*n);float sh=exp(-pow((r-.82-.55*(n-.47))/.17,2.));float d=sh*pow(n2*1.7,3.2);d+=.16*exp(-pow(r/.62,4.))*n;
  vec3 cc=mix(c1,c2,smoothstep(.45,.85,r));cc=mix(cc,c3,smoothstep(.85,1.15,r));C+=cc*d;}C*=k/22.*3.4;}o=vec4(C*fd,0.);}''')
_NH=tex(W//2,H//2);_NF=ctx.framebuffer([_NH]);_NC=Pass('uniform sampler2D s;void main(){vec3 c=vec3(0);float w=0.;for(int i=-3;i<4;i++)for(int j=-3;j<4;j++){float g=exp(-float(i*i+j*j)/4.5);c+=g*texture(s,uv+vec2(i,j)/vec2(960,540)).rgb;w+=g;}o=vec4(c/w,0.);}')
def neb(s,tm,k=1.,a=1.,x=960,y=540,c=((.25,.75,1.),(.35,1.,.72),(1.1,.32,.16))): ctx.disable(moderngl.BLEND);NEB(_NF,nz=nz,s=float(s),tm=float(tm),k=float(k),fd=float(a),c=(x,1080-y),c1=c[0],c2=c[1],c3=c[2]);go();_NC(fb,s=_NH) # soft cloud, drawn at half size
# interior plasma
PLA=Pass(NO+'''uniform float tm,k,zm;void main(){vec2 p=(uv-.5)*vec2(1.78,1.);vec3 C=vec3(.02,.04,.12);for(int i=0;i<4;i++){float z=fract(float(i)/4.+tm*zm);float s=mix(6.,1.2,z),w=sin(z*3.1416);vec2 q=p*s+float(i)*13.7;float f=fbm(q+1.7*fbm(q*.8+tm*.05));C+=w*(vec3(.10,.30,1.)*pow(f,4.)*4.2+vec3(.35,.8,1.)*pow(max(f-.47,0.),2.)*8.);}
 C*=(.45+.7*exp(-dot(p,p)*3.))*k;o=vec4(C,1);}''')
def plasma(t,k=.5,zm=.03): ctx.disable(moderngl.BLEND);PLA(fb,nz=nz,tm=float(t),k=float(k),zm=float(zm));add()
# New York from above with a glowing 24 km ball
NYT=img('assets/nycf.png')
NYP=Pass(NO+'''uniform sampler2D ny;uniform vec3 ro,bc;uniform mat3 cam;uniform float f,R,k,amb,tm;void main(){vec3 rd=normalize(cam*vec3((uv-.5)*vec2(1920,1080),f));vec3 C=vec3(0);vec3 oc=ro-bc;float b=dot(oc,rd),h=b*b-dot(oc,oc)+R*R;float tb=h>0.?-b-sqrt(h):1e9;float tp=rd.z<-1e-4?-ro.z/rd.z:1e9;
 vec3 lc=vec3(.72,.84,1.15);vec3 sk=mix(vec3(.010,.015,.032),vec3(.0015,.0025,.007),smoothstep(0.,.35,rd.z));
 if(tb<tp){vec3 p=ro+rd*tb,n=(p-bc)/R;float mu=max(-dot(n,rd),0.);C=mix(vec3(.42,.38,1.15),vec3(.80,.84,1.15),pow(mu,.55))*mix(.22,1.,pow(mu,.85))*k*.62*(1.+.06*(fb3(n*3.+tm*.03)-.5)*3.);
   float aa=smoothstep(0.,.10,h/(R*R)*2.);C*=mix(.9,1.,aa);}
 else if(tp<1e8){vec3 p=ro+rd*tp;vec2 u=p.xy/96.+.5;vec3 a=pow(texture(ny,u).rgb,vec3(1.5))*1.7;float e=smoothstep(47.5,34.,max(abs(p.x),abs(p.y)));vec3 L=bc-p;float d2=dot(L,L);float E=R*R/d2*L.z/sqrt(d2);C=a*(amb*vec3(.55,.70,1.1)+E*lc*1.0*k);C=mix(sk,C,e*exp(-tp*.0035));}
 else C=sk;
 float dm=length(cross(oc,rd));if(dot(-oc,rd)>0.)C+=lc*k*(.10*exp(-max(dm-R,0.)/3.)+.018*exp(-max(dm-R,0.)/12.))*step(R,dm);o=vec4(C,1);}''')
def nyc(ro,tgt,fov,bc=(0,0,13.),R=11.93,k=1.,amb=.25,tm=0): ctx.disable(moderngl.BLEND);NYP(fb,nz=nz,ny=NYT,ro=tuple(map(float,ro)),bc=tuple(map(float,bc)),cam=cmat(np.array(tgt,float)-np.array(ro,float)),f=float(ff(fov)),R=float(R),k=float(k),amb=float(amb),tm=float(tm));add()
# lighthouse beams (two cones) + star, ray-marched near the axis
BEAM=Pass(NO+'''uniform vec3 ax;uniform vec2 c;uniform float R,k,hw,tm,fd,N;void main(){vec2 p=(gl_FragCoord.xy-c)/R;float r2=dot(p,p);vec3 C=vec3(0);float zs=r2<1.?sqrt(1.-r2):-99.;
 // brightness = sum over depth of a cone about +-ax, camera looks along -z
 for(int i=0;i<int(N);i++){float u=(float(i)+.5)/N*2.-1.;float s=sign(u)*u*u*24.;vec3 q=ax*s;vec2 d=p-q.xy;float w=hw*(abs(s)+.55);float front=q.z>zs-.0||r2>1.?1.:0.;if(abs(s)<1.)continue;float ds=abs(u)*2.*24./N*2.;float len=max(length(ax.xy),.10);C+=vec3(.34,.62,1.25)*front*exp(-dot(d,d)/(w*w))/(w+.25)*ds*exp(-abs(s)*.085)*.20;}
 o=vec4(C*k*fd,0.);}''')
def beams(x,y,R,ax,k=1.,hw=.13,tm=0,a=1.,n=130): go();BEAM(fb,ax=tuple(map(float,ax)),c=(x,1080-y),R=float(R),k=float(k),hw=float(hw),tm=float(tm),fd=float(a),N=float(n))
def fieldlines(x,y,R,ax,phase,k=1.,n=8,Ls=(2.2,3.6,5.4)):
    go();ax=np.array(ax,float);h=np.array([0,1.,0]) if abs(ax[1])<.9 else np.array([1.,0,0]);e1=np.cross(ax,h);e1/=np.linalg.norm(e1);e2=np.cross(ax,e1);th=np.linspace(0,np.pi,60)
    for Lq in Ls:
        for i in range(n):
            ph=i*2*np.pi/n+phase;r=Lq*np.sin(th)**2;m=r>=1;er=np.cos(ph)*e1+np.sin(ph)*e2;P=(r*np.sin(th))[:,None]*er+(r*np.cos(th))[:,None]*ax;P=P[m]
            if len(P)<4: continue
            hid=(P[:,2]<0)&(np.hypot(P[:,0],P[:,1])<1);dp=.5+.5*np.clip(P[:,2]/Lq+.3,0,1);line(np.stack([x+P[:,0]*R,y-P[:,1]*R],1),np.array([.16,.30,.62])[None]*(k*dp*(~hid))[:,None],1.2)
# black hole / neutron star with exact light paths (Schwarzschild), star of radius Rs=R/rs ; camera at distance D (units of rs)
LEN=Pass('''uniform sampler2D mw,lut,st;uniform mat3 cam;uniform float f,k,bmax,sg,D;uniform vec3 sc;void main(){vec3 v=normalize(vec3((uv-.5)*vec2(1920,1080),f));float a=acos(clamp(v.z,-1.,1.));float am=bmax;float x=clamp(a/am,0.,1.);vec4 L=texture(lut,vec2((x*2047.+.5)/2048.,.5));vec3 C=vec3(0);
 float hit=L.g;if(hit<.999){float psi=L.r;vec2 e=v.xy/max(length(v.xy),1e-6);if(a>am)psi=a;vec3 d=vec3(e*sin(psi),cos(psi));d=cam*d;vec2 u=vec2(atan(d.y,d.x)/6.283185+.5,.5+asin(clamp(d.z,-1.,1.))/3.14159);float mg=L.b;C=(textureLod(mw,u,0.).rgb*k*vec3(.72,.84,1.18)+textureLod(st,u,0.).rgb*sg)*(1.-hit);}
 C+=sc*hit*L.a;o=vec4(C,1);}''')
_st=np.zeros((4096,8192,3),'f4');_q=S_[S_[:,3]<7.6];_c=SC[S_[:,3]<7.6]
_l=np.arctan2(_q[:,1],_q[:,0]);_b=np.arcsin(_q[:,2])
for x_,y_,m_,c_,b_ in zip((_l/2/np.pi+.5)*8192,(.5-_b/np.pi)*4096,_q[:,3],_c,_b):
    F=10**(-.4*(m_-3));xi,yi=int(x_),int(y_);sg=.75+.18*F**.3;n=min(int(3*sg/max(np.cos(b_),.12))+1,60)
    xs=np.arange(xi-n,xi+n+1);ys=np.arange(max(yi-5,0),min(yi+6,4096));g=np.exp(-.5*(((xs+.5-x_)*np.cos(b_))**2+((ys+.5-y_)**2)[:,None])/sg**2)
    _st[np.ix_(ys,xs%8192)]+=(g*min(F**.62,6)*1.1)[...,None]*c_
STT=teq(_st);del _st
lt_=ctx.texture((2048,1),4,dtype='f4');lt_.filter=(moderngl.LINEAR,)*2;lt_.repeat_x=False
def lens(C,fov,D,Rr,bright=1.,k=.12,sg=1.,sc=(.8,.84,1.2),amax=None):
    """D camera distance, Rr surface radius, both in units of rs. exact angles by quadrature in s, r along ray"""
    amax=amax or np.radians(80);a=np.linspace(1e-5,amax,2048);b=D*np.sin(a)/np.sqrt(1-1/D);bc=1.5*np.sqrt(3);u0=1/D
    # integrate u'' = -u+1.5u^2 with phi steps (RK4, vectorised), stop on escape or surface
    u=np.full(2048,u0);w=1/(np.tan(a))*u0*np.sqrt(1-u0);ph=np.zeros(2048);psi=np.zeros(2048);hit=np.zeros(2048);mu=np.zeros(2048);act=np.ones(2048,bool);h=.012;us=1/Rr
    fn=lambda u,w:(w,-u+1.5*u*u)
    for _ in range(1400):
        k1=fn(u,w);k2=fn(u+h/2*k1[0],w+h/2*k1[1]);k3=fn(u+h/2*k2[0],w+h/2*k2[1]);k4=fn(u+h*k3[0],w+h*k3[1])
        un=u+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]);wn=w+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        es=act&(un<=0);psi[es]=ph[es]+h*(u[es]/(u[es]-un[es]));act&=~es
        ht=act&(un>=us);
        if ht.any():
            hit[ht]=1;U=us;s2=np.clip(b[ht]**2*U*U*(1-U),0,1);mu[ht]=np.sqrt(1-s2);act&=~ht
        u=np.where(act,un,u);w=np.where(act,wn,w);ph=np.where(act,ph+h,ph)
        if not act.any(): break
    hit[act]=1;mu[act]=0 # never escapes: nothing comes from there
    i=np.argmax(hit<.5);psi[:i]=psi[i] if i else 0 # keep the interpolated edge clean
    lt_.write(np.stack([np.pi-psi if False else np.pi-(np.pi-psi) if False else psi,hit,np.ones(2048),(.35+.65*mu**.6)*bright],-1).astype('f4').tobytes())
    ctx.disable(moderngl.BLEND);LEN(fb,mw=MWT,st=STT,lut=lt_,cam=C,f=float(ff(fov)),k=float(k),sg=float(sg),bmax=float(amax),D=float(D),sc=tuple(sc));add();return a[i]
E=lambda id,i=0:q(id,i,0)
E1=lambda id,i=0:q(id,i,1)
_t=text
def text(s,x,y,sz=30,f='i',col=(1,1,1),a=1.,anc='l',tr=0.): _t(s,x,y+.8*sz,sz,f,col,a,anc,tr)
def note(s,a,x=1834,y=1012,anc='r'): text(s,x,y,23,'im',(.80,.84,.90),a*.92,anc)
